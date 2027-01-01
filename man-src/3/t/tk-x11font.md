---
title: "Tk::X11Font(3)"
name: "tk-x11font"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-x11font/"
description: "Tk::Font – a class for finding X Fonts"
---

<p>Tk::Font – a class for finding X Fonts</p> <h2>SYNOPSIS</h2>
<pre><code> use Tk::X11Font;
 $font = $widget-&gt;X11Font(foundry =&gt; 'adobe',
                       family  =&gt; 'times',
                       point   =&gt; 120
                      );
 $font = $widget-&gt;X11Font('*-courier-medium-r-normal-*-*');</code></pre><h2>DESCRIPTION</h2>
<pre>   This module can be use to interrogate the X server what fonts are
   available.
</pre> <h2>METHODS</h2> <h3>Foundry( [ $val ] )</h3> <h3>Family( [ $val ] )</h3> <h3>Weight( [ $val ] )</h3> <h3>Slant( [ $val ] )</h3> <h3>Swidth( [ $val ] )</h3> <h3>Adstyle( [ $val ] )</h3> <h3>Pixel( [ $val ] )</h3> <h3>Point( [ $val ] )</h3> <h3>Xres( [ $val ] )</h3> <h3>Yres( [ $val ] )</h3> <h3>Space( [ $val ] )</h3> <h3>Avgwidth( [ $val ] )</h3> <h3>Registry( [ $val ] )</h3> <h3>Encoding( [ $val ] )</h3>
<p>Set the given field in the font name to $val if given and return the current or previous value</p> <h3>Name( [ $max ] )</h3>
<p>In a list context it returns a list of all font names that match the fields given. It will return a maximum of $max names, or 128 if $max is not given.</p>
<p>In a scalar contex it returns the first matching name or undef</p> <h3>Clone( [ key =&gt; value, [ ...]] )</h3>
<p>Create a duplicate of the curent font object and modify the given fields</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;Graham.Barr@tiuk.ti.com&gt;</p> <h2>HISTORY</h2>
<p>11-Jan-96 Initial version</p>
<p>08-Nov-98 Renamed for Tk800.012</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1995-1996 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
