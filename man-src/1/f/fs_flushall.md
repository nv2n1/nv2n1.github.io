---
title: "fs_flushall(1)"
name: "fs_flushall"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_flushall/"
description: "fs_flushall – Force the AFS Cache Manager to discard all data"
---

<p>fs_flushall – Force the AFS Cache Manager to discard all data</p> <h2>SYNOPSIS</h2>
<p>fs flushall [-help]</p><p>fs flusha [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs flushall</b> command flushes all data from the AFS cache.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command.</dd>
</dl> <h2>OUTPUT</h2>
<p>This command has no output.</p> <h2>EXAMPLES</h2>
<p>Aside from the help, there is only one way to run <b>fs flushall</b>, which is as follows:</p>

<pre>   % fs flushall
   %
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>No special privileges are required for this command.</p> <h2>SEE ALSO</h2>
<p><b>fs_flush</b>(1), <b>fs_flushmount</b>(1), <b>fs_flushvolume</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
