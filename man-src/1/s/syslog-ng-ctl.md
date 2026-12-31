---

title: "syslog-ng-ctl(1)"
name: "syslog-ng-ctl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-syslog-ng-ctl/"
description: "syslog-ng-ctl – Display message statistics and enable verbose, debug and trace modes in"
---

<p>syslog-ng-ctl – Display message statistics and enable verbose, debug and trace modes in</p> <h2>SYNOPSIS</h2>
<pre><code>syslog-ng-ctl [command] [options]</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: The syslog-ng-ctl application is distributed with the system logging application, and is usually part of the syslog-ng package. The latest version of the syslog-ng application is available at <b>the official syslog-ng website</b>[1].</p>
<p>This manual page is only an abstract, for the complete documentation of syslog-ng, see <b></b><b>The Administrator Guide</b>[2].</p>
<p>The <b>syslog-ng-ctl</b> application is a utility that can be used to:</p>

<p>•enable/disable various syslog-ng messages for troubleshooting</p>

<p>•display statistics about the processed messages</p>

<p>•reload the configuration of .</p> <h2>ENABLING TROUBLESHOOTING MESSAGES</h2>
<p><b>command</b> [options]</p>
<p>Use the <b>syslog-ng-ctl &lt;command&gt; --set=on</b> command to display verbose, trace, or debug messages. If you are trying to solve configuration problems, the verbose (and occasionally trace) messages are usually sufficient. Debug messages are needed mostly for finding software errors. After solving the problem, do not forget to turn these messages off using the <b>syslog-ng-ctl &lt;command&gt; --set=off</b>. Note that enabling debug messages does not enable verbose and trace messages.</p>
<p>Use <b>syslog-ng-ctl &lt;command&gt;</b> without any parameters to display whether the particular type of messages are enabled or not.</p>
<p>If you need to use a non-standard control socket to access syslog-ng, use the <b>syslog-ng-ctl &lt;command&gt; --set=on --control=&lt;socket&gt;</b> command to specify the socket to use.</p>
<p><b>verbose</b></p>
<p>Print verbose messages. If syslog-ng was started with the <i>--stderr</i> or <i>-e</i> option, the messages will be sent to stderr. If not specified, syslog-ng will log such messages to its internal source.</p>
<p><b>trace</b></p>
<p>Print trace messages of how messages are processed. If syslog-ng was started with the <i>--stderr</i> or <i>-e</i> option, the messages will be sent to stderr. If not specified, syslog-ng will log such messages to its internal source.</p>
<p><b>debug</b></p>
<p>Print debug messages. If syslog-ng was started with the <i>--stderr</i> or <i>-e</i> option, the messages will be sent to stderr. If not specified, syslog-ng will log such messages to its internal source.</p>
<p>Example:</p>
 <pre>syslog-ng-ctl verbose --set=on</pre> <h2>THE STATS COMMAND</h2>
<p><b>stats</b> [options]</p>
<p>Use the <b>stats</b> command to display statistics about the processed messages. The <b>stats</b> command has the following options:</p>
<p><b>--control=&lt;socket&gt;</b> or <b>-c</b></p>
<p>Specify the socket to use to access syslog-ng. Only needed when using a non-standard socket.</p>
<p><b>--reset</b> or <b>-r</b></p>
<p>Reset all statistics to zero, except for the <b>stored</b> counters. (The <b>stored</b> counters show the number of messages stored in the message queue of the destination driver, waiting to be sent to the destination.)</p>
<p>Example:</p>
 <pre>syslog-ng-ctl stats</pre> <p>An example output:</p>
 <pre>src.internal;s_all#0;;a;processed;6445
src.internal;s_all#0;;a;stamp;1268989330
destination;df_auth;;a;processed;404
destination;df_news_dot_notice;;a;processed;0
destination;df_news_dot_err;;a;processed;0
destination;d_ssb;;a;processed;7128
destination;df_uucp;;a;processed;0
source;s_all;;a;processed;7128
destination;df_mail;;a;processed;0
destination;df_user;;a;processed;1
destination;df_daemon;;a;processed;1
destination;df_debug;;a;processed;15
destination;df_messages;;a;processed;54
destination;dp_xconsole;;a;processed;671
dst.tcp;d_network#0;10.50.0.111:514;a;dropped;5080
dst.tcp;d_network#0;10.50.0.111:514;a;processed;7128
dst.tcp;d_network#0;10.50.0.111:514;a;stored;2048
destination;df_syslog;;a;processed;6724
destination;df_facility_dot_warn;;a;processed;0
destination;df_news_dot_crit;;a;processed;0
destination;df_lpr;;a;processed;0
destination;du_all;;a;processed;0
destination;df_facility_dot_info;;a;processed;0
center;;received;a;processed;0
destination;df_kern;;a;processed;70
center;;queued;a;processed;0
destination;df_facility_dot_err;;a;processed;0</pre> <h2>RELOADING THE CONFIGURATION</h2>
<p><b>command</b> [options]</p>
<p>Use the <b>syslog-ng-ctl reload</b> command to reload the configuration file of without having to restart the application. The <b>syslog-ng-ctl reload</b> works like a SIGHUP.</p> <h2>FILES</h2>
<p>/usr/sbin/syslog-ng-ctl</p> <h2>SEE ALSO</h2>
<p><b></b><b>The syslog-ng Administrator Guide</b>[2]</p>
<p><b><a href="/docs/linux/man/5-syslog-ng-conf/">syslog-ng.conf</a></b>(5)</p>
<p><b><a href="/docs/linux/man/8-syslog-ng/">syslog-ng</a></b>(8)</p>

<p><br/>
<b>Note</b>
</p><p>For the detailed documentation of see <b></b><b>The 4.8 Administrator Guide</b>[3]</p>
<p>If you experience any problems or need help with syslog-ng, visit the <b></b><b>syslog-ng mailing list</b>[4].</p>
<p>For news and notifications about of syslog-ng, visit the <b></b><b>syslog-ng blogs</b>[5].</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by the Balabit Documentation Team &lt;documentation@balabit.com&gt;.</p>  <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the official syslog-ng website</dd>
</dl>
<p>https://syslog-ng.org</p>
<dl> 
<dt> 2.</dt> 
<dd><b>The Administrator Guide</b></dd>
</dl>
<p>https://www.balabit.com/support/documentation/</p>
<dl> 
<dt> 3.</dt> 
<dd><b>The 4.8 Administrator Guide</b></dd>
</dl>
<p>https://www.balabit.com/documents/syslog-ng-ose-latest-guides/en/syslog-ng-ose-guide-admin/html/index.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b>syslog-ng mailing list</b></dd>
</dl>
<p>https://lists.balabit.hu/mailman/listinfo/syslog-ng</p>
<dl> 
<dt> 5.</dt> 
<dd><b>syslog-ng blogs</b></dd>
</dl>
<p>https://syslog-ng.org/blogs/</p>
