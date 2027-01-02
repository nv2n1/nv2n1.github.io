---
title: "s3ql_verify(1)"
name: "s3ql_verify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3ql_verify/"
description: "s3ql_verify – Verify data in an S3QL file system"
---

<p>s3ql_verify – Verify data in an S3QL file system</p> <h2>SYNOPSIS</h2>
<pre><code>s3ql_verify [options] &lt;storage url&gt;</code></pre><h2>DESCRIPTION</h2>
<p>S3QL is a file system for online data storage. Before using S3QL, make sure to consult the full documentation (rather than just the man pages which only briefly document the available userspace commands).</p>
<p>The <b>s3ql_verify</b> command verifies all data in the file system. In contrast to <b>fsck.s3ql</b>, <b>s3ql_verify</b> does not trust the object listing returned by the backend, but actually attempts to retrieve every object. It therefore takes a lot longer.</p>
<p>The format of <b>&lt;storage url&gt;</b> depends on the backend that is used. The S3QL User's Guide should be consulted for a description of the available backends.</p> <h2>OPTIONS</h2>
<p>The <b>s3ql_verify</b> command accepts the following options.</p> <dl> 
<dt><b>--log</b><i> &lt;target&gt;</i></dt> 
<dd>Destination for log messages. Specify <b>none</b> for standard output or <b>syslog</b> for the system logging daemon. Anything else will be interpreted as a file name. Log files will be rotated when they reach 1 MiB, and at most 5 old log files will be kept. Default: <b>None</b></dd> 
<dt><b>--debug-modules</b><i> &lt;modules&gt;</i></dt> 
<dd>Activate debugging output from specified modules (use commas to separate multiple modules, 'all' for everything). Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--debug</b></dt> 
<dd>Activate debugging output from all S3QL modules. Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--quiet</b></dt> 
<dd>be really quiet</dd> 
<dt><b>--version</b></dt> 
<dd>just print program version and exit</dd> 
<dt><b>--cachedir</b><i> &lt;path&gt;</i></dt> 
<dd>Store cached data in this directory (default: <b>~/.s3ql)</b></dd> 
<dt><b>--backend-options</b><i> &lt;options&gt;</i></dt> 
<dd>Backend specific options (separate by commas). See backend documentation for available options.</dd> 
<dt><b>--authfile</b><i> &lt;path&gt;</i></dt> 
<dd>Read authentication credentials from this file (default: <b>~/.s3ql/authinfo2)</b></dd> 
<dt><b>--missing-file</b><i> &lt;name&gt;</i></dt> 
<dd>File to store keys of missing objects.</dd> 
<dt><b>--corrupted-file</b><i> &lt;name&gt;</i></dt> 
<dd>File to store keys of corrupted objects.</dd> 
<dt><b>--data</b></dt> 
<dd>Read every object completely, instead of checking just the metadata.</dd> 
<dt><b>--parallel</b><i> PARALLEL</i></dt> 
<dd>Number of connections to use in parallel.</dd> 
<dt><b>--start-with</b><i> &lt;n&gt;</i></dt> 
<dd>Skip over first &lt;n&gt; objects and with verifying object &lt;n&gt;+1.</dd>
</dl>
<h2>EXIT CODES</h2>
<p><b>s3ql_verify</b> may terminate with the following exit codes:</p> <dl> 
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
<dt><b>45</b></dt> 
<dd>Unable to access cache directory.</dd> 
<dt><b>46</b></dt> 
<dd>The file system data was verified, and some objects were found to be missing or corrupted.</dd>
</dl><h2>SEE ALSO</h2>
<p>The S3QL homepage is at <i>https://github.com/s3ql/s3ql/</i>.</p>
<p>The full S3QL documentation should also be installed somewhere on your system, common locations are <b>/usr/share/doc/s3ql</b> or <b>/usr/local/doc/s3ql</b>.</p> <h2>COPYRIGHT</h2>
<p>© 2008 Nikolaus Rath &lt;Nikolaus@rath.org&gt;</p>
