# Kestrel studio film

The contact background is a 12-second silent studio study of Ouadie's Kestrel Ember mechanical CAD. The left model shows the assembled exterior. The second model shows the same housing from its service side with the rear enclosure and rear service items removed. It retains the print geometry, optical parts, reference electronics, wiring and brackets from [the supplied assembly](../workbench/kestrel-ember.blend). This is an engineering visualization.

The two models turn under rectangular light sources along a closed 288-frame camera path. The current edit reframes the original mechanical assembly after the earlier macro view cut off portions of the housing and electronics. It has three native compositions.

| Stage | Camera frame | Placement |
| --- | --- | --- |
| Phone, up to 680 CSS pixels | 720 × 960 | The service side sits above the contact copy and the assembled head below it. |
| Desktop and tablet | 1440 × 810 | The two complete models flank the contact heading with open space for text. |
| Wide displays, from 2200 CSS pixels | 2160 × 640 | A panoramic camera keeps the models visible when the film spans a wide, shallow section. |

Each WebP poster comes from the first decoded frame of its corresponding H.264 file. Only the matching film downloads when visible and motion is allowed. The top transition uses the measured curve of [Austin Julio Broughton’s contact section](https://austinjbroughton.com/#contact). Its center is at the top edge with the sides 2.75% of the page width lower, subject to a 9–72 px limit. The darker lower sweep meets the footer.

## Visual references

- [Real Virtual Studio’s product films](https://realvirtual.studio/product-visuals) use close-up studies to reveal details of camera, mechanical and engineered products.
- [Poly Haven’s CC0 Story Studio 01](https://polyhaven.com/a/story_studio_01) provided a reference for broad softbox highlights and subtle warm fill. All lighting here is constructed in Blender.
- The front and service-side arrangement uses Ouadie's supplied local CAD. All shipped frames were rendered for this portfolio in Blender.

## Rebuild

Run from the portfolio root with Blender 5.3, Python 3 and FFmpeg on the path. Pass separate output directories for each aspect ratio. They can be outside the repository.

```powershell
blender -b --factory-startup --disable-autoexec -P art-source/contact-film/render.py -- "$env:TEMP/kestrel-studio-landscape"
python art-source/contact-film/encode.py "$env:TEMP/kestrel-studio-landscape"
blender -b --factory-startup --disable-autoexec -P art-source/contact-film/render.py -- "$env:TEMP/kestrel-studio-portrait" portrait
python art-source/contact-film/encode.py "$env:TEMP/kestrel-studio-portrait" portrait
blender -b --factory-startup --disable-autoexec -P art-source/contact-film/render.py -- "$env:TEMP/kestrel-studio-panorama" panorama
python art-source/contact-film/encode.py "$env:TEMP/kestrel-studio-panorama" panorama
```

Append `preview` to the Blender command for four smaller proof frames. The encoder checks all 288 filenames, writes a 24 fps H.264 video with fast-start metadata, creates the WebP poster and decodes the final video to check its integrity. The website uses the files in [contact-media](../../public/assets/contact-media/).
