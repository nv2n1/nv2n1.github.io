---
title: "rgbgfx(1)"
name: "rgbgfx"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rgbgfx/"
description: "rgbgfx – Game Boy graphics converter"
---

<p><code>rgbgfx</code> – Game Boy graphics converter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rgbgfx</code></td> <td>[<code>-CmhOuVwXYZ</code>] [<code>-v</code> [<code>-v</code> ...]] [<code>-a</code> <var>attrmap</var> | <code>-A</code>] [<code>-B</code> <var>color</var>] [<code>-b</code> <var>base_ids</var>] [<code>-c</code> <var>pal_spec</var>] [<code>--color</code> <var>when</var>] [<code>-d</code> <var>depth</var>] [<code>-i</code> <var>input_tiles</var>] [<code>-L</code> <var>slice</var>] [<code>-l</code> <var>base_pal</var>] [<code>-N</code> <var>nb_tiles</var>] [<code>-n</code> <var>nb_pals</var>] [<code>-o</code> <var>out_file</var>] [<code>-p</code> <var>pal_file</var> | <code>-P</code>] [<code>-q</code> <var>pal_map</var> | <code>-Q</code>] [<code>-r</code> <var>width</var>] [<code>-s</code> <var>nb_colors</var>] [<code>-t</code> <var>tilemap</var> | <code>-T</code>] [<code>-W</code> <var>warning</var>] [<code>-x</code> <var>quantity</var>] <var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>rgbgfx</code> program converts PNG images into data suitable for display on the Game Boy and Game Boy Color, or vice-versa.</p>
<p>The main function of <code>rgbgfx</code> is to divide the input PNG into 8×8 pixel <i>squares</i>, convert each of those squares into 1bpp or 2bpp tile data, and save all of the tile data in a file. It also has options to generate a tile map, attribute map, and/or palette set as well; more on that and how the conversion process can be tweaked below.</p> <h2>ARGUMENTS</h2>
<p><code>rgbgfx</code> accepts the usual short and long options, such as <code>-V</code> and <code>--version</code>. Options later in the command line override those set earlier, except for when duplicate options are considered an error. Options can be abbreviated as long as the abbreviation is unambiguous: <code>--verb</code> is <code>--verbose</code>, but <code>--ver</code> is invalid because it could also be <code>--version</code>.</p>
<p>Unless otherwise noted, passing ‘<code>-</code>’ (a single dash) as a file name makes <code>rgbgfx</code> use standard input (for input files) or standard output (for output files). To suppress this behavior, and open a file in the current directory actually called ‘<code>-</code>’, pass ‘<code>./-</code>’ instead. Using standard input or output for more than one file in a single command may produce unexpected results.</p>
<p><code>rgbgfx</code> accepts decimal, hexadecimal, octal, and binary for numeric option arguments. Decimal numbers are written as usual; hexadecimal numbers must be prefixed with either ‘<code>$</code>’ or ‘<code>0x</code>’; octal numbers must be prefixed with either ‘<code>&amp;</code>’ or ‘<code>0o</code>’; and binary numbers must be prefixed with either ‘<code>%</code>’ or ‘<code>0b</code>’. (The prefixes ‘<code>$</code>’ and ‘<code>&amp;</code>’ will likely need escaping or quoting to avoid being interpreted by the shell.) Leading zeros (after the base prefix, if any) are accepted, and letters are not case-sensitive. For example, all of these are equivalent: ‘<code>42</code>’, ‘<code>042</code>’, ‘<code>0x2A</code>’, ‘<code>0X2A</code>’, ‘<code>0x2a</code>’, ‘<code>&amp;52</code>’, ‘<code>0o52</code>’, ‘<code>0O052</code>’, ‘<code>0b00101010</code>’, ‘<code>0B101010</code>’.</p>
<p>The following options are accepted:</p>
<dl> 
<dt><code>-a</code> <var>attrmap</var>, <code>--attr-map</code> <var>attrmap</var></dt> 
<dd>Generate an attribute map, which is a file containing tile “attributes”. For each square of the input image, its corresponding attribute map byte contains the mirroring bits (if <code>-m</code> was specified), the bank bit (see <code>-N</code>), and the palette index. See <a href="https://gbdev.io/pandocs/Tile_Maps#bg-map-attributes-cgb-mode-only">Pan Docs</a> for the individual bytes' format. The output is written just like the tile map (see <code>-t</code>), follows the same order (<code>-Z</code>), and has the same size.</dd> 
<dt><code>-A</code>, <code>--auto-attr-map</code></dt> 
<dd>Same as <code>-a</code> <var>base_path</var>.attrmap (see Automatic output paths).</dd> 
<dt><code>-B</code> <var>color</var>, <code>--background-color</code> <var>color</var></dt> 
<dd>Set a background color to be omitted from output. Colors are accepted in ‘<code>#rgb</code>’ or ‘<code>#rrggbb</code>’ format, or as ‘<code>transparent</code>’. Input tiles which are entirely the specified background color are ignored and will not be output in tile data file. The tilemap, atrribute map, or palette map files <i>will</i> use placeholder values where background tiles were. If a background color is specified, it cannot be used within tiles which are not ignored.</dd> 
<dt><code>-b</code> <var>base_ids</var>, <code>--base-tiles</code> <var>base_ids</var></dt> 
<dd>Set the base IDs for tile map output. <var>base_ids</var> should be one or two numbers between 0 and 255, separated by a comma; they are for bank 0 and bank 1 respectively. Both default to 0.</dd> 
<dt><code>-C</code>, <code>--color-curve</code></dt> 
<dd>Modifies the color palettes (whether they are generated from the input image or taken from an input palette specification) with a color curve mimicking the Game Boy Color's screen. This adjusts the <i>absolute</i> RGB color values so that the <i>perceived</i> colors, when displayed on Game Boy Color hardware (or an emulator with an accurate display filter), will look like the original colors as displayed on a backlit computer screen. Note that GBC displays can look very different depending on the ambient light and their exact hardware model, so this color curve is only a &quot;best effort&quot;.</dd> 
<dt><code>-c</code> <var>pal_spec</var>, <code>--colors</code> <var>pal_spec</var></dt> 
<dd>Use the specified color palettes instead of having <code>rgbgfx</code> automatically determine some. <var>pal_spec</var> can be one of the following: <dl> 
<dt><b>inline palette spec</b></dt> 
<dd>If <var>pal_spec</var> begins with a hash character ‘<code>#</code>’, it is treated as an inline palette specification. It should contain a comma-separated list of hexadecimal colors, each beginning with a hash. Colors are accepted in ‘<code>#rgb</code>’ or ‘<code>#rrggbb</code>’ format. To leave one or more gaps in the palette, ‘<code>#none</code>’ can be used instead of any color. Palettes must be separated by a colon or semicolon (the latter may require quoting to avoid special handling by the shell), and spaces are allowed around colons, semicolons and commas; trailing commas and semicolons are allowed. See EXAMPLES for an example of an inline palette specification.</dd> 
<dt><b>embedded palette spec</b></dt> 
<dd>If <var>pal_spec</var> is the case-insensitive word <code>embedded</code>, then the first four colors of the input PNG's embedded palette are used. It is an error if the PNG is not indexed, or if colors other than these 4 are used. (This is different from the default behavior of indexed PNGs, as then unused entries in the embedded palette are ignored, whereas they are not with <code>-c</code> <code>embedded</code>).</dd> 
<dt><b>DMG palette spec</b></dt> 
<dd>If <var>pal_spec</var> starts with case-insensitive <code>dmg=</code>, then the following two-digit hexadecimal number specifies four grayscale DMG color indexes. The number functions like the DMG's $FF47 <b>BGP</b> register (see <a href="https://gbdev.io/pandocs/Palettes.html">Pan Docs</a> for more information): the low two bits 0-1 specify which gray shade goes in color index 0, the next two bits 2-3 specify which gray shade goes in color index 1, and so on. Gray shade 0 is the lightest (white), 3 is the darkest (black). If <var>pal_spec</var> is the case-insensitive word <code>dmg</code>, then it acts like <code>dmg=E4</code>, i.e. the darkest gray will end up in color index 0, and so on. The same gray shade cannot go in two color indexes. To specify a DMG palette, the input PNG must have all its colors in shades of gray, without any transparent colors.</dd> 
<dt><b>automatic palette generation</b></dt> 
<dd>If <var>pal_spec</var> is the case-insensitive word <code>auto</code>, then a palette is automatically generated using the procedure described in PALETTE GENERATION. This is the default behavior if <code>-c</code> was not specified.</dd> 
<dt><b>external palette spec</b></dt> 
<dd>Otherwise, <var>pal_spec</var> is assumed to be an external palette specification. The expected format is ‘<code>format:path</code>’, where <var>path</var> is a path to a file (‘<code>-</code>’ is not treated specially), which will be processed according to the <var>format</var>. See PALETTE SPECIFICATION FORMATS for a list of formats and their descriptions.</dd> </dl> </dd> 
<dt><code>--color</code> <var>when</var></dt> 
<dd>Specify when to highlight warning and error messages with color: ‘<code>always</code>’, ‘<code>never</code>’, or ‘<code>auto</code>’. ‘<code>auto</code>’ determines whether to use colors based on the ‘<code><a href="https://no-color.org/">NO_COLOR</a></code>’ or ‘<code><a href="https://force-color.org/">FORCE_COLOR</a></code>’ environment variables, or whether the output is to a TTY.</dd> 
<dt><code>-d</code> <var>depth</var>, <code>--depth</code> <var>depth</var></dt> 
<dd>Set the bit depth of the output tile data, in bits per pixel (bpp), either 1 or 2 (the default). This changes how tile data is output, and the maximum number of colors per palette (2 and 4 respectively).</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print help text for the program and exit. (Help text wraps to the value of the <code>COLUMNS</code> environment variable if that is defined as nonzero; or else to the console window width if output is to a TTY.)</dd> 
<dt><code>-i</code> <var>input_tiles</var>, <code>--input-tileset</code> <var>input_tiles</var></dt> 
<dd>Use the specified input tiles in addition to having <code>rgbgfx</code> automatically determine some. The input tiles will always be first in the <code>-o</code> image output, and will always get the first IDs in the <code>-t</code> tilemap output. <var>input_tiles</var> must contain 1bpp or 2bpp tile data (whichever matches the <code>-d</code> option used here), as could be previously generated with the <code>-o</code> option. <p>If the <code>-o</code> option is also specified, then the input tiles will be assigned the first tile IDs, and any tiles from the input image that are not in the input tileset will be assigned subsequent IDs. But if the <code>-o</code> option is <i>not</i> specified, then the tile map can <i>only</i> use tiles from the input tileset. Using <code>-o</code> with <code>-i</code> is useful if you want to precisely control the tile IDs of its tile map. Using <code>-i</code> alone is more useful if you want several images to use a subset of shared tiles.</p> <p>If the image will use more than one color palette, it is <i>strongly</i> advised to generate the palette set along with the input tile data, and pass <code>-c</code> <code>gbc:</code><var>input_palette</var> along with <code>-i</code> <var>input_tiles</var>. This is because <code>rgbgfx</code> might not generate the same palette set for this image as it did for its input tileset.</p> <p>See EXAMPLES for examples of how to use this option.</p> <p>This option is ignored in REVERSE MODE.</p> </dd> 
<dt><code>-L</code> <var>slice</var>, <code>--slice</code> <var>slice</var></dt> 
<dd>Only process a given rectangle of the image. This is useful for example if the input image is a sheet of some sort, and you want to convert each cel individually. The default is to process the whole image as-is. <p><var>slice</var> must be formatted as ‘<code><var>X</var>,<var>Y</var>:<var>W</var>,<var>H</var></code>’: two comma-separated number pairs, separated by a colon. Whitespace is allowed around all punctuation. The first number pair specifies the X and Y coordinates of the top-left pixel that will be processed (anything above it or to its left will be ignored). The second number pair specifies how many tiles to process horizontally and vertically, respectively.</p> <p><code>-L</code> <b>is ignored in reverse mode</b>, no padding is inserted.</p> </dd> 
<dt><code>-l</code> <var>base_pal</var>, <code>--base-palette</code> <var>base_pal</var></dt> 
<dd>Set the base ID for attribute map and palette map output. <var>base_pal</var> should be a number between 0 and 255. It defaults to 0.</dd> 
<dt><code>-m</code>, <code>--mirror-tiles</code></dt> 
<dd>Deduplicate tiles that are horizontally and/or vertically symmetrical mirror images of each other. Only one of each unique tile will be saved in the tile data file, with mirror images counting as duplicates. Useful with a tile map and attribute map together (see <code>-a</code> and <code>-t</code>) to keep track of the duplicated tiles and the dimension(s) mirrored. Implies <code>-u</code>. Equivalent to <code>-XY</code>.</dd> 
<dt><code>-N</code> <var>nb_tiles</var>, <code>--nb-tiles</code> <var>nb_tiles</var></dt> 
<dd>Set a maximum number of tiles that can be placed in each VRAM bank. <var>nb_tiles</var> should be one or two numbers between 0 and 256, separated by a comma; if the latter is omitted, it defaults to 0. Setting either number to 0 prevents any tiles from being output in that bank. <p>If more tiles are generated than can fit in the two banks combined, <code>rgbgfx</code> will abort. If <code>-N</code> is not specified, no limit will be set on the amount of tiles placed in bank 0, and tiles will not be placed in bank 1.</p> </dd> 
<dt><code>-n</code> <var>nb_pals</var>, <code>--nb-palettes</code> <var>nb_pals</var></dt> 
<dd>Abort if more than <var>nb_pals</var> palettes are generated. This may not be more than 256. <p>Note that attribute map output only has 3 bits for the palette ID, so a limit higher than 8 may yield incomplete data unless relying on a palette map (see <code>-q</code>).</p> </dd> 
<dt><code>-O</code>, <code>--group-outputs</code></dt> 
<dd>Sets the ‘base path’ to be the output tile data path from <code>-o</code> instead of the input image path (see Automatic output paths).</dd> 
<dt><code>-o</code> <var>out_file</var>, <code>--output</code> <var>out_file</var></dt> 
<dd>Output the tile data in native 2bpp format or in 1bpp (depending on <code>-d</code>) to this file.</dd> 
<dt><code>-p</code> <var>pal_file</var>, <code>--palette</code> <var>pal_file</var></dt> 
<dd>Output the image's palette set to this file.</dd> 
<dt><code>-P</code>, <code>--auto-palette</code></dt> 
<dd>Same as <code>-p</code> <var>base_path</var>.pal (see Automatic output paths).</dd> 
<dt><code>-q</code> <var>pal_map</var>, <code>--palette-map</code> <var>pal_map</var></dt> 
<dd>Output the image's palette map to this file. This is useful if the input image contains more than 8 palettes, as the attribute map only contains the lower 3 bits of the palette indices.</dd> 
<dt><code>-Q</code>, <code>--auto-palette-map</code></dt> 
<dd>Same as <code>-q</code> <var>base_path</var>.palmap (see Automatic output paths).</dd> 
<dt><code>-r</code> <var>width</var>, <code>--reverse</code> <var>width</var></dt> 
<dd>Switches <code>rgbgfx</code> into “<b>reverse</b>” mode. In this mode, instead of converting a PNG image into Game Boy data, <code>rgbgfx</code> will attempt to reverse the process, and render Game Boy data into an image. See REVERSE MODE below for details. <p><var>width</var> is the width of the image to generate, in tiles. <code>-r</code> <code>-0</code> chooses a width to make the image as square as possible. This is useful if you do not know the original width.</p> </dd> 
<dt><code>-s</code> <var>nb_colors</var>, <code>--palette-size</code> <var>nb_colors</var></dt> 
<dd>Specify how many colors each palette contains, including the transparent one if any. <var>nb_colors</var> cannot be more than ‘<code>1 &lt;&lt; <var>depth</var></code>’ (see <code>-d</code>).</dd> 
<dt><code>-t</code> <var>tilemap</var>, <code>--tilemap</code> <var>tilemap</var></dt> 
<dd>Generate a file of tile indices. For each square of the input image, its corresponding tile map byte contains the index of the associated tile in the tile data file. The IDs wrap around from 255 back to 0, and do not include the bank bit; use <code>-a</code> for that. Useful in combination with <code>-u</code> and/or <code>-m</code> to keep track of duplicate tiles.</dd> 
<dt><code>-T</code>, <code>--auto-tilemap</code></dt> 
<dd>Same as <code>-t</code> <var>base_path</var>.tilemap (see Automatic output paths).</dd> 
<dt><code>-u</code>, <code>--unique-tiles</code></dt> 
<dd>Deduplicate identical tiles. Only one of each unique tile will be saved in the tile data file. Useful with a tile map (see <code>-t</code>) to keep track of the duplicated tiles. <p>Note that if this option is enabled, no guarantee is made on the order in which tiles are output; while it <i>should</i> be consistent across identical runs of a given <code>rgbgfx</code> release, the same is not true for different releases.</p> </dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print the version of the program and exit.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Be verbose. The verbosity level is increased by one each time the flag is specified, with each level including the previous: <ol> <li>Print the <code>rgbgfx</code> configuration before taking actions.</li> <li>Print a notice before significant actions.</li> <li>Print some of the actions' intermediate results.</li> <li>Print some internal debug information.</li> <li>Print detailed internal information.</li> </ol> The verbosity level does not go past 6. <p>Note that verbose output is only intended to be consumed by humans, and may change without notice between RGBDS releases; relying on those for scripts is not advised.</p> </dd> 
<dt><code>-W</code> <var>warning</var>, <code>--warning</code> <var>warning</var></dt> 
<dd>Set warning flag <var>warning</var>. A warning message will be printed if <var>warning</var> is an unknown warning flag. See the DIAGNOSTICS section for a list of warnings.</dd> 
<dt><code>-w</code></dt> 
<dd>Disable all warning output, even when turned into errors.</dd> 
<dt><code>-X</code>, <code>--mirror-x</code></dt> 
<dd>Deduplicate tiles that are horizontally symmetrical mirror images of each other across the X axis. Implies <code>-u</code>.</dd> 
<dt><code>-x</code> <var>quantity</var>, <code>--trim-end</code> <var>quantity</var></dt> 
<dd>Do not output the last <var>quantity</var> tiles to the tile data file; no other output is affected. This is useful for trimming “filler” / blank squares at the end of an image. If fewer than <var>quantity</var> tiles would have been emitted, the file will be empty. <p>Note that this is done <i>after</i> deduplication if <code>-u</code> was enabled, so you probably don't want to use this option in combination with <code>-u</code>. Note also that the tiles that don't get output will not count towards <code>-N</code>'s limit.</p> </dd> 
<dt><code>-Y</code>, <code>--mirror-y</code></dt> 
<dd>Deduplicate tiles that are vertically symmetrical mirror images of each other across the Y axis. Implies <code>-u</code>.</dd> 
<dt><code>-Z</code>, <code>--columns</code></dt> 
<dd>Read squares from the PNG in column-major order (column by column), instead of the default row-major order (line by line). This primarily affects tile map and attribute map output, although it may also change generated tile data and palettes.</dd> 
<dt>@<var>at_file</var></dt> 
<dd>Read more options and arguments from a file, as if its contents were given on the command line. Arguments are separated by whitespace or newlines. Lines starting with a hash sign (‘<code>#</code>’) are considered comments and ignored. <p>No shell processing is performed, such as wildcard or variable expansion. There is no support for escaping or quoting whitespace to be included in arguments. The standard ‘<code>--</code>’ to stop option processing also disables at-file processing. Note that while ‘<code>--</code>’ can be used <i>inside</i> an at-file, it only disables option processing within that at-file, and processing continues in the parent scope.</p> <p>See At-files below for an explanation of how this can be useful.</p> </dd>
</dl> <h3>At-files</h3>
<p>In a given project, many images are to be converted with different flags. The traditional way of solving this problem has been to specify the different flags for each image in the Makefile or build script; this can be inconvenient, as it centralizes all those flags away from the images they concern.</p>
<p>To avoid these drawbacks, you can use “at-files”: any command-line argument that begins with an at sign (‘<code>@</code>’) is interpreted as one, as documented above. At-files can be stored right next to the corresponding image, for example:</p>

<p><code>$ rgbgfx -o image.2bpp -t image.tilemap @image.flags image.png</code></p>
<p>This will read additional flags from the file ‘<code>image.flags</code>’, which could contain, for example, ‘<code>-b 128</code>’ to specify a base offset for the image's tiles. The above command could be generated from the following <a href="/docs/linux/man/1-make/">make</a>(1) rule:</p> <pre>%.2bpp %.tilemap: %.flags %.png
        rgbgfx -o $*.2bpp -t $*.tilemap @$*.flags $*.png</pre> <h2>PALETTE SPECIFICATION FORMATS</h2>
<p>The following formats are supported:</p>
<dl> 
<dt><code>act</code></dt> 
<dd><a href="https://www.adobe.com/devnet-apps/photoshop/fileformatashtml/#50577411_pgfId-1070626">Adobe Photoshop color table</a>.</dd> 
<dt><code>aco</code></dt> 
<dd><a href="https://www.adobe.com/devnet-apps/photoshop/fileformatashtml/#50577411_pgfId-1055819">Adobe Photoshop color swatch</a>.</dd> 
<dt><code>gbc</code></dt> 
<dd>A GBC palette memory dump, as emitted by <code>rgbgfx</code> <code>-p</code>. Useful to force several images to share the same palette.</dd> 
<dt><code>gpl</code></dt> 
<dd><a href="https://docs.gimp.org/2.10/en/gimp-concepts-palettes.html">GIMP palette</a>.</dd> 
<dt><code>hex</code></dt> 
<dd>Plaintext lines of hexadecimal colors in ‘<code>rrggbb</code>’ format.</dd> 
<dt><code>png</code></dt> 
<dd>An image of square color swatches, with each row defining the colors for one palette. Color swatches can be any square size.</dd> 
<dt><code>psp</code></dt> 
<dd><a href="https://www.selapa.net/swatches/colors/fileformats.php#psp_pal">Paint Shop Pro palette</a>.</dd>
</dl>
<p>If you wish for another format to be supported, please open an issue (see BUGS below) or contact us, and supply a few sample files.</p> <h2>PALETTE GENERATION</h2>
<p><code>rgbgfx</code> must generate palettes from the colors in the input image, unless <code>-c</code> was used; in that case, the provided palettes will be used. <b>If the order of colors in the palettes is important to you</b>, for example because you want to use palette swaps, please use <code>-c</code> to specify the palette explicitly.</p>
<p>First, if the image contains <i>any</i> transparent pixel, color #0 of <i>all</i> palettes will be allocated to it. This is done <b>even if palettes were explicitly specified using</b> <code>-c</code>; then the specification only covers color #1 onwards. (If you do not want this, ask your image editor to remove the alpha channel.)</p>
<p>After generating palettes, <code>rgbgfx</code> sorts colors within those palettes using the following rules:</p>
<ul> <li>If the PNG file internally contains a palette (often dubbed an “indexed” PNG), then colors in each output palette will be sorted according to their order in the PNG's palette. Any unused entries will be ignored, and only the first entry is considered if there are any duplicates. (If you want a given color to appear more than once, or an unused color to appear at all, you should specify the palettes explicitly instead using <code>-c</code>; <code>-c</code> <code>embedded</code> may be appropriate.)</li> <li>Otherwise, if the PNG only contains shades of gray, they will be categorized into as many “bins” as there are colors per palette, and the palette is set to these bins. The darkest gray will end up in bin #0, and so on; note that this is the opposite of the RGB method below. This is equivalent to having specified a DMG palette of <code>-c</code> <code>dmg=E4</code>. If two distinct grays end up in the same bin, the RGB method is used instead. <p>Be careful that <code>rgbgfx</code> is picky about what it considers “grays”: the red, green, and blue components of each color must <i>all</i> be <i>exactly</i> the same.</p> </li> <li>If none of the above apply, colors are sorted from lightest (first) to darkest (last). The definition of luminance that <code>rgbgfx</code> uses is “ <math> <mrow><mn>2126</mn><mo>×</mo><mi fontstyle="italic">red</mi><mo>+</mo><mn>7152</mn><mo>×</mo><mi fontstyle="italic">green</mi><mo>+</mo><mn>722</mn><mo>×</mo><mi fontstyle="italic">blue</mi></mrow> </math> ”.</li>
</ul>
<p>Note that the “indexed” behavior depends on an internal detail of how the PNG is saved, specifically its ‘<code>PLTE</code>’ chunk. Since few image editors (such as GIMP) expose that detail, this behavior is only kept for compatibility and should be considered deprecated.</p>
<p>It turns out that palette generation is an NP-complete problem known as &quot;pagination&quot;, so <code>rgbgfx</code> does not attempt to find the optimal solution, but instead uses an &quot;overload-and-remove&quot; heuristic to find a good one in a reasonable amount of time. (There are no guarantees about how this algorithm will generate palettes, apart from the constraints documented above.) It is possible to compute the optimal solution externally (using a solver, for example), and then provide it to <code>rgbgfx</code> via <code>-c</code>.</p> <h2>OUTPUT FILES</h2>
<p>All files output by <code>rgbgfx</code> are binary files, and designed to follow the Game Boy and Game Boy Color's native formats. What follows is succinct descriptions of those formats, including <code>rgbgfx</code>-specific details. For more complete, beginner-friendly descriptions of the native formats with illustrations, please check out <a href="https://gbdev.io/pandocs/Graphics">Pan Docs</a>.</p> <h3>Tile data</h3>
<p>Tile data is output like a binary dump of VRAM, with no padding between tiles. Each tile is 16 bytes, 2 per row of 8 pixels; the bits of color IDs are split into each byte (or “bitplane”). The leftmost pixel's color ID is stored in the two bytes' most significant bits, and the rightmost pixel's color ID in their least significant bits.</p>
<p>When the bit depth (<code>-d</code>) is set to 1, the most significant bitplane (second byte) of each row, being all zeros, is simply not output.</p> <h3>Palette data</h3>
<p>Palette data is output like a dump of palette memory. Each color is written as GBC-native little-endian RGB555, with the unused bit 15 set to 0. There is no padding between colors, nor between palettes; however, empty colors in the palettes are output as 0xFFFF. For example, if 5 palettes are generated with <code>-s</code> <code>4</code>, the palette data file will be <math> <mrow><mn>2</mn><mo>×</mo><mn>4</mn><mo>×</mo><mn>5</mn><mo>=</mo><mn>40</mn></mrow> </math> bytes long, even if some palettes contain less than 3 colors. Note that <code>-n</code> only caps how many palettes are generated (and thus this file's size), but fewer may be generated still.</p> <h3>Tile map data</h3>
<p>A tile map is an array of tile IDs, with one byte per tile ID. The first byte always corresponds to the ID of the tile in top-left corner of the input image; the second byte is either the ID of the tile to its right (by default), or below it (with <code>-Z</code>); and so on, continuing in the same direction. Rows / columns (respectively) are stored consecutively, with no padding.</p> <h3>Attribute map data</h3>
<p>Attribute maps mirror the format of tile maps, like on the GBC, especially the order in which bytes are output. The contents of individual bytes follows the GBC's native format:</p>
<table> <tr> <td>Bit 7</td> <td>BG-to-OAM Priority</td> <td>Set to 0</td> </tr> <tr> <td>Bit 6</td> <td>Vertical Flip</td> <td>0=Normal, 1=Mirror vertically</td> </tr> <tr> <td>Bit 5</td> <td>Horizontal Flip</td> <td>0=Normal, 1=Mirror horizontally</td> </tr> <tr> <td>Bit 4</td> <td>Not used</td> <td>Set to 0</td> </tr> <tr> <td>Bit 3</td> <td>Tile VRAM Bank number</td> <td>0=Bank 0, 1=Bank 1</td> </tr> <tr> <td>Bit 2–0</td> <td>Background Palette number</td> <td>BGP0-7</td> </tr>
</table>
<p>Note that if more than 8 palettes are used, only the lowest 3 bits of the palette ID are output.</p> <h3>Automatic output paths</h3>
<p>For convenience, <code>rgbgfx</code> provides shortcuts to generate all files in the same directory. This is done by using the uppercase version of a flag (for example, <code>-A</code> instead of <code>-a</code>). The <var>base_path</var> is the input image path (or the output tile data path from <code>-o</code>, if <code>-O</code> was given) with its extension, if any, removed.</p>
<p>For example, these two commands are equivalent:</p> <pre>$ rgbgfx img/player.png -o build/player.2bpp -P
$ rgbgfx img/player.png -o build/player.2bpp -p img/player.pal</pre> <p>And so are these two:</p> <pre>$ rgbgfx img/player.png -o build/player.2bpp -O -P
$ rgbgfx img/player.png -o build/player.2bpp -p build/player.pal</pre> <h2>REVERSE MODE</h2>
<p><code>rgbgfx</code> can produce a PNG image from valid data. This may be useful for ripping graphics, recovering lost source images, etc. An important caveat on that last one, though: the conversion process is <b>lossy</b> both ways, so the “reversed” image won't be perfectly identical to the original—but it should be close to a Game Boy's output. (Keep in mind that many of consoles output different colors, so there is no true reference rendering.)</p>
<p>When using reverse mode, make sure to pass the same flags that were given when generating the data, especially <code>-C</code>, <code>-d</code>, <code>-N</code>, <code>-s</code>, <code>-x</code>, and <code>-Z</code>. “At-files” may help with this. <code>rgbgfx</code> will warn about any inconsistencies it detects.</p>
<p>Files that are normally outputs (<code>-a</code>, <code>-p</code>, <code>-t</code>) become inputs, and <var>file</var> will be written to instead of read from, and thus needs not exist beforehand. Any of these inputs not passed is assumed to be some default:</p>
<table> <tr> <td>palettes</td> <td>Unspecified palette data makes <code>rgbgfx</code> assume DMG (monochrome Game Boy) mode: a single palette of 4 grays. It is possible to pass palettes using <code>-c</code> instead of <code>-p</code>.</td> </tr> <tr> <td>tile data</td> <td>Tile data must be provided, as there is no reasonable assumption to fall back on.</td> </tr> <tr> <td>tile map</td> <td>A missing tile map makes <code>rgbgfx</code> assume that tiles were not deduplicated, and should be laid out in the order they are stored.</td> </tr> <tr> <td>attribute map</td> <td>Without an attribute map, <code>rgbgfx</code> assumes that no tiles were mirrored.</td> </tr>
</table> <h2>DIAGNOSTICS</h2>
<p>Warnings are diagnostic messages that indicate possibly erroneous behavior that does not necessarily compromise the conversion process. The following options alter the way warnings are processed.</p>
<dl> 
<dt><code>-Werror</code></dt> 
<dd>Make all warnings into errors. This can be negated as <code>-Wno-error</code> to prevent turning all warnings into errors.</dd> 
<dt><code>-Werror=</code></dt> 
<dd>Make the specified warning or meta warning into an error. A warning's name is appended (example: <code>-Werror=obsolete</code>), and this warning is implicitly enabled and turned into an error. This can be negated as <code>-Wno-error=</code> to prevent turning a specified warning into an error, even if <code>-Werror</code> is in effect.</dd>
</dl>
<p>The following warnings are “meta” warnings, that enable a collection of other warnings. If a specific warning is toggled via a meta flag and a specific one, the more specific one takes priority. The position on the command-line acts as a tie breaker, the last one taking effect.</p>
<dl> 
<dt><code>-Wall</code></dt> 
<dd>This enables warnings that are likely to indicate an error or undesired behavior, and that can easily be fixed.</dd> 
<dt><code>-Weverything</code></dt> 
<dd>Enables literally every warning.</dd>
</dl>
<p>The following warnings are actual warning flags; with each description, the corresponding warning flag is included. Note that each of these flags also has a negation (for example, <code>-Wobsolete</code> enables the warning that <code>-Wno-obsolete</code> disables; and <code>-Wall</code> enables every warning that <code>-Wno-all</code> disables). Only the non-default flag is listed here. Ignoring the “no-” prefix, entries are listed alphabetically.</p>
<dl> 
<dt><code>-Wembedded</code></dt> 
<dd>Warn when a generated palette is sorted according to the input PNG's embedded palette but <code>-c</code> <code>embedded</code> was not provided. This warning is enabled by <code>-Weverything</code>.</dd> 
<dt><code>-Wno-obsolete</code></dt> 
<dd>Warn when obsolete features are encountered, which have been deprecated and may later be removed.</dd> 
<dt><code>-Wtrim-nonempty</code></dt> 
<dd>Warn when <code>-x</code> trims a nonempty tile. An &quot;empty&quot; tile uses entirely color 0 of its palette. This warning is enabled by <code>-Wall</code>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following will only validate the ‘<code>tileset.png</code>’ image (check its size, that all tiles have a suitable amount of colors, etc.), but output nothing:</p>

<p><code>$ rgbgfx src/res/maps/overworld/tileset.png</code></p>
<p>The following will convert the ‘<code>tileset.png</code>’ image using the two given palettes (and only those), and store the generated 2bpp tile data in ‘<code>tileset.2bpp</code>’, and the attribute map in ‘<code>tileset.attrmap</code>’.</p>

<p><code>$ rgbgfx -c '#ffffff,#8d05de, #dc7905,#000000; #fff,#8d05de, #7e0000 , #000' -A -o tileset.2bpp tileset.png</code></p>
<p>The following will deduplicate the tiles in the ‘<code>title_screen.png</code>’ image, keeping only one of each unique tile, and store the generated 2bpp tile data in ‘<code>title_screen.2bpp</code>’, and the tile map in ‘<code>title_screen.tilemap</code>’.</p>

<p><code>$ rgbgfx -u title_screen.png -o title_screen.2bpp -t title_screen.tilemap</code></p>
<p>The following will convert the given inline palette specification to a palette set, and store the palette set in ‘<code>colors.pal</code>’, without needing an input image.</p>

<p><code>$ rgbgfx -c '#fff,#ff0,#f80,#000' -p colors.pal</code></p>
<p>The following will convert two level images using the same tileset, and error out if any of them contain tiles not in the tileset.</p> <pre>$ rgbgfx tileset.png -o tileset.2bpp -O -P
$ rgbgfx level1.png -i tileset.2bpp -c gbc:tileset.pal -t level1.tilemap -a level1.attrmap
$ rgbgfx level2.png -i tileset.2bpp -c gbc:tileset.pal -t level2.tilemap -a level2.attrmap</pre> <h2>BUGS</h2>
<p>Please report bugs or mistakes in this documentation on <a href="https://github.com/gbdev/rgbds/issues">GitHub</a>.</p> <h2>SEE ALSO</h2>
<p>rgbasm(1), rgblink(1), rgbfix(1), rgbds(7)</p>
<p>The Game Boy hardware reference <a href="https://gbdev.io/pandocs/Graphics">Pan Docs</a>, particularly the section about graphics.</p> <h2>HISTORY</h2>
<p><code>rgbgfx</code> was originally written by stag019 as a program to be packaged in RGBDS. It was later rewritten by ISSOtm, and is now maintained by a number of contributors at <a href="https://github.com/gbdev/rgbds">https://github.com/gbdev/rgbds</a>.</p>
