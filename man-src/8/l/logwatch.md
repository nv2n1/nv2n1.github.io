---
title: "logwatch(8)"
name: "logwatch"
section: "8"
letter: "l"
url: "/docs/linux/man/8-logwatch/"
description: "logwatch – system log analyzer and reporter"
---

<p>logwatch – system log analyzer and reporter</p> <h2>SYNOPSIS</h2>
<pre><code>logwatch [--detail level ] [--logfile log-file-group ] [--service service-name ] [--mailto address ] [--noarchives] [--range range ] [--debug level ] [--filename file-name ] [--logdir directory ] [--hostlimit hosts ] [--hostname hostname ] [--html_wrap number of characters ] [--hostformat host based options ] [--output output-type ] [--format report format ] [--subject email subject ] [--encode encoding to use ] [--numeric] [--version] [--help|--usage]</code></pre><h2>DESCRIPTION</h2>
<p><b>Logwatch</b> is a customizable, pluggable log-monitoring system. It will go through your logs for a given period of time and make a report in the areas that you wish with the detail that you wish. Logwatch is being used for Linux and many types of UNIX.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--detail</b> level</dt> 
<dd>This is the detail level of the report. <i>level</i> can be a positive integer, or high, med, low, which correspond to the integers 10, 5, and 0, respectively.</dd> 
<dt><b>--logfile</b> log-file-group</dt> 
<dd>This will force Logwatch to process only the set of logfiles defined by <i>log-file-group</i> (i.e. messages, xferlog, ...). Logwatch will therefore process all services that use those logfiles. This option can be specified more than once to specify multiple logfile-groups.</dd> 
<dt><b>--service</b> service-name</dt> 
<dd>This will force Logwatch to process only the service specified in <i>service-name</i> (i.e. login, pam, identd, ...). Logwatch will therefore also process any log-file-groups necessary to process these services. This option can be specified more than once to specify multiple services to process. A useful <i>service-name</i> is <i>All</i> which will process all services (and logfile-groups) for which you have filters installed.</dd> 
<dt><b>--mailto</b> address</dt> 
<dd>Mail the results to the email address or user specified in <i>address.</i></dd> 
<dt><b>--range</b> range</dt> 
<dd>You can specify a date-range to process. Common ranges are <i>Yesterday, Today, All,</i> and <i>Help.</i> Additional options are listed when invoked with the <i>Help</i> parameter.</dd> 
<dt><b>--noarchives</b></dt> 
<dd>Each log-file-group has basic logfiles (i.e. /var/log/messages) as well as archives (i.e. /var/log/messages.? or /var/log/messages.?.gz). By default, Logwatch will search through the archives in addition to the regular logfiles. For values of --range other than &quot;all&quot;, Logwatch will search the appropriate archived logs. If &quot;--noarchives&quot; is specified, Logwatch will not search the archived logs for any value of &quot;--range&quot;</dd> 
<dt><b>--debug</b> level</dt> 
<dd>For debugging purposes. <i>level</i> typically ranges in value from 0 to 100. This will clutter up your output, so you probably only want to use this when debugging. Values of 100 or more will retain the temporary files (by default, created under /var/cache/logwatch, unless specified as tmpdir in the logwatch.conf file).</dd> 
<dt><b>--filename</b> file-name</dt> 
<dd>Save the output to <i>file-name</i> instead of displaying or mailing it.</dd> 
<dt><b>--logdir</b> directory</dt> 
<dd>Look in <i>directory</i> for log subdirectories or log files first before looking in the default directories.</dd> 
<dt><b>--hostlimit</b> host1,host2</dt> 
<dd>Limit report to hostname - host1, host2.</dd> 
<dt><b>--hostname</b> hostname</dt> 
<dd>Use <i>hostname</i> for the reports instead of this system's hostname. In addition, if HostLimit is set in the logwatch.conf configuration file (see <b>MORE INFORMATION</b>, below), then only logs from this hostname will be processed (where appropriate).</dd> 
<dt><b>--html_wrap</b> num-characters</dt> 
<dd>Number of characters that html output should be wrapped to. Default is 80.</dd> 
<dt><b>--hostformat</b> split</dt> 
<dd>Use <i>split</i> approach when formatting report for multiple hosts - none [default], split, splitmail.</dd> 
<dt><b>--output</b> output-type</dt> 
<dd>Report using <i>output-type</i> - stdout [default], mail, file.</dd> 
<dt><b>--format</b> format</dt> 
<dd>Format report using <i>format</i> - text [default], html.</dd> 
<dt><b>--subject</b> email-subject</dt> 
<dd>Customize the email subject sent by Logwatch. Option <b>--output</b> must be set to mail.</dd> 
<dt><b>--encode</b> encoding</dt> 
<dd>Encode report using <i>encoding</i> - none [default], base64, 7bit, 8bit [same as 'none'].</dd> 
<dt><b>--numeric</b></dt> 
<dd>Inhibits additional name lookups, displaying IP addresses numerically.</dd> 
<dt><b>--usage</b></dt> 
<dd>Displays usage information</dd> 
<dt><b>--help</b></dt> 
<dd>same as --usage.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/share/logwatch/</dt> 

</dl>
<p>This directory contains all the perl executables and configuration files shipped with the logwatch distribution.</p>
<dl> 
<dt>/etc/logwatch</dt> 

</dl>
<p>This directory contains local configuration files that override the default configuration. See <b>MORE INFORMATION</b> below for more information.</p> <h2>EXAMPLES</h2>
<p><b>logwatch --service ftpd-xferlog --range all --detail high</b></p>
<p>This will print out all FTP transfers that are stored in all current and archived xferlogs.</p><p><b>logwatch --service pam_pwdb --range yesterday --detail high</b></p><p>This will print out login information for the previous day...</p> <h2>MORE INFORMATION</h2>
<p>The directory /usr/share/doc/logwatch-* contains several files with additional documentation: <br/> <i>HOWTO-Customize-LogWatch</i></p>
<p>Documents the directory structure of Logwatch configuration and executable files, and describes how to customize Logwatch by overriding these default files.</p><p><i>LICENSE</i></p><p>Describes the License under which Logwatch is distributed. Additional clauses may be specified in individual files.</p><p><i>README</i></p><p>Describes how to install, where to find it, mailing lists, and other useful information.</p> <h2>AUTHOR</h2>
<p>Kirk Bauer &lt;kirk@kaybee.org&gt; <br/> http://sourceforge.net/projects/logwatch</p>
