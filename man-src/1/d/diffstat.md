---

title: "diffstat(1)"
name: "diffstat"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diffstat/"
description: "diffstat – make histogram from diff-output"
---

<p><b>diffstat</b> - make histogram from diff-output</p> <h2>SYNOPSIS</h2>
<pre><code>diffstat [options] [file-specifications]</code></pre><h2>DESCRIPTION</h2>
<p>This program reads the output of <b>diff</b> and displays a histogram of the insertions, deletions, and modifications per-file. <b>Diffstat</b> is a program that is useful for reviewing large, complex patch files. It reads from one or more input files which contain output from <b>diff</b>, producing a histogram of the total lines changed for each file referenced.</p>
<p>If the input filename ends with “.bz2”, “.gz”, “.lzma”, “.xz”, “.zst”, “.z” or “.Z”, <b>diffstat</b> will read the uncompressed data via a pipe from the corresponding program. It also can infer the compression type from files piped via the standard input.</p>
<p><b>Diffstat</b> recognizes the most popular types of output from <b>diff</b>:</p> <dl> 
<dt>unified</dt> 
<dd>preferred by the <b>patch</b> utility.</dd> 
<dt>context</dt> 
<dd>best for readability, but not very compact.</dd> 
<dt>default</dt> 
<dd>not good for much, but simple to generate.</dd>
</dl> <p><b>Diffstat</b> detects the lines that are output by <b>diff</b> to tell which files are compared, and then counts the markers in the first column that denote the type of change (insertion, deletion or modification). These are shown in the histogram as &quot;+&quot;, &quot;-&quot; and &quot;!&quot; characters.</p>
<p>If no filename is given on the command line, <b>diffstat</b> reads the differences from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>ignore lines matching &quot;Binary files XXX and YYY differ&quot; in the <b>diff</b></dd> 
<dt><b>-c</b></dt> 
<dd>prefix each line of output with &quot;#&quot;, making it a comment-line for shell scripts.</dd> 
<dt><b>-C</b></dt> 
<dd>add SGR color escape sequences to highlight the histogram.</dd> 
<dt><b>-D</b><i> destination</i></dt> 
<dd>specify a directory containing files which can be referred to as the result of applying the differences. <b>diffstat</b> will count the lines in the corresponding files (after adjusting the names by the <b>-p</b> option) to obtain the total number of lines in each file.</dd>
<dd>The remainder, after subtracting modified and deleted lines, is shown as &quot;unchanged lines&quot;.</dd></dl>
<dl> 
<dt><b>-d</b></dt> 
<dd>The debug prints a lot of information. It is normally compiled-in, but can be suppressed.</dd> 
<dt><b>-e</b><i> file</i></dt> 
<dd>redirect standard error to <i>file</i>.</dd> 
<dt><b>-E</b></dt> 
<dd>strip out ANSI escape sequences on each line before parsing the differences. This allows <b>diffstat</b> to be used with <b>colordiff</b>.</dd> 
<dt><b>-f</b><i> format</i></dt> 
<dd>specify the format of the histogram.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>for concise, which shows only the value and a single histogram code for each of insert (+), delete (-) or modify (!)</dd> 
<dt>1</dt> 
<dd>for normal output,</dd> 
<dt>2</dt> 
<dd>to fill in the histogram with dots,</dd> 
<dt>4</dt> 
<dd>to print each value with the histogram.</dd>
<dd>Any nonzero value gives a histogram. The dots and individual values can be combined, e.g., <b>-f6</b> gives both.</dd></dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>prints the usage message and exits.</dd> 
<dt><b>-k</b></dt> 
<dd>suppress the merging of filenames in the report.</dd> 
<dt><b>-K</b></dt> 
<dd>attempt to improve the annotation of &quot;only&quot; files by looking for a match in the resulting set of files and inferring whether the file was added or removed.</dd>
<dd>This does not currently work in combination with <b>-R</b> because <b>diffstat</b> maintains only the resulting set of files.</dd></dl>
<dl> 
<dt><b>-l</b></dt> 
<dd>lists only the filenames. No histogram is generated.</dd> 
<dt><b>-m</b></dt> 
<dd>merge insert/delete counts from each &quot;chunk&quot; of the patch file to approximate a count of the modified lines.</dd> 
<dt><b>-n</b><i> number</i></dt> 
<dd>specify the minimum width used for filenames. If you do not specify this, <b>diffstat</b> uses the length of the longest filename, after stripping common prefixes.</dd> 
<dt><b>-N</b><i> number</i></dt> 
<dd>specify the maximum width used for filenames. Names longer than this limit are truncated on the left. If you do not specify this, <b>diffstat</b> next checks the <b>-n</b> option.</dd> 
<dt><b>-o</b><i> file</i></dt> 
<dd>redirect standard output to <i>file</i>.</dd> 
<dt><b>-p</b><i> number</i></dt> 
<dd>override the logic that strips common pathnames, simulating the <b>patch</b> &quot;-p&quot; option.</dd>
<dd>If you do not give a <b>-p</b> option, <b>diffstat</b> examines the differences and strips the common prefix from the pathnames. This is not what <b>patch</b> does.</dd></dl>
<dl> 
<dt><b>-q</b></dt> 
<dd>suppress the &quot;0 files changed&quot; message for empty diffs.</dd> 
<dt><b>-r code</b></dt> 
<dd>provides optional rounding of the data shown in histogram, rather than truncating with error adjustments.</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>is the default. No rounding is performed, but accumulated errors are added to following columns.</dd> 
<dt>1</dt> 
<dd>rounds the data</dd> 
<dt>2</dt> 
<dd>rounds the data and adjusts the histogram to ensure that it displays something if there are any differences even if those would normally be rounded to zero.</dd>
</dl> <dl> 
<dt><b>-R</b></dt> 
<dd>Assume patch was created with old and new files swapped.</dd> 
<dt><b>-s</b></dt> 
<dd>show only the summary line, e.g., number of insertions and deletions.</dd> 
<dt><b>-S</b><i> source</i></dt> 
<dd>this is like the <b>-D</b> option, but specifies a location where the original files (before applying differences) can be found.</dd> 
<dt><b>-t</b></dt> 
<dd>overrides the histogram, generates output of comma separated values for the number of changed lines found in the differences for each file: inserted, deleted and modified.</dd>
<dd>If <b>-S</b> or <b>-D</b> options are given, the number of unchanged lines precedes the number of changes.</dd></dl>
<dl> 
<dt><b>-T</b></dt> 
<dd>prints the numbers that the <b>-t</b> option would show, between the pathname and histogram.</dd>
<dd>The width of the number of changes is determined by the largest value (but at least 3). The width given in the <b>-w</b> option is separate from the width of these numbers.</dd></dl>
<dl> 
<dt><b>-u</b></dt> 
<dd>suppress the sorting of filenames in the report.</dd> 
<dt><b>-v</b></dt> 
<dd>show progress, e.g., if the output is redirected to a file, write progress messages to the standard error.</dd> 
<dt><b>-V</b></dt> 
<dd>prints the current version number and exits.</dd> 
<dt><b>-w</b><i> number</i></dt> 
<dd>specify the maximum width of the histogram. The histogram will never be shorter than 10 columns, just in case the filenames get too large.</dd>
<dd>The default is 80 columns, unless the output is to a terminal. In that case, the default width is the terminal's width.</dd></dl> <h2>ENVIRONMENT</h2>
<p><b>Diffstat</b> runs in a POSIX environment.</p>
<p>You can override the compiled-in paths of programs used for decompressing input files by setting environment variables corresponding to their name:</p>
 <pre>DIFFSTAT_BZCAT_PATH
DIFFSTAT_BZIP2_PATH
DIFFSTAT_COMPRESS_PATH
DIFFSTAT_GZIP_PATH
DIFFSTAT_LZCAT_PATH
DIFFSTAT_PCAT_PATH
DIFFSTAT_UNCOMPRESS_PATH
DIFFSTAT_XZ_PATH
DIFFSTAT_ZCAT_PATH
DIFFSTAT_ZSTD_PATH</pre> <p>However, <b>diffstat</b> assumes that the resulting program uses the same command-line options, e.g., &quot;-c&quot; to decompress to the standard output.</p> <h2>FILES</h2>
<p><b>Diffstat</b> is a single binary module, which uses no auxiliary files.</p> <h2>BUGS</h2>
<p><b>Diffstat</b> makes a lot of assumptions about the format of <b>diff</b>'s output.</p>
<p>There is no way to obtain a filename from the standard <b>diff</b> between two files with no options. Context diffs work, as well as unified diffs.</p>
<p>There's no easy way to determine the degree of overlap between the &quot;before&quot; and &quot;after&quot; displays of modified lines. <b>diffstat</b> simply counts the number of inserted and deleted lines to approximate modified lines for the <b>-m</b> option.</p> <h2>AUTHORS</h2>
<p>Thomas Dickey &lt;dickey@invisible-island.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1).</p>
