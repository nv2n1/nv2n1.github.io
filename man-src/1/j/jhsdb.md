---
title: "jhsdb(1)"
name: "jhsdb"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jhsdb/"
description: "jhsdb – attach to a Java process or launch a postmortem debugger to analyze the content of a core dump from a crashed Java Virtual Machine (JVM)"
---

<p>jhsdb – attach to a Java process or launch a postmortem debugger to analyze the content of a core dump from a crashed Java Virtual Machine (JVM)</p> <h2>SYNOPSIS</h2>
<p>WARNING: The debugd subcommand and --connect options are deprecated. They will be removed in a future release.</p><p>jhsdb clhsdb [--pid pid | --exe executable --core coredump]</p><p>jhsdb hsdb [--pid pid | --exe executable --core coredump]</p><p>jhsdb debugd (--pid pid | --exe executable --core coredump) [options]</p><p>jhsdb jstack (--pid pid | --exe executable --core coredump | --connect [server-id@]debugd-host) [options]</p><p>jhsdb jmap (--pid pid | --exe executable --core coredump | --connect [server-id@]debugd-host) [options]</p><p>jhsdb jinfo (--pid pid | --exe executable --core coredump | --connect [server-id@]debugd-host) [options]</p><p>jhsdb jsnap (--pid pid | --exe executable --core coredump | --connect [server-id@]debugd-host) [options]</p><dl> 
<dt><i>pid</i></dt> 
<dd>The process ID to which the jhsdb tool should attach. The process must be a Java process. To get a list of Java processes running on a machine, use the ps command or, if the JVM processes are not running in a separate docker instance, the <b>jps</b> command.</dd> 
<dt><i>executable</i></dt> 
<dd>The Java executable file from which the core dump was produced.</dd> 
<dt><i>coredump</i></dt> 
<dd>The core file to which the jhsdb tool should attach.</dd> 
<dt><i>[server-id@]debugd-host</i></dt> 
<dd>An optional server ID and the address of the remote debug server (debugd).</dd> 
<dt><i>options</i></dt> 
<dd>The command-line options for a jhsdb mode. See <b>Options for the debugd Mode</b>, <b>Options for the jstack</b> <b>Mode</b>, <b>Options for the jmap Mode</b>, <b>Options for the</b> <b>jinfo Mode</b>, and <b>Options for the jsnap Mode</b>.</dd>
</dl><p>Note:</p><p>Either the pid or the pair of executable and core files or the [server-id@]debugd-host must be provided for debugd, jstack, jmap, jinfo and jsnap modes.</p><h2>DESCRIPTION</h2>
<p>You can use the jhsdb tool to attach to a Java process or to launch a postmortem debugger to analyze the content of a core-dump from a crashed Java Virtual Machine (JVM). This command is experimental and unsupported.</p>
<p><b>Note:</b></p>
<p>Attaching the jhsdb tool to a live process will cause the process to hang and the process will probably crash when the debugger detaches.</p>
<p>The jhsdb tool can be launched in any one of the following modes:</p>
<dl> 
<dt>jhsdb clhsdb</dt> 
<dd>Starts the interactive command-line debugger.</dd> 
<dt>jhsdb hsdb</dt> 
<dd>Starts the interactive GUI debugger.</dd> 
<dt>jhsdb debugd</dt> 
<dd>Starts the remote debug server.</dd> 
<dt>jhsdb jstack</dt> 
<dd>Prints stack and locks information.</dd> 
<dt>jhsdb jmap</dt> 
<dd>Prints heap information.</dd> 
<dt>jhsdb jinfo</dt> 
<dd>Prints basic JVM information.</dd> 
<dt>jhsdb jsnap</dt> 
<dd>Prints performance counter information.</dd> 
<dt>jhsdb <i>command</i> --help</dt> 
<dd>Displays the options available for the <i>command</i>.</dd>
</dl> <h2>OPTIONS FOR THE DEBUGD MODE</h2>
<dl> 
<dt>--serverid <i>server-id</i></dt> 
<dd>An optional unique ID for this debug server. This is required if multiple debug servers are run on the same machine.</dd> 
<dt>--rmiport <i>port</i></dt> 
<dd>Sets the port number to which the RMI connector is bound. If not specified a random available port is used.</dd> 
<dt>--registryport <i>port</i></dt> 
<dd>Sets the RMI registry port. This option overrides the system property 'sun.jvm.hotspot.rmi.port'. If not specified, the system property is used. If the system property is not set, the default port 1099 is used.</dd> 
<dt>--hostname <i>hostname</i></dt> 
<dd>Sets the hostname the RMI connector is bound. The value could be a hostname or an IPv4/IPv6 address. This option overrides the system property 'java.rmi.server.hostname'. If not specified, the system property is used. If the system property is not set, a system hostname is used.</dd>
</dl> <h2>OPTIONS FOR THE JINFO MODE</h2>
<dl> 
<dt>--flags</dt> 
<dd>Prints the VM flags.</dd> 
<dt>--sysprops</dt> 
<dd>Prints the Java system properties.</dd> 
<dt>no option</dt> 
<dd>Prints the VM flags and the Java system properties.</dd>
</dl> <h2>OPTIONS FOR THE JMAP MODE</h2>
<dl> 
<dt>no option</dt> 
<dd>Prints the same information as Solaris pmap.</dd> 
<dt>--heap</dt> 
<dd>Prints the java heap summary.</dd> 
<dt>--binaryheap</dt> 
<dd>Dumps the java heap in hprof binary format.</dd> 
<dt>--dumpfile <i>name</i></dt> 
<dd>The name of the dumpfile.</dd> 
<dt>--histo</dt> 
<dd>Prints the histogram of java object heap.</dd> 
<dt>--clstats</dt> 
<dd>Prints the class loader statistics.</dd> 
<dt>--finalizerinfo</dt> 
<dd>Prints the information on objects awaiting finalization.</dd>
</dl> <h2>OPTIONS FOR THE JSTACK MODE</h2>
<dl> 
<dt>--locks</dt> 
<dd>Prints the java.util.concurrent locks information.</dd> 
<dt>--mixed</dt> 
<dd>Attempts to print both java and native frames if the platform allows it.</dd>
</dl> <h2>OPTIONS FOR THE JSNAP MODE</h2>
<dl> 
<dt>--all</dt> 
<dd>Prints all performance counters.</dd>
</dl>
