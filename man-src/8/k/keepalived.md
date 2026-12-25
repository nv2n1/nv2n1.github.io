---
title: "keepalived(8)"
name: "keepalived"
section: "8"
letter: "k"
url: "/docs/linux/man/8-keepalived/"
description: "keepalived – load-balancing and high-availability service"
---

<p>keepalived – load-balancing and high-availability service</p>
 <h2>SYNOPSIS</h2>
<pre><code>keepalived [-f|--use-file=FILE]
    [-P|--vrrp] [-C|--check]
    [-B|--no_bfd] [--all] [-l|--log-console]
    [-D|--log-detail]
    [-S|--log-facility={0-7|local{0-7}|user|daemon}]
    [-g|--log-file=FILE] [--flush-log-file]
    [-G|--no-syslog] [-X|--release-vips]
    [-V|--dont-release-vrrp]
    [-I|--dont-release-ipvs] [-R|--dont-respawn]
    [-n|--dont-fork] [-d|--dump-conf]
    [-p|--pid=FILE] [-r|--vrrp_pid=FILE]
    [-T|--genhash] [-c|--checkers_pid=FILE]
    [-a|--address-monitoring] [-b|--bfd_pid=FILE]
    [-s|--namespace=NAME] [-e|--all-config]
    [-i|--config-id id] [-x|--snmp]
    [-A|--snmp-agent-socket=FILE]
    [-u|--umask=NUMBER] [-m|--core-dump]
    [-M|--core-dump-pattern[=PATTERN]] [--signum=SIGFUNC]
    [-t|--config-test[=FILE]] [--perf[={all|run|end}]]
    [--debug[=debug-options]] [--no-mem-check]
    [--ignore-sigint] [-v|--version]
    [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Keepalived provides simple and robust facilities for load-balancing and high-availability. The load-balancing framework relies on the well-known and widely used Linux Virtual Server (IPVS) kernel module providing Layer4 load-balancing. Keepalived implements a set of checkers to dynamically and adaptively maintain and manage a load-balanced server pool according to their health. Keepalived also implements the VRRPv2 and VRRPv3 protocols to achieve high-availability with director failover.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -f, --use-file</b>=FILE</dt> 
<dd>Use the specified configuration file. The default configuration file is &quot;/etc/keepalived/keepalived.conf&quot;.</dd> 
<dt><b> -P, --vrrp</b></dt> 
<dd>Only run the VRRP subsystem. This is useful for configurations that do not use the IPVS load balancer.</dd> 
<dt><b> -C, --check</b></dt> 
<dd>Only run the healthcheck subsystem. This is useful for configurations that use the IPVS load balancer with a single director with no failover.</dd> 
<dt><b> -B, --no_bfd</b></dt> 
<dd>Don't run the BFD subsystem.</dd> 
<dt><b> --all</b></dt> 
<dd>Run all subsystems, even if they have no configuration.</dd> 
<dt><b> -l, --log-console</b></dt> 
<dd>Log messages to the local console. The default behavior is to log messages to syslog.</dd> 
<dt><b> -D, --log-detail</b></dt> 
<dd>Detailed log messages.</dd> 
<dt><b> -S, --log-facility</b>={0-7|local{0-7}|user|daemon}</dt> 
<dd>Set syslog facility to LOG_LOCAL[0-7], LOG_USER or LOG_DAEMON. The default syslog facility is LOG_DAEMON.</dd> 
<dt><b> -g, --log-file</b>=FILE</dt> 
<dd>Write log entries to FILE. FILE will have _vrrp, _healthcheckers, and _bfd inserted before the last '.' in FILE for the log output for those processes.</dd> 
<dt><b> --flush-log-file</b></dt> 
<dd>If using the -g option, the log file stream will be flushed after each write.</dd> 
<dt><b> -G, --no-syslog</b></dt> 
<dd>Do not write log entries to syslog. This can be useful if the rate of writing log entries is sufficiently high that syslog will rate limit them, and the -g option is used instead.</dd> 
<dt><b> -X, --release-vips</b></dt> 
<dd>Drop VIP on transition from signal.</dd> 
<dt><b> -V, --dont-release-vrrp</b></dt> 
<dd>Don't remove VRRP VIPs and VROUTEs on daemon stop. The default behavior is to remove all VIPs and VROUTEs when keepalived exits.</dd> 
<dt><b> -I, --dont-release-ipvs</b></dt> 
<dd>Don't remove IPVS topology on daemon stop. The default behavior it to remove all entries from the IPVS virtual server table when keepalived exits.</dd> 
<dt><b> -R, --dont-respawn</b></dt> 
<dd>Don't respawn child processes. The default behavior is to restart the VRRP and checker processes if either process exits.</dd> 
<dt><b> -n, --dont-fork</b></dt> 
<dd>Don't fork the daemon process. This option will cause keepalived to run in the foreground.</dd> 
<dt><b> -d, --dump-conf</b></dt> 
<dd>Dump the configuration data.</dd> 
<dt><b> -p, --pid</b>=FILE</dt> 
<dd>Use the specified pidfile for the parent keepalived process. The default pidfile for keepalived is &quot;/run/keepalived.pid&quot;, unless a network namespace is being used. See <b>NAMESPACES</b> below for more details.</dd> 
<dt><b> -r, --vrrp_pid</b>=FILE</dt> 
<dd>Use the specified pidfile for the VRRP child process. The default pidfile for the VRRP child process is &quot;/run/keepalived_vrrp.pid&quot;, unless a network namespace is being used.</dd> 
<dt><b> -T, --genhash</b></dt> 
<dd>Enter genhash utility mode. Previous versions of keepalived were shipped with a dedicated genhash utility. genhash is now part of the mainline code. We keep compatibility with previous genhash utility command line option. For more information please refer to the <a href="/docs/linux/man/1-genhash/">genhash</a>(1) manpage.</dd> 
<dt><b> -c, --checkers_pid</b>=FILE</dt> 
<dd>Use the specified pidfile for checkers child process. The default pidfile for the checker child process is &quot;/run/keepalived_checkers.pid&quot; unless a network namespace is being used.</dd> 
<dt><b> -a, --address-monitoring</b></dt> 
<dd>Log all address additions/deletions reported by netlink.</dd> 
<dt><b> -b, --bfd_pid</b>=FILE</dt> 
<dd>Use the specified pidfile for the BFD child process. The default pidfile for the BFD child process is &quot;/run/keepalived_bfd.pid&quot; unless a network namespace is being used.</dd> 
<dt><b> -s, --namespace</b>=NAME</dt> 
<dd>Run keepalived in network namespace NAME. See <b>NAMESPACES</b> below for more details.</dd> 
<dt><b> -e, --all-config</b></dt> 
<dd>Don't load if any configuration file is missing or cannot be read.</dd> 
<dt><b> -i, --config-id ID</b></dt> 
<dd>Use configuration id ID, for conditional configuration (defaults to hostname without the domain name).</dd> 
<dt><b> -x, --snmp</b></dt> 
<dd>Enable the SNMP subsystem.</dd> 
<dt><b> -A, --snmp-agent-socket</b>=FILE</dt> 
<dd>Use the specified socket for connection to SNMP master agent.</dd> 
<dt><b> -u, --umask</b>=NUMBER</dt> 
<dd>The umask specified in the usual numeric way - see man <a href="/docs/linux/man/2-umask/">umask</a>(2)</dd> 
<dt><b> -m, --core-dump</b></dt> 
<dd>Override the RLIMIT_CORE hard and soft limits to enable keepalived to produce a coredump in the event of a segfault or other failure. This is most useful if keepalived has been built with 'make debug'. Core dumps will be created in /, unless keepalived is run with the --dont-fork option, in which case they will be created in the directory from which keepalived was run, or they will be created in the directory of a configuraton file if the fault occurs while reading the file.</dd> 
<dt><b> -M, --core-dump-pattern</b>[=PATTERN]</dt> 
<dd>Sets option --core-dump, and also updates /proc/sys/kernel/core_pattern to the pattern specified, or 'core' if none specified. Provided the parent process doesn't terminate abnormally, it will restore /proc/sys/kernel/core_pattern to its original value on exit. <p><b>Note:</b> This will also affect any other process producing a core dump while keepalived is running.</p> </dd> 
<dt><b> --signum</b>=PATTERN</dt> 
<dd>Returns the signal number to use for STOP, RELOAD, DATA, STATS, STATS_CLEAR, JSON and TDATA. For example, to stop keepalived running, execute:</dd>
<dd> <pre>kill -s $(keepalived --signum=STOP) $(cat /run/keepalived.pid)</pre> </dd></dl>
<dl> 
<dt><b> -t, --config-test</b>[=FILE]</dt> 
<dd>Keepalived will check the configuration file and exit with non-zero exit status if there are errors in the configuration, otherwise it exits with exit status 0 (see <b>Exit status</b> below for details). <p>Rather that writing to syslog, it will write diagnostic messages to stderr unless file is specified, in which case it will write to the file.</p> </dd> 
<dt><b> --perf</b>[={all|run|end}]</dt> 
<dd>Record perf data for vrrp process. Data will be written to /perf_vrrp.data. The data recorded is for use with the perf tool.</dd> 
<dt><b> --no-mem-check</b></dt> 
<dd>Disable malloc() etc mem-checks if they have been compiled into keepalived.</dd> 
<dt><b> --ignore-sigint</b></dt> 
<dd>Disable SIGINT handling (defaults to terminating keepalived). This is needed for running keepalived under GDB.</dd> 
<dt><b> --debug</b>[=debug-options]]</dt> 
<dd>Enables debug options if they have been compiled into keepalived. <i>debug-options</i> is made up of a sequence of strings of the form Ulll. <br/> The upper case letter specifies the debug option, and the lower case letters specify for which processes the option is to be enabled. <br/> If a debug option is not followed by any lower case letters, the debug option is enabled for all processes.</dd>
</dl>

<p>The characters to identify the processes are:</p><table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;">Chr</td> <td>Process</td> </tr> <tr> <td style="text-align: center;">p</td> <td>Parent process</td> </tr> <tr> <td style="text-align: center;">b</td> <td>BFD process</td> </tr> <tr> <td style="text-align: center;">c</td> <td>Checker process</td> </tr> <tr> <td style="text-align: center;">v</td> <td>VRRP process</td> </tr>
</table>
<p>The characters used to identify the debug options are:</p>
<table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;">Chr</td> <td>Debug option</td> </tr> <tr> <td style="text-align: center;">D</td> <td>Epoll thread dump</td> </tr> <tr> <td style="text-align: center;">E</td> <td>Epoll debug</td> </tr> <tr> <td style="text-align: center;">F</td> <td>VRRP fd debug</td> </tr> <tr> <td style="text-align: center;">N</td> <td>Netlink timers</td> </tr> <tr> <td style="text-align: center;">P</td> <td>Network timestamp</td> </tr> <tr> <td style="text-align: center;">X</td> <td>Regex timers</td> </tr> <tr> <td style="text-align: center;">M</td> <td>Email alert debug</td> </tr> <tr> <td style="text-align: center;">T</td> <td>Timer debug</td> </tr> <tr> <td style="text-align: center;">S</td> <td>TSM debug</td> </tr> <tr> <td style="text-align: center;">R</td> <td>Regex debug</td> </tr> <tr> <td style="text-align: center;">B</td> <td>Smtp connect debug</td> </tr> <tr> <td style="text-align: center;">U</td> <td>Checksum diagnostics</td> </tr> <tr> <td style="text-align: center;">O</td> <td>Track process debug</td> </tr> <tr> <td style="text-align: center;">A</td> <td>Track process debug with extra detail</td> </tr> <tr> <td style="text-align: center;">C</td> <td>Parser (config) debug</td> </tr> <tr> <td style="text-align: center;">H</td> <td>Checker debug</td> </tr> <tr> <td style="text-align: center;">Z</td> <td>Memory alloc/free error debug</td> </tr> <tr> <td style="text-align: center;">G</td> <td>VRRP recvmsg() debug</td> </tr> <tr> <td style="text-align: center;">J</td> <td>VRRP recvmsg() log rx data</td> </tr> <tr> <td style="text-align: center;">V</td> <td>Script debugging</td> </tr> <tr> <td style="text-align: center;">K</td> <td>Dump keywords</td> </tr>
</table>
<p><b>Example:</b> --debug=DvEcvNR</p> <dl> 
<dt><b> -v, --version</b></dt> 
<dd>Display the version and exit.</dd> 
<dt><b> -h, --help</b></dt> 
<dd>Display this help message and exit.</dd>
</dl> <h3>Exit status:</h3>
<dl> 
<dt>0</dt> 
<dd>if OK</dd> 
<dt>1</dt> 
<dd>if unable to malloc memory</dd> 
<dt>2</dt> 
<dd>if cannot initialise subsystems</dd> 
<dt>3</dt> 
<dd>if running with --config-test and configuration cannot be run</dd> 
<dt>4</dt> 
<dd>if running with --config-test and there are configuration errors but keepalived will run after modifying the configuration</dd> 
<dt>5</dt> 
<dd>if running with --config-test and script security hasn't been enabled but scripts are configured.</dd>
</dl> <h2>NAMESPACES</h2>
<p><b>keepalived</b> can be run in a network namespace (see <b>keepalived.conf</b>(5) for configuration details). When run in a network namespace, a local mount namespace is also created, and /run/keepalived/keepalived_NamespaceName is mounted on /run/keepalived. By default, pid files with the usual default names are then created in /run/keepalived from the perspective of a process in the mount namespace, and they will be visible in /run/keepalived/keepalived_NamespaceName for a process running in the default mount namespace.</p>
 <h2>SIGNALS</h2>
<p><b>keepalived</b> reacts to a set of signals. You can send a signal to the parent <b>keepalived</b> process using the following:</p>
<dl> 
 
<dd> <pre>kill -SIGNAL $(cat /run/keepalived.pid)</pre> </dd>
</dl>
<p>or better:</p>
<dl> 
 
<dd> <pre>kill -s $(keepalived --signum=SIGFUNC) $(cat /run/keepalived.pid)</pre> </dd>
</dl>
<p>Note that if the first option is used, -SIGNAL must be replaced with the actual signal you are trying to send, e.g. with HUP. So it then becomes:</p>
<dl> 
 
<dd> <pre>kill -HUP $(cat /run/keepalived.pid)</pre> </dd>
</dl>
<p>Signals other than for STOP, RELOAD, DATA and STATS may change depending on the kernel, and also what functionality is included in the version of the keepalived depending on the build options used.</p>
<dl> 
<dt><b>HUP<b> or </b><b>SIGFUNC=RELOAD</b></b></dt> 
<dd>This causes <b>keepalived</b> to close down all interfaces, reload its configuration, and start up with the new configuration.</dd>
<dd><b>Note:</b> If a virtual_ipaddress, virtual_route or virtual_rule is being moved from one VRRP instance to another one, two reloads will be necessary, the first to remove the virtual ipaddress/route/rule, and the second reload to add it to the VRRP instance it is now to be configured on. Failing to do this can result in the ipaddress/route/rule not being configured on the new instance if both the old and new instances are in master state. It will usually work with a single reload, however, if either of the VRRP instances is not in MASTER state or if the VRRP instance the ipaddress/route/rule the VRRP instance is being <b>added to</b> is later in the original configuration file than the instance it is being removed from. <b>Note2:</b> If a configuration is running with SNMP enable, and then a reload is done with a configuration that does not enable SNMP, it is not possible to subsequently re-enable SNMP. The reason for this is not currently understood.</dd></dl>
<dl> 
<dt><b>TERM<b>, </b><b>INT</b><b> or </b><b>SIGFUNC=STOP</b></b></dt> 
<dd><b>keepalived</b> will shut down.</dd> 
<dt><b>USR1<b> or </b><b>SIGFUNC=DATA</b></b></dt> 
<dd>Write configuration data to <b>/tmp/keepalived.data or file configured by state_dump_file</b></dd> 
<dt><b>USR2<b> or </b><b>SIGFUNC=STATS</b></b></dt> 
<dd>Write statistics info to <b>/tmp/keepalived.stats or file configured by stats_dump_file</b></dd> 
<dt><b>SIGFUNC=STATS_CLEAR</b></dt> 
<dd>Write statistics info to <b>/tmp/keepalived.stats or file configured by stats_dump_file</b> and clear the statistics counters</dd> 
<dt><b>SIGFUNC=JSON</b></dt> 
<dd>Write configuration data in JSON format to <b>/tmp/keepalived.json or file configured by json_dump_file</b></dd> 
<dt><b>SIGFUNC=TDATA</b></dt> 
<dd>This causes <b>keepalived</b> to write the current state of its internal threads to the log</dd>
</dl> <h2>USING KEEPALIVED WITH FIREWALLD</h2>
<p>If you are running a firewall (see <b>firewalld</b>(8)<b>)</b> you must allow VRRP protocol traffic through the firewall. For example if this instance of <b><a href="/docs/linux/man/8-keepalived/">keepalived</a>(8)</b> has a peer node on IPv4 address 192.168.0.1:</p>
<dl> 
 
<dd> <pre># firewall-cmd \
    --add-rich-rule=&quot;rule family='ipv4' \
                     source address='192.168.0.1' \
                     protocol value='vrrp' accept&quot; --permanent
# firewall-cmd --reload</pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>keepalived.conf</b>(5), <b><a href="/docs/linux/man/8-ipvsadm/">ipvsadm</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Ryan O'Hara &lt;rohara@redhat.com&gt;</p>
