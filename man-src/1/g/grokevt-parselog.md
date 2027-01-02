---
title: "grokevt-parselog(1)"
name: "grokevt-parselog"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grokevt-parselog/"
description: "grokevt-parselog – Parse a windows event log and generate human-readable output based on message resources stored in a database."
---

<p>grokevt-parselog – Parse a windows event log and generate human-readable output based on message resources stored in a database.</p> <h2>SYNOPSIS</h2>
<p>grokevt-parselog -?|--help</p><p>grokevt-parselog -l database-dir</p><p>grokevt-parselog -m database-dir log-type</p><p>grokevt-parselog [-v] [-H] [-h] database-dir log-type</p><h2>DESCRIPTION</h2>
<p>grokevt-parselog reads a windows event log (.evt file) and combines that information with messages templates and other resources stored in a pre-generated database. This is then printed to stdout in a comma-separated values (CSV) format. The database must first be created by grokevt-builddb(1).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>database-dir</i></dt> 
<dd>This is the directory where the database is stored. Currently, the actual log files from the original system are also stored in this directory tree.</dd> 
<dt><i>log-type</i></dt> 
<dd>This is the windows name for the log. By default windows has the following logs:  <pre>             Application
             Security
             System
            </pre> <p>But others may have been created by third party software. Use the -l option to print a list of all available log types. (The log names are case-sensitive.)</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b></dt> 
<dd>Prints a basic usage statement.</dd> 
<dt><b>--help</b></dt> 
<dd>Same as -?.</dd> 
<dt><b>-l</b></dt> 
<dd>Log list mode. Lists the logs available in the specified database.</dd> 
<dt><b>-m</b></dt> 
<dd>Meta information mode. Lists meta information stored in the header of the specified log file. Does not print any actual log records. (Format of output in this mode is still subject to change.)</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Prints status messages to stderr, which can be helpful for debugging.</dd> 
<dt><b>-h</b></dt> 
<dd>Prints a header row at the top of the CSV output containing labels for each column. (This is the default behavior.)</dd> 
<dt><b>-H</b></dt> 
<dd>Disables the printing of a header row. This is useful when grokevt-parselog is used in a script.</dd>
</dl> <h2>OUTPUT</h2>
<p>While the output format is compatible with programs (such as spreadsheets) that understand the de-facto CSV standard format, the format is additionally constrained in that each log entry is written to a single line. Also, special characters and non-printable characters are encoded using a URL-like encoding format of &quot;%XX&quot; where XX are the hexadecimal digits of an encoded character. New line characters and other special characters along with binary data are encoded this way to allow for easy use of <a href="/docs/linux/man/1-grep/">grep</a>(1) and similar command line tools.</p> <h2>EXAMPLES</h2>
<p>To list all available logs types stored in '~/example.grokevt':</p>

<pre>	  grokevt-parselog -l ~/example.grokevt
        </pre>
<p>To read the 'Application' log from the database stored in '~/example.grokevt' and print it to stdout:</p>

<pre>	  grokevt-parselog ~/example.grokevt Application
        </pre>
<p>To read the 'System' log from the database stored in '~/example.grokevt' and print it to stdout without a header, and with verbosity turned on:</p>

<pre>	  grokevt-parselog -v -H ~/example.grokevt System
        </pre> <h2>BUGS</h2>
<p>Probably a few. This script has not been extensively tested with some guest platforms.</p>
<p>The file event log file format is pretty well understood and implemented, but some diabolical wrapped, dirty, or fragmentary logs may not be correctly parsed.</p>
<p>Unicode support is currently limited. Any suggestions on how to better handle unicode output would be appreciated.</p> <h2>CREDITS</h2>
<p>Originally written by Jamie French. Converted to Python and extended by Timothy D. Morgan. Andreas Schuster has contributed greatly to the understanding of the event log format.</p> <h2>LICENSE</h2>
<p>Please see the file &quot;LICENSE&quot; included with this software distribution.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License version 3 for more details.</p> <h2>SEE ALSO</h2>
<p>grokevt(7) grokevt-addlog(1) grokevt-builddb(1) grokevt-dumpmsgs(1) grokevt-findlogs(1) grokevt-ripdll(1)</p>
