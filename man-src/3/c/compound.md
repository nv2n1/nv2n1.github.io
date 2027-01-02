---
title: "compound(3)"
name: "compound"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compound/"
description: "compound – multi-line compound image type."
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>compound - multi-line compound image type.</p> <h2>SYNOPSIS</h2>
<pre><code>image create compound ?name? ?options?</code></pre><h2>DESCRIPTION</h2>
<p>Compound image types can be used to create images that consists of multiple horizontal lines; each line is composed of a series of items (texts, bitmaps, images or spaces) arranged from left to right. Compound images are mainly used to embed complex drawings into widgets that support the <b>-image</b> option. As shown in the EXAMPLE section below, a compound image can be used to display a bitmap and a text string simutaneously in a TK <b>button(n)</b> widget.</p> <h2>CREATING COMPOUND IMAGES</h2>
<p>Like all images, compound images are created using the <b>image create</b> command. Compound images support the following <i>options</i>:</p>
<dl> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Specifies the background color of the compound image. This color is also used as the default background color for the bitmap items in the compound image.</dd> 
<dt><b>-borderwidth </b><i>pixels</i></dt> 
<dd>Specifies a non-negative value indicating the width of the 3-D border drawn around the compound image.</dd> 
<dt><b>-font </b><i>font</i></dt> 
<dd>Specifies the default font for the text items in the compound image.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Specifies the default foreground color for the bitmap and text items in the compound image.</dd> 
<dt><b>-padx </b><i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for the compound image in the X-direction. The <i>value</i> may have any of the forms acceptable to <b><a href="/docs/linux/man/3-tk_getpixels/">Tk_GetPixels</a>(3)</b>.</dd> 
<dt><b>-pady </b><i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for the compound image in the Y-direction.</dd> 
<dt><b>-relief </b><i>value</i></dt> 
<dd>Specifies the 3-D effect desired for the background of the compound image. Acceptable values are <b>raised</b>, <b>sunken</b>, <b>flat</b>, <b>ridge</b>, and <b>groove</b>.</dd> 
<dt><b>-showbackground </b><i>value</i></dt> 
<dd>Specifies whether the background and the 3D borders should be drawn. Must be a valid boolean value. By default the background is not drawn and the compound image appears to have a transparent background.</dd> 
<dt><b>-window </b><i>pathName</i></dt> 
<dd>Specifies the window in which the compound image is displayed. One compound image can be displayed in only one window. When that window is destroyed, the compound image is automatically destroyed as well. This option must be specified when calling the <b>image create</b> <b>compound</b> command and cannot be changed by the <b>configure</b> image command.</dd>
</dl> <h2>IMAGE COMMAND</h2>
<p>When a compound image is created, Tk also creates a new command whose name is the same as the image. This command may be used to invoke various operations on the image. It has the following general form:</p>
<p><i>imageName option </i>?<i>arg arg ...</i>?</p><p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for compound images:</p><dl> 
<dt><i>imageName </i><b>add line</b> ?<i>option value ...</i>?</dt> 
<dd>Creates a new line at the bottom of the compound image. Lines support the following <i>options</i>:</dd>
</dl> <dl> 
<dt><b>-anchor</b> value</dt> 
<dd>Specifies how the line should be aligned along the horizontal axis. When the values are <b>w</b>, <b>sw</b> or <b>nw</b>, the line is aligned to the left. When the values are <b>c</b>, <b>s</b> or <b>n</b>, the line is aligned to the middle. When the values are <b>e</b>, <b>se</b> or <b>ne</b>, the line is aligned to the right.</dd> 
<dt><b>-padx </b><i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for this line in the X-direction.</dd>
</dl> <dl> 
<dt><i>imageName </i><b>add </b><i>item-type</i> ?<i>option value ...</i>?</dt> 
<dd>Creates a new item of the type <i>item-type</i> at the end of the last line of the compound image. All types of items support these following common <i>options</i>:</dd>
</dl> <dl> 
<dt><b>-anchor</b> value</dt> 
<dd>Specifies how the item should be aligned along the vertical axis. When the values are <b>n</b>, <b>nw</b> or <b>ne</b>, the item is aligned to the top of the line. When the values are <b>c</b>, <b>w</b> or <b>e</b>, the item is aligned to the middle of the line. When the values are <b>s</b>, <b>se</b> or <b>sw</b>, the item is aligned to the bottom of the line.</dd> 
<dt><b>-padx </b><i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for this item in the X-direction.</dd> 
<dt><b>-pady </b><i>value</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to request for this item in the Y-direction.</dd> 
<dt><i>item-type</i> can be any of the following:</dt> 

</dl> <dl> 
<dt><i>imageName </i><b>add bitmap</b> ?<i>option value ...</i>?</dt> 
<dd>Creates a new bitmap item of at the end of the last line of the compound image. Additional <i>options</i> accepted by the bitmap type are:</dd>
</dl> <dl> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Specifies the background color of the bitmap item.</dd> 
<dt><b>-bitmap </b><i>name</i></dt> 
<dd>Specifies a bitmap to display in this item, in any of the forms acceptable to <b><a href="/docs/linux/man/3-tk_getbitmap/">Tk_GetBitmap</a>(3)</b>.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Specifies the foreground color of the bitmap item.</dd>
</dl> <dl> 
<dt><i>imageName </i><b>add image</b> ?<i>option value ...</i>?</dt> 
<dd>Creates a new image item of at the end of the last line of the compound image. Additional <i>options</i> accepted by the image type are:</dd>
</dl> <dl> 
<dt><b>-image </b><i>name</i></dt> 
<dd>Specifies an image to display in this item. <i>name</i> must have been created with the <b>image create</b> command.</dd>
</dl> <dl> 
<dt><i>imageName </i><b>add space</b> ?<i>option value ...</i>?</dt> 
<dd>Creates a new space item of at the end of the last line of the compound image. Space items do not display anything. They just acts as space holders that add additional spaces between items inside a compound image. Additional <i>options</i> accepted by the image type are:</dd>
</dl> <dl> 
<dt><b>-width </b><i>value</i></dt> 
<dd>Specifies the width of this space. The <i>value</i> may have any of the forms acceptable to <b><a href="/docs/linux/man/3-tk_getpixels/">Tk_GetPixels</a>(3)</b>.</dd> 
<dt><b>-height </b><i>value</i></dt> 
<dd>Specifies the height of this space. The <i>value</i> may have any of the forms acceptable to <b><a href="/docs/linux/man/3-tk_getpixels/">Tk_GetPixels</a>(3)</b>.</dd>
</dl> <dl> 
<dt><i>imageName </i><b>add text</b> ?<i>option value ...</i>?</dt> 
<dd>Creates a new text item of at the end of the last line of the compound image. Additional <i>options</i> accepted by the text type are:</dd>
</dl> <dl> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Specifies the background color of the text item.</dd> 
<dt><b>-font </b><i>name</i></dt> 
<dd>Specifies the font to be used for this text item.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Specifies the foreground color of the text item.</dd> 
<dt><b>-justify</b> <i>value</i></dt> 
<dd>When there are multiple lines of text displayed in a text item, this option determines how the lines line up with each other. <i>value</i> must be one of <b>left</b>, <b>center</b>, or <b>right</b>. <b>Left</b> means that the lines' left edges all line up, <b>center</b> means that the lines' centers are aligned, and <b>right</b> means that the lines' right edges line up.</dd> 
<dt><b>-text </b><i>string</i></dt> 
<dd>Specifies a text string to display in this text item.</dd> 
<dt><b>-underline</b> <i>value</i></dt> 
<dd>Specifies the integer index of a character to underline in the text item. 0 corresponds to the first character of the text displayed in the text item, 1 to the next character, and so on.</dd> 
<dt><b>-wraplength</b> <i>value</i></dt> 
<dd>This option specifies the maximum line length of the label string on this text item. If the line length of the label string exceeds this length, it is wrapped onto the next line, so that no line is longer than the specified length. The value may be specified in any of the standard forms for screen distances. If this value is less than or equal to 0 then no wrapping is done: lines will break only at newline characters in the text.</dd>
</dl> <dl> 
<dt><i>imageName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>image create compound</b> command.</dd> 
<dt><i>imageName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options for the image. If no <i>option</i> is specified, returns a list describing all of the available options for <i>imageName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>image create compound</b> command, except the <b>-window</b> option</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following example creates a compound image with a bitmap and a text string and places this image into a Tk <b>bitton(n)</b> widget. Notice that the image must be created after the creation of the window that it resides in.</p>
<p>set btn [button .b] set img [image create compound -window $btn] $img add line $img add bitmap -bitmap warning $img add space -width 8 $img add text -text &quot;Warning&quot; -underline 0 $btn config -image $img pack $btn</p> <h2>KEYWORDS</h2>
<p>image(n), Tix(n)</p>
