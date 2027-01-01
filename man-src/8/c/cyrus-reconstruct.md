---
title: "cyrus-reconstruct(8)"
name: "cyrus-reconstruct"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-reconstruct/"
description: "reconstruct – Cyrus IMAP documentation"
---

<p>reconstruct – Cyrus IMAP documentation</p>
<p>Reconstruct mailboxes</p> <h2>SYNOPSIS</h2>
<pre><code>reconstruct [ -C config-file ] [ -p partition ] [ -x ] [ -r ]
    [ -f ] [ -U ] [ -s ] [ -q ] [ -G ] [ -R ] [ -o ]
    [ -O ] [ -M ] mailbox...
reconstruct [ -C config-file ] [ -p partition ] [ -x ] [ -r ]
    [ -f ] [ -U ] [ -s ] [ -q ] [ -G ] [ -R ] [ -o ]
    [ -O ] [ -M ] -u user...
reconstruct [ -C config-file ] [ -p partition ] [ -r ]
    [ -q ] -V version mailbox...
reconstruct [ -C config-file ] [ -p partition ] [ -r ]
    [ -q ] -V version -u user...
reconstruct [ -C config-file ] -P cyrus-header-paths...</code></pre><h2>DESCRIPTION</h2>
<p><b>reconstruct</b> rebuilds one or more IMAP mailboxes. It can be used to recover from almost any sort of data corruption.</p>
<p>If <b>reconstruct</b> can find existing header and index files, it attempts to preserve any data in them that is not derivable from the message files themselves. The state <b>reconstruct</b> attempts to preserve includes the flag names, flag state, and internaldate.</p>
<p><b>reconstruct</b> derives all other information from the message files.</p>
<p><b>reconstruct</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>. Any mailbox directory underneath the path specified in the <b>partition-news</b> configuration option is assumed to be in news format.</p>
<p><b>reconstruct</b> does not adjust the quota usage recorded in any quota root files. After running <b>reconstruct</b>, it is advisable to run <b><a href="/docs/linux/man/8-quota/">quota</a>(8)</b> with the <b>-f</b> switch in order to fix the quota root files.</p>
<p>When upgrading versions of Cyrus software, it may be necessary to run <b>reconstruct</b> with the <b>-V</b> option, to rebuild indexes to a given version (or <i>max</i> for the most recent). Note that the <b>-V</b> option cannot be combined with most other reconstruct options. If a mailbox needs reconstructing you should do that first, and then upgrade it with <b>-V</b> once it's good.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-p partition, --partition=partition</b></dt> 
<dd>Search for the listed (non-existant) mailboxes on the indicated <i>partition</i>. Create the mailboxes in the database in addition to reconstructing them. (not compatible with the use of wildcards)</dd>
</dl><dl> 
<dt><b>-x, --ignore-disk-metadata</b></dt> 
<dd>When processing a mailbox which is not in the mailbox list (e.g. via the <b>-p</b> or <b>-f</b> options), do not import the metadata from the mailbox, instead create it anew (this specifically affects at least the mailbox's seen state unique identifier, user flags, and ACL).</dd>
</dl><dl> 
<dt><b>-r, --recursive</b></dt> 
<dd>Recursively reconstruct all sub-mailboxes of the mailboxes or mailbox prefixes given as arguments.</dd>
</dl><dl> 
<dt><b>-f, --scan-filesystem</b></dt> 
<dd>Examine the filesystem underneath mailbox, adding all directories with a <b>cyrus.header</b> found there as new mailboxes. Useful for restoring mailboxes from backups.</dd>
</dl><dl> 
<dt><b>-s, --no-stat</b></dt> 
<dd>Don't stat underlying files. This makes reconstruct run faster, at the expense of not noticing some issues (like zero byte files or size mismatches). &quot;<b>reconstruct -s</b>&quot; should be quite fast.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Emit less verbose information to syslog.</dd>
</dl><dl> 
<dt><b>-n, --dry-run</b></dt> 
<dd>Don't make any changes. Problems are reported, but not fixed.</dd>
</dl><dl> 
<dt><b>-G, --force-reparse</b></dt> 
<dd>Force re-parsing of the underlying message (checks GUID correctness). Reconstruct with -G should fix all possible individual message issues, including corrupted data files.</dd>
</dl><dl> 
<dt><b>-I, --update-uniqueids</b></dt> 
<dd>If two mailboxes exist with the same UNIQUEID and reconstruct visits both of them, -I will cause the second mailbox to have a new UNIQUEID created for it. If you don't specify -I, you will just get a syslog entry telling you of the clash.</dd>
</dl><dl> 
<dt><b>-R, --guid-mismatch-keep</b></dt> 
<dd>Perform a UID upgrade operation on GUID mismatch files. Use this option if you think your index is corrupted rather than your message files, or if all backup attempts have failed and you're happy to be served the missing files.</dd>
</dl><dl> 
<dt><b>-U, --guid-mismatch-discard</b></dt> 
<dd>Use this option if you have corrupt message files in your spool and have been unable to restore them from backup. This will make the mailbox IOERROR free and fix replication. <p>WARNING: this deletes corrupt message files for ever - so make sure you've exhausted other options first!</p> </dd>
</dl><dl> 
<dt><b>-o, --ignore-odd-files</b></dt> 
<dd>Ignore odd files in your mailbox disk directories, instead of complaining about them. Probably useful if you are using some tool which adds additional tracking files.</dd>
</dl><dl> 
<dt><b>-O, --delete-odd-files</b></dt> 
<dd>Delete odd files. This is the opposite of <b>-o</b>.</dd>
</dl><dl> 
<dt><b>-M, --prefer-mboxlist</b></dt> 
<dd>Prefer mailboxes.db over cyrus.header - will rewrite ACL or uniqueid from the mailboxes.db into the header file rather than the other way around. This feature was introduced in version 3.0.</dd>
</dl><dl> 
<dt><b>-V version, --set-version=version</b></dt> 
<dd>Change the <b>cyrus.index</b> minor version to a specific <i>version</i>. This can be useful for upgrades or downgrades. Use a magical version of <i>max</i> to upgrade to the latest available database format version.</dd>
</dl><dl> 
<dt><b>-u, --userids</b></dt> 
<dd>Instead of mailbox prefixes, give userids on the command line</dd>
</dl><dl> 
<dt><b>-P, --header-paths</b></dt> 
<dd>Instead of mailbox prefixes, give paths to cyrus.header files on the command line. The paths can be mailbox directories, or explicit cyrus.header filenames. This will ONLY create/repair mailboxes.db records using data in cyrus.header and cyrus.index.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>reconstruct -r -f</b> <i>tech.support</i>
</pre>
<p>Recursively reconstruct all mailboxes within the <i>tech.support</i> hierarchy, restoring any directories containing <b>cyrus.header</b> files.</p>
<pre><b>reconstruct -r -f</b> <i>tech.support.Archive.2%</i>
</pre>
<p>Recursively reconstruct all mailboxes within the <i>tech.support.Archive</i> hierarchy with names beginning with '2', restoring any directories containing <b>cyrus.header</b> files.</p>
<pre><b>reconstruct -r -f -u</b> <i>jsmith</i>
</pre>
<p>Recursively reconstruct all mailboxes belonging to <i>jsmith</i>, restoring any directories containing <b>cyrus.header</b> files.</p><h2>HISTORY</h2>
<p>The options <b>-k</b> (keep flags) and <b>-g</b> (clear GUID) have been deprecated in Cyrus version 2.4.</p>
<p>The <b>-u</b> and <b>-V</b> options were added in Cyrus version 2.5.</p>
<p>The <b>-M</b> option was added in Cyrus version 3.0.</p> <h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
