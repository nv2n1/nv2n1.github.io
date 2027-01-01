---

title: "smtpping(1)"
name: "smtpping"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smtpping/"
description: "smtpping – SMTP benchmarking and measurement tool"
---

<p><code>smtpping</code> – SMTP benchmarking and measurement tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>smtpping</code></td> <td>[<code>-dqrJ46C</code>] [<code>-p</code> <var>port</var>] [<code>-w</code> <var>wait</var>] [<code>-c</code> <var>count</var>] [<code>-P</code> <var>parallel</var>] [<code>-s</code> <var>size</var>] [<code>-f</code> <var>file</var>] [<code>-H</code> <var>hello</var>] [<code>-S</code> <var>sender</var>] <var>recipient</var> [<var>@server</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>smtpping</code> is a small tool that performs SMTP server delay, delay variation and throughput measurements.</p>
<p>It must be invoked with the <var>recipient</var> email address. Normally, the <var>server</var> should also be specified (prefixed with @); otherwise <code>smtpping</code> will try to find the recipient domain's MX record, falling back on A/AAAA records.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-4</code></dt> 
<dd>Use IPv4.</dd> 
<dt><code>-6</code></dt> 
<dd>Use IPv6.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Specifies the TCP port to use (default: 25).</dd> 
<dt><code>-w</code> <var>wait</var></dt> 
<dd>Time in milliseconds to wait between pings (default: 1000).</dd> 
<dt><code>-c</code> <var>count</var></dt> 
<dd>Number of pings to send (default: unlimited).</dd> 
<dt><code>-P</code> <var>processes</var></dt> 
<dd>Number of parallel worker processes (default: 1). To measure throughput, it's recommended to use <code>-r</code> and <code>-w0</code> with this option.</dd> 
<dt><code>-s</code> <var>size</var></dt> 
<dd>Ping message size in kilobytes (default: 10). Cannot be used in conjunction with the <code>-f</code> option.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Send the specified email file (message/rfc822) instead of a generated message. Cannot be used in conjunction with the <code>-s</code> option.</dd> 
<dt><code>-H</code> <var>helo</var></dt> 
<dd>HELO name (default: localhost.localdomain).</dd> 
<dt><code>-S</code> <var>sender</var></dt> 
<dd>Sender address (default: &lt;&gt;).</dd> 
<dt><code>-C</code></dt> 
<dd>Use CHUNKING (BDAT)</dd> 
<dt><code>-r</code></dt> 
<dd>Display rate instead of transaction delays. To measure throughput, it's recommended to use <code>-w0</code> and possibly <code>-P</code> with this option.</dd> 
<dt><code>-q</code></dt> 
<dd>Display less verbose output.</dd> 
<dt><code>-d</code></dt> 
<dd>Display more verbose output.</dd>
</dl> <h2>AUTHORS</h2>
<p>The <code>smtpping</code> program was written by Anders Berggren &lt;<a href="mailto:anders@desh.se">anders@desh.se</a>&gt; and Erik Lax &lt;<a href="mailto:erik@datahack.se">erik@datahack.se</a>&gt; for Halon Security AB.</p>
