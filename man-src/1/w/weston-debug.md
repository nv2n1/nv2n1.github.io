---
title: "weston-debug(1)"
name: "weston-debug"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weston-debug/"
description: "weston-debug – a tool for getting debug messages from compositor."
---

<p>weston-debug – a tool for getting debug messages from compositor.</p> <h2>SYNOPSIS</h2>
<pre><code>weston-debug [options] [names]</code></pre><h2>DESCRIPTION</h2>
<p><b>weston-debug</b> is a debugging tool which uses weston_debug_v1 interface to get the debug messages from the compositor. The debug messages are categorized into different debug streams by the compositor (example: logs, proto, list, etc.,) and the compositor requires a file descriptor to stream the messages.</p>
<p>This tool accepts a file name or a file descriptor (not both) and any desired debug stream names from the user as command line arguments and subscribes the desired streams from the compositor by using the weston_debug_v1 interface. After the subscription, the compositor will start to write the debug messages to the shared file descriptor.</p>
<p>If no file name or file descriptor argument is given, the tool will use the stdout file descriptor.</p>
 <h2>OPTIONS</h2>
<p><b>weston-debug</b> accepts the following command line options.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print the help text and exit with success.</dd> 
<dt><b>-l, --list</b></dt> 
<dd>List the available debug streams supported by the compositor. May be used together with --all or a list of debug stream names.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Bind all debug streams offered by the compositor. Mututally exclusive with explicitly specifying stream names.</dd> 
<dt><b>-o FILE, --output FILE</b></dt> 
<dd>Direct output to file named FILE. Use - for stdout. Stdout is the default. Mutually exclusive with -f.</dd> 
<dt><b>-f FD, --outfd FD</b></dt> 
<dd>Direct output to the file descriptor FD. Stdout (1) is the default. Mutually exclusive with -o.</dd> 
<dt><b>[names]</b></dt> 
<dd>A list of debug streams to bind to. Mutually exclusive with --all.</dd>
</dl>
