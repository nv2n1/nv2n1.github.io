---
title: "grokevt-findlogs(1)"
name: "grokevt-findlogs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grokevt-findlogs/"
description: "grokevt-findlogs – Attempts to find log file fragments in raw binary files, such as memory dumps and disk images."
---

<p>grokevt-findlogs – Attempts to find log file fragments in raw binary files, such as memory dumps and disk images.</p> <h2>SYNOPSIS</h2>
<p>grokevt-findlogs -?</p><p>grokevt-findlogs [-v] [-h] [-H] [-o offset] raw-file</p><h2>DESCRIPTION</h2>
<p>grokevt-findlogs searches a raw binary file for event log records. It produces a simple comma-separated values (CSV) output to stdout which includes metadata and offsets of any hits. Using the metadata and offset/contiguity information, it should be easy to determine if the hits are false positives or not.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>raw-file</i></dt> 
<dd>The binary file to be searched.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b></dt> 
<dd>Prints a basic usage statement.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Prints status messages to stderr, which can be helpful for debugging. (Currently does nothing.)</dd> 
<dt><b>-h</b></dt> 
<dd>Prints a header row at the top of the CSV output containing labels for each column. (This is the default behavior.)</dd> 
<dt><b>-H</b></dt> 
<dd>Disables the printing of a header row. This is useful when grokevt-findlogs is used in a script.</dd> 
<dt><b>-o </b><i>offset</i></dt> 
<dd>Begin search at this byte offset within the binary file.</dd>
</dl> <h2>BUGS</h2>
<p>Probably a few. This script has not been extensively tested with some guest platforms.</p>
<p>There are likely some speed improvements that could be made.</p> <h2>CREDITS</h2>
<p>Written by Timothy D. Morgan</p> <h2>LICENSE</h2>
<p>Please see the file &quot;LICENSE&quot; included with this software distribution.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License version 3 for more details.</p> <h2>SEE ALSO</h2>
<p>grokevt(7) grokevt-addlog(1) grokevt-builddb(1) grokevt-dumpmsgs(1) grokevt-parselog(1) grokevt-ripdll(1)</p>
