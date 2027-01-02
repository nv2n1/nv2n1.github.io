---
title: "mblaze-profile(5)"
name: "mblaze-profile"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mblaze-profile/"
description: "mblaze-profile – configuration of the mblaze message system"
---

<p><code>mblaze-profile</code> – configuration of the mblaze message system</p> <h2>DESCRIPTION</h2>
<p>The mblaze(7) message system can be configured with a profile file, which is located in the directory ~/.mblaze (or <code>MBLAZE</code> if set.)</p>
<p>profile consists of lines, similar to RFC 2822 headers, in the form</p>
<p><code><var>key</var>: <var>value</var></code></p>
<p>The key ‘<code>#</code>’ may be used to precede a comment:</p>
<p><code><code>#:</code> <var>comment</var></code></p>
<p>Please note that empty lines will halt parsing.</p>
<p>The following <var>key</var>s are used by mblaze(7):</p>
<dl> 
<dt><code>Local-Mailbox:</code></dt> 
<dd>Your primary mail address, used as the default value for <code>From:</code> in mcom(1), and in mscan(1) to recognize messages sent to you.</dd> 
<dt><code>Alternate-Mailboxes:</code></dt> 
<dd>A comma-separated list of mail addresses that also belong to you, for mscan(1) to recognize messages sent by or directly to you.</dd> 
<dt><code>FQDN:</code></dt> 
<dd>The fully qualified domain name used for <code>Message-Id:</code> generation in mgenmid(1).</dd> 
<dt><code>Outbox:</code></dt> 
<dd>If set, mcom(1) will create draft messages in this maildir, and save messages there after sending.</dd> 
<dt><code>Reply-From:</code></dt> 
<dd>A comma-separated list of mail addresses (formatted like this: ‘<code>My Name &lt;username@domain&gt;</code>’) that are automatically used for the <code>From:</code> header in a reply if present in the <code>To:</code>, <code>Cc:</code>, or <code>Bcc:</code> header. If not set, <code>Alternate-Mailboxes:</code> will be used as a default.</dd> 
<dt><code>Scan-Format:</code></dt> 
<dd>The default format string for mscan(1).</dd> 
<dt><code>Sendmail:</code></dt> 
<dd>The program that mcom(1) will call to send mail. (Default: ‘<code>sendmail</code>’).</dd> 
<dt><code>Sendmail-Args:</code></dt> 
<dd>Flags to be passed to the <code>Sendmail:</code> program. (Default: ‘<code>-t</code>’).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>MBLAZE</code></dt> 
<dd>Directory containing mblaze configuration files. (Default: $HOME/.mblaze)</dd>
</dl> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mblaze</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
