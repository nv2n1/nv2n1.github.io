---

title: "rearj(1)"
name: "rearj"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rearj/"
description: "rearj – Converts other archive formats to .arj files"
---

<p>rearj – Converts other archive formats to .arj files</p> <h2>SYNOPSIS</h2>
<pre><code>rearj [options] &lt;!listfile(s)|filespec(s)|wildname(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rearj</b> command can repackage other archive formats to arj.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-+</b></dt> 
<dd>Ignore REARJ_SW variable.</dd> 
<dt><b>-a</b><i>[suffix]</i></dt> 
<dd>Convert archives within archives (&quot;*&quot; for all formats).</dd> 
<dt><b>-b</b><i>command</i></dt> 
<dd>Execute command before extracting files.</dd> 
<dt><b>-c</b><i>command</i></dt> 
<dd>Execute command on extracted files before counting them.</dd> 
<dt><b>-d</b></dt> 
<dd>Delete original archives.</dd> 
<dt><b>-e</b></dt> 
<dd>No error switch.</dd> 
<dt><b>-f</b></dt> 
<dd>Convert diskette archives.</dd> 
<dt><b>-g</b></dt> 
<dd>Skip creation of output archive.</dd> 
<dt><b>-i</b><i>[name]</i></dt> 
<dd>Check integrity of <i>rearj</i> program.</dd> 
<dt><b>-j</b></dt> 
<dd>Skip if output archive size is larger than the original.</dd> 
<dt><b>-k</b></dt> 
<dd>Skip archive timestamping.</dd> 
<dt><b>-l</b><i>[name]</i></dt> 
<dd>Write append log file (default name is <i>rearj.log</i>).</dd> 
<dt><b>-m</b><i>[date]</i></dt> 
<dd>Select archives before date in <i>YYMMDDHHMMSS</i> format.</dd> 
<dt><b>-n</b><i>[date]</i></dt> 
<dd>Select archives on or after date in <i>YYMMDDHHMMSS</i> format.</dd> 
<dt><b>-o</b></dt> 
<dd>Allow overwrite of existing target archive.</dd> 
<dt><b>-p</b></dt> 
<dd>Ignore long filenames under Windows 95.</dd> 
<dt><b>-q</b></dt> 
<dd>Query for each archive to convert.</dd> 
<dt><b>-r</b></dt> 
<dd>Recurse through subdirectories.</dd> 
<dt><b>-s</b></dt> 
<dd>Skip verify of file count and total size.</dd> 
<dt><b>-t</b><i>suffix</i></dt> 
<dd>Create suffix type archives.</dd> 
<dt><b>-u</b><i>[bak]</i></dt> 
<dd>Allow update of archive with backup (default is <i>BAK</i>).</dd> 
<dt><b>-v</b></dt> 
<dd>Execute configured command on extracted files.</dd> 
<dt><b>-w</b><i>dir</i></dt> 
<dd>Assign work directory.</dd> 
<dt><b>-x</b><i>[!]file</i></dt> 
<dd>Exclude by filename, wildname, or listfile.</dd> 
<dt><b>-y</b><i>[text]</i></dt> 
<dd>Delete output archive and write text to log (testing mode).</dd> 
<dt><b>-z</b></dt> 
<dd>Simulate operation.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>REARJ_SW</b> If set, its value will be used as command line options.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success.</dd> 
<dt><b>1</b></dt> 
<dd>File not found.</dd> 
<dt><b>2</b></dt> 
<dd>File is not a configured archive type.</dd> 
<dt><b>3</b></dt> 
<dd>Target archive already exists.</dd> 
<dt><b>4</b></dt> 
<dd>Not enough disk space.</dd> 
<dt><b>5</b></dt> 
<dd>User skipped or user did not select update option.</dd> 
<dt><b>6</b></dt> 
<dd>UNPACK command error.</dd> 
<dt><b>7</b></dt> 
<dd>PACK command error.</dd> 
<dt><b>8</b></dt> 
<dd>Target cannot support directories.</dd> 
<dt><b>9</b></dt> 
<dd>Wrong file count.</dd> 
<dt><b>10</b></dt> 
<dd>Wrong total size.</dd> 
<dt><b>11</b></dt> 
<dd>Internal archive REARJ error.</dd> 
<dt><b>12</b></dt> 
<dd>Rename archive error.</dd> 
<dt><b>13</b></dt> 
<dd>Invoked -v command error (found a virus?).</dd> 
<dt><b>14</b></dt> 
<dd>Output archive is larger.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt><b>rearj * -r -d</b></dt> 
<dd>Convert all archives to <b>ARJ</b> format, searching all subdirectories, deleting original archives.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arj/">arj</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ola Lundqvist &lt;opal@debian.org&gt; in pod format, then converted by Guillem Jover &lt;guillem@debian.org&gt; to nroff format.</p>
