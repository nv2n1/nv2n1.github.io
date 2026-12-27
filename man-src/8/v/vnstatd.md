---
title: "vnstatd(8)"
name: "vnstatd"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vnstatd/"
description: "vnstatd – daemon based database updating for vnStat"
---

<p>vnstatd – daemon based database updating for vnStat</p>
 <h2>SYNOPSIS</h2>
<pre><code>vnstatd [-Ddnpstv?] [--alwaysadd [mode]] [--config file] [--daemon] [--debug] [-g group] [--group group] [--help] [--initdb] [--noadd] [--nodaemon] [--noremove] [--pidfile file] [--startempty] [--sync] [--timestamp] [--u user] [--user user] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of <b>vnstatd</b> is to provide a flexible and robust way for gathering data to the database that <b><a href="/docs/linux/man/1-vnstat/">vnstat</a></b>(1) uses. The availability of each interface is automatically tracked which removes the need for additional scripts to be implemented and called when an interface comes online or goes offline.</p>
<p><b>vnstatd</b> is the command for starting the daemon. The daemon can either fork itself to run as a background process or stay attached to the terminal. It supports logging directly to terminal, to a user selectable file or using syslog.</p>
<p>Once started, the daemon will read <b><a href="/docs/linux/man/5-vnstat-conf/">vnstat.conf</a></b>(5) if available and then check if there is a database present in the database directory that has been specified in the configuration file. By default, if no database is found, a database will be created during startup with entries for all available interfaces excluding pseudo interfaces lo, lo0 and sit0. This automatic database entry creation behaviour can be disabled using the <b>--noadd</b> option. Alternatively, the <b>--alwaysadd</b> option can be used to instruct the daemon to create new database entries whenever interfaces not currently in the databases become visible. By default, unless the <b>--startempty</b> option is used, the daemon will not stay running if no interfaces are discovered during startup and the database contains no interfaces.</p>
<p>The daemon will proceed to track the availability of monitored interfaces, process the interface traffic statistics and write new values to the database at a configured interval. As a result, the daemon ends up spending most of the time sleeping between updates. New interfaces added to the database will be automatically picked up for monitoring without the daemon needing to be notified.</p>
<p>When the <b>UseUTC</b> configuration option isn't enabled, data is stored in the database using local time based on the daemon's execution environment when the configuration option isn't enabled. Any changes in the system clock or the system timezone configuration will result in data being inserted according to the new local time without any recalculation being done for already stored data. The daemon and the database in essence aren't aware of the used timezone or possible daylight saving time and cannot be configured to offset the timestamps to any direction. If a system clock or system timezone change or daylight saving time observation ending results in an already seen time period to repeat then the existing database values get incremented with the new data.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--alwaysadd </b><i>[mode]</i></dt> 
<dd>Enable automatic creation of new database entries for interfaces not currently in the database even if the database file already exists when the daemon is started. New database entries will also get created for new interfaces seen while the daemon is running. Pseudo interfaces lo, lo0 and sit0 are always excluded from getting added. Using the option without <i>mode</i> defined or with <i>mode</i> set to 1 will enable the feature. Setting <i>mode</i> to 0 will disable the feature. This command line option overrides the <b>AlwaysAddNewInterfaces</b> configuration option when used.  </dd> 
<dt><b>--config </b><i>file</i></dt> 
<dd>Use <i>file</i> as configuration file instead of using automatic configuration file search functionality.  </dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Fork process to background and run as a daemon.  </dd> 
<dt><b>-D, --debug</b></dt> 
<dd>Provide additional output for debug purposes. The process will stay attached to the terminal for output.  </dd> 
<dt><b>-g, --group </b><i>group</i></dt> 
<dd>Set daemon process group to <i>group</i> during startup. <i>group</i> can be either the name of the group or a numerical group id. This option can only be used when the process is started as root.  </dd> 
<dt><b>--initdb</b></dt> 
<dd>Create a new database, import data from found legacy databases if <b>--noadd</b> option isn't used and exit without creating database entries for available interfaces if no legacy data was imported. If the database already exists then access to it is only verified. The daemon will not stay running when this option is used. This option cannot be used in combination with <b>-d, --daemon</b>, <b>-n, --nodaemon</b> or <b>--startempty</b>.  </dd> 
<dt><b>--noadd</b></dt> 
<dd>When used in combination with <b>-d, --daemon</b> or <b>-n, --nodaemon</b>, disable the automatic creation of new database entries for all currently available interfaces when the daemon is started with no existing database or with a database containing zero interfaces. The daemon will still create an empty database if one doesn't already exist. Pseudo interfaces lo, lo0 and sit0 are always excluded from getting added regardless of this option.  </dd>
<dd>When used in combination with <b>--initdb</b>, create only an empty database if one doesn't already exist without importing data from possible legacy databases and exit.  </dd></dl>
<dl> 
<dt><b>-n, --nodaemon</b></dt> 
<dd>Stay in foreground attached to the current terminal and start the update process.  </dd> 
<dt><b>--noremove</b></dt> 
<dd>Disable automatic removal of interfaces from database that aren't currently visible and haven't seen any traffic.  </dd> 
<dt><b>-p, --pidfile </b><i>file</i></dt> 
<dd>Write the process id to <i>file</i> and use it for locking so that another instance of the daemon cannot be started if the same <i>file</i> is specified. This option has no effect if used in combination with <b>-n, --nodaemon</b>.  </dd> 
<dt><b>--startempty</b></dt> 
<dd>Start even when no interfaces were discovered and the database is empty. Results in the daemon staying running and waiting for interfaces to be added to the database or found if <b>--alwaysadd</b> option has also been used. This option cannot be used in combination with <b>--initdb</b>.  </dd> 
<dt><b>-s, --sync</b></dt> 
<dd>Synchronize internal counters in the database with interface counters for all available interfaces before starting traffic monitoring. Use this option if the traffic between the previous shutdown and the current startup of the daemon needs to be ignored. This option isn't required in normal use because the daemon will automatically synchronize the internal counters after a system reboot, if enough time has passed since the daemon was previously running or if the internal counters are clearly out of sync.  </dd> 
<dt><b>-t, --timestamp</b></dt> 
<dd>Add a timestamp to the beginning of every print from the daemon when the process is running in the foreground attached to a terminal after having been started with the <b>-n, --nodaemon</b> option.  </dd> 
<dt><b>-u, --user </b><i>user</i></dt> 
<dd>Set daemon process user to <i>user</i> during startup. <i>user</i> can be either the login of the user or a numerical user id. This option can only be used when the process is started as root.  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show current version of the daemon executable.  </dd> 
<dt><b>-?, --help</b></dt> 
<dd>Show a command option summary.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>The behaviour of the daemon is configured mainly using the configuration keywords <b>UpdateInterval, PollInterval</b> and <b>SaveInterval</b> in the configuration file.</p>

<p><b>UpdateInterval</b> defines in seconds how often the interface data is fetched and updated. This is similar to the run interval for alternative cron based updating. However, the difference is that the data doesn't directly get written to disk during updates.</p>

<p><b>PollInterval</b> defines in seconds how often the list of available interfaces is checked for possible changes. The minimum value is 2 seconds and the maximum 60 seconds. <b>PollInterval</b> also defines the resolution for other intervals.</p>

<p><b>SaveInterval</b> defines in minutes how often cached interface data is written to disk. A write can only occur during the updating of interface data. Therefore, the value should be a multiple of <b>UpdateInterval</b> with a maximum value of 60 minutes.</p>

<p>The default values of <b>UpdateInterval</b> 30, <b>SaveInterval</b> 5 and <b>PollInterval</b> 5 are usually suitable for most systems and provide a similar behaviour as cron based updating does but with a better resolution for interface changes and fast interfaces.</p>

<p>For embedded and/or low power systems more tuned configurations are possible. In such cases if the interfaces are mostly static the <b>PollInterval</b> can be increased to around 10-30 seconds and <b>UpdateInterval</b> set to 60 seconds. Higher values up to 300 seconds are possible if the interface speed is 10 Mbit or less. <b>SaveInterval</b> can be increased for example to 15, 30 or even 60 minutes depending on how often the data needs to be viewed.</p>
 <h2>SIGNALS</h2>
<p>The daemon is listening to signals <b>SIGHUP, SIGINT</b> and <b>SIGTERM.</b> Sending the <b>SIGHUP</b> signal to the daemon will cause cached data to be written to disk, a rescan of the database directory and a reload of settings from the configuration file. However, the pid file location will not be changed even if it's configuration setting has been modified.</p>

<p><b>SIGTERM</b> and <b>SIGINT</b> signals will cause the daemon to write all cached data to disk and then exit.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/var/lib/vnstat/</i></dt> 
<dd>Default database directory.  </dd> 
<dt><i>/etc/vnstat.conf</i></dt> 
<dd>Config file that will be used unless <i>$HOME/.vnstatrc</i> exists. See the configuration chapter and <b><a href="/docs/linux/man/5-vnstat-conf/">vnstat.conf</a></b>(5) for more information.  </dd> 
<dt><i>/var/log/vnstat/vnstat.log</i></dt> 
<dd>Log file that will be used if logging to file is enable and no other file is specified in the config file.  </dd> 
<dt><i>/run/vnstat/vnstat.pid</i></dt> 
<dd>File used for storing the process id when running as a background process and if no other file is specified in the configuration file or using the command line parameter.  </dd>
</dl> <h2>RESTRICTIONS</h2>
<p>Updates need to be executed at least as often as it is possible for the interface to generate enough traffic to overflow the kernel interface traffic counter. Otherwise, it is possible that some traffic won't be seen. With 32-bit interface traffic counters, the maximum time between two updates depends on how fast the interface can transfer 4 GiB. Note that there is no guarantee that a 64-bit kernel has 64-bit interface traffic counters for all interfaces. Calculated theoretical times are:</p> <table> <tr> <td>10 Mbit: 54 minutes</td> </tr> <tr> <td>100 Mbit: 5 minutes</td> </tr> <tr> <td>1000 Mbit: 30 seconds</td> </tr>
</table><p>Virtual and aliased interfaces cannot be monitored because the kernel doesn't provide traffic information for that type of interfaces. Such interfaces are usually named eth0:0, eth0:1, eth0:2 etc. where eth0 is the actual interface being aliased.</p> <h2>AUTHOR</h2>
<p>Teemu Toivola &lt;tst at iki dot fi&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vnstat/">vnstat</a></b>(1), <b><a href="/docs/linux/man/1-vnstati/">vnstati</a></b>(1), <b><a href="/docs/linux/man/5-vnstat-conf/">vnstat.conf</a></b>(5), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
