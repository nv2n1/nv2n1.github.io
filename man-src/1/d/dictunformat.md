---
title: "dictunformat(1)"
name: "dictunformat"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dictunformat/"
description: "dictunformat – create a raw database file from a .dict and .index file"
---

<p>dictunformat – create a raw database file from a .dict and .index file</p> <h2>SYNOPSIS</h2>
<pre><code>dictunformat [OPTIONS] index_filename</code></pre><h2>DESCRIPTION</h2>
<p><b>dictunformat</b> takes a dictionary index file as a parameter and a dictionary database file on stdin and outputs a raw database that may be used to create a <b>DICT</b> database by <b>dictfmt -t.</b> This may be useful if it is desired to create a dictionary for a locale other than that for which the original was created, or if it is desired to correct or supplement a pre-existing dictionary.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>displays a usage message and exits.</dd> 
<dt><b>--headword-separator</b><i> sep</i></dt> 
<dd>sep is the headword separator used when creating the origianl dictionary. (See --headword-separator in <b>dictfmt (1)</b>).</dd> 
<dt><b>index_filename</b></dt> 
<dd>is the .index file of the original dictionary.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>dictunformat</b> was written by Aleksey Cheusov &lt;vle@gmx.net&gt;. <br/> This manual page was written by Robert D. Hilliard &lt;hilliard@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>dictd</b>(8), <b>dictfmt</b>(1)</p>
