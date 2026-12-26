---
title: "ifquery(8)"
name: "ifquery"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifquery/"
description: "ifup – bring a network interface up"
---

<p>ifup – bring a network interface up</p>
<p>ifdown - take a network interface down</p>
<p>ifquery - parse interface configuration</p> <h2>SYNOPSIS</h2>
<p>ifup [-nv] [--no-act] [--verbose] [-i FILE|--interfaces=FILE] [--state-dir=DIR] [--allow CLASS] -a|IFACE... ifup -h|--help ifup -V|--version</p><p>ifdown [-nv] [--no-act] [--verbose] [-i FILE|--interfaces=FILE] [--state-dir=DIR] [--allow CLASS] -a|IFACE...</p><p>ifquery [-nv] [--verbose] [-i FILE|--interfaces=FILE] [--state-dir=DIR] [--allow CLASS] IFACE...</p><p>ifquery -l|--list [-nv] [--verbose] [-i FILE|--interfaces=FILE] [--state-dir=DIR] [--allow CLASS] [-a|IFACE...]</p><p>ifquery --state [--state-dir=DIR] [--allow CLASS] [-a|IFACE...]</p><h2>DESCRIPTION</h2>
<p>The <b>ifup</b> and <b>ifdown</b> commands may be used to configure (or, respectively, deconfigure) network interfaces based on interface definitions in the file <i>/etc/network/interfaces</i>. <b>ifquery</b> command may be used to parse interfaces configuration.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>If given to <b>ifup</b>, affect all interfaces marked <b>auto</b>. Interfaces are brought up in the order in which they are defined in <i>/etc/network/interfaces</i>. Combined with <b>--allow</b>, acts on all interfaces of a specified class instead. If given to <b>ifdown</b>, affect all defined interfaces. Interfaces are brought down in the order in which they are currently listed in the state file. Only interfaces defined in <i>/etc/network/interfaces</i> will be brought down.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force configuration or deconfiguration of the interface.</dd> 
<dt><b>--ignore-errors</b></dt> 
<dd>If any of the commands of scripts fails, continue.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--allow=</b><i>CLASS</i></dt> 
<dd>Only allow interfaces listed in an <i>allow-CLASS</i> line in <i>/etc/network/interfaces</i> to be acted upon.</dd> 
<dt><b>-i</b> <i>FILE</i>, <b>--interfaces=</b><i>FILE</i></dt> 
<dd>Read interface definitions from <i>FILE</i> instead of from <i>/etc/network/interfaces</i>.</dd> 
<dt><b>--state-dir=</b><i>DIR</i></dt> 
<dd>Keep interface state in <i>DIR</i> instead of in <i>/run/network</i>.</dd> 
<dt><b>-X</b><i> PATTERN, </i><b>--exclude=</b><i>PATTERN</i></dt> 
<dd>Exclude interfaces from the list of interfaces to operate on by the <i>PATTERN</i>. <i>PATTERN</i> uses a usual shell glob syntax. If shell wildcards are not used, it must match the exact interface name. This option may be specified multiple times resulting in more than one pattern being excluded.</dd> 
<dt><b>-o</b><i> OPTION</i><b><b>=</b></b><i><b>VALUE</b></i></dt> 
<dd>Set <i>OPTION</i> to <i>VALUE</i> as though it were in <i>/etc/network/interfaces</i>.</dd> 
<dt><b>-n</b>, <b>--no-act</b></dt> 
<dd>Don't configure any interfaces or run any &quot;up&quot; or &quot;down&quot; commands.</dd> 
<dt><b>--no-mappings</b></dt> 
<dd>Don't run any mappings. See <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) for more information about the mapping feature.</dd> 
<dt><b>--no-scripts</b></dt> 
<dd>Don't run any scripts under /etc/network/if-*.d/</dd> 
<dt><b>--no-loopback</b></dt> 
<dd>Disable special handling of the loopback interface. By default, the loopback interface (<i>lo</i> on Linux) is predefined internally as an auto interface, so it's brought up on <b>ifup -a</b> automatically. In the case the loopback device is redefined by user, the interface is configured just once anyway. If, however, another interface is also defined as loopback, it's configured as usual. Specifying this option disables this behaviour, so the loopback interface won't be configured automatically.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show copyright and version information.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show commands as they are executed.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>For <b>ifquery</b>, list all the interfaces which match the specified class. If no class specified, prints all the interfaces listed as <b>auto</b>.</dd> 
<dt><b>--state</b></dt> 
<dd>For <b>ifquery</b>, dump the state of the interfaces. When no interfaces specified, lists all interfaces brought up together with logical interfaces assigned to them and exits with a status code indicating success. If one or more interfaces specified, display state of these interfaces only; successful code is returned if all of interfaces given as arguments are up. Otherwise, 0 is returned.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>ifup -a</b></dt> 
<dd>Bring up all the interfaces defined with <i>auto</i> in <i>/etc/network/interfaces</i></dd> 
<dt><b>ifup eth0</b></dt> 
<dd>Bring up interface <b>eth0</b></dd> 
<dt><b>ifup eth0=home</b></dt> 
<dd>Bring up interface <b>eth0</b> as logical interface <b>home</b></dd> 
<dt><b>ifdown -a</b></dt> 
<dd>Bring down all interfaces that are currently up.</dd> 
<dt><b>ifquery -l</b></dt> 
<dd>Print names of all interfaces specified with the <b>auto</b> keyword.</dd> 
<dt><b>ifquery -l --allow=hotplug</b></dt> 
<dd>Print names of all interfaces specified with the <b>allow-hotplug</b> keyword.</dd> 
<dt><b>ifquery eth0</b></dt> 
<dd>Display the interface options as specified in the <b>ifupdown</b> configuration. Each key-value pair is printed out on individual line using &quot;<b>: </b>&quot; as separator.</dd>
</dl> <h2>NOTES</h2>
<p><b>ifup</b>, <b>ifdown</b>, and <b>ifquery</b> are actually the same program called by different names.</p>
<p>The program does not configure network interfaces directly; it runs low level utilities such as <b>ip</b> to do its dirty work.</p>
<p>When invoked, <b>ifdown</b> checks if <b>ifup</b> is still running. In that case, <b>SIGTERM</b> is sent to ifup.</p>
<p>During interface deconfiguration, <b>ifdown</b> ignores errors the same way as if <b>--ignore-errors</b> was specified.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/network/interfaces</i></dt> 
<dd>definitions of network interfaces See <b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5) for more information.</dd> 
<dt><i>/run/network/ifstate</i></dt> 
<dd>current state of network interfaces</dd>
</dl> <h2>CONCURRENCY</h2>
<p>Ifupdown uses per-interface locking to ensure that concurrent ifup and ifdown calls to the same interface are run in serial. However, calls to different interfaces will be able to run in parallel.</p> <h2>EXIT STATUS</h2>
<p>For <b>ifup</b> and <b>ifdown,</b> the exit status will be 0 if the given interface(s) have all been (de)configured successfully, 1 if there was any error. The result of these commands is idempotent; running <b>ifup</b> on an interface that is already up will result in an exit status of 0, and similarly running <b>ifdown</b> on an interface that is not up will also result in an exit status of 0.</p>
<p><b>ifquery</b> will normally return with exit status 0 if an interface with a matching iface stanza, 1 if there is no matching stanza. <b>ifquery --state</b> will also return with exit status 1 if the given interface was known but was not up.</p> <h2>KNOWN BUGS/LIMITATIONS</h2>
<p>The program keeps records of whether network interfaces are up or down. Under exceptional circumstances these records can become inconsistent with the real states of the interfaces. For example, an interface that was brought up using <b>ifup</b> and later deconfigured using <b>ifconfig</b> will still be recorded as up. To fix this you can use the <b>--force</b> option to force <b>ifup</b> or <b>ifdown</b> to run configuration or deconfiguration commands despite what it considers the current state of the interface to be.</p>
<p>The file <i>/run/network/ifstate</i> must be writable for <b>ifup</b> or <b>ifdown</b> to work properly. If that location is not writable (for example, because the root filesystem is mounted read-only for system recovery) then <i>/run/network/ifstate</i> should be made a symbolic link to a writable location. If that is not possible then you can use the <b>--force</b> option to run configuration or deconfiguration commands without updating the file.</p>
<p>Note that the program does not run automatically: <b>ifup</b> alone does not bring up interfaces that appear as a result of hardware being installed and <b>ifdown</b> alone does not bring down interfaces that disappear as a result of hardware being removed. To automate the configuration of network interfaces you need to install other packages such as <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) or <b><a href="/docs/linux/man/8-ifplugd/">ifplugd</a></b>(8).</p> <h2>AUTHORS</h2>
<p>The ifupdown suite was created by Anthony Towns &lt;aj@azure.humbug.org.au&gt;, currently maintained by Santiago Ruano Rincón &lt;santiago@debian.org&gt; and Josue Ortega &lt;josue@debian.org&gt;</p>
<p>Many others have helped develop ifupdown over time, see /usr/share/doc/ifupdown/changelog.Debian.gz for a full history.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5), <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8).</p>
