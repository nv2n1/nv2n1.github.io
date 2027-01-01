---
title: "gimprc(5)"
name: "gimprc"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gimprc/"
description: "gimprc – gimp configuration file"
---

<p>gimprc – gimp configuration file</p> <h2>DESCRIPTION</h2>
<p>The <b>gimprc</b> file is a configuration file read by GIMP when it starts up. There are two of these: one system-wide one stored in /etc/gimp/3.0/gimprc and a per-user $XDG_CONFIG_HOME/GIMP/3.2/gimprc which may override system settings.</p>
<p>Comments are introduced by a hash sign (#), and continue until the end of the line. Blank lines are ignored.</p>
<p>The <b>gimprc</b> file associates values with properties. These properties may be set by lisp-like assignments of the form:</p>
<dl> 
 
<dd><b>(</b><i>property-name value</i><b>)</b></dd>
</dl>
<dl> 
<dt>where:</dt> 
 
<dt><i>property-name</i></dt> 
<dd>is one of the property names described below.</dd> 
<dt><i>value</i></dt> 
<dd>is the value the property is to be set to.</dd>
</dl>
<p>Either spaces or tabs may be used to separate the name from the value.</p> <h2>PROPERTIES</h2>
<p>Valid properties and their default values are:</p>

<dl> 
<dt>(temp-path &quot;${gimp_temp_dir}&quot;)</dt> 
<dd> <p>Sets the folder for temporary storage. Files will appear here during the course of running GIMP. Most files will disappear when GIMP exits, but some files are likely to remain, so it is best if this folder not be one that is shared by other users. This is a single folder.</p>  </dd> 
<dt>(swap-path &quot;${gimp_cache_dir}&quot;)</dt> 
<dd> <p>Sets the swap file location. GIMP uses a tile based memory allocation scheme. The swap file is used to quickly and easily swap tiles out to disk and back in. Be aware that the swap file can easily get very large if GIMP is used with large images. Also, things can get horribly slow if the swap file is created on a folder that is mounted over NFS. For these reasons, it may be desirable to put your swap file in &quot;/tmp&quot;. This is a single folder.</p>  </dd> 
<dt>(swap-compression &quot;fast&quot;)</dt> 
<dd> <p>The compression method used for tile data stored in the swap file. This is a string value.</p>  </dd> 
<dt>(num-processors 1)</dt> 
<dd> <p>Sets how many threads GIMP should use for operations that support it. This is an integer value.</p>  </dd> 
<dt>(tile-cache-size 2g)</dt> 
<dd> <p>When the amount of pixel data exceeds this limit, GIMP will start to swap tiles to disk. This is a lot slower but it makes it possible to work on images that wouldn't fit into memory otherwise. If you have a lot of RAM, you may want to set this to a higher value. The integer size can contain a suffix of 'B', 'K', 'M' or 'G' which makes GIMP interpret the size as being specified in bytes, kilobytes, megabytes or gigabytes. If no suffix is specified the size defaults to being specified in bytes.</p>  </dd> 
<dt>(use-opencl no)</dt> 
<dd> <p>When enabled, uses OpenCL for some operations. Possible values are yes and no.</p>  </dd> 
<dt>Specifies the language to use for the user interface. This is a string value.</dt> 
 
<dt>Specifies the language the user interface was previously displayed in. This</dt> 
<dd>is a string value.  </dd> 
<dt>The version of GIMP config files. This is a string value.</dt> 
 
<dt>(interpolation-type cubic)</dt> 
<dd> <p>Sets the level of interpolation used for scaling and other transformations. Possible values are none, linear, cubic, nohalo and lohalo.</p>  </dd> 
<dt>(default-threshold 15)</dt> 
<dd> <p>Tools such as fuzzy-select and bucket fill find regions based on a seed-fill algorithm. The seed fill starts at the initially selected pixel and progresses in all directions until the difference of pixel intensity from the original is greater than a specified threshold. This value represents the default threshold. This is an integer value.</p>  </dd> 
<dt>(plug-in-path &quot;${gimp_dir}/plug-ins:${gimp_plug_in_dir}/plug-ins&quot;)</dt> 
<dd> <p>Sets the plug-in search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(module-path &quot;${gimp_dir}/modules:${gimp_plug_in_dir}/modules&quot;)</dt> 
<dd> <p>Sets the module search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(interpreter-path &quot;${gimp_dir}/interpreters:${gimp_plug_in_dir}/interpreters&quot;)</dt> 
<dd> <p>Sets the interpreter search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(environ-path &quot;${gimp_dir}/environ:${gimp_plug_in_dir}/environ&quot;)</dt> 
<dd> <p>Sets the environ search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(brush-path &quot;${gimp_dir}/brushes:${gimp_data_dir}/brushes&quot;)</dt> 
<dd> <p>Sets the brush search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(brush-path-writable &quot;${gimp_dir}/brushes&quot;)</dt> 
<dd> <p>This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(dynamics-path &quot;${gimp_dir}/dynamics:${gimp_data_dir}/dynamics&quot;)</dt> 
<dd> <p>Sets the dynamics search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(dynamics-path-writable &quot;${gimp_dir}/dynamics&quot;)</dt> 
<dd> <p>This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(mypaint-brush-path &quot;/usr/share/mypaint-data/2.0/brushes:~/.mypaint/brushes&quot;)</dt> 
<dd> <p>Sets the brush search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(mypaint-brush-path-writable &quot;/build/gimp-4YSn1U/gimp-3.2.6/debian/.debhelper/generated/_source/home/.mypaint/brushes&quot;)</dt> 
<dd> <p>This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(pattern-path &quot;${gimp_dir}/patterns:${gimp_data_dir}/patterns&quot;)</dt> 
<dd> <p>Sets the pattern search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(pattern-path-writable &quot;${gimp_dir}/patterns&quot;)</dt> 
<dd> <p>This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(palette-path &quot;${gimp_dir}/palettes:${gimp_data_dir}/palettes&quot;)</dt> 
<dd> <p>Sets the palette search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(palette-path-writable &quot;${gimp_dir}/palettes&quot;)</dt> 
<dd> <p>This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(gradient-path &quot;${gimp_dir}/gradients:${gimp_data_dir}/gradients&quot;)</dt> 
<dd> <p>Sets the gradient search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(gradient-path-writable &quot;${gimp_dir}/gradients&quot;)</dt> 
<dd> <p>This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(tool-preset-path &quot;${gimp_dir}/tool-presets:${gimp_data_dir}/tool-presets&quot;)</dt> 
<dd> <p>Sets the dynamics search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(tool-preset-path-writable &quot;${gimp_dir}/tool-presets&quot;)</dt> 
<dd> <p>This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(font-path &quot;${gimp_dir}/fonts:${gimp_data_dir}/fonts&quot;)</dt> 
<dd> <p>Where to look for fonts in addition to the system-wide installed fonts. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(default-brush &quot;2. Hardness 050&quot;)</dt> 
<dd> <p>Specify a default brush. The brush is searched for in the specified brush path. This is a string value.</p>  </dd> 
<dt>(default-dynamics &quot;Pressure Size&quot;)</dt> 
<dd> <p>Specify a default dynamics. The dynamics is searched for in the specified dynamics path. This is a string value.</p>  </dd> 
<dt>(default-mypaint-brush &quot;Fixme&quot;)</dt> 
<dd> <p>Specify a default MyPaint brush. This is a string value.</p>  </dd> 
<dt>(default-pattern &quot;Pine&quot;)</dt> 
<dd> <p>Specify a default pattern. This is a string value.</p>  </dd> 
<dt>(default-palette &quot;Default&quot;)</dt> 
<dd> <p>Specify a default palette. This is a string value.</p>  </dd> 
<dt>(default-gradient &quot;FG to BG (RGB)&quot;)</dt> 
<dd> <p>Specify a default gradient. This is a string value.</p>  </dd> 
<dt>(default-tool-preset &quot;Current Options&quot;)</dt> 
<dd> <p>Specify a default tool preset. The tool preset is searched for in the specified tool presets path. This is a string value.</p>  </dd> 
<dt>(default-font &quot;Sans-serif&quot;)</dt> 
<dd> <p>Specify a default font. This is a string value.</p>  </dd> 
<dt>(global-brush yes)</dt> 
<dd> <p>When enabled, the selected brush will be used for all tools. Possible values are yes and no.</p>  </dd> 
<dt>(global-dynamics yes)</dt> 
<dd> <p>When enabled, the selected dynamics will be used for all tools. Possible values are yes and no.</p>  </dd> 
<dt>(global-pattern yes)</dt> 
<dd> <p>When enabled, the selected pattern will be used for all tools. Possible values are yes and no.</p>  </dd> 
<dt>(global-palette yes)</dt> 
<dd> <p>When enabled, the selected palette will be used for all tools. Possible values are yes and no.</p>  </dd> 
<dt>(global-gradient yes)</dt> 
<dd> <p>When enabled, the selected gradient will be used for all tools. Possible values are yes and no.</p>  </dd> 
<dt>(global-font yes)</dt> 
<dd> <p>When enabled, the selected font will be used for all tools. Possible values are yes and no.</p>  </dd> 
<dt>(global-expand yes)</dt> 
<dd> <p>When enabled, the selected auto expand layer settings will be used for all tools. Possible values are yes and no.</p>  </dd> 
<dt>(default-image</dt> 
<dd>(width 1920) <br/> (height 1080) <br/> (unit pixels) <br/> (xresolution 300) <br/> (yresolution 300) <br/> (resolution-unit inches) <br/> (image-type rgb) <br/> (precision u8-non-linear) <br/> (color-profile NULL) <br/> (simulation-profile NULL) <br/> (simulation-bpc no) <br/> (simulation-intent relative-colorimetric) <br/> (fill-type background) <br/> (comment &quot;Created with GIMP&quot;)) <p>Sets the default image in the &quot;File/New&quot; dialog. This is a parameter list.</p>  </dd> 
<dt>(default-grid</dt> 
<dd>(style solid) <br/> (fgcolor <br/> (color &quot;R'G'B'A float&quot; 16 &quot;              20077&quot; 0)) <br/> (bgcolor <br/> (color &quot;R'G'B'A float&quot; 16 &quot;  20077  20077  20077  20077&quot; 0)) <br/> (xspacing 10) <br/> (yspacing 10) <br/> (spacing-unit inches) <br/> (xoffset 0) <br/> (yoffset 0) <br/> (offset-unit inches)) <p>Specify a default image grid. This is a parameter list.</p>  </dd> 
<dt>(undo-levels 5)</dt> 
<dd> <p>Sets the minimal number of operations that can be undone. More undo levels are kept available until the undo-size limit is reached. This is an integer value.</p>  </dd> 
<dt>(undo-size 1g)</dt> 
<dd> <p>Sets an upper limit to the memory that is used per image to keep operations on the undo stack. Regardless of this setting, at least as many undo-levels as configured can be undone. The integer size can contain a suffix of 'B', 'K', 'M' or 'G' which makes GIMP interpret the size as being specified in bytes, kilobytes, megabytes or gigabytes. If no suffix is specified the size defaults to being specified in bytes.</p>  </dd> 
<dt>(undo-preview-size large)</dt> 
<dd> <p>Sets the size of the previews in the Undo History. Possible values are tiny, extra-small, small, medium, large, extra-large, huge, enormous and gigantic.</p>  </dd> 
<dt>(plug-in-history-size 10)</dt> 
<dd> <p>How many recently used filters and plug-ins to keep on the Filters menu. This is an integer value.</p>  </dd> 
<dt>(pluginrc-path &quot;${gimp_dir}/pluginrc&quot;)</dt> 
<dd> <p>Sets the pluginrc search path. This is a single filename.</p>  </dd> 
<dt>(layer-previews yes)</dt> 
<dd> <p>Sets whether GIMP should create previews of layers and channels. Previews in the layers and channels dialog are nice to have but they can slow things down when working with large images. Possible values are yes and no.</p>  </dd> 
<dt>(group-layer-previews yes)</dt> 
<dd> <p>Sets whether GIMP should create previews of layer groups. Layer group previews are more expensive than ordinary layer previews. Possible values are yes and no.</p>  </dd> 
<dt>(layer-preview-size medium)</dt> 
<dd> <p>Sets the preview size used for layers and channel previews in newly created dialogs. Possible values are tiny, extra-small, small, medium, large, extra-large, huge, enormous and gigantic.</p>  </dd> 
<dt>(thumbnail-size normal)</dt> 
<dd> <p>Sets the size of the thumbnail shown in the Open dialog. Possible values are none, normal and large.</p>  </dd> 
<dt>(thumbnail-filesize-limit 4M)</dt> 
<dd> <p>The thumbnail in the Open dialog will be automatically updated if the file being previewed is smaller than the size set here. The integer size can contain a suffix of 'B', 'K', 'M' or 'G' which makes GIMP interpret the size as being specified in bytes, kilobytes, megabytes or gigabytes. If no suffix is specified the size defaults to being specified in bytes.</p>  </dd> 
<dt>(color-management</dt> 
<dd>(mode display) <br/> (display-profile-from-gdk no) <br/> (display-rendering-intent relative-colorimetric) <br/> (display-use-black-point-compensation yes) <br/> (display-optimize yes) <br/> (simulation-rendering-intent perceptual) <br/> (simulation-use-black-point-compensation no) <br/> (simulation-optimize yes) <br/> (simulation-gamut-check no) <br/> (out-of-gamut-color <br/> (color &quot;RGBA float&quot; 16 &quot;  20077      20077  20077&quot; 0)) <br/> (show-rgb-u8 no) <br/> (show-hsv no)) <p>Defines the color management behavior. This is a parameter list.</p>  </dd> 
<dt>(save-document-history yes)</dt> 
<dd> <p>Keep a permanent record of all opened and saved files in the Recent Documents list. Possible values are yes and no.</p>  </dd> 
<dt>(quick-mask-color</dt> 
<dd>(color &quot;R'G'B'A float&quot; 16 &quot;  20077           77&quot; 0)) <p>Sets the default quick mask color. The color is specified as opaque GeglColor (any Alpha channel is ignored).</p>  </dd> 
<dt>(import-promote-float no)</dt> 
<dd> <p>Promote imported images to floating point precision. Does not apply to indexed images. Possible values are yes and no.</p>  </dd> 
<dt>(import-promote-dither yes)</dt> 
<dd> <p>When promoting imported images to floating point precision, also add minimal noise in order to distribute color values a bit. Possible values are yes and no.</p>  </dd> 
<dt>(import-add-alpha no)</dt> 
<dd> <p>Add an alpha channel to all layers of imported images. Possible values are yes and no.</p>  </dd> 
<dt>(import-raw-plug-in &quot;&quot;)</dt> 
<dd> <p>Which plug-in to use for importing raw digital camera files. This is a single filename.</p>  </dd> 
<dt>(export-file-type png)</dt> 
<dd> <p>Export file type used by default. Possible values are png, jpg, ora, psd, pdf, tif, bmp and webp.</p>  </dd> 
<dt>(export-color-profile yes)</dt> 
<dd> <p>Export the image's color profile by default. Possible values are yes and no.</p>  </dd> 
<dt>(export-comment yes)</dt> 
<dd> <p>Export the image's comment by default. Possible values are yes and no.</p>  </dd> 
<dt>(export-thumbnail yes)</dt> 
<dd> <p>Export the image's thumbnail by default Possible values are yes and no.</p>  </dd> 
<dt>(export-metadata-exif yes)</dt> 
<dd> <p>Export Exif metadata by default. Possible values are yes and no.</p>  </dd> 
<dt>(export-metadata-xmp yes)</dt> 
<dd> <p>Export XMP metadata by default. Possible values are yes and no.</p>  </dd> 
<dt>(export-metadata-iptc yes)</dt> 
<dd> <p>Export IPTC metadata by default. Possible values are yes and no.</p>  </dd> 
<dt>(export-update-metadata yes)</dt> 
<dd> <p>When enabled, add and update metadata automatically. When disabled, only the minimum necessary metadata changes are made, without changing modification date, synchronizing tags, or updating the software and change history metadata. Possible values are yes and no.</p>  </dd> 
<dt>(debug-policy fatal)</dt> 
<dd> <p>Try generating debug data for bug reporting when appropriate. Possible values are warning, critical, fatal and never.</p>  </dd> 
<dt>(check-updates yes)</dt> 
<dd> <p>Check for availability of GIMP updates through background internet queries. Possible values are yes and no.</p>  </dd> 
<dt>(check-update-timestamp 0)</dt> 
<dd> <p>Timestamp of the last update check. This is an integer value.</p>  </dd> 
<dt>(last-release-timestamp 0)</dt> 
<dd> <p>The timestamp for the last known release date. This is an integer value.</p>  </dd> 
<dt>The comment for the last known release. This is a string value.</dt> 
 
<dt>(last-revision 0)</dt> 
<dd> <p>The last revision number for the release. This is an integer value.</p>  </dd> 
<dt>The last known release version of GIMP as queried from official website. This</dt> 
<dd>is a string value.  </dd> 
<dt>(items-select-method plain-text)</dt> 
<dd> <p>Sets how items are searched and selected from a textual pattern. Possible values are plain-text, regex-pattern and glob-pattern.</p>  </dd> 
<dt>(transparency-size medium-checks)</dt> 
<dd> <p>Sets the size of the checkerboard used to display transparency. Possible values are small-checks, medium-checks and large-checks.</p>  </dd> 
<dt>(transparency-type gray-checks)</dt> 
<dd> <p>Sets the manner in which transparency is displayed in images. Possible values are light-checks, gray-checks, dark-checks, white-only, gray-only, black-only and custom-checks.</p>  </dd> 
<dt>(transparency-custom-color1</dt> 
<dd>(color &quot;R'G'B'A double&quot; 32 &quot;636363636363343776363636363633437763636363636334377      36077&quot; 0)) <p>The first color to use in the transparency checkerboard, when Transparency Type is set to Custom colors. The color is specified as GeglColor.</p>  </dd> 
<dt>(transparency-custom-color2</dt> 
<dd>(color &quot;R'G'B'A double&quot; 32 &quot;232231231231231231331772322312312312312313317723223123123123123133177      36077&quot; 0)) <p>The second color to use in the transparency checkerboard, when Transparency Type is set to Custom colors. The color is specified as GeglColor.</p>  </dd> 
<dt>(snap-distance 8)</dt> 
<dd> <p>This is the distance in pixels where Guide and Grid snapping activates. This is an integer value.</p>  </dd> 
<dt>(marching-ants-speed 200)</dt> 
<dd> <p>Speed of marching ants in the selection outline. This value is in milliseconds (less time indicates faster marching). This is an integer value.</p>  </dd> 
<dt>(resize-windows-on-zoom no)</dt> 
<dd> <p>When enabled, the image window will automatically resize itself when zooming into and out of images. This setting only takes effect in multi-window mode. Possible values are yes and no.</p>  </dd> 
<dt>(resize-windows-on-resize no)</dt> 
<dd> <p>When enabled, the image window will automatically resize itself whenever the physical image size changes. This setting only takes effect in multi-window mode. Possible values are yes and no.</p>  </dd> 
<dt>(default-show-all no)</dt> 
<dd> <p>Show full image content by default. Possible values are yes and no.</p>  </dd> 
<dt>(default-dot-for-dot yes)</dt> 
<dd> <p>When enabled, this will ensure that each pixel of an image gets mapped to a pixel on the screen. Possible values are yes and no.</p>  </dd> 
<dt>(initial-zoom-to-fit yes)</dt> 
<dd> <p>When enabled, this will ensure that the full image is visible after a file is opened, otherwise it will be displayed with a scale of 1:1. Possible values are yes and no.</p>  </dd> 
<dt>(drag-zoom-mode distance)</dt> 
<dd> <p>Whether to zoom based on distance moved or time spent moving, when zooming via dragging the mouse. Possible values are distance and duration.</p>  </dd> 
<dt>(drag-zoom-speed 100)</dt> 
<dd> <p>Adjusts the rate at which dragging the mouse will zoom the canvas, in percentage. This is a float value.</p>  </dd> 
<dt>(cursor-mode tool-crosshair)</dt> 
<dd> <p>Sets the type of mouse pointers to use. Possible values are tool-icon, tool-crosshair and crosshair.</p>  </dd> 
<dt>(cursor-updating yes)</dt> 
<dd> <p>Context-dependent mouse pointers are helpful. They are enabled by default. However, they require overhead that you may want to do without. Possible values are yes and no.</p>  </dd> 
<dt>(show-brush-outline yes)</dt> 
<dd> <p>When enabled, all paint tools will show a preview of the current brush's outline. Possible values are yes and no.</p>  </dd> 
<dt>(snap-brush-outline no)</dt> 
<dd> <p>When enabled, the brush outline will snap to individual dabs while painting. Possible values are yes and no.</p>  </dd> 
<dt>(show-paint-tool-cursor yes)</dt> 
<dd> <p>When enabled, the pointer will be shown over the image while using a paint tool. If both the brush outline and pointer are disabled, the position will be indicated as unobtrusively as possibly. Possible values are yes and no.</p>  </dd> 
<dt>(image-title-format &quot;%D*%f-%p.%i (%t, %o, %L) %wx%h&quot;)</dt> 
<dd> <p>Sets the text to appear in image window titles. This is a format string; certain % character sequences are recognised and expanded as follows:</p> <p>%% literal percent sign <br/> %f bare filename, or &quot;Untitled&quot; <br/> %F full path to file, or &quot;Untitled&quot; <br/> %p PDB image id <br/> %i view instance number <br/> %t image type (RGB, grayscale, indexed) <br/> %z zoom factor as a percentage <br/> %s source scale factor <br/> %d destination scale factor <br/> %Dx expands to x if the image is dirty, the empty string otherwise <br/> %Cx expands to x if the image is clean, the empty string otherwise <br/> %B expands to (modified) if the image is dirty, the empty string otherwise <br/> %A expands to (clean) if the image is clean, the empty string otherwise <br/> %Nx expands to x if the image is export-dirty, the empty string otherwise <br/> %Ex expands to x if the image is export-clean, the empty string otherwise <br/> %l the number of layers <br/> %L the number of layers (long form) <br/> %m memory used by the image <br/> %n the name of the active layer/channel <br/> %P the PDB id of the active layer/channel <br/> %w image width in pixels <br/> %W image width in real-world units <br/> %h image height in pixels <br/> %H image height in real-world units <br/> %M the image size expressed in megapixels <br/> %u unit symbol <br/> %U unit abbreviation <br/> %x the width of the active layer/channel in pixels <br/> %X the width of the active layer/channel in real-world units <br/> %y the height of the active layer/channel in pixels <br/> %Y the height of the active layer/channel in real-world units <br/> %o the name of the image's color profile</p>   </dd> 
<dt>(image-status-format &quot;%n (%m)&quot;)</dt> 
<dd> <p>Sets the text to appear in image window status bars. This is a format string; certain % character sequences are recognised and expanded as follows:</p> <p>%% literal percent sign <br/> %f bare filename, or &quot;Untitled&quot; <br/> %F full path to file, or &quot;Untitled&quot; <br/> %p PDB image id <br/> %i view instance number <br/> %t image type (RGB, grayscale, indexed) <br/> %z zoom factor as a percentage <br/> %s source scale factor <br/> %d destination scale factor <br/> %Dx expands to x if the image is dirty, the empty string otherwise <br/> %Cx expands to x if the image is clean, the empty string otherwise <br/> %B expands to (modified) if the image is dirty, the empty string otherwise <br/> %A expands to (clean) if the image is clean, the empty string otherwise <br/> %Nx expands to x if the image is export-dirty, the empty string otherwise <br/> %Ex expands to x if the image is export-clean, the empty string otherwise <br/> %l the number of layers <br/> %L the number of layers (long form) <br/> %m memory used by the image <br/> %n the name of the active layer/channel <br/> %P the PDB id of the active layer/channel <br/> %w image width in pixels <br/> %W image width in real-world units <br/> %h image height in pixels <br/> %H image height in real-world units <br/> %M the image size expressed in megapixels <br/> %u unit symbol <br/> %U unit abbreviation <br/> %x the width of the active layer/channel in pixels <br/> %X the width of the active layer/channel in real-world units <br/> %y the height of the active layer/channel in pixels <br/> %Y the height of the active layer/channel in real-world units <br/> %o the name of the image's color profile</p>   </dd> 
<dt>(monitor-xresolution 96)</dt> 
<dd> <p>Sets the monitor's horizontal resolution, in dots per inch. If set to 0, forces the X server to be queried for both horizontal and vertical resolution information. This is a float value.</p>  </dd> 
<dt>(monitor-yresolution 96)</dt> 
<dd> <p>Sets the monitor's vertical resolution, in dots per inch. If set to 0, forces the X server to be queried for both horizontal and vertical resolution information. This is a float value.</p>  </dd> 
<dt>(monitor-resolution-from-windowing-system yes)</dt> 
<dd> <p>When enabled, GIMP will use the monitor resolution from the windowing system. Possible values are yes and no.</p>  </dd> 
<dt>(navigation-preview-size medium)</dt> 
<dd> <p>Sets the size of the navigation preview available in the lower right corner of the image window. Possible values are tiny, extra-small, small, medium, large, extra-large, huge, enormous and gigantic.</p>  </dd> 
<dt>(default-view</dt> 
<dd>(show-menubar yes) <br/> (show-statusbar yes) <br/> (show-rulers yes) <br/> (show-scrollbars yes) <br/> (show-selection yes) <br/> (show-layer-boundary yes) <br/> (show-canvas-boundary yes) <br/> (show-guides yes) <br/> (show-grid no) <br/> (show-sample-points yes) <br/> (snap-to-guides yes) <br/> (snap-to-grid no) <br/> (snap-to-canvas no) <br/> (snap-to-path no) <br/> (snap-to-bbox no) <br/> (snap-to-equidistance no) <br/> (padding-mode default) <br/> (padding-color <br/> (color &quot;R'G'B'A float&quot; 16 &quot;  20077  20077  20077  20077&quot; 0)) <br/> (padding-in-show-all no)) <p>Sets the default settings for the image view. This is a parameter list.</p>  </dd> 
<dt>(default-fullscreen-view</dt> 
<dd>(show-menubar yes) <br/> (show-statusbar yes) <br/> (show-rulers yes) <br/> (show-scrollbars yes) <br/> (show-selection yes) <br/> (show-layer-boundary yes) <br/> (show-canvas-boundary yes) <br/> (show-guides yes) <br/> (show-grid no) <br/> (show-sample-points yes) <br/> (snap-to-guides yes) <br/> (snap-to-grid no) <br/> (snap-to-canvas no) <br/> (snap-to-path no) <br/> (snap-to-bbox no) <br/> (snap-to-equidistance no) <br/> (padding-mode default) <br/> (padding-color <br/> (color &quot;R'G'B'A float&quot; 16 &quot;  20077  20077  20077  20077&quot; 0)) <br/> (padding-in-show-all no)) <p>Sets the default settings used when an image is viewed in fullscreen mode. This is a parameter list.</p>  </dd> 
<dt>(activate-on-focus yes)</dt> 
<dd> <p>When enabled, an image will become the active image when its image window receives the focus. This is useful for window managers using &quot;click to focus&quot;. <br/> Possible values are yes and no.</p>  </dd> 
<dt>(space-bar-action pan)</dt> 
<dd> <p>What to do when the space bar is pressed in the image window. Possible values are none, pan and move.</p>  </dd> 
<dt>(zoom-quality high)</dt> 
<dd> <p>There's a tradeoff between speed and quality of the zoomed-out display. Possible values are low and high.</p>  </dd> 
<dt>(use-event-history no)</dt> 
<dd> <p>Bugs in event history buffer are frequent so in case of cursor offset problems turning it off helps. Possible values are yes and no.</p>  </dd> 
<dt>(edit-non-visible no)</dt> 
<dd> <p>When enabled, non-visible layers can be edited as normal. Possible values are yes and no.</p>  </dd> 
<dt>(move-tool-changes-active no)</dt> 
<dd> <p>If enabled, the move tool sets the edited layer or path as active. This used to be the default behavior in older versions. Possible values are yes and no.</p>  </dd> 
<dt>(filter-tool-max-recent 10)</dt> 
<dd> <p>How many recent settings to keep around in filter tools. This is an integer value.</p>  </dd> 
<dt>(filter-tool-use-last-settings no)</dt> 
<dd> <p>Default to the last used settings in filter tools. Possible values are yes and no.</p>  </dd> 
<dt>(trust-dirty-flag no)</dt> 
<dd> <p>When enabled, GIMP will not save an image if it has not been changed since it was opened. Possible values are yes and no.</p>  </dd> 
<dt>(save-device-status yes)</dt> 
<dd> <p>Remember the current tool, pattern, color, and brush across GIMP sessions. Possible values are yes and no.</p>  </dd> 
<dt>(devices-share-tool no)</dt> 
<dd> <p>When enabled, the same tool and tool options will be used for all input devices. No tool switching will occur when the input device changes. Possible values are yes and no.</p>  </dd> 
<dt>(save-session-info yes)</dt> 
<dd> <p>Save the positions and sizes of the main dialogs when GIMP exits. Possible values are yes and no.</p>  </dd> 
<dt>(restore-session yes)</dt> 
<dd> <p>Let GIMP try to restore your last saved session on each startup. Possible values are yes and no.</p>  </dd> 
<dt>(restore-monitor no)</dt> 
<dd> <p>When enabled, GIMP will try to restore windows on the monitor they were open before. When disabled, windows will appear on the currently used monitor. Possible values are yes and no.</p>  </dd> 
<dt>(save-tool-options yes)</dt> 
<dd> <p>Save the tool options when GIMP exits. Possible values are yes and no.</p>  </dd> 
<dt>(can-change-accels no)</dt> 
<dd> <p>When enabled, you can change keyboard shortcuts for menu items by hitting a key combination while the menu item is highlighted. Possible values are yes and no.</p>  </dd> 
<dt>(save-accels yes)</dt> 
<dd> <p>Save changed keyboard shortcuts when GIMP exits. Possible values are yes and no.</p>  </dd> 
<dt>(restore-accels yes)</dt> 
<dd> <p>Restore saved keyboard shortcuts on each GIMP startup. Possible values are yes and no.</p>  </dd> 
<dt>(last-opened-size 10)</dt> 
<dd> <p>How many recently opened image filenames to keep on the File menu. This is an integer value.</p>  </dd> 
<dt>(max-new-image-size 128M)</dt> 
<dd> <p>GIMP will warn the user if an attempt is made to create an image that would take more memory than the size specified here. The integer size can contain a suffix of 'B', 'K', 'M' or 'G' which makes GIMP interpret the size as being specified in bytes, kilobytes, megabytes or gigabytes. If no suffix is specified the size defaults to being specified in bytes.</p>  </dd> 
<dt>(toolbox-color-area yes)</dt> 
<dd> <p>Show the current foreground and background colors in the toolbox. Possible values are yes and no.</p>  </dd> 
<dt>(toolbox-foo-area no)</dt> 
<dd> <p>Show the currently selected brush, pattern and gradient in the toolbox. Possible values are yes and no.</p>  </dd> 
<dt>(toolbox-image-area no)</dt> 
<dd> <p>Show the currently active image in the toolbox. Possible values are yes and no.</p>  </dd> 
<dt>(toolbox-wilber yes)</dt> 
<dd> <p>Show the GIMP mascot at the top of the toolbox. Possible values are yes and no.</p>  </dd> 
<dt>(toolbox-groups yes)</dt> 
<dd> <p>Use a single toolbox button for grouped tools. Possible values are yes and no.</p>  </dd> 
<dt>(theme-path &quot;${gimp_dir}/themes:${gimp_data_dir}/themes&quot;)</dt> 
<dd> <p>Sets the theme search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(theme &quot;Default&quot;)</dt> 
<dd> <p>The name of the theme to use. This is a string value.</p>  </dd> 
<dt>(theme-color-scheme dark)</dt> 
<dd> <p>Chooses the color scheme variant of the theme. Possible values are light, gray, dark and system.</p>  </dd> 
<dt>(override-theme-icon-size no)</dt> 
<dd> <p>Override theme-set icon sizes. Possible values are yes and no.</p>  </dd> 
<dt>(custom-icon-size medium)</dt> 
<dd> <p>The size of the icons to use. Possible values are small, medium, large and huge.</p>  </dd> 
<dt>(viewables-follow-theme no)</dt> 
<dd> <p>Use theme colors for preview Possible values are yes and no.</p>  </dd> 
<dt>(icon-theme-path &quot;${gimp_dir}/icons:${gimp_data_dir}/icons&quot;)</dt> 
<dd> <p>Sets the icon theme search path. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(icon-theme &quot;Default&quot;)</dt> 
<dd> <p>The name of the icon theme to use. This is a string value.</p>  </dd> 
<dt>(prefer-symbolic-icons yes)</dt> 
<dd> <p>When enabled, symbolic icons will be preferred if available. Possible values are yes and no.</p>  </dd> 
<dt>(font-relative-size 1)</dt> 
<dd> <p>Tweak font size of the graphical interface. This is a float value.</p>  </dd> 
<dt>(use-help yes)</dt> 
<dd> <p>When enabled, pressing F1 will open the help browser. Possible values are yes and no.</p>  </dd> 
<dt>(show-help-button yes)</dt> 
<dd> <p>When enabled, dialogs will show a help button that gives access to the related help page. Without this button, the help page can still be reached by pressing F1. Possible values are yes and no.</p>  </dd> 
<dt>(help-locales &quot;&quot;)</dt> 
<dd> <p>Specifies the language preferences used by the help system. This is a colon-separated list of language identifiers with decreasing priority. If empty, the language is taken from the user's locale setting. This is a string value.</p>  </dd> 
<dt>(help-browser web-browser)</dt> 
<dd> <p>Sets the browser used by the help system. Possible values are gimp and web-browser.</p>  </dd> 
<dt>(action-history-size 100)</dt> 
<dd> <p>The maximum number of actions saved in history. This is an integer value.</p>  </dd> 
<dt>(user-manual-online no)</dt> 
<dd> <p>When enabled, the online user manual will be used by the help system. Otherwise the locally installed copy is used. Possible values are yes and no.</p>  </dd> 
<dt>(user-manual-online-uri &quot;https://docs.gimp.org/3.2&quot;)</dt> 
<dd> <p>The location of the online user manual. This is used if 'user-manual-online' is enabled. This is a string value.</p>  </dd> 
<dt>(dock-window-hint utility)</dt> 
<dd> <p>The window type hint that is set on dock windows and the toolbox window. This may affect the way your window manager decorates and handles these windows. Possible values are normal, utility and keep-above.</p>  </dd> 
<dt>(cursor-handedness right)</dt> 
<dd> <p>Sets the handedness for cursor positioning. Possible values are left and right.</p>  </dd> 
<dt>(custom-title-bar no)</dt> 
<dd> <p>Merge menu and title bar (client-side decoration) Possible values are yes and no.</p>  </dd> 
<dt>(playground-npd-tool no)</dt> 
<dd> <p>Enable the N-Point Deformation tool. Possible values are yes and no.</p>  </dd> 
<dt>(playground-seamless-clone-tool no)</dt> 
<dd> <p>Enable the Seamless Clone tool. Possible values are yes and no.</p>  </dd> 
<dt>(playground-paint-select-tool no)</dt> 
<dd> <p>Enable the Paint Select tool. Possible values are yes and no.</p>  </dd> 
<dt>(playground-use-list-box no)</dt> 
<dd> <p>Use the new GtkListBox widget for simple lists. Possible values are yes and no.</p>  </dd> 
<dt>(show-welcome-dialog yes)</dt> 
<dd> <p>Show a welcome dialog when GIMP starts. Possible values are yes and no.</p>  </dd> 
<dt>(color-profile-policy ask)</dt> 
<dd> <p>What to do when opening a file with an embedded ICC color profile. Possible values are ask, keep, convert-builtin and convert-preferred.</p>  </dd> 
<dt>(metadata-rotation-policy ask)</dt> 
<dd> <p>How to handle &quot;Orientation&quot; metadata when opening a file. Possible values are ask, keep and rotate.</p>  </dd> 
<dt>Sets the default folder path for all color profile file dialogs. This is a</dt> 
<dd>single filename.  </dd> 
<dt>(image-convert-profile-intent relative-colorimetric)</dt> 
<dd> <p>Sets the default rendering intent for the 'Convert to Color Profile' dialog. Possible values are perceptual, relative-colorimetric, saturation and absolute-colorimetric.</p>  </dd> 
<dt>(image-convert-profile-black-point-compensation yes)</dt> 
<dd> <p>Sets the default 'Black Point Compensation' state for the 'Convert to Color Profile' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(image-convert-precision-layer-dither-method none)</dt> 
<dd> <p>Sets the default layer dithering method for the 'Convert Precision' dialog. Possible values are none, floyd-steinberg, bayer, random, random-covariant, add, add-covariant, xor, xor-covariant, blue-noise and blue-noise-covariant.</p>  </dd> 
<dt>(image-convert-precision-text-layer-dither-method none)</dt> 
<dd> <p>Sets the default text layer dithering method for the 'Convert Precision' dialog. Possible values are none, floyd-steinberg, bayer, random, random-covariant, add, add-covariant, xor, xor-covariant, blue-noise and blue-noise-covariant.</p>  </dd> 
<dt>(image-convert-precision-channel-dither-method none)</dt> 
<dd> <p>Sets the default channel dithering method for the 'Convert Precision' dialog. Possible values are none, floyd-steinberg, bayer, random, random-covariant, add, add-covariant, xor, xor-covariant, blue-noise and blue-noise-covariant.</p>  </dd> 
<dt>(image-convert-indexed-palette-type generate)</dt> 
<dd> <p>Sets the default palette type for the 'Convert to Indexed' dialog. Possible values are generate, web, mono and custom.</p>  </dd> 
<dt>(image-convert-indexed-max-colors 256)</dt> 
<dd> <p>Sets the default maximum number of colors for the 'Convert to Indexed' dialog. <br/> This is an integer value.</p>  </dd> 
<dt>(image-convert-indexed-remove-duplicates yes)</dt> 
<dd> <p>Sets the default 'Remove duplicate colors' state for the 'Convert to Indexed' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(image-convert-indexed-dither-type none)</dt> 
<dd> <p>Sets the default dithering type for the 'Convert to Indexed' dialog. Possible values are none, fs, fs-lowbleed and fixed.</p>  </dd> 
<dt>(image-convert-indexed-dither-alpha no)</dt> 
<dd> <p>Sets the default 'Dither alpha' state for the 'Convert to Indexed' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(image-convert-indexed-dither-text-layers no)</dt> 
<dd> <p>Sets the default 'Dither text layers' state for the 'Convert to Indexed' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(image-resize-fill-type transparent)</dt> 
<dd> <p>Sets the default fill type for the 'Canvas Size' dialog. Possible values are foreground, background, cielab-middle-gray, white, transparent and pattern.</p>  </dd> 
<dt>(image-resize-layer-set none)</dt> 
<dd> <p>Sets the default set of layers to resize for the 'Canvas Size' dialog. Possible values are none, all, image-sized and visible.</p>  </dd> 
<dt>(image-resize-resize-text-layers no)</dt> 
<dd> <p>Sets the default 'Resize text layers' state for the 'Canvas Size' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(layer-new-name &quot;Layer&quot;)</dt> 
<dd> <p>Sets the default layer name for the 'New Layer' dialog. This is a string value.</p>  </dd> 
<dt>(layer-new-mode normal)</dt> 
<dd> <p>Sets the default mode for the 'New Layer' dialog. Possible values are normal-legacy, dissolve, behind-legacy, multiply-legacy, screen-legacy, overlay-legacy, difference-legacy, addition-legacy, subtract-legacy, darken-only-legacy, lighten-only-legacy, hsv-hue-legacy, hsv-saturation-legacy, hsl-color-legacy, hsv-value-legacy, divide-legacy, dodge-legacy, burn-legacy, hardlight-legacy, softlight-legacy, grain-extract-legacy, grain-merge-legacy, color-erase-legacy, overlay, lch-hue, lch-chroma, lch-color, lch-lightness, normal, behind, multiply, screen, difference, addition, subtract, darken-only, lighten-only, hsv-hue, hsv-saturation, hsl-color, hsv-value, divide, dodge, burn, hardlight, softlight, grain-extract, grain-merge, vivid-light, pin-light, linear-light, hard-mix, exclusion, linear-burn, luma-darken-only, luma-lighten-only, luminance, color-erase, erase, merge, split, pass-through, replace, overwrite and anti-erase.</p>  </dd> 
<dt>(layer-new-blend-space auto)</dt> 
<dd> <p>Sets the default blend space for the 'New Layer' dialog. Possible values are auto, rgb-linear, rgb-non-linear, lab and rgb-perceptual.</p>  </dd> 
<dt>(layer-new-composite-space auto)</dt> 
<dd> <p>Sets the default composite space for the 'New Layer' dialog. Possible values are auto, rgb-linear, rgb-non-linear, lab and rgb-perceptual.</p>  </dd> 
<dt>(layer-new-composite-mode auto)</dt> 
<dd> <p>Sets the default composite mode for the 'New Layer' dialog. Possible values are auto, union, clip-to-backdrop, clip-to-layer and intersection.</p>  </dd> 
<dt>(layer-new-opacity 1)</dt> 
<dd> <p>Sets the default opacity for the 'New Layer' dialog. This is a float value.</p>  </dd> 
<dt>(layer-new-fill-type transparent)</dt> 
<dd> <p>Sets the default fill type for the 'New Layer' dialog. Possible values are foreground, background, cielab-middle-gray, white, transparent and pattern.</p>  </dd> 
<dt>(layer-resize-fill-type transparent)</dt> 
<dd> <p>Sets the default fill type for the 'Layer Boundary Size' dialog. Possible values are foreground, background, cielab-middle-gray, white, transparent and pattern.</p>  </dd> 
<dt>(layer-add-mask-type white)</dt> 
<dd> <p>Sets the default mask for the 'Add Layer Mask' dialog. Possible values are white, black, alpha, alpha-transfer, selection, copy and channel.</p>  </dd> 
<dt>(layer-add-mask-invert no)</dt> 
<dd> <p>Sets the default 'invert mask' state for the 'Add Layer Mask' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(layer-add-mask-edit-mask yes)</dt> 
<dd> <p>Sets the default 'edit mask' state for the 'Add Layer Mask' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(layer-merge-type expand-as-necessary)</dt> 
<dd> <p>Sets the default merge type for the 'Merge Visible Layers' dialog. Possible values are expand-as-necessary, clip-to-image, clip-to-bottom-layer and flatten-image.</p>  </dd> 
<dt>(layer-merge-active-group-only yes)</dt> 
<dd> <p>Sets the default 'Active group only' for the 'Merge Visible Layers' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(layer-merge-discard-invisible no)</dt> 
<dd> <p>Sets the default 'Discard invisible' for the 'Merge Visible Layers' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(channel-new-name &quot;Channel&quot;)</dt> 
<dd> <p>Sets the default channel name for the 'New Channel' dialog. This is a string value.</p>  </dd> 
<dt>(channel-new-color</dt> 
<dd>(color &quot;R'G'B'A float&quot; 16 &quot;               77&quot; 0)) <p>Sets the default color and opacity for the 'New Channel' dialog. The color is specified as opaque GeglColor (any Alpha channel is ignored).</p>  </dd> 
<dt>(path-new-name &quot;Path&quot;)</dt> 
<dd> <p>Sets the default path name for the 'New Path' dialog. This is a string value.</p>  </dd> 
<dt>Sets the default folder path for the 'Export Path' dialog. This is a single</dt> 
<dd>filename.  </dd> 
<dt>(path-export-active-only yes)</dt> 
<dd> <p>Sets the default 'Export the selected paths' state for the 'Export Path' dialog. Possible values are yes and no.</p>  </dd> 
<dt>Sets the default folder path for the 'Import Path' dialog. This is a single</dt> 
<dd>filename.  </dd> 
<dt>(path-import-merge no)</dt> 
<dd> <p>Sets the default 'Merge imported paths' state for the 'Import Path' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(path-import-scale no)</dt> 
<dd> <p>Sets the default 'Scale imported paths to fit size' state for the 'Import Path' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(selection-feather-radius 5)</dt> 
<dd> <p>Sets the default feather radius for the 'Feather Selection' dialog. This is a float value.</p>  </dd> 
<dt>(selection-feather-edge-lock yes)</dt> 
<dd> <p>Sets the default 'Selected areas continue outside the image' setting for the 'Feather Selection' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(selection-grow-radius 1)</dt> 
<dd> <p>Sets the default grow radius for the 'Grow Selection' dialog. This is a float value.</p>  </dd> 
<dt>(selection-shrink-radius 1)</dt> 
<dd> <p>Sets the default shrink radius for the 'Shrink Selection' dialog. This is a float value.</p>  </dd> 
<dt>(selection-shrink-edge-lock no)</dt> 
<dd> <p>Sets the default 'Selected areas continue outside the image' setting for the 'Shrink Selection' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(selection-border-radius 5)</dt> 
<dd> <p>Sets the default border radius for the 'Border Selection' dialog. This is a float value.</p>  </dd> 
<dt>(selection-border-style smooth)</dt> 
<dd> <p>Sets the default border style for the 'Border Selection' dialog. Possible values are hard, smooth and feathered.</p>  </dd> 
<dt>(selection-border-edge-lock no)</dt> 
<dd> <p>Sets the default 'Selected areas continue outside the image' setting for the 'Border Selection' dialog. Possible values are yes and no.</p>  </dd> 
<dt>(fill-options</dt> 
<dd>(style fg-color) <br/> (custom-style solid-color) <br/> (antialias yes) <br/> (feather no) <br/> (feather-radius 10)) <p>The default fill options for the fill dialogs. This is a parameter list.</p>  </dd> 
<dt>(stroke-options</dt> 
<dd>(style fg-color) <br/> (custom-style solid-color) <br/> (antialias yes) <br/> (feather no) <br/> (feather-radius 10) <br/> (method line) <br/> (width 6) <br/> (unit pixels) <br/> (cap-style butt) <br/> (join-style miter) <br/> (miter-limit 10) <br/> (dash-offset 0) <br/> (dash-info 0) <br/> (emulate-brush-dynamics no)) <p>The default stroke options for the stroke dialogs. This is a parameter list.</p>  </dd> 
<dt>(fractalexplorer-path &quot;${gimp_dir}/fractalexplorer:${gimp_data_dir}/fractalexplorer&quot;)</dt> 
<dd> <p>Where to search for fractals used by the Fractal Explorer plug-in. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(gfig-path &quot;${gimp_dir}/gfig:${gimp_data_dir}/gfig&quot;)</dt> 
<dd> <p>Where to search for Gfig figures used by the Gfig plug-in. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(gflare-path &quot;${gimp_dir}/gflare:${gimp_data_dir}/gflare&quot;)</dt> 
<dd> <p>Where to search for gflares used by the GFlare plug-in. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(gimpressionist-path &quot;${gimp_dir}/gimpressionist:${gimp_data_dir}/gimpressionist&quot;)</dt> 
<dd> <p>Where to search for data used by the Gimpressionist plug-in. This is a colon-separated list of folders to search.</p>  </dd> 
<dt>(script-fu-path &quot;${gimp_dir}/scripts:${gimp_data_dir}/scripts&quot;)</dt> 
<dd> <p>This path will be searched for scripts when the Script-Fu plug-in is run. This is a colon-separated list of folders to search.</p>  </dd>
</dl> <h2>PATH EXPANSION</h2>
<p>Strings of type PATH are expanded in a manner similar to <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1). Specifically: tilde (~) is expanded to the user's home directory. Note that the bash feature of being able to refer to other user's home directories by writing ~userid/ is not valid in this file.</p>
<p>${variable} is expanded to the current value of an environment variable. There are a few variables that are pre-defined:</p>
<dl> 
<dt><i>gimp_dir</i></dt> 
<dd>The personal gimp directory which is set to the value of the environment variable GIMP3_DIRECTORY or to $XDG_CONFIG_HOME/GIMP/3.2.</dd> 
<dt><i>gimp_data_dir</i></dt> 
<dd>Base for paths to shareable data, which is set to the value of the environment variable GIMP3_DATADIR or to the compiled-in default value /usr/share/gimp/3.0.</dd> 
<dt><i>gimp_plug_in_dir</i></dt> 
<dd>Base to paths for architecture-specific plug-ins and modules, which is set to the value of the environment variable GIMP3_PLUGINDIR or to the compiled-in default value /usr/lib/x86_64-linux-gnu/gimp/3.0.</dd> 
<dt><i>gimp_sysconf_dir</i></dt> 
<dd>Path to configuration files, which is set to the value of the environment variable GIMP3_SYSCONFDIR or to the compiled-in default value /etc/gimp/3.0.</dd> 
<dt><i>gimp_cache_dir</i></dt> 
<dd>Path to cached files, which is set to the value of the environment variable GIMP3_CACHEDIR or to the system default for per-user cached files.</dd> 
<dt><i>gimp_temp_dir</i></dt> 
<dd>Path to temporary files, which is set to the value of the environment variable GIMP3_TEMPDIR or to the system default for temporary files.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/gimp/3.0/gimprc</i></dt> 
<dd>System-wide configuration file</dd> 
<dt><i>$XDG_CONFIG_HOME/GIMP/3.2/gimprc</i></dt> 
<dd>Per-user configuration file  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1)</p>
