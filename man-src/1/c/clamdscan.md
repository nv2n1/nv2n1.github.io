---

title: "clamdscan(1)"
name: "clamdscan"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clamdscan/"
description: "clamdscan – scan files and directories for viruses using Clam AntiVirus Daemon"
---

<p> clamdscan &#8211; scan files and directories for viruses using Clam AntiVirus Daemon</p>
<h2>SYNOPSIS</h2>
<p> clamdscan [options] [file/directory]</p>
<h2>DESCRIPTION</h2>
<p> clamdscan is a clamd client which may be used as a clamscan replacement. It accepts all the options implemented in clamscan but most of them will be ignored because its scanning abilities only depend on clamd.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h, --help</code></dt>
<dd> Display help information and exit.</dd>
<dt><code>-V, --version</code></dt>
<dd> Print version number and exit.</dd>
<dt><code>-v, --verbose</code></dt>
<dd> Be verbose.</dd>
<dt><code>--quiet</code></dt>
<dd> Be quiet &#8211; only output error messages.</dd>
<dt><code>--stdout</code></dt>
<dd> Write all messages (except for libclamav output) to the standard output (stdout).</dd>
<dt><code>--config-file=FILE</code></dt>
<dd> Read clamd settings from FILE.</dd>
<dt><code>-l FILE, --log=FILE</code></dt>
<dd> Save the scan report to FILE.</dd>
<dt><code>-f FILE, --file-list=FILE</code></dt>
<dd> Scan files listed line by line in FILE.</dd>
<dt><code>-m, --multiscan</code></dt>
<dd> In the multiscan mode clamd will attempt to scan the directory contents in parallel using available threads. This option is especially useful on multiprocessor and multi-core systems. If you pass more than one file or directory in the command line, they are put in a queue and sent to clamd individually. This means, that single files are always scanned by a single thread. Similarly, clamdscan will wait for clamd to finish a directory scan (performed in multiscan mode) before sending request to scan another directory. This option can be combined with &#8211;fdpass (see below).</dd>
<dt><code>-z, --allmatch</code></dt>
<dd> After a match, continue scanning within the file for additional matches.</dd>
<dt><code>--remove</code></dt>
<dd> Remove infected files. <code>Be careful.</code></dd>
<dt><code>--move=DIRECTORY</code></dt>
<dd> Move infected files into DIRECTORY.</dd>
<dt><code>--no-summary</code></dt>
<dd> Do not display summary at the end of scanning.</dd>
<dt><code>--reload</code></dt>
<dd> Request clamd to reload virus database.</dd>
<dt><code>--fdpass</code></dt>
<dd> Pass the file descriptor permissions to clamd. This is useful if clamd is running as a different user as it is faster than streaming the file to clamd. Only available if connected to clamd via local(unix) socket.</dd>
<dt><code>--stream</code></dt>
<dd> Forces file streaming to clamd. This is generally not needed as clamdscan detects automatically if streaming is required. This option only exists for debugging and testing purposes, in all other cases &#8211;fdpass is preferred.</dd></dl>
<h2>EXAMPLES</h2>
<dl>
<dt>(0) To scan a one file:</dt>
<dd>
<p> <code>clamdscan file</code></p>
</dd><dt>(1) To scan a current working directory:</dt>
<dd>
<p> <code>clamdscan</code></p>
</dd><dt>(2) To scan all files in /home:</dt>
<dd>
<p> <code>clamdscan /home</code></p>
</dd><dt>(3) To scan a file when clamd is running as a different user:</dt>
<dd>
<p> <code>clamdscan --fdpass ~/downloads</code></p>
</dd><dt>(4) To scan from standard input:</dt>
<dd>
<p> <code>clamdscan -- &lt; file_to_scan</code> </p>
<p> <code>cat file_to_scan | clamdscan --</code></dd></dl>
<h2>RETURN CODES</h2>
<p> 0 : No virus found.</p>
<dl>
<dt>1 : Virus(es) found.</dt>
<dt>2 : An error occured.</dt>
</dl>
<h2>CREDITS</h2>
<p> Please check the full documentation for credits.</p>
<h2>AUTHOR</h2>
<p> Tomasz Kojm &lt;tkojm [at] clamav.net&gt;</p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/8-clamd/">clamd</a>(8), <a href="/docs/linux/man/5-clamd-conf/">clamd.conf</a>(5), <a href="/docs/linux/man/1-clamscan/">clamscan</a>(1) </p>
