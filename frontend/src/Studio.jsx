import { useState } from "react";
import "./Studio.css";

function Studio() {
  const [story, setStory] = useState("");
  const [storyboard, setStoryboard] = useState(null);
  const [isGenerating, setIsGenerating] = useState(false);
  const [message, setMessage] = useState("");

  const handleGenerate = async () => {
    if (!story.trim()) {
      setMessage("Please enter your story first.");
      return;
    }

    setIsGenerating(true);
    setMessage("Building your storyboard...");
    setStoryboard(null);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/storyboard",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            story: story,
          }),
        }
      );

      console.log("Response status:", response.status);

      const data = await response.json();

      console.log("STORYBOARD RESPONSE:", data);

      if (!response.ok) {
        throw new Error(
          data.error ||
          data.detail ||
          "Something went wrong."
        );
      }

      if (!data.storyboard) {
        throw new Error(
          "The backend response does not contain storyboard data."
        );
      }

      setStoryboard(data.storyboard);

      setMessage(
        "Storyboard generated successfully!"
      );

    } catch (error) {
      console.error(
        "Storyboard generation error:",
        error
      );

      setMessage(
        "Error: " + error.message
      );

    } finally {
      setIsGenerating(false);
    }
  };

  return (
    <div className="studio-page">

      <header className="studio-header">

        <div className="studio-brand">
          ✨ VisionForge AI
        </div>

        <div className="studio-title">
          Story Studio
        </div>

        <button className="back-button">
          Exit Studio
        </button>

      </header>

      <main className="studio-main">

        <section className="story-panel">

          <h1>
            Tell us your story
          </h1>

          <p>
            Describe your story, screenplay, or idea
            and VisionForge will turn it into a
            cinematic video.
          </p>

          <textarea
            className="story-input"
            value={story}
            onChange={(event) =>
              setStory(event.target.value)
            }
            placeholder={`Write your story here...

Example:

A young woman returns to her hometown after ten years and discovers that the abandoned lighthouse near the sea is hiding a secret connected to her childhood...`}
          />

          <div
            style={{
              marginTop: "8px",
              color: "#666672",
              fontSize: "11px",
              textAlign: "right",
            }}
          >
            {story.length} characters
          </div>

          <button
            className="generate-story-button"
            onClick={handleGenerate}
            disabled={isGenerating}
          >
            {isGenerating
              ? "Building Storyboard..."
              : "✨ Build My Storyboard"}
          </button>

          {message && (
            <p
              style={{
                marginTop: "15px",
                color: message.startsWith("Error:")
                  ? "#ff7b8a"
                  : "#9b7cff",
                fontSize: "13px",
                textAlign: "center",
              }}
            >
              {message}
            </p>
          )}

        </section>

        <section className="preview-panel">

          <h2>
            Your Storyboard
          </h2>

          {!storyboard && (
            <div className="empty-storyboard">

              <div style={{ fontSize: "35px" }}>
                🎬
              </div>

              <h3>
                Your storyboard will appear here
              </h3>

              <p>
                Your generated scenes will appear here
                after you submit your story.
              </p>

            </div>
          )}

          {storyboard && (
            <div className="storyboard-content">

              <div className="storyboard-header">

                <h3>
                  {storyboard.title}
                </h3>

                <p>
                  {storyboard.logline}
                </p>

              </div>

              {storyboard.characters &&
                storyboard.characters.length > 0 && (
                  <div className="storyboard-section">

                    <h4>
                      Characters
                    </h4>

                    <div className="character-list">

                      {storyboard.characters.map(
                        (character, index) => (
                          <div
                            className="character-card"
                            key={index}
                          >

                            <strong>
                              {character.name}
                            </strong>

                            <span>
                              {character.description}
                            </span>

                          </div>
                        )
                      )}

                    </div>

                  </div>
                )}

              {storyboard.locations &&
                storyboard.locations.length > 0 && (
                  <div className="storyboard-section">

                    <h4>
                      Locations
                    </h4>

                    <div className="location-list">

                      {storyboard.locations.map(
                        (location, index) => (
                          <span
                            className="location-tag"
                            key={index}
                          >
                            📍 {location}
                          </span>
                        )
                      )}

                    </div>

                  </div>
                )}

              <div className="storyboard-section">

                <div className="scenes-heading">

                  <h4>
                    Scenes
                  </h4>

                  <span>
                    {storyboard.scenes.length} scenes
                  </span>

                </div>

                <div className="scene-list">

                  {storyboard.scenes.map(
                    (scene) => (
                      <div
                        className="scene-card"
                        key={scene.scene_number}
                      >

                        <div className="scene-top">

                          <span className="scene-number">
                            Scene {scene.scene_number}
                          </span>

                          <span className="scene-duration">
                            {scene.duration}s
                          </span>

                        </div>

                        <h3>
                          {scene.title}
                        </h3>

                        <div className="scene-info">

                          <span>
                            📍 {scene.location}
                          </span>

                          <span>
                            👤{" "}
                            {scene.characters.join(", ")}
                          </span>

                        </div>

                        <p className="scene-description">
                          {scene.description}
                        </p>

                        {scene.dialogue && (
                          <div className="scene-dialogue">

                            <strong>
                              Dialogue
                            </strong>

                            <p>
                              {scene.dialogue}
                            </p>

                          </div>
                        )}

                        <div className="visual-prompt">

                          <strong>
                            🎥 Visual Prompt
                          </strong>

                          <p>
                            {scene.visual_prompt}
                          </p>

                        </div>

                      </div>
                    )
                  )}

                </div>

              </div>

            </div>
          )}

        </section>

      </main>

    </div>
  );
}

export default Studio;