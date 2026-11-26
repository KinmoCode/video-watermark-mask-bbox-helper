# Video Watermark Mask Bounding-Box Helper

Zero-dependency Python utility to calculate exact pixel `(x, y, w, h)` masks and frame-area ratios for corner timestamps, AI video export badges, and vertical `9:16` / widescreen `16:9` MP4/MOV clips so localized temporal inpainting touches `< 2.5%` of each frame.

Clean MP4, MOV, and WebM clips directly in your browser with audio passthrough at **[Free Video Watermark Remover](https://freevideowatermarkremover.com/)**:
- **Online AI Video Watermark Remover (MP4 / MOV / WebM)**: https://freevideowatermarkremover.com/

## Usage

```bash
python3 bbox_mask.py bottom_right_1080p
python3 bbox_mask.py vertical_shorts_1080x1920
```

## License
MIT
