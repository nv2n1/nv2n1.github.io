---

title: "vtysh(1)"
name: "vtysh"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vtysh/"
description: "vtysh – an integrated shell for FRRouting."
---

<p>vtysh – an integrated shell for FRRouting.</p> <h2>SYNOPSIS</h2>
<p>vtysh [ -b ]</p><p>vtysh [ -E ] [ -d daemon ] [ -c command ]</p><h2>DESCRIPTION</h2>
<p>vtysh is an integrated shell for the FRRouting suite of protocol daemons.</p> <h2>OPTIONS</h2>
<p>OPTIONS available for the vtysh command:</p> <dl> 
<dt><b>-b, --boot</b></dt> 
<dd>Execute boot startup configuration. It makes sense only if integrated config file is in use (not default in FRRouting). See Info file frr for more info.</dd>
</dl><dl> 
<dt><b>-c, --command command</b></dt> 
<dd>Specify command to be executed under batch mode. It behaves like -c option in any other shell - command is executed and vtysh exits. <p>It's useful for gathering info from FRRouting daemons or reconfiguring daemons from inside shell scripts, etc. Note that multiple commands may be executed by using more than one -c option and/or embedding linefeed characters inside the command string.</p> </dd>
</dl><dl> 
<dt><b>-d, --daemon daemon_name</b></dt> 
<dd>Specify which daemon to connect to. By default, vtysh attempts to connect to all FRRouting daemons running on the system. With this flag, one can specify a single daemon to connect to instead. For example, specifying '-d ospfd' will connect only to ospfd. This can be particularly useful inside scripts with -c where the command is targeted for a single daemon.</dd>
</dl><dl> 
<dt><b>-e, --execute command</b></dt> 
<dd>Alias for -c. It's here only for compatibility with Zebra routing software and older FRR versions. This will be removed in future.</dd>
</dl><dl> 
<dt><b>-E, --echo</b></dt> 
<dd>When the -c option is being used, this flag will cause the standard vtysh prompt and command to be echoed prior to displaying the results. This is particularly useful to separate the results when executing multiple commands.</dd>
</dl><dl> 
<dt><b>-C, --dryrun</b></dt> 
<dd>When the -C option is being used, this flag will check the config for syntatic validity.</dd>
</dl><dl> 
<dt><b>-m, --markfile</b></dt> 
<dd>Mark the input file with context ends, useful for cleanup of a config file that has a lot of extraneous space and end markers</dd>
</dl><dl> 
<dt><b>-n, --noerror</b></dt> 
<dd>When executing cli that does not invoke a vtysh shell, if an error occurs ignore it for purposes of return codes from vtysh.</dd>
</dl><dl> 
<dt><b>-H, --histfile</b></dt> 
<dd>Override the history file for vtysh commands. You can set <b>vtysh -H /dev/null</b> to turn logging of at all.</dd>
</dl><dl> 
<dt><b>-u, --user</b></dt> 
<dd>Restrict access to configuration commands by preventing use of the &quot;enable&quot; command. This option provides the same limited &quot;security&quot; as password-protected telnet access. <i>This security should not be relied on in production environments.</i> <p>Caveat emptor: VTYSH was never designed to be a privilege broker and is not built using secure coding practices. No guarantees of security are provided for this option and under no circumstances should this option be used to provide any semblance of secure read-only access to FRR.</p> </dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a usage message on standard output and exit.</dd>
</dl><dl> 
<dt><b>-t, --timestamp</b></dt> 
<dd>Print a timestamp before going to shell or reading the configuration file.</dd>
</dl><dl> 
<dt><b>--no-fork</b></dt> 
<dd>When used in conjunction with <b>-b</b>, prevents vtysh from forking children to handle configuring each target daemon.</dd>
</dl><h2>ENVIRONMENT VARIABLES</h2> <dl> 
<dt><b>VTYSH_PAGER</b></dt> 
<dd>This should be the name of the pager to use. Default is <i>more</i>.</dd> 
<dt><b>VTYSH_HISTFILE</b></dt> 
<dd>Override the history file for vtysh commands. Logging can be turned off using <b>VTYSH_HISTFILE=/dev/null vtysh</b>. Environment is preferred way to override the history file path over command line argument (-H/--histfile).</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b>/usr/lib/frr/vtysh</b></dt> 
<dd>The default location of the vtysh binary.</dd> 
<dt><b>/etc/frr/vtysh.conf</b></dt> 
<dd>The default location of the vtysh config file.</dd> 
<dt><b>/etc/frr/frr.conf</b></dt> 
<dd>The default location of the integrated FRRouting routing engine config file if integrated config file is in use.</dd> 
<dt><b>${HOME}/.history_frr</b></dt> 
<dd>Location of history of commands entered via cli</dd> 
<dt><b>$(PWD)/vtysh.log</b></dt> 
<dd>If the vtysh process is configured to output logs to a file, then you will find this file in the directory where you started vtysh.</dd>
</dl><h2>WARNING</h2>
<p>This man page is intended to be a quick reference for command line options. The definitive document is the info file frr latest or the documentation available on the project website at &lt;https://frrouting.org/&gt;.</p> <h2>DIAGNOSTICS</h2>
<p>The daemon may log to standard output, to a VTY, to a log file, or through syslog to the system logs. FRR supports many debugging options, see the Info file, web docs or source for details.</p> <h2>SEE ALSO</h2>
<p>frr-zebra(8), <a href="/docs/linux/man/1-vtysh/">vtysh</a>(1), frr-ripd(8), frr-ripngd(8), frr-ospfd(8), frr-ospf6d(8), frr-bgpd(8), frr-isisd(8), frr-babeld(8), frr-nhrpd(8), frr-pimd(8), frr-pbrd(8), frr-ldpd(8), frr-eigrpd(8), frr-staticd(8), frr-fabricd(8), frr-vrrpd(8), mtracebis(8) &lt;https://frrouting.org/&gt;</p> <h2>BUGS</h2>
<p>FRR eats bugs for breakfast. If you have food for the maintainers, please email &lt;&lt;dev@lists.frrouting.org&gt;&gt;.</p> <h2>Copyright</h2>
<p>2017, FRR</p>
