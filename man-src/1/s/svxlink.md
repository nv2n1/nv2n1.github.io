---
title: "svxlink(1)"
name: "svxlink"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svxlink/"
description: "svxlink – A general purpose voice services system for ham radio use"
---

<p>svxlink – A general purpose voice services system for ham radio use</p> <h2>SYNOPSIS</h2>
<pre><code>svxlink [--help] [--daemon] [--quiet] [--reset] [--version] [--logfile=log file] [--config=configuration file] [--pidfile=pid file] [--runasuser=user name]</code></pre><h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. The SvxLink project contains multiple applications and this man-page describe the SvxLink server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Start the SvxLink server as a daemon.</dd> 
<dt><b>--runasuser=</b><i>username</i></dt> 
<dd>Start the SvxLink server as the specified user. The switch to the new user will happen after the log and pid files has been opened.</dd> 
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
</dl> <h2>REFLECTOR SERVER CONNECTION</h2>
<p>The SvxReflector server is an application that provide a hub for multiple SvxLink nodes to connect to for performing audio streaming between the nodes.</p>
<p>The SvxReflector system features separation of audio streams in talkgroups so that multiple QSOs can be routed through the reflector server without interfering with each other.</p>
<p>Authentication to the reflector server is done using X.509 certificates. It is a complex technology but most details are hidden for a SvxLink node sysop. However, the node sysop need to know a few things for smooth operations of the node.</p>
<p>When a SvxLink node connect to the reflector server for the first time, it will request a signed certificate. Signing a certificate is a manual process on the SvxReflector side so it may take a while for the reflector sysop to perform the signing. The node will not be able to connect to the reflector until the certificate has been signed but it will retry continuously. When the reflector sysop has signed the certificate it will be sent to the node when it connects the next time. After that the node is granted access to the reflector.</p>
<p>A certificate has a limited lifetime. In SvxLink that is fixed to three months. When there is one third left of the lifetime a new certificate will be signed automatically by the reflector server. No manual interaction is needed by the node sysop nor the reflector sysop. However, if the certificate pass its end of life a new manual signing process is needed.</p>
<p>During the certificate creation process there are a number of important files generated. Ensure that you back up these files. For example, you will at least need to restore the key-file after reinstalling the node OS. See FILES below for more information about these files.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file. See <b>svxlink.conf</b>(5) for further details.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file. See <b>svxlink.conf</b>(5) for further details.</dd> 
<dt><i>/etc/svxlink/svxlink.d/*</i></dt> 
<dd>Additional configuration files. Typically one configuration file per module.</dd> 
<dt><i>/var/lib/svxlink/pki/MYCALL.key</i></dt> 
<dd>Key file used for authenticating to a SvxReflector server. Make sure that you don't loose this file since you then will not be able to log in to the reflector server. This file must also be kept secret since anyone possessing it can log in to the reflector server in the name of the key owner.</dd> 
<dt><i>/var/lib/svxlink/pki/MYCALL.csr</i></dt> 
<dd>File containing the certificate signing request for the SvxReflector authentication certificate. This file is auto generated if missing and updated if SvxLink certificate configuration has changed. It can be used to sign a certificate &quot;out-of-band&quot; if the reflector server owner has such a procedure. Otherwise it's just used internally by SvxLink.</dd> 
<dt><i>/var/lib/svxlink/pki/MYCALL.crt</i></dt> 
<dd>File containing the certificate used to authenticate to the SvxReflector server. It's good to back this file up as well but if it's lost, the reflector server _may_ be able to send it to the SvxLink node upon connect.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>ASYNC_AUDIO_NOTRIGGER</dt> 
<dd>Set this environment variable to 1 if you get an error about <b>ioctl: Broken pipe</b> during startup of the SvxLink server when using OSS audio.</dd> 
<dt>ASYNC_AUDIO_ALSA_ZEROFILL</dt> 
<dd>Set this environment variable to 0 to stop the Alsa audio code from writing zeros to the audio device when there is no audio to write available. ASYNC_AUDIO_UDP_ZEROFILL Set this environment variable to 1 to enable the UDP audio code to write zeros to the UDP connection when there is no audio to write available.</dd> 
<dt>HOME</dt> 
<dd>Used to find the per user configuration file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5), <b>remotetrx</b>(1)</p>
