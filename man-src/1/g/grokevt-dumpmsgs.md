---
title: "grokevt-dumpmsgs(1)"
name: "grokevt-dumpmsgs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grokevt-dumpmsgs/"
description: "grokevt-dumpmsgs – A tool for dumping the contents of message databases built previously by grokevt-ripdll(1)."
---

<p>grokevt-dumpmsgs – A tool for dumping the contents of message databases built previously by grokevt-ripdll(1).</p> <h2>SYNOPSIS</h2>
<pre><code>grokevt-dumpmsgs message-db1 [message-db2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>grokevt-dumpmsgs takes one or more message databases previously built with grokevt-ripdll(1) and prints out all entries to stdout. This is mainly a debugging tool, but may be useful for analyzing the message contents of PE files while developing other applications.</p> <h2>ARGUMENTS</h2>
<p><b>grokevt-dumpmsgs</b> uses the following arguments:</p>
<dl> 
<dt><i>message-dbN</i></dt> 
<dd>If multiple message databases are supplied, entries of all databases are printed to stdout in the order they are provided.</dd>
</dl> <h2>OUTOUT</h2>
<p>grokevt-dumpmsgs prints each database entry out on a single line, in two comma-separated columns. The first column is the message ID, which is in the format:</p>

<pre>          XXXX-YYYYYYYY
        </pre>
<p>Here, XXXX represents the message's language code, and the YYYYYYYY represents the message's relative virtual address (RVA) within the message block of the PE file. The second column contains the message itself. Messages containing special characters (such as newlines or commas) are encoded in the same manner that grokevt-parselog(1) encodes them (&quot;%XX&quot; where XX is the hexadecimal value of the character).</p> <h2>BUGS</h2>
<p>Probably several. This particular script has not been extensively tested.</p> <h2>CREDITS</h2>
<p>Written by Timothy D. Morgan.</p> <h2>LICENSE</h2>
<p>Please see the file &quot;LICENSE&quot; included with this software distribution.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License version 3 for more details.</p> <h2>SEE ALSO</h2>
<p>grokevt(7) grokevt-addlog(1) grokevt-builddb(1) grokevt-findlogs(1) grokevt-parselog(1) grokevt-ripdll(1)</p>
