---
title: "upsd(8)"
name: "upsd"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upsd/"
description: "upsd – Network UPS Tools data server"
---

<p>upsd – Network UPS Tools data server</p> <h2>SYNOPSIS</h2>
<p>upsd -h</p><p>upsd [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>upsd</b> is responsible for serving the data from the drivers to the clients. It connects to each driver and maintains a local cache of the current state. Queries from the clients are served from this cache, so delays are minimal.</p>
<p>It also conveys administrative messages from the clients back to the drivers, such as starting tests, or setting values.</p>
<p>Communication between <b>upsd</b> and clients is handled on a TCP port. Configuration details for this port are described in <b>upsd.conf</b>(5).</p>
<p>This program is essential, and must be running at all times to actually make any use out of the drivers and clients (except for final UPS power-off commands just before your server goes down, which NUT driver programs can do alone when called as drivername -k in a shutdown hook or late ordered SysV init script).</p>
<p>Controls in the configuration files allow you to limit access to the server, but you should also use a firewall for extra protection. Client processes such as <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) trust <b>upsd</b> for status information about the UPS hardware, so keep it secure.</p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>command</i></p>
<p>Send <i>command</i> to the background process as a signal. Valid commands are:</p><p><b>reload</b></p>
<p>reread configuration files</p>
<p><b>stop</b></p>
<p>stop process and exit</p> <p><b>-P</b> <i>pid</i></p>
<p>Send the command signal above using specified PID number, rather than consulting the PID file. This can help define service units which start upsd as a foreground process so it does not create a PID file. See also -FF option as an alternative.</p>
<p><b>-D</b></p>
<p>Raise the debugging level. upsd will run in the foreground by default, and will print information on stdout about the monitoring process. Use this option multiple times for more details.</p>
<p><b>-F</b></p>
<p>upsd will run in the foreground, regardless of debugging settings. Specify twice (-FF or -F -F) to save the PID file even in this mode.</p>
<p><b>-B</b></p>
<p>upsd will run in the background, regardless of debugging settings.</p>
<p><b>-h</b></p>
<p>Display the help text.</p>
<p><b>-r</b> <i>directory</i></p>
<p>upsd will <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) to <i>directory</i> shortly after startup and before parsing any configuration files with this option set. You can use this to create a &quot;jail&quot; for greater security.</p><p>You must coordinate this with your drivers, as upsd must be able to find the state path within <i>directory</i>. See <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) and <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8).</p> <p><b>-u</b> <i>user</i></p>
<p>Switch to user <i>user</i> after startup if started as root. This overrides whatever you may have compiled in with configure --with-user.</p>
<p><b>-V</b></p>
<p>Display the version of the program.</p> <h2>RELOADING</h2>
<p>upsd can reload its configuration files without shutting down the process if you send it a SIGHUP or start it again with -c reload. This only works if the background process is able to read those files (permissions, chroot jail), and if the daemon did save a PID file when it started (for the reload command to find the older instance).</p>

<p><br/>
<b>Note</b></p><p>Service instances wrapped by systemd or SMF might not save them by default — use respective reload/refresh framework actions instead then), e.g. systemctl reload nut-server</p>
<p>NUT releases after 2.8.0 define aliases for these units, so if your Linux distribution uses NUT-provided unit definitions, systemctl reload upsd may also work.</p>
 <p>If you think that upsd can’t reload, check your syslog for error messages. If it’s complaining about not being able to read the files, then you need to adjust your system to make it possible. Either change the permissions on the files, or run upsd as another user that will be able to read them, or restart it fully (may be needed e.g. if running in a chroot jail).</p>
<p>DO NOT make your <b>upsd.conf</b>(5) or <b>upsd.users</b>(5) files world-readable, as they hold important authentication information. In the wrong hands, it could be used by some evil person to spoof your primary-mode upsmon and command your systems to shut down, for example.</p> <h2>DIAGNOSTICS</h2>
<p>upsd expects the drivers to either update their status regularly or at least answer periodic queries, called pings. If a driver doesn’t answer, upsd will declare it &quot;stale&quot; and no more information will be provided to the clients.</p>
<p>If upsd complains about staleness when you start it, then either your driver or configuration files are probably broken. Be sure that the driver is actually running, and that the UPS definition in <b>ups.conf</b>(5) is correct. Also make sure that you start your driver(s) before starting upsd.</p>
<p>Data can also be marked stale if the driver can no longer communicate with the UPS. In this case, the driver should also provide diagnostic information in the syslog. If this happens, check the serial or USB cabling, or inspect the network path in the case of a SNMP UPS.</p> <h2>ACCESS CONTROL</h2>
<p>If the server is build with tcp-wrappers support enabled, it will check if the NUT username is allowed to connect from the client address through the /etc/hosts.allow and /etc/hosts.deny files. Note that this will only be done for commands that require to be logged into the server. Further details are described in <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5).</p> <h2>FILES</h2>
<p>The general upsd configuration file is <b>upsd.conf</b>(5).</p>
<p>The administrative functions like SET and INSTCMD for users, and various upsmon roles, are defined and controlled in <b>upsd.users</b>(5).</p>
<p>UPS definitions are found in <b>ups.conf</b>(5) (shared with actual drivers).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>NUT_DEBUG_LEVEL</b> sets default debug verbosity if no <b>-D</b> arguments were provided on command line, but does not request that the daemon runs in foreground mode.</p>
<p><b>NUT_CONFPATH</b> is the path name of the directory that contains upsd.conf and other configuration files. If this variable is not set, <b>upsd</b> uses a built-in default, which is often /usr/local/ups/etc.</p>
<p><b>NUT_STATEPATH</b> is the path name of the directory in which <b>upsd</b> keeps state information. If this variable is not set, <b>upsd</b> uses a built-in default, which is often /var/state/ups. The <b>STATEPATH</b> directive in <b>upsd.conf</b>(5) overrides this variable.</p>
<p><b>NUT_ALTPIDPATH</b> is the path name of the directory in which <b>upsd</b> and drivers store .pid files. If this variable is not set, <b>upsd</b> and drivers use either <b>NUT_STATEPATH</b> if set, or ALTPIDPATH if set, or otherwise the built-in default <b>STATEPATH</b>.</p>
<p><b>NUT_QUIET_INIT_UPSNOTIFY=true</b> can be used to prevent daemons which can notify service management frameworks (such as systemd) about passing their lifecycle milestones from emitting such notifications (including those about lack of system support for such modern features, once per run).</p>
<p><b>NUT_QUIET_INIT_BANNER=true</b> can be used to suppress NUT tool name and version banner. NOT recommended for services due to adverse troubleshooting impact, but may be helpful in shell profiles or scripts which process NUT tool outputs.</p> <h2>SEE ALSO</h2> <h3>Clients:</h3>
<p>•<b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upslog/">upslog</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8)</p> <h3>CGI programs:</h3>
<p>•<b>upsset.cgi</b>(8)</p>

<p>•<b>upsstats.cgi</b>(8)</p>

<p>•<b>upsimage.cgi</b>(8)</p> <h3>Driver control:</h3>
<p>•<b>nut-driver-enumerator</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8)</p>

<p>•<b>upsdrvsvcctl</b>(8)</p> <h3>Drivers:</h3>
<p>•<b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p>

<p>•<b>adelsystem_cbi</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-al175/">al175</a></b>(8)</p>

<p>•<b>apc_modbus</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-apcsmart-old/">apcsmart-old</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-apcsmart/">apcsmart</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-apcupsd-ups/">apcupsd-ups</a></b>(8)</p>

<p>•<b>asem</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-bcmxcp/">bcmxcp</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-bcmxcp_usb/">bcmxcp_usb</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-belkin/">belkin</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-belkinunv/">belkinunv</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-bestfcom/">bestfcom</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-bestfortress/">bestfortress</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-bestuferrups/">bestuferrups</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-bestups/">bestups</a></b>(8)</p>

<p>•<b>bicker_ser</b>(8)</p>

<p>•<b>blazer-common</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-blazer_ser/">blazer_ser</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-blazer_usb/">blazer_usb</a></b>(8)</p>

<p>•<b>clone-outlet</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-clone/">clone</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-dummy-ups/">dummy-ups</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-etapro/">etapro</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-everups/">everups</a></b>(8)</p>

<p>•<b>failover</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-gamatronic/">gamatronic</a></b>(8)</p>

<p>•<b>generic_modbus</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-genericups/">genericups</a></b>(8)</p>

<p>•<b>huawei-ups2000</b>(8)</p>

<p>•<b>hwmon_ina219</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-isbmex/">isbmex</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-ivtscd/">ivtscd</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-liebert-esp2/">liebert-esp2</a></b>(8)</p>

<p>•<b>liebert-gxe</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-liebert/">liebert</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-masterguard/">masterguard</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-metasys/">metasys</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-mge-shut/">mge-shut</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-mge-utalk/">mge-utalk</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-microdowell/">microdowell</a></b>(8)</p>

<p>•<b>microsol-apc</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-netxml-ups/">netxml-ups</a></b>(8)</p>

<p>•<b>nhs_ser</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-nut-ipmipsu/">nut-ipmipsu</a></b>(8)</p>

<p>•<b>nut_usb_addvars</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-nutdrv_atcl_usb/">nutdrv_atcl_usb</a></b>(8)</p>

<p>•<b>nutdrv_hashx</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8)</p>

<p>•<b>nutdrv_siemens_sitop</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-oneac/">oneac</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-optiups/">optiups</a></b>(8)</p>

<p>•<b>phoenixcontact_modbus</b>(8)</p>

<p>•<b>pijuice</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-powercom/">powercom</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-powerman-pdu/">powerman-pdu</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-powerpanel/">powerpanel</a></b>(8)</p>

<p>•<b>powervar_cx_ser</b>(8)</p>

<p>•<b>powervar_cx_usb</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-rhino/">rhino</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-richcomm_usb/">richcomm_usb</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-riello_ser/">riello_ser</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-riello_usb/">riello_usb</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-safenet/">safenet</a></b>(8)</p>

<p>•<b>sms_ser</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-snmp-ups/">snmp-ups</a></b>(8)</p>

<p>•<b>socomec_jbus</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-solis/">solis</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-tripplite/">tripplite</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-tripplite_usb/">tripplite_usb</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-tripplitesu/">tripplitesu</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upscode2/">upscode2</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8)</p>

<p>•<b>ve-direct</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-victronups/">victronups</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
