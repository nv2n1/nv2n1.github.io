---
title: "Tk::WidgetDemo(3)"
name: "tk-widgetdemo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-widgetdemo/"
description: "Tk::WidgetDemo – create a standard widget demonstration window."
---

<p>Tk::WidgetDemo – create a standard widget demonstration window.</p> <h2>SYNOPSIS</h2>
<pre><code> use WidgetDemo;
 my $TOP = $MW-&gt;WidgetDemo(
     -name             =&gt; $demo,
     -text             =&gt; 'Learn how to write a widget demonstration!',
     -title            =&gt; 'WidgetDemo Demonstration',
     -iconname         =&gt; 'WidgetDemo',
     -geometry_manager =&gt; 'grid',
     -font             =&gt; $FONT,
 );</code></pre><h2>DESCRIPTION</h2>
<p>This constructor builds a standard widget demonstration window, composed of three frames. The top frame contains descriptive demonstration text. The bottom frame contains the &quot;Dismiss&quot; and &quot;See Code&quot; buttons. The middle frame is demonstration container, which came be managed by either the pack or grid geometry manager.</p>
<p>The -text attribute is supplied to a Label widget, which is left-adjusted with -wraplength set to 4 inches. If you require different specifications then pass an array to -text; the first element is the text string and the remaining array elements are standard Label widget attributes - WidgetDemo will rearrange things as required..</p>

<pre>    -text =&gt; ['Hello World!', qw/-wraplength 6i/],
</pre> <h2>AUTHOR</h2>
<p>Steve Lidie &lt;Stephen.O.Lidie@Lehigh.EDU&gt;</p> <h2>HISTORY</h2>
<p>lusol@Lehigh.EDU, LUCC, 97/02/11 lusol@Lehigh.EDU, LUCC, 97/06/07 Stephen.O.Lidie@Lehigh.EDU, LUCC, 97/06/07 <br/> . Add <b>Delegates()</b> call that obviates the need for <b>Top()</b>. Many thanks to <br/> Achim Bohnet for this patch. <br/> . Fix -title so that it works.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997 - 1998 Stephen O. Lidie. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
