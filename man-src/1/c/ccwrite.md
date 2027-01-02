---
title: "ccwrite(1)"
name: "ccwrite"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccwrite/"
description: "ccwrite – a command-line interface to cclib"
---

<p>ccwrite – a command-line interface to cclib</p>
 <h2>SYNOPSIS</h2>
<pre><code>ccwrite [options] [outputtype] [file(s)]</code></pre><h2>DESCRIPTION</h2>
<p>:B ccwrite is a simple command-line interface to cclib that allows one to parse one or more computational chemistry output files and convert them into the given format.</p>
 <h2>OPTIONS</h2>
<p>These options are currently supported:</p>

<dl> 
<dt><b>-t, --terse</b></dt> 
<dd>CJSON by default is not indented for readability to save space. This option is indented for readability.</dd> 
<dt><b>-u, --future</b></dt> 
<dd>Use experimental features (currently optdone_as_list).</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Enable more verbose parsing output (only errors by default).</dd>
</dl>
<p>The output format to write can be one of 'json', 'cjson', 'cml', 'xyz' whereas 'json' and 'cjson' are identical. Further one or more computational chemistry output files to parse and convert.</p>
 <h2>AUTHOR</h2>
<p>This manpage was written by <b>Daniel Leidert</b> &lt;dleidert@debian.org&gt; for the Debian distribution (but may be used by others).</p>
