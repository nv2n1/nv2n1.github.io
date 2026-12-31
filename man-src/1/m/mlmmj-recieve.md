---

title: "mlmmj-recieve(1)"
name: "mlmmj-recieve"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlmmj-recieve/"
description: "mlmmj-receive – receive mails for an mlmmj managed mailinglist"
---

<p><code>mlmmj-receive</code> – receive mails for an mlmmj managed mailinglist</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mlmmj-receive</code></td> <td><code>-L</code> <var>/path/to/listdir</var> [<code>-h</code>] [<code>-V</code>] [<code>-P</code>] [<code>-F</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>-h</code></dt> 
<dd>Print help</dd> 
<dt><code>-F</code></dt> 
<dd>Don't fork in the background &quot;debugging only&quot;</dd> 
<dt><code>-L</code> <var>path</var></dt> 
<dd>Full path to list directory</dd> 
<dt><code>-P</code></dt> 
<dd>Don't execute <a href="/docs/linux/man/1-mlmmj-process/">mlmmj-process</a>(1) &quot;debugging only&quot;</dd> 
<dt><code>-V</code></dt> 
<dd>Print version</dd>
</dl>
<p>The mlmmj-receive binary is the one specified in the mailserver configuration file (aliases file), which writes the mail to the &lt;listdir&gt;/incoming directory and invokes <a href="/docs/linux/man/1-mlmmj-process/">mlmmj-process</a>(1) unless the <code>-P</code> option is specified. On systems using mailservers supporting the /etc/aliases file, a line to activate an mlmmj managed mailinglist would look like this:</p> <pre>list: &quot;|/usr/bin/mlmmj-receive -L /var/spool/mlmmj/list/&quot;</pre> <p>It's very important to specify the full path to the binary, or the mailinglist will not function.</p>
<p>When the <code>-F</code> option is used, it will not fork in the background. The reason it forks is that if delivery of a mail takes longer time than the mail server will allow a command to be idle before presumed dead, the mail server would kill it.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mlmmj-process/">mlmmj-process</a>(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by the following persons: Søren Boll Overgaard &lt;<a href="mailto:boll@debian.org">boll@debian.org</a>&gt; (based on html2man output) <br/> Mads Martin Jørgensen &lt;<a href="mailto:mmj@mmj.dk">mmj@mmj.dk</a>&gt;</p>
