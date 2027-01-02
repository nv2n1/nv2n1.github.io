---
title: "jzexe(6)"
name: "jzexe"
section: "6"
letter: "j"
url: "/docs/linux/man/6-jzexe/"
description: "jzexe – Generates standalone Z-Code programs"
---

<p>jzexe – Generates standalone Z-Code programs</p> <h2>SYNOPSIS</h2>
<pre><code>jzexe &lt;story file&gt; [jzip program]
jzexe -x &lt;standalone program&gt;
jzexe</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>jzexe</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>jzexe</b> is a program that generates a standalone Z-Code executable program by gluing <b>jzip</b> and the specified Z-Code program together. It assumes <b>jzip</b> is located at /usr/games/jzip, which can be overridden by the command line. It calls a standalone executable &lt;story file&gt;.exe, and saves its output in the current directory.</p>
<p><b>jzexe</b> can also extract Z-Code programs from the executables it creates.</p> <h2>OPTIONS</h2>
<p>A summary of options are included below.</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Extract a program from a stand alone executable, naming it &lt;standalone name&gt;.z&lt;z-code version&gt;</dd>
</dl>
<p>Run <b>jzexe</b> with no arguments to view invocation options.</p> <h2>SEE ALSO</h2>
<p><b>jzip</b>(6),<b>/usr/share/doc/jzip/Jzexe.txt.gz</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Michael Stroucken &lt;stroucki@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
