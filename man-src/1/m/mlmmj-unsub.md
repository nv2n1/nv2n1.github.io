---

title: "mlmmj-unsub(1)"
name: "mlmmj-unsub"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlmmj-unsub/"
description: "mlmmj-unsub – unsubscribe address from a mailinglist run by mlmmj"
---

<p><code>mlmmj-unsub</code> – unsubscribe address from a mailinglist run by mlmmj</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mlmmj-unsub</code></td> <td><code>-L</code> <var>/path/to/list</var> <code>-a</code> <var>john@doe.org</var> [<code>-cCdnNhqrRsUV</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>-a</code> <var>email</var></dt> 
<dd>Email address to unsubscribe</dd> 
<dt><code>-c</code></dt> 
<dd>Send goodbye mail</dd> 
<dt><code>-C</code></dt> 
<dd>Request mail confirmation</dd> 
<dt><code>-d</code></dt> 
<dd>Unsubscribe from the digest version of the list</dd> 
<dt><code>-h</code></dt> 
<dd>Print help</dd> 
<dt><code>-L</code> <var>path</var></dt> 
<dd>Full path to list directory</dd> 
<dt><code>-n</code></dt> 
<dd>Unsubscribe from the nomail version of the list</dd> 
<dt><code>-N</code></dt> 
<dd>Unsubscribe from the normal version of the list</dd> 
<dt><code>-q</code></dt> 
<dd>Be quiet (don't notify owner about the unsubscribe)</dd> 
<dt><code>-r</code></dt> 
<dd>Behave as if request arrived via email (internal use)</dd> 
<dt><code>-R</code></dt> 
<dd>Behave as if confirmation arrived via email (internal use)</dd> 
<dt><code>-s</code></dt> 
<dd>Don't send a mail to the address if not subscribed</dd> 
<dt><code>-U</code></dt> 
<dd>Don't switch to the user id of the listdir owner</dd> 
<dt><code>-V</code></dt> 
<dd>Print version</dd>
</dl>
<p>This utility is used to unsubscribe people from the specified mailinglist. It will remove the specified email address from every file in the &lt;listdir&gt;/subscribers.d/, &lt;listdir&gt;/digesters.d/ and &lt;listdir&gt;/nomailsubs.d/ directories (or if the <code>-d</code>, <code>-n</code> or <code>-N</code> switch is given, only the one relevant directory).</p>
<p>Unless the <code>-U</code> switch is used it will switch its user id to the user id owning the list directory. This is done to make sure that new files created are having correct permissions.</p>
<p>Normally a mail is sent to the person being unsubscribed if the address is not subscribed to the list. If the <code>-s</code> switch is used such a mail will not be sent.</p>
<p>When neither <code>-c</code> nor <code>-C</code> is specified, unsubscription happens silently from the point of view of the subscriber. When <code>-q</code> is specified, unsubscription happens silently from the point of view of the list owner. Use of <code>-s</code> is recommended to ensure you don't spam unsubscribed addresses by accident.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mlmmj-sub/">mlmmj-sub</a>(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by the following persons: Søren Boll Overgaard &lt;<a href="mailto:boll@debian.org">boll@debian.org</a>&gt; (based on html2man output) <br/> Mads Martin Jørgensen &lt;<a href="mailto:mmj@mmj.dk">mmj@mmj.dk</a>&gt;</p>
