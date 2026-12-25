---
title: "smartd(8)"
name: "smartd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smartd/"
description: "smartd – SMART Disk Monitoring Daemon"
---

<p><b>smartd</b> - SMART Disk Monitoring Daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>smartd [options]</code></pre><h2>DESCRIPTION</h2>
<p>[This man page is generated for the Linux version of smartmontools. It does not contain info specific to other platforms.]</p>
<p><b>smartd</b> is a daemon that monitors the Self-Monitoring, Analysis and Reporting Technology (SMART) system built into most ATA/SATA and SCSI/SAS hard drives and solid-state drives. The purpose of SMART is to monitor the reliability of the hard drive and predict drive failures, and to carry out different types of drive self-tests. This version of <b>smartd</b> is compatible with ACS-3, ACS-2, ATA8-ACS, ATA/ATAPI-7 and earlier standards (see <b>REFERENCES</b> below).</p>
<p><b>smartd</b> will attempt to enable SMART monitoring on ATA devices (equivalent to <b>smartctl -s on</b>) and polls these and SCSI devices every 30 minutes (configurable), logging SMART errors and changes of SMART Attributes via the SYSLOG interface. The default location for these SYSLOG notifications and warnings is system-dependent (typically <b>/var/log/messages</b> or <b>/var/log/syslog</b>). To change this default location, please see the '-l' command-line option described below.</p>
<p>In addition to logging to a file, <b>smartd</b> can also be configured to send email warnings if problems are detected. Depending upon the type of problem, you may want to run self-tests on the disk, back up the disk, replace the disk, or use a manufacturer's utility to force reallocation of bad or unreadable disk sectors. If disk problems are detected, please see the <b>smartctl</b> manual page and the <b>smartmontools</b> web page/FAQ for further guidance.</p>
<p>If you send a <b>USR1</b> signal to <b>smartd</b> it will immediately check the status of the disks, and then return to polling the disks every 30 minutes. See the '-i' option below for additional details.</p>
<p><b>smartd</b> can be configured at start-up using the configuration file <b>/etc/smartd.conf</b> (Windows: <b>EXEDIR/smartd.conf</b>). If the configuration file is subsequently modified, <b>smartd</b> can be told to re-read the configuration file by sending it a <b>HUP</b> signal, for example with the command: <br/> <b>killall -HUP smartd</b>. <br/>
</p>
<p>On startup, if <b>smartd</b> finds a syntax error in the configuration file, it will print an error message and then exit. However if <b>smartd</b> is already running, then is told with a <b>HUP</b> signal to re-read the configuration file, and then find a syntax error in this file, it will print an error message and then continue, ignoring the contents of the (faulty) configuration file, as if the <b>HUP</b> signal had never been received.</p>
<p>When <b>smartd</b> is running in debug mode, the <b>INT</b> signal (normally generated from a shell with CONTROL-C) is treated in the same way as a <b>HUP</b> signal: it makes <b>smartd</b> reload its configuration file. To exit <b>smartd</b> use CONTROL-\.</p>
<p>[Linux only] If <b>smartd</b> is started as a <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) service and 'Type=Notify' is specified in the service file, the service manager is notified after successful startup. Other state changes are reported via systemd notify STATUS messages. Notification of successful reloads (after <b>HUP</b> signal) is not supported. To detect this process start-up type, <b>smartd</b> checks whether the environment variable 'NOTIFY_SOCKET' is set. Note that it is required to set the '-n' ('--nofork') option in the 'ExecStart=/usr/sbin/smartd' command line if 'Type=Notify' is used.</p>
<p>On startup, in the absence of the configuration file <b>/etc/smartd.conf</b>, the <b>smartd</b> daemon first scans for all devices that support SMART. The scanning is done as follows:</p>
<dl> 
<dt><b>LINUX:</b></dt> 
<dd>Examine all entries <b>&quot;/dev/hd[a-t]&quot;</b> for IDE/ATA devices, and <b>&quot;/dev/sd[a-z]&quot;</b>, <b>&quot;/dev/sd[a-z][a-z]&quot;</b> for ATA/SATA or SCSI/SAS devices. Disks behind RAID controllers are not included. <p>If directive '-d nvme' or no '-d' directive is specified, examine all entries <b>&quot;/dev/nvme[0-99]&quot;</b> for NVMe devices.</p> </dd>
</dl>
<p><b>smartd</b> then monitors for <i>all</i> possible SMART errors (corresponding to the '-a' Directive in the configuration file; see the <b><a href="/docs/linux/man/5-smartd-conf/">smartd.conf</a></b>(5) man page).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A PREFIX, --attributelog=PREFIX</b></dt> 
<dd>Writes drive attribute information to files <br/> 'PREFIX''MODEL-SERIAL[-NSID].PRT.csv'. <br/> PREFIX specifies the destination directory if it includes a trailing slash. Otherwise its last path component specifies the prefix of the filename. The path must be absolute, except if debug mode is enabled. MODEL and SERIAL are build from drive identify information, invalid characters are replaced by underline. NSID is the NVMe namespace id if an individual namespace is addressed. PRT is one of 'ata', 'scsi' or 'nvme'. <p>If this option is not specified, attribute information is written to files <br/> '/var/lib/smartmontools/attrlog.MODEL-SERIAL[-NSID].PRT.csv'. <br/> If '-' is specified as the argument, attribute log files are disabled.</p> <p>At each check cycle, attributes are logged as a line of tab separated tuples which consists of semicolon separated names or values. Each line is led by a date string of the form &quot;yyyy-mm-dd HH:MM:SS&quot; (in local time). The remaining part is protocol-specific: <br/> [ATA] Writes ATA SMART attributes as &quot;id;normalized-value;raw-value;&quot;. <br/> [SCSI] Writes SCSI error counters and temperature as &quot;name;value;&quot;. <br/> [NVMe: NEW EXPERIMENTAL SMARTD 7.5 FEATURE] Writes NVMe SMART/Health information as &quot;name;value;&quot;.</p> </dd> 
<dt><b>-B [+]FILE, --drivedb=[+]FILE</b></dt> 
<dd>[ATA only] Read the drive database from FILE. The new database replaces the built in database by default. If '+' is specified, then the new entries prepend the built in entries. Please see the <b><a href="/docs/linux/man/8-smartctl/">smartctl</a></b>(8) man page for further details.</dd> 
<dt><b>-c FILE, --configfile=FILE</b></dt> 
<dd>Read <b>smartd</b> configuration Directives from FILE, instead of from the default location <b>/etc/smartd.conf</b> (Windows: <b>EXEDIR/smartd.conf</b>). If FILE does <b>not</b> exist, then <b>smartd</b> will print an error message and exit with nonzero status. Thus, '-c /etc/smartd.conf' can be used to verify the existence of the default configuration file. <p>By using '-' for FILE, the configuration is read from standard input. This is useful for commands like: <br/> <b>echo /dev/sdb -m user@home -M test | smartd -c - -q onecheck</b> <br/> to perform quick and simple checks without a configuration file.</p> </dd> 
<dt><b>-C, --capabilities[=mail]</b></dt> 
<dd>[Linux only] Use libcap-ng to drop unneeded Linux process <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7). The following capabilities are kept in the effective and permissive sets: CAP_SYS_ADMIN, CAP_SYS_RAWIO, CAP_MKNOD. If the '-u, --warn_as_user' option (see below) is used with a non-privileged user or group, the following capabilities are also kept: CAP_SETGID, CAP_SETUID. The capability bounding set is cleared. It depends on the local MTA whether mail could be send from a root process with all capabilities dropped. It works with the <b>postfix</b> MTA. <p>If '--capabilities=mail' is specified, the following capabilities are added to the bounding set: CAP_SETGID, CAP_SETUID, CAP_CHOWN, CAP_FOWNER, CAP_DAC_OVERRIDE. This allows one to send mail with the <b>exim</b> MTA.</p> </dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Runs <b>smartd</b> in &quot;debug&quot; mode. In this mode, it displays status information to STDOUT rather than logging it to SYSLOG and does not <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) into the background and detach from the controlling terminal. In this mode, <b>smartd</b> also prints more verbose information about what it is doing than when operating in &quot;daemon&quot; mode. In this mode, the <b>INT</b> signal (normally generated from a terminal with CONTROL-C) makes <b>smartd</b> reload its configuration file. Please use CONTROL-\ to exit</dd> 
<dt><b>-D, --showdirectives</b></dt> 
<dd>Prints a list (to STDOUT) of all the possible Directives which may appear in the configuration file /etc/smartd.conf, and then exits. These Directives are described in the <b><a href="/docs/linux/man/5-smartd-conf/">smartd.conf</a></b>(5) man page. They may appear in the configuration file following the device name.</dd> 
<dt><b>-h, --help, --usage</b></dt> 
<dd>Prints usage message to STDOUT and exits.</dd> 
<dt><b>-i N, --interval=N</b></dt> 
<dd>Sets the interval between disk checks to <i>N</i> seconds, where <i>N</i> is a decimal integer. The minimum allowed value is ten and the maximum is the largest positive integer that can be represented on your system (often 2^31-1). The default is 1800 seconds. The interval could be overridden with the '-c i=N' directive, see <b><a href="/docs/linux/man/5-smartd-conf/">smartd.conf</a></b>(5) man page. <p>Note that the superuser can make <b>smartd</b> check the status of the disks at any time by sending it the <b>SIGUSR1</b> signal, for example with the command: <br/> <b>kill -SIGUSR1 &lt;pid&gt;</b> <br/> where <b>&lt;pid&gt;</b> is the process id number of <b>smartd</b>. One may also use: <br/> <b>killall -USR1 smartd</b> <br/> for the same purpose.</p> </dd> 
<dt><b>-l FACILITY, --logfacility=FACILITY</b></dt> 
<dd>Uses syslog facility FACILITY to log the messages from <b>smartd</b>. Here FACILITY is one of <i>local0</i>, <i>local1</i>, ..., <i>local7</i>, or <i>daemon</i> [default]. If this command-line option is not used, then by default messages from <b>smartd</b> are logged to the facility <i>daemon</i>. <p>If you would like to have <b>smartd</b> messages logged somewhere other than the default location, include (for example) '-l local3' in its start up argument list. Tell the syslog daemon to log all messages from facility <b>local3</b> to (for example) '/var/log/smartd.log'.</p> <p>For more detailed information, please refer to the man pages for the local syslog daemon, typically <b>syslogd</b>(8), <b><a href="/docs/linux/man/8-syslog-ng/">syslog-ng</a></b>(8) or <b><a href="/docs/linux/man/8-rsyslogd/">rsyslogd</a></b>(8).</p> </dd> 
<dt><b>-n, --no-fork</b></dt> 
<dd>Do not fork into background; this is useful when executed from modern init methods like initng, minit, supervise or systemd.</dd> 
<dt><b>-p NAME, --pidfile=NAME</b></dt> 
<dd>Writes pidfile <i>NAME</i> containing the <b>smartd</b> Process ID number (PID). To avoid symlink attacks make sure the directory to which pidfile is written is only writable for root. Without this option, or if the --debug option is given, no PID file is written on startup. If <b>smartd</b> is killed with a maskable signal then the pidfile is removed.</dd> 
<dt><b>-q WHEN, --quit=WHEN</b></dt> 
<dd>Specifies when, if ever, <b>smartd</b> should exit. The valid arguments are to this option are: <p><i>nodev</i> - Exit if there are no devices to monitor, or if any errors are found at startup in the configuration file. This is the default.</p> <p><i>errors</i> - Exit if there are no devices to monitor, or if any errors are found in the configuration file /etc/smartd.conf at startup or whenever it is reloaded.</p> <p><i>nodevstartup</i> - Exit if there are no devices to monitor at startup. But continue to run if no devices are found whenever the configuration file is reloaded.</p> <p><i>never</i> - Only exit if a fatal error occurs (no remaining system memory, invalid command line arguments). In this mode, even if there are no devices to monitor, or if the configuration file <b>/etc/smartd.conf</b> has errors, <b>smartd</b> will continue to run, waiting to load a configuration file listing valid devices.</p> <p><i>nodev0</i> - Same as 'nodev', except that the exit status is 0 if there are no devices to monitor.</p> <p><i>nodev0startup</i> - Same as 'nodevstartup', except that the exit status is 0 if there are no devices to monitor.</p> <p><i>errors,nodev0</i> - Same as 'errors', except that the exit status is 0 if there are no devices to monitor.</p> <p><i>onecheck</i> - Start <b>smartd</b> in debug mode, then register devices, then check device's SMART status once, and then exit with zero exit status if all of these steps worked correctly.</p> <p>This last option is intended for 'distribution-writers' who want to create automated scripts to determine whether or not to automatically start up <b>smartd</b> after installing smartmontools. After starting <b>smartd</b> with this command-line option, the distribution's install scripts should wait a reasonable length of time (say ten seconds). If <b>smartd</b> has not exited with zero status by that time, the script should send <b>smartd</b> a SIGTERM or SIGKILL and assume that <b>smartd</b> will not operate correctly on the host. Conversely, if <b>smartd</b> exits with zero status, then it is safe to run <b>smartd</b> in normal daemon mode. If <b>smartd</b> is unable to monitor any devices or encounters other problems then it will return with non-zero exit status.</p> <p><i>showtests</i> - Start <b>smartd</b> in debug mode, then register devices, then write a list of future scheduled self tests to stdout, and then exit with zero exit status if all of these steps worked correctly. Device's SMART status is not checked.</p> <p>This option is intended to test whether the '-s REGEX' directives in smartd.conf will have the desired effect. The output lists the next test schedules, limited to 5 tests per type and device. This is followed by a summary of all tests of each device within the next 90 days.</p> </dd> 
<dt><b>-r TYPE, --report=TYPE</b></dt> 
<dd>Intended primarily to help <b>smartmontools</b> developers understand the behavior of <b>smartmontools</b> on non-conforming or poorly-conforming hardware. This option reports details of <b>smartd</b> transactions with the device. The option can be used multiple times. When used just once, it shows a record of the ioctl() transactions with the device. When used more than once, the detail of these ioctl() transactions are reported in greater detail. The valid arguments to this option are: <p><i>ioctl</i> - report all ioctl() transactions.</p> <p><i>ataioctl</i> - report only ioctl() transactions with ATA devices.</p> <p><i>scsiioctl</i> - report only ioctl() transactions with SCSI devices.</p> <p><i>nvmeioctl</i> - report only ioctl() transactions with NVMe devices.</p> <p>Any argument may include a positive integer to specify the level of detail that should be reported. The argument should be followed by a comma then the integer with no spaces. For example, <i>ataioctl,2</i> The default level is 1, so '-r ataioctl,1' and '-r ataioctl' are equivalent.</p> </dd> 
<dt><b>-s PREFIX, --savestates=PREFIX</b></dt> 
<dd>Reads/writes <b>smartd</b> state information from/to files <br/> 'PREFIX''MODEL-SERIAL[-NSID].PRT.state'. <br/> For PREFIX, MODEL, SERIAL, NSID and PRT, see the '-A' option above. <p>If this option is not specified, state information is maintained in files <br/> '/var/lib/smartmontools/smartd.MODEL-SERIAL[-NSID].PRT.state'. <br/> If '-' is specified as the argument, state files are disabled.</p> <p>The state information files preserve various information across smartd restarts, for example: SMART attributes, drive min and max temperatures ('-W' directive), info about last sent warning email ('-m' directive), the time of next check of the self-test REGEXP ('-s' directive), and info about the last reported error log entries ('-l [x]error' directives).</p> <p>The state information files are read on smartd startup. The files are always (re)written after reading the configuration file, before rereading the configuration file (SIGHUP), before smartd shutdown, and after a check forced by SIGUSR1. After a normal check cycle, a file is only rewritten if an important change (which usually results in a SYSLOG output) occurred.</p> </dd> 
<dt><b>-w PATH, --warnexec=PATH</b></dt> 
<dd>Run the executable PATH instead of the default script when smartd needs to send warning messages. PATH must point to an executable binary file or script. The default script is <b>/usr/share/smartmontools/smartd_warning.sh</b>.</dd> 
<dt><b>-u USER[:GROUP], --warn-as-user=USER[:GROUP]</b></dt> 
<dd>Run the warning script as a non-privileged user instead of root. The USER and optional GROUP may be specified as numeric ids or names. If no GROUP is specified, the default group of USER is used instead. <p>If a warning occurs, a child process is created with <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2). This process closes all inherited file descriptors, connects stdio to /dev/null, changes the user and group ids, removes any supplementary group ids and then calls the <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) function from the standard library.</p> <p>If '0:0' is specified, user and group are not changed, but the remaining actions still apply.</p> <p>If '-' is specified, <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) is called directly. This is the default.</p> </dd> 
<dt><b>-V, --version, --license, --copyright</b></dt> 
<dd>Prints version, copyright, license, home page and SVN revision information for your copy of <b>smartd</b> to STDOUT and then exits.  </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>smartd</b> <br/> Runs the daemon in forked mode. This is the normal way to run <b>smartd</b>. Entries are logged to SYSLOG.</p>
<p><b>smartd -d -i 30</b> <br/> Run in foreground (debug) mode, checking the disk status every 30 seconds.</p>
<p><b>smartd -q onecheck</b> <br/> Registers devices, and checks the status of the devices exactly once. The exit status (the shell <b>$?</b> variable) will be zero if all went well, and nonzero if no devices were detected or some other problem was encountered.</p>
 <h2>CONFIGURATION</h2>
<p>The syntax of the <b><a href="/docs/linux/man/5-smartd-conf/">smartd.conf</a></b>(5) file is discussed separately.</p>
 <h2>NOTES</h2>
<p><b>smartd</b> will make log entries at loglevel <b>LOG_INFO</b> if the Normalized SMART Attribute values have changed, as reported using the <b>'-t', '-p',</b> or <b>'-u'</b> Directives. For example: <br/> <b>'Device: /dev/sda, SMART Attribute: 194 Temperature_Celsius changed from 94 to 93'</b> <br/> Note that in this message, the value given is the 'Normalized' not the 'Raw' Attribute value (the disk temperature in this case is about 22 Celsius). The <b>'-R'</b> and <b>'-r'</b> Directives modify this behavior, so that the information is printed with the Raw values as well, for example: <br/> <b>'Device: /dev/sda, SMART Attribute: 194 Temperature_Celsius changed from 94 [Raw 22] to 93 [Raw 23]'</b> <br/> Here the Raw values are the actual disk temperatures in Celsius. The way in which the Raw values are printed, and the names under which the Attributes are reported, is governed by the various <b>'-v Num,Description'</b> Directives described previously.</p>
<p>Please see the <b>smartctl</b> manual page for further explanation of the differences between Normalized and Raw Attribute values.</p>
<p><b>smartd</b> will make log entries at loglevel <b>LOG_CRIT</b> if a SMART Attribute has failed, for example: <br/> <b>'Device: /dev/sdc, Failed SMART Attribute: 5 Reallocated_Sector_Ct'</b> <br/> This loglevel is used for reporting enabled by the <b>'-H', -f', '-l selftest',</b> and <b>'-l error'</b> Directives. Entries reporting failure of SMART Prefailure Attributes should not be ignored: they mean that the disk is failing. Use the <b>smartctl</b> utility to investigate.</p>
 <h2>LOG TIMESTAMP TIMEZONE</h2>
<p>When <b>smartd</b> makes log entries, these are time-stamped. The time stamps are in the computer's local time zone, which is generally set using either the environment variable '<b>TZ</b>' or using a time-zone file such as <b>/etc/localtime</b>. You may wish to change the timezone while <b>smartd</b> is running (for example, if you carry a laptop to a new time-zone and don't reboot it). Due to a bug in the <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3) function of many unix standard C libraries, the time-zone stamps of <b>smartd</b> might not change. For some systems, <b>smartd</b> will work around this problem <i>if</i> the time-zone is set using <b>/etc/localtime</b>. The work-around <i>fails</i> if the time-zone is set using the '<b>TZ</b>' variable (or a file that it points to).</p>
 <h2>EXIT STATUS</h2>
<p>The exit status (return value) of <b>smartd</b> can have the following values:</p>
<dl> 
<dt><b>0:</b></dt> 
<dd>Daemon startup successful, or <b>smartd</b> was killed by a SIGTERM (or in debug mode, a SIGQUIT).</dd> 
<dt><b>1:</b></dt> 
<dd>Commandline did not parse.</dd> 
<dt><b>2:</b></dt> 
<dd>There was a syntax error in the config file.</dd> 
<dt><b>3:</b></dt> 
<dd>Forking the daemon failed.</dd> 
<dt><b>4:</b></dt> 
<dd>Couldn't create PID file.</dd> 
<dt><b>5:</b></dt> 
<dd>Config file does not exist (only returned in conjunction with the '-c' option).</dd> 
<dt><b>6:</b></dt> 
<dd>Config file exists, but cannot be read.</dd> 
<dt><b>8:</b></dt> 
<dd><b>smartd</b> ran out of memory during startup.</dd> 
<dt><b>10:</b></dt> 
<dd>An inconsistency was found in <b>smartd</b>'s internal data structures. This should never happen. It must be due to either a coding or compiler bug. <i>Please</i> report such failures to smartmontools developers, see REPORTING BUGS below.</dd> 
<dt><b>16:</b></dt> 
<dd>A device explicitly listed in <b>/etc/smartd.conf</b> can't be monitored.</dd> 
<dt><b>17:</b></dt> 
<dd><b>smartd</b> didn't find any devices to monitor. This could be changed to <b>0</b> (success) with one of the '-q *nodev0*' options, see above.</dd> 
<dt><b>254:</b></dt> 
<dd>When in daemon mode, <b>smartd</b> received a SIGINT or SIGQUIT. (Note that in debug mode, SIGINT has the same effect as SIGHUP, and makes <b>smartd</b> reload its configuration file. SIGQUIT has the same effect as SIGTERM and causes <b>smartd</b> to exit with zero exit status.</dd> 
<dt><b>132 and above</b></dt> 
<dd><b>smartd</b> was killed by a signal that is not explicitly listed above. The exit status is then 128 plus the signal number. For example if <b>smartd</b> is killed by SIGKILL (signal 9) then the exit status is 137.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/sbin/smartd</b></dt> 
<dd>full path of this executable.</dd> 
<dt><b>/etc/smartd.conf</b></dt> 
<dd>configuration file (see <b><a href="/docs/linux/man/5-smartd-conf/">smartd.conf</a></b>(5) man page).</dd> 
<dt><b>/usr/share/smartmontools/smartd_warning.sh</b></dt> 
<dd>script run on warnings (see '-w' option above and '-M exec' directive on <b><a href="/docs/linux/man/5-smartd-conf/">smartd.conf</a></b>(5) man page).</dd> 
<dt><b>/etc/smartmontools/smartd_warning.d/</b></dt> 
<dd>plugin directory for smartd warning script (see '-m' directive on <b><a href="/docs/linux/man/5-smartd-conf/">smartd.conf</a></b>(5) man page).</dd> 
<dt><b>/var/lib/smartmontools/drivedb/drivedb.h</b></dt> 
<dd>drive database (see '-B' option).</dd> 
<dt><b>/etc/smart_drivedb.h</b></dt> 
<dd>optional local drive database (see '-B' option).  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>Bruce Allen</b> (project initiator), <br/> <b>Christian Franke</b> (project manager, Windows port and all sort of things), <br/> <b>Douglas Gilbert</b> (SCSI subsystem), <br/> <b>Volker Kuhlmann</b> (moderator of support and database mailing list), <br/> <b>Gabriele Pohl</b> (wiki &amp; development team support), <br/> <b>Alex Samorukov</b> (FreeBSD port and more, new Trac wiki).</p>
<p>Many other individuals have made contributions and corrections, see AUTHORS, ChangeLog and repository files.</p>
<p>The first smartmontools code was derived from the smartsuite package, written by Michael Cornwell and Andre Hedrick.</p>
 <h2>REPORTING BUGS</h2>
<p>To submit a bug report, create a ticket in smartmontools wiki: <br/> &lt;<b>https://www.smartmontools.org/</b>&gt;. <br/> Alternatively send the info to the smartmontools support mailing list: <br/> &lt;<b>https://listi.jpberlin.de/mailman/listinfo/smartmontools-support</b><b>&gt;.</b></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-smartd-conf/">smartd.conf</a></b>(5), <b><a href="/docs/linux/man/8-smartctl/">smartctl</a></b>(8). <br/> <b><a href="/docs/linux/man/8-update-smart-drivedb/">update-smart-drivedb</a></b>(8). <br/> <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5).</p>
 <h2>REFERENCES</h2>
<p>Please see the following web site for more info: &lt;<b>https://www.smartmontools.org/</b>&gt;</p>
<p>An introductory article about smartmontools is <i>Monitoring Hard</i> <i>Disks with SMART</i>, by Bruce Allen, Linux Journal, January 2004, pages 74–77. See &lt;<b>https://www.linuxjournal.com/article/6983</b>&gt;.</p>
<p>If you would like to understand better how SMART works, and what it does, a good place to start is with Sections 4.8 and 6.54 of the first volume of the 'AT Attachment with Packet Interface-7' (ATA/ATAPI-7) specification Revision 4b. This documents the SMART functionality which the <b>smartmontools</b> utilities provide access to.</p>
<p>The functioning of SMART was originally defined by the SFF-8035i revision 2 and the SFF-8055i revision 1.4 specifications. These are publications of the Small Form Factors (SFF) Committee.</p>
<p>Links to these and other documents may be found on the Links page of the <b>smartmontools</b> Wiki at &lt;<b>https://www.smartmontools.org/wiki/Links</b>&gt;.</p>
 <h2>PACKAGE VERSION</h2>
<p>smartmontools-7.5 2025-04-30 r5714 <br/> $Id: smartd.8.in 5693 2025-04-22 12:00:11Z chrfranke $</p>
