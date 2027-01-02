---
title: "xymonserver.cfg(5)"
name: "xymonserver-cfg"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xymonserver-cfg/"
description: "xymonserver.cfg – Xymon environment variables"
---

<p>xymonserver.cfg – Xymon environment variables</p>
 <h2>DESCRIPTION</h2>
<p>Xymon programs use multiple environment variables beside the normal set of variables. The environment definitions are stored in the ~Xymon/server/etc/xymonserver.cfg file. Each line in this file is of the form <b>NAME=VALUE</b> and defines one environment variable NAME with the value VALUE.</p>
<p>You can also append data to existing variables, using the syntax <b>NAME+=VALUE</b>. VALUE is then appended to the existing value of the NAME variable. If NAME has not been defined, then this acts as if it were a normal definition.</p>
 <h2>ENVIRONMENT AREAS</h2>
<p>In some cases it may be useful to have different values for an environment variable, depending on where it is used. This is possible by defining variables with an associated &quot;area&quot;. Such definitions have the form <b>AREA/NAME=VALUE</b>.</p>
<p>E.g. to define a special setup of the XYMSERVERS variable when it is used by an application in the &quot;management&quot; area, you would do this:</p>
<dl> 
 
<dd> <pre>  XYMSERVERS=&quot;127.0.0.1&quot;            # Default definition
  management/XYMSERVERS=&quot;10.1.0.5&quot;  # Definition in the &quot;management&quot; area</pre> </dd>
</dl>
<p>Areas are invoked by using the &quot;--area&quot; option for all tools, or via the ENVAREA setting in the <i>tasks.cfg(5)</i> file.</p>
 <h2>GENERAL SETTINGS</h2>
<dl> 
<dt>XYMONSERVERHOSTNAME</dt> 
<dd>The fully-qualified hostname of the server that is running Xymon.  </dd> 
<dt>XYMONSERVERWWWNAME</dt> 
<dd>The hostname used to access this servers' web-pages, used to construct URL's in the Xymon webpages. Default is the XYMONSERVERHOSTNAME.  </dd> 
<dt>XYMONSERVERIP</dt> 
<dd>The public IP-address of the server that is running Xymon.  </dd> 
<dt>XYMONSERVEROS</dt> 
<dd>A name identifying the operating system of the Xymon server. The known names are currently &quot;linux&quot;, &quot;freebsd&quot;, &quot;solaris&quot;, &quot;hpux&quot;, &quot;aix&quot; and &quot;osf&quot;.  </dd> 
<dt>FQDN</dt> 
<dd>If set to TRUE, Xymon will use fully-qualified hostnames throughout. If set to FALSE, hostnames are stripped of their domain-part before being processed. It is <b>highly recommended</b> that you keep this set to TRUE. Default: TRUE.  </dd> 
<dt>XYMONLOGSTATUS</dt> 
<dd>Controls how the HTML page for a status log is generated. If set to DYNAMIC, the HTML logs are generated on-demand by the <i>svcstatus.cgi(1)</i> script. If set to STATIC, you must activate the <i>xymond_filestore(8)</i> module (through an entry in the <i>tasks.cfg(5)</i> file) to create and store the HTML logs whenever a status update is received. Setting &quot;XYMONLOGSTATUS=STATIC&quot; is <b>discouraged</b> since the I/O load on the Xymon server will increase significantly.  </dd> 
<dt>PINGCOLUMN</dt> 
<dd>Defines the name of the column for &quot;ping&quot; test status. The data from the &quot;ping&quot; test is used internally by Xymon, so it must be defined here so all of the Xymon tools know which column to watch for this data. The default setting is PINGCOLUMN=conn.  </dd> 
<dt>INFOCOLUMN</dt> 
<dd>Defines the name of the column for the &quot;info&quot; pages.  </dd> 
<dt>TRENDSCOLUMN</dt> 
<dd>Defines the name of the column for the RRD graph pages.  </dd> 
<dt>RRDHEIGHT</dt> 
<dd>The default height (in pixels) of the RRD graph images. Default: 120 pixels.  </dd> 
<dt>RRDWIDTH</dt> 
<dd>The default width (in pixels) of the RRD graph images. Default: 576 pixels.  </dd> 
<dt>RRDGRAPHOPTS</dt> 
<dd>Extra options for the RRD graph command. These are passed directly to the &quot;rrdgraph&quot; command used to generate graphs, see the <i><a href="/docs/linux/man/1-rrdgraph/">rrdgraph</a>(1)</i> man-page for details of the options.  </dd> 
<dt>TRENDSECONDS</dt> 
<dd>The graphs on the &quot;trends&quot; page show data for the past TRENDSECONDS seconds. Default: 172800 seconds, i.e. 48 hours.  </dd> 
<dt>HTMLCONTENTTYPE</dt> 
<dd>The Content-type reported by the CGI scripts that generate web pages. By default, this it &quot;text/html&quot;. If you have on-line help texts in character sets other than the ISO-8859-1 (western european) character set, it may be necessary to modify this to include a character set. E.g. <br/> HTMLCONTENTTYPE=&quot;text/html; charset=euc-jp&quot; <br/> for a Japanese character sets. Note: Some webservers will automatically add this, if configured to do so.  </dd> 
<dt>XYMWEBREFRESH</dt> 
<dd>The default HTTP page reload interval for many xymongen and status pages. Note that while this can be overridden in the header template files for regular pages, dynamically generated status logs displayed with svcstatus.cgi(1) use this value in the HTTP response header and for security reasons the value in hostsvc_header may be ignored on many modern browsers. (default [seconds]: 60)   </dd> 
<dt>HOLIDAYS</dt> 
<dd>Defines the default set of holidays used if there is no &quot;holidays&quot; tag for a host in the hosts.cfg file. Holiday sets are defined in the <i>holidays.cfg(5)</i> file. If not defined, only the default holidays (those defined outside a named holiday set) will be considered as holidays.  </dd> 
<dt>WEEKSTART</dt> 
<dd>Defines which day is the first day of the week. Set to &quot;0&quot; for Sunday, &quot;1&quot; for Monday. Default: 1 (Monday).  </dd> 
<dt>XYMONBODYHEADER</dt> 
<dd>Text that is included in the Xymon web pages at the location specified by ~xymon/server/web/*_header templates. If this is set to a value beginning with &quot;file:&quot;, then the contents of the specified file is included. Default: &quot;file:$XYMONHOME/etc/xymonmenu.cfg&quot;  </dd> 
<dt>XYMONBODYFOOTER</dt> 
<dd>Text that is included in the Xymon web pages at the location specified by ~xymon/server/web/*_footer templates. If this is set to a value beginning with &quot;file:&quot;, then the contents of the specified file is included. Default: Empty.  </dd> 
<dt>XYMONBODYMENUCSS</dt> 
<dd>URL for the Xymon menu CSS file. Default: &quot;$XYMONMENUSKIN/xymonmenu.css&quot;  </dd> 
<dt>HOSTPOPUP</dt> 
<dd>Determines what is used as the host comment on the webpages. The comment by default appears as a pop-up when the mouse hovers over the hostname, and is also shown on the &quot;info&quot; status page. This setting must be one or more of the letters &quot;C&quot; (COMMENT), &quot;D&quot; (DESCRIPTION) or &quot;I&quot; (IP-address). Including &quot;C&quot; uses the COMMENT setting for the host, including &quot;D&quot; uses the DESCR setting for the host, and &quot;I&quot; uses the IP-address of the host. If more than one of these is set, then COMMENT takes precedence over DESCR which again has precedence over IP. Note that DESCR and IP only appear in pop-up windows (if enabled), whereas the COMMENT is always used - if pop-up's have been disabled, then the COMMENT value is displayed next to the hostname on the webpages. Default: CDI  </dd> 
<dt>STATUSLIFETIME</dt> 
<dd>The number of minutes that a status is considered valid after an update. After this time elapses, the status will go purple. Default: 30 minutes   </dd>
</dl> <h2>DIRECTORIES</h2>
<dl> 
<dt>XYMONSERVERROOT</dt> 
<dd>The top-level directory for the Xymon installation. The default is the home-directory for the user running Xymon.  </dd> 
<dt>XYMONSERVERLOGS</dt> 
<dd>The directory for the Xymon's own logfiles (NOT the status-logs from the monitored hosts).  </dd> 
<dt>XYMONHOME</dt> 
<dd>The Xymon server directory, where programs and configurations are kept. Default: $XYMONSERVERROOT/server/ .  </dd> 
<dt>XYMONTMP</dt> 
<dd>Directory used for temporary files. Default: $XYMONHOME/tmp/  </dd> 
<dt>XYMONWWWDIR</dt> 
<dd>Directory for Xymon webfiles. The $XYMONWEB URL must map to this directory. Default: $XYMONHOME/www/  </dd> 
<dt>XYMONNOTESDIR</dt> 
<dd>Directory for Xymon notes-files. The $XYMONNOTESSKIN URL must map to this directory. Default: $XYMONHOME/www/notes/  </dd> 
<dt>XYMONREPDIR</dt> 
<dd>Directory for Xymon availability reports. The $XYMONREPURL URL must map to this directory. Note also that your webserver must have write-access to this directory, if you want to use the <i>report.cgi(1)</i> CGI script to generate reports on-demand. Default: $XYMONHOME/www/rep/  </dd> 
<dt>XYMONSNAPDIR</dt> 
<dd>Directory for Xymon snapshots. The $XYMONSNAPURL URL must map to this directory. Note also that your webserver must have write-access to this directory, if you want to use the <i>snapshot.cgi(1)</i> CGI script to generate snapshots on-demand. Default: $XYMONHOME/www/snap/  </dd> 
<dt>XYMONVAR</dt> 
<dd>Directory for all data stored about the monitored items. Default: $XYMONSERVERROOT/data/  </dd> 
<dt>XYMONRAWSTATUSDIR</dt> 
<dd>Directory for storing the raw status-logs. Not used unless &quot;xymond_filestore --status&quot; is running, which is <b>discouraged</b> since it increases the load on the Xymon server significantly. Default: $XYMONVAR/logs/  </dd> 
<dt>XYMONHTMLSTATUSDIR</dt> 
<dd>Directory for storing HTML status-logs. Not used unless &quot;xymond_filestore --status --html&quot; is running, which is <b>discouraged</b> since it increases the load on the Xymon server significantly. Default: $XYMONHOME/www/html/  </dd> 
<dt>XYMONHISTDIR</dt> 
<dd>Directory for storing the history of monitored items. Default: $XYMONVAR/hist/  </dd> 
<dt>XYMONHISTLOGS</dt> 
<dd>Directory for storing the detailed status-log of historical events. Default: $XYMONVAR/histlogs/  </dd> 
<dt>XYMONACKDIR</dt> 
<dd>Directory for storing information about alerts that have been acknowledged. Default: $XYMONVAR/acks/  </dd> 
<dt>XYMONDISABLEDDIR</dt> 
<dd>Directory for storing information about tests that have been disabled. Default: $XYMONVAR/disabled/  </dd> 
<dt>XYMONDATADIR</dt> 
<dd>Directory for storing incoming &quot;data&quot; messages. Default: $XYMONVAR/data/  </dd> 
<dt>XYMONRRDS</dt> 
<dd>Top-level directory for storing RRD files (the databases with trend-information used to generate graphs). Default: $XYMONVAR/rrd/  </dd> 
<dt>CLIENTLOGS</dt> 
<dd>Directory for storing the data sent by a Xymon client around the time a status changes to a warning (yellow) or critical (red) state. Used by the <i>xymond_hostdata(8)</i> module. Default: $XYMONVAR/hostdata/  </dd> 
<dt>XYMONCGILOGDIR</dt> 
<dd>Directory where debug output from CGI applications are stored. If not specified, it defaults to $XYMONSERVERLOGS, but this is often a directory that is not writable by the userid running the CGI applications. It is therefore recommended when using &quot;--debug&quot; on CGI applications that you create a separate directory owned by the user running your webserver, and point XYMONCGILOGDIR to this directory.   </dd>
</dl> <h2>SYSTEM FILES</h2>
<dl> 
<dt>HOSTSCFG</dt> 
<dd>Full path to the Xymon <i>hosts.cfg(5)</i> configuration file. Default: $XYMONHOME/etc/hosts.cfg.  </dd> 
<dt>XYMON</dt> 
<dd>Full path to the <i>xymon(1)</i> client program. Default: $XYMONHOME/bin/xymon.  </dd> 
<dt>XYMONGEN</dt> 
<dd>Full path to the <i>xymongen(1)</i> webpage generator program. Default: $XYMONHOME/bin/xymongen.   </dd>
</dl> <h2>URLS</h2>
<dl> 
<dt>XYMONSERVERWWWURL</dt> 
<dd>The root URL for the Xymon webpages, without the hostname. This URL must be mapped to the ~/server/www/ directory in your webserver configuration. See the sample Apache configuration in ~/server/etc/xymon-apache.conf.  </dd> 
<dt>XYMONSERVERCGIURL</dt> 
<dd>The root URL for the Xymon CGI-scripts, without the hostname. This directory must be mapped to the ~/cgi-bin/ directory in your webserver configuration, and must be flagged as holding executable scripts. See the sample Apache configuration in ~/server/etc/xymon-apache.conf.  </dd> 
<dt>XYMONWEBHOST</dt> 
<dd>Initial part of the Xymon URL, including just the protocol and the hostname, e.g. &quot;http://www.foo.com&quot;  </dd> 
<dt>XYMONWEBHOSTURL</dt> 
<dd>Prefix for all of the static Xymon webpages, e.g. &quot;http://www.foo.com/xymon&quot;  </dd> 
<dt>XYMONWEBHTMLLOGS</dt> 
<dd>URL prefix for the static HTML status-logs generated when XYMONLOGSTATUS=STATIC. Note that this setting is <b>discouraged</b> so this setting should not be used.  </dd> 
<dt>XYMONWEB</dt> 
<dd>URL prefix (without hostname) of the Xymon webpages. E.g. &quot;/xymon&quot;.  </dd> 
<dt>XYMONSKIN</dt> 
<dd>URL prefix (without hostname) of the Xymon graphics. E.g. &quot;/xymon/gifs&quot;.  </dd> 
<dt>XYMONHELPSKIN</dt> 
<dd>URL prefix (without hostname) of the Xymon on-line help files. E.g &quot;/xymon/help&quot;.  </dd> 
<dt>XYMONMENUSKIN</dt> 
<dd>URL prefix (without hostname) of the Xymon menu files. E.g &quot;/xymon/menu&quot;.  </dd> 
<dt>XYMONNOTESSKIN</dt> 
<dd>URL prefix (without hostname) of the Xymon on-line notes files. E.g &quot;/xymon/notes&quot;.  </dd> 
<dt>XYMONREPURL</dt> 
<dd>URL prefix (without hostname) of the Xymon availability reports. E.g. &quot;/xymon/rep&quot;.  </dd> 
<dt>XYMONSNAPURL</dt> 
<dd>URL prefix (without hostname) of the Xymon snapshots. E.g. &quot;/xymon/snap&quot;.  </dd> 
<dt>XYMONWAP</dt> 
<dd>URL prefix (without hostname) of the Xymon WAP/WML files. E.g. &quot;/xymon/wml&quot;.  </dd> 
<dt>CGIBINURL</dt> 
<dd>URL prefix (without hostname) of the Xymon CGI-scripts. Default: $XYMONSERVERCGIURL .  </dd> 
<dt>COLUMNDOCURL</dt> 
<dd>Format string used to build a link to the documentation for a column heading. Default: &quot;$CGIBINURL/columndoc.sh?%s&quot;, which causes links to use the <i>columndoc.sh(1)</i> script to document a column.  </dd> 
<dt>HOSTDOCURL</dt> 
<dd>Format string used to build a link to the documentation for a host. If not set, then Xymon falls back to scanning the XYMONNOTES directory for files matching the hostname, or the hostname together with a common filename extension (.php, .html, .doc and so on). If set, this string becomes a formatting string for the documentation URL. E.g. for the host &quot;myhost&quot;, a setting of HOSTDOCURL=&quot;/docs/%s.php&quot; will generate a link to &quot;/docs/myhost.php&quot;. Default: Not set, so host documentation will be retrieved from the XYMONNOTES directory.   </dd>
</dl> <h2>SETTINGS FOR SENDING MESSAGES TO XYMON</h2>
<dl> 
<dt>XYMSRV</dt> 
<dd>The IP-address used to contact the <i>xymond(8)</i> service. Used by clients and the tools that perform network tests. Default: $XYMONSERVERIP  </dd> 
<dt>XYMSERVERS</dt> 
<dd>List of IP-addresses. Clients and network test tools will try to send status reports to a Xymon server running on each of these addresses. This setting is only used if XYMSRV=0.0.0.0.  </dd> 
<dt>XYMONDPORT</dt> 
<dd>The portnumber for used to contact the <i>xymond(8)</i> service. Used by clients and the tools that perform network tests. Default: 1984.  </dd> 
<dt>MAXMSGSPERCOMBO</dt> 
<dd>The maximum number of status messages to combine into one combo message. Default: 100.  </dd> 
<dt>SLEEPBETWEENMSGS</dt> 
<dd>Length of a pause introduced between each successive transmission of a combo-message by xymonnet, in microseconds. Default: 0 (send messages as quickly as possible).   </dd>
</dl> <h2>XYMOND SETTINGS</h2>
<dl> 
<dt>ALERTCOLORS</dt> 
<dd>Comma-separated list of the colors that may trigger an alert-message. The default is &quot;red,yellow,purple&quot;. Note that alerts may further be generated or suppressed based on the configuration in the <i>alerts.cfg(5)</i> file.  </dd> 
<dt>OKCOLORS</dt> 
<dd>Comma-separated list of the colors that may trigger a recovery-message. The default is &quot;green,clear,blue&quot;.  </dd> 
<dt>ALERTREPEAT</dt> 
<dd>How often alerts get repeated while a status is in an alert state. This is the default setting, which may be changed in the <i>alerts.cfg(5)</i> file.  </dd> 
<dt>MAXMSG_STATUS</dt> 
<dd>The maximum size of a &quot;status&quot; message in kB, default: 256. Status messages are the ones that end up as columns on the web display. The default size should be adequate in most cases, but some extension scripts can generate very large status messages - close to 1024 kB. You should only change this if you see messages in the xymond log file about status messages being truncated.  </dd> 
<dt>MAXMSG_CLIENT</dt> 
<dd>The maximum size of a &quot;client&quot; message in kB, default: 512. &quot;client&quot; messages are generated by the Xymon client, and often include large process-listings. You should only change this if you see messages in the xymond log file about client messages being truncated.  </dd> 
<dt>MAXMSG_DATA</dt> 
<dd>The maximum size of a &quot;data&quot; message in kB, default: 256. &quot;data&quot; messages are typically used for client reports of e.g. netstat or vmstat data. You should only change this setting if you see messages in the xymond log file about data messages being truncated.  </dd> 
<dt>MAXMSG_NOTES</dt> 
<dd>The maximum size of a &quot;notes&quot; message in kB, default: 256. &quot;notes&quot; messages provide a way for uploading documentation about a host to Xymon; it is not enabled by default. If you want to upload large documents, you may need to change this setting.  </dd> 
<dt>MAXMSG_STACHG</dt> 
<dd>The maximum size of a &quot;status change&quot; message in kB, default: Current value of the MAXMSG_STATUS setting. Status-change messages occur when a status changes color. There is no reason to change this setting.  </dd> 
<dt>MAXMSG_PAGE</dt> 
<dd>The maximum size of a &quot;page&quot; message in kB, default: Current value of the MAXMSG_STATUS setting. &quot;page&quot; messages are alerts, and include the status message that triggers the alert. There is no reason to change this setting.  </dd> 
<dt>MAXMSG_ENADIS</dt> 
<dd>The maximum size of an &quot;enadis&quot; message in kB, default: 32. &quot;enadis&quot; are small messages used when enabling or disabling hosts and tests, so the default size should be adequate.  </dd> 
<dt>MAXMSG_CLICHG</dt> 
<dd>The maximum size of a &quot;client change&quot; message in kB, default: Current value of the MAXMSG_CLIENT setting. Client-change messages occur when a status changes color to one of the alert-colors, usually red, yellow and purple. There is no reason to change this setting.  </dd> 
<dt>MAXMSG_USER</dt> 
<dd>The maximum size of a &quot;user&quot; message in kB, default: 128. &quot;user&quot; messages are for communication between custom Xymon modules you have installed, it is not used directly by Xymon.   </dd>
</dl> <h2>XYMOND_HISTORY SETTINGS</h2>
<dl> 
<dt>XYMONALLHISTLOG</dt> 
<dd>If set to TRUE, <i>xymond_history(8)</i> will update the $XYMONHISTDIR/allevents file logging all changes to a status. The allevents file is used by the <i>eventlog.cgi(1)</i> tool to show the list of recent events on the &quot;All non-green&quot; webpage.  </dd> 
<dt>XYMONHOSTHISTLOG</dt> 
<dd>If set to TRUE, <i>xymond_history(8)</i> will update the host-specific eventlog that keeps record of all status changes for a host. This logfile is not used by any Xymon tool.  </dd> 
<dt>SAVESTATUSLOG</dt> 
<dd>If set to TRUE, <i>xymond_history(8)</i> will save historical detailed status-logs to the $XYMONHISTLOGS directory.   </dd>
</dl> <h2>XYMOND_ALERT SETTINGS</h2>
<dl> 
<dt>MAIL</dt> 
<dd>Command used to send alerts via e-mail, including a &quot;Subject:&quot; header in the mail. Default: &quot;mail -s&quot;  </dd> 
<dt>MAILC</dt> 
<dd>Command used to send alerts via e-mail in a form that does not have a &quot;Subject&quot; in the mail. Default: &quot;mail&quot;  </dd> 
<dt>SVCCODES</dt> 
<dd>Maps status-columns to numeric service-codes. The numeric codes are used when sending an alert using a script, where the numeric code of the service is provided in the BBSVCNUM variable.   </dd>
</dl> <h2>XYMOND_RRD SETTINGS</h2>
<dl> 
<dt>TEST2RRD</dt> 
<dd>List of &quot;COLUMNNAME[=RRDSERVICE]&quot; settings, that define which status- and data-messages have a corresponding RRD graph. You will normally not need to modify this, unless you have added a custom TCP-based test to the protocols.cfg file, and want to collect data about the response-time, OR if you are using the <i>xymond_rrd(8)</i> external script mechanism to collect data from custom tests. Note: All TCP tests are automatically added.  </dd> 
<dt>GRAPHS_&lt;COLUMNAME&gt;</dt> 
<dd>List of GRAPHs that should be displayed on the corresponding column page. Note this will override the default, so to add multiple graphs you should include the original one (e.g. GRAPHS_cpu=&quot;la,vmstat1&quot;). <p>These are used together by the <i>svcstatus.cgi(1)</i> script to determine if the detailed status view of a test should include a graph.</p>  </dd> 
<dt>GRAPHS</dt> 
<dd>List of the RRD databases, that should be shown as a graph on the &quot;trends&quot; column.  </dd> 
<dt>NORRDDISKS</dt> 
<dd>This is used to disable the tracking of certain filesystems. By default all filesystems reported by a client are tracked. In some cases you may want to disable this for certain filesystems, e.g. database filesystems since they are always completely full. This setting is a regular expression that is matched against the filesystem name (the Unix mount-point, or the Windows disk-letter) - if the filesystem name matches this expression, then it will not be tracked by Xymon. <br/> Note: Setting this does not affect filesystems that are already being tracked by Xymon - to remove them, you must remove the RRD files for the unwanted filesystems from the ~xymon/data/rrd/HOSTNAME/ directory.  </dd> 
<dt>RRDDISKS</dt> 
<dd>This is used to enable tracking of only selected filesystems (see the NORRDDISKS setting above). By default all filesystems are being tracked, setting this changes that default so that only those filesystems that match this pattern will be tracked.   </dd>
</dl> <h2>XYMONNET NETWORK TEST SETTINGS</h2>
<dl> 
<dt>XYMONNETWORK</dt> 
<dd>If this variable is defined, then only the hosts that have been tagged with &quot;NET:$XYMONNETWORK&quot; will be tested by the xymonnet tool.  </dd> 
<dt>CONNTEST</dt> 
<dd>If set to TRUE, the connectivity (ping) test will be performed.  </dd> 
<dt>IPTEST_2_CLEAR_ON_FAILED_CONN</dt> 
<dd>If set to TRUE, then failing network tests go CLEAR if the conn-test fails.  </dd> 
<dt>NONETPAGE</dt> 
<dd>List of network services (separated with &lt;space&gt;) that should go yellow upon failure instead of red.  </dd> 
<dt>XYMONROUTERTEXT</dt> 
<dd>When using the &quot;router&quot; or &quot;depends&quot; tags for a host, a failure status will include text that an &quot;Intermediate router is down&quot;. With todays network topologies, the router could be a switch or another network device; if you define this environment variable the word &quot;router&quot; will be replaced with whatever you put into the variable. So to inform the users that an intermediate switch or router is down, use XYMONROUTERTEXT=&quot;switch or router&quot;. This can also be set on a per-host basis using the &quot;DESCR:hosttype:description&quot; tag in the <i>hosts.cfg(5)</i> file.  </dd> 
<dt>NETFAILTEXT</dt> 
<dd>When a network test fails, the status message reports &quot;SERVICENAME not OK&quot;. The &quot;not OK&quot; message can be changed via this variable, e.g. you can change it to &quot;FAILED&quot; or customize it as you like.  </dd> 
<dt>FPING</dt> 
<dd>The command used to run the <i>xymonping(1)</i> tool for the connectivity test. (The name FPING is due to the fact that the &quot;fping&quot; utility was used until Xymon version 4.2). This may include suid-root wrappers and xymonping options. Default: &quot;xymonping&quot;  </dd> 
<dt>FPINGOPTS</dt> 
<dd>Options used for the <i>fping(1)</i> or <i>xymonping(1)</i> tool for the connectivity test. Note that xymonnet will still expect the output to match the default format. Default: &quot;-Ae&quot;  </dd> 
<dt>TRACEROUTE</dt> 
 
<dt>TRACEROUTEOPTS</dt> 
<dd>Defines the location of the &quot;traceroute&quot; tool and any options needed to run it. traceroute is used by the connectivity test when the ping test fails; if requested via the &quot;trace&quot; tag, the TRACEROUTE command is executed to try to indicate the point in the network that is causing the problem. For backwards compatibility, with prior versions, if TRACEROUTEOPTS is unset, TRACEROUTE is assumed to have whatever options are desired and no addl options are used. Recommended defaults are: &quot;-n -q 2 -w 2 -m 15&quot; (no DNS lookup, max. 2 probes, wait 2 seconds per hop, max 15 hops). <p>If you have the <i><a href="/docs/linux/man/8-mtr/">mtr</a>(8)</i> tool installed - available from http://www.bitwizard.nl/mtr/ - I strongly recommend using this instead. The recommended TRACEROUTEOPTS for mtr are &quot;-c 2 -n --report&quot; Note that mtr needs to be installed suid-root on most systems.</p>  </dd> 
<dt>NTPDATE</dt> 
<dd>Defines the <i>ntpdate(1)</i> program used for the &quot;ntp&quot; test. Default: &quot;ntpdate&quot;  </dd> 
<dt>NTPDATEOPTS</dt> 
<dd>Options used for the <i>ntpdate(1)</i> program. Default: &quot;-u -q -p 1&quot;  </dd> 
<dt>RPCINFO</dt> 
<dd>Defines the <i><a href="/docs/linux/man/8-rpcinfo/">rpcinfo</a>(8)</i> program used for &quot;rpc&quot; tests. Default: &quot;rpcinfo&quot;   </dd>
</dl> <h2>XYMONGEN WEBPAGE GENERATOR SETTINGS</h2>
<dl> 
<dt>XYMONLOGO</dt> 
<dd>HTML code that is inserted on all standard headers. The default is to add the text &quot;Xymon&quot; in the upper-left corner of the page, but you can easily replace this with e.g. a company logo. If you do, I suggest that you keep it at about 30-35 pixels high, and 100-150 pixels wide.  </dd> 
<dt>XYMONPAGELOCAL</dt> 
<dd>The string &quot;Pages hosted locally&quot; that appears above all of the pages linked from the main Xymon webpage.  </dd> 
<dt>XYMONPAGESUBLOCAL</dt> 
<dd>The string &quot;Subpages hosted locally&quot; that appears above all of the sub-pages linked from pages below the main Xymon webpage.  </dd> 
<dt>XYMONPAGEREMOTE</dt> 
<dd>The string &quot;Remote status display&quot; that appears about the summary statuses displayed on the min Xymon webpage.  </dd> 
<dt>XYMONPAGETITLE</dt> 
<dd>HTML tags designed to go in a &lt;FONT&gt; tag, to choose the font for titles of the webpages.  </dd> 
<dt>XYMONPAGEROWFONT</dt> 
<dd>HTML tags designed to go in a &lt;FONT&gt; tag, to choose the font for row headings (hostnames) on the webpages.  </dd> 
<dt>XYMONPAGECOLFONT</dt> 
<dd>HTML tags designed to go in a &lt;FONT&gt; tag, to chose the font for column headings (test names) on the webpages.  </dd> 
<dt>XYMONPAGEACKFONT</dt> 
<dd>HTML tags designed to go in a &lt;FONT&gt; tag, to chose the font for the acknowledgement text displayed on the status-log HTML page for an acknowledged status.  </dd> 
<dt>ACKUNTILMSG</dt> 
<dd>When displaying the detailed status of an acknowledged test, Xymon will include the time that the acknowledge expires using the print-format defined in this setting. You can define the timeformat using the controls in your systems <i><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</i> routine, and add the text suitable for your setup.  </dd> 
<dt>ACK_COOKIE_EXPIRATION</dt> 
<dd>The valid length of an acknowledgement cookie. You want to set this large enough so that a late-answered acknowledgement for an alert is still processed properly. Default value: 86400   </dd> 
<dt>XYMONDATEFORMAT</dt> 
<dd>On webpages generated by xymongen, the default header includes the current date and time. Normally this looks like &quot;Tue Aug 24 21:59:47 2004&quot;. The XYMONDATEFORMAT controls the format of this timestamp - you can define the format using the controls in the <i><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</i> routine. E.g. to have it show up as &quot;2004-08-24 21:59:47 +0200&quot; you would set XYMONDATEFORMAT=&quot;%Y-%m-%d %H:%M:%S %z&quot;  </dd> 
<dt>HOLIDAYFORMAT</dt> 
<dd>How holiday dates are displayed. The default is &quot;%d/%m&quot; which show the day and month. American users may want to change this to &quot;%m/%d&quot; to suit their preferred date-display style. This is a formatting string for the system <i><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</i> routine, so any controls available for this routine may be used.  </dd> 
<dt>XYMONPAGECOLREPEAT</dt> 
<dd>Inspired by Jeff Stoner's col_repeat_patch.tgz patch, this defines the maximum number of rows before repeating the column headings on a webpage. This sets the default value for the <i>xymongen(1)</i> &quot;--maxrows&quot; option; if the command-line option is also specified, then it overrides this environment variable. Note that unlike Jeff's patch, xymongen implements this for both the &quot;All non-green&quot; page and all other pages (xymon.html, subpages, critical.html).  </dd> 
<dt>SUMMARY_SET_BKG</dt> 
<dd>If set to TRUE, then summaries will affect the color of the main Xymon webpage. Default: FALSE.  </dd> 
<dt>DOTHEIGHT</dt> 
<dd>The height (in pixels) of the icons showing the color of a status. Default: 16, which matches the default icons.  </dd> 
<dt>DOTWIDTH</dt> 
<dd>The width (in pixels) of the icons showing the color of a status. Default: 16, which matches the default icons.  </dd> 
<dt>CLIENTSVCS</dt> 
<dd>List of the status logs fed by data from the Xymon client. These status logs will - if there are Xymon client data available for the host - include a link to the raw data sent by the client. Default: cpu,disk,memory,procs,svcs.  </dd> 
<dt>XYMONRSSTITLE</dt> 
<dd>If defined, this is the title of the RSS/RDF documents generated when <i>xymongen(1)</i> is invoked with the &quot;--rss&quot; option. The default value is &quot;Xymon Alerts&quot;.  </dd> 
<dt>WMLMAXCHARS</dt> 
<dd>Maximum size of a WAP/WML output &quot;card&quot; when generating these. Default: 1500.  </dd> 
<dt>XYMONNONGREENEXT</dt> 
<dd>List of scripts to run as extensions to the &quot;All non-green&quot; page. Note that two scripts, &quot;eventlog.sh&quot; and &quot;acklog.sh&quot; are handled specially: They are handled internally by xymongen, but the script names must be listed in this variable for this function to be enabled.  </dd> 
<dt>XYMONHISTEXT</dt> 
<dd>List of scripts to run as extensions to a history page.  </dd> 
<dt>XYMONREPWARN</dt> 
<dd>Default threshold for listing the availability as &quot;critical&quot; (red) when generating the availability report. This can be set on a per-host basis with the WARNPCT setting in <i>hosts.cfg(5).</i> Default: 97 (percent)  </dd> 
<dt>XYMONGENREPOPTS</dt> 
<dd>Default xymongen options used for reports. This will typically include such options as &quot;--subpagecolumns&quot;, and also &quot;--ignorecolumns&quot; if you wish to exclude certain tests from reports by default.  </dd> 
<dt>XYMONGENSNAPOPTS</dt> 
<dd>Default xymongen options used by snapshots. This should be identical to the options you normally used when building Xymon webpages.  </dd>
</dl> <h2>FILES</h2>
<p><b>~xymon/server/etc/xymonserver.cfg</b></p>
 <h2>SEE ALSO</h2>
<p>xymon(7)</p>
