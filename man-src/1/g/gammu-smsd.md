---

title: "gammu-smsd(1)"
name: "gammu-smsd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gammu-smsd/"
description: "gammu-smsd – SMS daemon for Gammu"
---

<p>gammu-smsd – SMS daemon for Gammu</p> <h2>SYNOPSIS</h2>
<pre><code>gammu-smsd [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gammu-smsd</b> command.</p>
<p><b>gammu-smsd</b> is a program that periodically scans GSM modem for received messages, stores them in defined storage and also sends messages enqueued in this storage.</p>
<p>The daemon can reload configuration file after sending hangup signal (SIGHUP) and properly terminates itself on SIGINT and SIGTERM.</p>
<p>Program accepts following options (please note that long options might be not accepted on some platforms):</p> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Shows help.</dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Shows version information and compiled in features.</dd>
</dl><dl> 
<dt><b>-c, --config=file</b></dt> 
<dd>Configuration file to use, default is /etc/gammu-smsdrc, on Windows there is no default and configuration file path has to be always specified. <p>If you run SMSD as a system daemon (or service), it is recommended to use absolute path to configuration file as startup directory might be different than you expect.</p> <p>See SMSD Configuration File for configuration file documentation.</p> </dd>
</dl><dl> 
<dt><b>-p, --pid=file</b></dt> 
<dd>Lock file for storing pid, empty for no locking. Not supported on Windows.</dd>
</dl><dl> 
<dt><b>-U, --user=user</b></dt> 
<dd>Drop daemon privileges to chosen user after starting.</dd>
</dl><dl> 
<dt><b>-G, --group=group</b></dt> 
<dd>Drop daemon privileges to chosen group after starting.</dd>
</dl><dl> 
<dt><b>-d, --daemon</b></dt> 
<dd>Daemonize program on startup. Not supported on Windows.</dd>
</dl><dl> 
<dt><b>-i, --install-service</b></dt> 
<dd>Installs SMSD as a Windows service.</dd>
</dl><dl> 
<dt><b>-u, --uninstall-service</b></dt> 
<dd>Uninstalls SMSD as a Windows service.</dd>
</dl><dl> 
<dt><b>-s, --start-service</b></dt> 
<dd>Starts SMSD Windows service.</dd>
</dl><dl> 
<dt><b>-k, --stop-service</b></dt> 
<dd>Stops SMSD Windows service.</dd>
</dl><dl> 
<dt><b>-f, --max-failures=count</b></dt> 
<dd>Terminate after defined number of failures. Use 0 to not terminate (this is default).</dd>
</dl><dl> 
<dt><b>-X, --suicide=seconds</b></dt> 
<dd>Kills itself after number of seconds.</dd>
</dl><dl> 
<dt><b>-S, --run-service</b></dt> 
<dd>Runs pogram as SMSD Windows service. This should not be used manually, but only Windows Service manager should use this command.</dd>
</dl><dl> 
<dt><b>-n, --service-name=name</b></dt> 
<dd>Defines name of a Windows service. Each service requires an unique name, so if you want to run several SMSD instances, you have to name each service differently. Default is &quot;GammuSMSD&quot;.</dd>
</dl><dl> 
<dt><b>-l, --use-log</b></dt> 
<dd>Use logging as configured in config file (default).</dd>
</dl><dl> 
<dt><b>-L, --no-use-log</b></dt> 
<dd>Do not use logging as configured in config file.</dd>
</dl><dl> 
<dt><b>-e, --install-event-log</b></dt> 
<dd>Installs Windows EventLog description to registry. <p>Added in version 1.31.90.</p>  </dd>
</dl><dl> 
<dt><b>-E, --uninstall-event-log</b></dt> 
<dd>Uninstalls Windows EventLog description to registry. <p>Added in version 1.31.90.</p>  </dd>
</dl><h2>SIGNALS</h2>
<p>SMSD can be controlled using following POSIX signals (if your platform supports this):</p> <dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Reload configuration and reconnect to phone.</dd> 
<dt><b>SIGINT, SIGTERM</b></dt> 
<dd>Gracefully shutdown the daemon.</dd> 
<dt><b>SIGALRM</b></dt> 
<dd>Used internally for <b>gammu-smsd -X</b></dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Suspends SMSD operation, closing connection to phone and database.</dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>Resumes SMSD operation (after previous suspend).</dd>
</dl><p>Changed in version 1.22.91: Added support for SIGHUP.</p>

<p>Changed in version 1.22.95: Added support for SIGALRM.</p>

<p>Changed in version 1.31.90: Added support for SIGUSR1 and SIGUSR2.</p>
 <h2>EXAMPLES</h2> <h3>Linux/Unix Examples</h3>
<p>Start SMSD as a daemon on Linux:</p> 
<pre>gammu-smsd --config /etc/gammu-smsdrc --pid /var/run/gammu-smsd.pid --daemon
</pre>
<p>Start SMSD as a daemon on Linux with reduced privileges:</p> 
<pre>gammu-smsd --config /etc/gammu-smsdrc --pid /var/run/gammu-smsd.pid --daemon --user gammu --group gammu
</pre>
<h3>SMSD as a system wide daemon</h3>
<p>To use SMSD as a daemon, you might want to use init script which is shipped with Gammu in contrib/init directory. It is not installed by default, either install it manually or check INSTALL file for instructions.</p>
<p>Under Windows 7 you might need to disable UAC (user account control) before you will be able to install SMSD service.</p> <h3>Windows Service Examples</h3>
<p>Install Gammu SMSD Windows service:</p> 
<pre>gammu-smsd.exe -c c:\Gammu\smsdrc -i
</pre>
<p>Install two instances of SMSD Windows service:</p> 
<pre>gammu-smsd.exe -c c:\Gammu\smsdrc-1 -n Gammu-first-phone -i
gammu-smsd.exe -c c:\Gammu\smsdrc-2 -n Gammu-second-phone -i
</pre>
<p>To uninstall a Windows service:</p> 
<pre>gammu-smsd.exe -u
</pre>
<h3>Troubleshooting Windows Service</h3>
<p>If Gammu fails to start as a Windows service (you will usually get &quot;Error 1053: The service did not respond to the start or control request in a timely fashion&quot;), first check your SMSD logs. If they do not contain any useful hint, try starting SMSD manually with exactly same parameters as you installed the service (without -i).</p>
<p>For example the command line can look like:</p> 
<pre>gammu-smsd.exe -c smsdrc
</pre>
<p>You now should be able to get errors from SMSD even if it fails to start as a service.</p> <h3>Invoking Gammu and suspending SMSD</h3>
<p>As you can not run Gammu and Gammu SMSD at same time on single device, you can workaround this limitation by suspending SMSD temporarily using <i>SIGUSR1</i> and <i>SIGUSR2</i> signals (see also Signals):</p> 
<pre>SMSD_PID=`pidof gammu-smsd`
if [ -z &quot;$SMSD_PID&quot; ] ; then
    echo &quot;Failed to figure out SMSD PID!&quot;
else
    kill -SIGUSR1 $SMSD_PID
    gammu identify
    kill -SIGUSR2 $SMSD_PID
fi
</pre>
<p>Or even create a <i>gammu-safe</i> script:</p> 
<pre>#!/bin/bash
SMSD_PID=`pidof gammu-smsd`
if [ -z &quot;$SMSD_PID&quot; ] ; then
  gammu $@
else
  tty=$(lsof |grep -E &quot;gammu-sms\s+$SMSD_PID\s+.*/dev/tty*&quot;|awk {'print $NF'})
  kill -SIGUSR1 $SMSD_PID
  while test &quot;$(fuser $ttyfuser $tty 2&gt; /dev/null|xargs)&quot; = $SMSD_PID
  do
    sleep 1
  done
  sleep 1
  gammu $@
  kill -SIGUSR2 $SMSD_PID
  while test &quot;$(fuser $ttyfuser $tty 2&gt; /dev/null|xargs)&quot; != $SMSD_PID
  do
    sleep 1
  done
  sleep 1
fi
</pre>
<h2>KNOWN LIMITATIONS</h2>
<p>You can not use same phone by more programs in same time. However in case you did not enable locking in <b>[gammu]</b> &lt;#section-[gammu]&gt; section, it might be able to start the communication with phone from more programs. In this case neither of the programs will probably work, see Invoking Gammu and suspending SMSD for workaround.</p>
<p>There is no way to detect that SMS message is reply to another by looking at message headers. The only way to achieve this is to add some token to the message and let the user include it in the message on reply.</p> <h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
