---
title: "dtrace_io(4)"
name: "dtrace_io"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dtrace_io/"
description: "dtrace_io – a DTrace provider for tracing events related to disk I/O"
---

<p><code>dtrace_io</code> – a DTrace provider for tracing events related to disk I/O</p> <h2>SYNOPSIS</h2>
<pre><code>io:::start(struct bio *, struct devstat *);
io:::done(struct bio *, struct devstat *);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>io</code> provider allows the tracing of disk I/O events. The <code>io:::start</code>() probe fires when a I/O request is about to be sent to the backing driver of a disk(9) object. This occurs after all GEOM(4) transformations have been performed on the request. The <code>io:::done</code>() probe fires when a I/O request is completed. Both probes take a <var>struct bio *</var> representing the I/O request as their first argument. The second argument is a <var>struct devstat *</var> for the underlying disk(9) object.</p> <h2>ARGUMENTS</h2>
<p>The fields of <var>struct bio</var> are described in the g_bio(9) manual page, and the fields of <var>struct devstat</var> are described in the devstat(9) manual page. Translators for the <var>bufinfo_t</var> and <var>devinfo_t</var> D types are defined in /usr/lib/dtrace/io.d.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/lib/dtrace/io.d</dt> 
<dd>DTrace type and translator definitions for the <code>io</code> provider.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following script shows a per-process breakdown of total I/O by disk device:</p> <pre>#pragma D option quiet

io:::start
{
        @[args[1]-&gt;device_name, execname, pid] = sum(args[0]-&gt;bio_bcount);
}

END
{
        printf(&quot;%10s %20s %10s %15s\n&quot;, &quot;DEVICE&quot;, &quot;APP&quot;, &quot;PID&quot;, &quot;BYTES&quot;);
        printa(&quot;%10s %20s %10d %15@d\n&quot;, @);
}</pre> <h2>COMPATIBILITY</h2>
<p>This provider is not compatible with the <code>io</code> provider found in Solaris, as its probes use native FreeBSD argument types.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), devstat(9), SDT(9)</p> <h2>HISTORY</h2>
<p>The <code>io</code> provider first appeared in FreeBSD 9.2 and 10.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Mark Johnston &lt;<a href="mailto:markj@FreeBSD.org">markj@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>io:::wait-start</code>() and <code>io:::wait-done</code>() probes are not currently implemented on FreeBSD.</p>
