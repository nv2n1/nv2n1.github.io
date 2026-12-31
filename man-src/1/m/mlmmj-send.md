---

title: "mlmmj-send(1)"
name: "mlmmj-send"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlmmj-send/"
description: "mlmmj-send – send mail to a mailinglist or similar"
---

<p><code>mlmmj-send</code> – send mail to a mailinglist or similar</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mlmmj-send</code></td> <td>[<code>-L</code> <var>/path/to/list</var> | <code>-l</code> <var>listctrl</var>] <code>-m</code> <var>mail</var> [<code>-aDFhorsTV</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>-a</code></dt> 
<dd>Don't archive the mail</dd> 
<dt><code>-D</code></dt> 
<dd>Don't delete the mail after it's sent</dd> 
<dt><code>-F</code></dt> 
<dd>What to use as MAIL FROM:</dd> 
<dt><code>-h</code></dt> 
<dd>Print help</dd> 
<dt><code>-l</code></dt> 
<dd>List control variable.</dd> 
<dt><code>-L</code> <code>-path</code></dt> 
<dd>Full path to list directory</dd> 
<dt><code>-m</code></dt> 
<dd>Full path to mail file</dd> 
<dt><code>-o</code></dt> 
<dd>Address to omit from distribution (normal mail only)</dd> 
<dt><code>-r</code></dt> 
<dd>Relayhost IP address (defaults to 127.0.0.1)</dd> 
<dt><code>-R</code></dt> 
<dd>What to use as &quot;Reply-To:&quot; header</dd> 
<dt><code>-s</code></dt> 
<dd>Subscribers file name</dd> 
<dt><code>-T</code></dt> 
<dd>What to use as RCPT TO:</dd> 
<dt><code>-V</code></dt> 
<dd>Print version</dd>
</dl>
<p>This binary is used to send all kinds of mail to mlmmj managed mailinglists, but can potentially be used standalone for sending mails.</p>
<p>The only option that is not self explanatory is the <code>-l</code> <code>-list</code> <code>-control</code> <code>-option:</code></p> <dl> 
<dt><var>1</var></dt> 
<dd>send a single mail. <p>This is used together with <b>-F</b> and <b>-T</b> to send one mail to one recipient.</p> </dd> 
<dt><var>2</var></dt> 
<dd>mail to moderators. <p>Used for sending mails to the moderators of a list.</p> </dd> 
<dt><var>3</var></dt> 
<dd>resend failed list mail</dd> 
<dt><var>4</var></dt> 
<dd>send to file with recipients</dd> 
<dt><var>5</var></dt> 
<dd>bounceprobe</dd> 
<dt><var>6</var></dt> 
<dd>single listmail to single recipient</dd>
</dl> <h2>AUTHORS</h2>
<p>This manual page was written by the following persons: Søren Boll Overgaard &lt;<a href="mailto:boll@debian.org">boll@debian.org</a>&gt; (based on html2man output) <br/> Mads Martin Jørgensen &lt;<a href="mailto:mmj@mmj.dk">mmj@mmj.dk</a>&gt;</p> <h2>BUGS</h2>
<p>This manual page is very scarce documentation of the mlmmj-send binary. The reason for this is that it's really not supposed to be used by any human, but only supposed to be invoked from other mlmmj binaries. So in case more documentation is needed, please read the source.</p>
