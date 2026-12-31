---

title: "ffset(1)"
name: "ffset"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffset/"
description: "ffset – set force-feedback device parameters"
---

<p>ffset – set force-feedback device parameters</p> <h2>SYNOPSIS</h2>
<pre><code>ffset &lt;device&gt; [-g &lt;gain&gt;] [-a &lt;autocenter strength&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>ffset sets the gain and autocenter strength of a force-feedback device.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;<i>device</i>&gt;</dt> 
<dd>The device to configure.</dd> 
<dt><b>-g</b> &lt;<i>gain</i>&gt;</dt> 
<dd>The gain (0-100).</dd> 
<dt><b>-a</b> &lt;<i>autocenter strength</i>&gt;</dt> 
<dd>The autocenter strength (0-100).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffcfstress/">ffcfstress</a></b>(1), <b><a href="/docs/linux/man/1-ffmvforce/">ffmvforce</a></b>(1), <b><a href="/docs/linux/man/1-fftest/">fftest</a></b>(1), <b><a href="/docs/linux/man/1-jscal/">jscal</a></b>(1), <b><a href="/docs/linux/man/1-jstest/">jstest</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>ffset</b> was written by Johann Deneux.</p>
<p>This manual page was written by Stephen Kitt &lt;steve@sk2.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>ffmvforce</b> dated May 30, 2001.</p>
