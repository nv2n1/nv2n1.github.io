---
title: "grokevt-builddb(1)"
name: "grokevt-builddb"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grokevt-builddb/"
description: "grokevt-builddb – Builds a database tree based on a single windows system for the purpose of event log conversion."
---

<p>grokevt-builddb – Builds a database tree based on a single windows system for the purpose of event log conversion.</p> <h2>SYNOPSIS</h2>
<pre><code>grokevt-builddb [ -c CSID ] config-profile output-dir</code></pre><h2>DESCRIPTION</h2>
<p>grokevt-builddb uses grokevt-ripdll(1) and reglookup(1) along with information found in configuration files to extract all necessary information from a windows installation for the conversion of event log files. The registry is read to determine the locations of critical DLLs and the event log files themselves. This, and other information out of the registry is stored in a directory structure which acts as a kind of flat-file database. This database can then be used by grokevt-parselog(1) to generate human-readable output.</p>
<p>The key to successfully running this utility is proper configuration. Please see grokevt(7) for information on what needs to be configured.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>config-profile</i></dt> 
<dd>This is the name of the configuration profiles stored in the global configuration directory under the directory 'systems'. See grokevt(7) for more details on how to properly configure a system profile.</dd> 
<dt><i>output-dir</i></dt> 
<dd>The path to the location of the output database. If anything already exists in this directory, it may be overwritten or deleted.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>CSID</i></dt> 
<dd>This option allows one to explicitly set which ControlSet in the registry is used to extract event log message mappings. If specified, this item must be a positive decimal integer. If unspecified, grokevt-builddb will attempt to determine the best ControlSet by looking at the most recent CurrentControlSet, stored in the system registry under the path '/Select/Current'. Most users should ignore this option unless there is a specific reason why the last CurrentControlSet should not be used.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To generate a database at '~/win2k.grokevt' based on the system configuration profile 'win2k':</p>

<pre>      grokevt-builddb win2k ~/win2k.grokevt
     </pre>
<p>To repeat the last command, instead using registry information explicitly from /ControlSet002:</p>

<pre>      grokevt-builddb -c 2 win2k ~/win2k.grokevt
     </pre> <h2>BUGS</h2>
<p>Probably a few. This script has not been extensively tested with some guest platforms.</p>
<p>The databases built with this script may not be portable to other systems, depending on the database drivers installed and used in Python.</p> <h2>CREDITS</h2>
<p>Written by Timothy D. Morgan.</p> <h2>LICENSE</h2>
<p>Please see the file &quot;LICENSE&quot; included with this software distribution.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License version 3 for more details.</p> <h2>SEE ALSO</h2>
<p>grokevt(7) grokevt-addlog(1) grokevt-dumpmsgs(1) grokevt-findlogs(1) grokevt-parselog(1) grokevt-ripdll(1) reglookup(1)</p>
