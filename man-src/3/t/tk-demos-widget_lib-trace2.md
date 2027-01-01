---
title: "Tk::demos::widget_lib::trace2(3)"
name: "tk-demos-widget_lib-trace2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-demos-widget_lib-trace2/"
description: "Tk::TraceText – Text contents defined by a traced variable."
---

<p>Tk::TraceText – Text contents defined by a traced variable.</p> <h2>SYNOPSIS</h2>
<pre><code> $tt = $parent-&gt;TraceText(-option =&gt; value, ... );</code></pre><h2>DESCRIPTION</h2>
<p>Create a new <b>TraceText</b> widget that is derived from the standard <b>Text</b> widget. Because it inherits all the base options and methods it behaves just like a <b>Text</b> widget. Additionally, <b>TraceText</b> adds a -textvariable option, which is a reference to a Perl scalar that defines the contents of the widget.</p>
<p>Based on the Tcl/Tk TracedText &quot;overridden widget&quot; by Kevin Kenny.</p>
<dl> 
<dt><b>-textvariable</b></dt> 
<dd>A scalar reference. The value of the variable defines the contents of the TraceText widget. Using the keyboard to insert or delete text changes the value of the variable, and changing the variable alters the contents of the TraceText widget.</dd>
</dl> <h2>METHODS</h2>
<p>Standard Text widget methods.</p> <h2>ADVERTISED SUBWIDGETS</h2>
<p>None.</p> <h2>EXAMPLE</h2>
<pre> my $tt = $mw-&gt;TraceText( -textvariable =&gt; \$scalar );
</pre> <h2>AUTHOR</h2>
<p>Stephen.O.Lidie@Lehigh.EDU</p>
<p>Copyright (C) 2003 - 2004, Steve Lidie. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>KEYWORDS</h2>
<p>text, trace</p>
