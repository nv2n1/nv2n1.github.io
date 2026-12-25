---
title: "nut(7)"
name: "nut"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nut/"
description: "nut – Overview of the Network UPS Tools (NUT)"
---

<p>nut – Overview of the Network UPS Tools (NUT)</p> <h2>DESCRIPTION</h2>
<p>The Network UPS Tools (NUT) project provides a free and open source tool kit for monitoring and managing different types of power distribution devices, first released under such name in 1999 and following up from a few earlier projects. Since then, NUT has expanded to cover thousands of devices from hundreds of vendors, and to handle various device types (UPS, ePDU, ATS/STS, solar, blade server IPMI as a sort of PDU for the blades, etc.) all with a consistent API and data model, which has since been published as The &quot;UPS management protocol&quot;, Informational RFC 9271.</p>
<p>While the project is in active development to support ever newer devices and their firmwares, as well as operating system releases, one of the internally recognized goals is to remain compatible with the systems NUT could have been once deployed on: even if vendors of those boxes and operating systems no longer exist, the venerable hardware deserves to be still protected with new UPS devices.</p>
<p>Although the original development involved POSIX-compliant operating systems, over time NUT for Windows support was also implemented (however as of NUT release v2.8.3, it remains not 100% complete) so it is possible to run the whole server and client stack as native Windows programs.</p>
<p>Most operating systems deliver NUT as packages built from a certain release, which for the project is just a better-tested snapshot of on-going development. Some OS distribution maintainers pick fixes from later releases to update their software packages while nominally remaining on the same base line version that the distribution’s major release originally went with. This allows to balance delivering stable programs with well-known qualities and minimal downsides for a long stretch of time, but misses out on new capabilities, features (and yes, new bugs) which the on-going development regularly adds to the current code base du-jour.</p>
<p>As such, NUT community support for releases (or any other non-current code) is generally limited to suggestions based on experience, but any fixes happen on the main development branch (there are no release-tracking branches to port such solutions into), and custom builds of NUT would be required to apply them in an end-user environment. This workflow is highly automated in the project code base (its recipes and scripts), and the packaged dependencies or toolkits needed for a build are documented for numerous platforms (see links at the end of this page).</p>
<p>Thanks to this, the NUT project is also a wider open-source community leader and reference in the area of build recipes and testing automation for low-level multi-platform Autotools/C/C++ projects in general.</p> <h3>NUT Architecture</h3>
<p>The project follows a multi-tiered architecture which may seem a bit complex, but allows for flexibility with very different real-life setups to handle. In practice, this involves numerous programs (and their configuration files) running on the same or different systems (the &quot;network&quot; part in the name).</p>
<p>Many deployment scenarios are explored in the famous NUT Configuration Examples book maintained by Roger Price.</p>
<p><b>NUT Drivers</b> <br/>
</p> <p>The lowest tier comprises <i>NUT drivers</i>, which are programs that can talk a particular protocol over certain media. Some protocols follow an industry standard (like USB HID or SNMP), or are dialects of a de-facto standard (like the originally Megatec &quot;Q*&quot; family of protocols used by many other vendors), but many others are vendor-specific. Some devices support several media connection types (e.g. Serial and/or USB ports, and/or SNMP for networked management), so there may be several suitable NUT drivers to choose from.</p>
<p>The NUT drivers are responsible for translation between NUT standard data point or instant command names and whatever strings need to be pulled for that particular device. The data is exposed to other programs on the same machine following the <i>NUT Driver/Server Socket Protocol</i>, which relies on operating system access controls for the UNIX local socket file or a Windows named pipe.</p>
<p>For each monitored power distribution device, a NUT driver instance should be running on a machine that has a communication link to that device.</p>

<p><br/>
<b>Note</b></p><p>There is currently no support for &quot;multiplexing&quot; information or commands for devices with multiple-media/multiple-driver access, e.g. to gain redundant connection or a better data collection than any one driver provides. For some devices it may be possible to run several drivers independently (probably for your monitoring system to cherry-pick data points from one driver or another), while others might only enable any one link exclusively.</p>
 <p><b>NUT Data Server</b> <br/>
</p> <p>A <i>NUT Data Server</i> (<b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8)) represents one or more NUT drivers that run on the same machine as itself, to provide networked access to their data or pass around the instant command requests and replies.</p>
<p>On one side the data server connects to one or more UNIX local socket files or Windows named pipes (one for each running driver), and on another side it listens on the TCP/IP network (port <i>3493</i> by default) to communicate with local or remote client programs. It is also responsible for communication security for driver access, whether by defining the NUT user account names and assigned protocol access permissions (for value-setting or commands; read access is anonymous), or by handling the TLS/SSL part where enabled.</p> <p><b>NUT Clients</b> <br/>
</p> <p>Practical work visible to end-users is done by a multitude of <i>NUT clients</i>, many of which are delivered by the project itself and more are created and maintained by the community at large. Some standard clients of note include:</p>

<p>•<b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) is a daemon to monitor primarily the states of UPSes (as opposed to other device types that NUT can handle) which power some power source units of this particular system, and based on how many PSUs are required for the system to run — initiates a local shutdown when too many UPSes are not in a healthy condition. Instances of this client allow a single UPS powering a whole rack or desk of computers to be seen by each of them (through a data server running on one of them, on a machine actually connected to the UPS — the &quot;primary&quot; system).</p>
<p><br/>
<b>Note</b>
<br/>
The upsmon client typically splits into two processes: an unprivileged one running with credentials of its RUN_AS_USER configured in the <b>upsmon.conf</b>(5) file (or a built-in/packaged default like nut, monuser or nobody) which does most of the work (including notification scripts called via NOTIFYCMD setting), and the part which remains owned by root to initiate the system shutdown by calling SHUTDOWNCMD when/if the time comes.</p>
<p>NUT deployments which desire higher-fidelity control (e.g. different systems shutting down after different time spent on battery) often couple the <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) with <b><a href="/docs/linux/man/8-upssched/">upssched</a></b>(8) as their NOTIFYCMD handler.</p><p>The &quot;primary&quot; system is usually also responsible for commanding the managed UPS to shut itself down and power up when the &quot;wall power&quot; returns (or to reset the load if it is already back), subject to UPS hardware capabilities. Most client integrations also stall the ultimate reboot/power-off of their machine, if its shut down was triggered by upsmon, and reboot after a long delay (if the machine is still alive). This combined approach allows to avoid the &quot;power race condition&quot;, when systems would otherwise remain shut down indefinitely (until someone comes and reboots them) just because external power returned when the shut down spree had already started.</p> 
<p>•<b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8) is a command-line client for anonymous read-only access, used to list devices served by a NUT data server, or to query data points reported by a particular device.</p>

<p>•<b>NUT-Monitor</b>(8) is a GUI client for read-only or read-write access.</p>

<p>•A suite of CGI clients can run on a web server like Apache or nginx to provide a simple HTML interface to your devices.</p>
<p>Many monitoring systems integrate with NUT (and through it — with a varied assortment of power devices), using either simple clients like upsc or upslog, or libraries and bindings provided by the project itself (e.g. C, C++, Python, Java in a nearby repository) or by third-party efforts (e.g. Perl, Go, C#, REST API).</p> <h3>NUT Run-time Nuances</h3>
<p>For many more notes, please see the Frequently Asked Questions document in NUT sources or on the web site. A copy may be delivered by your packaging.</p>
<p><b>&quot;File or directory not found&quot; messages</b> <br/>
</p> <p>When NUT daemon programs start, they check for existence of certain files they would create themselves (PID files, local sockets, etc.) and report when such file does not exist. Similarly, some programs try to signal an earlier instance (if the PID is known) and would report if that failed.</p>
<p>While this does look scary and confusing to people who use NUT for the first time and it greets them with what looks like error messages (we did work on improving the wording during the NUT v2.8.x release lineage due to frequent questions), these messages are in fact just a troubleshooting aspect that is useful at that point in program life cycle: if you expect &quot;other&quot; program instances to be running when they are not seen, this message helps catch the error. If this is a first run, so no &quot;other&quot; program instance’s artifacts should be there, the message says just that. If your program starts and sees an older instance already running, further behavior depends on the situation (e.g. did you start a copy to signal the already running daemon with some command? did you start a new copy and so any old one is assumed stuck and should be terminated automatically?)</p>
<p>The &quot;directory&quot; part of the wording, which may be present in these messages, comes from the standard system library. It does not mean you should blindly create a directory (or any other object) for the file names listed in such reports.</p>
<p>That said, NUT does use directories (known in code and the configure script options as --with-pidpath, --with-altpidpath and --with-statepath) which should be created and assigned certain permissions each (the latter two may overlap). Generally this is done either by packaging, or by manual steps according to documentation when building NUT from sources. On some platforms (e.g. Linux with systemd and its systemd-tmpfiles subsystem) they may be maintained at run-time by configuration files delivered to the system.</p>
<p>The message can also be seen from <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) being unable to populate the POWERDOWNFLAG if the location it points to (/etc/killpower by default) does not exist or is read-only, or from a late shutdown integration script like the nutshutdown hook if that location was un-mounted by the time it runs. It is recommended to store that file on a volatile file system (under /run on most modern distributions; typically the pidpath is located there too), which remains until reboot and disappears during reboot.</p> <p><b>User/Group Accounts</b> <br/>
</p> <p>Generally NUT daemon programs avoid running as a highly-privileged root account (on POSIX platforms), and drop privileges to run as the configured user and group accounts such as nut:nut.</p>

<p>•One notable exception is the <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) daemon which splits into a root-owned process which may trigger the OS shutdown routine, and an unprivileged process which does everything else.</p> <p><b>File system permissions</b> <br/>
</p> <p>When using NUT drivers with local communications media (USB or Serial ports), you must ensure that the unprivileged run-time account like nut:nut is allowed access to those device file system nodes. On many platforms this can be automated with subsystems like <i>udev</i>, <i>devd</i>, <i>hotplug</i>, <i>upower</i>; on others (older ones) you may have to chmod/chown/chgrp particular devfs nodes (whether on the persistent filesystem, or using an init-script for volatile implementations).</p>
<p>Note that there are several run-time locations for data and socket files of NUT’s privileged and unprivileged programs, and for configuration files. Access to these directories and individual files should be secured according to NUT documentation; NUT daemons will warn about lax permissions in their syslog or console messages. Generally, root:nut and 0640 permissions are correct for most of the files (so the run-time NUT programs may only read them but can not rewrite them, not even if there happens to be an exploitable code problem discovered in them over time).</p>
<p>It is also important to note that (except for <b><a href="/docs/linux/man/8-upslog/">upslog</a></b>(8)) no NUT daemons leave log files on their own: they send syslog messages, or write to stdout/stderr, and either or both of these streams can be saved to disk by the OS service integration (or a redirection from an init-script).</p> <p><b>NUT Drivers as Service instances</b> <br/>
</p> <p>Starting with NUT v2.8.0, on systems with service management frameworks (like Linux systemd or Solaris/illumos SMF) you may be even inadvertently using the <b>nut-driver-enumerator</b>(8) (also known as &quot;NDE&quot;) facility. This is a script, which may be also called automatically (via packaging on supported platforms) at start-up or may be running continuously as a service, to process the <b>ups.conf</b>(5) file and maintain the service units (with their dependencies) for each driver section separately.</p>
<p>This sometimes raises eyebrows when end-users try to manually start a NUT driver program (either directly or using <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) tool), and this either fails (because the device is already busy) or gets to conflict with the copy of the driver running as a service instance, and they begin to terminate each other.</p> <p><b>Configuring NUT Drivers</b> <br/>
</p> <p>To get started with the NUT server system, you should populate the <b>ups.conf</b>(5) file with a section per device, which informs both the respective drivers, and tools like service-aware <b>upsdrvsvcctl</b>(8) and <b>nut-driver-enumerator</b>(8) or the legacy <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8), and the <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) data server, to name a few.</p>
<p>In many typical cases, the <b><a href="/docs/linux/man/8-nut-scanner/">nut-scanner</a></b>(8) tool can get you started by discovering supported USB, Serial, SNMP, NetXML, IPMI devices, or remote NUT deployments using Avahi mDNS or the good old port-knocking scan. This tool would propose a complete section content that you can copy-paste into your ups.conf file (possibly review and adapt the contents first, to e.g. add a description meaningful to you like &quot;UPS in garage&quot;, etc.)</p> <p><b>Other configuration files</b> <br/>
</p> <p>NUT sample configuration files (packaged or seen in sources under https://github.com/networkupstools/nut/tree/master/conf directory) start with a heading comment about the minimal set of their required options. Note that many of these files can contain credentials (either for NUT roles, or for networked power devices as part of their NUT driver section configuration) and so these files and any of their backup copies should be secured accordingly.</p>
<p>The <b>nut.conf</b>(5) may be used by init-scripts or other system integration code (it notably contains the MODE setting to choose which profile of NUT services to start or not on this particular system).</p>
<p>On the NUT server you would need at least minimally configured: <b>ups.conf</b>(5), <b>upsd.conf</b>(5), <b>upsd.users</b>(5).</p>
<p>On the majority of NUT clients (meaning each system monitoring the UPS state so it knows when to trigger its local shutdown), you would need <b>upsmon.conf</b>(5) and depending on your setup, may need a custom NOTIFYCMD or SHUTDOWNCMD (if you script something complex), and/or <b>upssched.conf</b>(5) and a custom CMDSCRIPT for it.</p>
<p>For NUT CGI clients several files may need to be adapted and placed into certain directories according to their documentation: <b>hosts.conf</b>(5) and <b>upsset.conf</b>(5) for configuration, and upsstats-single.html and upsstats.html for HTML UI templates.</p>
<p>Other clients, whether delivered by NUT project (<b>NUT-Monitor</b>(8) GUI) or co-located (WMNut) or third-party (see https://networkupstools.org/projects.html) would probably support saving their settings or &quot;favorites&quot;. Do not forget to secure access to those files and their copies as well.</p> <h2>USER MANUAL PAGES</h2>
<p><br/>
<b>Note</b></p><p>This build of NUT was configured to deliver only manual pages for programs that were actually built. For more information about the ecosystem please see the NUT website listing at https://networkupstools.org/docs/man/index.html or the sources of these pages at https://github.com/networkupstools/nut/tree/master/docs/man</p>
 <h3>Configuration files</h3>
<p>•<b>nut.conf</b>(5)</p>

<p>•<b>ups.conf</b>(5)</p>

<p>•<b>upsd.conf</b>(5)</p>

<p>•<b>upsd.users</b>(5)</p>

<p>•<b>upsmon.conf</b>(5)</p>

<p>•<b>upssched.conf</b>(5)</p>

<p>•<b>hosts.conf</b>(5)</p>

<p>•<b>upsset.conf</b>(5)</p>

<p>•<b>upsstats.html</b>(5)</p> <h3>Daemons</h3>
<p>•<b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upssched/">upssched</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upslog/">upslog</a></b>(8)</p> <h3>Clients commands</h3>
<p>•<b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8)</p>

<p>•<b>NUT-Monitor</b>(8)</p> <h3>Configuration commands</h3>
<p>•<b>nutconf</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-nut-scanner/">nut-scanner</a></b>(8)</p> <h3>CGI programs</h3>
<p>•<b>upsimage.cgi</b>(8)</p>

<p>•<b>upsset.cgi</b>(8)</p>

<p>•<b>upsstats.cgi</b>(8)</p> <h3>Platform management</h3>
<p><b>Windows</b> <br/>
</p> 
<p>•<b>nut.exe</b>(8)</p> <h3>Driver control</h3>
<p>•<b>nut-driver-enumerator</b>(8)</p>

<p>•<b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8)</p>

<p>•<b>upsdrvsvcctl</b>(8)</p> <h3>Drivers</h3>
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

<p>•<b><a href="/docs/linux/man/8-victronups/">victronups</a></b>(8)</p> <h2>DEVELOPER MANUAL PAGES</h2>
<p>•<b>libupsclient-config</b>(1)</p>

<p>•<b><a href="/docs/linux/man/8-nut-recorder/">nut-recorder</a></b>(8)</p>

<p>•<b>skel</b>(8)</p>

<p>•<b>sockdebug</b>(8)</p> <h3>Client library</h3>
<p>•<b><a href="/docs/linux/man/3-libnutclient/">libnutclient</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-libnutclient_commands/">libnutclient_commands</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-libnutclient_devices/">libnutclient_devices</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-libnutclient_misc/">libnutclient_misc</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-libnutclient_tcp/">libnutclient_tcp</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-libnutclient_variables/">libnutclient_variables</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upsclient/">upsclient</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_add_host_cert/">upscli_add_host_cert</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_cleanup/">upscli_cleanup</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3)</p>

<p>•<b>upscli_tryconnect</b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_disconnect/">upscli_disconnect</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_get/">upscli_get</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_init/">upscli_init</a></b>(3)</p>

<p>•<b>upscli_set_default_connect_timeout</b>(3)</p>

<p>•<b>upscli_get_default_connect_timeout</b>(3)</p>

<p>•<b>upscli_init_default_connect_timeout</b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_list_next/">upscli_list_next</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_list_start/">upscli_list_start</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_readline/">upscli_readline</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_sendline/">upscli_sendline</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_splitaddr/">upscli_splitaddr</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_splitname/">upscli_splitname</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_ssl/">upscli_ssl</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>

<p>•<b>upscli_str_add_unique_token</b>(3)</p>

<p>•<b>upscli_str_contains_token</b>(3)</p> <h3>Device discovery library</h3>
<p>•<b><a href="/docs/linux/man/3-nutscan/">nutscan</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_add_device_to_device/">nutscan_add_device_to_device</a></b>(3)</p>

<p>•<b>nutscan_add_ip_range</b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_add_option_to_device/">nutscan_add_option_to_device</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_cidr_to_ip/">nutscan_cidr_to_ip</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_display_parsable/">nutscan_display_parsable</a></b>(3)</p>

<p>•<b>nutscan_display_sanity_check</b>(3)</p>

<p>•<b>nutscan_display_sanity_check_serial</b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_display_ups_conf/">nutscan_display_ups_conf</a></b>(3)</p>

<p>•<b>nutscan_display_ups_conf_with_sanity_check</b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_free_device/">nutscan_free_device</a></b>(3)</p>

<p>•<b>nutscan_free_ip_ranges</b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_get_serial_ports_list/">nutscan_get_serial_ports_list</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_init/">nutscan_init</a></b>(3)</p>

<p>•<b>nutscan_init_ip_ranges</b>(3)</p>

<p>•<b>nutscan_ip_ranges_iter_inc</b>(3)</p>

<p>•<b>nutscan_ip_ranges_iter_init</b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_new_device/">nutscan_new_device</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_avahi/">nutscan_scan_avahi</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_eaton_serial/">nutscan_scan_eaton_serial</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_ipmi/">nutscan_scan_ipmi</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_nut/">nutscan_scan_nut</a></b>(3)</p>

<p>•<b>nutscan_scan_nut_simulation</b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_snmp/">nutscan_scan_snmp</a></b>(3)</p>

<p>•<b><a href="/docs/linux/man/3-nutscan_scan_usb/">nutscan_scan_usb</a></b>(3)</p>

<p>•<b>nutscan_scan_xml_http_range</b>(3)</p>

<p>•<b>nutscan_stringify_ip_ranges</b>(3)</p>
<p>:!included-skip-title:</p> <h2>INTERNET RESOURCES</h2>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/ and specifically the NUT Documentation collection with the FAQ page and several books on different aspects of NUT usage and development, maintained as part of the project code base</p>

<p>•The NUT Configuration Examples book, maintained by Roger Price</p>

<p>•Project GitHub repository, wiki and issue tracker: https://github.com/networkupstools/nut</p>

<p>•Commonly referenced articles include:</p>
<p>•The NUT FAQ page</p>

<p>•Changing NUT daemon debug verbosity should be your first step in any troubleshooting</p>

<p>•Build prerequisites to make NUT from scratch on various Operating Systems documents the packages you might need to build NUT on about a dozen operating system distributions (most of those the NUT CI farm tests each development iteration on)</p>

<p>•Building NUT for in‐place upgrades or non‐disruptive tests details how to build a newer version of NUT than your system packaging provides (as a potential replacement of the older installation), e.g. to test if some issue got resolved or if an updated driver sees more information from your device; most such tests can be done without installing the new build into your system (not until you like it better than the current deployment)</p>

<p>•Specific bits of know-how and caveats regarding NUT for Windows</p> 
<p>•Related projects</p>

<p>•We are on Wikipedia: https://en.wikipedia.org/wiki/Network_UPS_Tools</p>

<p>•The &quot;UPS management protocol&quot;, Informational RFC 9271: https://datatracker.ietf.org/doc/html/rfc9271</p>
