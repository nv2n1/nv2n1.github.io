---
title: "lircd(8)"
name: "lircd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lircd/"
description: "lircd – Decode infrared signals and provide them on a socket."
---

<p><b>lircd</b> - Decode infrared signals and provide them on a socket.</p> <h2>SYNOPSIS</h2>
<pre><code>lircd [options] [config file]</code></pre><h2>DESCRIPTION</h2>
<p>The main task of lircd is to decode the infrared signals and provide an uniform interface for client applications. Clients can connect to lircd through a Unix domain socket, by default /var/run/lirc/lircd. Using this socket they will get the infrared codes received by lircd and they can send commands to lircd.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>config file</i></dt> 
<dd>The configuration file, by default /etc/lirc/lircd.conf. A relative path is interpreted from /etc/lirc. The default configuration file includes all files in /etc/lircd.conf.d.</dd>
<dd>Each remote which should be decoded by lircd usually requires that a specific file is used e. g., by copying it to /etc/lirc/lirc.conf.d/. The format is described in <a href="/docs/linux/man/5-lircd-conf/">lircd.conf</a>(5). Configuration files could be found using irdb-get(1) or lirc-setup(1). It's also possible to generate a config file using <a href="/docs/linux/man/1-irrecord/">irrecord</a>(1)  </dd></dl> <h2>OPTIONS</h2>
<p>Common options:</p>
<dl> 
<dt><b>-d, --device</b> &lt;<i>device</i>&gt;</dt> 
<dd>Select the character device which lircd should read from. The default is currently /dev/lirc0 on most systems.</dd>
<dd>Some drivers, including the default <i>devinput</i> driver, supports the <i>auto</i> device which picks the first usable device found for the actual driver.</dd> 
 
<dd>When using the devinput driver <i>name=STRING</i> or <i>phys=STRING</i> can be used to select the device; lircd will look in /dev/input to find a device with a matching description. This is useful in case the device name isn't fixed. <i>STRING</i> may contain the '*' and '?' wildcards and '\' to mark them as literal. Use <b>mode2 --driver devinput --list-devices </b>to list the actual devices.</dd></dl>
<dl> 
<dt><b>-H, --driver</b> &lt;<i>driver</i>&gt;</dt> 
<dd>The driver to use. Using <i>--driver help</i> lists all available drivers, see DRIVER LOADING below.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Displays short help message.</dd>
</dl>
<p>Other options:</p>
<dl> 
<dt><b>-a, --allow-simulate</b></dt> 
<dd>Enable the SIMULATE command which can be issued using <a href="/docs/linux/man/1-irsend/">irsend</a>(1) or the client API. This will allow simulating arbitrary IR events from the command line. Use this option with caution because it will give all users with access to the lircd socket wide control over the system. E.g., if you have configured your system to shut down by a button press on your remote control, everybody will be able to shut down your system from the command line.</dd> 
<dt><b>-c, --connect</b> [<i>host[:port]][,[host[:port]]</i>]</dt> 
<dd>Connects to other lircd servers that provide a network socket at the given host and port number (see <i>--listen</i>). The number of such connections is currently limited to 100. The connecting lircd instance will receive IR events from the lircd instance it connects to. To connect to multiple servers, add them as a comma separated list.</dd> 
<dt><b>-e, --effective-user</b> &lt;<i>uid</i>&gt;</dt> 
<dd>If started as user root, lircd drops it privileges and runs as user &lt;uid&gt; after opening files etc.</dd> 
<dt><b>-i, --immediate-init</b></dt> 
<dd>Lircd normally initializes the driver when the first client connects. If this option is selected, the driver is instead initialized immediately at start.</dd> 
<dt><b>-A, --driver-options</b> <i>key:value[|key:value...]</i></dt> 
<dd>Set one or more options for the driver. The argument is a list of key:value pairs delimited by '|'. The key can not contain spaces, but such are allowed in the value part. Certain characters including '#' and ';' are used as comment markers in the config file and are not allowed anywhere.</dd> 
<dt><b>-Y, --dynamic-codes [EXPERIMENTAL]</b></dt> 
<dd>Allows use of codes which have been decoded for one remote but are not defined in lircd.conf. New codes are dynamically created with a default name. This feature is experimental and subject to all sorts of changes. It has not ben tested thoroughly.</dd> 
<dt><b>-l, --listen</b> [<i>[address:]port]</i>]</dt> 
<dd>Let lircd listen for network connections on the given address/port. The default address is 0.0.0.0, which means that connections on all network interfaces will be accepted. The address must be given in dotted numerical form. Port defaults to 8765. The listening lircd instance will send all IR events to the connecting lircd instances without any security checks.</dd>
<dd>On non-glibc platforms the address:port argument is mandatory, but can be given as an empty string e. g. <i>--listen=</i> which then defaults to <b>0.0.0.0:8765</b>.</dd></dl>
<dl> 
<dt><b>-L, --logfile</b> &lt;<i>logfile path</i>&gt;</dt> 
<dd>Select the lircd daemon log file. logfile is either the string 'syslog' indicating that syslog(1) should be used or a log file path. The default is to use syslog.</dd> 
<dt><b>-D, --loglevel</b> [<i>level</i>]</dt> 
<dd>Determine the amount of logging information. <i>level</i> can be a symbolic syslog level: 'error','warning, 'info', 'notice' or 'debug'. lircd also defines three additional levels 'trace', 'trace1' and 'trace2' which gives even more messages ('trace2' bringing the most). However, in the log these messages are marked as 'debug'.</dd>
<dd>On non-glibc platforms the <i>level</i> argument is mandatory, but can be given as an empty string e. g. <i>--loglevel=</i> which then defaults to <b>debug</b>.</dd> 
 
<dd>The level can also be an integer in the range 3 (almost no messages) to 10.</dd></dl>
<dl> 
<dt><b>-O, --options-file</b> &lt;<i>path</i>&gt;</dt> 
<dd>File containing default values for all options. A relative path is interpreted from current directory. See [FILES] below.</dd> 
<dt><b>-o, --output</b> &lt;<i>output socket</i>&gt;</dt> 
<dd>Select Unix domain socket, which lircd will write remote key codes to. The default currently is /var/run/lirc/lircd.</dd> 
<dt><b>-p, --permission</b> &lt;<i>perm</i>&gt;</dt> 
<dd>Gives the file permission of the output socket if it has to be created in octal representation. See <a href="/docs/linux/man/1-chmod/">chmod</a>(1). If no --permission option is given when the socket is initially created the default is to give all users read and write permissions (0666 in octal representation). If the socket already exists this option has no effect.</dd> 
<dt><b>-p, --pidfile</b> &lt;<i>path</i>&gt;</dt> 
<dd>Select the lircd daemon pid file, defaults to /var/run/lirc/lircd.pid.</dd> 
<dt><b>-U --plugindir</b> &lt;<i>path</i>&gt;</dt> 
<dd>Sets the directory from which lircd loads it's userspace drivers. These are *.so files, by default found as described under DRIVER LOADING. The argument is a :-separated search path.</dd> 
<dt><b>-R, --repeat-max</b> &lt;<i>limit</i>&gt;</dt> 
<dd>Sets an upper limit to the number of repeats when sending a signal. The current default is 600. A SEND_START request will repeat the signal this many times. Also, if the number of repeats in a SEND_ONCE request exceeds this number, it will be replaced by this number.  </dd>
</dl> <h2>SOCKET BROADCAST MESSAGES FORMAT</h2>
<p>When decoding a button press or receiving a SIGHUP signal lircd.conf <b>lircd</b> broadcasts messages to all connected clients.</p>
<p>For each decoded button press a package is made available on the socket. This is printable data formatted as:</p>
<pre>        &lt;code&gt; &lt;repeat count&gt; &lt;button name&gt; &lt;remote control name&gt;</pre>
<p>e.g.,</p>
<pre>        0000000000f40bf0 00 KEY_UP ANIMAX</pre>

<p>The fields are:</p>

<dl> 
<dt><i>code</i></dt> 
<dd>A 16 hexadecimal digits number encoding of the IR signal. It's usage in applications is deprecated and it should be ignored.</dd> 
<dt><i>repeat count</i></dt> 
<dd>shows how long the user has been holding down a button. The counter will start at 0 and increment each time a new IR signal has been received.</dd> 
<dt><i>button name</i></dt> 
<dd>is the name of a key defined in the lircd.conf file.</dd> 
<dt><i>remote control name</i></dt> 
<dd>is the mandatory <i>name</i> attribute in the lircd.conf config file.</dd>
</dl>
<p>These packets are broadcasted to all clients. The only other situation when lircd broadcasts to all clients is when it receives the SIGHUP signal and successfully re-reads its config file. Then it will send a SIGHUP packet to its clients indicating that its configuration might have changed. The sighup packet is three lines</p>

<pre>        BEGIN
        SIGHUP
        END</pre> <h2>SOCKET COMMAND INTERFACE</h2>
<p>Applications can also send commands to lircd over the socket interface. The most common task is sending data, but there are also other commands. Each command is a single printable line, terminated with a newline. For each command, lircd replies with a reply package.</p>
<p>Supported commands:</p>
<dl> 
<dt><b>SEND_ONCE <i>&lt;remote control&gt; &lt;button name&gt; [repeats]</i></b></dt> 
<dd>Tell lircd to send the IR signal associated with the given <i>remote</i> <i>control</i> and <i>button name</i>, and then repeat it <i>repeats</i> times. <i>repeats</i> is a decimal number between 0 and repeat_max. The latter can be given as a --repeat-max command line argument to lircd, and defaults to 600. If <i>repeats</i> is not specified or is less than the minimum number of repeats for the selected remote control, the minimum value will be used.</dd> 
<dt><b>SEND_START <i>&lt;remote control name&gt; &lt;button name&gt;</i></b></dt> 
<dd>Tell lircd to start repeating the given button until it receives a SEND_STOP command. However, the number of repeats is limited to repeat_max. lircd won't accept any new send commands while it is repeating.</dd> 
<dt><b>SEND_STOP <i>&lt;remote control name&gt; &lt;button name&gt;</i></b></dt> 
<dd>Tell lircd to abort a SEND_START command.</dd> 
<dt><b>LIST <i>[remote control]</i></b></dt> 
<dd>Without arguments lircd replies with a list of all defined remote controls. Given a remote control argument, lircd replies with a list of all keys defined in the given remote.</dd> 
<dt><b>SET_INPUTLOG <i>[path]</i></b></dt> 
<dd>Given a path, lircd will start logging all received data on that file. The log is printable lines as defined in <a href="/docs/linux/man/1-mode2/">mode2</a>(1) describing pulse/space durations. Without a path, current logfile is closed and the logging is stopped.</dd> 
<dt><b>DRV_OPTION <i>key</i> <i>value</i></b></dt> 
<dd>Make lircd invoke the drvctl_func(DRVCTL_SET_OPTION, option) with option being made up by the parsed key and value. The return package reflects the outcome of the drvctl_func call.</dd> 
<dt><b>SIMULATE <i>key data</i></b></dt> 
<dd>Given <i>key data</i>, instructs lircd to send this to all clients i. e., to simulate that this key has been decoded. The <i>key data</i> must be formatted exactly as the packet described in [SOCKET BROADCAST MESSAGES FORMAT], notably is the number of digits in code and repeat count hardcoded. This command is only accepted if the --allow-simulate command line option is active.</dd> 
<dt><b>SET_TRANSMITTERS <i>transmitter mask</i></b></dt> 
<dd>Make lircd invoke the drvctl_func(LIRC_SET_TRANSMITTER_MASK, &amp;channels), where channels is the decoded value of <i>transmitter mask</i>. See <a href="/docs/linux/man/4-lirc/">lirc</a>(4) for more information.</dd> 
<dt><b>VERSION</b></dt> 
<dd>Tell lircd to send a version packet response.</dd>
</dl>
<p>The protocol guarantees that broadcasted messages won't interfere with reply packets. But broadcasts may appear at any point between packets. The only exception are SIGHUP packages. These may appear just after you have sent a command to lircd, so you have to make sure you don't confuse them with replies.</p>
<p>The format of the reply packet is</p>

<pre>  BEGIN
  &lt;command&gt;
  [SUCCESS|ERROR]
  [DATA
  n
  n lines of data]
  END</pre>
<p>If the command was successful, data is only sent for the commands that return some information. Note that a packet containing 0 lines of data can be a valid reply.</p>
 <h2>RUNNING AS REGULAR USER</h2>
<p>Traditionally <b>lircd</b> has been running as root since accessing kernel devices like <i>/dev/lirc0</i> by default requires root privileges. However, running a long-running service like this is a major security issue.</p>
<p>The lirc distribution contains example udev rules which makes <i>/dev/lirc[0-9]</i> , USB and serial devices accessible by the <i>lirc</i> user. Using these rules, it is possible to run <b>lircd</b> as a regular user and group such as <i>lirc.</i></p>
 <h2>FILES</h2>
<dl> 
<dt><b>/etc/lirc/lircd.conf</b></dt> 
<dd>Main config file, see <a href="/docs/linux/man/5-lircd-conf/">lircd.conf</a>(5).  </dd> 
<dt><b>/etc/lirc/lirc_options.conf</b></dt> 
<dd>The options file. lircd handles the values under the [lircd] section in this file. The location can be changed using the -O/--options-file command-line option or using the environment variable LIRC_OPTIONS_PATH. The values here are used as defaults for any option not present on command line.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LIRC_OPTIONS_PATH</b></dt> 
<dd>Options file path, see FILES.</dd> 
<dt><b>LIRC_PLUGINDIR</b></dt> 
<dd>Plugin load path, se DRIVER LOADING.</dd> 
<dt><b>LIRC_DEBUG_OPTIONS</b></dt> 
<dd>If set, enables debugging in early stages when the <i>--debug</i> option is yet not parsed.  </dd>
</dl> <h2>DRIVER LOADING</h2>
<p>Drivers are loaded dynamically. This is done from a traditional *ux ´:´-separated path where each component in the path is searched (leading part first, trailing last).</p>
<p>The path used for this is determined by (falling priority):</p>
<ul> <li>The --plugindir option.</li> <li>The 'plugindir' entry in the [lircd] section of the lirc_options.conf file.</li> <li>The environment variable LIRC_PLUGINDIR.</li> <li>A hardcoded default (/usr/lib/aarch64-linux-gnu/lirc/plugins).  </li>
</ul> <h2>SIGNALS</h2>
<dl> 
<dt><b>HUP</b></dt> 
<dd>On receiving SIGHUP lircd re-reads the lircd.conf configuration file (but not lirc_options.conf) and adjusts itself if the file has changed.</dd> 
<dt><b>USR1</b></dt> 
<dd>On receiving SIGUSR1 lircd makes a clean exit.  </dd>
</dl> <h2>DAEMONS</h2>
<p><b>lircd</b> is a daemon. It should be started in some system-dependent init script. By default, lirc ships with systemd files enabling user to control the lircd service.</p> <h2>SEE ALSO</h2>
<p><b>irdb-get</b>(1) <br/> <b>lirc-setup</b>(1) <br/> <b><a href="/docs/linux/man/5-lircd-conf/">lircd.conf</a></b>(5) <br/> <b><a href="/docs/linux/man/1-irrecord/">irrecord</a></b>(1) <br/> <b><a href="/docs/linux/man/4-lirc/">lirc</a></b>(4) <br/> <b>lircd-uinput</b>(8)</p>
