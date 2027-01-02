---
title: "gfjournal(1)"
name: "gfjournal"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfjournal/"
description: "gfjournal – display status of a journal file"
---

<p>gfjournal – display status of a journal file</p> <h2>SYNOPSIS</h2>
<pre><code>gfjournal [options] journal-file</code></pre><h2>DESCRIPTION</h2>
<p><b>gfjournal</b> reads a journal file and outputs status report about the file to standard out. By default, it outputs the status summary of the journal file, like this:</p>
 <pre>	records  seqnum(min/max)          record length(min/max/ave)
	     30           2/          31          24/    120/     37</pre> <p>With '-l' option, <b>gfjournal</b> also outputs all records in the journal file:</p>
 <pre>	seqnum    operation        length  argument
	        2 BEGIN                 24
	        3 MDHOST_ADD            56 name=gfmd1.example.com
	        4 END                   24
	        5 BEGIN                 24
	        6 USER_ADD              68 username=gfarmadm
	        7 END                   24
	(snip)
	records  seqnum(min/max)          record length(min/max/ave)
	     30             2/        31          24/    120/     37</pre> <h2>OPTIONS</h2>
<p><b>-d</b></p>
<p>Set log level to 'debug'.</p>
<p><b>-h</b></p>
<p>Displays a list of command options.</p>
<p><b>-?</b></p>
<p>Equivalent to <b>-h</b>.</p>
<p><b>-l</b></p>
<p>List all records in the journal file.</p>
<p><b>-m</b></p>
<p>Display the maximum sequence number only.</p>
<p><b>-r</b></p>
<p>Do not display status summary or a header line for a list of records. This option is effective only when it is specified with <b>-l</b> option.</p>
<p><b>-v</b></p>
<p>Prints verbose messages.</p>
