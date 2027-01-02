---
title: "cback3-amazons3-sync(1)"
name: "cback3-amazons3-sync"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cback3-amazons3-sync/"
description: "cback3-amazons3-sync – Synchronize a local directory with an Amazon S3 bucket"
---

<p>cback3-amazons3-sync – Synchronize a local directory with an Amazon S3 bucket</p> <h2>SYNOPSIS</h2>
<pre><code>cback3-amazons3-sync [switches] sourceDir s3BucketUrl</code></pre><h2>DESCRIPTION</h2>
<p>This is the Cedar Backup 3 Amazon S3 sync tool. It synchronizes a local directory to an Amazon S3 cloud storage bucket. After the sync is complete, a validation step is taken. An error is reported if the contents of the bucket do not match the source directory, or if the indicated size for any file differs.</p>
<p>Generally, one can run the cback3-amazons3-sync command with no special switches. This will start it using the default Cedar Backup log file, etc. You only need to use the switches if you need to change the default behavior.</p> <h2>MIGRATING FROM VERSION 2 TO VERSION 3</h2>
<p>The main difference between Cedar Backup version 2 and Cedar Backup version 3 is the targeted Python interpreter. For most users, migration should be straightforward. See the discussion found at cback3(1) or reference the Cedar Backup user guide.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>sourceDir</b></dt> 
<dd>The source directory on a local disk.</dd> 
<dt><b>s3BucketUrl</b></dt> 
<dd>The URL specifying the location of the Amazon S3 cloud storage bucket to synchronize with, like <i>s3://example.com-backup/subdir</i>.</dd>
</dl> <h2>SWITCHES</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage/help listing.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-b</b>, <b>--verbose</b></dt> 
<dd>Print verbose output to the screen as well writing to the logfile. When this option is enabled, most information that would normally be written to the logfile will also be written to the screen.</dd> 
<dt><b>-l</b>, <b>--logfile</b></dt> 
<dd>Specify the path to an alternate logfile. The default logfile file is <i>/var/log/cback3.log</i>.</dd> 
<dt><b>-o</b>, <b>--owner</b></dt> 
<dd>Specify the ownership of the logfile, in the form user:group. The default ownership is <i>root:adm</i>, to match the Debian standard for most logfiles. This value will only be used when creating a new logfile. If the logfile already exists when the cback3 script is executed, it will retain its existing ownership and mode. Only user and group names may be used, not numeric uid and gid values.</dd> 
<dt><b>-m</b>, <b>--mode</b></dt> 
<dd>Specify the permissions for the logfile, using the numeric mode as in <a href="/docs/linux/man/1-chmod/">chmod</a>(1). The default mode is <i>640</i> (-rw-r-----). This value will only be used when creating a new logfile. If the logfile already exists when the cback3 script is executed, it will retain its existing ownership and mode.</dd> 
<dt><b>-O</b>, <b>--output</b></dt> 
<dd>Record some sub-command output to the logfile. When this option is enabled, all output from system commands will be logged. This might be useful for debugging or just for reference.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Write debugging information to the logfile. This option produces a high volume of output, and would generally only be needed when debugging a problem. This option implies the --output option, as well.</dd> 
<dt><b>-s</b>, <b>--stack</b></dt> 
<dd>Dump a Python stack trace instead of swallowing exceptions. This forces Cedar Backup to dump the entire Python stack trace associated with an error, rather than just propagating last message it received back up to the user interface. Under some circumstances, this is useful information to include along with a bug report.</dd> 
<dt><b>-D</b>, <b>--diagnostics</b></dt> 
<dd>Display runtime diagnostic information and then exit. This diagnostic information is often useful when filing a bug report.</dd> 
<dt><b>-v</b>, <b>--verifyOnly</b></dt> 
<dd>Only verify the S3 bucket contents against the directory on disk. Do not make any changes to the S3 bucket or transfer any files. This is intended as a quick check to see whether the sync is up-to-date. Although no files are transferred, the tool will still execute the source filename encoding check.</dd> 
<dt><b>-u</b>, <b>--uploadOnly</b></dt> 
<dd>Implement a partial or &quot;upload only&quot; sync, instead of a full synchronization. Normally, synchronization would remove files that exist in S3 but do not exist in the directory on disk. With this flag, new files are uploaded, but no files are removed in S3.</dd> 
<dt><b>-w</b>, <b>--ignoreWarnings</b></dt> 
<dd>The AWS CLI S3 sync process is very picky about filename encoding. Files that the Linux filesystem handles with no problems can cause problems in S3 if the filename cannot be encoded properly in your configured locale. As of this writing, filenames like this will cause the sync process to abort without transferring all files as expected. To avoid confusion, the tool tries to guess which files in the source directory will cause problems, and refuses to execute the AWS CLI S3 sync if any problematic files exist. If you'd rather proceed anyway, use this flag.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>This command returns 0 (zero) upon normal completion, and several other error codes related to particular errors.</p>
<dl> 
<dt><b>1</b></dt> 
<dd>The Python interpreter version is not supported.</dd> 
<dt><b>2</b></dt> 
<dd>Error processing command-line arguments.</dd> 
<dt><b>3</b></dt> 
<dd>Error configuring logging.</dd> 
<dt><b>5</b></dt> 
<dd>Backup was interrupted with a CTRL-C or similar.</dd> 
<dt><b>6</b></dt> 
<dd>Other error during processing.</dd>
</dl> <h2>NOTES</h2>
<p>This tool is a wrapper over the Amazon AWS CLI interface found in the aws(1) command. Specifically, cback3-amazons3-sync invokes &quot;aws s3 sync&quot; followed by &quot;aws s3api list-objects&quot;.</p>
<p>Cedar Backup itself is designed to run as root. However, cback3-amazons3-sync can be run safely as any user that is configured to use the Amazon AWS CLI interface. The aws(1) command will be executed by the same user which is executing cback3-amazons3-sync.</p>
<p>You must configure the AWS CLI interface to have a valid connection to Amazon S3 infrastructure before using cback3-amazons3-sync. For more information about how to accomplish this, see the Cedar Backup user guide.</p> <h2>SEE ALSO</h2>
<p>cback3(1)</p> <h2>FILES</h2>
<dl> 
<dt><i>/var/log/cback3.log</i> - Default log file</dt> 

</dl> <h2>URLS</h2>
<dl> 
<dt>The project homepage is: <i>https://github.com/pronovic/cedar-backup3</i></dt> 

</dl> <h2>BUGS</h2>
<p>If you find a bug, please report it.</p>
<p>If possible, give me the output from --diagnostics, all of the error messages that the script printed into its log, and also any stack-traces (exceptions) that Python printed. It would be even better if you could tell me how to reproduce the problem, for instance by sending me your configuration file.</p>
<p>Report bugs to &lt;support@cedar-solutions.com&gt; or via GitHub issues tracker.</p> <h2>AUTHOR</h2>
<p>Written and maintained by Kenneth J. Pronovici &lt;pronovic@ieee.org&gt; with contributions from others.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004-2020 Kenneth J. Pronovici.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
