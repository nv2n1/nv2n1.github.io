---
title: "kw-diff(1)"
name: "kw-diff"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-diff/"
description: "kw-diff – Diff tool -"
---

<p>kw-diff - Diff tool -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (df | diff) &lt;file1&gt; &lt;file2&gt; [--no-interactive] [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p>This is a wrapper to some useful usage of the diff command. By default, it shows diff files side-by-side in an interactive way. If instead of files, two directories are passed to the command, it shows which files are on &lt;folder1&gt; but not on &lt;folder2&gt;.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--no-interactive:</b></dt> 
<dd>This option displays all diff in two columns at once.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its progress. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd>
</dl>
