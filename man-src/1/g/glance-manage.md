---
title: "glance-manage(1)"
name: "glance-manage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glance-manage/"
description: "glance-manage – Glance Management Utility"
---

<p>glance-manage – Glance Management Utility</p> <h2>GLANCE MANAGEMENT UTILITY</h2> <dl> 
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
<pre>glance-manage [options]
</pre>
<h3>DESCRIPTION</h3>
<p>glance-manage is a utility for managing and configuring a Glance installation. One important use of glance-manage is to setup the database. To do this run:</p> 
<pre>glance-manage db_sync
</pre>
<p>Note: glance-manage commands can be run either like this:</p> 
<pre>glance-manage db sync
</pre>
<p>or with the db commands concatenated, like this:</p> 
<pre>glance-manage db_sync
</pre>
<h3>COMMANDS</h3> <dl> 
<dt><b><b>db</b></b></dt> 
<dd>This is the prefix for the commands below when used with a space rather than a _. For example &quot;db version&quot;.</dd> 
<dt><b><b>db_version</b></b></dt> 
<dd>This will print the current migration level of a glance database.</dd> 
<dt><b><b>db_upgrade [VERSION]</b></b></dt> 
<dd>This will take an existing database and upgrade it to the specified VERSION.</dd> 
<dt><b><b>db_version_control</b></b></dt> 
<dd>Place the database under migration control.</dd> 
<dt><b><b>db_sync [VERSION]</b></b></dt> 
<dd>Place an existing database under migration control and upgrade it to the specified VERSION.</dd> 
<dt><b><b>db_expand</b></b></dt> 
<dd>Run this command to expand the database as the first step of a rolling upgrade process.</dd> 
<dt><b><b>db_migrate</b></b></dt> 
<dd>Run this command to migrate the database as the second step of a rolling upgrade process.</dd> 
<dt><b><b>db_contract</b></b></dt> 
<dd>Run this command to contract the database as the last step of a rolling upgrade process.</dd> 
<dt><b><b>db_export_metadefs [PATH | PREFIX]</b></b></dt> 
<dd>Export the metadata definitions into json format. By default the definitions are exported to /etc/glance/metadefs directory. <b>Note: this command will overwrite existing files in the supplied or</b> <b>default path.</b></dd> 
<dt><b><b>db_load_metadefs [PATH]</b></b></dt> 
<dd>Load the metadata definitions into glance database. By default the definitions are imported from /etc/glance/metadefs directory.</dd> 
<dt><b><b>db_unload_metadefs</b></b></dt> 
<dd>Unload the metadata definitions. Clears the contents of all the glance db tables including metadef_namespace_resource_types, metadef_tags, metadef_objects, metadef_resource_types, metadef_namespaces and metadef_properties.</dd> 
<dt><b><b>db_purge</b></b></dt> 
<dd>Purge deleted rows older than a given age from glance db tables. <p>This command interprets the following options when it is invoked:</p> </dd>
</dl> <dl> 
<dt><b>--max_rows</b></dt> 
<dd>Purge deleted rows older than age in days (default value if not specified: 100)</dd> 
<dt><b>--age_in_days</b></dt> 
<dd>Limit number of records to delete (default value if not specified: 30 days)</dd>
</dl>
<p>WARNING: This function is useful primarily in test systems. We do not recommend its use in production systems unless you have reviewed OpenStack Security Note OSSN-0075 &lt;https://wiki.openstack.org/wiki/OSSN/OSSN-0075&gt; and understand the risk involved.</p>
<dl> 
<dt><b><b>db_purge_images_table</b></b></dt> 
<dd>Purge deleted rows older than a given age from images db tables. <p>This command interprets the following options when it is invoked:</p> </dd>
</dl> <dl> 
<dt><b>--max_rows</b></dt> 
<dd>Purge deleted rows older than age in days (default value if not specified: 100)</dd> 
<dt><b>--age_in_days</b></dt> 
<dd>Limit number of records to delete (default value if not specified: 30 days)</dd>
</dl>
<p>WARNING: This function is useful primarily in test systems. We do not recommend its use in production systems unless you have reviewed OpenStack Security Note OSSN-0075 &lt;https://wiki.openstack.org/wiki/OSSN/OSSN-0075&gt; and understand the risk involved.</p><h3>OPTIONS</h3>
<p><b>General Options</b></p> <dl> 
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
</dl><h3>SEE ALSO</h3> <dl> 
<dt>•</dt> 
<dd>OpenStack Glance &lt;http://glance.openstack.org&gt;</dd>
</dl><h3>BUGS</h3> <dl> 
<dt>•</dt> 
<dd>Glance bugs are tracked in Launchpad so you can view current bugs at OpenStack Glance &lt;http://bugs.launchpad.net/glance&gt;</dd>
</dl><h3>CONFIGURATION</h3>
<p>The following paths are searched for a <b>glance-manage.conf</b> file in the following order:</p> <ul> <li><b>~/.glance</b></li> <li><b>~/</b></li> <li><b>/etc/glance</b></li> <li><b>/etc</b></li>
</ul><p>All options set in <b>glance-manage.conf</b> override those set in <b>glance-api.conf</b>.</p> <h2>Author</h2>
<p>OpenStack</p> <h2>Copyright</h2>
<p>2010-present, OpenStack Foundation.</p>
