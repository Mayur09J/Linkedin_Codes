# LinkedIn Projects & Posts

This repository is the main place to store the code, visualizations, and LinkedIn post text for each project shared on LinkedIn.

## Repository structure

```text
LinkedIn/
├── README.md
├── post-template/
│   ├── README.md
│   └── linkedin-post.md
└── posts/
    └── 01-nearest-neighbour-3d/
        ├── README.md
        ├── linkedin-post.md
        ├── animation.html
        ├── requirements.txt
        └── src/
            └── nearest_neighbor.py
```

## Add a new LinkedIn post

1. Create a new folder inside `posts/`, using the next number and a short topic name.
2. Copy the files from `post-template/` into that folder.
3. Add the code, notebook, images, animation, or other project files for that post.
4. Add the final LinkedIn caption to `linkedin-post.md`.
5. Update this README's post list.

## Posts

- [01 — 3D Nearest Neighbour](posts/01-nearest-neighbour-3d/README.md): Python 1-NN classification with a 3D Euclidean-distance visualization.
