---
title: "ttk_image(3)"
name: "ttk_image"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_image/"
description: "ttk_image – Define an element based on an image"
---

<p>ttk_image – Define an element based on an image</p> <h2>SYNOPSIS</h2>
<p>ttk::style element create name image imageSpec ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <i>image</i> element factory creates a new element in the current theme whose visual appearance is determined by Tk images. <i>imageSpec</i> is a list of one or more elements. The first element is the default image name. The rest of the list is a sequence of <i>statespec / value</i> pairs specifying other images to use when the element is in a particular state or combination of states.</p> <h2>OPTIONS</h2>
<p>Valid <i>options</i> are:</p>
<dl> 
<dt><b>-border</b> <i>padding</i></dt> 
<dd><i>padding</i> is a list of up to four integers, specifying the left, top, right, and bottom borders, respectively. If fewer than four elements are specified, <i>bottom</i> defaults to <i>top</i>, <i>right</i> defaults to <i>left</i>, and <i>top</i> defaults to <i>left</i>. In other words, a list of three numbers specify the left, vertical, and right border; a list of two numbers specify the horizontal and the vertical border; a single number specifies the same border all the way around the element. See <b>IMAGE STRETCHING</b>, below.</dd> 
<dt><b>-height </b><i>height</i></dt> 
<dd>Specifies a minimum height for the element. If less than zero, the base image's height is used as a default.</dd> 
<dt><b>-padding</b> <i>padding</i></dt> 
<dd>Specifies the element's interior padding. The padding is a list of up to four length specifications <i>left top right bottom</i>. If fewer than four elements are specified, <i>bottom</i> defaults to <i>top</i>, <i>right</i> defaults to <i>left</i>, and <i>top</i> defaults to <i>left</i>. In other words, a list of three numbers specify the left, vertical, and right padding; a list of two numbers specify the horizontal and the vertical padding; a single number specifies the same padding all the way around the widget. Defaults to <b>-border</b> if not specified.</dd> 
<dt><b>-sticky</b> <i>spec</i></dt> 
<dd>Specifies how the image is placed within the final parcel. <i>spec</i> contains zero or more characters “n”, “s”, “w”, or “e”.</dd> 
<dt><b>-width </b><i>width</i></dt> 
<dd>Specifies a minimum width for the element. If less than zero, the base image's width is used as a default.</dd>
</dl> <h2>IMAGE STRETCHING</h2>
<p>If the element's allocated parcel is larger than the image, the image will be placed in the parcel based on the <b>-sticky</b> option. If the image needs to stretch horizontally (i.e., <b>-sticky ew</b>) or vertically (<b>-sticky ns</b>), subregions of the image are replicated to fill the parcel based on the <b>-border</b> option. The <b>-border</b> divides the image into 9 regions: four fixed corners, top and left edges (which may be tiled horizontally), left and right edges (which may be tiled vertically), and the central area (which may be tiled in both directions).</p>
<p>An image element that is not meant to claim any space (for example when used as a background image) should use <b>-width 0</b> and <b>-height 0</b>.</p> <h2>EXAMPLE</h2> <pre>set img1 [image create photo -file button.png]
set img2 [image create photo -file button-pressed.png]
set img3 [image create photo -file button-active.png]
ttk::style element create Button.button image \
    [list $img1  pressed $img2  active $img3] \
    -border {2 4} -sticky we</pre> <h2>SEE ALSO</h2>
<p>ttk::intro(3tk), ttk::style(3tk), ttk_vsapi(3tk), image(3tk), photo(3tk)</p> <h2>KEYWORDS</h2>
<p>style, theme, appearance, pixmap theme, image</p>
