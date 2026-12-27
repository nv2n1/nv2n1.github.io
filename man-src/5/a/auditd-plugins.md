---
title: "auditd-plugins(5)"
name: "auditd-plugins"
section: "5"
letter: "a"
url: "/docs/linux/man/5-auditd-plugins/"
description: "auditd-plugins – realtime event receivers"
---

<p>auditd-plugins – realtime event receivers</p> <h2>DESCRIPTION</h2>
<p><b>auditd</b> can multiplex audit events in realtime. It takes audit events and distributes them to child programs that want to analyze events in realtime. When the audit daemon receives a SIGTERM or SIGHUP, it passes that signal to its child processes so that can reload the configuration or terminate.</p>
<p>The child programs install a configuration file in a plugins directory which defaults to <i>/etc/audit/plugins.d</i>. This can be controlled by a auditd.conf config option <b>plugin_dir</b> if the admin wished to locate plugins somewhere else. But auditd will install its plugins in the default location.</p>
<p>The plugin directory will be scanned and every plugin that is active will be started. If the plugin has a problem and exits, it will be started a maximum of <b>max_restarts</b> times as found in auditd.conf.</p>
<p>Configuration files must be regular files that do not begin with a '.' character, contain at most one '.' character, and have a '.conf' suffix. Files that do not meet these criteria will be skipped. Config file options are given one per line with an equal sign between the keyword and its value. The available options are as follows:</p>

<dl> 
<dt><i>active</i></dt> 
<dd>The options for this are <i>yes</i> or <i>no.</i></dd> 
<dt><i>path</i></dt> 
<dd>This is the absolute path to the plugin executable. In the case of internal plugins, it would be the name of the plugin.</dd> 
<dt><i>type</i></dt> 
<dd>This tells the dispatcher how the plugin wants to be run. There is only one valid option, <i>always</i> , which means the plugin is external and should always be run. The default is always since there are no more builtin plugins.</dd> 
<dt><i>args</i></dt> 
<dd>This allows you to pass arguments to the child program. Generally plugins do not take arguments and have their own config file that instructs them how they should be configured. At the moment, there is a limit of 2 args.</dd> 
<dt><i>format</i></dt> 
<dd>The valid options for this are <i>binary</i> and <i>string.</i> <i>Binary</i> passes the data exactly as the audit event dispatcher gets it from the audit daemon. The <i>string</i> option tells the dispatcher to completely change the event into a string suitable for parsing with the audit parsing library. The default value is <i>string.</i>  </dd>
</dl> <h2>NOTE</h2>
<p>auditd has an internal queue to hold events for plugins. (See the <i>q_depth</i> setting in <i>auditd.conf</i>.) Plugins have to watch for and dequeue events as fast as possible and queue them internally if they can't be immediately processed. If the plugin is not able to dequeue records, the auditd internal queue will get filled. At any time, as root, you can run the following to check auditd's metrics:</p>
<p>auditctl --signal cont ; sleep 1 ; cat /run/audit/auditd.state</p>
<p>Plugins using <b>libauplugin</b> can retrieve their own queue metrics with <b>auplugin_queue_depth</b>, <b>auplugin_queue_max_depth</b>, and <b>auplugin_queue_overflow</b>. The <b>auplugin_register_stats_callback</b> function allows reporting these values from a signal handler.</p>
<p>If auditd's internal queue fills, it cannot dequeue any events from the kernel backlog. If the kernel's backlog fills, it looks at the value of backlog_wait_time to delay all processes that generate an event to see if there is eventually room to add the event. This will likely be noticed as slowing down various processes on the machine. The kernel's audit subsystem can be checked by running:</p>
<p>auditctl -s</p>
<p>When tuning the audit system's performance, you'd want to check both kernel and auditd metrics and adjust accordingly.</p>
 <h2>NOTES FOR DEVELOPERS</h2>
<p>When the audit daemon starts your plugin, you will be running as root. If you do not need root privileges, you should change uid/gid to lower chances of being a target for exploit. If you need to retain capabilities, using <b>libcap-ng</b> is the simplest way.</p>
<p>Your environment is not going to be clean. You are inheriting many attributes from auditd itself. You will need to adjust your <b>signal mask</b>, <b>sigaction</b>, <b>umask</b>, and <b>environmental variables</b>. Look at the auditd man page to see which signals auditd used. Plugins are expected to handle <b>SIGTERM</b> and <b>SIGHUP</b>. You will also inherit the resource limits of auditd. Note that some of these resource limits, such as maximum number of open descriptors, are controlled by systemd. You also inherit auditd's nice value. You might want to adjust that to be sure to keep up with incoming audit events.</p>
<p>Auditd will send events to the plugin on it's <b>stdin</b>. The plugin has to keep this descriptor empty so that events don't back up. If you do significant processing of each event, you should add an internal queue to your design in order to keep events flowing. The <b>auparse_feed</b> function is the preferred way to examine whole events if you need to analyze the contents of the events.</p>
 <h2>FILES</h2>
<p>/etc/auditd/auditd.conf /etc/audit/plugins.d</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-auditd-conf/">auditd.conf</a></b>(5), <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8), <b><a href="/docs/linux/man/2-execve/">execve</a>(2),</b> <b><a href="/docs/linux/man/3-auparse_feed/">auparse_feed</a>(3).</b></p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
