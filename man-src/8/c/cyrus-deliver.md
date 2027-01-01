---
title: "cyrus-deliver(8)"
name: "cyrus-deliver"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-deliver/"
description: "deliver – Cyrus IMAP documentation"
---

<p>deliver – Cyrus IMAP documentation</p>
<p>intro</p> <h2>SYNOPSIS</h2>
<pre><code>deliver [ -C config-file ] [ -d ] [ -r address ]
       [ -f address ] [ -m mailbox ] [ -a auth-id ]
       [ -q ] [ userid ]...
deliver [ -C config-file ] -l</code></pre><h2>DESCRIPTION</h2>
<p><b>deliver</b> reads a message from the standard input and delivers it to one or more IMAP mailboxes.</p>
<p><b>deliver</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>Ignored for compatibility with <b>/bin/mail</b>.</dd>
</dl><dl> 
<dt><b>-r address, --return-path=address</b></dt> 
<dd>Insert a <b>Return-Path:</b> header containing <i>address</i>.</dd>
</dl><dl> 
<dt><b>-f address</b></dt> 
<dd>Insert a <b>Return-Path:</b> header containing <i>address</i>.</dd>
</dl><dl> 
<dt><b>-m mailbox, --mailbox=mailbox</b></dt> 
<dd>Deliver to <b>mailbox</b>. If any <i>userid</i>s are specified, attempts to deliver to <b>user.</b><i>userid</i><b>.mailbox</b> for each <i>userid</i>. If the ACL on any such mailbox does not grant the sender the &quot;p&quot; right or if <b>-m</b> is not specified, then delivers to the INBOX for the <i>userid</i>, regardless of the ACL on the INBOX. <p>If no <i>userid</i>s are specified, attempts to deliver to <i>mailbox</i>. If the ACL on <i>mailbox</i> does not grant the sender the &quot;p&quot; right, the delivery fails.</p> </dd>
</dl><dl> 
<dt><b>-a auth-id, --auth-id=auth-id</b></dt> 
<dd>Specify the authorization id of the sender. Defaults to &quot;anonymous&quot;.</dd>
</dl><dl> 
<dt><b>-q, --ignore-quota</b></dt> 
<dd>Deliver message even when receiving mailbox is over quota.</dd>
</dl><dl> 
<dt><b>-l, --lmtp</b></dt> 
<dd>Accept messages using the LMTP protocol.</dd>
</dl><h2>NOTES</h2>
<p>Depending on the setting of <b>reject8bit</b> in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, deliver either rejects/accepts messages with 8-bit-set characters in the headers. If we accept messages with 8-bit-set characters in the headers, then depending on the setting of <b>munge8bit</b>, these characters are either left un-touched or changed to &quot;X&quot;.</p>
<p>This is because such characters can't be interpreted since the character set is not known, although some communities not well-served by US-ASCII assume that those characters can be used to represent characters not present in US-ASCII.</p>
<p>A method for encoding 8-bit-set characters is provided by <i>RFC 2047</i>.</p> <h2>EXAMPLES</h2>
<p>[NB: Examples needed]</p> <h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-lmtpd/">lmtpd</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
