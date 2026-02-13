import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_hickory_venn_diagram_v2():

    fig, ax = plt.subplots(figsize=(10, 10))

    fig.patch.set_facecolor('#E6E6E6')
    ax.set_facecolor('#E6E6E6')

    # Circle Definitions
    circle_settings = [
        {'center': (0.35, 0.6), 'radius': 0.35},  # Top Left
        {'center': (0.65, 0.6), 'radius': 0.35},  # Top Right
        {'center': (0.5, 0.35), 'radius': 0.35}   # Bottom
    ]

    # Draw Circles
    for circle in circle_settings:
        c = patches.Circle(
            circle['center'],
            circle['radius'],
            linewidth=6,
            edgecolor='black',
            facecolor='none'
        )
        ax.add_patch(c)

    text_elements = [
        # Top Left (Changed to different Straight-line letters)
        (0.23, 0.69, 'A', 'black', 35),
        (0.17, 0.60, 'E', 'black', 35),
        (0.28, 0.54, 'F', 'blue', 35),  # Kept the blue color logic
        (0.24, 0.78, 'H', 'black', 35),

        # Top Right (Changed to different Curved/Round letters)
        (0.79, 0.73, 'Q', 'black', 35),
        (0.81, 0.64, 'G', 'black', 35),
        (0.72, 0.68, 'D', 'black', 35),
        (0.76, 0.79, 'P', 'black', 35),

        # Bottom (Changed to different Greek Lowercase)
        (0.53, 0.09, 'λ', 'black', 40),
        (0.43, 0.13, 'α', 'black', 40),
        (0.59, 0.19, 'δ', 'black', 40),
        (0.49, 0.23, 'θ', 'green', 40), # Kept green logic

        # Top Intersection (Mixed Straight/Curved)
        (0.53, 0.74, 'K', 'black', 35),
        (0.49, 0.64, 'Y', 'red', 35),   # Kept red logic
        (0.52, 0.57, 'N', 'black', 35),

        # Left Intersection (Greek Uppercase/Straight)
        (0.30, 0.43, 'Σ', 'black', 40),
        (0.38, 0.31, 'Δ', 'black', 40),
        (0.29, 0.34, 'Ξ', 'black', 40),

        # Right Intersection (Greek Curved/Varied)
        (0.69, 0.44, 'ρ', 'black', 40),
        (0.64, 0.31, 'τ', 'black', 40),
        (0.78, 0.38, 'β', 'black', 40),

        # Center (Target - kept as ?, shifted slightly)
        (0.50, 0.46, 'T', 'black', 45)
    ]

    for x, y, char, color, size in text_elements:
        ax.text(
            x, y, char,
            color=color,
            fontsize=size,
            ha='center',
            va='center',
            fontfamily='serif',
            fontweight='bold'
        )

    # Final Formatting
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off')

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    create_hickory_venn_diagram_v2()
