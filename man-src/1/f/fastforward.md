---
title: "fastforward(1)"
name: "fastforward"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastforward/"
description: "fastforward – forward mail according to a cdb database"
---

<p>fastforward – forward mail according to a cdb database</p> <h2>SYNOPSIS</h2>
<pre><code>in .qmail-default: | fastforward [ -nNpPdD ] cdb</code></pre><h2>DESCRIPTION</h2>
<p><b>fastforward</b> forwards each incoming message according to instructions in <i>cdb</i> created by <b>setforward</b>.</p>
<p>If there is no forwarding instruction in <i>cdb</i> for the incoming recipient address, <b>fastforward</b> will bounce the message.</p>
<p>You can override <b>.qmail-default</b> with a specific <b>.qmail-<i>recipient</i></b><i>;</i> <i>see</i> <b>dot-qmail</b>(5).</p>
<p>Warning to system administrators: Messages do not reach <b>~alias/.qmail-default</b> unless they are controlled by the <b>alias</b> user. See <b>qmail-getpw</b>(8).</p>
<p><b>SECURITY WARNING:</b> If <i>cdb</i> includes instructions pointing to a mailing list owned by another user, that user gains some amount of control over <b>fastforward</b>'s behavior. In particular, he can force <b>fastforward</b> to open any file that you can access, and to read any world-readable file that you own, even if the file is in a world-inaccessible directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>No delivery. <b>fastforward</b> will print a description of its actions, but will not actually read or forward a message.</dd> 
<dt><b>-N</b></dt> 
<dd>(Default.) Forward a message as usual.</dd> 
<dt><b>-p</b></dt> 
<dd>Pass through. If <b>fastforward</b> does not find the recipient in <i>cdb</i>, it exits 0, giving the message to further commands in <b>.qmail-default</b>. If <b>fastforward</b> finds the recipient, it forwards the message and exits 99, so that further commands are skipped.</dd> 
<dt><b>-P</b></dt> 
<dd>(Default.) Do not pass through. If <b>fastforward</b> finds the recipient, it forwards the message and exits 0. Otherwise it bounces the message.</dd> 
<dt><b>-d</b></dt> 
<dd>Use <b>$DEFAULT@$HOST</b> as the recipient address, or <b>$EXT@$HOST</b> if <b>$DEFAULT</b> is not set.</dd> 
<dt><b>-D</b></dt> 
<dd>(Default.) Use <b>$RECIPIENT</b> as the recipient address.</dd>
</dl> <h2>VERSION</h2>
<p>This is <b>fastforward</b> 0.51. The <b>fastforward</b> home page is <b>http://pobox.com/~djb/fastforward.html</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-newaliases/">newaliases</a>(1), printforward(1), setforward(1), dot-qmail(5), qmail-command(8), qmail-local(8), qmail-getpw(8)</p>
