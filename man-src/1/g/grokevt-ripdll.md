---
title: "grokevt-ripdll(1)"
name: "grokevt-ripdll"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grokevt-ripdll/"
description: "grokevt-ripdll – A tool for extracting message resources from a PE-formatted file."
---

<p>grokevt-ripdll – A tool for extracting message resources from a PE-formatted file.</p> <h2>SYNOPSIS</h2>
<pre><code>grokevt-ripdll input-dll output-db</code></pre><h2>DESCRIPTION</h2>
<p>grokevt-ripdll parses a PE-formatted file (modern .exe and .dll files are examples PE-formatted files) and extracts all message resources. These resources are then stored in a Berkeley-style database file, which maps relative virtual addresses (RVAs) to the message resources themselves. These RVAs are what can be found in a windows event log file (.evt extension) to reference the proper message resource. This utility is not intended to be used directly by end-users. It is used by grokevt-builddb(1) to extract resources from all DLL/EXEs referenced in the registry.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>input-dll</i></dt> 
<dd>This is the PE formatted file to extract resources from. (It doesn't need to have a .dll extension, but it is most commonly used on DLLs.)</dd> 
<dt><i>output-db</i></dt> 
<dd>The database file to store the RVA-&gt;message mapping in. If this file already exists, it will be overwritten. To extract the entries stored in this database, see grokevt-dumpmsgs(1).</dd>
</dl> <h2>BUGS</h2>
<p>Probably a few. This script has not been extensively tested with some guest platforms or with non-english systems.</p>
<p>The documentation used as a reference for PE formatted files was not complete or not completely accurate in places. Much guess-and-check took place.</p> <h2>CREDITS</h2>
<p>Original PE header code borrowed from the pymavis project. For more information, see:</p>

<pre>          http://www.mplayerhq.hu/~arpi/pymavis/
        </pre>
<p>Message resource parsing added by Timothy D. Morgan.</p> <h2>LICENSE</h2>
<p>Please see the file &quot;LICENSE&quot; included with this software distribution.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License version 3 for more details.</p> <h2>SEE ALSO</h2>
<p>grokevt(7) grokevt-addlog(1) grokevt-builddb(1) grokevt-dumpmsgs(1) grokevt-findlogs(1) grokevt-parselog(1)</p>
