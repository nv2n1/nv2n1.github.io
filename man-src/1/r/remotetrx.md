---
title: "remotetrx(1)"
name: "remotetrx"
section: "1"
letter: "r"
url: "/docs/linux/man/1-remotetrx/"
description: "remotetrx – The SvxLink remote transceiver application"
---

<p>remotetrx – The SvxLink remote transceiver application</p> <h2>SYNOPSIS</h2>
<pre><code>remotetrx [--help] [--daemon] [--quiet] [--reset] [--version] [--logfile=log file] [--config=configuration file] [--pidfile=pid file] [--runasuser=user name]</code></pre><h2>DESCRIPTION</h2>
<p><b>remotetrx</b> is the SvxLink remote transceiver application. It is used to connect to a receiver and/or transmitter and then the main SvxLink server can connect to the remote transceiver server via TCP/IP to get audio to/from it.</p>
<p>It is also possible to link via RF instead of via TCP/IP. An example use of the latter would be if the repeater is placed in a remote location where there is no network. Then networked remote receivers can be linked up to the repeater via RF from a link site where network is available.</p>
<p>The setup is pretty straight forward. The setup of a receiver or transmitter is done in the same way as in the SvxLink server so use the <b>svxlink.conf</b>(5) manual page as a reference for that. The remotetrx specific configuration is described in the <b>remotetrx.conf</b>(5) manual page.</p>
<p>On the SvxLink server side you need to configure a networked receiver/transmitter. That is described in the <b>svxlink.conf</b>(5) manual page in the Networked Receiver/Transmitter Section. If using multiple receivers you also want to configure a voter and make proper calibration of the signal level detector on each receiver.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Start the SvxLink remote receiver server as a daemon.</dd> 
<dt><b>--runasuser</b><i>username</i></dt> 
<dd>Start RemoteTrx as the specified user. The switch to the new user will happen after the log and pid files has been opened.</dd> 
<dt><b>--logfile=</b><i>log file</i></dt> 
<dd>Specify a log file to put all output into. Both stdout and stderr will be redirected to the log file.</dd> 
<dt><b>--pidfile=</b><i>pid file</i></dt> 
<dd>Specify a pid file to write the process ID into.</dd> 
<dt><b>--config=</b><i>configuration file</i></dt> 
<dd>Specify which configuration file to use.</dd> 
<dt><b>--reset</b></dt> 
<dd>Do a normal application startup, initializing everything, but exit immediately when the initialization is done.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Don't output any info messages, just warnings and errors.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the application version then exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/remotetrx.conf</i> (or deprecated <i>/etc/remotetrx.conf</i>)</dt> 
<dd>The system wide configuration file. See <b>remotetrx.conf</b>(5) for further details.</dd> 
<dt><i>~/.svxlink/remotetrx.conf</i></dt> 
<dd>Per user configuration file. See <b>remotetrx.conf</b>(5) for further details.</dd> 
<dt><i>/etc/svxlink/remotetrx.d/*</i></dt> 
<dd>Additional configuration files. This directory is setup by the CFG_DIR configuration variable.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>ASYNC_AUDIO_NOTRIGGER</dt> 
<dd>Set this environment variable to 1 if you get an error about <b>ioctl: Broken pipe</b> during remotetrx server startup when using OSS audio.</dd> 
<dt>ASYNC_AUDIO_ALSA_ZEROFILL</dt> 
<dd>Set this environment variable to 0 to stop the Alsa audio code from writing zeros to the audio device when there is no audio to write available. ASYNC_AUDIO_UDP_ZEROFILL Set this environment variable to 1 to enable the UDP audio code to write zeros to the UDP connection when there is no audio to write available.</dd> 
<dt>HOME</dt> 
<dd>Used to find the per user configuration file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink</b>(1), <b>remotetrx.conf</b>(5), <b>svxlink.conf</b>(5), <b>siglevdetcal</b>(1)</p>
