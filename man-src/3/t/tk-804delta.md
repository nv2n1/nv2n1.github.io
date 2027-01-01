---
title: "Tk::804delta(3)"
name: "tk-804delta"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-804delta/"
description: "Tk::804delta – what is new for perl/Tk 804"
---

<p>Tk::804delta – what is new for perl/Tk 804</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the Tk800 series and the Tk804 series.</p> <h2>Incompatible Changes</h2>
<p>In Tk804.028, there are some additional incompatible changes:</p>
<p>Return values of some <b>Tk::Wm</b> methods (e.g. <b>aspect</b>, <b>wmGrid</b>, <b>iconposition</b>, <b>resizable</b> ...) were changed from returning tclish lists (e.g. &quot;1 2 3 4&quot;) to perlish lists (1,2,3,4).</p>
<p><b>Tk::Wm::wmTracing</b> needs argument for setting on/off, without argument just return the current value.</p>
<p>All Tk804 releases have the following incompatible changes:</p>
<p>Tk804 will only work with perl 5.8.0 and above. For older perl versions look for Tk800.025.</p>
<p><b>curselection</b> of <b>Tk::Listbox</b> now returns an array reference in scalar context. This means you have to write</p>

<pre>        my(@selected) = $listbox-&gt;curselection
</pre>
<p>or</p>

<pre>        my(@selected) = @{ $listbox-&gt;curselection }
</pre>
<p>now.</p>
<p>The <b>fontActual</b> method now returns the pixel value instead of the point value for <b>-size</b>. Pixel values are expressed as negative numbers.</p>
<p>Some enhancements from the &quot;dash&quot; patches are lost for now (i.e. <b>-tile</b>, <b>-troughtile</b> ...).</p>
<p>The <b>-state</b> option is not available anymore for <b>Tk::Text</b> tags. Use <b>-elide</b> instead.</p> <h2>Enhancements</h2>
<p>Tk804 is Unicode-aware.</p>
<p>It is possible to build Tk with Xft support on X11. This is strongly recommened if you are planning to make use of Unicode rendering capabilities of Tk. It also gives anti-aliased fonts for regular text (if you have TrueType or Type1 fonts and they are in your fontconfig config file).</p>
<p>The new method <b>chooseDirectory</b> is available as a standard directory selector.</p>
<p><b>Tk::PNG</b> and <b>Tk::JPEG</b> are bundled now with the perl/Tk distribution, providing support for the image formats <b>png</b> and <b>jpeg</b>.</p>
<p>Improvements to <b>Tk::Listbox</b>: new option <b>-activestyle</b>, new methods <b>itemconfigure</b> and <b>itemcget</b>, new virtual event <b>&lt;&lt;ListboxSelect&gt;&gt;</b>.</p>
<p>More tests.</p> <h2>New Widgets</h2>
<dl> 
<dt>Tk::Labelframe</dt> 
<dd>An alternative to <b>Tk::LabFrame</b>.</dd> 
<dt>Tk::Panedwindow</dt> 
<dd>An alternative to <b>Tk::Adjuster</b>.</dd> 
<dt>Tk::Spinbox</dt> 
<dd>An alternative to the CPAN module <b>Tk::NumEntry</b>.</dd>
</dl>     <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.tk newsgroup.</p>
<p>If you believe you have an unreported bug, please send a mail to &lt;ptk@lists.stanford.edu&gt; and/or &lt;nick@ing-simmons.net&gt;. Be sure to trim your bug down to a tiny but sufficient test case.</p> <h2>SEE ALSO</h2>
<p>Tk, &quot;Changes&quot; file in the Perl/Tk distribution.</p>
