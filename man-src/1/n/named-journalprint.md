---
title: "named-journalprint(1)"
name: "named-journalprint"
section: "1"
letter: "n"
url: "/docs/linux/man/1-named-journalprint/"
description: "named-journalprint – print zone journal in human-readable form"
---

<p>named-journalprint – print zone journal in human-readable form</p> <h2>SYNOPSIS</h2>
<pre><code>named-journalprint [-c serial] [-dux] {journal}</code></pre><h2>DESCRIPTION</h2>
<p><b>named-journalprint</b> scans the contents of a zone journal file, printing it in a human-readable form, or, optionally, converting it to a different journal file format.</p>
<p>Journal files are automatically created by <b>named</b> when changes are made to dynamic zones (e.g., by <b>nsupdate</b>). They record each addition or deletion of a resource record, in binary format, allowing the changes to be re-applied to the zone when the server is restarted after a shutdown or crash. By default, the name of the journal file is formed by appending the extension <b>.jnl</b> to the name of the corresponding zone file.</p>
<p><b>named-journalprint</b> converts the contents of a given journal file into a human-readable text format. Each line begins with <b>add</b> or <b>del</b>, to indicate whether the record was added or deleted, and continues with the resource record in master-file format.</p>
<p>The <b>-c</b> (compact) option provides a mechanism to reduce the size of a journal by removing (most/all) transactions prior to the specified serial number. Note: this option <i>must not</i> be used while <b>named</b> is running, and can cause data loss if the zone file has not been updated to contain the data being removed from the journal. Use with extreme caution.</p>
<p>The <b>-x</b> option causes additional data about the journal file to be printed at the beginning of the output and before each group of changes.</p>
<p>The <b>-u</b> (upgrade) and <b>-d</b> (downgrade) options recreate the journal file with a modified format version. The existing journal file is replaced. <b>-d</b> writes out the journal in the format used by versions of BIND up to 9.16.11; <b>-u</b> writes it out in the format used by versions since 9.16.13. (9.16.12 is omitted due to a journal-formatting bug in that release.) Note that these options <i>must not</i> be used while <b>named</b> is running.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-named/">named</a>(8)</b>, <b><a href="/docs/linux/man/1-nsupdate/">nsupdate</a>(1)</b>, BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
