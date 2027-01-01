---
title: "cyrus-ctl_mboxlist(8)"
name: "cyrus-ctl_mboxlist"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-ctl_mboxlist/"
description: "ctl_mboxlist – Cyrus IMAP documentation"
---

<p>ctl_mboxlist – Cyrus IMAP documentation</p>
<p>Perform operations on the mailbox list database</p> <h2>SYNOPSIS</h2>
<pre><code>ctl_mboxlist [ -C config-file ] -d [ -x ] [-y] [ -p partition ] [ -f filename ]
ctl_mboxlist [ -C config-file ] -u [ -f filename ] [ -L ]
ctl_mboxlist [ -C config-file ] -m [ -a ] [ -w ] [ -i ] [ -f filename ]
ctl_mboxlist [ -C config-file ] -v [ -f filename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ctl_mboxlist</b> is used to perform various administrative operations on the mailbox list database.</p>
<p><b>ctl_mboxlist</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>. The <i>configdirectory</i> option in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> is used to determine the default location of the mailboxes database.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-d, --dump</b></dt> 
<dd>Dump the contents of the database to standard output in JSON format.</dd>
</dl><dl> 
<dt><b>-x, --remove-dumped</b></dt> 
<dd>When performing a dump, remove the mailboxes dumped from the mailbox list (mostly useful when specified with <b>-p</b>).</dd>
</dl><dl> 
<dt><b>-y, --include-intermediaries</b></dt> 
<dd>When performing a dump, also list intermediary mailboxes which would be hidden from IMAP.</dd>
</dl><dl> 
<dt><b>-p partition, --partition=partition</b></dt> 
<dd>When performing a dump, dump only those mailboxes that live on <i>partition</i>.</dd>
</dl><dl> 
<dt><b>-f filename, --filename=filename</b></dt> 
<dd>Use the database specified by <i>filename</i> instead of the default (<i>configdirectory/mailboxes.db*</i>).</dd>
</dl><dl> 
<dt><b>-L, --legacy</b></dt> 
<dd>When performing an undump, use the legacy dump parser instead of the JSON parser. This might be useful for importing a dump produced by an older version of Cyrus.</dd>
</dl><dl> 
<dt><b>-u, --undump</b></dt> 
<dd>Load (&quot;undump&quot;) the contents of the database from standard input. The input MUST be a valid JSON file, unless the -L option is also supplied. <p><b>IMPORTANT:</b></p> </dd>
</dl> <p>USE THIS OPTION WITH CARE. If you have modified the dump file since it was dumped, or if the file was not produced by <b>-d</b> in the first place, or was produced on a different server, you can easily break your mailboxes.db. Undump will refuse to process a syntactically-invalid dump file, but it can't do much to protect you from a valid file containing bad data.</p><dl> 
<dt><b>-m, --sync-mupdate</b></dt> 
<dd>For backend servers in the Cyrus Murder, synchronize the local mailbox list file with the MUPDATE server.</dd>
</dl><dl> 
<dt><b>-a, --authoritative</b></dt> 
<dd>When used with <b>-m</b>, assume the local mailboxes file is authoritative, that is, only change the mupdate server, do not delete any local mailboxes. <p><b>IMPORTANT:</b></p> </dd>
</dl> <p>USE THIS OPTION WITH CARE, as it allows namespace collisions into the murder.</p><dl> 
<dt><b>-w, --warn-only</b></dt> 
<dd>When used with <b>-m</b>, print out what would be done but do not perform the operations.</dd>
</dl><dl> 
<dt><b>-i, --interactive</b></dt> 
<dd>When used with <b>-m</b>, asks for verification before deleting local mailboxes.</dd>
</dl><dl> 
<dt><b>-v, --verify</b></dt> 
<dd>Verify the consistency of the mailbox list database and the spool partition(s). Mailboxes present in the database and not located on a spool partition, and those located on a spool partition (directory containing a valid cyrus.header file) and not present in the database will be reported. Note that this function is very I/O intensive.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>ctl_mboxlist -d</b>
</pre>
<p>Dump the mailboxes list to standard output in JSON format</p>
<pre><b>ctl_mboxlist -u</b> &lt; <i>newmboxlist.dump</i>
</pre>
<p>Undump (restore) the mailboxes database from <i>newmboxlist.dump</i>, where <i>newmboxlist.dump</i> is a JSON file produced by <b>ctl_mboxlist -d</b></p><p><b>NOTE:</b></p> <p>Be very careful with this option.</p>
<pre><b>ctl_mboxlist -m</b>
</pre>
<p>Synchronize our mailboxes database with the MUPDATE server. (One may commonly put a command like this into the <b>START</b> section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> on backend nodes of a Murder cluster to cause the backend to synchronize its mailbox list with the mupdate master upon startup).</p>
<pre><b>ctl_mboxlist -m -w</b>
</pre>
<p>The same as above, but only show us what would be done, don't actually do it.</p>
<pre><b>ctl_mboxlist -m -a</b>
</pre>
<p>Populate the Mupdate server from our copy of the mailboxes database.</p><p><b>NOTE:</b></p> <p>Be very careful with this option, as it can create conflicts in the Murder.</p>
<pre><b>ctl_mboxlist -m -i</b>
</pre>
<p>Synchronize our mailboxes database with the MUPDATE server interactively, asking for verification before deleting any local mailboxes.</p><h2>FILES</h2>
<p>/etc/imapd.conf, &lt;configdirectory&gt;/mailboxes.db</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
