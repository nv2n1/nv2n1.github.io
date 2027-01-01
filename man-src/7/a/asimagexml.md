---
title: "asimagexml(7)"
name: "asimagexml"
section: "7"
letter: "a"
url: "/docs/linux/man/7-asimagexml/"
description: "asimagexml – XML schema to be used for scripting image manipulation by AfterStep and ascompose libAfterImage/asimagexml"
---

<p><b>asimagexml</b> - XML schema to be used for scripting image manipulation by AfterStep and ascompose libAfterImage/asimagexml</p> <h2>NAMEascompose</h2>
<p>is a tool to compose image(s) and display/save it based on supplied XML input file.</p>
 <h2>DESCRIPTION</h2><p>ascompose reads supplied XML data, and manipulates image accordingly. It could transform images from files of any supported file format, draw gradients, render antialiased texturized text, perform superimposition of arbitrary number of images, and save images into files of any of supported output file formats.</p>
<p>At any point, the result of any operation could be assigned a name, and later on referenced under this name.</p>
<p>At any point during the script processing, result of any operation could be saved into a file of any supported file types.</p>
<p>Internal image format is 32bit ARGB with 8bit per channel.</p>
<p>Last image referenced, will be displayed in X window, unless -n option is specified. If -r option is specified, then this image will be displayed in root window of X display, effectively setting a background for a desktop. If -o option is specified, this image will also be saved into the file or requested type. <br/>
</p>
 <h2>TAGS</h2><p>Here is the list and description of possible XML tags to use in the script : <br/> img - load image from the file. <br/> recall - recall previously loaded/generated image by its name. <br/> text - render text string into new image. <br/> save - save an image into the file. <br/> bevel - draw solid bevel frame around the image. <br/> gradient - render multipoint gradient. <br/> mirror - create mirror copy of an image. <br/> blur - perform gaussian blur on an image. <br/> rotate - rotate/flip image in 90 degree increments. <br/> scale - scale an image to arbitrary size. <br/> slice - enlarge image to arbitrary size leaving corners unchanged. <br/> crop - crop an image to arbitrary size. <br/> tile - tile an image to arbitrary size. <br/> hsv - adjust Hue, Saturation and Value of an image. <br/> pad - pad image with solid color from either or all sides. <br/> solid - generate new image of requested size, filled with solid <br/> color. <br/> composite - superimpose arbitrary number of images using one of 15 <br/> available methods. <br/> if - conditional processing based on value of the variables <br/> set - sets value of the variable <br/> printf - formatted printing of the value of the variable</p>
<p>Each tag generates new image as the result of the transformation - existing images are never modified and could be reused as many times as needed. See below for description of each tag.</p>
<p>Whenever numerical values are involved, the basic math ops (add, subtract, multiply, divide), unary minus, and parentheses are supported.</p>
<p>Operator precedence is NOT supported. Percentages are allowed, and apply to either width or height of the appropriate image (usually the refid image).</p>
<p>Also, variables of the form $image.width and $image.height are supported. $image.width is the width of the image with refid &quot;image&quot;, and $image.height is the height of the same image. The special $xroot.width and $xroot.height values are defined by the the X root window, if there is one. This allows images to be scaled to the desktop size: &lt;scale width=&quot;$xroot.width&quot; height=&quot;$xroot.height&quot;&gt;.</p>
<p>Each tag is only allowed to return ONE image. <br/> libAfterImage/asimagexml/text</p> <h2>NAMEtext</h2>
<p>- render text string into new image, using specific font, size and texture.</p>
 <h2>SYNOPSIS</h2>
<pre><code>&lt;text id="new_id" font="font" point="size" fgcolor="color"
bgcolor="color" fgimage="image_id" bgimage="image_id"
spacing="points" type="3dtype"&gt;My Text Here&lt;/text&gt;</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>font</dt> 
<dd>Optional. Default is &quot;fixed&quot;. Font to use for text.</dd> 
<dt>point</dt> 
<dd>Optional. Default is 12. Size of text in points.</dd> 
<dt>fgcolor</dt> 
<dd>Optional. No default. The text will be drawn in this color.</dd> 
<dt>bgcolor</dt> 
<dd>Optional. No default. The area behind the text will be drawn in this color.</dd> 
<dt>fgimage</dt> 
<dd>Optional. No default. The text will be textured by this image.</dd> 
<dt>bgimage</dt> 
<dd>Optional. No default. The area behind the text will be filled with this image.</dd> 
<dt>spacing</dt> 
<dd>Optional. Default 0. Extra pixels to place between each glyph.</dd> 
<dt>type</dt> 
<dd>Optional. Default 0. Valid values are from 0 to 7 and each represeend different 3d type.  </dd>
</dl> <h2>NOTES</h2><p>&lt;text&gt; without bgcolor, fgcolor, fgimage, or bgimage will NOT produce visible output by itself. See EXAMPLES below. <br/> libAfterImage/asimagexml/composite</p> <h2>NAMEcomposite</h2>
<p>- superimpose arbitrary number of images on top of each other.</p>
 <h2>SYNOPSIS</h2><p>&lt;composite id=&quot;new_id&quot; op=&quot;op_desc&quot; <br/> keep-transparency=&quot;0|1&quot; merge=&quot;0|1&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>op</dt> 
<dd>Optional. Default is &quot;alphablend&quot;. The compositing operation. Valid values are the standard AS blending ops: add, alphablend, allanon, colorize, darken, diff, dissipate, hue, lighten, overlay, saturate, screen, sub, tint, value.</dd> 
<dt>merge</dt> 
<dd>Optional. Default is &quot;expand&quot;. Valid values are &quot;clip&quot; and &quot;expand&quot;. Determines whether final image will be expanded to the maximum size of the layers, or clipped to the bottom layer.</dd> 
<dt>keep-transparency</dt> 
<dd>Optional. Default is &quot;0&quot;. Valid values are &quot;0&quot; and &quot;1&quot;. If set to &quot;1&quot;, the transparency of the bottom layer will be kept for the final image.  </dd>
</dl> <h2>NOTES</h2><p>All images surrounded by this tag will be composited with the given op. <br/>
</p>
 <h2>ATTRIBUTES</h2><p> All tags surrounded by this tag may have some of the common attributes <br/> in addition to their normal ones. Under no circumstances is there a <br/> conflict with the normal child attributes: <br/>
</p>

<dl> 
<dt>crefid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;x&quot; and &quot;y&quot; will be derived from the width and height of the crefid image.</dd> 
<dt>x</dt> 
<dd>Optional. Default is 0. Pixel coordinate of left edge.</dd> 
<dt>y</dt> 
<dd>Optional. Default is 0. Pixel coordinate of top edge.</dd> 
<dt>align</dt> 
<dd>Optional. Alternative to x - allowed values are right, center and left.</dd> 
<dt>valign</dt> 
<dd>Optional. Alternative to y - allowed values are top, middle and bottom.</dd> 
<dt>clip_x</dt> 
<dd>Optional. Default is 0. X Offset on infinite surface tiled with this image, from which to cut portion of an image to be used in composition.</dd> 
<dt>clip_y</dt> 
<dd>Optional. Default is 0. Y Offset on infinite surface tiled with this image, from which to cut portion of an image to be used in composition.</dd> 
<dt>clip_width</dt> 
<dd>Optional. Default is image width. Tile image to this width prior to superimposition.</dd> 
<dt>clip_height</dt> 
<dd>Optional. Default is image height. Tile image to this height prior to superimposition.</dd> 
<dt>tile</dt> 
<dd>Optional. Default is 0. If set will cause image to be tiled across entire composition, unless overridden by clip_width or clip_height.</dd> 
<dt>tint</dt> 
<dd>Optional. Additionally tint an image to specified color. Tinting can both lighten and darken an image. Tinting color 0 or #7f7f7f7f yields no tinting. Tinting can be performed on any channel, including alpha channel.  </dd>
</dl> <h2>SEE ALSO</h2><p>libAfterImage <br/> libAfterImage/asimagexml/img</p> <h2>NAMEimg</h2>
<p>- load image from the file.</p>
 <h2>SYNOPSIS</h2><p>&lt;img id=&quot;new_img_id&quot; src=&quot;filename&quot;/&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>src</dt> 
<dd>Required. The filename (NOT URL) of the image file to load.  </dd>
</dl> <h2>NOTES</h2><p>The special image src &quot;xroot:&quot; will import the background image of the root X window, if any. No attempt will be made to offset this image to fit the location of the resulting window, if one is displayed. <br/> libAfterImage/asimagexml/recall</p> <h2>NAMErecall</h2>
<p>- recall previously generated and named image by its id.</p>
 <h2>SYNOPSIS</h2><p>&lt;recall id=&quot;new_id&quot; srcid=&quot;image_id&quot; default_src=&quot;filename&quot;/&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>srcid</dt> 
<dd>Required. An image ID defined with the &quot;id&quot; parameter for any previously created image. libAfterImage/asimagexml/release</dd>
</dl> <h2>NAMErelease</h2>
<p>- release (destroy if possible) previously generated and named image by its id.</p>
 <h2>SYNOPSIS</h2><p>&lt;release srcid=&quot;image_id&quot;/&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>srcid</dt> 
<dd>Required. An image ID defined with the &quot;id&quot; parameter for any previously created image. libAfterImage/asimagexml/color</dd>
</dl> <h2>NAMEcolor</h2>
<p>- defines symbolic name for a color and set of variables.</p>
 <h2>SYNOPSIS</h2><p>&lt;color name=&quot;sym_name&quot; domain=&quot;var_domain&quot; argb=&quot;colorvalue&quot;/&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>name</dt> 
<dd>Symbolic name for the color value, to be used to refer to that color.</dd> 
<dt>argb</dt> 
<dd>8 characters hex definition of the color or other symbolic color name.</dd> 
<dt>domain</dt> 
<dd>string to be used to prepend names of defined variables.  </dd>
</dl> <h2>NOTES</h2><p>In addition to defining symbolic name for the color this tag will define 7 other variables : domain.sym_name.red, domain.sym_name.green, <br/> domain.sym_name.blue, domain.sym_name.alpha, <br/> domain.sym_name.hue, domain.sym_name.saturation, <br/> domain.sym_name.value <br/> libAfterImage/asimagexml/color2alpha</p> <h2>NAMEcolor2alpha</h2>
<p>- set alpha channel based on color closeness to specified color</p>
 <h2>SYNOPSIS</h2><p>&lt;color2alpha id=&quot;new_id&quot; ref_id=&quot;other_imag&quot; width=&quot;pixels&quot; height=&quot;pixels&quot; <br/> clip_x=&quot;clip_x&quot; clip_y=&quot;clip_y&quot; <br/> color=&quot;color&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>width</dt> 
<dd>Required. The image will be scaled to this width.</dd> 
<dt>height</dt> 
<dd>Required. The image will be scaled to this height.</dd> 
<dt>clip_x</dt> 
<dd>Optional. Offset into original image.</dd> 
<dt>clip_y</dt> 
<dd>Optional. Offset into original image.</dd> 
<dt>color</dt> 
<dd>Required. Color to match against.  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. If you want to keep image proportions while resizing-use &quot;proportional&quot; instead of specific size for particular dimension. <br/> libAfterImage/asimagexml/printf</p> <h2>NAMEprintf</h2>
<p>- prints variable value to standard output.</p>
 <h2>SYNOPSIS</h2><p>&lt;printf format=&quot;format_string&quot; var=&quot;variable_name&quot; val=&quot;expression&quot;/&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>format_string</dt> 
<dd>Standard C format string with exactly 1 placeholder.</dd> 
<dt>var</dt> 
<dd>Name of the variable, which value will be printed.</dd> 
<dt>val</dt> 
<dd>math expression to be printed.  </dd>
</dl>  <h2>NAMEset</h2>
<p>- declares variable, assigning it a numeric value of expression.</p>
 <h2>SYNOPSIS</h2><p>&lt;set var=&quot;variable_name&quot; domain=&quot;var_domain&quot; val=&quot;expression&quot;/&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>var</dt> 
<dd>Name of the variable, which value will be set.</dd> 
<dt>val</dt> 
<dd>math expression to be evaluated.</dd> 
<dt>domain</dt> 
<dd>(optional) variable's domain to be prepended to its name using format var_domain.variable_name libAfterImage/asimagexml/if</dd>
</dl> <h2>NAMEif</h2>
<p>- evaluates logical expression and if result evaluates to not true(or false if &lt;unless&gt; tag is used ), handles tags within.</p>
 <h2>SYNOPSIS</h2><p>&lt;if val1=&quot;expression&quot; [op=&quot;gt|lt|ge|le|eq|ne&quot; val2=&quot;expression&quot;]/&gt; <br/> [&lt;then&gt;...&lt;/then&gt;&lt;else&gt;...&lt;/else&gt;] &lt;/if&gt; &lt;unless val1=&quot;expression&quot; [op=&quot;gt|lt|ge|le|eq|ne&quot; val2=&quot;expression&quot;]/&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>val1</dt> 
<dd>math expression to be evaluated.</dd> 
<dt>val2</dt> 
<dd>math expression to be evaluated.</dd> 
<dt>op</dt> 
<dd>(optional) comparison op to be applied to values  </dd>
</dl> <h2>EXAMPLE</h2><p>&lt;if val1=&quot;$ascs.Base.value&quot; val2=&quot;50&quot; op=&quot;gt&quot;&gt;&lt;then&gt;...&lt;/then&gt;&lt;else&gt;...&lt;/else&gt;&lt;/if&gt; <br/> libAfterImage/asimagexml/gradient</p> <h2>NAMEgradient</h2>
<p>- render multipoint gradient.</p>
 <h2>SYNOPSIS</h2><p>&lt;gradient id=&quot;new_id&quot; angle=&quot;degrees&quot; <br/> refid=&quot;refid&quot; width=&quot;pixels&quot; height=&quot;pixels&quot; <br/> colors =&quot;color1 color2 color3 [...]&quot; <br/> offsets=&quot;fraction1 fraction2 fraction3 [...]&quot;/&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>width</dt> 
<dd>Optional. The result will have this width.</dd> 
<dt>height</dt> 
<dd>Optional. The result will have this height.</dd> 
<dt>colors</dt> 
<dd>Required. Whitespace-separated list of colors. At least two colors are required. Each color in this list will be visited in turn, at the intervals given by the offsets attribute.</dd> 
<dt>offsets</dt> 
<dd>Optional. Whitespace-separated list of floating point values ranging from 0.0 to 1.0. The colors from the colors attribute are given these offsets, and the final gradient is rendered from the combination of the two. If both colors and offsets are given but the number of colors and offsets do not match, the minimum of the two will be used, and the other will be truncated to match. If offsets are not given, a smooth stepping from 0.0 to 1.0 will be used.</dd> 
<dt>angle</dt> 
<dd>Optional. Given in degrees. Default is 0. This is the direction of the gradient. Currently the only supported values are 0, 45, 90, 135, 180, 225, 270, 315. 0 means left to right, 90 means top to bottom, etc. libAfterImage/asimagexml/solid</dd>
</dl> <h2>NAMEsolid</h2>
<p>- generate image of specified size and fill it with solid color.</p>
 <h2>SYNOPSIS</h2><p>&lt;solid id=&quot;new_id&quot; color=&quot;color&quot; opacity=&quot;opacity&quot; <br/> width=&quot;pixels&quot; height=&quot;pixels&quot; <br/> refid=&quot;refid&quot; width=&quot;pixels&quot; height=&quot;pixels&quot;/&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>width</dt> 
<dd>Optional. The result will have this width.</dd> 
<dt>height</dt> 
<dd>Optional. The result will have this height.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>color</dt> 
<dd>Optional. Default is &quot;#ffffffff&quot;. An image will be created and filled with this color.</dd> 
<dt>width</dt> 
<dd>Required. The image will have this width.</dd> 
<dt>height</dt> 
<dd>Required. The image will have this height.</dd> 
<dt>opacity</dt> 
<dd>Optional. Default is 100. Values from 0 to 100 represent the opacity of resulting image with 100 being completely opaque. Effectively overrides alpha component of the color setting. libAfterImage/asimagexml/save</dd>
</dl> <h2>NAMEsave</h2>
<p>- write generated/loaded image into the file of one of the supported types</p>
 <h2>SYNOPSIS</h2><p>&lt;save id=&quot;new_id&quot; dst=&quot;filename&quot; format=&quot;format&quot; compress=&quot;value&quot; <br/> opacity=&quot;value&quot; replace=&quot;0|1&quot; delay=&quot;mlsecs&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>dst</dt> 
<dd>Optional. Name of file image will be saved to. If omitted image will be dumped into stdout - useful for CGI apps.</dd> 
<dt>format</dt> 
<dd>Optional. Output format of saved image. Defaults to the extension of the &quot;dst&quot; parameter. Valid values are the standard AS image file formats: xpm, jpg, png, gif, tiff.</dd> 
<dt>compress</dt> 
<dd>Optional. Compression level if supported by output file format. Valid values are in range of 0 - 100 and any of &quot;deflate&quot;, &quot;jpeg&quot;, &quot;ojpeg&quot;, &quot;packbits&quot; for TIFF files. Note that JPEG and GIF will produce images with deteriorated quality when compress is greater then 0. For JPEG default is 25, for PNG default is 6 and for GIF it is 0.</dd> 
<dt>opacity</dt> 
<dd>Optional. Level below which pixel is considered to be transparent, while saving image as XPM or GIF. Valid values are in range 0-255. Default is 127.</dd> 
<dt>replace</dt> 
<dd>Optional. Causes ascompose to delete file if the file with the same name already exists. Valid values are 0 and 1. Default is 1 - files are deleted before being saved. Disable this to get multimage animated gifs.</dd> 
<dt>delay</dt> 
<dd>Optional. Delay to be stored in GIF image. This could be used to create animated gifs. Note that you have to set replace=&quot;0&quot; and then write several images into the GIF file with the same name.  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/> libAfterImage/asimagexml/background</p> <h2>NAMEbackground</h2>
<p>- set image's background color.</p>
 <h2>SYNOPSIS</h2><p> &lt;background id=&quot;new_id&quot; color=&quot;color&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>color</dt> 
<dd>Required. Color to be used for background - fills all the spaces in image with missing pixels.  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/> libAfterImage/asimagexml/blur</p> <h2>NAMEblur</h2>
<p>- perform a gaussian blurr on an image.</p>
 <h2>SYNOPSIS</h2><p>&lt;blur id=&quot;new_id&quot; horz=&quot;radius&quot; vert=&quot;radius&quot; channels=&quot;argb&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>horz</dt> 
<dd>Optional. Horizontal radius of the blur in pixels.</dd> 
<dt>vert</dt> 
<dd>Optional. Vertical radius of the blur in pixels.</dd> 
<dt>channels</dt> 
<dd>Optional. Applys blur only on listed color channels: a - alpha, r - red, g - green, b - blue  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/> libAfterImage/asimagexml/bevel</p> <h2>NAMEbevel</h2>
<p>- draws solid bevel frame around the image.</p>
 <h2>SYNOPSIS</h2><p>&lt;bevel id=&quot;new_id&quot; colors=&quot;color1 color2&quot; <br/> width=&quot;pixels&quot; height=&quot;pixels&quot; refid=&quot;refid&quot; <br/> border=&quot;left top right bottom&quot; solid=0|1 outline=0|1&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>colors</dt> 
<dd>Optional. Whitespace-separated list of colors. Exactly two colors are required. Default is &quot;#ffdddddd #ff555555&quot;. The first color is the color of the upper and left edges, and the second is the color of the lower and right edges.</dd> 
<dt>borders</dt> 
<dd>Optional. Whitespace-separated list of integer values. Default is &quot;10 10 10 10&quot;. The values represent the offsets toward the center of the image of each border: left, top, right, bottom.</dd> 
<dt>solid</dt> 
<dd>Optional - default is 1. If set to 0 will draw bevel gradually fading into the image.</dd> 
<dt>outline</dt> 
<dd>Optional - default is 0. If set to 1 will draw bevel around the image vs. inside the image.</dd> 
<dt>width</dt> 
<dd>Optional. The result will have this width.</dd> 
<dt>height</dt> 
<dd>Optional. The result will have this height.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/> libAfterImage/asimagexml/mirror</p> <h2>NAMEmirror</h2>
<p>- create new image as mirror copy of an old one.</p>
 <h2>SYNOPSIS</h2><p> &lt;mirror id=&quot;new_id&quot; dir=&quot;direction&quot; <br/> width=&quot;pixels&quot; height=&quot;pixels&quot; refid=&quot;refid&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>dir</dt> 
<dd>Required. Possible values are &quot;vertical&quot; and &quot;horizontal&quot;. The image will be flipped over the x-axis if dir is vertical, and flipped over the y-axis if dir is horizontal.</dd> 
<dt>width</dt> 
<dd>Optional. The result will have this width.</dd> 
<dt>height</dt> 
<dd>Optional. The result will have this height.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/> libAfterImage/asimagexml/rotate</p> <h2>NAMErotate</h2>
<p>- rotate an image in 90 degree increments (flip).</p>
 <h2>SYNOPSIS</h2><p> &lt;rotate id=&quot;new_id&quot; angle=&quot;degrees&quot; <br/> width=&quot;pixels&quot; height=&quot;pixels&quot; refid=&quot;refid&quot;&gt; * ATTRIBUTES id Optional. Image will be given this name for future reference. angle Required. Given in degrees. Possible values are currently <br/> &quot;90&quot;, &quot;180&quot;, and &quot;270&quot;. Rotates the image through the given <br/> angle. width Optional. The result will have this width. height Optional. The result will have this height. refid Optional. An image ID defined with the &quot;id&quot; parameter for <br/> any previously created image. If set, percentages in &quot;width&quot; <br/> and &quot;height&quot; will be derived from the width and height of the <br/> refid image. <br/>
</p>
 <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/> libAfterImage/asimagexml/scale</p> <h2>NAMEscale</h2>
<p>- scale image to arbitrary size</p>
 <h2>SYNOPSIS</h2><p>&lt;scale id=&quot;new_id&quot; refid=&quot;other_imag&quot; src_x=&quot;pixels&quot; src_y=&quot;pixels&quot; <br/> src_width=&quot;pixels&quot; src_height=&quot;pixels&quot; <br/> width=&quot;pixels&quot; height=&quot;pixels&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>width</dt> 
<dd>Required. The image will be scaled to this width.</dd> 
<dt>height</dt> 
<dd>Required. The image will be scaled to this height.</dd> 
<dt>src_x</dt> 
<dd>Optional. Default is 0. X Offset on infinite surface tiled with this image, from which to cut portion of an image to be used in scaling.</dd> 
<dt>src_y</dt> 
<dd>Optional. Default is 0. Y Offset on infinite surface tiled with this image, from which to cut portion of an image to be used in scaling.</dd> 
<dt>src_width</dt> 
<dd>Optional. Default is image width. Tile image to this width prior to scaling.</dd> 
<dt>src_height</dt> 
<dd>Optional. Default is image height. Tile image to this height prior to scaling.</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>NOTES</dd>
</dl>
<dl> 
<dt>This</dt> 
<dd>tag applies to the first image contained within the tag. Any</dd> 
<dt>further</dt> 
<dd>images will be discarded.</dd> 
<dt>If</dt> 
<dd>you want to keep image proportions while scaling - use &quot;proportional&quot;</dd> 
<dt>instead</dt> 
<dd>of specific size for particular dimension. libAfterImage/asimagexml/slice</dd>
</dl> <h2>NAMEslice</h2>
<p>- slice image to arbitrary size leaving corners unchanged</p>
 <h2>SYNOPSIS</h2><p>&lt;slice id=&quot;new_id&quot; ref_id=&quot;other_imag&quot; width=&quot;pixels&quot; height=&quot;pixels&quot; <br/> x_start=&quot;slice_x_start&quot; x_end=&quot;slice_x_end&quot; <br/> y_start=&quot;slice_y_start&quot; y_end=&quot;slice_y_end&quot; <br/> scale=&quot;0|1&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>width</dt> 
<dd>Required. The image will be scaled to this width.</dd> 
<dt>height</dt> 
<dd>Required. The image will be scaled to this height.</dd> 
<dt>x_start</dt> 
<dd>Optional. Position at which vertical image slicing begins. Corresponds to the right side of the left corners.</dd> 
<dt>x_end</dt> 
<dd>Optional. Position at which vertical image slicing end. Corresponds to the left side of the right corners.</dd> 
<dt>y_start</dt> 
<dd>Optional. Position at which horisontal image slicing begins. Corresponds to the bottom side of the top corners.</dd> 
<dt>y_end</dt> 
<dd>Optional. Position at which horisontal image slicing end. Corresponds to the top side of the bottom corners.</dd> 
<dt>scale</dt> 
<dd>Optional. If set to 1 will cause middle portion of the image to be scaled instead of tiled.  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. Contents of the image between x_start and x_end will be tiled horizontally. Contents of the image between y_start and y_end will be tiled vertically. This is useful to get background images to fit the size of the text or a widget, while preserving its borders undistorted, which is the usuall result of simple scaling. If you want to keep image proportions while resizing-use &quot;proportional&quot; instead of specific size for particular dimension. <br/> libAfterImage/asimagexml/pixelize</p> <h2>NAMEpixelize</h2>
<p>- pixelize image using arbitrary pixel size</p>
 <h2>SYNOPSIS</h2><p>&lt;pixelize id=&quot;new_id&quot; ref_id=&quot;other_imag&quot; width=&quot;pixels&quot; height=&quot;pixels&quot; <br/> clip_x=&quot;clip_x&quot; clip_y=&quot;clip_y&quot; <br/> pixel_width=&quot;pixel_width&quot; pixel_height=&quot;pixel_height&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>width</dt> 
<dd>Required. The image will be scaled to this width.</dd> 
<dt>height</dt> 
<dd>Required. The image will be scaled to this height.</dd> 
<dt>clip_x</dt> 
<dd>Optional. Offset into original image.</dd> 
<dt>clip_y</dt> 
<dd>Optional. Offset into original image.</dd> 
<dt>pixel_width</dt> 
<dd>Required. Horizontal pixelization step;</dd> 
<dt>pixel_height</dt> 
<dd>Required. Vertical pixelization step;  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. If you want to keep image proportions while resizing-use &quot;proportional&quot; instead of specific size for particular dimension. <br/> libAfterImage/asimagexml/crop</p> <h2>NAMEcrop</h2>
<p>- crop image to arbitrary area within it.</p>
 <h2>SYNOPSIS</h2><p> &lt;crop id=&quot;new_id&quot; refid=&quot;other_image&quot; srcx=&quot;pixels&quot; srcy=&quot;pixels&quot; <br/> width=&quot;pixels&quot; height=&quot;pixels&quot; tint=&quot;color&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>srcx</dt> 
<dd>Optional. Default is &quot;0&quot;. Skip this many pixels from the left.</dd> 
<dt>srcy</dt> 
<dd>Optional. Default is &quot;0&quot;. Skip this many pixels from the top.</dd> 
<dt>width</dt> 
<dd>Optional. Default is &quot;100%&quot;. Keep this many pixels wide.</dd> 
<dt>height</dt> 
<dd>Optional. Default is &quot;100%&quot;. Keep this many pixels tall.</dd> 
<dt>tint</dt> 
<dd>Optional. Additionally tint an image to specified color. Tinting can both lighten and darken an image. Tinting color 0 or #7f7f7f7f yields no tinting. Tinting can be performed on any channel, including alpha channel.  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/> libAfterImage/asimagexml/tile</p> <h2>NAMEtile</h2>
<p>- tile an image to specified area.</p>
 <h2>SYNOPSIS</h2><p> &lt;tile id=&quot;new_id&quot; refid=&quot;other_image&quot; width=&quot;pixels&quot; height=&quot;pixels&quot; <br/> x_origin=&quot;pixels&quot; y_origin=&quot;pixels&quot; tint=&quot;color&quot; complement=0|1&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>width</dt> 
<dd>Optional. Default is &quot;100%&quot;. The image will be tiled to this width.</dd> 
<dt>height</dt> 
<dd>Optional. Default is &quot;100%&quot;. The image will be tiled to this height.</dd> 
<dt>x_origin</dt> 
<dd>Optional. Horizontal position on infinite surface, covered with tiles of the image, from which to cut out resulting image.</dd> 
<dt>y_origin</dt> 
<dd>Optional. Vertical position on infinite surface, covered with tiles of the image, from which to cut out resulting image.</dd> 
<dt>tint</dt> 
<dd>Optional. Additionally tint an image to specified color. Tinting can both lighten and darken an image. Tinting color 0 or #7f7f7f7f yields no tinting. Tinting can be performed on any channel, including alpha channel.</dd> 
<dt>complement</dt> 
<dd>Optional. Will use color that is the complement to tint color for the tinting, if set to 1. Default is 0.  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/> libAfterImage/asimagexml/hsv</p> <h2>NAMEhsv</h2>
<p>- adjust Hue, Saturation and/or Value of an image and optionally tile an image to arbitrary area.</p>
 <h2>SYNOPSIS</h2><p>&lt;hsv id=&quot;new_id&quot; refid=&quot;other_image&quot; <br/> x_origin=&quot;pixels&quot; y_origin=&quot;pixels&quot; width=&quot;pixels&quot; height=&quot;pixels&quot; <br/> affected_hue=&quot;degrees|color&quot; affected_radius=&quot;degrees&quot; <br/> hue_offset=&quot;degrees&quot; saturation_offset=&quot;value&quot; <br/> value_offset=&quot;value&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>width</dt> 
<dd>Optional. Default is &quot;100%&quot;. The image will be tiled to this width.</dd> 
<dt>height</dt> 
<dd>Optional. Default is &quot;100%&quot;. The image will be tiled to this height.</dd> 
<dt>x_origin</dt> 
<dd>Optional. Horizontal position on infinite surface, covered with tiles of the image, from which to cut out resulting image.</dd> 
<dt>y_origin</dt> 
<dd>Optional. Vertical position on infinite surface, covered with tiles of the image, from which to cut out resulting image.</dd> 
<dt>affected_hue</dt> 
<dd>Optional. Limits effects to the renage of hues around this hue. If numeric value is specified - it is treated as degrees on 360 degree circle, with : red = 0, yellow = 60, green = 120, cyan = 180, blue = 240, magenta = 300. If colorname or value preceded with # is specified here - it will be treated as RGB color and converted into hue automagically.</dd> 
<dt>affected_radius</dt> 
<dd>Optional. Value in degrees to be used in order to calculate the range of affected hues. Range is determined by subtracting and adding this value from/to affected_hue.</dd> 
<dt>hue_offset</dt> 
<dd>Optional. Value by which to adjust the hue.</dd> 
<dt>saturation_offset</dt> 
<dd>Optional. Value by which to adjust the saturation.</dd> 
<dt>value_offset</dt> 
<dd>Optional. Value by which to adjust the value.  </dd>
</dl> <h2>NOTES</h2><p>One of the Offsets must be not 0, in order for operation to be performed.</p>
<p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/> libAfterImage/asimagexml/pad</p> <h2>NAMEpad</h2>
<p>- pad an image with solid color rectangles.</p>
 <h2>SYNOPSIS</h2><p>&lt;pad id=&quot;new_id&quot; left=&quot;pixels&quot; top=&quot;pixels&quot; <br/> right=&quot;pixels&quot; bottom=&quot;pixels&quot; color=&quot;color&quot; <br/> refid=&quot;refid&quot; width=&quot;pixels&quot; height=&quot;pixels&quot;&gt; <br/>
</p>
 <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>Optional. Image will be given this name for future reference.</dd> 
<dt>width</dt> 
<dd>Optional. The result will have this width.</dd> 
<dt>height</dt> 
<dd>Optional. The result will have this height.</dd> 
<dt>refid</dt> 
<dd>Optional. An image ID defined with the &quot;id&quot; parameter for any previously created image. If set, percentages in &quot;width&quot; and &quot;height&quot; will be derived from the width and height of the refid image.</dd> 
<dt>left</dt> 
<dd>Optional. Size to add to the left of the image.</dd> 
<dt>top</dt> 
<dd>Optional. Size to add to the top of the image.</dd> 
<dt>right</dt> 
<dd>Optional. Size to add to the right of the image.</dd> 
<dt>bottom</dt> 
<dd>Optional. Size to add to the bottom of the image.</dd> 
<dt>color</dt> 
<dd>Optional. Color value to fill added areas with. It could be transparent of course. Default is #FF000000 - totally black.  </dd>
</dl> <h2>NOTES</h2><p>This tag applies to the first image contained within the tag. Any further images will be discarded. <br/>
</p>
