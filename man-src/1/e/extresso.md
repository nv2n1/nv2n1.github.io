---

title: "extresso(1)"
name: "extresso"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extresso/"
description: "extresso – wrapper for wrestool and icotool"
---

<p>extresso – wrapper for wrestool and icotool</p> <h2>SYNOPSIS</h2>
<pre><code>extresso [OPTIONS]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>extresso</b> command. This manual page was written for the Debian GNU distribution because the original program does not have a manual page.</p>
<p>Extresso reads resource scripts, and uses wrestool to extract the listed resources and icotool to convert them (if necessary).</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<dl> 
<dt><b>-o,</b>--output=DIR</dt> 
<dd>Where to place extracted files (default `.').</dd> 
<dt><b>--format=FORMAT</b></dt> 
<dd>Extraction format of icon resources, passed to icotool.</dd> 
<dt><b>-b,</b>--base=DIR</dt> 
<dd>Base directory of local files in scripts. (This will be appended to ``file'' lines in the scripts.)</dd> 
<dt><b>-i,</b>--interactive</dt> 
<dd>Prompt before extraction.</dd> 
<dt><b>-v,</b>--verbose</dt> 
<dd>Explain what is being done.</dd> 
<dt><b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Extract all resources from shell32.dll using the resource script ``win98_shell32'', assuming it is available in ``/windows/windows/system/shell32.dll'', and placing output in ``out/'':</p>
<p> <br/> $ extresso ../data/resscripts/win98_shell32 --base=/windows/windows --output=out/ <br/> $ find out/ -type f | wc -l <br/> 339 <br/> $</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-genresscript/">genresscript</a></b>(1), <b><a href="/docs/linux/man/1-icotool/">icotool</a></b>(1), <b><a href="/docs/linux/man/1-wrestool/">wrestool</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Colin Watson &lt;cjwatson@debian.org&gt; and Oskar Liljeblad &lt;oskar@osk.mine.nu&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 Colin Watson</p>
<p>Copyright © 2001 Oskar Liljeblad</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
