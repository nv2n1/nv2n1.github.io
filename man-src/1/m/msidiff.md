---
title: "msidiff(1)"
name: "msidiff"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msidiff/"
description: "msidiff – compare Windows Installer packages"
---

<p>msidiff – compare Windows Installer packages</p> <h2>SYNOPSIS</h2>
<pre><code>msidiff [&lt;option&gt; [&lt;option&gt; ...]] [&lt;diff-options&gt;] &lt;source MSI&gt; &lt;target MSI&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>msidiff</b> compares Windows Installer packages (.MSI files).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--tables</b></dt> 
<dd>Compare MSI tables as text. This is the default.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Compare the file lists in the packages.</dd> 
<dt><b>-L</b>, <b>--long-list</b></dt> 
<dd>Compare the detailed file lists in the packages.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<p>More than one of <b>-t</b>, <b>-l</b> or <b>-L</b> may be specified.</p>
<p>&lt;<i>diff-options</i>&gt; are passed to <b><a href="/docs/linux/man/1-diff/">diff</a>(1)</b>. The first repeated argument of the above or the first argument starting with a `-' but not a valid <b>msidiff</b> option starts &lt;<i>diff-options</i>&gt;, the first argument not starting with `-' ends them. By default, &lt;<i>diff-options</i>&gt; is <b>-Nup</b> for contents, <b>-U0</b> for others, and <b>-r</b> which is always passed.</p> <h2>AUTHORS</h2>
<p><b>msidiff</b> was written by Ville Skyttä for Red Hat, Inc. This manual page was adapted from the program usage information by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>msidiff</b> version 0.93.</p>
