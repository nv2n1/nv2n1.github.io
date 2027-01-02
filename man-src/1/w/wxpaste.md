---
title: "wxpaste(1)"
name: "wxpaste"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxpaste/"
description: "wxpaste – output a cutbuffer to stdout"
---

<p>wxpaste – output a cutbuffer to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>wxpaste [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>wxpaste</b> outputs the contents of the specified cutbuffer to stdout. If no cutbuffer is specified, the cutbuffer 0 will be used as default.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cutbuffer</b><i> number</i></dt> 
<dd>The data will be pasted from the specified cutbuffer, instead of the default 0.</dd> 
<dt><b>-display</b><i> display-name</i></dt> 
<dd>Specifies the display where wxpaste should look for the data to be pasted.</dd> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options.</dd> 
<dt><b>--selection</b> [<i>selection-name</i>]</dt> 
<dd>The data will be copied from the named selection. If cutting from the selection fails, the cutbuffer will be used. The default value for the selection name is PRIMARY.</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes.</dd>
</dl> <h2>BUGS</h2>
<p>When used without a selection name, the <i>--selection</i> option must be the last one. The syntax could be cleaned, but backwards compatibility prevents that...</p>
<p><i>INCR</i> and <i>MULTIPLE</i> selection types are not handled. Actually, only simple text selections are handled, which should be enough for most uses of a utility such as this.</p> <h2>SEE ALSO</h2>
<p><b>wxcopy</b>(1), <b>wmaker</b>(1)</p> <h2>AUTHOR</h2>
<p>This man page was written by Marcelo Magallon &lt;mmagallo@debian.org&gt;.</p>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;.</p>
