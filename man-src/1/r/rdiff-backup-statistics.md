---

title: "rdiff-backup-statistics(1)"
name: "rdiff-backup-statistics"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdiff-backup-statistics/"
description: "rdiff-backup-statistics – summarize rdiff-backup statistics files"
---

<p>rdiff-backup-statistics – summarize rdiff-backup statistics files</p> <h2>SYNOPSIS</h2>
<pre><code>rdiff-backup-statistics [--begin-time time]
    [--end-time time] [--minimum-ratio ratio]
    [--null-separator] [--quiet] [-h|--help]
    [-V|--version] repository</code></pre><h2>DESCRIPTION</h2>
<p><b>rdiff-backup-statistics</b> reads the matching statistics files in a backup repository made by <b>rdiff-backup</b> and prints some summary statistics to the screen. It does not alter the repository in any way.</p>
<p>The required argument is the pathname of the root of an rdiff-backup repository. For instance, if you ran 'rdiff-backup in out', you could later run 'rdiff-backup-statistics out'.</p>
<p>The output has two parts. The first is simply an average of the all matching session_statistics files. The meaning of these fields is explained in the FAQ included in the package, and also at <i></i> &lt;https://rdiff-backup.net/FAQ.html#what_do_the_various_fields_mean_in_the_session_statistics_and_directory_statistics_files&gt;</p>
<p>The second section lists some particularly significant files (including directories). These files are either contain a lot of data, take up increment space, or contain a lot of changed files. All the files that are above the minimum ratio (default 5%) will be listed.</p>
<p>If a file or directory is listed, its contributions are subtracted from its parent. That is why the percentage listed after a directory can be larger than the percentage of its parent. Without this, the root directory would always be the largest, and the output would be boring.</p> <h2>OPTIONS</h2>
<p>--begin-time <i>time</i></p>
<p>Do not read statistics files older than <i>time</i>. By default, all statistics files will be read. <i>time</i> should be in the same format taken by <b>--restore-as-of</b>. (See <b>TIME FORMATS</b> in the rdiff-backup man page for details.)</p>
<p>--end-time <i>time</i></p>
<p>Like <b>--begin-time</b> but exclude statistics files later than <i>time</i>.</p>
<p>-h, --help</p>
<p>Output a short usage description and exit.</p>
<p>--minimum-ratio <i>ratio</i></p>
<p>Print all directories contributing more than the given ratio to the total. The default value is .05, or 5 percent.</p>
<p>--null-separator</p>
<p>Specify that the lines of the file_statistics file are separated by nulls ('\0'). The default is to assume that newlines separate. Use this switch if rdiff-backup was run with the <b>--null-separator</b> when making the given repository.</p>
<p>--quiet</p>
<p>Suppress printing of the ‘Processing statistics from session...’ output lines.</p>
<p>-V, --version</p>
<p>Output full path to command and version then exit.</p> <h2>BUGS</h2>
<p>When aggregating multiple statistics files, some directories above (but close to) the minimum ratio may not be displayed. For this reason, you may want to set the minimum-ratio lower than need.</p> <h2>AUTHOR</h2>
<p>Ben Escoto <i></i> &lt;ben@emerose.org&gt;, based on original script by Dean Gaudet.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rdiff-backup/">rdiff-backup</a></b>(1), <b><a href="/docs/linux/man/1-python/">python</a></b>(1). The rdiff-backup web page is at <i></i> &lt;https://rdiff-backup.net/&gt;</p>
