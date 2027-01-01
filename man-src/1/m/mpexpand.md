---
title: "mpexpand(1)"
name: "mpexpand"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpexpand/"
description: "mpexpand – Markup processor"
---

<p>mpexpand – Markup processor</p> <h2>SYNOPSIS</h2>
<p>mpexpand ?-module module? format infile|- outfile|-</p><p>mpexpand.all ?-verbose? ?module?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This manpage describes a processor / converter for manpages in the doctools format as specified in <b>doctools_fmt</b>. The processor is based upon the package <b>doctools</b>.</p>
<dl> 
<dt><b>mpexpand</b> ?-module <i>module</i>? <i>format</i> <i>infile</i>|- <i>outfile</i>|-</dt> 
<dd>The processor takes three arguments, namely the code describing which formatting to generate as the output, the file to read the markup from, and the file to write the generated output into. If the <i>infile</i> is &quot;<b>-</b>&quot; the processor will read from <b>stdin</b>. If <i>outfile</i> is &quot;<b>-</b>&quot; the processor will write to <b>stdout</b>. <p>If the option <i>-module</i> is present its value overrides the internal definition of the module name.</p> <p>The currently known output formats are</p> </dd>
</dl> <dl> 
<dt><b>nroff</b></dt> 
<dd>The processor generates *roff output, the standard format for unix manpages.</dd> 
<dt><b>html</b></dt> 
<dd>The processor generates HTML output, for usage in and display by web browsers.</dd> 
<dt><b>tmml</b></dt> 
<dd>The processor generates TMML output, the Tcl Manpage Markup Language, a derivative of XML.</dd> 
<dt><b>latex</b></dt> 
<dd>The processor generates LaTeX output.</dd> 
<dt><b>wiki</b></dt> 
<dd>The processor generates Wiki markup as understood by <b>wikit</b>.</dd> 
<dt><b>list</b></dt> 
<dd>The processor extracts the information provided by <b>manpage_begin</b>.</dd> 
<dt><b>null</b></dt> 
<dd>The processor does not generate any output.</dd>
</dl> <dl> 
<dt><b>mpexpand.all</b> ?<i>-verbose</i>? ?<i>module</i>?</dt> 
<dd>This command uses <b>mpexpand</b> to generate all possible output formats for all manpages in the current directory. The manpages are recognized through the extension &quot;<i>.man</i>&quot;. If <i>-verbose</i> is specified the command will list its actions before executing them. <p>The <i>module</i> information is passed to <b>mpexpand</b>.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Possible future formats are plain text, pdf and postscript.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>expander(3tcl), format(3tcl), formatter(3tcl)</p> <h2>KEYWORDS</h2>
<p>HTML, TMML, conversion, manpage, markup, nroff</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
