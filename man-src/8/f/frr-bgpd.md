---
title: "frr-bgpd(8)"
name: "frr-bgpd"
section: "8"
letter: "f"
url: "/docs/linux/man/8-frr-bgpd/"
description: "frr-bgpd – a BGPv4, BGPv4+, BGPv4- routing engine for use with FRRouting."
---

<p>frr-bgpd – a BGPv4, BGPv4+, BGPv4- routing engine for use with FRRouting.</p> <h2>SYNOPSIS</h2>
<p>bgpd [-h] [-v]</p><p>bgpd [-d|-t|-dt] [-C] [-f config-file] [-i pid-file] [-z zclient-path] [-u user] [-g group] [-A vty-addr] [-P vty-port] [-M module[:options]] [-N pathspace] [--vty_socket vty-path] [--moduledir module-path]</p><h2>DESCRIPTION</h2>
<p>bgpd is a routing component that works with the FRRouting routing engine.</p> <h2>OPTIONS</h2>
<p>OPTIONS available for the bgpd command:</p> <h3>HELP AND VERSION</h3> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print a short description of the daemon's command line options.</dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Print version and build information for the daemon.</dd>
</dl><p>Both of these options inhibit normal operation and will immediately exit.</p> <h3>PROCESS CONTROL</h3>
<p>These options control background operation:</p> <dl> 
<dt><b>-d, --daemon</b></dt> 

</dl> <p>Launches the process in background/daemon mode, forking and detaching from the terminal.</p><p>The parent process will delay its exit until the daemon/child has finished its initialization and has entered its main loop. This is important for zebra startup because the other daemons will attempt to connect to zebra. A return from zebra -d guarantees its readiness to accept these connections.</p><dl> 
<dt><b>-t, --terminal</b></dt> 
<dd>Opens an interactive VTY session on the terminal, allowing for both state and configuration operations. Note that the terminal starts operating after startup has completed and the configuration file has been loaded. <p>The process will exit when end of file is detected on the terminal. It is possible to daemonize a process started with -t (but without -d) by sending SIGQUIT to the process (normally mapped to a ^keypress.)</p> </dd>
</dl><p>The combination of <b>--daemon</b> and <b>--terminal</b> will delay the daemon from going into background until the terminal session ends (by end of file.)</p>
<p>If the process receives SIGINT (e.g. a ^C keypress) in this mode, it will exit instead of daemonizing.</p>
<p>It is safe to suspend (SIGTSTP / ^Z) the terminal session opened by the previous two options; this will only stop the terminal but not the protocol daemon itself (which runs in a separate second process.)</p> <h3>CONFIGURATION AND PATHS</h3>
<p>The following options control configuration and file system locations for frr processes:</p> <dl> 
<dt><b>-f, --config_file config-file</b></dt> 
<dd>Specify a configuration file to be used instead of the default /etc/frr/&lt;daemon&gt;.conf file. <p>Note that the daemon will attempt to write to this file if the write file command is issued on its VTY interface or through vtysh.</p> </dd>
</dl><dl> 
<dt><b>-C, --dryrun</b></dt> 
<dd>Load the configuration file and check its validity, then exit.</dd>
</dl><dl> 
<dt><b>-i, --pid_file pid-file</b></dt> 
<dd>Output a pid file to a location other than the default /var/run/frr/&lt;daemon&gt;.pid.</dd>
</dl><dl> 
<dt><b>-z, --socket zclient-path</b></dt> 
<dd>Override the path of the ZAPI socket used to communicate between zebra and the various protocol daemons. The default is /var/run/frr/zserv.api. The value of this option must be the same across all daemons.</dd>
</dl><dl> 
<dt><b>-N, --pathspace pathspace</b></dt> 
<dd>Insert pathspace into all default paths, changing the defaults to: <p>/etc/frr/pathspace/&lt;daemon&gt;.conf /var/run/frr/pathspace/&lt;daemon&gt;.pid /var/run/frr/pathspace/&lt;daemon&gt;.vty /var/run/frr/pathspace/zserv.api</p> <p>´.´ and ´/´ characters will not be accepted in pathspace, but the empty string will be accepted.</p> <p>Note that this only changes the respective defaults, it has no effect on the respective path if the -f, -i, -z or --vty_socket options are used.</p> <p>The purpose of this option is to easily group all file system related bits together for running multiple fully-separate &quot;logical routers&quot; on a system, particularly with Linux network namespaces. Groups of daemons running with distinct pathspace values will be completely unaware of each other and not interact in any way.</p> <p>This option does not do any system setup (like network namespaces.) This must be done by the user, for example by running:</p> <p>ip netns exec namespace &lt;daemon&gt; -N namespace</p> </dd>
</dl><h3>PROCESS CREDENTIALS</h3> <dl> 
<dt><b>-u, --user user</b></dt> 
<dd>(default: frr)</dd>
</dl><dl> 
<dt><b>-g, --group group</b></dt> 
<dd>(default: frr) <p>Change the user/group which the daemon will switch to.</p> </dd>
</dl><dl> 
<dt><b>-S, --skip_runas</b></dt> 
<dd>Skip setting the process effective user and group.</dd>
</dl><p>Note that there is an additional group, frrvty, which controls group ownership of the VTY sockets. The name of this group cannot currently be changed, and user must be a member of this group.</p> <h3>VTY SETUP</h3>
<p>These following options control the daemon's VTY (interactive command line) interface. The interface is available over TCP, using the telnet protocol, as well as through the vtysh frontend.</p> <dl> 
<dt><b>-A, --vty_addr vty-addr</b></dt> 
<dd>Specify an IP/IPv6 address to bind the TCP VTY interface to. It is generally recommended to specify ::1 or 127.0.0.1. For reasons of backwards compatibility, the default is to listen on all interfaces.</dd>
</dl><dl> 
<dt><b>-P, --vty_port vty-port</b></dt> 
<dd>Override the daemon's default TCP VTY port (each daemon has a different default value upwards of 2600, listed below.) Specifying 0 disables the TCP VTY interface. <p>Default ports are::</p> </dd>
</dl> 
<pre>zebra           2601
ripd            2602
ripngd          2603
ospfd           2604
bgpd            2605
ospf6d          2606
isisd           2608
babeld          2609
nhrpd           2610
pimd            2611
ldpd            2612
eigrpd          2613
pbrd            2615
staticd         2616
bfdd            2617
fabricd         2618
vrrpd           2619
</pre>
<p>Port 2607 is used for ospfd's Opaque LSA API.</p><dl> 
<dt><b>--vty_socket vty-path</b></dt> 
<dd>Overrides the directory used for the &lt;daemon&gt;.vty sockets. vtysh connects to these sockets in order to access each daemon's VTY. Default: /var/run/frr[/&lt;pathspace&gt;] <p>NB: Unlike the other options, this option specifies a directory, not a full path.</p> <p>This option is primarily used by the SNAP packaging system, its semantics may change. It should not be necessary in most other scenarios.</p> </dd>
</dl><h3>MODULE LOADING</h3>
<p>frr supports optional dynamically loadable modules, although these can only be loaded at startup. The set of available modules may vary across distributions and packages, and modules may be available for installation as separate packages.</p> <dl> 
<dt><b>-M, --module module[:options]</b></dt> 
<dd>Load a module named module, optionally passing options to it. <p>If there is a ´/´ character in module, the value is assumed to be a pathname to a module.</p> <p>If there is no ´/´ character, the module directory (see next option) is searched first for a module named &quot;&lt;daemon&gt;_&lt;module&gt;.so&quot;, then for &quot;&lt;module&gt;.so&quot;. This allows for a module to exist in variations appropriate for particular daemons, e.g. zebra_snmp and bgp_snmp, with the correct one selected by -M snmp.</p> <p>The meaning of options is specific to the module being loaded. Most modules currently ignore it.</p> <p>Modules are loaded in the order as listed on the command line. This is not generally relevant.</p> </dd>
</dl><dl> 
<dt><b>--moduledir module-path</b></dt> 
<dd>Look for modules in the module-path directory instead of the default /usr/lib/frr/modules. (This path is not affected by the -N option.)</dd>
</dl><p>The list of loaded modules can be inspected at runtime with the show modules VTY command.</p> <dl> 
<dt><b>-p, --bgp_port &lt;port&gt;</b></dt> 
<dd>Set the bgp protocol's port number. When port number is 0, that means do not listen bgp port.</dd>
</dl><dl> 
<dt><b>-l, --listenon</b></dt> 
<dd>Specify a specific IP address for bgpd to listen on, rather than its default of <b>0.0.0.0</b> / <b>::</b>. This can be useful to constrain bgpd to an internal address, or to run multiple bgpd processes on one host.</dd>
</dl><dl> 
<dt><b>-n, --no_kernel</b></dt> 
<dd>Do not install learned routes into the linux kernel. This option is useful for a route-reflector environment or if you are running multiple bgp processes in the same namespace. This option is different than the --no_zebra option in that a ZAPI connection is made.</dd>
</dl><dl> 
<dt><b>-e, --ecmp</b></dt> 
<dd>Run BGP with a limited ecmp capability, that is different than what BGP was compiled with. The value specified must be greater than 0 and less than or equal to the MULTIPATH_NUM specified on compilation.</dd>
</dl><dl> 
<dt><b>-Z, --no_zebra</b></dt> 
<dd>Do not communicate with zebra at all. This is different than the --no_kernel option in that we do not even open a ZAPI connection to the zebra process.</dd>
</dl><dl> 
<dt><b>-s, --socket_size</b></dt> 
<dd>When opening tcp connections to our peers, set the socket send buffer size that the kernel will use for the peers socket. This option is only really useful at a very large scale. Experimentation should be done to see if this is helping or not at the scale you are running at.</dd>
</dl><h3>LABEL MANAGER</h3> <dl> 
<dt><b>-I, --int_num</b></dt> 
<dd>Set zclient id. This is required when using Zebra label manager in proxy mode.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b>/usr/lib/frr/bgpd</b></dt> 
<dd>The default location of the bgpd binary.</dd> 
<dt><b>/etc/frr/bgpd.conf</b></dt> 
<dd>The default location of the bgpd config file.</dd> 
<dt><b>$(PWD)/bgpd.log</b></dt> 
<dd>If the bgpd process is configured to output logs to a file, then you will find this file in the directory where you started bgpd.</dd>
</dl><h2>WARNING</h2>
<p>This man page is intended to be a quick reference for command line options. The definitive document is the info file frr latest or the documentation available on the project website at &lt;https://frrouting.org/&gt;.</p> <h2>DIAGNOSTICS</h2>
<p>The daemon may log to standard output, to a VTY, to a log file, or through syslog to the system logs. FRR supports many debugging options, see the Info file, web docs or source for details.</p> <h2>SEE ALSO</h2>
<p>frr-zebra(8), <a href="/docs/linux/man/1-vtysh/">vtysh</a>(1), frr-ripd(8), frr-ripngd(8), frr-ospfd(8), frr-ospf6d(8), frr-bgpd(8), frr-isisd(8), frr-babeld(8), frr-nhrpd(8), frr-pimd(8), frr-pbrd(8), frr-ldpd(8), frr-eigrpd(8), frr-staticd(8), frr-fabricd(8), frr-vrrpd(8), mtracebis(8) &lt;https://frrouting.org/&gt;</p> <h2>BUGS</h2>
<p>FRR eats bugs for breakfast. If you have food for the maintainers, please email &lt;&lt;dev@lists.frrouting.org&gt;&gt;.</p> <h2>Copyright</h2>
<p>2017, FRR</p>
