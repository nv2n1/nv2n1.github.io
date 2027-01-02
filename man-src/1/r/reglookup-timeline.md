---
title: "reglookup-timeline(1)"
name: "reglookup-timeline"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reglookup-timeline/"
description: "reglookup-timeline – Windows NT+ registry MTIME timeline generator"
---

<p>reglookup-timeline – Windows NT+ registry MTIME timeline generator</p> <h2>SYNOPSIS</h2>
<pre><code>reglookup-timeline [-H] registry-file [registry-file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This script is a wrapper for <b>reglookup(1)</b>, and reads one or more registry files to produce an MTIME-sorted output. This is helpful when building timelines for forensic investigations.</p> <h2>PARAMETERS</h2>
<p><b>reglookup-timeline</b> accepts one or more registry file names. All of the provided registries will be parsed using <b>reglookup(1)</b>. The <b>-H</b> option may be used to omit the header line.</p> <h2>OUTPUT</h2>
<p><b>reglookup-timeline</b> generates a comma-separated values (CSV) compatible format to stdout. While the output of <b>reglookup-timeline</b> and <b>reglookup(1)</b> differ in the columns returned, the base format is the same.</p>
<p>Currently, <b>reglookup-timeline</b> returns three columns: MTIME, FILE, and PATH. Only rows representing registry keys are returned, since MTIMEs are not stored for values. The FILE column indicates which registry file (provided as an argument) the key came from. Finally, the PATH field contains the full registry path to the key. Records are returned sorted in ascending order based on the MTIME column.</p> <h2>BUGS</h2>
<p>This script is new, and as such it's interface may change significantly over the next few revisions. In particular, additional command line options will likely be added, and the output of the script may be altered in minor ways.</p>
<p>It is very difficult to find documentation on what precise operations cause the MTIMEs to be updated. Basic experimentation indicates that a key's stamp is updated anytime an immediate sub-value or sub-key is created, renamed, deleted, or it's value is modified. If this MTIME data is critical to an investigation, any conclusions should be validated through experimentation in a controlled lab environment.</p>
<p>This software should be considered unstable at this time.</p> <h2>CREDITS</h2>
<p>This script was written by Timothy D. Morgan based on suggestions from Uwe Danz.</p>
<p>Please see source code for a full list of copyrights.</p> <h2>LICENSE</h2>
<p>Please see the file &quot;LICENSE&quot; included with this software distribution.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License version 3 for more details.</p> <h2>SEE ALSO</h2>
<p>reglookup(1) reglookup-recover(1)</p>
