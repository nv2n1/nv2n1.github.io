---

title: "genresscript(1)"
name: "genresscript"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genresscript/"
description: "genresscript – generate resource script from PE and NE binaries"
---

<p>genresscript – generate resource script from PE and NE binaries</p> <h2>SYNOPSIS</h2>
<pre><code>genresscript [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>genresscript</b> command. This manual page was written for the Debian GNU distribution because the original program does not have a manual page.</p>
<p>Genresscript takes any number of PE or NE binaries, and outputs a resource script with all resources from the binaries listed. (Everything but the destination filename will be filled in in the script.) This is useful when you already have extracted images and want to create a resource script of them.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
 
<dt><b>--type=ID</b></dt> 
<dd>list resources of this type instead of group_icon</dd> 
<dt><b>-b</b></dt> 
 
<dt><b>--base=PATH</b></dt> 
<dd>the default extraction name of all resources</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--sort</b></dt> 
<dd>sort alphabetically instead of using order in binary</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-extresso/">extresso</a></b>(1), <b><a href="/docs/linux/man/1-icotool/">icotool</a></b>(1), <b><a href="/docs/linux/man/1-wrestool/">wrestool</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Colin Watson &lt;cjwatson@debian.org&gt; and Oskar Liljeblad &lt;oskar@osk.mine.nu&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 Colin Watson</p>
<p>Copyright © 2001 Oskar Liljeblad</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
