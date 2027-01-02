---
title: "cback3-span(1)"
name: "cback3-span"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cback3-span/"
description: "cback3-span – Span staged data among multiple discs"
---

<p>cback3-span – Span staged data among multiple discs</p> <h2>SYNOPSIS</h2>
<pre><code>cback3-span [switches]</code></pre><h2>DESCRIPTION</h2>
<p>This is the Cedar Backup 3 span tool. It is intended for use by people who back up more data than can fit on a single disc. It allows a user to split (span) staged data between more than one disc. It can't be a Cedar Backup extension in the usual sense because it requires user input when switching media.</p>
<p>Generally, one can run the cback3-span command with no arguments. This will start it using the default configuration file, the default log file, etc. You only need to use the switches if you need to change the default behavior.</p>
<p>This command takes most of its configuration from the Cedar Backup configuration file, specifically the store section. Then, more information is gathered from the user interactively while the command is running.</p> <h2>MIGRATING FROM VERSION 2 TO VERSION 3</h2>
<p>The main difference between Cedar Backup version 2 and Cedar Backup version 3 is the targeted Python interpreter. For most users, migration should be straightforward. See the discussion found at cback3(1) or reference the Cedar Backup user guide.</p> <h2>SWITCHES</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage/help listing.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-b</b>, <b>--verbose</b></dt> 
<dd>Print verbose output to the screen as well writing to the logfile. When this option is enabled, most information that would normally be written to the logfile will also be written to the screen.</dd> 
<dt><b>-c</b>, <b>--config</b></dt> 
<dd>Specify the path to an alternate configuration file. The default configuration file is <i>/etc/cback3.conf</i>.</dd> 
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
</dl> <h2>RETURN VALUES</h2>
<p>This command returns 0 (zero) upon normal completion, and six other error codes related to particular errors.</p>
<dl> 
<dt><b>1</b></dt> 
<dd>The Python interpreter version is not supported.</dd> 
<dt><b>2</b></dt> 
<dd>Error processing command-line arguments.</dd> 
<dt><b>3</b></dt> 
<dd>Error configuring logging.</dd> 
<dt><b>4</b></dt> 
<dd>Error parsing indicated configuration file.</dd> 
<dt><b>5</b></dt> 
<dd>Backup was interrupted with a CTRL-C or similar.</dd> 
<dt><b>6</b></dt> 
<dd>Other error during processing.</dd>
</dl> <h2>NOTES</h2>
<p>Cedar Backup itself is designed to run as root, since otherwise it's difficult to back up system directories or write the CD or DVD device. However, cback3-span can be run safely as any user that has read access to the Cedar Backup staging directories and write access to the CD or DVD device.</p> <h2>SEE ALSO</h2>
<p>cback3(1)</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/cback3.conf</i> - Default configuration file</dt> 
 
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
