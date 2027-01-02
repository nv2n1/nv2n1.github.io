---
title: "i-ls(1)"
name: "i-ls"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-ls/"
description: "i-ls – display file stat and checksum information for files"
---

<p>i-ls – display file stat and checksum information for files</p> <h2>SYNOPSIS</h2>
<p>i-ls [-s] filename</p><p>i-ls [-s] dirname</p><p>Specify a filename for i-ls to examine, or specify a directory with dirname to examine all the files in the directory.</p><dl> 
<dt><b>-s</b></dt> 
<dd> <p>Do not show/calculate checksums for all regular files.</p>  </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>integrit</i> system detects intrusion by detecting when trusted files have been altered.</p>
<p><i>integrit</i> records information about files in a database. <i>i-ls</i> allows the user to see that information for live files.</p>
<p>The output syntax is the same as that of <i>integrit.</i></p>
 <h2>EXAMPLES</h2><p> i-ls /tmp/foo.txt</p>
<p>shows file stat attributes for the file, &quot;/tmp/foo.txt&quot;.</p>
<p> <br/> i-ls /tmp</p>
<p>shows file stat attributes for all files in the directory, &quot;/tmp&quot;.</p>
<p> <br/> i-ls -s /tmp</p>
<p>shows file stat attributes for all files in the directory, &quot;/tmp&quot;, also including also checksums for all regular files.</p>
 <h2>AUTHOR</h2>
<p>Ed L Cashin &lt;ecashin@users.sourceforge.net&gt;</p>
<p>See the integrit web site for up to date releases and information at</p>
<p> <br/> http://integrit.sourceforge.net/</p>
 <h2>SEE ALSO</h2>
<p><i>Integrit File Verification System Manual</i> (info), <a href="/docs/linux/man/2-lstat/">lstat</a>(2)</p>
