---
title: "setforward(1)"
name: "setforward"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setforward/"
description: "setforward – create a forwarding database"
---

<p>setforward – create a forwarding database</p> <h2>SYNOPSIS</h2>
<pre><code>setforward cdb tmp</code></pre><h2>DESCRIPTION</h2>
<p><b>setforward</b> reads a table of forwarding instructions from its standard input. It converts the table into a forwarding database. The forwarding database can be used by <b>fastforward</b>.</p>
<p><b>setforward</b> writes the forwarding database to <i>tmp</i>; it then moves <i>tmp</i> to <i>cdb</i>. <i>tmp</i> and <i>cdb</i> must be on the same filesystem.</p>
<p>If there is a problem creating <i>tmp</i>, <b>setforward</b> complains and leaves <i>cdb</i> alone.</p>
<p>The forwarding database format is portable across machines.</p> <h2>INSTRUCTION FORMAT</h2>
<p>A forwarding instruction contains a <i>target,</i> a colon, a series of commands, and a semicolon. Each command is a <i>recipient address,</i> <i>owner address,</i> <i>external mailing list,</i> or <i>program.</i> Commands are separated by commas.</p>
<p>For example,</p>

<pre>   root@yp.to: god@heaven.af.mil, staff@af.mil;
</pre>
<p>says that mail for <b>root@yp.to</b> should be forwarded to the recipient addresses <b>god@heaven.af.mil</b> and <b>staff@af.mil</b>.</p>
<p>When <b>setforward</b> sees # it ignores all text from # to the end of the line:</p>

<pre>   # this is a comment
</pre>
<p><b>setforward</b> ignores all other line endings, so you can split a forwarding instruction across lines. It also ignores spaces and tabs. Exception: you can put a space (or tab or comma or whatever) into a target or command by putting a backslash in front of it. (However, NUL bytes are not permitted anywhere.)</p> <h2>TARGETS</h2>
<p>When <b>fastforward</b> sees the incoming address <i>user@host.dom</i>, it tries three targets: <i>user@host.dom</i>, <i>@host.dom</i>, and <i>user@</i>. It obeys the commands for the first target that it finds. Target names are interpreted without regard to case.</p>
<p>All the commands for a single target must be listed in a single instruction. Exception: an owner address can be listed in a separate instruction.</p> <h2>RECIPIENT ADDRESSES</h2>
<p>If a command begins with an ampersand, <b>setforward</b> takes the remaining bytes in the command as a recipient address:</p>

<pre>   boss@yp.to: &amp;god@heaven.af.mil;
</pre>
<p><b>fastforward</b> sends each incoming mail message to the recipient address. The recipient address must include a fully qualified domain name. It cannot be longer than 800 bytes.</p>
<p>If a recipient address is itself a target in the forwarding table, <b>fastforward</b> will recursively handle the instructions for that target. Note that <i>@host.dom</i> and <i>user@</i> wildcards do not apply here; they apply only to the incoming address.</p>
<p>If a command begins with a letter or number, <b>setforward</b> takes the entire command as a recipient address:</p>

<pre>   boss@yp.to: god@heaven.af.mil;
</pre> <h2>OWNER ADDRESSES</h2>
<p>If a command begins with a question mark, <b>setforward</b> takes the remaining bytes in the command as an owner address:</p>

<pre>   sos@heaven.af.mil: ?owner-sos@heaven.af.mil;
</pre>
<p><b>fastforward</b> uses that address as the envelope sender for forwarded mail, so bounces will go back to that address. (Normally, if a message is forwarded to a bad address, it will bounce back to the original envelope sender.)</p> <h2>EXTERNAL MAILING LISTS</h2>
<p>If a command begins with a dot or slash, <b>setforward</b> takes the entire command as the name of a binary mailing list file created by <b>setmaillist</b>:</p>

<pre>   sos@heaven.af.mil: /etc/lists/sos.bin;
</pre>
<p><b>fastforward</b> will read and obey the commands in that file. The file must be world-readable and accessible to <b>fastforward</b>.</p> <h2>PROGRAMS</h2>
<p>If a command begins with a vertical bar or exclamation point, <b>setforward</b> takes the rest of the command as the name of a program to run:</p>

<pre>   dew@: |dew-monitor;
</pre>
<p>For a vertical bar, <b>fastforward</b> feeds the message to that program. An exclamation point works the same way except that <b>fastforward</b> inserts <b>$UFLINE</b>, <b>$RPLINE</b>, and <b>$DTLINE</b> in front of the message.</p> <h2>DUPLICATES</h2>
<p>When <b>fastforward</b> is building the recipient list for a message, it keeps track of the recipient addresses and external mailing lists it has used. If the same command shows up again, it skips it. For example:</p>

<pre>   everybody@yp.to: programmers@yp.to, testers@yp.to;
   programmers@yp.to: joe@yp.to, bob@yp.to;
   testers@yp.to: joe@yp.to, fred@yp.to;
</pre>
<p>A message to <b>everybody@yp.to</b> will be sent to <b>joe@yp.to</b> only once. (This also means that addresses in an internal forwarding loop are discarded.)</p>
<p>Exception: If a target has an owner address, commands for that target are considered different from commands for ``outside'' targets.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-newaliases/">newaliases</a>(1), preline(1), printforward(1), setmaillist(1)</p>
