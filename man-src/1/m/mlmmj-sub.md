---

title: "mlmmj-sub(1)"
name: "mlmmj-sub"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlmmj-sub/"
description: "mlmmj-sub – subscribe address to a mailinglist run by mlmmj"
---

<p><code>mlmmj-sub</code> – subscribe address to a mailinglist run by mlmmj</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mlmmj-sub</code></td> <td><code>-L</code> <var>/path/to/list</var> [<code>-a</code> <var>john@doe.org</var> | <code>-m</code> <var>str</var>] [<code>-cCdnfhqrRsUV</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>-a</code> <var>email</var></dt> 
<dd>Email address to subscribe</dd> 
<dt><code>-c</code></dt> 
<dd>Send welcome mail (unless requesting confirmation)</dd> 
<dt><code>-C</code></dt> 
<dd>Request mail confirmation (unless switching versions)</dd> 
<dt><code>-d</code></dt> 
<dd>Subscribe to digest version of the list</dd> 
<dt><code>-f</code></dt> 
<dd>Force subscription (do not moderate)</dd> 
<dt><code>-h</code></dt> 
<dd>Print help</dd> 
<dt><code>-L</code> <var>path</var></dt> 
<dd>Full path to list directory</dd> 
<dt><code>-m</code> <var>str</var></dt> 
<dd>Moderation string</dd> 
<dt><code>-n</code></dt> 
<dd>Subscribe to nomail version of the list</dd> 
<dt><code>-q</code></dt> 
<dd>Be quiet (don't notify owner about the subscription)</dd> 
<dt><code>-r</code></dt> 
<dd>Behave as if request arrived via email (internal use)</dd> 
<dt><code>-R</code></dt> 
<dd>Behave as if confirmation arrived via email (internal use)</dd> 
<dt><code>-s</code></dt> 
<dd>Don't send a mail to the subscriber if already subscribed</dd> 
<dt><code>-U</code></dt> 
<dd>Don't switch to the user id of the listdir owner</dd> 
<dt><code>-V</code></dt> 
<dd>Print version</dd>
</dl>
<p>This utility is used to subscribe people to the specified mailinglist. It will write the email address in a file with the name of the beginning letter of the email address getting subscribed in the &lt;listdir&gt;/subscribers.d/ directory.</p>
<p>The digest version of the list is a list version where people receive postings to the list periodically (e.g. once a day) or when a large number of posts have accumulated. Digest subscribers are in the &lt;listdir&gt;/digesters.d/ directory.</p>
<p>The nomail version of the list is a list version where people are subscribed like usual, but they won't receive any postings to the list. This is useful for people who read the mailinglist through a news gateway, but want to be able to post to the list. Nomail subscribers are in the &lt;listdir&gt;/nomailsubs.d/ directory.</p>
<p>Unless the <code>-U</code> switch is used it will switch its user id to the user id owning the list directory. This is done to make sure that new files created are having correct permissions.</p>
<p>If the given address is already subscribed to the list, but to a different version, the subscription is switched to that version, and confirmation and moderation are bypassed. If the address is already subscribed to the version requested, a mail is sent to the subscriber, unless the <code>-s</code> switch is used.</p>
<p>Subscription may be moderated (if &lt;listdir&gt;/control/submod exists) unless the <code>-f</code> switch is given. When a subscription is permitted by a gatekeeper, welcome messages are sent to the subscriber as usual, regardless of options given now.</p>
<p>To ensure subscription is silent from the point of view of the subscriber, use <code>-f</code>, but neither <code>-c</code> nor <code>-C</code>. To inhibit notification of the owner, use <code>-q</code>. Use of <code>-s</code> is recommended to ensure you don't spam already-subscribed addresses by accident.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mlmmj-unsub/">mlmmj-unsub</a>(1), <a href="/docs/linux/man/2-setuid/">setuid</a>(2)</p> <h2>AUTHORS</h2>
<p>This manual page was written by the following persons: Søren Boll Overgaard &lt;<a href="mailto:boll@debian.org">boll@debian.org</a>&gt; (based on html2man output) <br/> Mads Martin Jørgensen &lt;<a href="mailto:mmj@mmj.dk">mmj@mmj.dk</a>&gt;</p>
