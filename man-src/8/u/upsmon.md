---
title: "upsmon(8)"
name: "upsmon"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upsmon/"
description: "upsmon – UPS monitor and shutdown controller"
---

<p>upsmon – UPS monitor and shutdown controller</p> <h2>SYNOPSIS</h2>
<p>upsmon -h</p><p>upsmon -c command [-P pid]</p><p>upsmon [-D] [-F | -B] [-K] [-p] [-u user]</p><h2>DESCRIPTION</h2>
<p><b>upsmon</b> is the client process that is responsible for the most important part of UPS monitoring — shutting down the system when the power goes out. It can call out to other helper programs for notification purposes during power events.</p>
<p>upsmon can monitor multiple systems using a single process. Every UPS that is defined in the <b>upsmon.conf</b>(5) configuration file is assigned a power value and a type (<b>primary</b> or <b>secondary</b>).</p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>command</i></p>
<p>Send the command <i>command</i> to the existing upsmon process. Valid commands are:</p><p><b>fsd</b></p>
<p>shutdown all primary-mode UPSes (use with caution)</p>
<p><b>stop</b></p>
<p>stop monitoring and exit</p>
<p><b>reload</b></p>
<p>reread <b>upsmon.conf</b>(5) configuration file. See &quot;reloading nuances&quot; below if this doesn’t work.</p> <p><b>-P</b> <i>pid</i></p>
<p>Send the command signal above using specified PID number, rather than consulting the PID file. This can help define service units which start main upsmon as a foreground process so it does not have to rely on a PID file.</p>
<p><b>-D</b></p>
<p>Raise the debugging level. upsmon will run in the foreground by default, and will print information on stdout about the monitoring process. Use this option multiple times for more details.</p>
<p><b>-F</b></p>
<p>upsmon will run in the foreground, regardless of debugging settings.</p>
<p><b>-B</b></p>
<p>upsmon will run in the background, regardless of debugging settings.</p>
<p><b>-K</b></p>
<p>Test for the shutdown flag. If it exists and contains the magic string from upsmon, then upsmon will exit with EXIT_SUCCESS. Any other condition will make upsmon exit with EXIT_FAILURE.</p><p>You can test for a successful exit from upsmon -K in your shutdown scripts to know when to call <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) to shut down the UPS.</p> <p><b>-p</b></p>
<p>Run privileged all the time. Normally upsmon will split into two processes. The majority of the code runs as an unprivileged user, and only a tiny stub runs as root to eventually call SHUTDOWNCMD if needed. This switch will disable that mode, and run the old &quot;all root all the time&quot; system.</p><p>This is not the recommended mode, and you should not use this unless you have a very good reason.</p> <p><b>-u</b> <i>user</i></p>
<p>Set the user for the unprivileged monitoring process. This has no effect when using <i>-p</i>.</p><p>The default <i>user</i> is set at build configuration time with configure --with-user=.... Typically this is <i>nobody</i> (if not otherwise configured), which is far from ideal, so most packaged distributions will probably have a specific <i>nut</i> user for this task. If your notification scripts need to run as a specific user, set it here.</p>
<p>You can also set this in the <b>upsmon.conf</b>(5) file with the RUN_AS_USER directive.</p> <h2>COMMON OPTIONS</h2>
<p><b>-h</b></p>
<p>Show the command-line help message.</p>
<p><b>-V</b></p>
<p>Show NUT version banner. More details may be available if you also export NUT_DEBUG_LEVEL=1 or greater verbosity level.</p>
<p><b>-W</b> <i>secs</i></p>
<p>Set the timeout for initial network connections (by default they are indefinitely non-blocking, or until the system interrupts the attempt). Overrides the optional NUT_DEFAULT_CONNECT_TIMEOUT environment variable.</p> <h2>UPS DEFINITIONS</h2>
<p>In the <b>upsmon.conf</b>(5), you must specify at least one UPS that will be monitored. Use the MONITOR directive like this:</p>
 <pre>MONITOR 'system' 'powervalue' 'username' 'password' 'type'</pre> <p>The <i>system</i> refers to a <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) server, in the form upsname[@hostname[:port]]. The default <i>hostname</i> is &quot;localhost&quot;, and default <i>port</i> is <i>3493</i>. Some examples follow:</p>

<p>•&quot;su700@mybox&quot; means a UPS called &quot;su700&quot; on a system called &quot;mybox&quot;. This is the normal form.</p>

<p>•&quot;fenton@bigbox:5678&quot; is a UPS called &quot;fenton&quot; on a system called &quot;bigbox&quot; which runs <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) on port &quot;5678&quot;.</p>
<p>The <i>powervalue</i> refers to how many power supplies on this client system are being driven this UPS. This is typically set to <i>1</i>, but see the section on power values below.</p>
<p>The <i>username</i> is a section in your <b>upsd.users</b>(5) file. Whatever password you set in that section must match the <i>password</i> set in this file for the corresponding data server instance.</p>
<p>The type set in that section of the data server configuration must also match the <i>type</i> here — <b>primary</b> or <b>secondary</b> (consider it an &quot;upsmon role&quot;). In general, a &quot;primary&quot; client process is one running on the system with the UPS actually plugged into a serial or USB port, and a &quot;secondary&quot; is drawing power from the UPS but can’t talk to it directly. See the section on UPS types for more.</p> <h2>NOTIFY EVENTS</h2>
<p><b>upsmon</b> senses several events as it monitors each UPS. They are called &quot;notify events&quot;, as they can be used to tell the users and admins about the change in status. See the additional NOTIFY-related sections below for information on customizing the delivery of these messages.</p>
<p><b>ONLINE</b></p>
<p>The UPS is back on line.</p>
<p><b>ONBATT</b></p>
<p>The UPS is on battery.</p>
<p><b>LOWBATT</b></p>
<p>The UPS battery is low (as determined by the driver).</p>
<p><b>FSD</b></p>
<p>The UPS has been commanded into the &quot;forced shutdown&quot; mode.</p>
<p><b>COMMOK</b></p>
<p>Communication with the UPS has been established.</p>
<p><b>COMMBAD</b></p>
<p>Communication with the UPS was just lost.</p>
<p><b>SHUTDOWN</b></p>
<p>The local system is being shut down.</p>
<p><b>REPLBATT</b></p>
<p>The UPS needs to have its battery replaced.</p>
<p><b>NOCOMM</b></p>
<p>The UPS can’t be contacted for monitoring.</p>
<p><b>NOPARENT</b></p>
<p>upsmon parent process died - shutdown impossible.</p>
<p><b>CAL</b></p>
<p>UPS calibration in progress.</p>
<p><b>NOTCAL</b></p>
<p>UPS calibration finished.</p>
<p><b>OFF</b></p>
<p>UPS administratively OFF or asleep.</p>
<p><b>NOTOFF</b></p>
<p>UPS no longer administratively OFF or asleep.</p>
<p><b>BYPASS</b></p>
<p>UPS on bypass (powered, not protecting).</p>
<p><b>NOTBYPASS</b></p>
<p>UPS no longer on bypass.</p>
<p><b>ECO</b></p>
<p>UPS in ECO or similar mode (as defined and named by vendor); other names include High Efficiency mode and Energy Saver System.</p><p>For example, Eaton docs define High Efficiency mode as a sort of hardware-monitored bypass with switch-over under 10ms into Online mode in case of troubles (so what was known as Line-Interactive in the older days), which can be <b>chosen</b> instead of always running in a dual-conversion mode (safer, but more wasteful and with a toll on battery life). Older devices only implemented one or the other.</p> <p><b>NOTECO</b></p>
<p>UPS no longer in ECO mode (see above).</p>
<p><b>ALARM</b></p>
<p>UPS has one or more active alarms (look at ups.alarm for details).</p>
<p><b>NOTALARM</b></p>
<p>UPS is no longer in an alarm state (no active alarms).</p>
<p><b>OVER</b></p>
<p>UPS is overloaded.</p>
<p><b>NOTOVER</b></p>
<p>UPS is no longer overloaded.</p>
<p><b>TRIM</b></p>
<p>UPS is trimming incoming voltage.</p>
<p><b>NOTTRIM</b></p>
<p>UPS is no longer trimming incoming voltage.</p>
<p><b>BOOST</b></p>
<p>UPS is boosting incoming voltage.</p>
<p><b>NOTBOOST</b></p>
<p>UPS is no longer boosting incoming voltage.</p>
<p><b>OTHER</b></p>
<p>UPS has at least one unclassified status token.</p>
<p><b>NOTOTHER</b></p>
<p>UPS has no unclassified status tokens anymore.</p>
<p><b>SUSPEND_STARTING</b></p>
<p>OS is entering sleep/suspend/hibernate mode.</p>
<p><b>SUSPEND_FINISHED</b></p>
<p>OS just finished sleep/suspend/hibernate mode, de-activating obsolete UPS readings to avoid an unfortunate shutdown.</p> <h2>NOTIFY COMMAND</h2>
<p>In <b>upsmon.conf</b>(5), you can configure a program called the NOTIFYCMD that will handle events that occur.</p>
<p>The syntax is: NOTIFYCMD &quot;<i>path to program</i>&quot;</p>
<p>Example:</p>

<p>•NOTIFYCMD &quot;/usr/local/bin/notifyme&quot;</p>
<p>Remember to wrap the path in &quot;double quotes&quot; if it contains any spaces. It should probably not rely on receiving any command-line arguments.</p>
<p>The program you run as your NOTIFYCMD can use the environment variables NOTIFYTYPE and UPSNAME to know what has happened and on which UPS. It also receives the notification message (see below) as the first (and only) argument, so you can deliver a pre-formatted message too.</p>
<p>Note that the NOTIFYCMD will only be called for a given event when you set the EXEC flag by using the notify flags, as detailed below.</p> <h2>NOTIFY FLAGS</h2>
<p>By default, all notify events (see above) generate a global message (wall) to all users, plus they are logged via the syslog. Except for Windows where upsmon only writes to the syslog by default. You can change this with the NOTIFYFLAG directive in the configuration file:</p>
<p>The syntax is: NOTIFYFLAG <i>notifytype</i> <i>flags</i></p>
<p>Examples:</p>

<p>•NOTIFYFLAG ONLINE SYSLOG</p>

<p>•NOTIFYFLAG ONBATT SYSLOG+WALL</p>

<p>•NOTIFYFLAG LOWBATT SYSLOG+WALL+EXEC</p>
<p>The flags that can be set on a given notify event are:</p>
<p><b>SYSLOG</b></p>
<p>Write this message to the syslog.</p>
<p><b>WALL</b></p>
<p>Send this message to all users on the system via <b><a href="/docs/linux/man/1-wall/">wall</a></b>(1).</p>
<p><b>EXEC</b></p>
<p>Execute the NOTIFYCMD.</p>
<p><b>IGNORE</b></p>
<p>Don’t do anything. If you use this, don’t use any of the other flags.</p>
<p>You can mix these flags; for example, SYSLOG+WALL+EXEC does all three for a given event.</p> <h2>NOTIFY MESSAGES</h2>
<p>upsmon comes with default messages for each of the NOTIFY events. These can be changed with the NOTIFYMSG directive.</p>
<p>The syntax is: NOTIFYMSG <i>type</i> &quot;<i>message</i>&quot;</p>
<p>Examples:</p>

<p>•NOTIFYMSG ONLINE &quot;UPS %s is getting line power&quot;</p>

<p>•NOTIFYMSG ONBATT &quot;Someone pulled the plug on %s&quot;</p>
<p>The first instance of %s is replaced with the identifier of the UPS that generated the event. These messages are used when sending walls to the users directly from upsmon, and are also passed to the NOTIFYCMD.</p>

<p><br/>
<b>Note</b></p><p>Certain notifications, such as NOTIFY_ALARM and NOTIFY_OTHER, can accept a second instance of %s that would be replaced with the alarm text or the unrecognized token, respectively.</p>
 <h2>POWER VALUES</h2>
<p>The &quot;current overall power value&quot; is the sum of all UPSes that are currently able to supply power to the system hosting upsmon. Any UPS that is either on line or just on battery contributes to this number. If a UPS is critical (on battery and low battery) or has been put into &quot;forced shutdown&quot; mode, it no longer contributes.</p>
<p>The syntax is: MONITOR <i>upsname</i> <i>powervalue</i> <i>username</i> <i>password</i> <i>type</i></p>
<p>A &quot;power value&quot; on a MONITOR line in the config file is the number of power supplies that the UPS runs on the current system.</p>

<p>•Normally, you only have one power supply, so it will be set to <i>1</i>.</p><p>Example:</p>

<p>•MONITOR myups@myhost 1 username mypassword primary</p> 
<p>•On a large server with redundant power supplies, the power value for a UPS may be greater than 1. You may also have more than one of them defined.</p><p>Examples for a server with four power supply modules and two UPSes (each feeding two power supplies of that server):</p>

<p>•MONITOR ups-alpha@myhost 2 username mypassword primary</p>

<p>•MONITOR ups-beta@myhost 2 username mypassword primary</p> 
<p>•You can also set the power value for a UPS to <i>0</i> if it does not supply any power to that system. This is generally used when you want to use the upsmon notification features for a UPS even though it’s not actually powering the system that hosts this instance of the upsmon client.</p><p>Don’t set this to &quot;primary&quot; unless you really want to power this UPS off when this instance of upsmon needs to shut down for its own reasons.</p>
<p>Example:</p>

<p>•MONITOR faraway@anotherbox 0 username mypassword secondary</p> <p>The &quot;minimum power value&quot; is the number of power supplies that must be receiving power in order to keep this upsmon client’s computer running.</p>
<p>The syntax is: MINSUPPLIES <i>value</i></p>

<p>•Typical PCs only have 1, so most users will leave this at the default.</p><p>Example:</p>

<p>•MINSUPPLIES 1</p> 
<p>•If you have a server or similar system with redundant power, then this value will usually be set higher. One that requires three power supplies out of 4 to be running at all times would simply set it to 3.</p><p>Example:</p>

<p>•MINSUPPLIES 3</p>
<p>When the current overall healthy UPS-protected external power value drops below the minimum required power value, upsmon starts the shutdown sequence. This design allows you to lose some of your power supplies in a redundant power environment without bringing down the entire system, while still working properly for smaller systems.</p> <h2>UPS TYPES</h2>
<p><b>upsmon</b> and <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) don’t always run on the same system. When they do, any UPSes that are directly attached to the upsmon host should be monitored in &quot;primary&quot; mode. This makes upsmon take charge of that equipment, and it will wait for the &quot;secondary&quot; systems to disconnect before shutting down the local system. This allows the distant systems (monitoring over the network) to shut down cleanly before upsdrvctl shutdown runs locally and turns them all off.</p>
<p>When upsmon runs as a secondary, it is relying on the distant system to tell it about the state of the UPS. When that UPS goes critical (on battery and low battery), it immediately invokes the local shutdown command. This needs to happen quickly. Once all secondaries disconnect from the distant <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) server, its primary-mode upsmon will start its own shutdown process. Your secondary systems must all quiesce and shut down before the primary turns off the shared power source, or filesystem damage may result.</p>
<p>upsmon deals with secondaries that get wedged, hang, or otherwise fail to gracefully disconnect from <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) in a timely manner with the HOSTSYNC timer. During a shutdown situation, the primary upsmon will give up after this interval and it will shut down anyway. This keeps the primary from sitting there forever (which would endanger that host) if a secondary should break somehow. This defaults to 15 seconds.</p>
<p>If your primary system is shutting down too quickly, set the FINALDELAY interval to something greater than the default 15 seconds. Don’t set this too high, or your UPS battery may run out of power before the primary upsmon process shuts down that system.</p> <h2>TIMED SHUTDOWNS</h2>
<p>For those rare situations where the shutdown process can’t be completed between the time that low battery is signalled and the UPS actually powers off the load, use the <b><a href="/docs/linux/man/8-upssched/">upssched</a></b>(8) helper program. You can use it along with upsmon to schedule a shutdown based on the &quot;on battery&quot; event. upssched can then come back to upsmon to initiate the shutdown once it has run on battery too long.</p>
<p>This can be complicated and messy, so stick to the default critical UPS handling if you can.</p> <h2>REDUNDANT POWER SUPPLIES</h2>
<p>If you have more than one power supply for redundant power, you may also have more than one UPS feeding your computer. upsmon can handle this. Be sure to set the UPS power values appropriately and the MINSUPPLIES value high enough so that it keeps running until it really does need to shut down.</p>
<p>For example, the HP NetServer LH4 by default has 3 power supplies installed, with one bay empty. It has two power cords, one per side of the box. This means that one power cord powers two power supply bays, and that you can only have two UPSes supplying power.</p>
<p>Connect UPS &quot;alpha&quot; to the cord feeding two power supplies, and UPS &quot;beta&quot; to the cord that feeds the third and the empty slot. Define alpha as a powervalue of 2, and beta as a powervalue of 1. Set the MINSUPPLIES to 2.</p>
<p>When alpha goes on battery, your current overall power value will stay at 3, as it’s still supplying power. However, once it goes critical (on battery and low battery), it will stop contributing to the current overall power value. That means the value will be 1 (beta alone), which is less than 2. That is insufficient to run the system, and upsmon will invoke the shutdown sequence.</p>
<p>However, if beta goes critical, subtracting its contribution will take the current overall value from 3 to 2. This is just high enough to satisfy the minimum, so the system will continue running as before. If beta returns later, it will be re-added and the current value will go back to 3. This allows you to swap out UPSes, change a power configuration, or whatever, as long as you maintain the minimum power value at all times.</p> <h2>MIXED OPERATIONS</h2>
<p>Besides being able to monitor multiple UPSes, upsmon can also monitor them as different roles. If you have a system with multiple power supplies serviced by separate UPS batteries, it’s possible to be a primary on one UPS and a secondary on the other. This usually happens when you run out of serial or USB ports and need to do the monitoring through another system nearby.</p>
<p>This is also complicated, especially when it comes time to power down a UPS that has gone critical but doesn’t supply the local system. You can do this with some scripting magic in your notify command script, but it’s beyond the scope of this manual.</p> <h2>FORCED SHUTDOWNS</h2>
<p>When upsmon is forced to bring down the local system, it sets the &quot;FSD&quot; (forced shutdown) flag on any UPSes that it is running in primary mode. This is used to synchronize secondary systems in the event that a primary which is otherwise OK needs to be brought down due to some pressing event on the UPS manager system.</p>
<p>You can manually invoke this mode on the system with primary-mode upsmon by starting another copy of the program with -c fsd command line argument. This is useful when you want to initiate a shutdown before the critical stage through some external means, such as <b><a href="/docs/linux/man/8-upssched/">upssched</a></b>(8).</p>

<p><br/>
<b>Warning</b></p><p>Please note that by design, since we require power-cycling the load and don’t want some systems to be powered off while others remain running if the &quot;wall power&quot; returns at the wrong moment as usual, the &quot;FSD&quot; flag can not be removed from the data server unless its daemon is restarted. If we do take the first step in critical mode, then we normally intend to go all the way — shut down all the servers gracefully, and power down the UPS.</p>
 <p>Keep in mind that some UPS devices and corresponding drivers would also latch or otherwise resurface the &quot;FSD&quot; state again even if &quot;wall power&quot; is available, but the remaining battery charge is below a threshold configured as &quot;safe&quot; in the device (usually if you manually power on the UPS after a long power outage). This is by design of respective UPS vendors, since in such situation they can not guarantee that if a new power outage happens, their UPS would safely shut down your systems again. So it is deemed better and safer to stay dark until batteries become sufficiently charged.</p>
<p>When it is time to shut down, upsmon creates POWERDOWNFLAG to communicate to the operating system that the UPS should be commanded off late in the shutdown sequence. This file is removed if present when upsmon starts, so that the next normal shutdown does not cause the UPS to be turned off. (The file can’t in general be removed during shutdown because the filesystem might be read only. If the file is in a RAM-backed filesystem, the it won’t be present and the check to remove it won’t fire.)</p> <h2>SIMULATING POWER FAILURES</h2>
<p>To test a synchronized shutdown without pulling the plug on your UPS(es), you need only set the forced shutdown (FSD) flag on them. You can do this by calling upsmon again to set the flag, i.e.:</p>
 <pre>:; upsmon -c fsd</pre> <p>After that, the primary and the secondary will do their usual shutdown sequence as if the battery had gone critical, while you can time how long it takes for them. This is much easier on your UPS equipment, and it beats crawling under a desk to find the plug.</p>
<p>Note you can also use a dummy SHUTDOWNCMD setting to just report that the systems would shut down at this point, without actually disrupting their work.</p>

<p><br/>
<b>Warning</b></p><p>After such &quot;dummy&quot; experiments you may have to restart the NUT data server upsd to clear its &quot;FSD&quot; flag for the devices and clients involved, and make sure no files named by POWERDOWNFLAG option (e.g. /etc/killpower) remain on the upsmon primary systems under test.</p>
 <h2>DEAD UPSES</h2>
<p>In the event that upsmon can’t reach <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8), it declares that UPS &quot;dead&quot; after some interval controlled by DEADTIME in the <b>upsmon.conf</b>(5). If this happens while that UPS was last known to be on battery, it is assumed to have gone critical and no longer contributes to the overall power value.</p>
<p>upsmon will alert you to a UPS that can’t be contacted for monitoring with a &quot;NOCOMM&quot; notifier by default every 300 seconds. This can be changed with the NOCOMMWARNTIME setting.</p>
<p>Also upsmon normally reports polling failures for each device that are in place for each POLLFREQ loop (e.g. &quot;Data stale&quot; or &quot;Driver not connected&quot;) to system log as configured. If your devices are expected to be AWOL for an extended timeframe, you can use POLLFAIL_LOG_THROTTLE_MAX to reduce the stress on syslog traffic and storage, by posting these messages only once in every several loop cycles, and when the error condition has changed or cleared. A negative value means standard behavior (log on every loop, effectively same as when max=1), and a zero value means to never repeat the message (log only on start and end/change of the failure state).</p>
<p>Note that this throttle only applies to one latest-active error state per monitored device.</p> <h2>UPS ALARMS</h2>
<p>UPS manufacturers and UPS drivers may implement device-specific alarms to notify the user about potentially severe conditions of the UPS. The status &quot;ALARM&quot; will be set on such UPS as a common denominator for the different implementations throughout the various UPS drivers and generally anytime that a &quot;ups.alarm&quot; variable is seen reported by the specific UPS driver.</p>
<p>Alarms can be acted upon by the user using the &quot;ALARM&quot; and &quot;NOTALARM&quot; notifiers, which are reported by the upsmon when the &quot;ALARM&quot; status occurs or disappears.</p>
<p>As alarms raised by the UPS are usually severe in nature, the upsmon watches a UPS in such a state more closely, bumping up the polling frequency as needed.</p>
<p>When connection loss occurs in such an alarm state, the upsmon will by default consider the volatile UPS as critical/dead and this may lead to false shutdowns if the actual alarm was in fact mundane in nature (e.g. caused by a HE/ECO mode). This can be changed by utilizing the ALARMCRITICAL setting within upsmon.conf.</p> <h2>RELOADING NUANCES</h2>
<p>upsmon usually gives up root powers for the process that does most of the work, including handling signals like SIGHUP to reload the configuration file. This means your <b>upsmon.conf</b>(5) file must be readable by the non-root account that upsmon switches to.</p>
<p>If you want reloads to work, upsmon must run as some user that has permissions to read the configuration file. We recommend making a new user just for this purpose, as making the file readable by &quot;nobody&quot; (the default user) would be a bad idea; packages typically ship with a nut or ups user to run NUT daemon services.</p>
<p>See the RUN_AS_USER section in <b>upsmon.conf</b>(5) for more on this topic.</p>
<p>Additionally, you can’t change the SHUTDOWNCMD or POWERDOWNFLAG definitions with a reload due to the split-process model. If you change those values, you <b>must</b> stop upsmon and start it back up. upsmon will warn you in the syslog if you make changes to either of those values during a reload.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>NUT_DEBUG_LEVEL</b> sets default debug verbosity if no <b>-D</b> arguments were provided on command line, but does not request that the daemon runs in foreground mode.</p>
<p><b>NUT_CONFPATH</b> is the path name of the directory that contains upsmon.conf and other configuration files. If this variable is not set, <b>upsmon</b> uses a built-in default, which is often /usr/local/ups/etc.</p>
<p><b>NUT_QUIET_INIT_UPSNOTIFY=true</b> can be used to prevent daemons which can notify service management frameworks (such as systemd) about passing their lifecycle milestones from emitting such notifications (including those about lack of system support for such modern features, once per run).</p>
<p><b>NUT_QUIET_INIT_BANNER=true</b> can be used to suppress NUT tool name and version banner. NOT recommended for services due to adverse troubleshooting impact, but may be helpful in shell profiles or scripts which process NUT tool outputs.</p> <h2>FILES</h2>
<p><b>upsmon.conf</b>(5)</p> <h2>SEE ALSO</h2> <h3>Server:</h3>
<p><b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8)</p> <h3>Clients:</h3>
<p><b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8), <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8), <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8), <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8)</p> <h3>CGI programs:</h3>
<p><b>upsset.cgi</b>(8), <b>upsstats.cgi</b>(8), <b>upsimage.cgi</b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
