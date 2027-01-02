---
title: "gfjournaladmin(1)"
name: "gfjournaladmin"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfjournaladmin/"
description: "gfjournaladmin – erase a particular record in a journal file"
---

<p>gfjournaladmin – erase a particular record in a journal file</p> <h2>SYNOPSIS</h2>
<pre><code>gfjournaladmin [options] journal-file sequence-number</code></pre><h2>DESCRIPTION</h2>
<p><b>gfjournaladmin</b> erases a record with <i>sequence-number</i> in a journal file. Since the record is replaced by A NOP (no operation) record with the same length, other records in the journal file are not moved or modified.</p>
<p>When gfmd detects a conflict of metadata, it reports a log message like as the following and aborts immediately.</p>
 <pre>	db_journal_store_thread : seqnum=938 ope=FILECOPY_ADD : \
	    already exists</pre> <p>Such a conflict should not happen, but once it has been caused by a bug of gfmd, restarting gfmd never succeeds. Since gfmd applies journal data at boot time, it finds the conflict and aborts again. <b>gfjournaladmin</b> command is used for getting out from the situation. The log message shown above suggests a record with the sequence number 938 causes a conflict. You can delete the record by executing:</p>
 <pre>	gfjournaladmin /var/gfarm-metadata/journal/0000000000.gmj 938</pre> <p>Note that <b>gfjournaladmin</b> cannot erase a journal record of BEGIN (operation ID 1) or END (operation ID 2).</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Displays a list of command options.</p>
<p><b>-?</b></p>
<p>Equivalent to <b>-h</b>.</p>
<p><b>-n</b></p>
<p>Read a journal file, but do not write actually.</p>
<p><b>-v</b></p>
<p>Prints verbose messages.</p>
