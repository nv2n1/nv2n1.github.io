---

title: "screendump(1)"
name: "screendump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-screendump/"
description: "screendump – dump the contents of a virtual console to stdout"
---

<p>screendump – dump the contents of a virtual console to stdout</p>
 <h2>SYNOPSIS</h2>
<pre><code>screendump [options] [N]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>screendump</b> command dumps the contents of virtual console <b>N</b> , (or the current console if N is omitted) to standard out.</p>
<p>Just saying</p>
<p>cat /dev/vcsN</p><p>has a similar effect.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.  </dd>
</dl> <h2>NOTES</h2>
<p>For security reasons, <b>screendump</b> uses linux devices &quot;virtual console screen&quot; and &quot;virtual console screen with attributes&quot; to give access for screendump.</p>
<p>Ensure these files exist, using</p>

<p>cd /dev for i in 0 1 2 3 ...; do
<br/> mknod vcs$i c 7 $i
<br/> mknod vcsa$i c 7 `expr 128 + $i`
<br/>
done</p>
<p>(filling in the ellipses) and give the device files appropriate permissions, or run <b>screendump</b> as root.</p>
 <h2>AUTHORS</h2>
<p>Andries Brouwer &lt;aeb@cwi.nl&gt; Manpage by Alastair McKinstry &lt;mckinstry@computer.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-setterm/">setterm</a></b>(1)</p>
