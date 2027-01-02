---
title: "qmail-newaliases(1)"
name: "qmail-newaliases"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmail-newaliases/"
description: "newaliases – create a forwarding database from /etc/aliases"
---

<p>newaliases – create a forwarding database from /etc/aliases</p> <h2>SYNOPSIS</h2>
<pre><code>newaliases</code></pre><h2>DESCRIPTION</h2>
<p><b>newaliases</b> reads a table of sendmail-style forwarding instructions from <b>/etc/aliases</b> and converts them into a forwarding database in <b>/etc/aliases.cdb</b>. The forwarding database can be used by <b>fastforward</b>.</p>
<p>For safety, <b>newaliases</b> writes the forwarding database to <b>/etc/aliases.tmp</b> and then moves <b>/etc/aliases.tmp</b> to <b>/etc/aliases.cdb</b>. If there is a problem creating <b>/etc/aliases.tmp</b>, <b>newaliases</b> complains and leaves <b>/etc/aliases.cdb</b> alone. Deliveries can continue using <b>/etc/aliases.cdb</b> in the meantime.</p>
<p><b>newaliases</b> always creates <b>/etc/aliases.cdb</b> world-readable.</p>
<p><b>newaliases</b> makes no attempt to protect against simultaneous updates of <b>/etc/aliases.cdb</b>.</p> <h2>INSTRUCTION FORMAT</h2>
<p><b>newaliases</b> imitates sendmail's handling of <b>/etc/aliases</b>. For example,</p>

<pre>   root: alice, bill
</pre>
<p>says that mail for <b>root</b> should be forwarded to <b>alice</b> and <b>bill</b>.</p>
<p><b>COMPATIBILITY WARNING:</b> <b>newaliases</b> does not support file deliveries. You can use the file delivery mechanism described in <b>dot-qmail(5)</b> instead.</p> <h2>SIMPLE ALIASES</h2>
<p>The simplest type of forwarding instruction is a line of the form</p>

<pre>   alias: recip
</pre>
<p>Any message sent to <i>alias</i> will be forwarded to the recipient address <i>recip</i>. Addresses are compared to <i>alias</i> without regard to case.</p>
<p>Forwarding instructions are cumulative. If <i>recip</i> is itself an alias, messages to <i>alias</i> will be forwarded the same way as messages to <i>recip</i>. For example, with the following instructions, messages to <b>postmaster@heaven.af.mil</b> or <b>root@heaven.af.mil</b> will be delivered to Bob:</p>

<pre>   postmaster@heaven.af.mil: bob@heaven.af.mil
</pre><pre>   root@heaven.af.mil: postmaster@heaven.af.mil
</pre>
<p><b>COMPATIBILITY WARNING:</b> With sendmail, entries in <b>/etc/aliases</b> can override usernames. With <b>qmail</b>, if you install <b>fastforward</b> in <b>~alias/.qmail-default</b>, it will not see addresses that are controlled by other users. See <b>qmail-getpw</b>(8). To change this, see <b>qmail-users</b>(5).</p>
<p><b>COMPATIBILITY WARNING:</b> Various versions of sendmail do various strange things with circular alias definitions. See <b>setforward</b>(1) for details on <b>fastforward</b>'s behavior.</p>
<p><b>COMPATIBILITY WARNING:</b> If there are several forwarding instructions for a single <i>alias</i>, sendmail will complain; <b>fastforward</b> will silently use the first instruction.</p> <h2>WILDCARDS</h2>
<p><i>alias</i> can have the form <i>user@host.dom</i> for one user at one host, <i>@host.dom</i> for all users at one host, or <i>user</i> for one user at all hosts.</p>
<p><b>COMPATIBILITY WARNING:</b> sendmail supports only <i>user</i>; it does not support per-host aliases. It accepts <i>user@host.dom</i> if <i>host.dom</i> is a local host, but it then treats it the same way as <i>user</i>, applying to all local hosts and virtual domains.</p> <h2>ADDRESS FORMATS</h2>
<p>Addresses in <b>/etc/aliases</b> are parsed the same way as addresses in RFC 822 message headers. Parenthesized comments and bracketed addresses are permitted:</p>

<pre>   root: bob (Bob, the postmaster)
   joe: Joe Shmoe &lt;shmoe@heaven.af.mil&gt;
</pre>
<p>Addresses with special characters must be quoted:</p>

<pre>   fred: &quot;spaced out mailbox&quot;@heaven.af.mil
</pre>
<p>Address groups are not permitted, since colons have a different use in <b>/etc/aliases</b>.</p>
<p>Any recipient address without a fully qualified domain name is fed through the <b>defaulthost</b>, <b>defaultdomain</b>, and <b>plusdomain</b> mechanisms described in <b>qmail-header</b>(5).</p>
<p><b>COMPATIBILITY WARNING:</b> sendmail's handling of quotes and backslashes violates RFC 821 and RFC 822, and is not supported by <b>newaliases</b>. The <b>qmail-local</b> delivery mechanism lets each user manage several addresses, so there is no need for a special syntax to get around forwarding.</p> <h2>MULTIPLE RECIPIENTS</h2>
<p>An instruction may list more than one recipient address:</p>

<pre>   alias: recip1, recip2, recip3
</pre>
<p>Any message sent to <i>alias</i> will be forwarded to all of the addresses.</p>
<p>A forwarding instruction may be split across several lines. Each line past the first must either (1) begin with space or tab or (2) be empty:</p>

<pre>   hostmaster:
</pre><pre>      fred,
</pre><pre>      joe
</pre>
<p><b>COMPATIBILITY WARNING:</b> sendmail requires the colon to be on the first line of a multi-line forwarding instruction. <b>newaliases</b> doesn't care whether the colon is present at all.</p>
<p><b>COMPATIBILITY WARNING:</b> sendmail does not permit blank lines in the middle of continuations. This has the undesirable effect that a blank line behaves differently from a line containing a single space.</p> <h2>COMMENTS</h2>
<p>Any line in <b>/etc/aliases</b> that begins with # is ignored:</p>

<pre>   # this is a comment
</pre>
<p>A comment may be split across several lines. Each line past the first must either (1) begin with space or tab or (2) be empty.</p>
<p><b>COMPATIBILITY WARNING:</b> sendmail does not permit continuations of comment lines.</p> <h2>PROGRAMS</h2>
<p>If a recipient address does not contain a domain name, and begins with a vertical bar, <b>newaliases</b> takes the rest of the address as a program to run:</p>

<pre>   weather: &quot;|weather-server&quot;
</pre>
<p><b>fastforward</b> will run <b>weather-server</b> when a message arrives for <b>weather</b>.</p>
<p><b>COMPATIBILITY WARNING:</b> Internet addresses can legitimately start with a slash or vertical bar. <b>newaliases</b> treats anything with an unquoted @ as an address. sendmail appears to have various problems coping with these addresses, and with commands that contain @ signs.</p>
<p><b>COMPATIBILITY WARNING:</b> <b>newaliases</b> does not allow a vertical bar before double quotes.</p> <h2>INCLUDE FILES</h2>
<p>A recipient address of the form <b>:include:<i>file</i></b> <i>means ``every address listed in</i> <i>file</i>.'' (Actually <b>fastforward</b> reads <i>file<b>.bin</b></i><b>;</b> <b>see</b> <b>newinclude</b>(1) for further details.)</p>
<p>Note that <i>file</i> is read by <b>fastforward</b>, not <b>newaliases</b>, so the system administrator does not have to run <b>newaliases</b> every time <i>file</i> changes. <i>file</i> must be world-readable and accessible to <b>fastforward</b>.</p>
<p><b>COMPATIBILITY WARNING:</b> If an <b>:include:</b> file is unreadable or nonexistent, sendmail skips it; <b>fastforward</b> defers delivery of the message.</p>
<p><b>COMPATIBILITY WARNING:</b> sendmail does not permit spaces inside the literal text <b>:include:</b>. <b>newaliases</b> does.</p>
<p><b>COMPATIBILITY WARNING:</b> Versions of sendmail before V8 did not strip quotes from <b>:include:</b> filenames.</p> <h2>ALIAS OWNERS</h2>
<p>If there is an alias for <b>owner-<i>list</i></b><i>,</i> <i>any message forwarded through</i> <i>list</i> will have its envelope sender set to <b>owner-<i>list</i></b><i>,</i> <i>so that bounces go back to</i> <b>owner-<i>list</i></b><i>.</i></p>
<p><b>COMPATIBILITY WARNING:</b> When an alias includes the same recipient both inside and outside a mailing list, <b>fastforward</b> sends the message twice, once with each envelope sender. sendmail sends the message only once; its choice of envelope sender for that recipient depends on the phase of the moon.</p> <h2>SEE ALSO</h2>
<p>fastforward(1), setforward(1), newinclude(1), printforward(1), dot-qmail(5)</p>
