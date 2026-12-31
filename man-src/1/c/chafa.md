---

title: "chafa(1)"
name: "chafa"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chafa/"
description: "chafa – Character art facsimile generator"
---

<p>chafa – Character art facsimile generator</p> <h2>SYNOPSIS</h2>
<pre><code>chafa [OPTION...] [IMAGE...]</code></pre><h2>DESCRIPTION</h2>
<p><b>chafa</b> is a command-line utility that converts image data, including animated GIFs, into graphics formats or ANSI/Unicode character art suitable for display in a terminal. It has broad feature support, allowing it to be used on devices ranging from historical teleprinters to modern terminal emulators and everything in between.</p>
<p>You can specify one or more input files, but the default behavior is slightly different with multiple files; for instance, animations will not loop forever when there is more than one input file.</p> <h2>GENERAL OPTIONS</h2>
<p><b>--files </b><b></b><i>path</i></p>
<p>Read a list of paths to process from <i>path</i>, or '-' for stdin. The paths must be separated by newlines.</p><p>Can be specified multiple times. Any additional paths on the command line will be processed last.</p> <p><b>--files0 </b><b></b><i>path</i></p>
<p>Read a list of paths to process from <i>path</i>, or '-' for stdin. The paths must be separated by NUL bytes. This is more robust if your file system allows newlines in filenames (as POSIX does). Useful in conjunction with other tools that support it, e.g.:</p><p><b>find . -type f -print0 | chafa --files0 -</b></p>
<p>Can be specified multiple times. Any additional paths on the command line will be processed last.</p> <p><b>-h, --help</b></p>
<p>Show a brief help text.</p>
<p><b>--probe </b><b></b><i>arg</i></p>
<p>Probe terminal's capabilities and wait for response [auto, on, off]. A positive real number denotes the maximum time to wait for a response, in seconds. Defaults to 5.0.</p>
<p><b>--probe-mode </b><b></b><i>mode</i></p>
<p>How to probe the terminal [any, ctty, stdio]. &quot;Any&quot; is the default and will probe by any means available. &quot;Ctty&quot; will probe the controlling tty, usually /dev/tty, which is useful when chafa is part of a pipeline. This may block if done in the background. &quot;Stdio&quot; will only consider standard input/output.</p>
<p><b>--version</b></p>
<p>Show version, feature and copyright information.</p> <h2>OUTPUT ENCODING</h2>
<p><b>-f, --format </b><b></b><i>format</i></p>
<p>Set output format; one of [iterm, kitty, sixels, symbols]. The default is iterm, kitty or sixels if the connected terminal supports one of these, falling back to symbols (&quot;ANSI art&quot;) otherwise.</p>
<p><b>-O </b><b></b><i>num</i><b>, --optimize </b><b></b><i>num</i></p>
<p>Compress the output by using control sequences intelligently [0-9]. 0 disables, 9 enables every available optimization. Defaults to 5, except for when used with &quot;-c none&quot;, where it defaults to 0.</p>
<p><b>--relative </b><b></b><i>bool</i></p>
<p>Use relative cursor positioning [on, off]. When on, control sequences will be used to position images relative to the cursor. When off, newlines will be used to separate rows instead for e.g. 'less -R' interop. Defaults to off.</p>
<p><b>--passthrough </b><b></b><i>mode</i></p>
<p>Graphics protocol passthrough [auto, none, screen, tmux]. Used to show pixel graphics from within multiplexers. Defaults to auto, which will enable passthrough if the Kitty terminal is detected along with one of the supported multiplexers. Other combinations must be enabled manually; use with the -f option to select the appropriate graphics protocol.</p>
<p><b>--polite </b><b></b><i>bool</i></p>
<p>Polite mode [on, off]. Inhibits escape sequences that on rare occasions may confuse the terminal or other programs. Defaults to off.</p> <h2>SIZE AND LAYOUT</h2>
<p><b>--align </b><b></b><i>ALIGN</i></p>
<p>Align images in viewport. The following alignments are understood: left, right, top, bottom, hcenter, vcenter, center. Two orthogonal alignments can be separated by a comma, e.g. &quot;center,right&quot;. The meaning of &quot;center&quot; depends on context, and defaults to &quot;hcenter&quot; if ambiguous. &quot;center,center&quot; will center along both axes.</p><p>Centering vertically makes sense when used together with &quot;--clear&quot;, or possibly as part of a scheme where the cursor is pre-positioned at the top-left corner of the view, or a subview when used with &quot;--relative on&quot;.</p> <p><b>-C </b><b></b><i>bool</i><b>, --center </b><b></b><i>bool</i></p>
<p>Center images horizontally in the view [on, off]. Defaults to off. This option is deprecated; use &quot;--align center&quot; instead.</p>
<p><b>--clear</b></p>
<p>Clear screen before processing each file.</p>
<p><b>--exact-size </b><b></b><i>mode</i></p>
<p>Try to match the input's size exactly [auto, on, off]. When on, this will override other sizing options and produce output images at the exact pixel size of the inputs. In auto mode, scaling will be avoided (in exchange for padding) if the output size is equal to or slightly bigger than the input. When off, padding will never be added, and the image is scaled to fit the containing cell extent. Defaults to auto.</p>
<p><b>--fit-width</b></p>
<p>Fit images to the view's width, potentially exceeding its height.</p>
<p><b>--font-ratio </b><b></b><i>width</i><b>/</b><b></b><i>height</i></p>
<p>Target font's width/height ratio. Can be specified as a real number or a fraction. Defaults to 1/2. This will only be applied in symbol mode.</p>
<p><b>--grid </b><b></b><i>cols</i><b>x</b><b></b><i>rows</i></p>
<p>Lay out images in a grid of <i>cols</i> columns and <i>rows</i> rows per screenful. Either <i>cols</i> or <i>rows</i> may be omitted, e.g. --grid 4 or --grid x4, in which case cell allocations will be approximately square. If &quot;auto&quot; is specified, dimensions will be picked automatically.</p>
<p><b>-g</b></p>
<p>Alias for &quot;--grid auto&quot;.</p>
<p><b>--label </b><b></b><i>bool</i></p>
<p>Labeling [on, off]. When this is enabled, each image will be labeled with its filename. Defaults to off.</p>
<p><b>-l</b></p>
<p>Alias for &quot;--label on&quot;.</p>
<p><b>--margin-bottom </b><b></b><i>num</i></p>
<p>When terminal size is detected, reserve at least this many rows at the bottom as a safety margin. Can be used to prevent images from scrolling out. Defaults to 1.</p>
<p><b>--margin-right </b><b></b><i>num</i></p>
<p>When terminal size is detected, reserve at least this many columns on the right-hand side as a safety margin. Defaults to 0.</p>
<p><b>--scale </b><b></b><i>num</i></p>
<p>Scale image, respecting terminal's maximum dimensions. 1.0 approximates original pixel dimensions. Specify &quot;max&quot; to use all available space. Defaults to 1.0 for pixel graphics and 4.0 for symbols.</p>
<p><b>-s </b><b></b><i>width</i><b>x</b><b></b><i>height</i><b>, --size </b><b></b><i>width</i><b>x</b><b></b><i>height</i></p>
<p>Set maximum output image dimensions in columns and rows. By default this will be equal to the view size (see --view-size).</p>
<p><b>--stretch</b></p>
<p>Stretch image to fit output dimensions; ignore aspect. Implies --scale max.</p>
<p><b>--view-size </b><b></b><i>width</i><b>x</b><b></b><i>height</i></p>
<p>Set the view size in columns and rows. By default this will be the size of your terminal, or 80x25 if size detection fails. If one dimension is omitted (by providing a size of e.g. 80x or x25), it will be set to a reasonable approximation of infinity.</p> <h2>ANIMATION AND TIMING</h2>
<p><b>--animate </b><b></b><i>bool</i></p>
<p>Whether to allow animation [on, off]. Defaults to on. When off, will show a still frame from each animation.</p>
<p><b>-d, --duration </b><b></b><i>seconds</i></p>
<p>Time to show each file, in seconds. Defaults to zero for still images and for animations when multiple files are specified. If a single animation is specified, defaults to infinite, or &quot;inf&quot;. Animations will always be played through at least once, even if duration is e.g. zero. See the &quot;Duration&quot; section for more.</p>
<p><b>--speed </b><b></b><i>speed</i></p>
<p>Set the speed animations will play at. This can be either a unitless multiplier (fractions are allowed), or a real number followed by &quot;fps&quot; to apply a specific framerate.</p>
<p><b>--watch</b></p>
<p>Watch a single input file, redisplaying it whenever its contents change. Will run until manually interrupted or, if --duration is set, until it expires.</p> <h2>COLORS AND PROCESSING</h2>
<p><b>--bg </b><b></b><i>color</i></p>
<p>Background color of display (color name or hex). Partially transparent input will be blended with this color. Color names are based on those provided with X.Org. Defaults to black, or the terminal's default background color when probing is enabled (see --probe).</p>
<p><b>-c </b><b></b><i>mode</i><b>, --colors </b><b></b><i>mode</i></p>
<p>Set output color mode; one of [none, 2, 8, 16/8 16, 240, 256, full]. The 240-color mode is recommended over the 256-color one, since the lower 16 colors are unreliable and tend to differ between terminals. 16-color mode will use aixterm extensions to produce 16 foreground and background colors. The 16/8 mode allows for 8 colors plus another &quot;bright&quot; 8 colors in the foreground implemented with the &quot;bold&quot; escape sequence. 2-color mode will only emit the ANSI codes for reverse color and attribute reset, while &quot;none&quot; will emit no escape sequences at all.</p><p>In sixel mode, &quot;full&quot; will dynamically generate a 256-color palette for each image or animation frame. The other modes refer to built-in palettes. &quot;none&quot; and &quot;2&quot; are interchangeable and will use the specified foreground/background colors (see --fg and --bg).</p>
<p>If left unspecified, an optimal default will be chosen based on the current environment.</p> <p><b>--color-extractor </b><b></b><i>extractor</i></p>
<p>Method for extracting color from an area; one of [average, median]. Median normally produces crisper output, while average may perform better on noisy images. Defaults to average.</p>
<p><b>--color-space </b><b></b><i>cs</i></p>
<p>Color space used for quantization; one of [rgb, din99d]. Defaults to rgb, which is faster but less accurate.</p>
<p><b>--dither </b><b></b><i>type</i></p>
<p>Type of dithering to apply during quantization. One of [none, ordered, diffusion, noise]. &quot;Bayer&quot; is a synonym for &quot;ordered&quot;, and &quot;fs&quot; (Floyd-Steinberg) is a synonym for &quot;diffusion&quot;. Defaults to &quot;noise&quot; in sixel mode, otherwise &quot;none&quot;.</p>
<p><b>--dither-grain </b><b></b><i>width</i><b>x</b><b></b><i>height</i></p>
<p>Dimensions of grain used when dithering. Specified as width x height, where each can be one of [1, 2, 4, 8] pixels. One character cell is by definition 8 pixels across in both dimensions. Defaults to 4x4 in symbol mode and 1x1 in sixel mode.</p>
<p><b>--dither-intensity </b><b></b><i>intensity</i></p>
<p>Intensity of dithering pattern. Ranges from 0.0 to infinity, with 1.0 considered neutral. Lower values tend to reduce the amount of dithering done, while higher values increase it. In practice, values higher than 10.0 are unlikely to produce useful results.</p>
<p><b>--fg </b><b></b><i>color</i></p>
<p>Foreground color of display (color name or hex). Together with the background color specified by --bg, this specifies the terminal's palette in color modes 2 and none. Color names are based on those provided with X.Org. Defaults to white, or the terminal's default foreground color when probing is enabled (see --probe).</p>
<p><b>--invert</b></p>
<p>Invert video. For display with bright backgrounds in color modes 2 and none. Swaps --fg and --bg.</p>
<p><b>-p </b><b></b><i>bool</i><b>, --preprocess </b><b></b><i>bool</i></p>
<p>Image preprocessing [on, off]. Defaults to on with 16 colors or lower, off otherwise. This enhances colors and contrast prior to conversion, which can be useful in low-color modes.</p>
<p><b>-t </b><b></b><i>threshold</i><b>, --threshold </b><b></b><i>threshold</i></p>
<p>Threshold above which full transparency will be used [0.0 - 1.0]. Setting this to 0.0 will render a blank image, while a value of 1.0 will replace any transparency with the background color (configurable with --bg).</p> <h2>RESOURCE ALLOCATION</h2>
<p><b>--threads </b><b></b><i>num</i></p>
<p>Maximum number of CPU threads to use. If left unspecified or negative, this will equal available CPU cores.</p>
<p><b>-w </b><b></b><i>num</i><b>, --work </b><b></b><i>num</i></p>
<p>How hard to work in terms of CPU and memory [1-9]. 1 is the cheapest, 9 is the most accurate. Defaults to 5.</p> <h2>EXTRA OPTIONS FOR SYMBOL ENCODING</h2>
<p><b>--fg-only</b></p>
<p>Leave the background color untouched. This produces character-cell output using foreground colors only, and will avoid resetting or inverting the colors.</p>
<p><b>--fill </b><b></b><i>symbols</i></p>
<p>Specify character symbols to use for fill/gradients. Defaults to none. Usage is similar to that of --symbols; see below.</p>
<p><b>--glyph-file </b><b></b><i>file</i></p>
<p>Load glyph information from file, which can be any font file supported by FreeType (TTF, PCF, etc). The glyph outlines will replace any existing outlines, including builtins. Useful in symbol mode for custom font support or for improving quality with a specific font. Note that this only makes sense if the output terminal is using a matching font. Can be specified multiple times.</p>
<p><b>--symbols </b><b></b><i>symbols</i></p>
<p>Specify character symbols to employ in final output. See below for full usage and a list of symbol classes.</p> <h2>EXIT STATUS</h2>
<p><b>chafa</b> will return 0 on success, 1 on partial failure or 2 on complete failure (including when invoked with no arguments).</p>
<table> <tr> <td><i>Status</i></td> <td><i>Meaning</i></td> </tr> <tr> <td>0</td> <td>Success</td> </tr> <tr> <td>1</td> <td>Some files failed to display</td> </tr> <tr> <td>2</td> <td>All files failed to display</td> </tr>
</table>
 <h2>SYMBOLS</h2>
<p>Accepted classes for --symbols and --fill are [all, none, space, solid, stipple, block, border, diagonal, dot, quad, half, hhalf, vhalf, inverted, braille, technical, geometric, ascii, legacy, sextant, wedge, wide, narrow]. Some symbols belong to multiple classes, e.g. diagonals are also borders.</p>
<p>You can add specific characters with the letter &quot;u&quot; followed by a hexadecimal code point, e.g. &quot;ue080&quot;, or a range of code points by separating the first and last index by &quot;..&quot;, e.g. &quot;u100..u200&quot;.</p>
<p>Symbol sets can also be specified as a string of UTF-8 characters in square brackets, e.g. [abcd]. To include a closing bracket in the set, escape it with a backslash.</p>
<p>You can specify a list of classes separated by commas, or prefix them with + and - to add or remove symbols relative to the existing set. The ordering is significant.</p>
<p>The default symbol set is block+border+space-wide-inverted for all modes except &quot;none&quot;, which uses block+border+space-wide (including inverse symbols).</p> <h2>DURATION</h2>
<p>In order to accommodate both interactive use and batch processing, an animation's duration is determined according to a few simple rules:</p>

<p>1.If one or more <b>--duration</b> arguments are present, the final instance is respected and applied to every file.</p>

<p>2.Otherwise, if there's a controlling terminal attached (indicating there's an interactive session), and only a single file argument is provided, and that file is an animation, it will have infinite duration.</p>

<p>3.Otherwise (no controlling terminal, multiple files, file is a still image), duration will be zero, causing animations to play once and then stop.</p> <h2>EXAMPLES</h2>
<p><b>chafa in.gif</b></p>
<p>Show a potentially animated GIF image in the terminal. If this is an animation, it will run until the user generates an interrupt (typically ctrl-c). All parameters will be autodetected based on the current environment.</p>
<p><b>chafa -c full -s 200 in.gif</b></p>
<p>Like the above, but force truecolor output that is 200 characters wide and calculate the height preserving the aspect of the original image.</p>
<p><b>chafa -c 16 --color-space din99d --symbols -dot in.jpg</b></p>
<p>Generate 16-color output with perceptual color picking and avoid using dot symbols.</p>
<p><b>chafa -c none --symbols block+border-solid in.png</b></p>
<p>Generate uncolored output using block and border symbols, but avoid the solid block symbol.</p> <h2>FURTHER READING</h2>
<p>See the <b>Chafa homepage</b>[1] for more information.</p> <h2>AUTHOR</h2>
<p>Written by <b>Hans Petter Jansson</b>[2] &lt;hpj@hpjansson.org&gt;.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Chafa homepage</dd>
</dl>
<p>https://hpjansson.org/chafa/</p>
<dl> 
<dt> 2.</dt> 
<dd>Hans Petter Jansson</dd>
</dl>
<p>https://hpjansson.org/</p>
