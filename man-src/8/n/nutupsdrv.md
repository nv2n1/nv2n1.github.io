---
title: "nutupsdrv(8)"
name: "nutupsdrv"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nutupsdrv/"
description: "nutupsdrv – Generic manual for unified NUT drivers"
---

<p>nutupsdrv – Generic manual for unified NUT drivers</p> <h2>SYNOPSIS</h2>
<p>nutupsdrv -h</p><p>nutupsdrv [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>nutupsdrv</b> is not actually a driver. This is a combined man page for the shared code that is the core of many drivers within the Network UPS Tools package.</p>
<p>For information on the specific drivers, see their individual man pages.</p>
<p>UPS drivers provide a communication channel between the physical UPS hardware and the <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) server. The driver is responsible for translating the native protocol of the UPS to the common format used by the rest of this package.</p>
<p>The core has three modes of operation which are determined by the command line switches. In the normal mode, the driver will periodically poll the UPS for its state and parameters, as per the <b>pollinterval</b> parameter in <b>ups.conf</b>(5). The results of this command are presented to upsd. The driver will also handle setting variables and instant commands if available.</p>
<p>In the second mode, using <b>-k</b>, the driver can instruct the UPS to shut down the load, possibly after some delay. This mode of operation is intended for cases when it is known that the UPS is running out of battery power and the systems attached must be turned off to ensure a proper reboot when power returns.</p>
<p>In the third mode, using <b>-d</b>, the driver will exit after some update loops, dumping the data tree (in <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8)-like format) to stdout. This can be useful to complement the <b><a href="/docs/linux/man/8-nut-scanner/">nut-scanner</a></b>(8) to discover devices, along with in-depth data.</p>

<p><br/>
<b>Note</b></p><p>You probably don’t want to use any of these options directly. You should use <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) (or <b>upsdrvsvcctl</b>(8) on systems with a service management framework like systemd or SMF) to control your drivers, and <b>ups.conf</b>(5) to configure them. The rest of this manual describes options and parameters that generally are not needed by normal users.</p>
 <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Display a help message without doing anything else. This will also list possible values for <i>-x</i> in that driver, and other help text that the driver’s author may have provided.</p>
<p><b>-a</b> <i>id</i></p>
<p>Autoconfigure this driver using the <i>id</i> section of <b>ups.conf</b>(5). <b>This argument is mandatory when calling the driver directly.</b></p>
<p><b>-s</b> <i>id</i></p>
<p>Configure this driver only with command line arguments instead of reading <b>ups.conf</b>(5). To be used instead of <b>-a</b> option when need to run a driver not present in driver configuration file. Instead, driver configuration have to be set with <b>-x</b> options directly in the command line. As such driver instance cannot be controlled by <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) or <b>upsdrvsvcctl</b>(8), this option should be used for specific needs only.</p>
<p><b>-D</b></p>
<p>Raise the debugging level. Use this multiple times to see more details. Running a driver in debug mode will (by default) prevent it from backgrounding after startup. It will keep on logging information to the console until it receives a <b>SIGINT</b> (usually Ctrl-C) or <b>SIGTERM</b> signal.</p><p>The level of debugging needed depends both on the driver and the problem you’re trying to diagnose. Therefore, first explain the problem you have with a driver to a developer/maintainer, before sending them debugging output. More often than not, if you just pick a level, the output may be either too limited or too verbose to be of any use.</p> <p><b>-d</b> <i>update_count</i></p>
<p>Dump the data tree (in <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8)-like format) to stdout after running the driver update loop for the specified <i>update_count</i> times and exit.</p><p>By default this prevents the driver process from backgrounding after startup. Note that the driver banner will be printed too, so when using this option in scripts, don’t forget to trim the first line, or use the NUT_QUIET_INIT_BANNER environment variable.</p> <p><b>-q</b></p>
<p>Raise log level threshold. Use this multiple times to log more details.</p><p>The debugging comment above also applies here.</p> <p><b>-c</b> <i>command</i></p>
<p>Send <i>command</i> to the background process as a signal. Valid commands are:</p><p><b>reload</b></p>
<p>reread configuration files, ignoring modified settings which can not be applied &quot;on the fly&quot;</p>
<p><b>reload-or-error</b></p>
<p>reread configuration files, ignoring but counting changed values which require a driver restart (can not be changed on the fly), and return a success/fail code based on that count, so the caller can decide the fate of the currently running driver instance</p>
<p><b>reload-or-exit</b></p>
<p>reread configuration files, exiting the old driver process if it encounters modified settings which can not be applied &quot;on the fly&quot; (so caller like systemd can launch another copy of the driver)</p> <p><b>exit</b></p>
<p>tell the currently running driver instance to just exit (so an external caller like the new driver instance, or the systemd or SMF frameworks would start another copy)</p>
<p>With recent NUT v2.8.x releases, such commands can be sent using the Unix socket for driver-server interaction. As a fallback, like older releases, signals can be sent to the old driver instance’s PID (where possible).</p>
<p><b>-P</b> <i>pid</i></p>
<p>Send the command signal above using specified PID number, rather than consulting the PID file. This can help define service units which start each NUT driver as a foreground process so it does not create a PID file. See also -FF option as an alternative.</p>
<p><b>-F</b></p>
<p>Enforce running the driver as a foreground process, regardless of debugging or data-dumping settings. Specify twice (-FF or -F -F) to save the PID file even in this mode.</p>
<p><b>-B</b></p>
<p>Enforce running the driver as a background process, regardless of debugging or data-dumping settings.</p>
<p><b>-i</b> <i>interval</i></p>
<p>Set the poll interval for the device. The default value is 2 (in seconds).</p>
<p><b>-V</b></p>
<p>Print only version information, then exit.</p>
<p><b>-L</b></p>
<p>Print a parsable list of driver variables. Mostly useful for configuration wizard programs.</p>
<p><b>-k</b></p>
<p>(&quot;Kill&quot; power) Forced shutdown mode. The UPS will power off the attached load, if possible.</p><p>You should use upsdrvctl shutdown whenever possible instead of calling this directly. Note that the constrained operating system context for shutdown typically rules out use of upsdrvsvcctl shutdown.</p> <p><b>-r</b> <i>directory</i></p>
<p>The driver will <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) to <i>directory</i> during initialization. This can be useful when securing systems.</p><p>In addition to the state path, many systems will require /dev/null to exist within <i>directory</i> for this to work. The serial ports are opened before the chroot call, so you do not need to create them inside the jail. In fact, it is somewhat safer if you do not (but reconnection to devices may be no longer possible and could require a full restart of the driver).</p> <p><b>-u</b> <i>username</i></p>
<p>Override the unprivileged username that the driver may use after startup. If started as root, after opening configuration files (and optionally calling <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2), as described in the previous option), the driver will look up <i>username</i> in the passwd database, then change to the user and group identities associated with <i>username</i>. (If started with a nonzero UID or effective UID, the driver will silently ignore this option.)</p><p>When compiling NUT from source, the default username is typically nobody, and this may cause permission errors when the driver opens the UPS device node. You can use this option to temporarily override the defaults. For testing purposes, you can set this option to root to bypass permission errors, especially with USB-based drivers. However, you will want to remove this option later in order to avoid permission conflicts between the driver and the unprivileged copy of <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8).</p> <p><b>-g</b> <i>groupname</i></p>
<p>Override the unprivileged group name that the driver may use after startup to set permissions for the filesystem socket so upsd may still access it if the run-time user of the driver normally would deny that access.</p>
<p><b>-x</b> <i>var</i>=<i>val</i></p>
<p>Define a variable called <i>var</i> with the value of <i>var</i> in the driver. This varies from driver to driver — see their specific man pages for more information.</p><p>This is like setting <i>var</i>=<i>val</i> in <b>ups.conf</b>(5), but <b>-x</b> on command line overrides any settings from that file.</p>
<p>Note that for fallback values of NUT variables poorly supported by a specific device and/or its NUT driver, you can specify default.var.name=val to set a default value (may be replaced at run-time by a reading from the device, if one does arrive), or override.var.name=val to hard-code a value and ignore its readings from the device even if they are served. For example, this is often used with override.battery.voltage.nominal when the device reports a single cell in 2V range, and you are interested in a standard battery package in 12V range, for PbAc.</p> <h2>DIAGNOSTICS</h2>
<p>Information about the startup process is printed to stdout and/or stderr. Additional messages after that point are only available in the syslog, unless the driver remains in foreground (e.g. due to raised debugging verbosity).</p>
<p>After <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) starts, the UPS clients such as <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8) can be used to query the status of an UPS.</p> <h2>PROGRAM CONTROL</h2>
<p>You should always use <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) (or <b>upsdrvsvcctl</b>(8) on systems with a service management framework like systemd or SMF) to control the drivers. While drivers can be started by hand for testing purposes, it is not recommended for production use.</p> <h2>FILES</h2>
<p>ups.conf</p>
<p>Required configuration file. This contains all details on which drivers to start and where the hardware is attached.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>NUT_DEBUG_LEVEL</b> sets default debug verbosity if no <b>-D</b> arguments were provided on command line, but does not request that the daemon runs in foreground mode.</p>
<p><b>NUT_CONFPATH</b> is the path name of the directory that contains ups.conf and other configuration files. If this variable is not set, drivers use a built-in default, which is often /usr/local/ups/etc.</p>
<p><b>NUT_STATEPATH</b> is the path name of the directory in which <b>upsd</b> and drivers keep shared state information. If this variable is not set, <b>upsd</b> and drivers use a built-in default, which is often /var/state/ups. The <b>STATEPATH</b> directive in <b>upsd.conf</b>(5) overrides this variable.</p>
<p><b>NUT_ALTPIDPATH</b> is the path name of the directory in which <b>upsd</b> and drivers store .pid files. If this variable is not set, <b>upsd</b> and drivers use either <b>NUT_STATEPATH</b> if set, or ALTPIDPATH if set, or otherwise the built-in default <b>STATEPATH</b>.</p>
<p><b>NUT_QUIET_INIT_UPSNOTIFY=true</b> can be used to prevent daemons which can notify service management frameworks (such as systemd) about passing their lifecycle milestones from emitting such notifications (including those about lack of system support for such modern features, once per run).</p>
<p><b>NUT_QUIET_INIT_BANNER=true</b> can be used to suppress NUT tool name and version banner. NOT recommended for services due to adverse troubleshooting impact, but may be helpful in shell profiles or scripts which process NUT tool outputs.</p> <h2>BUGS</h2>
<p>Some of the drivers may have bugs. See their manuals for more information.</p> <h2>SEE ALSO</h2> <h3>Configuration:</h3>
<p>•<b>ups.conf</b>(5)</p>

<p>•<b>nut.conf</b>(5)</p> <h3>Server:</h3>
<p>•<b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8)</p> <h3>Clients:</h3>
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
