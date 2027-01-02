---
title: "fsck.s3ql(1)"
name: "fsck-s3ql"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsck-s3ql/"
description: "fsck.s3ql – Check an S3QL file system for errors"
---

<p>fsck.s3ql – Check an S3QL file system for errors</p> <h2>SYNOPSIS</h2>
<pre><code>fsck.s3ql [options] &lt;storage url&gt;</code></pre><h2>DESCRIPTION</h2>
<p>S3QL is a file system for online data storage. Before using S3QL, make sure to consult the full documentation (rather than just the man pages which only briefly document the available userspace commands).</p>
<p>The <b>fsck.s3ql</b> command checks the file system in the location specified by <i>storage url</i> for errors and attempts to repair any problems. The format of the storage url depends on the backend that is used. The S3QL User's Guide should be consulted for a description of the available backends.</p> <h2>OPTIONS</h2>
<p>The <b>fsck.s3ql</b> command accepts the following options.</p> <dl> 
<dt><b>--log</b><i> &lt;target&gt;</i></dt> 
<dd>Destination for log messages. Specify <b>none</b> for standard output or <b>syslog</b> for the system logging daemon. Anything else will be interpreted as a file name. Log files will be rotated when they reach 1 MiB, and at most 5 old log files will be kept. Default: <b>~/.s3ql/fsck.log</b></dd> 
<dt><b>--cachedir</b><i> &lt;path&gt;</i></dt> 
<dd>Store cached data in this directory (default: <b>~/.s3ql)</b></dd> 
<dt><b>--debug-modules</b><i> &lt;modules&gt;</i></dt> 
<dd>Activate debugging output from specified modules (use commas to separate multiple modules, 'all' for everything). Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--debug</b></dt> 
<dd>Activate debugging output from all S3QL modules. Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--quiet</b></dt> 
<dd>be really quiet</dd> 
<dt><b>--backend-options</b><i> &lt;options&gt;</i></dt> 
<dd>Backend specific options (separate by commas). See backend documentation for available options.</dd> 
<dt><b>--version</b></dt> 
<dd>just print program version and exit</dd> 
<dt><b>--authfile</b><i> &lt;path&gt;</i></dt> 
<dd>Read authentication credentials from this file (default: <b>~/.s3ql/authinfo2)</b></dd> 
<dt><b>--compress</b><i> &lt;algorithm-lvl&gt;</i></dt> 
<dd>Compression algorithm and compression level to use when storing new data. <i>algorithm</i> may be any of <b>lzma</b>, <b>bzip2</b>, <b>zlib</b>, or none. <i>lvl</i> may be any integer from 0 (fastest) to 9 (slowest). Default: <b>lzma-6</b></dd> 
<dt><b>--keep-cache</b></dt> 
<dd>Do not purge locally cached files on exit.</dd> 
<dt><b>--batch</b></dt> 
<dd>If user input is required, exit without prompting.</dd> 
<dt><b>--force</b></dt> 
<dd>Force checking even if file system is marked clean.</dd> 
<dt><b>--force-remote</b></dt> 
<dd>Force use of remote metadata even when this would likely result in data loss.</dd>
</dl>
<h2>EXIT CODES</h2>
<p>If <b>fsck.s3ql</b> found any file system errors (no matter if they were corrected or not), the exit code will be 128 plus one of the codes listed below. If no errors were found, the following exit codes are used as-is:</p> <dl> 
<dt><b>0</b></dt> 
<dd>Everything went well.</dd> 
<dt><b>1</b></dt> 
<dd>An unexpected error occurred. This may indicate a bug in the program.</dd> 
<dt><b>2</b></dt> 
<dd>Invalid command line argument or configuration file key.</dd>
</dl><dl> 
<dt><b>3</b></dt> 
<dd>Invalid backend option.</dd> 
<dt><b>10</b></dt> 
<dd>Could not open log file for writing.</dd> 
<dt><b>11</b></dt> 
<dd>No such backend.</dd> 
<dt><b>12</b></dt> 
<dd>Authentication file has insecure permissions.</dd> 
<dt><b>13</b></dt> 
<dd>Unable to parse proxy settings.</dd> 
<dt><b>14</b></dt> 
<dd>Invalid credentials (Authentication failed).</dd> 
<dt><b>15</b></dt> 
<dd>No permission to access backend (Authorization denied).</dd> 
<dt><b>16</b></dt> 
<dd>Invalid storage URL, specified location does not exist in backend.</dd> 
<dt><b>17</b></dt> 
<dd>Wrong file system passphrase.</dd> 
<dt><b>18</b></dt> 
<dd>No S3QL file system found at given storage URL.</dd> 
<dt><b>19</b></dt> 
<dd>Unable to connect to backend, can't resolve hostname.</dd> 
<dt><b>32</b></dt> 
<dd>Unsupported file system revision (too old).</dd> 
<dt><b>33</b></dt> 
<dd>Unsupported file system revision (too new).</dd> 
<dt><b>40</b></dt> 
<dd>Cannot check mounted file system.</dd> 
<dt><b>41</b></dt> 
<dd>User input required, but running in batch mode.</dd> 
<dt><b>42</b></dt> 
<dd>File system check aborted by user.</dd> 
<dt><b>43</b></dt> 
<dd>Local metadata is corrupted.</dd> 
<dt><b>44</b></dt> 
<dd>Uncorrectable errors found.</dd> 
<dt><b>45</b></dt> 
<dd>Unable to access cache directory.</dd> 
<dt><b>128</b></dt> 
<dd>This error code will be <i>added</i> to one of the codes above if any file system errors have been found (no matter if they were corrected or not).</dd>
</dl><h2>SEE ALSO</h2>
<p>The S3QL homepage is at <i>https://github.com/s3ql/s3ql/</i>.</p>
<p>The full S3QL documentation should also be installed somewhere on your system, common locations are <b>/usr/share/doc/s3ql</b> or <b>/usr/local/doc/s3ql</b>.</p> <h2>COPYRIGHT</h2>
<p>© 2008 Nikolaus Rath &lt;Nikolaus@rath.org&gt;</p>
