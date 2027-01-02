---
title: "Analizo::Command::metrics_history(3)"
name: "analizo-command-metrics_history"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-command-metrics_history/"
description: "analizo-metrics-history – processes a Git repository collection metrics"
---

<p>analizo-metrics-history – processes a Git repository collection metrics</p> <h2>USAGE</h2>
<pre>  analizo metrics-history [OPTIONS] [&lt;input&gt;]
</pre> <h2>DESCRIPTION</h2>
<p>Processes a Git repository collection metrics for every single revision.</p>
<p><b>analizo metrics-history</b> will process <i>input</i>, a Git repository with a working copy of the source code (i.e. not a bare git repository), checkout every relevant commit and run <b>analizo metrics</b> on it. The metrics for all of the revisions will be accumulated in a file called <i>metrics.csv</i> inside <i>input</i>. If <i>input</i> is omitted, the current directory (.) s assumed.</p>
<p>analizo metrics-history is part of the analizo suite.</p> <h2>RELEVANT COMMITS</h2>
<p><b>analizo metrics-history</b> considers as relevant the commits that changed at least one source code file. Consequently, it skips all the commits where no source code file was changed, such as documentation, translations, build system changes, etc.</p>
<p>Currently we support C, C++, Java and C# projects, and therefore files considered source code are the ones terminated in <i>.c</i>, <i>.h</i>, <i>.cpp</i>, <i>.cxx</i>, <i>.cc</i>, <i>.hh</i>, <i>.hpp</i>, <i>.java</i> and <i>.cs</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--parallel N, -p N</dt> 
<dd>Activates support for parallel processing, using <i>N</i> concurrent worker processes. Usually you will want N to be less than or equal to the number of CPUs in your machine. <p>Note that analizo metrics extraction is a CPU-intensive process, so setting N as the exactly number of CPUs you have may bring your machine to an unusable state.</p> </dd> 
<dt>--language LANGUAGE, --exclude DIRECTORY</dt> 
<dd>Use programming language and directory exclusion filters. See <b>analizo-metrics(1)</b> for a description of these options.</dd> 
<dt>--output &lt;file&gt;, -o &lt;file&gt;</dt> 
<dd>Make the output be written to <i>file</i>. The default value and valid values depend on the output format, see &quot;Output formats&quot; below.</dd> 
<dt>--format FORMAT, -f FORMAT</dt> 
<dd>Specifies with output driver, and consequently the output format, to use. See &quot;Output Formats&quot; below for a description of the available output drivers.</dd> 
<dt>--list, -l</dt> 
<dd>Instead of actually processing the history, just print out the ids of the commits that would be processed.</dd> 
<dt>--progressbar, -b</dt> 
<dd>Displays a progress bar during the execution, so that you know approximately how long analizo is going to take to finish.</dd>
</dl> <h2>Output formats</h2>
<p>Using the <i>--format</i> option, you can use the following output drivers:</p> <h3>csv</h3>
<p>This is the default output driver. By default, the output will be written to the standard output. If can direct the output to a file using the <i>--output</i> option.</p> <h3>db</h3>
<p>Stores the extracted data in a relational database.</p>
<p>When you use this driver, you can specify where exactly to store the data using the <i>--output</i> option. If you do not specify an explicit target, analizo will write to a SQLite database in a file called <i>output.sqlite3</i> in the current directory. If you pass a filename, and analizo will store the data in a SQLite database that will be created on that file. You can direct the output to any other database by using <i>--output DSN</i>, where <i>DSN</i> is a DBI Data Source Name.</p>
<p>You can check <b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3pm) for details. Note that if you a database other than SQLite, you must make sure that you have the corresponding DBI driver installed.</p>
<p>Examples:</p>
<p><b>$ analizo metrics-history -f db -o history.db</b></p>
<p>Writes the output to a SQLite database called <i>history.db</i>.</p>
<p><b>$ analizo metrics-history -f db -o 'dbi:Pg:dbname=pgdb'</b></p>
<p>Writes the data to a PostgreSQL database called <i>pgdb</i>. This requires the <i>DBI::Pg</i> Perl module.</p>
<p>analizo was not tested with MySQL yet.</p> <h2>SEE ALSO</h2>
<p><b>analizo-metrics(1)</b></p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>See <b>analizo(1)</b>.</p>
