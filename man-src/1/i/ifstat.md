---

title: "ifstat(1)"
name: "ifstat"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ifstat/"
description: "ifstat – Report InterFace STATistics"
---

<p>ifstat – Report InterFace STATistics</p> <h2>SYNOPSIS</h2>
<pre><code>ifstat [-a] [-l] [-z] [-n] [-v] [-h] [-t] [-i if0,if1,...] [-d drv[:opt]] [-s [comm@][#]host[/nn]] [-T] [-A] [-w] [-W] [-S] [-b] [-q] [delay[/delay] [count]]</code></pre><h2>DESCRIPTION</h2>
<p>Ifstat is a little tool to report interface activity, just like iostat/vmstat do for other system statistics.</p> <h2>OPTIONS</h2>
<p><b>ifstat</b> accepts the following options:</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>Enables monitoring of loopback interfaces for which statistics are available. By default, ifstat monitors all non-loopback interfaces that are up.</dd> 
<dt><b>-a</b></dt> 
<dd>Enables monitoring of all interfaces found for which statistics are available.</dd> 
<dt><b>-z</b></dt> 
<dd>Hides interface which counters are null, eg interfaces that are up but not used.</dd> 
<dt><b>-i</b></dt> 
<dd>Specifies the list of interfaces to monitor, separated by commas (if an interface name has a comma, it can be escaped with '\'). Multiple instances of the options are added together.</dd> 
<dt><b>-s</b></dt> 
<dd>Equivalent to <b>-d snmp:[comm@][#]host[/nn]]</b> to poll a remote host through SNMP. See below for details.</dd> 
<dt><b>-h</b></dt> 
<dd>Displays a short help message.</dd> 
<dt><b>-n</b></dt> 
<dd>Turns off displaying the header periodically.</dd> 
<dt><b>-t</b></dt> 
<dd>Adds a timestamp at the beginning of each line.</dd> 
<dt><b>-T</b></dt> 
<dd>Reports total bandwidth for all monitored interfaces.</dd> 
<dt><b>-A</b></dt> 
<dd>Disables use of interface indexes: by default, when polling mechanism is index based (snmp, ifmib), ifstat remembers indexes of monitored interfaces to poll only them. However, if interfaces indexes change often (new interfaces added, etc), you might loose some stats, hence this flag. Note that if you ask ifstat to monitor a non existent interface, it will poll all interfaces until it finds the requested one (regardless of this flag) so you can poll for an interface that goes up and down.</dd> 
<dt><b>-w</b></dt> 
<dd>Uses fixed width columns, instead of enlarging them if needed for interfaces names to fit.</dd> 
<dt><b>-W</b></dt> 
<dd>Wrap lines that are larger than the terminal width (implies -w). Wrapped lines are prefixed with a cycling letter to ease reading.</dd> 
<dt><b>-S</b></dt> 
<dd>Keep stats updated on the same line if possible (no scrolling nor wrapping).</dd> 
<dt><b>-b</b></dt> 
<dd>Reports bandwidth in kbits/sec instead of kbytes/sec.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode, warnings are not printed.</dd> 
<dt><b>-v</b></dt> 
<dd>Displays version and the compiled-in drivers.</dd> 
<dt><b>-d</b></dt> 
<dd>Specifies a driver to use to gather stats and an eventual option for this driver separated of the driver name by a colon. If this is not specified, ifstat uses the first driver compiled in, with no options. <p>The following drivers are available (depending on the operating system and compile-time options, not all of them might be present):</p> </dd>
</dl> <dl> 
<dt><b>proc</b></dt> 
<dd>This driver gets statistics from Linux's /proc/net/dev file. An alternate file name to get stats from can be passed as the option.</dd> 
<dt><b>ifmib</b></dt> 
<dd>This driver gets statistics from FreeBSD's ifmib sysctl. It doesn't accept any options.</dd> 
<dt><b>kstat</b></dt> 
<dd>This driver gets statistics from Solaris kstat interface. It doesn't accept any options.</dd> 
<dt><b>ifdata</b></dt> 
<dd>This driver gets statistics using SIOCGIFDATA ioctl under IRIX and OpenBSD (different semantics). It doesn't accept any options.</dd> 
<dt><b>route</b></dt> 
<dd>This driver gets statistics using routing sysctl on BSD based systems. It doesn't accept any options.</dd> 
<dt><b>kvm</b></dt> 
<dd>This driver gets statistics by reading the kernel live structures. It accepts an option specifying which files/devices to use in the following format : [execfile][,[corefile][,swapfile]] (see <i>kvm_open</i>(3) for details on those fields). If a null string is passed for a parameter, the system default will be used for it. <p>Note that for this driver to work, ifstat needs to have read access to the system memory device. This is usually done by running it as root, or by installing setgid mem or kmem. ifstat will NOT install setgid by default; It is up to you to decide if you trust it.</p> </dd> 
<dt><b>dlpi</b></dt> 
<dd>This driver gets statistics using the DLPI streams interface available on HP-UX. An alternate device to query statistics from can be passed as the option (default is /dev/dlpi).</dd> 
<dt><b>win32</b></dt> 
<dd>This driver gets statistics using the GetIfTable interface available on Win32 systems. It doesn't accept any options.</dd> 
<dt><b>snmp</b></dt> 
<dd>This driver gets statistics through SNMP. The option, in the form [comm@][#]host[/nn]], specifies the host and eventual community to poll. Default community is public, but can be changed by prepending &quot;comm@&quot; to the hostname. If host starts by a #, interface names are generated from their index as `ifNN' (this is a workaround for some equipments that give all interfaces the same description). Default host is localhost, and this will be used by default if snmp is the only available driver. <p>The driver will try to poll several interfaces at once by grouping requests in SNMP packets. By default interfaces will be polled by group of 8. If this doesn't work well with your equipments, you can lower that number by suffixing the hostname with /nn, where nn is the number of interfaces to poll at once. You can also increase the number if you want to poll a large number of interfaces efficiently and if your server supports it.</p> </dd>
</dl> 
<dl> 
<dt><b>delay</b></dt> 
<dd><b>delay</b> is the delay between updates in seconds, which defaults to 1. A decimal number can be specified for intervals shorter than a second. (minimum 0.1) <p>A second delay can also be specified (separated from the first one by a '/'). In that case the first delay will be used for the first poll after start and the second one will be used for all following polls (This can be used to have a &quot;fast&quot; start when running for a long while with a big delay).</p> </dd> 
<dt><b>count</b></dt> 
<dd><b>count</b> is the number of updates before stopping. If not specified, it is unlimited.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>vmstat</i>(1), <i><a href="/docs/linux/man/1-iostat/">iostat</a></i>(1)</p> <h2>AUTHOR</h2>
<p>Gaël Roualland, &lt;gael.roualland@dial.oleane.com&gt;</p>
