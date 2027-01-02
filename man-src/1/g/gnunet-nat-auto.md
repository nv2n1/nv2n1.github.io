---
title: "gnunet-nat-auto(1)"
name: "gnunet-nat-auto"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-nat-auto/"
description: "gnunet-nat-auto – autoconfigure and test NAT traversal"
---

<p><code>gnunet-nat-auto</code> – autoconfigure and test NAT traversal</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-nat-auto</code></td> <td>[<code>-a</code> | <code>--auto</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-S</code> <var>NAME</var> | <code>--section=</code><var>NAME</var>] [<code>-t</code> | <code>--tcp</code>] [<code>-u</code> | <code>--udp</code>] [<code>-w</code> | <code>--write</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-nat-auto</code> allows testing various NAT traversal functions, as well as attempting auto-configuration. The options are as follows:</p>
<dl> 
<dt><code>-a</code> | <code>--auto</code></dt> 
<dd>Attempt auto-configuration for NAT traversal.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file <var>FILENAME</var>.</dd> 
<dt><code>-S</code> <var>NAME</var> | <code>--section=</code><var>NAME</var></dt> 
<dd>Name of the configuration section with details about the configuration to test. For example &quot;transport-tcp&quot;.</dd> 
<dt><code>-t</code> | <code>--tcp</code></dt> 
<dd>Use TCP.</dd> 
<dt><code>-u</code> | <code>--udp</code></dt> 
<dd>Use UDP.</dd> 
<dt><code>-w</code> | <code>--write</code></dt> 
<dd>Write configuration to configuration file, useful in combination with auto-configuration (<code>-a</code>).</dd>
</dl> <h2>EXAMPLES</h2> <h3>Automatic configuration:</h3>
<p><code># gnunet-nat-auto -aw</code></p>
<p>Probe and write result to configuration</p> <h3>Test configuration:</h3>
<p><code># gnunet-nat-auto -t -S transport-tcp</code></p>
<p>Test TCP configuration</p>

<p><code># gnunet-nat-auto -t -S transport-http</code></p>
<p>Test HTTP configuration</p>

<p><code># gnunet-nat-auto -u -S transport-udp</code></p>
<p>Test UDP configuration</p> <h2>SEE ALSO</h2>
<p>gnunet-nat(1), gnunet-transport(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
