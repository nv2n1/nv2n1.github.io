---

title: "xmode2(1)"
name: "xmode2"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmode2/"
description: "xmode2 – Show the pulse/space length of infrared signals"
---

<p>xmode2 – Show the pulse/space length of infrared signals</p> <h2>SYNOPSIS</h2>
<pre><code>xmode2 [options]</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of <b>xmode2</b> is to check operation of your home-brew LIRC receiver hardware and to see the IR waveform of the remote controller without an expensive oscilloscope. Very useful for debugging. Of course this program won't work with hardware that decodes the signals itself like e.g. TV cards or the Irman i. e., it only works with LIRC_MODE_MODE2 type drivers.</p>
<p><b>xmode2</b> prints a simple graphics display of the pulse/space lengths. It accepts a few commands including time base changes; see the xmode2 -h output.</p>
<p><a href="/docs/linux/man/1-lirc-lsplugins/">lirc-lsplugins</a>(1) allows checking if a driver is a LIRC_MODE2 type one.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>display usage summary</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>display version</dd> 
<dt><b>-d</b> <b>--device</b>=<i>device</i></dt> 
<dd>read from given device</dd> 
<dt><b>-H</b> <b>--driver</b>=<i>driver</i></dt> 
<dd>use given driver</dd> 
<dt><b>-m</b> <b>--mode</b></dt> 
<dd>enable alternative display mode</dd> 
<dt><b>-r</b> <b>--raw</b></dt> 
<dd>access device directly  </dd>
</dl> <h2>RUNNING AS ROOT</h2>
<p>In many cases xmode2 needs to run as root to access devices not available to regular users. On the other hand, running as root creates problems such as log files owned by root, security concerns etc.</p>
<p>In order to cope with this, xmode2 by default drops root privileges after opening the input device. This support is based on that root permissions are acquired using <a href="/docs/linux/man/1-sudo/">sudo</a>(1) e. g., using</p>
<pre>        $ sudo xmode2 --driver default --device /dev/lirc0
</pre><p>If not using sudo, the same behaviour could be accomplished using the SUDO_USER environment variable e. g.,</p><pre>        # SUDO_USER=$LOGNAME xmode2 --raw /dev/lirc0
</pre><p>The --keep-root option will make xmode2 keep it's root privileges for the complete run.</p>
 <h2>DRIVER LOADING</h2>
<p>Drivers are loaded dynamically. The search path used for this is determined by (falling priority):</p>
<ul> <li>The --plugindir option.</li> <li>The 'plugindir' entry in the [lircd] section of the lirc_options.conf file.</li> <li>The environment variable LIRC_PLUGINDIR.</li> <li>A hardcoded default (usually /usr/lib[64]/lirc/plugins).  </li>
</ul> <h2>FILES</h2>
<dl> 
<dt><b>~/.cache/xmode2.log</b></dt> 
<dd>Debug output. Setting the XDG_CACHE_HOME environment variable relocates this file to $XDG_CACHE_HOME/mode2.log  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mode2/">mode2</a>(1) <br/> <a href="/docs/linux/man/1-lirc-lsplugins/">lirc-lsplugins</a>(1)</p>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>
