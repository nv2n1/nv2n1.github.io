---
title: "xl(1)"
name: "xl"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xl/"
description: "xl – Xen management tool, based on libxenlight"
---

<p>xl – Xen management tool, based on libxenlight</p> <h2>SYNOPSIS</h2>
<pre><code>xl subcommand [args]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>xl</b> program is the new tool for managing Xen guest domains. The program can be used to create, pause, and shutdown domains. It can also be used to list current domains, enable or pin VCPUs, and attach or detach virtual block devices.</p>
<p>The basic structure of every <b>xl</b> command is almost always:</p>

<p><b>xl</b> <i>subcommand</i> [<i>OPTIONS</i>] <i>domain-id</i></p>
<p>Where <i>subcommand</i> is one of the subcommands listed below, <i>domain-id</i> is the numeric domain id, or the domain name (which will be internally translated to domain id), and <i>OPTIONS</i> are subcommand specific options. There are a few exceptions to this rule in the cases where the subcommand in question acts on all domains, the entire machine, or directly on the Xen hypervisor. Those exceptions will be clear for each of those subcommands.</p> <h2>NOTES</h2>
<dl> 
<dt>start the script <b>/etc/init.d/xencommons</b> at boot time</dt> 
<dd>Most <b>xl</b> operations rely upon <b>xenstored</b> and <b>xenconsoled</b>: make sure you start the script <b>/etc/init.d/xencommons</b> at boot time to initialize all the daemons needed by <b>xl</b>.</dd> 
<dt>setup a <b>xenbr0</b> bridge in dom0</dt> 
<dd>In the most common network configuration, you need to setup a bridge in dom0 named <b>xenbr0</b> in order to have a working network in the guest domains. Please refer to the documentation of your Linux distribution to know how to setup the bridge.</dd> 
<dt><b>autoballoon</b></dt> 
<dd>If you specify the amount of memory dom0 has, passing <b>dom0_mem</b> to Xen, it is highly recommended to disable <b>autoballoon</b>. Edit <b>/etc/xen/xl.conf</b> and set it to 0.</dd> 
<dt>run xl as <b>root</b></dt> 
<dd>Most <b>xl</b> commands require root privileges to run due to the communications channels used to talk to the hypervisor. Running as non root will return an error.</dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<p>Some global options are always available:</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose.</dd> 
<dt><b>-N</b></dt> 
<dd>Dry run: do not actually execute the command.</dd> 
<dt><b>-f</b></dt> 
<dd>Force execution: xl will refuse to run some commands if it detects that xend is also running, this option will force the execution of those commands, even though it is unsafe.</dd> 
<dt><b>-t</b></dt> 
<dd>Always use carriage-return-based overwriting for displaying progress messages without scrolling the screen. Without -t, this is done only if stderr is a tty.</dd> 
<dt><b>-T</b></dt> 
<dd>Include timestamps and pid of the xl process in output.</dd>
</dl> <h2>DOMAIN SUBCOMMANDS</h2>
<p>The following subcommands manipulate domains directly. As stated previously, most commands take <i>domain-id</i> as the first parameter.</p>
<dl> 
<dt><b>button-press</b> <i>domain-id</i> <i>button</i></dt> 
<dd><i>This command is deprecated. Please use </i><i>&quot;xl trigger&quot;</i><i> instead.</i> <p>Indicate an ACPI button press to the domain, where <i>button</i> can be 'power' or 'sleep'. This command is only available for HVM domains.</p> </dd> 
<dt><b>create</b> [<i>configfile</i>] [<i>OPTIONS</i>]</dt> 
<dd>The create subcommand takes a config file as its first argument: see <b>xl.cfg</b>(5) for full details of the file format and possible options. If <i>configfile</i> is missing <b>xl</b> creates the domain assuming the default values for every option. <p><i>configfile</i> has to be an absolute path to a file.</p> <p>Create will return <b>as soon</b> as the domain is started. This <b>does</b> <b>not</b> mean the guest OS in the domain has actually booted, or is available for input.</p> <p>If the <i>-F</i> option is specified, create will start the domain and not return until its death.</p> <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>No console output.</dd> 
<dt><b>-f=FILE</b>, <b>--defconfig=FILE</b></dt> 
<dd>Use the given configuration file.</dd> 
<dt><b>-p</b></dt> 
<dd>Leave the domain paused after it is created.</dd> 
<dt><b>-F</b></dt> 
<dd>Run in foreground until death of the domain.</dd> 
<dt><b>-V</b>, <b>--vncviewer</b></dt> 
<dd>Attach to domain's VNC server, forking a vncviewer process.</dd> 
<dt><b>-A</b>, <b>--vncviewer-autopass</b></dt> 
<dd>Pass the VNC password to vncviewer via stdin.</dd> 
<dt><b>-c</b></dt> 
<dd>Attach console to the domain as soon as it has started. This is useful for determining issues with crashing domains and just as a general convenience since you often want to watch the domain boot.</dd> 
<dt><b>key=value</b></dt> 
<dd>It is possible to pass <i>key=value</i> pairs on the command line to provide options as if they were written in the configuration file; these override whatever is in the <i>configfile</i>. <p>NB: Many config options require characters such as quotes or brackets which are interpreted by the shell (and often discarded) before being passed to xl, resulting in xl being unable to parse the value correctly. A simple work-around is to put all extra options within a single set of quotes, separated by semicolons. (See below for an example.)</p> </dd>
</dl> <p><b>EXAMPLES</b></p>
<dl> 
<dt><i>with extra parameters</i></dt> 
<dd> <pre>  xl create hvm.cfg 'cpus=&quot;0-3&quot;; pci=[&quot;01:05.1&quot;,&quot;01:05.2&quot;]'
    </pre> <p>This creates a domain with the file hvm.cfg, but additionally pins it to cpus 0-3, and passes through two PCI devices.</p> </dd>
</dl> 
<dl> 
<dt><b>config-update</b> <i>domain-id</i> [<i>configfile</i>] [<i>OPTIONS</i>]</dt> 
<dd>Update the saved configuration for a running domain. This has no immediate effect but will be applied when the guest is next restarted. This command is useful to ensure that runtime modifications made to the guest will be preserved when the guest is restarted. <p>Since Xen 4.5 xl has improved capabilities to handle dynamic domain configuration changes and will preserve any changes made at runtime when necessary. Therefore it should not normally be necessary to use this command any more.</p> <p><i>configfile</i> has to be an absolute path to a file.</p> <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-f=FILE</b>, <b>--defconfig=FILE</b></dt> 
<dd>Use the given configuration file.</dd> 
<dt><b>key=value</b></dt> 
<dd>It is possible to pass <i>key=value</i> pairs on the command line to provide options as if they were written in the configuration file; these override whatever is in the <i>configfile</i>. Please see the note under <i>create</i> on handling special characters when passing <i>key=value</i> pairs on the command line.</dd>
</dl> 
<dl> 
<dt><b>console</b> [<i>OPTIONS</i>] <i>domain-id</i></dt> 
<dd>Attach to the console of a domain specified by <i>domain-id</i>. If you've set up your domains to have a traditional login console this will look much like a normal text login screen. <p>Use the escape character key combination (default Ctrl+]) to detach from the domain console.</p> <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><i>-t [pv|serial]</i></dt> 
<dd>Connect to a PV console or connect to an emulated serial console. PV consoles are the only consoles available for PV domains while HVM domains can have both. If this option is not specified it defaults to emulated serial for HVM guests and PV console for PV guests.</dd> 
<dt><i>-n NUM</i></dt> 
<dd>Connect to console number <i>NUM</i>. Console numbers start from 0.</dd> 
<dt><i>-e escapechar</i></dt> 
<dd>Customize the escape sequence used to detach from the domain console to <i>escapechar</i>. If not specified, the value &quot;^]&quot; is used.</dd>
</dl> 
<dl> 
<dt><b>destroy</b> [<i>OPTIONS</i>] <i>domain-id</i></dt> 
<dd>Immediately terminate the domain specified by <i>domain-id</i>. This doesn't give the domain OS any chance to react, and is the equivalent of ripping the power cord out on a physical machine. In most cases you will want to use the <b>shutdown</b> command instead. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><i>-f</i></dt> 
<dd>Allow domain 0 to be destroyed. Because a domain cannot destroy itself, this is only possible when using a disaggregated toolstack, and is most useful when using a hardware domain separated from domain 0.</dd>
</dl> 
<dl> 
<dt><b>domid</b> <i>domain-name</i></dt> 
<dd>Converts a domain name to a domain id.</dd> 
<dt><b>domname</b> <i>domain-id</i></dt> 
<dd>Converts a domain id to a domain name.</dd> 
<dt><b>rename</b> <i>domain-id</i> <i>new-name</i></dt> 
<dd>Change the domain name of a domain specified by <i>domain-id</i> to <i>new-name</i>.</dd> 
<dt><b>dump-core</b> <i>domain-id</i> [<i>filename</i>]</dt> 
<dd>Dumps the virtual machine's memory for the specified domain to the <i>filename</i> specified, without pausing the domain. The dump file will be written to a distribution specific directory for dump files, for example: /var/lib/xen/dump/dump.</dd> 
<dt><b>help</b> [<i>--long</i>]</dt> 
<dd>Displays the short help message (i.e. common commands) by default. <p>If the <i>--long</i> option is specified, it displays the complete set of <b>xl</b> subcommands, grouped by function.</p> </dd> 
<dt><b>list</b> [<i>OPTIONS</i>] [<i>domain-id</i> ...]</dt> 
<dd>Displays information about one or more domains. If no domains are specified it displays information about all domains. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>The output for <b>xl list</b> is not the table view shown below, but instead presents the data as a JSON data structure.</dd> 
<dt><b>-Z</b>, <b>--context</b></dt> 
<dd>Also displays the security labels.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Also displays the domain UUIDs, the shutdown reason and security labels.</dd> 
<dt><b>-c</b>, <b>--cpupool</b></dt> 
<dd>Also displays the cpupool the domain belongs to.</dd> 
<dt><b>-n</b>, <b>--numa</b></dt> 
<dd>Also displays the domain NUMA node affinity.</dd>
</dl> <p><b>EXAMPLE</b></p>
<p>An example format for the list is as follows:</p>

<pre>    Name                                        ID   Mem VCPUs      State   Time(s)
    Domain-0                                     0   750     4     r-----   11794.3
    win                                          1  1019     1     r-----       0.3
    linux                                        2  2048     2     r-----    5624.2
</pre>
<p>Name is the name of the domain. ID the numeric domain id. Mem is the desired amount of memory to allocate to the domain (although it may not be the currently allocated amount). VCPUs is the number of virtual CPUs allocated to the domain. State is the run state (see below). Time is the total run time of the domain as accounted for by Xen.</p>
<p><b>STATES</b></p>
<p>The State field lists 6 states for a Xen domain, and which ones the current domain is in.</p>
<dl> 
<dt><b>r - running</b></dt> 
<dd>The domain is currently running on a CPU.</dd> 
<dt><b>b - blocked</b></dt> 
<dd>The domain is blocked, and not running or runnable. This can be because the domain is waiting on IO (a traditional wait state) or has gone to sleep because there was nothing else for it to do.</dd> 
<dt><b>p - paused</b></dt> 
<dd>The domain has been paused, usually occurring through the administrator running <b>xl pause</b>. When in a paused state the domain will still consume allocated resources (like memory), but will not be eligible for scheduling by the Xen hypervisor.</dd> 
<dt><b>s - shutdown</b></dt> 
<dd>The guest OS has shut down (SCHEDOP_shutdown has been called) but the domain is not dying yet.</dd> 
<dt><b>c - crashed</b></dt> 
<dd>The domain has crashed, which is always a violent ending. Usually this state only occurs if the domain has been configured not to restart on a crash. See <b>xl.cfg</b>(5) for more info.</dd> 
<dt><b>d - dying</b></dt> 
<dd>The domain is in the process of dying, but hasn't completely shut down or crashed.</dd>
</dl> <p><b>NOTES</b></p>

<p>The Time column is deceptive. Virtual IO (network and block devices) used by the domains requires coordination by Domain0, which means that Domain0 is actually charged for much of the time that a DomainU is doing IO. Use of this time value to determine relative utilizations by domains is thus very unreliable, as a high IO workload may show as less utilized than a high CPU workload. Consider yourself warned.</p> 
<dl> 
<dt><b>mem-set</b> <i>domain-id</i> <i>mem</i></dt> 
<dd>Set the target for the domain's balloon driver. <p>The default unit is kiB. Add 't' for TiB, 'g' for GiB, 'm' for MiB, 'k' for kiB, and 'b' for bytes (e.g., `2048m` for 2048 MiB).</p> <p>This must be less than the initial <b>maxmem</b> parameter in the domain's configuration.</p> <p>Note that this operation requests the guest operating system's balloon driver to reach the target amount of memory. The guest may fail to reach that amount of memory for any number of reasons, including:</p> </dd>
</dl> <ul> <li>The guest doesn't have a balloon driver installed</li> <li>The guest's balloon driver is buggy</li> <li>The guest's balloon driver cannot create free guest memory due to guest memory pressure</li> <li>The guest's balloon driver cannot allocate memory from Xen because of hypervisor memory pressure</li> <li>The guest administrator has disabled the balloon driver</li>
</ul> <p><b>Warning:</b> There is no good way to know in advance how small of a mem-set will make a domain unstable and cause it to crash. Be very careful when using this command on running domains.</p> <dl> 
<dt><b>mem-max</b> <i>domain-id</i> <i>mem</i></dt> 
<dd>Specify the limit Xen will place on the amount of memory a guest may allocate. <p>The default unit is kiB. Add 't' for TiB, 'g' for GiB, 'm' for MiB, 'k' for kiB, and 'b' for bytes (e.g., `2048m` for 2048 MiB).</p> <p><i>mem</i> can't be set lower than the current memory target for <i>domain-id</i>. It is allowed to be higher than the configured maximum memory size of the domain (<b>maxmem</b> parameter in the domain's configuration).</p> <p>Setting the maximum memory size above the configured maximum memory size will require special guest support (memory hotplug) in order to be usable by the guest.</p> <p>The domain will not receive any signal regarding the changed memory limit.</p> </dd> 
<dt><b>migrate</b> [<i>OPTIONS</i>] <i>domain-id</i> <i>host</i></dt> 
<dd>Migrate a domain to another host machine. By default <b>xl</b> relies on ssh as a transport mechanism between the two hosts. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-s</b> <i>sshcommand</i></dt> 
<dd>Use &lt;sshcommand&gt; instead of ssh. String will be passed to sh. If empty, run &lt;host&gt; instead of ssh &lt;host&gt; xl migrate-receive [-d -e].</dd> 
<dt><b>-e</b></dt> 
<dd>On the new &lt;host&gt;, do not wait in the background for the death of the domain. See the corresponding option of the <i>create</i> subcommand.</dd> 
<dt><b>-C</b> <i>config</i></dt> 
<dd>Send the specified &lt;config&gt; file instead of the file used on creation of the domain.</dd> 
<dt><b>--debug</b></dt> 
<dd>Display huge (!) amount of debug information during the migration process.</dd> 
<dt><b>-p</b></dt> 
<dd>Leave the domain on the receive side paused after migration.</dd> 
<dt><b>-D</b></dt> 
<dd>Preserve the <b>domain-id</b> in the domain coniguration that is transferred such that it will be identical on the destination host, unless that configuration is overridden using the <b>-C</b> option. Note that it is not possible to use this option for a 'localhost' migration.</dd>
</dl> 
<dl> 
<dt><b>remus</b> [<i>OPTIONS</i>] <i>domain-id</i> <i>host</i></dt> 
<dd>Enable Remus HA or COLO HA for domain. By default <b>xl</b> relies on ssh as a transport mechanism between the two hosts. <p><b>NOTES</b></p> </dd>
</dl> 
<p>Remus support in xl is still in experimental (proof-of-concept) phase. Disk replication support is limited to DRBD disks.</p><p>COLO support in xl is still in experimental (proof-of-concept) phase. All options are subject to change in the future.</p> <p>COLO disk configuration looks like:</p>

<pre>  disk = ['...,colo,colo-host=xxx,colo-port=xxx,colo-export=xxx,active-disk=xxx,hidden-disk=xxx...']
</pre>
<p>The supported options are:</p>
<dl> 
<dt><b>colo-host</b> : Secondary host's ip address.</dt> 
 
<dt><b>colo-port</b> : Secondary host's port, we will run a nbd server on the secondary host, and the nbd server will listen on this port.</dt> 
 
<dt><b>colo-export</b> : Nbd server's disk export name of the secondary host.</dt> 
 
<dt><b>active-disk</b> : Secondary's guest write will be buffered to this disk, and it's used by the secondary.</dt> 
 
<dt><b>hidden-disk</b> : Primary's modified contents will be buffered in this disk, and it's used by the secondary.</dt> 

</dl> <p>COLO network configuration looks like:</p>

<pre>  vif = [ '...,forwarddev=xxx,...']
</pre>
<p>The supported options are:</p>
<dl> 
<dt><b>forwarddev</b> : Forward devices for the primary and the secondary, they are directly connected.</dt> 

</dl> <p><b>OPTIONS</b></p>
<dl> 
<dt><b>-i</b> <i>MS</i></dt> 
<dd>Checkpoint domain memory every MS milliseconds (default 200ms).</dd> 
<dt><b>-u</b></dt> 
<dd>Disable memory checkpoint compression.</dd> 
<dt><b>-s</b> <i>sshcommand</i></dt> 
<dd>Use &lt;sshcommand&gt; instead of ssh. String will be passed to sh. If empty, run &lt;host&gt; instead of ssh &lt;host&gt; xl migrate-receive -r [-e].</dd> 
<dt><b>-e</b></dt> 
<dd>On the new &lt;host&gt;, do not wait in the background for the death of the domain. See the corresponding option of the <i>create</i> subcommand.</dd> 
<dt><b>-N</b> <i>netbufscript</i></dt> 
<dd>Use &lt;netbufscript&gt; to setup network buffering instead of the default script (/etc/xen/scripts/remus-netbuf-setup).</dd> 
<dt><b>-F</b></dt> 
<dd>Run Remus in unsafe mode. Use this option with caution as failover may not work as intended.</dd> 
<dt><b>-b</b></dt> 
<dd>Replicate memory checkpoints to /dev/null (blackhole). Generally useful for debugging. Requires enabling unsafe mode.</dd> 
<dt><b>-n</b></dt> 
<dd>Disable network output buffering. Requires enabling unsafe mode.</dd> 
<dt><b>-d</b></dt> 
<dd>Disable disk replication. Requires enabling unsafe mode.</dd> 
<dt><b>-c</b></dt> 
<dd>Enable COLO HA. This conflicts with <b>-i</b> and <b>-b</b>, and memory checkpoint compression must be disabled.</dd> 
<dt><b>-p</b></dt> 
<dd>Use userspace COLO Proxy. This option must be used in conjunction with <b>-c</b>.</dd>
</dl> 
<dl> 
<dt><b>pause</b> <i>domain-id</i></dt> 
<dd>Pause a domain. When in a paused state the domain will still consume allocated resources (such as memory), but will not be eligible for scheduling by the Xen hypervisor.</dd> 
<dt><b>reboot</b> [<i>OPTIONS</i>] <i>domain-id</i></dt> 
<dd>Reboot a domain. This acts just as if the domain had the <b>reboot</b> command run from the console. The command returns as soon as it has executed the reboot action, which may be significantly earlier than when the domain actually reboots. <p>For HVM domains this requires PV drivers to be installed in your guest OS. If PV drivers are not present but you have configured the guest OS to behave appropriately you may be able to use the <i>-F</i> option to trigger a reset button press.</p> <p>The behavior of what happens to a domain when it reboots is set by the <b>on_reboot</b> parameter of the domain configuration file when the domain was created.</p> <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-F</b></dt> 
<dd>If the guest does not support PV reboot control then fallback to sending an ACPI power event (equivalent to the <i>reset</i> option to <i>trigger</i>). <p>You should ensure that the guest is configured to behave as expected in response to this event.</p> </dd>
</dl> 
<dl> 
<dt><b>restore</b> [<i>OPTIONS</i>] [<i>configfile</i>] <i>checkpointfile</i></dt> 
<dd>Build a domain from an <b>xl save</b> state file. See <b>save</b> for more info. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-p</b></dt> 
<dd>Do not unpause the domain after restoring it.</dd> 
<dt><b>-e</b></dt> 
<dd>Do not wait in the background for the death of the domain on the new host. See the corresponding option of the <i>create</i> subcommand.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debug messages.</dd> 
<dt><b>-V</b>, <b>--vncviewer</b></dt> 
<dd>Attach to the domain's VNC server, forking a vncviewer process.</dd> 
<dt><b>-A</b>, <b>--vncviewer-autopass</b></dt> 
<dd>Pass the VNC password to vncviewer via stdin.</dd>
</dl> 
<dl> 
<dt><b>resume</b> <i>domain-id</i></dt> 
<dd>Resume a domain, after having been suspended.</dd> 
<dt><b>save</b> [<i>OPTIONS</i>] <i>domain-id</i> <i>checkpointfile</i> [<i>configfile</i>]</dt> 
<dd>Saves a running domain to a state file so that it can be restored later. Once saved, the domain will no longer be running on the system, unless the -c or -p options are used. <b>xl restore</b> restores from this checkpoint file. Passing a config file argument allows the user to manually select the VM config file used to create the domain.</dd>
</dl> <dl> 
<dt><b>-c</b></dt> 
<dd>Leave the domain running after creating the snapshot.</dd> 
<dt><b>-p</b></dt> 
<dd>Leave the domain paused after creating the snapshot.</dd> 
<dt><b>-D</b></dt> 
<dd>Preserve the <b>domain-id</b> in the domain coniguration that is embedded in the state file such that it will be identical when the domain is restored, unless that configuration is overridden. (See the <b>restore</b> operation above).</dd>
</dl> 
<dl> 
<dt><b>sharing</b> [<i>domain-id</i>]</dt> 
<dd>Display the number of shared pages for a specified domain. If no domain is specified it displays information about all domains.</dd> 
<dt><b>shutdown</b> [<i>OPTIONS</i>] <i>-a|domain-id</i></dt> 
<dd>Gracefully shuts down a domain. This coordinates with the domain OS to perform graceful shutdown, so there is no guarantee that it will succeed, and may take a variable length of time depending on what services must be shut down in the domain. <p>For HVM domains this requires PV drivers to be installed in your guest OS. If PV drivers are not present but you have configured the guest OS to behave appropriately you may be able to use the <i>-F</i> option to trigger a power button press.</p> <p>The command returns immediately after signaling the domain unless the <b>-w</b> flag is used.</p> <p>The behavior of what happens to a domain when it reboots is set by the <b>on_shutdown</b> parameter of the domain configuration file when the domain was created.</p> <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Shutdown all guest domains. Often used when doing a complete shutdown of a Xen system.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait for the domain to complete shutdown before returning. If given once, the wait is for domain shutdown or domain death. If given multiple times, the wait is for domain death only.</dd> 
<dt><b>-F</b></dt> 
<dd>If the guest does not support PV shutdown control then fallback to sending an ACPI power event (equivalent to the <i>power</i> option to <i>trigger</i>). <p>You should ensure that the guest is configured to behave as expected in response to this event.</p> </dd>
</dl> 
<dl> 
<dt><b>suspend</b> <i>domain-id</i></dt> 
<dd>Suspend a domain. This is a cooperative operation where the domain must respond to the xenstore trigger. When in a suspended state the domain still consumes allocated resources (such as memory), but is not eligible for scheduling by the Xen hypervisor. It is in a shutdown state, but not dying.</dd> 
<dt><b>sysrq</b> <i>domain-id</i> <i>letter</i></dt> 
<dd>Send a &lt;Magic System Request&gt; to the domain, each type of request is represented by a different letter. It can be used to send SysRq requests to Linux guests, see sysrq.txt in your Linux Kernel sources for more information. It requires PV drivers to be installed in your guest OS.</dd> 
<dt><b>trigger</b> <i>domain-id</i> <i>nmi|reset|init|power|sleep|s3resume</i> [<i>VCPU</i>]</dt> 
<dd>Send a trigger to a domain, where the trigger can be: nmi, reset, init, power or sleep. Optionally a specific vcpu number can be passed as an argument. This command is only available for HVM domains.</dd> 
<dt><b>unpause</b> <i>domain-id</i></dt> 
<dd>Moves a domain out of the paused state. This will allow a previously paused domain to now be eligible for scheduling by the Xen hypervisor.</dd> 
<dt><b>vcpu-set</b> <i>domain-id</i> <i>vcpu-count</i></dt> 
<dd>Enables the <i>vcpu-count</i> virtual CPUs for the domain in question. Like mem-set, this command can only allocate up to the maximum virtual CPU count configured at boot for the domain. <p>If the <i>vcpu-count</i> is smaller than the current number of active VCPUs, the highest number VCPUs will be hotplug removed. This may be important for pinning purposes.</p> <p>Attempting to set the VCPUs to a number larger than the initially configured VCPU count is an error. Trying to set VCPUs to &lt; 1 will be quietly ignored.</p> <p>Some guests may need to actually bring the newly added CPU online after <b>vcpu-set</b>, go to <b>SEE ALSO</b> section for information.</p> </dd> 
<dt><b>vcpu-list</b> [<i>domain-id</i>]</dt> 
<dd>Lists VCPU information for a specific domain. If no domain is specified, VCPU information for all domains will be provided.</dd> 
<dt><b>vcpu-pin</b> [<i>-f|--force</i>] <i>domain-id</i> <i>vcpu</i> <i>cpus hard</i> <i>cpus soft</i></dt> 
<dd>Set hard and soft affinity for a <i>vcpu</i> of &lt;domain-id&gt;. Normally VCPUs can float between available CPUs whenever Xen deems a different run state is appropriate. <p>Hard affinity can be used to restrict this, by ensuring certain VCPUs can only run on certain physical CPUs. Soft affinity specifies a <i>preferred</i> set of CPUs. Soft affinity needs special support in the scheduler, which is only provided in credit1.</p> <p>The keyword <b>all</b> can be used to apply the hard and soft affinity masks to all the VCPUs in the domain. The symbol '-' can be used to leave either hard or soft affinity alone.</p> <p>For example:</p>  <pre> xl vcpu-pin 0 3 - 6-9
    </pre> <p>will set soft affinity for vCPU 3 of domain 0 to pCPUs 6,7,8 and 9, leaving its hard affinity untouched. On the other hand:</p>  <pre> xl vcpu-pin 0 3 3,4 6-9
    </pre> <p>will set both hard and soft affinity, the former to pCPUs 3 and 4, the latter to pCPUs 6,7,8, and 9.</p> <p>Specifying <i>-f</i> or <i>--force</i> will remove a temporary pinning done by the operating system (normally this should be done by the operating system). In case a temporary pinning is active for a vcpu the affinity of this vcpu can't be changed without this option.</p> </dd> 
<dt><b>vm-list</b></dt> 
<dd>Prints information about guests. This list excludes information about service or auxiliary domains such as dom0 and stubdoms. <p><b>EXAMPLE</b></p> <p>An example format for the list is as follows:</p>  <pre>    UUID                                  ID    name
    59e1cf6c-6ab9-4879-90e7-adc8d1c63bf5  2    win
    50bc8f75-81d0-4d53-b2e6-95cb44e2682e  3    linux
    </pre> </dd> 
<dt><b>vncviewer</b> [<i>OPTIONS</i>] <i>domain-id</i></dt> 
<dd>Attach to the domain's VNC server, forking a vncviewer process. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><i>--autopass</i></dt> 
<dd>Pass the VNC password to vncviewer via stdin.</dd>
</dl>  <h2>XEN HOST SUBCOMMANDS</h2>
<dl> 
<dt><b>debug-keys</b> <i>keys</i></dt> 
<dd>Send debug <i>keys</i> to Xen. It is the same as pressing the Xen &quot;conswitch&quot; (Ctrl-A by default) three times and then pressing &quot;keys&quot;.</dd> 
<dt><b>set-parameters</b> <i>params</i></dt> 
<dd>Set hypervisor parameters as specified in <i>params</i>. This allows for some boot parameters of the hypervisor to be modified in the running systems.</dd> 
<dt><b>dmesg</b> [<i>OPTIONS</i>]</dt> 
<dd>Reads the Xen message buffer, similar to dmesg on a Linux system. The buffer contains informational, warning, and error messages created during Xen's boot process. If you are having problems with Xen, this is one of the first places to look as part of problem determination. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-c</b>, <b>--clear</b></dt> 
<dd>Clears Xen's message buffer.</dd>
</dl> 
<dl> 
<dt><b>info</b> [<i>OPTIONS</i>]</dt> 
<dd>Print information about the Xen host in <i>name : value</i> format. When reporting a Xen bug, please provide this information as part of the bug report. See <i>https://wiki.xenproject.org/wiki/Reporting_Bugs_against_Xen_Project</i> on how to report Xen bugs. <p>Sample output looks as follows:</p>  <pre> host                   : scarlett
 release                : 3.1.0-rc4+
 version                : #1001 SMP Wed Oct 19 11:09:54 UTC 2011
 machine                : x86_64
 nr_cpus                : 4
 nr_nodes               : 1
 cores_per_socket       : 4
 threads_per_core       : 1
 cpu_mhz                : 2266
 hw_caps                : bfebfbff:28100800:00000000:00003b40:009ce3bd:00000000:00000001:00000000
 virt_caps              : hvm hvm_directio
 total_memory           : 6141
 free_memory            : 4274
 free_cpus              : 0
 outstanding_claims     : 0
 xen_major              : 4
 xen_minor              : 2
 xen_extra              : -unstable
 xen_caps               : xen-3.0-x86_64 xen-3.0-x86_32p hvm-3.0-x86_32 hvm-3.0-x86_32p hvm-3.0-x86_64
 xen_scheduler          : credit
 xen_pagesize           : 4096
 platform_params        : virt_start=0xffff800000000000
 xen_changeset          : Wed Nov 02 17:09:09 2011 +0000 24066:54a5e994a241
 xen_commandline        : com1=115200,8n1 guest_loglvl=all dom0_mem=750M console=com1
 cc_compiler            : gcc version 4.4.5 (Debian 4.4.5-8)
 cc_compile_by          : sstabellini
 cc_compile_domain      : uk.xensource.com
 cc_compile_date        : Tue Nov  8 12:03:05 UTC 2011
 xend_config_format     : 4
    </pre> <p><b>FIELDS</b></p> <p>Not all fields will be explained here, but some of the less obvious ones deserve explanation:</p> </dd>
</dl> <dl> 
<dt><b>hw_caps</b></dt> 
<dd>A vector showing what hardware capabilities are supported by your processor. This is equivalent to, though more cryptic, the flags field in /proc/cpuinfo on a normal Linux machine: they both derive from the feature bits returned by the cpuid command on x86 platforms.</dd> 
<dt><b>free_memory</b></dt> 
<dd>Available memory (in MB) not allocated to Xen, or any other domains, or claimed for domains.</dd> 
<dt><b>outstanding_claims</b></dt> 
<dd>When a claim call is done (see <b>xl.conf</b>(5)) a reservation for a specific amount of pages is set and also a global value is incremented. This global value (outstanding_claims) is then reduced as the domain's memory is populated and eventually reaches zero. Most of the time the value will be zero, but if you are launching multiple guests, and <b>claim_mode</b> is enabled, this value can increase/decrease. Note that the value also affects the <b>free_memory</b> - as it will reflect the free memory in the hypervisor minus the outstanding pages claimed for guests. See xl <i>info</i> <b>claims</b> parameter for detailed listing.</dd> 
<dt><b>xen_caps</b></dt> 
<dd>The Xen version and architecture. Architecture values can be one of: x86_32, x86_32p (i.e. PAE enabled), x86_64, ia64.</dd> 
<dt><b>xen_changeset</b></dt> 
<dd>The Xen mercurial changeset id. Very useful for determining exactly what version of code your Xen system was built from.</dd>
</dl> <p><b>OPTIONS</b></p>
<dl> 
<dt><b>-n</b>, <b>--numa</b></dt> 
<dd>List host NUMA topology information</dd>
</dl> 
<dl> 
<dt><b>top</b></dt> 
<dd>Executes the <b><a href="/docs/linux/man/1-xentop/">xentop</a>(1)</b> command, which provides real time monitoring of domains. Xentop has a curses interface, and is reasonably self explanatory.</dd> 
<dt><b>uptime</b></dt> 
<dd>Prints the current uptime of the domains running.</dd> 
<dt><b>claims</b></dt> 
<dd>Prints information about outstanding claims by the guests. This provides the outstanding claims and currently populated memory count for the guests. These values added up reflect the global outstanding claim value, which is provided via the <i>info</i> argument, <b>outstanding_claims</b> value. The <b>Mem</b> column has the cumulative value of outstanding claims and the total amount of memory that has been right now allocated to the guest. <p><b>EXAMPLE</b></p> <p>An example format for the list is as follows:</p>  <pre> Name                                        ID   Mem VCPUs      State   Time(s)  Claimed
 Domain-0                                     0  2047     4     r-----      19.7     0
 OL5                                          2  2048     1     --p---       0.0   847
 OL6                                          3  1024     4     r-----       5.9     0
 Windows_XP                                   4  2047     1     --p---       0.0  1989
    </pre> <p>In which it can be seen that the OL5 guest still has 847MB of claimed memory (out of the total 2048MB where 1191MB has been allocated to the guest).</p> </dd>
</dl> <h2>SCHEDULER SUBCOMMANDS</h2>
<p>Xen ships with a number of domain schedulers, which can be set at boot time with the <b>sched=</b> parameter on the Xen command line. By default <b>credit</b> is used for scheduling.</p>
<dl> 
<dt><b>sched-credit</b> [<i>OPTIONS</i>]</dt> 
<dd>Set or get credit (aka credit1) scheduler parameters. The credit scheduler is a proportional fair share CPU scheduler built from the ground up to be work conserving on SMP hosts. <p>Each domain (including Domain0) is assigned a weight and a cap.</p> <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-d DOMAIN</b>, <b>--domain=DOMAIN</b></dt> 
<dd>Specify domain for which scheduler parameters are to be modified or retrieved. Mandatory for modifying scheduler parameters.</dd> 
<dt><b>-w WEIGHT</b>, <b>--weight=WEIGHT</b></dt> 
<dd>A domain with a weight of 512 will get twice as much CPU as a domain with a weight of 256 on a contended host. Legal weights range from 1 to 65535 and the default is 256.</dd> 
<dt><b>-c CAP</b>, <b>--cap=CAP</b></dt> 
<dd>The cap optionally fixes the maximum amount of CPU a domain will be able to consume, even if the host system has idle CPU cycles. The cap is expressed in percentage of one physical CPU: 100 is 1 physical CPU, 50 is half a CPU, 400 is 4 CPUs, etc. The default, 0, means there is no upper cap. <p>NB: Many systems have features that will scale down the computing power of a cpu that is not 100% utilized. This can be in the operating system, but can also sometimes be below the operating system in the BIOS. If you set a cap such that individual cores are running at less than 100%, this may have an impact on the performance of your workload over and above the impact of the cap. For example, if your processor runs at 2GHz, and you cap a vm at 50%, the power management system may also reduce the clock speed to 1GHz; the effect will be that your VM gets 25% of the available power (50% of 1GHz) rather than 50% (50% of 2GHz). If you are not getting the performance you expect, look at performance and cpufreq options in your operating system and your BIOS.</p> </dd> 
<dt><b>-p CPUPOOL</b>, <b>--cpupool=CPUPOOL</b></dt> 
<dd>Restrict output to domains in the specified cpupool.</dd> 
<dt><b>-s</b>, <b>--schedparam</b></dt> 
<dd>Specify to list or set pool-wide scheduler parameters.</dd> 
<dt><b>-t TSLICE</b>, <b>--tslice_ms=TSLICE</b></dt> 
<dd>Timeslice tells the scheduler how long to allow VMs to run before pre-empting. The default is 30ms. Valid ranges are 1ms to 1000ms. The length of the timeslice (in ms) must be higher than the length of the ratelimit (see below).</dd> 
<dt><b>-r RLIMIT</b>, <b>--ratelimit_us=RLIMIT</b></dt> 
<dd>Ratelimit attempts to limit the number of schedules per second. It sets a minimum amount of time (in microseconds) a VM must run before we will allow a higher-priority VM to pre-empt it. The default value is 1000 microseconds (1ms). Valid range is 100 to 500000 (500ms). The ratelimit length must be lower than the timeslice length.</dd> 
<dt><b>-m DELAY</b>, <b>--migration_delay_us=DELAY</b></dt> 
<dd>Migration delay specifies for how long a vCPU, after it stopped running should be considered &quot;cache-hot&quot;. Basically, if less than DELAY us passed since when the vCPU was executing on a CPU, it is likely that most of the vCPU's working set is still in the CPU's cache, and therefore the vCPU is not migrated. <p>Default is 0. Maximum is 100 ms. This can be effective at preventing vCPUs to bounce among CPUs too quickly, but, at the same time, the scheduler stops being fully work-conserving.</p> </dd>
</dl> <p><b>COMBINATION</b></p>
<p>The following is the effect of combining the above options:</p>
<dl> 
<dt><b>&lt;nothing&gt;</b> : List all domain params and sched params from all pools</dt> 
 
<dt><b>-d [domid]</b> : List domain params for domain [domid]</dt> 
 
<dt><b>-d [domid] [params]</b> : Set domain params for domain [domid]</dt> 
 
<dt><b>-p [pool]</b> : list all domains and sched params for [pool]</dt> 
 
<dt><b>-s</b> : List sched params for poolid 0</dt> 
 
<dt><b>-s [params]</b> : Set sched params for poolid 0</dt> 
 
<dt><b>-p [pool] -s</b> : List sched params for [pool]</dt> 
 
<dt><b>-p [pool] -s [params]</b> : Set sched params for [pool]</dt> 
 
<dt><b>-p [pool] -d</b>... : Illegal</dt> 

</dl> 
<dl> 
<dt><b>sched-credit2</b> [<i>OPTIONS</i>]</dt> 
<dd>Set or get credit2 scheduler parameters. The credit2 scheduler is a proportional fair share CPU scheduler built from the ground up to be work conserving on SMP hosts. <p>Each domain (including Domain0) is assigned a weight.</p> <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-d DOMAIN</b>, <b>--domain=DOMAIN</b></dt> 
<dd>Specify domain for which scheduler parameters are to be modified or retrieved. Mandatory for modifying scheduler parameters.</dd> 
<dt><b>-w WEIGHT</b>, <b>--weight=WEIGHT</b></dt> 
<dd>A domain with a weight of 512 will get twice as much CPU as a domain with a weight of 256 on a contended host. Legal weights range from 1 to 65535 and the default is 256.</dd> 
<dt><b>-p CPUPOOL</b>, <b>--cpupool=CPUPOOL</b></dt> 
<dd>Restrict output to domains in the specified cpupool.</dd> 
<dt><b>-s</b>, <b>--schedparam</b></dt> 
<dd>Specify to list or set pool-wide scheduler parameters.</dd> 
<dt><b>-r RLIMIT</b>, <b>--ratelimit_us=RLIMIT</b></dt> 
<dd>Attempts to limit the rate of context switching. It is basically the same as <b>--ratelimit_us</b> in <b>sched-credit</b></dd>
</dl> 
<dl> 
<dt><b>sched-rtds</b> [<i>OPTIONS</i>]</dt> 
<dd>Set or get rtds (Real Time Deferrable Server) scheduler parameters. This rt scheduler applies Preemptive Global Earliest Deadline First real-time scheduling algorithm to schedule VCPUs in the system. Each VCPU has a dedicated period, budget and extratime. While scheduled, a VCPU burns its budget. A VCPU has its budget replenished at the beginning of each period; Unused budget is discarded at the end of each period. A VCPU with extratime set gets extra time from the unreserved system resource. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-d DOMAIN</b>, <b>--domain=DOMAIN</b></dt> 
<dd>Specify domain for which scheduler parameters are to be modified or retrieved. Mandatory for modifying scheduler parameters.</dd> 
<dt><b>-v VCPUID/all</b>, <b>--vcpuid=VCPUID/all</b></dt> 
<dd>Specify vcpu for which scheduler parameters are to be modified or retrieved.</dd> 
<dt><b>-p PERIOD</b>, <b>--period=PERIOD</b></dt> 
<dd>Period of time, in microseconds, over which to replenish the budget.</dd> 
<dt><b>-b BUDGET</b>, <b>--budget=BUDGET</b></dt> 
<dd>Amount of time, in microseconds, that the VCPU will be allowed to run every period.</dd> 
<dt><b>-e Extratime</b>, <b>--extratime=Extratime</b></dt> 
<dd>Binary flag to decide if the VCPU will be allowed to get extra time from the unreserved system resource.</dd> 
<dt><b>-c CPUPOOL</b>, <b>--cpupool=CPUPOOL</b></dt> 
<dd>Restrict output to domains in the specified cpupool.</dd>
</dl> <p><b>EXAMPLE</b></p>

<p>1) Use <b>-v all</b> to see the budget and period of all the VCPUs of all the domains:</p>
<pre>    xl sched-rtds -v all
    Cpupool Pool-0: sched=RTDS
    Name                        ID VCPU    Period    Budget  Extratime
    Domain-0                     0    0     10000      4000        yes
    vm1                          2    0       300       150        yes
    vm1                          2    1       400       200        yes
    vm1                          2    2     10000      4000        yes
    vm1                          2    3      1000       500        yes
    vm2                          4    0     10000      4000        yes
    vm2                          4    1     10000      4000        yes
</pre>
<p>Without any arguments, it will output the default scheduling parameters for each domain:</p>

<pre>    xl sched-rtds
    Cpupool Pool-0: sched=RTDS
    Name                        ID    Period    Budget  Extratime
    Domain-0                     0     10000      4000        yes
    vm1                          2     10000      4000        yes
    vm2                          4     10000      4000        yes
</pre>
<p>2) Use, for instance, <b>-d vm1, -v all</b> to see the budget and period of all VCPUs of a specific domain (<b>vm1</b>):</p>

<pre>    xl sched-rtds -d vm1 -v all
    Name                        ID VCPU    Period    Budget  Extratime
    vm1                          2    0       300       150        yes
    vm1                          2    1       400       200        yes
    vm1                          2    2     10000      4000        yes
    vm1                          2    3      1000       500        yes
</pre>
<p>To see the parameters of a subset of the VCPUs of a domain, use:</p>

<pre>    xl sched-rtds -d vm1 -v 0 -v 3
    Name                        ID VCPU    Period    Budget  Extratime
    vm1                          2    0       300       150        yes
    vm1                          2    3      1000       500        yes
</pre>
<p>If no <b>-v</b> is specified, the default scheduling parameters for the domain are shown:</p>

<pre>    xl sched-rtds -d vm1
    Name                        ID    Period    Budget  Extratime
    vm1                          2     10000      4000        yes
</pre>
<p>3) Users can set the budget and period of multiple VCPUs of a specific domain with only one command, e.g., &quot;xl sched-rtds -d vm1 -v 0 -p 100 -b 50 -e 1 -v 3 -p 300 -b 150 -e 0&quot;.</p>
<p>To change the parameters of all the VCPUs of a domain, use <b>-v all</b>, e.g., &quot;xl sched-rtds -d vm1 -v all -p 500 -b 250 -e 1&quot;.</p>  <h2>CPUPOOLS COMMANDS</h2>
<p>Xen can group the physical cpus of a server in cpu-pools. Each physical CPU is assigned at most to one cpu-pool. Domains are each restricted to a single cpu-pool. Scheduling does not cross cpu-pool boundaries, so each cpu-pool has its own scheduler. Physical cpus and domains can be moved from one cpu-pool to another only by an explicit command. Cpu-pools can be specified either by name or by id.</p>
<dl> 
<dt><b>cpupool-create</b> [<i>OPTIONS</i>] [<i>configfile</i>] [<i>variable=value</i> ...]</dt> 
<dd>Create a cpu pool based an config from a <i>configfile</i> or command-line parameters. Variable settings from the <i>configfile</i> may be altered by specifying new or additional assignments on the command line. <p>See the <b>xlcpupool.cfg</b>(5) manpage for more information.</p> <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-f=FILE</b>, <b>--defconfig=FILE</b></dt> 
<dd>Use the given configuration file.</dd>
</dl> 
<dl> 
<dt><b>cpupool-list</b> [<i>OPTIONS</i>] [<i>cpu-pool</i>]</dt> 
<dd>List CPU pools on the host. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-c</b>, <b>--cpus</b></dt> 
<dd>If this option is specified, <b>xl</b> prints a list of CPUs used by <i>cpu-pool</i>.</dd>
</dl> 
<dl> 
<dt><b>cpupool-destroy</b> <i>cpu-pool</i></dt> 
<dd>Deactivates a cpu pool. This is possible only if no domain is active in the cpu-pool.</dd> 
<dt><b>cpupool-rename</b> <i>cpu-pool</i> &lt;newname&gt;</dt> 
<dd>Renames a cpu-pool to <i>newname</i>.</dd> 
<dt><b>cpupool-cpu-add</b> <i>cpu-pool</i> <i>cpus|node:nodes</i></dt> 
<dd>Adds one or more CPUs or NUMA nodes to <i>cpu-pool</i>. CPUs and NUMA nodes can be specified as single CPU/node IDs or as ranges. <p>For example:</p>  <pre> (a) xl cpupool-cpu-add mypool 4
 (b) xl cpupool-cpu-add mypool 1,5,10-16,^13
 (c) xl cpupool-cpu-add mypool node:0,nodes:2-3,^10-12,8
    </pre> <p>means adding CPU 4 to mypool, in (a); adding CPUs 1,5,10,11,12,14,15 and 16, in (b); and adding all the CPUs of NUMA nodes 0, 2 and 3, plus CPU 8, but keeping out CPUs 10,11,12, in (c).</p> <p>All the specified CPUs that can be added to the cpupool will be added to it. If some CPU can't (e.g., because they're already part of another cpupool), an error is reported about each one of them.</p> </dd> 
<dt><b>cpupool-cpu-remove</b> <i>cpu-pool</i> <i>cpus|node:nodes</i></dt> 
<dd>Removes one or more CPUs or NUMA nodes from <i>cpu-pool</i>. CPUs and NUMA nodes can be specified as single CPU/node IDs or as ranges, using the exact same syntax as in <b>cpupool-cpu-add</b> above.</dd> 
<dt><b>cpupool-migrate</b> <i>domain-id</i> <i>cpu-pool</i></dt> 
<dd>Moves a domain specified by domain-id or domain-name into a cpu-pool. Domain-0 can't be moved to another cpu-pool.</dd> 
<dt><b>cpupool-numa-split</b></dt> 
<dd>Splits up the machine into one cpu-pool per numa node.</dd>
</dl> <h2>VIRTUAL DEVICE COMMANDS</h2>
<p>Most virtual devices can be added and removed while guests are running, assuming that the necessary support exists in the guest OS. The effect to the guest OS is much the same as any hotplug event.</p> <h3>BLOCK DEVICES</h3>
<dl> 
<dt><b>block-attach</b> <i>domain-id</i> <i>disc-spec-component(s)</i> ...</dt> 
<dd>Create a new virtual block device and attach it to the specified domain. A disc specification is in the same format used for the <b>disk</b> variable in the domain config file. See <b>xl-disk-configuration</b>(5). This will trigger a hotplug event for the guest. <p>Note that only PV block devices are supported by block-attach. Requests to attach emulated devices (eg, vdev=hdc) will result in only the PV view being available to the guest.</p> </dd> 
<dt><b>block-detach</b> [<i>OPTIONS</i>] <i>domain-id</i> <i>devid</i></dt> 
<dd>Detach a domain's virtual block device. <i>devid</i> may be the symbolic name or the numeric device id given to the device by domain 0. You will need to run <b>xl block-list</b> to determine that number. <p>Detaching the device requires the cooperation of the domain. If the domain fails to release the device (perhaps because the domain is hung or is still using the device), the detach will fail.</p> <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>--force</b></dt> 
<dd>If this parameter is specified the device will be forcefully detached, which may cause IO errors in the domain and possibly a guest crash</dd>
</dl> 
<dl> 
<dt><b>block-list</b> <i>domain-id</i></dt> 
<dd>List virtual block devices for a domain.</dd> 
<dt><b>cd-insert</b> <i>domain-id</i> <i>virtualdevice</i> <i>target</i></dt> 
<dd>Insert a cdrom into a guest domain's existing virtual cd drive. The virtual drive must already exist but can be empty. How the device should be presented to the guest domain is specified by the <i>virtualdevice</i> parameter; for example &quot;hdc&quot;. Parameter <i>target</i> is the target path in the backend domain (usually domain 0) to be exported; can be a block device or a file etc. See <b>target</b> in <b>xl-disk-configuration</b>(5). <p>Only works with HVM domains.</p> </dd> 
<dt><b>cd-eject</b> <i>domain-id</i> <i>virtualdevice</i></dt> 
<dd>Eject a cdrom from a guest domain's virtual cd drive, specified by <i>virtualdevice</i>. Only works with HVM domains.</dd>
</dl> <h3>NETWORK DEVICES</h3>
<dl> 
<dt><b>network-attach</b> <i>domain-id</i> <i>network-device</i></dt> 
<dd>Creates a new network device in the domain specified by <i>domain-id</i>. <i>network-device</i> describes the device to attach, using the same format as the <b>vif</b> string in the domain config file. See <b>xl.cfg</b>(5) and <b>xl-network-configuration</b>(5) for more information. <p>Note that only attaching PV network interfaces is supported.</p> </dd> 
<dt><b>network-detach</b> <i>domain-id</i> <i>devid|mac</i></dt> 
<dd>Removes the network device from the domain specified by <i>domain-id</i>. <i>devid</i> is the virtual interface device number within the domain (i.e. the 3 in vif22.3). Alternatively, the <i>mac</i> address can be used to select the virtual interface to detach.</dd> 
<dt><b>network-list</b> <i>domain-id</i></dt> 
<dd>List virtual network interfaces for a domain.</dd>
</dl> <h3>CHANNEL DEVICES</h3>
<dl> 
<dt><b>channel-list</b> <i>domain-id</i></dt> 
<dd>List virtual channel interfaces for a domain.</dd>
</dl> <h3>VIRTUAL TRUSTED PLATFORM MODULE (vTPM) DEVICES</h3>
<dl> 
<dt><b>vtpm-attach</b> <i>domain-id</i> <i>vtpm-device</i></dt> 
<dd>Creates a new vtpm (virtual Trusted Platform Module) device in the domain specified by <i>domain-id</i>. <i>vtpm-device</i> describes the device to attach, using the same format as the <b>vtpm</b> string in the domain config file. See <b>xl.cfg</b>(5) for more information.</dd> 
<dt><b>vtpm-detach</b> <i>domain-id</i> <i>devid|uuid</i></dt> 
<dd>Removes the vtpm device from the domain specified by <i>domain-id</i>. <i>devid</i> is the numeric device id given to the virtual Trusted Platform Module device. You will need to run <b>xl vtpm-list</b> to determine that number. Alternatively, the <i>uuid</i> of the vtpm can be used to select the virtual device to detach.</dd> 
<dt><b>vtpm-list</b> <i>domain-id</i></dt> 
<dd>List virtual Trusted Platform Modules for a domain.</dd>
</dl> <h3>VDISPL DEVICES</h3>
<dl> 
<dt><b>vdispl-attach</b> <i>domain-id</i> <i>vdispl-device</i></dt> 
<dd>Creates a new vdispl device in the domain specified by <i>domain-id</i>. <i>vdispl-device</i> describes the device to attach, using the same format as the <b>vdispl</b> string in the domain config file. See <b>xl.cfg</b>(5) for more information. <p><b>NOTES</b></p> </dd>
</dl> 
<p>As in <i>vdispl-device</i> string semicolon is used then put quotes or escaping when using from the shell.</p><p><b>EXAMPLE</b></p>

<p>xl vdispl-attach DomU connectors='id0:1920x1080;id1:800x600;id2:640x480'</p><p>or</p>
<p>xl vdispl-attach DomU connectors=id0:1920x1080\;id1:800x600\;id2:640x480</p>  
<dl> 
<dt><b>vdispl-detach</b> <i>domain-id</i> <i>dev-id</i></dt> 
<dd>Removes the vdispl device specified by <i>dev-id</i> from the domain specified by <i>domain-id</i>.</dd> 
<dt><b>vdispl-list</b> <i>domain-id</i></dt> 
<dd>List virtual displays for a domain.</dd>
</dl> <h3>VSND DEVICES</h3>
<dl> 
<dt><b>vsnd-attach</b> <i>domain-id</i> <i>vsnd-item</i> <i>vsnd-item</i> ...</dt> 
<dd>Creates a new vsnd device in the domain specified by <i>domain-id</i>. <i>vsnd-item</i>'s describe the vsnd device to attach, using the same format as the <b>VSND_ITEM_SPEC</b> string in the domain config file. See <b>xl.cfg</b>(5) for more information. <p><b>EXAMPLE</b></p> </dd>
</dl> 
<p>xl vsnd-attach DomU 'CARD, short-name=Main, sample-formats=s16_le;s8;u32_be' 'PCM, name=Main' 'STREAM, id=0, type=p' 'STREAM, id=1, type=c, channels-max=2'</p> 
<dl> 
<dt><b>vsnd-detach</b> <i>domain-id</i> <i>dev-id</i></dt> 
<dd>Removes the vsnd device specified by <i>dev-id</i> from the domain specified by <i>domain-id</i>.</dd> 
<dt><b>vsnd-list</b> <i>domain-id</i></dt> 
<dd>List vsnd devices for a domain.</dd>
</dl> <h3>KEYBOARD DEVICES</h3>
<dl> 
<dt><b>vkb-attach</b> <i>domain-id</i> <i>vkb-device</i></dt> 
<dd>Creates a new keyboard device in the domain specified by <i>domain-id</i>. <i>vkb-device</i> describes the device to attach, using the same format as the <b>VKB_SPEC_STRING</b> string in the domain config file. See <b>xl.cfg</b>(5) for more information.</dd> 
<dt><b>vkb-detach</b> <i>domain-id</i> <i>devid</i></dt> 
<dd>Removes the keyboard device from the domain specified by <i>domain-id</i>. <i>devid</i> is the virtual interface device number within the domain</dd> 
<dt><b>vkb-list</b> <i>domain-id</i></dt> 
<dd>List virtual network interfaces for a domain.</dd>
</dl> <h2>PCI PASS-THROUGH</h2>
<dl> 
<dt><b>pci-assignable-list</b> [<i>-n</i>]</dt> 
<dd>List all the <b>BDF</b> of assignable PCI devices. See <b>xl-pci-configuration</b>(5) for more information. If the -n option is specified then any name supplied when the device was made assignable will also be displayed. <p>These are devices in the system which are configured to be available for passthrough and are bound to a suitable PCI backend driver in domain 0 rather than a real driver.</p> </dd> 
<dt><b>pci-assignable-add</b> [<i>-n NAME</i>] <i>BDF</i></dt> 
<dd>Make the device at <b>BDF</b> assignable to guests. See <b>xl-pci-configuration</b>(5) for more information. If the -n option is supplied then the assignable device entry will the named with the given <b>NAME</b>. <p>This will bind the device to the pciback driver and assign it to the &quot;quarantine domain&quot;. If it is already bound to a driver, it will first be unbound, and the original driver stored so that it can be re-bound to the same driver later if desired. If the device is already bound, it will assign it to the quarantine domain and return success.</p> <p>CAUTION: This will make the device unusable by Domain 0 until it is returned with pci-assignable-remove. Care should therefore be taken not to do this on a device critical to domain 0's operation, such as storage controllers, network interfaces, or GPUs that are currently being used.</p> </dd> 
<dt><b>pci-assignable-remove</b> [<i>-r</i>] <i>BDF</i>|<i>NAME</i></dt> 
<dd>Make a device non-assignable to guests. The device may be identified either by its <b>BDF</b> or the <b>NAME</b> supplied when the device was made assignable. See <b>xl-pci-configuration</b>(5) for more information. <p>This will at least unbind the device from pciback, and re-assign it from the &quot;quarantine domain&quot; back to domain 0. If the -r option is specified, it will also attempt to re-bind the device to its original driver, making it usable by Domain 0 again. If the device is not bound to pciback, it will return success.</p> <p>Note that this functionality will work even for devices which were not made assignable by <b>pci-assignable-add</b>. This can be used to allow dom0 to access devices which were automatically quarantined by Xen after domain destruction as a result of Xen's <b>iommu=quarantine</b> command-line default.</p> <p>As always, this should only be done if you trust the guest, or are confident that the particular device you're re-assigning to dom0 will cancel all in-flight DMA on FLR.</p> </dd> 
<dt><b>pci-attach</b> <i>domain-id</i> <i>PCI_SPEC_STRING</i></dt> 
<dd>Hot-plug a new pass-through pci device to the specified domain. See <b>xl-pci-configuration</b>(5) for more information.</dd> 
<dt><b>pci-detach</b> [<i>OPTIONS</i>] <i>domain-id</i> <i>PCI_SPEC_STRING</i></dt> 
<dd>Hot-unplug a pci device that was previously passed through to a domain. See <b>xl-pci-configuration</b>(5) for more information. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-f</b></dt> 
<dd>If this parameter is specified, <b>xl</b> is going to forcefully remove the device even without guest domain's collaboration.</dd>
</dl> 
<dl> 
<dt><b>pci-list</b> <i>domain-id</i></dt> 
<dd>List the <b>BDF</b> of pci devices passed through to a domain.</dd>
</dl> <h2>USB PASS-THROUGH</h2>
<dl> 
<dt><b>usbctrl-attach</b> <i>domain-id</i> <i>usbctrl-device</i></dt> 
<dd>Create a new USB controller in the domain specified by <i>domain-id</i>, <i>usbctrl-device</i> describes the device to attach, using form &quot;KEY=VALUE KEY=VALUE ...&quot; where <b>KEY=VALUE</b> has the same meaning as the <b>usbctrl</b> description in the domain config file. See <b>xl.cfg</b>(5) for more information.</dd> 
<dt><b>usbctrl-detach</b> <i>domain-id</i> <i>devid</i></dt> 
<dd>Destroy a USB controller from the specified domain. <b>devid</b> is devid of the USB controller.</dd> 
<dt><b>usbdev-attach</b> <i>domain-id</i> <i>usbdev-device</i></dt> 
<dd>Hot-plug a new pass-through USB device to the domain specified by <i>domain-id</i>, <i>usbdev-device</i> describes the device to attach, using form &quot;KEY=VALUE KEY=VALUE ...&quot; where <b>KEY=VALUE</b> has the same meaning as the <b>usbdev</b> description in the domain config file. See <b>xl.cfg</b>(5) for more information.</dd> 
<dt><b>usbdev-detach</b> <i>domain-id</i> <i>controller=devid</i> <i>port=number</i></dt> 
<dd>Hot-unplug a previously assigned USB device from a domain. <b>controller=devid</b> and <b>port=number</b> is USB controller:port in the guest domain the USB device is attached to.</dd> 
<dt><b>usb-list</b> <i>domain-id</i></dt> 
<dd>List pass-through usb devices for a domain.</dd>
</dl> <h2>DEVICE-MODEL CONTROL</h2>
<dl> 
<dt><b>qemu-monitor-command</b> <i>domain-id</i> <i>command</i></dt> 
<dd>Issue a monitor command to the device model of the domain specified by <i>domain-id</i>. <i>command</i> can be any valid command qemu understands. This can be e.g. used to add non-standard devices or devices with non-standard parameters to a domain. The output of the command is printed to stdout. <p><b>Warning:</b> This qemu monitor access is provided for convenience when debugging, troubleshooting, and experimenting. Its use is not supported by the Xen Project.</p> <p>Specifically, not all information displayed by the qemu monitor will necessarily be accurate or complete, because in a Xen system qemu does not have a complete view of the guest.</p> <p>Furthermore, modifying the guest's setup via the qemu monitor may conflict with the Xen toolstack's assumptions. Resulting problems may include, but are not limited to: guest crashes; toolstack error messages; inability to migrate the guest; and security vulnerabilities which are not covered by the Xen Project security response policy.</p> <p><b>EXAMPLE</b></p> <p>Obtain information of USB devices connected as such via the device model (only!) to a domain:</p>  <pre> xl qemu-monitor-command vm1 'info usb'
  Device 0.2, Port 5, Speed 480 Mb/s, Product Mass Storage
    </pre> </dd>
</dl> <h2>FLASK</h2>
<p><b>FLASK</b> is a security framework that defines a mandatory access control policy providing fine-grained controls over Xen domains, allowing the policy writer to define what interactions between domains, devices, and the hypervisor are permitted. Some example of what you can do using XSM/FLASK: <br/> - Prevent two domains from communicating via event channels or grants <br/> - Control which domains can use device passthrough (and which devices) <br/> - Restrict or audit operations performed by privileged domains <br/> - Prevent a privileged domain from arbitrarily mapping pages from other <br/> domains.</p>
<p>You can find more details on how to use FLASK and an example security policy here: &lt;https://xenbits.xenproject.org/docs/unstable/misc/xsm-flask.txt&gt;</p>
<dl> 
<dt><b>getenforce</b></dt> 
<dd>Determine if the FLASK security module is loaded and enforcing its policy.</dd> 
<dt><b>setenforce</b> <i>1|0|Enforcing|Permissive</i></dt> 
<dd>Enable or disable enforcing of the FLASK access controls. The default is permissive, but this can be changed to enforcing by specifying &quot;flask=enforcing&quot; or &quot;flask=late&quot; on the hypervisor's command line.</dd> 
<dt><b>loadpolicy</b> <i>policy-file</i></dt> 
<dd>Load FLASK policy from the given policy file. The initial policy is provided to the hypervisor as a multiboot module; this command allows runtime updates to the policy. Loading new security policy will reset runtime changes to device labels.</dd>
</dl> <h2>PLATFORM SHARED RESOURCE MONITORING/CONTROL</h2>
<p>Intel Haswell and later server platforms offer shared resource monitoring and control technologies. The availability of these technologies and the hardware capabilities can be shown with <b>psr-hwinfo</b>.</p>
<p>See &lt;https://xenbits.xenproject.org/docs/unstable/misc/xl-psr.html&gt; for more information.</p>
<dl> 
<dt><b>psr-hwinfo</b> [<i>OPTIONS</i>]</dt> 
<dd>Show Platform Shared Resource (PSR) hardware information. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-m</b>, <b>--cmt</b></dt> 
<dd>Show Cache Monitoring Technology (CMT) hardware information.</dd> 
<dt><b>-a</b>, <b>--cat</b></dt> 
<dd>Show Cache Allocation Technology (CAT) hardware information.</dd>
</dl>  <h3>CACHE MONITORING TECHNOLOGY</h3>
<p>Intel Haswell and later server platforms offer monitoring capability in each logical processor to measure specific platform shared resource metric, for example, L3 cache occupancy. In the Xen implementation, the monitoring granularity is domain level. To monitor a specific domain, just attach the domain id with the monitoring service. When the domain doesn't need to be monitored any more, detach the domain id from the monitoring service.</p>
<p>Intel Broadwell and later server platforms also offer total/local memory bandwidth monitoring. Xen supports per-domain monitoring for these two additional monitoring types. Both memory bandwidth monitoring and L3 cache occupancy monitoring share the same set of underlying monitoring service. Once a domain is attached to the monitoring service, monitoring data can be shown for any of these monitoring types.</p>
<p>There is no cache monitoring and memory bandwidth monitoring on L2 cache so far.</p>
<dl> 
<dt><b>psr-cmt-attach</b> <i>domain-id</i></dt> 
<dd>attach: Attach the platform shared resource monitoring service to a domain.</dd> 
<dt><b>psr-cmt-detach</b> <i>domain-id</i></dt> 
<dd>detach: Detach the platform shared resource monitoring service from a domain.</dd> 
<dt><b>psr-cmt-show</b> <i>psr-monitor-type</i> [<i>domain-id</i>]</dt> 
<dd>Show monitoring data for a certain domain or all domains. Current supported monitor types are: <br/> - &quot;cache-occupancy&quot;: showing the L3 cache occupancy(KB). <br/> - &quot;total-mem-bandwidth&quot;: showing the total memory bandwidth(KB/s). <br/> - &quot;local-mem-bandwidth&quot;: showing the local memory bandwidth(KB/s).</dd>
</dl> <h3>CACHE ALLOCATION TECHNOLOGY</h3>
<p>Intel Broadwell and later server platforms offer capabilities to configure and make use of the Cache Allocation Technology (CAT) mechanisms, which enable more cache resources (i.e. L3/L2 cache) to be made available for high priority applications. In the Xen implementation, CAT is used to control cache allocation on VM basis. To enforce cache on a specific domain, just set capacity bitmasks (CBM) for the domain.</p>
<p>Intel Broadwell and later server platforms also offer Code/Data Prioritization (CDP) for cache allocations, which support specifying code or data cache for applications. CDP is used on a per VM basis in the Xen implementation. To specify code or data CBM for the domain, CDP feature must be enabled and CBM type options need to be specified when setting CBM, and the type options (code and data) are mutually exclusive. There is no CDP support on L2 so far.</p>
<dl> 
<dt><b>psr-cat-set</b> [<i>OPTIONS</i>] <i>domain-id</i> <i>cbm</i></dt> 
<dd>Set cache capacity bitmasks(CBM) for a domain. For how to specify <i>cbm</i> please refer to &lt;https://xenbits.xenproject.org/docs/unstable/misc/xl-psr.html&gt;. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-s SOCKET</b>, <b>--socket=SOCKET</b></dt> 
<dd>Specify the socket to process, otherwise all sockets are processed.</dd> 
<dt><b>-l LEVEL</b>, <b>--level=LEVEL</b></dt> 
<dd>Specify the cache level to process, otherwise the last level cache (L3) is processed.</dd> 
<dt><b>-c</b>, <b>--code</b></dt> 
<dd>Set code CBM when CDP is enabled.</dd> 
<dt><b>-d</b>, <b>--data</b></dt> 
<dd>Set data CBM when CDP is enabled.</dd>
</dl> 
<dl> 
<dt><b>psr-cat-show</b> [<i>OPTIONS</i>] [<i>domain-id</i>]</dt> 
<dd>Show CAT settings for a certain domain or all domains. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-l LEVEL</b>, <b>--level=LEVEL</b></dt> 
<dd>Specify the cache level to process, otherwise the last level cache (L3) is processed.</dd>
</dl>  <h3>Memory Bandwidth Allocation</h3>
<p>Intel Skylake and later server platforms offer capabilities to configure and make use of the Memory Bandwidth Allocation (MBA) mechanisms, which provides OS/VMMs the ability to slow misbehaving apps/VMs by using a credit-based throttling mechanism. In the Xen implementation, MBA is used to control memory bandwidth on VM basis. To enforce bandwidth on a specific domain, just set throttling value (THRTL) for the domain.</p>
<dl> 
<dt><b>psr-mba-set</b> [<i>OPTIONS</i>] <i>domain-id</i> <i>thrtl</i></dt> 
<dd>Set throttling value (THRTL) for a domain. For how to specify <i>thrtl</i> please refer to &lt;https://xenbits.xenproject.org/docs/unstable/misc/xl-psr.html&gt;. <p><b>OPTIONS</b></p> </dd>
</dl> <dl> 
<dt><b>-s SOCKET</b>, <b>--socket=SOCKET</b></dt> 
<dd>Specify the socket to process, otherwise all sockets are processed.</dd>
</dl> 
<dl> 
<dt><b>psr-mba-show</b> [<i>domain-id</i>]</dt> 
<dd>Show MBA settings for a certain domain or all domains. For linear mode, it shows the decimal value. For non-linear mode, it shows hexadecimal value.</dd>
</dl> <h2>IGNORED FOR COMPATIBILITY WITH XM</h2>
<p>xl is mostly command-line compatible with the old xm utility used with the old Python xend. For compatibility, the following options are ignored:</p>
<dl> 
<dt><b>xl migrate --live</b></dt> 

</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of xl:</p>
<dl> 
<dt>LIBXL_BOOTLOADER_RESTRICT</dt> 
<dd>Equivalent to <b>xl.cfg</b>(5) <b>bootloader_restrict</b> option. Provided for compatibility reasons. Having this variable set is equivalent to enabling the option, even if the value is 0. <p>If set takes precedence over <b>xl.cfg</b>(5) and <b>xl.conf</b>(5) <b>bootloader_restrict</b> options.</p> </dd> 
<dt>LIBXL_BOOTLOADER_USER</dt> 
<dd>Equivalent to <b>xl.cfg</b>(5) <b>bootloader_user</b> option. Provided for compatibility reasons. <p>If set takes precedence over <b>xl.cfg</b>(5) <b>bootloader_user</b> option.</p> </dd> 
<dt>LIBXL_BOOTLOADER_TIMEOUT</dt> 
<dd>Timeout in seconds for bootloader execution when running in restricted mode. Otherwise the build time default in LIBXL_BOOTLOADER_TIMEOUT will be used. <p>If defined the value must be an unsigned integer between 0 and INT_MAX, otherwise behavior is undefined. Setting to 0 disables the timeout.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>The following man pages:</p>
<p><b>xl.cfg</b>(5), <b>xlcpupool.cfg</b>(5), <b><a href="/docs/linux/man/1-xentop/">xentop</a></b>(1), <b>xl-disk-configuration</b>(5) <b>xl-network-configuration</b>(5)</p>
<p>And the following documents on the xenproject.org website:</p>
<p>&lt;https://xenbits.xenproject.org/docs/unstable/misc/xsm-flask.txt&gt; &lt;https://xenbits.xenproject.org/docs/unstable/misc/xl-psr.html&gt;</p>
<p>For systems that don't automatically bring the CPU online:</p>
<p>&lt;https://wiki.xenproject.org/wiki/Paravirt_Linux_CPU_Hotplug&gt;</p> <h2>BUGS</h2>
<p>Send bugs to xen-devel@lists.xenproject.org, see https://wiki.xenproject.org/wiki/Reporting_Bugs_against_Xen_Project on how to send bug reports.</p>
