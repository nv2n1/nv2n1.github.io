---

title: "mlmmj-process(1)"
name: "mlmmj-process"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlmmj-process/"
description: "mlmmj-process – process mail for an mlmmj managed mailinglist"
---

<p><code>mlmmj-process</code> – process mail for an mlmmj managed mailinglist</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mlmmj-process</code></td> <td><code>-</code><var>/path/to/list</var> <code>-m</code> <code>-/path/to/mail</code> [<code>-h</code>] [<code>-P</code>] [<code>-V</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>-h</code></dt> 
<dd>Print help</dd> 
<dt><code>-L</code> <var>path</var></dt> 
<dd>Full path to list directory</dd> 
<dt><code>-m</code> <var>mail</var></dt> 
<dd>Full path to mail file</dd> 
<dt><code>-P</code></dt> 
<dd>Don't execute mlmmj-send (debugging only)</dd> 
<dt><code>-V</code></dt> 
<dd>Print version</dd>
</dl>
<p>This is the binary which processes a mail. Examples of what such processing is:</p>
<dl> 
<dt>Access control</dt> 
<dd>Using the access rules specified in &lt;listdir&gt;/control/access to perform access control to the list. This is done before headers are stripped, so one can create allow rules based on headers that are later stripped.</dd> 
<dt>Header stripping</dt> 
<dd>Headers specified in &lt;listdir&gt;/control/delheaders are deleted from the mail.</dd> 
<dt>Header addition</dt> 
<dd>Headers specified in &lt;listdir&gt;/control/customheaders are added to the mail. This could be headers like &quot;List-ID:&quot; or &quot;Reply-To:&quot;</dd> 
<dt>List control</dt> 
<dd>In case there's a mail with a recipient delimiter it's not a regular list mail. Processing of these happens in mlmmj-receive as well. <p>Examples of such are: subscription requests, mails to owner etc.</p> <p>It will base it's recipient delimiter detection on the &quot;Delivered-To:&quot; header if present. If not, the &quot;To:&quot; header is used.</p> </dd> 
<dt>Moderation</dt> 
<dd>If the list is moderated, it will happen in mlmmj-process.</dd>
</dl>
<p>When processing is done, it will invoke the needed binary according to whatever mail it is. If it's a subscription request it will invoke mlmmj-sub, if it's a regular list mail it will invoke <a href="/docs/linux/man/1-mlmmj-send/">mlmmj-send</a>(1).</p> <h2>SEE ALSO</h2>
<p>The file TUNABLES from the mlmmj source distribution or in the documentation directory of the operating system distribution.</p> <h2>AUTHORS</h2>
<p>This manual page was written by the following persons: Søren Boll Overgaard &lt;<a href="mailto:boll@debian.org">boll@debian.org</a>&gt; (based on html2man output) <br/> Mads Martin Jørgensen &lt;<a href="mailto:mmj@mmj.dk">mmj@mmj.dk</a>&gt;</p>
