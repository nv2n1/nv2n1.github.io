---
title: "Tk::demos::widget_lib::slide(3)"
name: "tk-demos-widget_lib-slide"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-demos-widget_lib-slide/"
description: "Tk::SlideSwitch – a 2 position horizontal or vertical switch."
---

<p>Tk::SlideSwitch – a 2 position horizontal or vertical switch.</p> <h2>SYNOPSIS</h2>
<pre><code> use Tk::SlideSwitch;
 my $sl = $frame1-&gt;SlideSwitch(
     -bg          =&gt; 'gray',
     -orient      =&gt; 'horizontal',
     -command     =&gt; [$self =&gt; 'on'],
     -llabel      =&gt; [-text =&gt; 'OFF', -foreground =&gt; 'blue'],
     -rlabel      =&gt; [-text =&gt; 'ON',  -foreground =&gt; 'blue'],
     -troughcolor =&gt; 'tan',
 )-&gt;pack(qw/-side left -expand 1/);</code></pre><h2>DESCRIPTION</h2>
<p>Tk::SlideSwitch is a Frame based composite mega-widget featuring a binary Scale widget surrounded by two Label widgets. The Scale's value can be either 0 or 1. The Labels are positioned to the left and right of the Scale if its orientation is horizontal, else on the top and bottom of the Scale.</p> <h2>OPTIONS</h2>
<p>In addition to all Scale options, the following option/value pairs are also supported:</p>
<dl> 
<dt><b>-llabel</b></dt> 
<dd>A reference to an array of left (or top) Label configuration options.</dd> 
<dt><b>-rlabel</b></dt> 
<dd>A reference to an array of right (or bottom) Label configuration options.</dd>
</dl> <h2>METHODS</h2>
<p>There are no special methods.</p> <h2>ADVERTISED WIDGETS</h2>
<p>Component subwidgets can be accessed via the <b>Subwidget</b> method. This mega widget has no advertised subwidgets.</p> <h2>EXAMPLE</h2>
<p>See Synopsis.</p> <h2>BUGS</h2>
<p>This widget uses only the pack geometry manager.</p> <h2>AUTHOR</h2>
<p>sol0@Lehigh.EDU</p>
<p>Copyright (C) 2002 - 2003, Steve Lidie. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>KEYWORDS</h2>
<p>SlideSwitch, Scale</p>
