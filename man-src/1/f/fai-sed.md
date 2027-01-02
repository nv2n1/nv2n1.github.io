---
title: "fai-sed(1)"
name: "fai-sed"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fai-sed/"
description: "fai-sed – call sed on a file but check for changes before writing"
---

<p>fai-sed – call sed on a file but check for changes before writing</p> <h2>SYNOPSIS</h2>
<pre><code>fai-sed CMD FILE</code></pre><h2>DESCRIPTION</h2>
<p>Execute a sed script - here called CMD - on FILE but do not overwrite the file if nothing changes. If $target is defined, use it as prefix for the path to FILE.</p>
<p>The exit status 0 indicates success. A nonzero value indicates failure.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-E</b></dt> 
<dd>If fai-sed changed the file exit with 9 instead of 0.</dd> 
<dt><b>-n</b></dt> 
<dd>Dry run. Print if file would have changed, but do not change it.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ fai-sed 's/foo/bar/g' /etc/motd</p>
<p>Replace foo with bar in file /etc/motd.</p>
<p>$ fai-sed 's/123/ABC/g; /XXX/d' /etc/motd</p>
<p>Replace 123 with ABC and delete all lines which contain the string XXX.</p> <h2>SEE ALSO</h2>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use fai-monitor. The FAI homepage is https://fai-project.org.</p> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
