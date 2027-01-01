---
title: "ctl_conversationsdb(8)"
name: "ctl_conversationsdb"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ctl_conversationsdb/"
description: "ctl_conversationsdb – Cyrus IMAP documentation"
---

<p>ctl_conversationsdb – Cyrus IMAP documentation</p>
<p>Perform operations on the conversations databases</p> <h2>SYNOPSIS</h2>
<pre><code>ctl_conversationsdb [ -C config-file ] -d userid &gt; text
ctl_conversationsdb [ -C config-file ] -u userid &lt; text
ctl_conversationsdb [ -C config-file ] [ -v ] [ -z | -b | -R ] userid
ctl_conversationsdb [ -C config-file ] [ -v ] [ -z | -b | -R ] -r</code></pre><h2>DESCRIPTION</h2>
<p><b>ctl_conversationsdb</b> is used to perform various administrative operations on a conversations database and associated information in <i>cyrus.index</i> files.</p>
<p><b>ctl_conversationsdb</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p>The <i>configdirectory</i> option in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> is used to determine the default location of the conversations database.</p>
<p>In the first synopsis, the <b>-d</b> option dumps the contents of a conversations database to standard output in an ASCII format. In the second synopsis, the resulting <i>file</i> is fed back in, using the <b>-u</b> option to &quot;undump&quot; from standard input. This pair of commands is useful for disaster recovery, or for changing the backend used to store the conversations database.</p>
<p>The third synopsis is used to reconstruct conversations information in various ways for a specific user, and the fourth to reconstruct conversations information for all users. See <b>OPTIONS</b> below for details.</p>
<p>This command was introduced in version 3.0.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-d, --dump</b></dt> 
<dd>Dump the conversations database which corresponds to the user <i>userid</i> to standard output in an ASCII format. The resulting file can be used to recreate a database using the <b>-u</b> option.</dd>
</dl><dl> 
<dt><b>-u, --undump</b></dt> 
<dd>&quot;Undumps&quot; the conversations database corresponding to the user <i>userid</i>, i.e. replaces all the entries with data from ASCII records parsed from standard input. The output from the <b>-d</b> option can be used as input.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be more verbose when running.</dd>
</dl><dl> 
<dt><b>-r, --recursive</b></dt> 
<dd>Be recursive; apply the main operation to every user. Warning: do not combine with <b>-u</b>, it will not do what you expect.</dd>
</dl><dl> 
<dt><b>-z, --clear</b></dt> 
<dd>Remove all conversation information from the conversations database for user <i>userid</i>, and from all the user's mailboxes. The information can all be recalculated (eventually) from message headers, using the <b>-b</b> option.</dd>
</dl><dl> 
<dt><b>-Z, --clearcids cid,...</b></dt> 
<dd>Remove all conversation information from the conversations database for user <i>userid</i>, and from all the user's mailboxes for conversations matching the comma separated list of cids in hex format. Can be specified more than once. <p>The information can all be recalculated (eventually) from message headers, using the <b>-b</b> option.</p> </dd>
</dl><dl> 
<dt><b>-M, --clearmodseq</b></dt> 
<dd>Reset the modseqs for all messages and conversation highwatermarks for user <i>userid</i>, and from the user's counters file.</dd>
</dl><dl> 
<dt><b>-b, --rebuild</b></dt> 
<dd>Rebuild all conversation information in the conversations database for user <i>userid</i>, and in all the user's mailboxes, from the header information in messages. Does not affect messages which already have conversation information. <p>This is a bulk mode version of what happens to each message when it arrives, and can be used to add missing conversation information for past messages, e.g. after using <b>-z</b> or after upgrading Cyrus from older versions. Note: this operation uses information from <i>cyrus.cache</i> files so it does not need to read every single message file.</p> </dd>
</dl><dl> 
<dt><b>-R, --update-counts</b></dt> 
<dd>Recalculate counts of messages stored in existing conversations in the conversations database for user <i>userid</i>. This is a limited subset of <b>-b</b>; in particular it does not create conversations or assign messages to conversations.</dd>
</dl><dl> 
<dt><b>-S, --split</b></dt> 
<dd>If given with <b>-b</b>, allows splitting of conversations during the rewrite. Only do this if changing the maximum conversation size and you need to split those existing conversations.</dd>
</dl><h2>EXAMPLES</h2>
<p>[NB: Examples needed]</p> <h2>HISTORY</h2>
<p>This command was introduced in version 3.0.</p> <h2>FILES</h2>
<p>/etc/imapd.conf, &lt;configurationdir&gt;/conversations.db</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
