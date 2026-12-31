---
title: "syslog-ng(8)"
name: "syslog-ng"
section: "8"
letter: "s"
url: "/docs/linux/man/8-syslog-ng/"
description: "syslog-ng – syslog-ng system logger application"
---

<p>syslog-ng – syslog-ng system logger application</p> <h2>SYNOPSIS</h2>
<pre><code>syslog-ng [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page is only an abstract, for the complete documentation of syslog-ng, see <b></b><b>The Administrator Guide</b>[1] or <b>the official syslog-ng website</b>[2].</p>
<p>The application is a flexible and highly scalable system logging application. Typically, syslog-ng is used to manage log messages and implement centralized logging, where the aim is to collect the log messages of several devices on a single, central log server. The different devices - called syslog-ng clients - all run syslog-ng, and collect the log messages from the various applications, files, and other <i>sources</i>. The clients send all important log messages to the remote syslog-ng server, where the server sorts and stores them.</p> <h2>OPTIONS</h2>
<p><b>--caps</b></p>
<p>Run process with the specified POSIX capability flags.</p>
<p>•If the <i>--no-caps</i> option is not set, and the host supports CAP_SYSLOG, uses the following capabilities: &quot;cap_net_bind_service, cap_net_broadcast, cap_net_raw, cap_dac_read_search, cap_dac_override, cap_chown, cap_fowner=p cap_syslog=ep&quot;</p>

<p>•If the <i>--no-caps</i> option is not set, and the host does not support CAP_SYSLOG, uses the following capabilities: &quot;cap_net_bind_service, cap_net_broadcast, cap_net_raw,cap_dac_read_search, cap_dac_override, cap_chown, cap_fowner=p cap_sys_admin=ep&quot;</p>
<p>For example:</p>
 <pre>/usr/sbin/syslog-ng -Fv --caps cap_sys_admin,cap_chown,cap_dac_override,cap_net_bind_service,cap_fowner=pi</pre> <p>Note that the capabilities are not case sensitive, the following command is also good: <b> /usr/sbin/syslog-ng -Fv --caps CAP_SYS_ADMIN,CAP_CHOWN,CAP_DAC_OVERRIDE,CAP_NET_BIND_SERVICE,CAP_FOWNER=pi</b></p>
<p>For details on the capability flags, see the following man pages: <a href="/docs/linux/man/3-cap_from_text/">cap_from_text</a>(3) and <a href="/docs/linux/man/7-capabilities/">capabilities</a>(7)</p> <p><b>--cfgfile &lt;file&gt;</b> or <b>-f &lt;file&gt;</b></p>
<p>Use the specified configuration file.</p>
<p><b>--chroot &lt;dir&gt;</b> or <b>-C &lt;dir&gt;</b></p>
<p>Change root to the specified directory. The configuration file is read after chrooting so, the configuration file must be available within the chroot. That way it is also possible to reload the syslog-ng configuration after chrooting. However, note that the <i>--user</i> and <i>--group</i> options are resolved before chrooting.</p>
<p><b>--control &lt;file&gt; </b> or <b>-c &lt;file&gt;</b></p>
<p>Set the location of the syslog-ng control socket. Default value: /var/lib/syslog-ng/syslog-ng.ctl</p>
<p><b>--debug</b> or <b>-d</b></p>
<p>Start syslog-ng in debug mode.</p>
<p><b>--enable-core</b></p>
<p>Enable syslog-ng to write core files in case of a crash to help support and debugging.</p>
<p><b>--fd-limit &lt;number&gt;</b></p>
<p>Set the minimal number of required file descriptors (fd-s). This sets how many files syslog-ng can keep open simultaneously. Default value: <i>4096</i>. Note that this does not override the global ulimit setting of the host.</p>
<p><b>--foreground</b> or <b>-F</b></p>
<p>Do not daemonize, run in the foreground. When running in the foreground, starts from the current directory (<b>$CWD</b>) so it can create core files (normally, starts from $PREFIX/var).</p>
<p><b>--group &lt;group&gt;</b> or <b>-g &lt;group&gt;</b></p>
<p>Switch to the specified group after initializing the configuration file.</p>
<p><b>--help</b> or <b>-h</b></p>
<p>Display a brief help message.</p>
<p><b>--module-registry</b></p>
<p>Display the list and description of the available modules. Available only in and later.</p>
<p><b>--no-caps</b></p>
<p>Run syslog-ng as root, without capability-support. This is the default behavior. On Linux, it is possible to run syslog-ng as non-root with capability-support if syslog-ng was compiled with the <i>--enable-linux-caps</i> option enabled. (Execute <b>syslog-ng --version</b> to display the list of enabled build parameters.)</p><p>To run with specific capabilities, use the <i>--caps</i> option.</p> <p><b>--persist-file &lt;persist-file&gt;</b> or <b>-R &lt;persist-file&gt;</b></p>
<p>Set the path and name of the syslog-ng.persist file where the persistent options and data are stored.</p>
<p><b>--pidfile &lt;pidfile&gt;</b> or <b>-p &lt;pidfile&gt;</b></p>
<p>Set path to the PID file where the pid of the main process is stored.</p>
<p><b>--preprocess-into &lt;output-file&gt;</b></p>
<p>After processing the configuration file and resolving included files and variables, write the resulting configuration into the specified output file. Available only in and later.</p>
<p><b>--process-mode &lt;mode&gt;</b></p>
<p>Sets how to run syslog-ng: in the <i>foreground</i> (mainly used for debugging), in the <i>background</i> as a daemon, or in <i>safe-background</i> mode. By default, syslog-ng runs in <i>safe-background</i> mode. This mode creates a supervisor process called <i>supervising syslog-ng</i> , that restarts syslog-ng if it crashes.</p>
<p><b>--stderr</b> or <b>-e</b></p>
<p>Log internal messages of syslog-ng to stderr. Mainly used for debugging purposes in conjunction with the <i>--foreground</i> option. If not specified, syslog-ng will log such messages to its internal source.</p>
<p><b>--syntax-only</b> or <b>-s</b></p>
<p>Verify that the configuration file is syntactically correct and exit.</p>
<p><b>--user &lt;user&gt;</b> or <b>-u &lt;user&gt;</b></p>
<p>Switch to the specified user after initializing the configuration file (and optionally chrooting). Note that it is not possible to reload the syslog-ng configuration if the specified user has no privilege to create the /dev/log file.</p>
<p><b>--verbose</b> or <b>-v</b></p>
<p>Enable verbose logging used to troubleshoot syslog-ng.</p>
<p><b>--version</b> or <b>-V</b></p>
<p>Display version number and compilation information, and also the list and short description of the available modules. For detailed description of the available modules, see the <b>--module-registry</b> option.</p>
<p><b>--worker-threads</b></p>
<p>Sets the number of worker threads can use, including the main thread. Note that certain operations in can use threads that are not limited by this option. This setting has effect only when is running in multithreaded mode. Available only in and later. See <b>The 4.8 Administrator Guide</b> for details.</p> <h2>FILES</h2>
<p>/usr/</p>
<p>/etc/syslog-ng/syslog-ng.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-syslog-ng-conf/">syslog-ng.conf</a></b>(5)</p>

<p><br/>
<b>Note</b>
</p><p>For the detailed documentation of see <b></b><b>The 4.8 Administrator Guide</b>[3]</p>
<p>If you experience any problems or need help with syslog-ng, visit the <b></b><b>syslog-ng mailing list</b>[4].</p>
<p>For news and notifications about of syslog-ng, visit the <b></b><b>syslog-ng blogs</b>[5].</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by the Balabit Documentation Team &lt;documentation@balabit.com&gt;.</p>  <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>The Administrator Guide</b></dd>
</dl>
<p>https://www.balabit.com/support/documentation/</p>
<dl> 
<dt> 2.</dt> 
<dd>the official syslog-ng website</dd>
</dl>
<p>https://www.balabit.com/log-management</p>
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
