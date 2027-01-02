---
title: "blt::tile(3)"
name: "blt-tile"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-tile/"
description: "tile – Tiling versions of Tk widgets"
---

<p>tile – Tiling versions of Tk widgets</p> <h2>SYNOPSIS</h2>
<p>tile::button pathName option value...</p><p>tile::checkbutton pathName option value...</p><p>tile::frame pathName option value...</p><p>tile::label pathName option value...</p><p>tile::radiobutton pathName option value...</p><p>tile::scrollbar pathName option value...</p><p>tile::toplevel pathName option value...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The tile widgets let you create textured backgrounds. The texture is a Tk image which is tiled over the entire background of the widget. The offset of the tile usually aligns with the toplevel window so that all sub-tiles line up. However, image names containing an exlamation &quot;!&quot; (ususally as the last char) are tiled absolutely.</p> <h2>INTRODUCTION</h2>
<p>With the advent of Tk 4.0, images are now easy to create and use in applications. Images add interest to applications and they convey more information. But one area where Tk hasn't taken advantage of images is using images as textures for widgets. Since tiling is a standard feature of windowing systems, it's very easy to use images as textures.</p>
<p>Note: Wize now adds a -tile option to Tk widgets natively. However, these are retained to provide the -shadow option.</p>
<p>Tiled widgets take the standard Tk 4.0 widgets and add tiling configuration options to them. Textures are specified by the name of the image you wish to be tiled across the background of the widget.</p> <h2>EXAMPLE</h2>
<p>To add tiling to a widget, you simply create an image using Tk's <b>image</b> command and use the image name as the value for the <b>-tile</b> configuration option of the widget.</p> <pre>
image create photo my_texture -file tan_paper.gif
blt::tile::frame .f -tile my_texture</pre> <p>The image <b>my_texture</b> is added to the frame. If <b>my_texture</b> is updated, so will the widget background.</p> <pre>
image create photo my_texture -file rain.gif</pre> <p>The tile widget commands reside in the &quot;blt::tile&quot; namespace, so as not to collide with the normal Tk widgets. An easy way to add tiling to existing programs is to import the tile widget commands into the global namespace.</p> <pre>
image create photo my_texture -file tan_paper.gif
namespace import -force blt::tile::*
frame .f -tile my_texture</pre> <p>To use one image for all texturing, you can use the &quot;Tile&quot; option class name to specify the same image for all tile widgets.</p> <pre>
image create photo my_texture -file tan_paper.gif
option add *Tile my_texture</pre>  <h2>OPTIONS</h2>
<p>The following configurations options are added to the widgets. If a <b>-tile</b><b> or </b><b>-activetile</b> option is specified, it overrides the background color of the widget.</p>
<dl> 
<dt><b>-activetile </b><i>image</i></dt> 
<dd>Specifies a textured background to display when the widget is active. This option is available for the <b>tilebutton</b>, <b>tilecheckbutton</b>, <b>tileradiobutton</b>, and <b>tilescrollbar</b> widgets. <i>Image</i> is the name an image created using Tk's <b>image</b> command. The background of the widget is tiled with <i>image</i>. If <i>image</i> is <b>&quot;&quot;</b>, then the active background color is displayed. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-tile </b><i>image</i></dt> 
<dd>Specifies a textured background to display for the widget. <i>Image</i> is the name an image created using Tk's <b>image</b> command. The background of the widget is tiled with <i>image</i>. If <i>image</i> is <b>&quot;&quot;</b>, then the normal background color is displayed. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-shadow </b><i>shadow</i></dt> 
<dd>Set shadow for text.</dd> 
<dt><b>-rotate </b><i>degrees</i></dt> 
<dd>Support for rotating text in degrees, eg. 90, 180.</dd> 
<dt><b>-checksize </b><i>num</i></dt> 
<dd>Specify the size of check/radio button indicator.</dd> 
<dt><b>-icons </b><i>images</i></dt> 
<dd>Give a list of 0, or 2-9 images to use for the indicators. The first three are for normal,selected,tristate. The next three repeat but for the active state. The next three repeat but for the disabled state.</dd> 
<dt><b>-bdimage </b><i>image</i></dt> 
 
<dt><b>-activebdimage </b><i>image</i></dt> 
 
<dt><b>-disabledbdimage </b><i>image</i></dt> 
<dd>A border image that resizes to fit the widget.</dd> 
<dt><b>-bdflags </b><i>int</i></dt> 
<dd>Set to -1 to perform inner rather than outer mirror.</dd>
</dl> <h2>KEYWORDS</h2>
<p>tile, texture, button, label, radiobutton, checkbutton, scrollbar, frame, toplevel</p>
