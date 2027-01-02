---
title: "s3qladm(1)"
name: "s3qladm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3qladm/"
description: "s3qladm – Manage S3QL file systems"
---

<p>s3qladm – Manage S3QL file systems</p> <h2>SYNOPSIS</h2>
<pre><code>s3qladm [options] &lt;action&gt; &lt;storage url&gt;</code></pre><p>where action may be either of passphrase, restore-metadata, clear, recover-key or upgrade.</p><h2>DESCRIPTION</h2>
<p>S3QL is a file system for online data storage. Before using S3QL, make sure to consult the full documentation (rather than just the man pages which only briefly document the available userspace commands).</p>
<p>The <b>s3qladm</b> command performs various operations on <i>unmounted</i> S3QL file systems. The file system <i>must not be mounted</i> when using <b>s3qladm</b> or things will go wrong badly.</p>
<p>The storage url depends on the backend that is used. The S3QL User's Guide should be consulted for a description of the available backends.</p> <h2>OPTIONS</h2>
<p>The <b>s3qladm</b> command accepts the following options.</p> <dl> 
<dt><b>--authfile</b><i> &lt;path&gt;</i></dt> 
<dd>Read authentication credentials from this file (default: <b>~/.s3ql/authinfo2)</b></dd> 
<dt><b>--debug-modules</b><i> &lt;modules&gt;</i></dt> 
<dd>Activate debugging output from specified modules (use commas to separate multiple modules, 'all' for everything). Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--debug</b></dt> 
<dd>Activate debugging output from all S3QL modules. Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--quiet</b></dt> 
<dd>be really quiet</dd> 
<dt><b>--log</b><i> &lt;target&gt;</i></dt> 
<dd>Destination for log messages. Specify <b>none</b> for standard output or <b>syslog</b> for the system logging daemon. Anything else will be interpreted as a file name. Log files will be rotated when they reach 1 MiB, and at most 5 old log files will be kept. Default: <b>None</b></dd> 
<dt><b>--backend-options</b><i> &lt;options&gt;</i></dt> 
<dd>Backend specific options (separate by commas). See backend documentation for available options.</dd> 
<dt><b>--cachedir</b><i> &lt;path&gt;</i></dt> 
<dd>Store cached data in this directory (default: <b>~/.s3ql)</b></dd> 
<dt><b>--version</b></dt> 
<dd>just print program version and exit</dd>
</dl>
<p>Hint: run <b>s3qladm &lt;action&gt; --help</b> to get help on the additional arguments that the different actions take.</p> <h2>ACTIONS</h2>
<p>The following actions may be specified. Please consult the S3QL User's Guide for more detailed information.</p> <dl> 
<dt><b>passphrase</b></dt> 
<dd>Changes the encryption passphrase of the file system.</dd> 
<dt><b>restore-metadata</b></dt> 
<dd>Interactively restore backups of the file system metadata.</dd> 
<dt><b>clear</b></dt> 
<dd>Delete the file system with all the stored data.</dd> 
<dt><b>recover-key</b></dt> 
<dd>Recover master encryption key from external backup.</dd> 
<dt><b>upgrade</b></dt> 
<dd>Upgrade the file system to the newest revision.</dd>
</dl><h2>EXIT CODES</h2>
<p><b>s3qladm</b> may terminate with the following exit codes:</p> <dl> 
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
<dt><b>45</b></dt> 
<dd>Unable to access cache directory.</dd>
</dl><h2>SEE ALSO</h2>
<p>The S3QL homepage is at <i>https://github.com/s3ql/s3ql/</i>.</p>
<p>The full S3QL documentation should also be installed somewhere on your system, common locations are <b>/usr/share/doc/s3ql</b> or <b>/usr/local/doc/s3ql</b>.</p> <h2>COPYRIGHT</h2>
<p>© 2008 Nikolaus Rath &lt;Nikolaus@rath.org&gt;</p>
