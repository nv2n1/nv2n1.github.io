---

title: "irrecord(1)"
name: "irrecord"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irrecord/"
description: "irrecord – IR-codes recording tool for usage with LIRC"
---

<p><b>irrecord</b> - IR-codes recording tool for usage with LIRC</p> <h2>SYNOPSIS</h2>
<p>irrecord [-f] [-n] [-H driver] [-d device] [file]</p><p>irrecord -a &lt;file&gt;</p><p>irrecord -l</p><p>irrecord --help | --version</p><h2>DESCRIPTION</h2>
<p>This program will record the signals from your remote control and create a config file for lircd. Although a good deal of effort is put in this program it is often not possible to automatically recognize all features of a remote control. See USAGE NOTES below.</p>
<p>If <i>file</i> is not specified it defaults to &quot;irrecord.lircd.conf&quot;</p>
<p>If <i>file</i> already exists and contains a valid config irrecord will use the protocol description found there and will only try to record the buttons.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <b>--analyse</b></dt> 
<dd>Analyse a raw_codes config file, trying to convert it to a regular configuration.</dd> 
<dt><b>-u</b> <b>--update</b></dt> 
<dd>Add new buttons to an existing config file. No protocol information is updated.</dd> 
<dt><b>-f</b> <b>--force</b></dt> 
<dd>Force raw mode. Use this if recording fails otherwise. This creates a raw codes configuration file which can be used as-is or converted using the -a option.</dd> 
<dt><b>-n</b> <b>--disable-namespace</b></dt> 
<dd>Disable namespace checks.</dd> 
<dt><b>-l</b> <b>--list-namespace</b></dt> 
<dd>List valid button names.</dd> 
<dt><b>-H</b> <b>--driver</b>=<i>driver</i></dt> 
<dd>Use given driver. -H help lists available drivers.</dd> 
<dt><b>-d</b> <b>--device</b>=<i>device</i></dt> 
<dd>Read from given device. Use <b><a href="/docs/linux/man/1-mode2/">mode2</a>(1) --list-devices</b> to list available devices for a driver.</dd> 
<dt><b>-U</b> <b>--plugindir</b>=<i>directory</i></dt> 
<dd>Load drivers from directory. See DRIVER LOADING.</dd> 
<dt><b>-k</b> <b>--keep-root</b></dt> 
<dd>Don't drop root privileges after opening device. See RUNNING AS ROOT.</dd> 
<dt><b>-A, --driver-options</b> <i>key:value[|key:value...]</i></dt> 
<dd>Set one or more options for the driver. The argument is a list of key:value pairs delimited by '|'. The key can not contain spaces, but such are allowed in the value part. Certain characters including '#' and ';' are used as comment markers in the config file and are not allowed anywhere.</dd> 
<dt><b>-D</b> <b>--loglevel</b>=<i>level</i></dt> 
<dd>Determine the amount of logging information. [level] can be a symbolic syslog level: 'error','warning, 'info', 'notice' or 'debug'. lirc also defines three additional levels 'trace', 'trace1' and 'trace2' which gives even more messages ('trace2' bringing the most). However, in the log these messages are marked as 'debug'. The level can also be an integer in the range 3 (almost no messages) to 10.</dd> 
<dt><b>-O, </b><b>--options-file</b> &lt;<i>path</i>&gt;</dt> 
<dd>File containing default values for all options. A relative path is interpreted from current directory. See [FILES] below.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display this message.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Display version.  </dd>
</dl> <h2>USAGE NOTES</h2>
<p>The primary options are --driver and usually also --device (some drivers does not need --device). These could be verified using <a href="/docs/linux/man/1-mode2/">mode2</a>(1) if irrecord runs into trouble.</p>
<p>When driver and device is known it saves some work to update lirc_options.conf with the new values. irrecord uses the [lircd] section as a fallback, so with a proper lirc_options.conf irrecord could be run without command line options.</p>
<p>Using an existing file as a template can sometimes be required for <i>irrecord</i> to work. If using one of the generic templates it can also provide better timing. See PROTOCOL PARAMETERS AND TEMPLATES.</p>
<p>If the program fails to recognize the protocol of the remote control you could use the --force option to at least create a config file in raw mode.</p>
 <h2>REPEAT MASKS</h2>
<p>After recording some buttons with irrecord, you should check the repeat masks. These are needed in order to handle repeated button presses, which are very common</p>
<p>Using the config file, start lircd and irw. Keeping a button pressed down, you should see something like:&lt;</p>
<pre>        0000000000f40bf0 00 KEY_1 ANIMAX
        0000000000f40bf0 01 KEY_1 ANIMAX
        0000000000f40bf0 02 KEY_1 ANIMAX
        0000000000f40bf0 03 KEY_1 ANIMAX
        0000000000f40bf0 04 KEY_1 ANIMAX
        0000000000f40bf0 05 KEY_1 ANIMAX</pre>
<p>Note how the second field gets incremented. This must work for correct operation.</p>
 <h2>PROTOCOL PARAMETERS AND TEMPLATES.</h2>
<p>irrecord actually works in two phases. In the first, it tries to identify the protocol used by the remote. Although this often works quite well, there are advantages using an existing file as a template.</p>
<p>One reason to use a template is when irrecord fails to recognize the protocol in the beginning. In such cases, try to find an existing configuration from the same vendor using something like:</p>

<pre>        $ irdb-get find motorola
          # lots of remotes listed...
        $ irdb-get download motorola/VIP_1200.lircd.conf  # Pick any
        $ cp VIP_1200.lircd.conf my_remote.lircd.conf
        $ irrecord my_remote.lircd.conf</pre>
<p>Invoking irrecord this way re-uses the existing protocol which usually works (vendors seldom changes protocol parameters).</p>
<p>Another reason to use an existing file is to get more exact timing, important when planning to also transmit (blast). In such cases, using a generic template found using <i>irdb-get find generic</i> has advantages since the timing values here are hand-crafted from specifications. To use these, you need to know which protocol your remote uses, though.</p>
<p>If decoding of IR commands does not work reliably you can try to modify the eps and aeps values in the lircd config file to adjust the tolerance of signal lengths. aeps is an absolute value while eps is a relative value expressed in percent. See <a href="/docs/linux/man/5-lircd-conf/">lircd.conf</a>(5)</p>
 <h2>TROUBLESHOOTING</h2> <h3>Multiple-personalities remotes</h3>
<p>Some remotes actually emulates two or more remotes. <i>irrecord</i> runs into trouble if buttons from different logical remotes are mixed in the same run, in particular in the initial protocol identification. For such devices, irrecord must be invoked once for every logical device using only buttons from this device during the run.</p>
 <h3>Un-printable garbage when using default driver</h3>
<p>If there is various non-printable garbage on the screen when running irrecord when using the default driver the rc protocol needs to be set. With a single device the protocol can be set and inspected using</p>

<pre>        sudo sh -c &quot;echo 'lirc' &gt; /sys/class/rc/rc0/protocol&quot;
        cat /sys/class/rc/rc0/protocol</pre>
 <h3>Physical disturbances</h3>
<p>As for physical disturbances, the primary source is fluorescent light. You should not have any such light around when using irrecord. It's also important to have a suitable distance between the remote and the capture device, which often is smaller than in typical, normal usage. However, making the distance too small might cause other problems. At a first try use a foot or two.</p>
 <h2>DRIVER LOAD PATH</h2>
<p>Drivers are loaded dynamically. This is done from a traditional *ux ´:´-separated path where each component in the path is searched (leading part first, trailing last).</p>
<p>The path used for this is determined by (falling priority):</p>
<ul> <li>The --plugindir option.</li> <li>The 'plugindir' entry in the [lircd] section of the lirc_options.conf file.</li> <li>The environment variable LIRC_PLUGINDIR.</li> <li>A hardcoded default (/usr/lib/aarch64-linux-gnu/lirc/plugins).  </li>
</ul> <h2>RUNNING AS ROOT</h2>
<p>In many cases irrecord needs to run as root to access devices not available to regular users. On the other hand, running as root creates problems such as log files owned by root, security concerns etc.</p>
<p>In order to cope with this, irrecord by default drops root privileges after opening the input device. This support is based on that root permissions are accquired using <a href="/docs/linux/man/1-sudo/">sudo</a>(1) e. g., using</p>
<pre>        $ sudo irrecord --device /dev/lirc0 --driver default
</pre><p>If not using sudo, the same behaviour could be accomplished using the SUDO_USER environment variable e. g.,</p><pre>        # SUDO_USER=$LOGNAME irrecord --device /dev/lirc0 --driver default
</pre><p>The --keep-root option will make irrecord to keep root privileges for the complete run.</p>

 <h2>FILES</h2>
<dl> 
<dt><b>/etc/lirc/lirc_options.conf</b></dt> 
<dd>The options file holding default values for command line options in the [irrecord] section. For some values including debug, plugindir, driver and device irrecord falls back to the [lircd] section if not found in [irrecord].</dd>
</dl>
<dl> 
<dt>-</dt> 
<dd>The location of this file can be changed using the -O/--options-file command-line option or using the environment variable LIRC_OPTIONS_PATH.  </dd>
</dl>
<dl> 
<dt><b>~/.cache/irrecord.log</b></dt> 
<dd>Debug output. Setting the XDG_CACHE_HOME environment variable relocates this file to $XDG_CACHE_HOME/irrecord.log  </dd>
</dl> <h2>SEE ALSO</h2>
<p>https://sourceforge.net/p/lirc-remotes/wiki <br/> irdb-get(1) <br/> <a href="/docs/linux/man/1-mode2/">mode2</a>(1) <br/> <a href="/docs/linux/man/5-lircd-conf/">lircd.conf</a>(5)</p>
