---

title: "mode2(1)"
name: "mode2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mode2/"
description: "mode2 – Show kernel output available for LIRC drivers"
---

<p><b>mode2</b> - Show kernel output available for LIRC drivers</p>
 <h2>SYNOPSIS</h2>
<p>mode2 --driver &lt;driver&gt; [--device &lt;device&gt;] [other options]</p><p>mode2 --raw --device &lt;device&gt; [other options]</p><p>mode2 --driver &lt;driver&gt; --list-devices</p><h2>DESCRIPTION</h2>
<p>The original purpose of this program has been to check operation of home-brew LIRC receiver hardware and to see the IR waveform of the remote controller without an expensive oscilloscope. Over time, <b>mode2</b> has evolved to a generic tool to check what kind of output the kernel makes available for lirc.</p>
<p>mode2 will simply print pulse and space lengths to stdout for drivers supporting LIRC_MODE_MODE2. For drivers supporting LIRC_MODE_LIRCCODE such as TV-cards and the irman driver writes the decoded, integer values.</p>
<p>From version 0.9.4, <b>mode2</b> can also list the devices available for a given driver. This requires enumeration support which is available in most but not all drivers.</p>
<p>When given the correct driver mode2 should always work. Without a driver, the --raw option should always work for /dev/lirc* devices. At the time of writing, usb devices also works in most cases. However, since it is tricky to get the path to the usb device, such ones are normally best accessed using a driver.</p>
<p>Not all drivers requires a device.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <b>--device</b>=<i>device</i></dt> 
<dd>Read from given device.</dd> 
<dt><b>-H</b> <b>--driver</b>=<i>driver</i></dt> 
<dd>Use given driver.</dd> 
<dt><b>-m</b> <b>--mode</b></dt> 
<dd>Write pulse/space data as raw config files. Does not affect LIRCCODE drivers.</dd> 
<dt><b>-s</b> <b>--scope</b>=<i>time</i></dt> 
<dd>Enable 'scope like display with time us per char. Does not affect lirccode drivers.</dd> 
<dt><b>-k</b> <b>--keep-root</b></dt> 
<dd>Don't drop root privileges after opening device. See RUNNING AS ROOT.</dd> 
<dt><b>-l</b> <b>--list-devices</b></dt> 
<dd>List all available devices for given driver. Requires support not present in all drivers.</dd> 
<dt><b>-g</b> <b>--gap</b>=<i>time</i></dt> 
<dd>Treat spaces longer than time as the gap. Time is in microseconds.</dd> 
<dt><b>-r</b> <b>--raw</b></dt> 
<dd>Access device directly. This is primarely intended to be used with kernel rc drivers i .e., when accessing <i>/dev/lirc*</i> devices. Using other devices might work, but is in general undefined.</dd> 
<dt><b>-A</b> <b>--driver-options</b>=<i>key:value[|key:value...]</i></dt> 
<dd>Set driver-specific option named key to given value.</dd> 
<dt><b>-U</b> <b>--plugindir</b>=<i>directory</i></dt> 
<dd>Load drivers from directory. See DRIVER LOADING.</dd> 
<dt><b>-O, </b><b>--options-file</b> &lt;<i>path</i>&gt;</dt> 
<dd>File containing default values for all options. A relative path is interpreted from current directory. See [FILES] below.</dd> 
<dt><b>-D</b> <b>--loglevel</b>=<i>level</i></dt> 
<dd>Determine the amount of logging information. [level] can be a symbolic syslog level: 'error','warning, 'info', 'notice' or 'debug'. lirc also defines three additional levels 'trace', 'trace1' and 'trace2' which gives even more messages ('trace2' bringing the most). However, in the log these messages are marked as 'debug'. The level can also be an integer in the range 3 (almost no messages) to 10.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display usage summary.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Display version.  </dd>
</dl> <h2>RUNNING AS ROOT</h2>
<p>In many cases mode2 needs to run as root to access devices not available to regular users. On the other hand, running as root creates problems such as log files owned by root, security concerns etc.</p>
<p>In order to cope with this, mode2 by default drops root privileges after opening the input device. This support is based on that root permissions are accquired using <a href="/docs/linux/man/1-sudo/">sudo</a>(1) e. g., using</p>
<pre>        $ sudo mode2 --raw /dev/lirc0
</pre><p>If not using sudo, the same behaviour could be accomplished using the SUDO_USER environment variable e. g.,</p><pre>        # SUDO_USER=$LOGNAME mode2 --raw /dev/lirc0
</pre><p>The --keep-root option will make mode2 to keep root privileges for the complete run.</p> <h2>EXAMPLES</h2>
<p>Invoked with a MODE2 type driver with <b>mode2</b> prints space/mark timings:</p>
<pre>     al@snorken $ ./mode2 --driver default --device /dev/lirc0
     Using driver default on device /dev/lirc0
     Trying device: /dev/lirc0
     Using device: /dev/lirc0
     pulse 2750
     space 800
     pulse 500
     space 350
     pulse 550
     space 350
     pulse 550
     ...</pre>
<pre>Invoked with a LIRCCODE type driver <b>mode2</b> prints decoded values:

     $ ./mode2 --driver atilibusb
     Using driver atilibusb on device /dev/lirc0
     Trying device: /dev/bus/usb/001/007
     Using device: /dev/bus/usb/001/007
     code: 0x14709b0000
     code: 0x14709b0000
     code: 0x14709b0000
     code: 0x14709b0000
     code: 0x14709b0000
     ...</pre>
<pre>Invoked using <b>mode2 --list-devices</b> for the devinput driver with a
single X10 RF usb device plugged in:

    $ ./mode2 --list-devices --driver devinput
    /dev/input/event12 [0bc7:0006] X10 WTI RF receiver vers:  1.10 serial: ?
    /dev/input/by-id/usb-X10_WTI_RF_receiver-event-if00 -&gt; ../event12
    /dev/input/by-path/pci-0000:0b:00.0-usb-0:1:1.0-event -&gt; ../event12</pre>
 <h2>DRIVER LOADING</h2>
<p>Drivers are loaded dynamically. The search path used for this is determined by (falling priority):</p>
<ul> <li>The --plugindir option.</li> <li>The 'plugindir' entry in the [lircd] section of the lirc_options.conf file.</li> <li>The environment variable LIRC_PLUGINDIR.</li> <li>A hardcoded default (/usr/lib/aarch64-linux-gnu/lirc/plugins).  </li>
</ul> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LIRC_LOGLEVEL</b></dt> 
<dd>Used as fallback when there is no --loglevel option present. Syntax is the same as for --loglevel, see OPTIONS.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/lirc/lirc_options.conf</b></dt> 
<dd>The options file holding default values for command line options in the [mode2] section. For some values including debug, plugindir, driver and device mode2 falls back to the [lircd] section if not found in [mode2].</dd>
<dd>The location of this file can be changed using the -O/--options-file command-line option or using the environment variable LIRC_OPTIONS_PATH.  </dd></dl>
<dl> 
<dt><b>~/.cache/mode2.log</b></dt> 
<dd>Debug log. Setting the XDG_CACHE_HOME environment variable relocates this file to $XDG_CACHE_HOME/mode2.log. The amount of logging respects the LIRC_LOGLEVEL environment variable, defaulting to the debug value in lirc_options.conf.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xmode2/">xmode2</a>(1) <br/> <a href="/docs/linux/man/4-lirc/">lirc</a>(4)</p>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>
