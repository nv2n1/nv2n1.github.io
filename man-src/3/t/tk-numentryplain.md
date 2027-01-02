---
title: "Tk::NumEntryPlain(3)"
name: "tk-numentryplain"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-numentryplain/"
description: "Tk::NumEntryPlain – A numeric entry widget"
---

<p>Tk::NumEntryPlain – A numeric entry widget</p> <h2>SYNOPSIS</h2>
<pre><code>use Tk::NumEntryPlain;</code></pre><h2>DESCRIPTION</h2>
<p><b>Tk::NumEntryPlain</b> defines a widget for entering integer numbers.</p>
<p><b>Tk::NumEntryPlain</b> supports all the options and methods that a normal Entry widget provides, plus the following options</p> <h2>STANDARD OPTIONS</h2>
<p><b>-repeatdelay</b> <b>-repeatinterval</b></p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>-minvalue</dt> 
<dd>Defines the minimum legal value that the widget can hold. If this value is &quot;undef&quot; then there is no minimum value (default = undef).</dd> 
<dt>-maxvalue</dt> 
<dd>Defines the maximum legal value that the widget can hold. If this value is &quot;undef&quot; then there is no maximum value (default = undef).</dd> 
<dt>-bell</dt> 
<dd>Specifies a boolean value. If true then a bell will ring if the user attempts to enter an illegal character into the entry widget, and when the user reaches the upper or lower limits when using the up/down buttons for keys (default = true).</dd> 
<dt>-textvariable</dt> 
<dd>Reference to a scalar variable that contains the value currently in the <b>NumEntry</b>. Use the variable only for reading (see &quot;CAVEATS&quot; below).</dd> 
<dt>-value</dt> 
<dd>Specifies the value to be inserted into the entry widget. Similar to the standard <b>-text</b> option, but will perform a range check on the value.</dd> 
<dt>-command</dt> 
<dd>A callback which is called if &lt;Return&gt; is pressed.</dd> 
<dt>-browsecmd</dt> 
<dd>A callback which is called every time an increment or decrement happens in the entry widget.</dd>
</dl> <h2>WIDGET METHODS</h2>
<dl> 
<dt><i></i><i>$numentry</i><i></i>-&gt;<b>incdec</b>(<i>increment</i>)</dt> 
<dd>Increment the value of the entry widget by the specified increment. If increment is 0, then perform a range check.</dd>
</dl> <h2>CAVEATS</h2>
<dl> 
<dt>-textvariable</dt> 
<dd><b>-textvariable</b> should only be used to read out the current value in the <b>NumEntry</b>. <p>Values set via <b>-textvariable</b> are not valided. Therefore it's possible to insert, e.g., 'abc', into the <b>NumEntry</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Tk::NumEntry Tk::Entry</p> <h2>HISTORY</h2>
<p>The code was extracted from <b>Tk::NumEntry</b> and slightly modified by Achim Bohnet &lt;ach@mpe.mpg.de&gt;. <b>Tk::NumEntry</b>'s author is Graham Barr &lt;gbarr@pobox.com&gt;.</p>
<p>Current maintainer is Slaven Rezic &lt;slaven@rezic.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-1998 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
