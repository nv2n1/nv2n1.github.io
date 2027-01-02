---
title: "glance-cache-cleaner(1)"
name: "glance-cache-cleaner"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glance-cache-cleaner/"
description: "glance-cache-cleaner – Glance Cache Cleaner"
---

<p>glance-cache-cleaner – Glance Cache Cleaner</p> <h2>GLANCE IMAGE CACHE INVALID CACHE ENTRY AND STALLED IMAGE CLEANER</h2> <dl> 
<dt><b>Author</b></dt> 
<dd>OpenStack Glance Project Team</dd> 
<dt><b>Contact</b></dt> 
<dd>&lt;glance@lists.launchpad.net&gt;</dd> 
<dt><b>Date</b></dt> 
<dd>2025-04-02</dd> 
<dt><b>Copyright</b></dt> 
<dd>OpenStack Foundation</dd> 
<dt><b>Version</b></dt> 
<dd>30.0.0</dd> 
<dt><b>Manual section</b></dt> 
<dd>1</dd> 
<dt><b>Manual group</b></dt> 
<dd>cloud computing</dd>
</dl><h3>SYNOPSIS</h3> 
<pre>glance-cache-cleaner [options]
</pre>
<h3>DESCRIPTION</h3>
<p>This is meant to be run as a periodic task from cron.</p>
<p>If something goes wrong while we're caching an image (for example the fetch times out, or an exception is raised), we create an 'invalid' entry. These entries are left around for debugging purposes. However, after some period of time, we want to clean these up.</p>
<p>Also, if an incomplete image hangs around past the image_cache_stall_time period, we automatically sweep it up.</p> <h3>OPTIONS</h3>
<p><b>General options</b></p> <dl> 
<dt><b><b>-h, --help</b></b></dt> 
<dd>Show the help message and exit</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print the version number and exit</dd> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>Print more verbose output</dd> 
<dt><b><b>--noverbose</b></b></dt> 
<dd>Disable verbose output</dd> 
<dt><b><b>-d, --debug</b></b></dt> 
<dd>Print debugging output (set logging level to DEBUG instead of default WARNING level)</dd> 
<dt><b><b>--nodebug</b></b></dt> 
<dd>Disable debugging output</dd> 
<dt><b><b>--use-syslog</b></b></dt> 
<dd>Use syslog for logging</dd> 
<dt><b><b>--nouse-syslog</b></b></dt> 
<dd>Disable the use of syslog for logging</dd> 
<dt><b><b>--syslog-log-facility SYSLOG_LOG_FACILITY</b></b></dt> 
<dd>syslog facility to receive log lines</dd> 
<dt><b><b>--config-dir DIR</b></b></dt> 
<dd>Path to a config directory to pull *.conf files from. This file set is sorted, to provide a predictable parse order if individual options are over-ridden. The set is parsed after the file(s) specified via previous --config-file, arguments hence over-ridden options in the directory take precedence. This means that configuration from files in a specified config-dir will always take precedence over configuration from files specified by --config-file, regardless to argument order.</dd> 
<dt><b><b>--config-file PATH</b></b></dt> 
<dd>Path to a config file to use. Multiple config files can be specified by using this flag multiple times, for example, --config-file &lt;file1&gt; --config-file &lt;file2&gt;. Values in latter files take precedence.</dd> 
<dt><b><b>--log-config-append PATH</b> <b>--log-config PATH</b></b></dt> 
<dd>The name of logging configuration file. It does not disable existing loggers, but just appends specified logging configuration to any other existing logging options. Please see the Python logging module documentation for details on logging configuration files. The log-config name for this option is deprecated.</dd> 
<dt><b><b>--log-format FORMAT</b></b></dt> 
<dd>A logging.Formatter log message format string which may use any of the available logging.LogRecord attributes. Default: None</dd> 
<dt><b><b>--log-date-format DATE_FORMAT</b></b></dt> 
<dd>Format string for %(asctime)s in log records. Default: None</dd> 
<dt><b><b>--log-file PATH, --logfile PATH</b></b></dt> 
<dd>(Optional) Name of log file to output to. If not set, logging will go to stdout.</dd> 
<dt><b><b>--log-dir LOG_DIR, --logdir LOG_DIR</b></b></dt> 
<dd>(Optional) The directory to keep log files in (will be prepended to --log-file)</dd>
</dl><h3>FILES</h3> <dl> 
<dt><b>/etc/glance/glance-cache.conf</b></dt> 
<dd>Default configuration file for the Glance Cache</dd>
</dl><h3>SEE ALSO</h3> <dl> 
<dt>•</dt> 
<dd>OpenStack Glance &lt;http://glance.openstack.org&gt;</dd>
</dl><h3>BUGS</h3> <dl> 
<dt>•</dt> 
<dd>Glance bugs are tracked in Launchpad so you can view current bugs at OpenStack Glance &lt;http://bugs.launchpad.net/glance&gt;</dd>
</dl><h2>Author</h2>
<p>OpenStack</p> <h2>Copyright</h2>
<p>2010-present, OpenStack Foundation.</p>
