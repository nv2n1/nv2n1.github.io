---

title: "mlmmj-bounce(1)"
name: "mlmmj-bounce"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlmmj-bounce/"
description: "mlmmj-bounce – bounce handling utility for mlmmj"
---

<p><code>mlmmj-bounce</code> – bounce handling utility for mlmmj</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mlmmj-bounce</code></td> <td><code>--L</code> <var>/path/to/list</var> [<code>-a</code> <var>john=doe.org</var> | <code>-d</code>] [<code>-n</code> <var>num</var> | <code>-p</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>-a</code></dt> 
<dd>Address string that bounces</dd> 
<dt><code>-d</code></dt> 
<dd>Parse the mail to extract the address via the DSN (RFC1891)</dd> 
<dt><code>-h</code></dt> 
<dd>Print help</dd> 
<dt><code>-L</code> <var>path</var></dt> 
<dd>Full path to list directory</dd> 
<dt><code>-n</code></dt> 
<dd>Message number in the archive that bounced</dd> 
<dt><code>-p</code></dt> 
<dd>Send out a probe</dd> 
<dt><code>-V</code></dt> 
<dd>Print version</dd>
</dl>
<p><code>mlmmj-bounce</code> is used to handle mails that are bouncing. When a mail arrives to the system, mlmmj-bounce will register in &lt;listdir&gt;/bounce/&lt;addrstring&gt; info about which number that bounced at what time. An example of such a line could be:</p> <pre>109:1094409801 # Sun Sep  5 20:43:21 2004</pre> <p>The above shows that message number 109 bounced 1094409801 seconds after epoch which is in human date stamps is Sunday September 5th 20:43:21 2004.</p>
<p>The last bounce mail received to the address is saved in &lt;listdir&gt;/bounce/&lt;addrstring&gt;.lastmsg.</p>
<p>When the <code>-p</code> option is used it sends out a probe email including info that it's a bounce probe and a list of the bounced message numbers. The existence of a &lt;listdir&gt;/bounce/&lt;addrstring&gt;.probe file indicates that a probe have been sent out.</p> <h2>AUTHORS</h2>
<p>This manual page was written by the following persons: Søren Boll Overgaard &lt;<a href="mailto:boll@debian.org">boll@debian.org</a>&gt; (based on html2man output) <br/> Mads Martin Jørgensen &lt;<a href="mailto:mmj@mmj.dk">mmj@mmj.dk</a>&gt;</p>
