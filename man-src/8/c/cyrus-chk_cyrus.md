---
title: "cyrus-chk_cyrus(8)"
name: "cyrus-chk_cyrus"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-chk_cyrus/"
description: "chk_cyrus – Cyrus IMAP documentation"
---

<p>chk_cyrus – Cyrus IMAP documentation</p>
<p>Perform a consistency check of the Cyrus IMAP mail spool.</p> <h2>SYNOPSIS</h2>
<pre><code>chk_cyrus [ -C config-file ] [ -P partition | -M mailbox ]</code></pre><h2>DESCRIPTION</h2>
<p><b>chk_cyrus</b> is used to perform a consistency check on the cyrus datastore, and output a list of files/directories that are expected to exist, but do not. Status messages are output to stderr, the list of files/directories is output to stdout. This list can be passed to a backup program to aid a partial restoration, for instance.</p>
<p><b>chk_cyrus</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-P partition, --partition=partition</b></dt> 
<dd>Limit to partition <i>partition</i>. May not be specified with <b>-M</b>.</dd>
</dl><dl> 
<dt><b>-M mailbox, --mailbox=mailbox</b></dt> 
<dd>Only check mailbox <i>mailbox</i>. May not be specified with <b>-P</b>. <p><b>IMPORTANT:</b></p> </dd>
</dl> <p>The mailbox must be specified in the internal format, so rather than specifying <b>user/john/Trash@example.org</b>, you will want to specify <b>example.org!user.john.Trash</b>.</p><h2>EXAMPLES</h2> 
<pre><b>chk_cyrus -P</b> <i>default</i>
</pre>
<p>Perform consistency checks on <i>default</i> partition.</p>
<pre><b>chk_cyrus -C</b> <i>/usr/local/etc/imapd-slot1.conf</i> <b>-P</b> <i>default</i>
</pre>
<p>Perform consistency checks on <i>default</i> partition using specified configuration file.</p>
<pre><b>chk_cyrus -M</b> <i>user.marysmith</i>
</pre>
<p>Perform consistency checks on mailbox <i>user.marysmith</i>.</p><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
