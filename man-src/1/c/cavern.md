---
title: "cavern(1)"
name: "cavern"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cavern/"
description: "cavern – process raw survey data"
---

<p>cavern – process raw survey data</p> <h2>SYNOPSIS</h2>
<pre><code>cavern [OPTIONS] SURVEY_DATA_FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>cavern</b> is the Survex data processing engine.</p>
<p><b>cavern</b> is a command line tool, but if you're not a fan of working from the command line you can open unprocessed survey data files with <b>aven</b> and it will run <b>cavern</b> for you, and if successful, display the processed data. If there are any warnings and errors, <b>aven</b> will show a log window with the output with clickable links to open the affected file at the problematic line.</p>
<p>If multiple survey data files are listed on the command line, they are processed in order from left to right. Settings are reset to their defaults before processing each file.</p>
<p>Each <i>SURVEY_DATA_FILE</i> must be unprocessed survey data in a format which Survex supports, either native format (<b>.svx</b>) or Compass format (<b>.mak</b>, <b>.dat</b> or <b>.clp</b>), or Walls format (<b>.wpj</b> or <b>.srv</b>).</p>
<p>Support for Compass <b>.clp</b> was added in Survex 1.4.6; support for Walls was added in Survex 1.4.9.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-o</b>, <b>--output=</b><i>OUTPUT</i></b></dt> 
<dd>Sets location for output files.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Suppresses the messages indicating the current stage of processing. Repeating this option (<b>--quiet --quiet</b> or <b>-qq</b>) this also suppresses reporting the number of stations, legs, loops, and length totals.</dd> 
<dt><b><b>-s</b>, <b>--no-auxiliary-files</b></b></dt> 
<dd>do not create .err file.</dd> 
<dt><b><b>-w</b>, <b>--warnings-are-errors</b></b></dt> 
<dd>turn warnings into errors.</dd> 
<dt><b><b>--log</b></b></dt> 
<dd>Send screen output to a .log file.</dd> 
<dt><b><b>-v</b>, <b>--3d-version=</b><i>3D_VERSION</i></b></dt> 
<dd>Specify the 3d file format version to output. By default the latest version is written, but you can override this to produce a 3d file which can be read by software which doesn't understand the latest 3d file format version. Note that any information which the specified format version didn't support will be omitted.</dd> 
<dt><b><b>--help</b></b></dt> 
<dd>display short help and exit</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>output version information and exit</dd>
</dl><h2>OUTPUT</h2>
<p>If there were no errors during processing, cavern produces two output files, with the extensions <b>.3d</b> and <b>.err</b> (unless <b>--no-auxiliary-files</b> is specified in which case only the <b>.3d</b> file is produced).</p>
<p>These two files are always created with their respective extensions. By default they are created in the current directory, with the same base filename as the first <i>SURVEY_DATA_FILE</i> listed on the command line.</p>
<p>E.g. if you process the data file <b>entrance.svx</b> with the command <b>cavern entrance</b> or <b>cavern entrance.svx</b> then the files <b>entrance.3d</b> and <b>entrance.err</b> will be created.</p>
<p>You can change the directory and/or base filename using the <b>--output</b> command line option. If you specify a directory then output files will go there instead of the current directory, but still use the basename of the first <i>SURVEY_DATA_FILE</i>. If you specify a filename which is not a directory (note that it doesn't need to actually exist as a file) then the directory this file is in is used, and also the basename of the filename is used instead of the basename of the first <i>SURVEY_DATA_FILE</i>.</p>
<p>Details of the output files:</p> <dl> 
<dt><b><b>.3d</b></b></dt> 
<dd>This is a binary file format containing the adjusted survey data and associated meta data.</dd> 
<dt><b><b>.err</b></b></dt> 
<dd>This is a text file which contains statistics about each traverse in the survey which is part of a loop. It includes various statistics for each traverse:</dd>
</dl> <dl> 
<dt><b>Original length</b></dt> 
<dd>This is the measured length of the traverse (for a &quot;normal&quot; or &quot;diving&quot; survey this is the sum of the tape readings after applying calibration corrections).</dd> 
<dt><b>Number of legs</b></dt> 
<dd>The number of survey legs in the traverse</dd> 
<dt><b>Moved</b></dt> 
<dd>How much one end of the traverse moved by relative to the other after loop closure</dd> 
<dt><b>Moved per leg</b></dt> 
<dd><i>Moved</i> / <i>Number of legs</i></dd> 
<dt><b>Percentage error</b></dt> 
<dd>(<i>Moved</i> / <i>Original length</i>) as a percentage. This seems to be a popular measure of how good or bad a misclosure is, but it's a problematic one because a longer traverse will naturally tend to have a lower percentage error so you can't just compare values between traverses. We recommend using the <i>E</i>, <i>H</i> and <i>V</i> values instead.</dd> 
<dt><b>Error (<i>E</i>)</b></dt> 
<dd>This isn't labelled in the <i>.err</i> file but is the value on a line by itself. In <b>aven</b> it's the value used by <i>Colour by Error</i>. It is <i>Moved</i> divided by the standard deviation for the traverse based on the standard errors specified for the instruments. This tells us how plausible it is that the misclosure is just due to random errors. It is a number of standard deviations, so the 68-95-99.7 rule &lt;https://en.wikipedia.org/wiki/68%E2%80%9395%E2%80%9399.7_rule&gt; applies - e.g. approximately 99.7% of traverses should have a value of 3.0 or less (assuming the specified instrument standard deviations are realistic).</dd> 
<dt><b>Horizontal Error (<i>H</i>)</b></dt> 
<dd>This is like <i>E</i> but only considers the horizontal component. In <b>aven</b> it's the value used by <i>Colour by Horizontal Error</i>. You can identify suspect traverses by looking at <i>E</i> and then compare <i>H</i> and <i>V</i> to see what sort of blunder might explain the misclosure. For example, if <i>H</i> is small but <i>V</i> is large it could be a clino reading or plumb with an incorrect sign, or a tape blunder on a plumbed leg; if <i>H</i> is large but <i>V</i> is small it could be a compass blunder, or a tape blunder of a nearly-flat leg.</dd> 
<dt><b>Vertical Error (<i>V</i>)</b></dt> 
<dd>This is like <i>E</i> but only considers the vertical component. In <b>aven</b> it's the value used by <i>Colour by Vertical Error</i>.</dd>
</dl>
<p>This information is now also present in the <b>.3d</b> file so you can view the survey coloured by these errors, but the <b>.err</b> file can still be useful as you can sort it using <b>sorterr</b> to get a ranked list of the sections of survey with the worst misclosure errors.</p><p>Cavern also reports a range of statistics at the end of a successful run:</p> <ul> <li>The highest and lowest stations and the height difference between them</li> <li>The East-West and North-South ranges, and the Northernmost, Southernmost, Easternmost, and Westernmost stations.</li> <li>The total length of the survey (before and after adjustment). This total excludes survey legs flagged as <b>SURFACE</b>, <b>DUPLICATE</b>, or <b>SPLAY</b>.</li> <li>The number of stations and legs. Note that a <b>*equate</b> is counted as a leg in this statistic.</li> <li>The number of each size of node in the network (where size is number of connections to a station) i.e. a one node is the end of a dead-end traverse, a two-node is a typical station in the middle of a traverse, a three-node is a T-junction etc.</li> <li>How long the processing took and how much CPU time was used.</li>
</ul><p>If you successfully processed your data by loading it into <b>aven</b> then you can see this log output by using <b>File-&gt;Show Log</b> (also available as an icon in the toolbar).</p> <h3>Error Messages</h3>
<p>There are many different error messages that you can get when processing data. Along with the error message, a location is reported. For an error like &quot;file not found&quot; this only reports the filename, but usually it will give the filename and line number of the offending line, and in many cases also an offset or span within the line.</p>
<p>The format of the location data follows that used by the GCC compiler so if your text editor can parse errors from GCC then you should be able to set it to allow you to jump to the file and line of each error.</p>
<p>One common cause of errors and warnings are typing mistakes. Another is your survey data not being all attached to fixed points (which is a warning since Survex 1.4.10, but was an error prior to this; in this situation, Survex will list at least one station in each piece of survey data which is not connected).</p>
<p>We try to make error and warning messages self-explanatory, but welcome feedback on cases where you get a message which seems unclear.</p>
<p>Generally you want to look at the first reported error first as there can be a cascade effect where one error triggers another. Cavern will stop after more than 50 errors. This usually indicates something like the incorrect data order being specified and deluging the user with error messages in such cases usually makes the actual problem less clear.</p> <h2>SEE ALSO</h2>
<p><b>aven</b>(1), <b>diffpos</b>(1), <b>dump3d</b>(1), <b>extend</b>(1), <b>sorterr</b>(1), <b>survexport</b>(1)</p> <h2>Copyright</h2>
<p>1998-2025</p>
