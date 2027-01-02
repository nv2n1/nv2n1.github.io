---
title: "reglookup-recover(1)"
name: "reglookup-recover"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reglookup-recover/"
description: "reglookup-recover – Windows NT+ registry deleted data recovery tool"
---

<p>reglookup-recover – Windows NT+ registry deleted data recovery tool</p> <h2>SYNOPSIS</h2>
<pre><code>reglookup-recover [options] registry-file</code></pre><h2>DESCRIPTION</h2>
<p>reglookup-recover attempts to scour a Windows registry hive for deleted data structures and outputs those found in a CSV-like format.</p> <h2>OPTIONS</h2>
<p><b>reglookup-recover</b> accepts the following parameters:</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-h</b></dt> 
<dd>Enables the printing of a column header row. (default)</dd> 
<dt><b>-H</b></dt> 
<dd>Disables the printing of a column header row.</dd> 
<dt><b>-l</b></dt> 
<dd>Display cells which could not be interpreted as valid registry structures at the end of the output.</dd> 
<dt><b>-L</b></dt> 
<dd>Do not display cells which could not be interpreted as valid registry structures. This is the default behavior.</dd> 
<dt><b>-r</b></dt> 
<dd>Display raw cell contents for cells which were interpreted as intact data structures. This additional output will appear on the same line as the interpreted data.</dd> 
<dt><b>-R</b></dt> 
<dd>Do not display raw cell contents for cells which were interpreted as intact data structures. This is the default behavior.</dd> 
<dt><i>registry-file</i></dt> 
<dd>Required argument. Specifies the location of the registry file to read. The system registry files should be found under: <b>%SystemRoot%/system32/config</b>.</dd>
</dl> <h2>OUTPUT</h2>
<p><b>reglookup-recover</b> generates a comma-separated values (CSV) like output and writes it to stdout. For more information on the syntax of the general format, see <b>reglookup(1)</b>.</p>
<p>This tool is new and the output format, particularly the included columns, may change in future revisions. When this format stablizes, additional documentation will be included here.</p> <h2>EXAMPLES</h2>
<p>To dump the recoverable contents of a system registry hive:</p>

<pre>	reglookup-recover /mnt/win/c/WINDOWS/system32/config/system
      </pre>
<p>Extract all available unallocated data, including unparsable unallocated space and the raw data associated with parsed cells in a user-specific registry:</p>

<pre>	reglookup-recover -r -l '/mnt/win/c/Documents and Settings/user/NTUSER.DAT'
      </pre> <h2>BUGS</h2>
<p>This program has been smoke-tested against most current Windows target platforms, but a comprehensive test suite has not yet been developed. (Please report results to the development mailing list if you encounter any bugs. Sample registry files and/or patches are greatly appreciated.)</p>
<p>This program is new as of RegLookup release 0.9.0 and should be considered unstable.</p>
<p>For more information on registry format details and the recovery algorithm, see:</p>
<p>http://sentinelchicken.com/research/registry_format/ http://sentinelchicken.com/research/registry_recovery/</p> <h2>CREDITS</h2>
<p>This program was written by Timothy D. Morgan.</p> <h2>LICENSE</h2>
<p>Please see the file &quot;LICENSE&quot; included with this software distribution.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License version 3 for more details.</p> <h2>SEE ALSO</h2>
<p>reglookup-timeline(1) reglookup-recover(1)</p>
