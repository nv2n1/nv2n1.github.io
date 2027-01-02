---
title: "glhexen2(6)"
name: "glhexen2"
section: "6"
letter: "g"
url: "/docs/linux/man/6-glhexen2/"
description: "glhexen2 – Hammer of Thyrion is an Hexen II engine"
---

<dl> 
<dt>hexen2, h2ded, hwcl, hwsv, glhexen2, glhwcl - Hexen II: Hammer of Thyrion</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>hexen2 [options] [+gamecommands]</code></pre><h2>DESCRIPTION</h2>
<p>Hammer of Thyrion is an Hexen II engine</p>
 <h2>OPTIONS</h2>
<p>General Options:</p> <dl> 
<dt><b><b>-portals</b> | <b>-h2mp</b></b></dt> 
<dd>Play Portal of Praevus mission pack</dd> 
<dt><b><b>-game</b> ARG</b></dt> 
<dd>Play this mod</dd> 
<dt><b><b>-basedir</b> ARG</b></dt> 
<dd>Use this directory as base</dd> 
<dt><b><b>-nomouse</b></b></dt> 
<dd>Disable mouse</dd> 
<dt><b><b>-heapsize</b> ARG</b></dt> 
<dd>Kilobytes memory for heap</dd> 
<dt><b><b>-v</b> | <b>--version</b></b></dt> 
<dd>Display version information</dd> 
<dt><b><b>-h</b> | <b>--help</b></b></dt> 
<dd>Show help</dd>
</dl> <p>Video Options:</p> <dl> 
<dt><b><b>-f</b> | <b>-fullscreen</b></b></dt> 
<dd>Run fullscreen</dd> 
<dt><b><b>-w</b> | <b>-window</b></b></dt> 
<dd>Run as a window</dd> 
<dt><b><b>-width</b> ARG</b></dt> 
<dd>Set screen width</dd> 
<dt><b><b>-height</b> ARG</b></dt> 
<dd>Set screen height</dd> 
<dt><b><b>-conwidth</b> ARG</b></dt> 
<dd>Set console width (in pixels)</dd>
</dl> <p>Sound Options:</p> <dl> 
<dt><b><b>-s</b> | <b>-nosound</b></b></dt> 
<dd>Disable sound</dd> 
<dt><b><b>-sndoss</b></b></dt> 
<dd>Use OSS sound</dd> 
<dt><b><b>-sndalsa</b></b></dt> 
<dd>Use ALSA sound (alsa &gt; 1.0.1)</dd> 
<dt><b><b>-sndsdl</b></b></dt> 
<dd>Use SDL sound</dd> 
<dt><b><b>-sndspeed</b> ARG</b></dt> 
<dd>Sound sampling rate</dd> 
<dt><b><b>-sndbits</b> ARG</b></dt> 
<dd>Sound sampling bits</dd> 
<dt><b><b>-alsadev</b> ARG</b></dt> 
<dd>Alsa device name</dd> 
<dt><b><b>-ossdev</b> ARG</b></dt> 
<dd>OSS device name</dd> 
<dt><b><b>-sndmono</b></b></dt> 
<dd>Set mono playback</dd>
</dl> <p>Music Options:</p> <dl> 
<dt><b><b>-nomidi</b></b></dt> 
<dd>Disable midi</dd> 
<dt><b><b>-nocdaudio</b></b></dt> 
<dd>Disable CD playback</dd> 
<dt><b><b>-cddev</b> ARG</b></dt> 
<dd>Use this CD device</dd>
</dl> <p>Network Options:</p> <dl> 
<dt><b><b>-listen</b> [ARG]</b></dt> 
<dd>Enable multiplayer with max N players</dd> 
<dt><b><b>-dedicated</b> [ARG]</b></dt> 
<dd>Enable dedicated server with max N players</dd> 
<dt><b><b>-nolan</b></b></dt> 
<dd>Disable local area network</dd> 
<dt><b><b>-noudp</b></b></dt> 
<dd>Disable udp</dd> 
<dt><b><b>-noifscan</b></b></dt> 
<dd>Disable if scan</dd> 
<dt><b><b>-ip</b> | <b>-bindip</b> ARG</b></dt> 
<dd>Use this IP address</dd> 
<dt><b><b>-localip</b> ARG</b></dt> 
<dd>Use this local IP address</dd> 
<dt><b><b>-port</b> ARG</b></dt> 
<dd>Use this port</dd> 
<dt><b><b>-udpport</b> ARG</b></dt> 
<dd>Use this udp port</dd> 
<dt><b><b>-ipxport</b> ARG</b></dt> 
<dd>Use this ipx port</dd>
</dl> <p>Debugging Options:</p> <dl> 
<dt><b><b>-condebug</b> | <b>-debuglog</b></b></dt> 
<dd>Do extra debug logging</dd> 
<dt><b><b>-developer</b></b></dt> 
<dd>Set developer cvar</dd> 
<dt><b><b>-devlog</b></b></dt> 
<dd>Log some dev events when !developer</dd> 
<dt><b><b>-safemode</b></b></dt> 
<dd>Disable some hardware features</dd>
</dl> <p>Miscellaneous Options:</p> <dl> 
<dt><b><b>-forcemem</b></b></dt> 
<dd>Force memory option</dd> 
<dt><b><b>-surfcachesize</b> ARG</b></dt> 
<dd>Surface cache size</dd> 
<dt><b><b>-protocol</b> ARG</b></dt> 
<dd>Request different game version</dd> 
<dt><b><b>-particles</b> ARG</b></dt> 
<dd>Set number of particles</dd> 
<dt><b><b>-fullsbar</b></b></dt> 
<dd>Enable full status bar (unused)</dd> 
<dt><b><b>-force</b></b></dt> 
<dd>Skip some sanity checks</dd> 
<dt><b><b>-nojoy</b></b></dt> 
<dd>Disable joystick</dd> 
<dt><b><b>-zone</b> ARG</b></dt> 
<dd>Zone memory size  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt> <br/> uhexen2(6), hcc(6), h2patch(6), h2launcher(6)</dt> 
 
<dt> <br/> /usr/share/doc/uhexen2/README.gz</dt> 

</dl> <h2>AUTHORS</h2>
<p>See the copyright file on <i>/usr/share/doc/uhexen2/copyright</i></p>
<p>This manual page was originally written by gustavo panizzo &lt;gfa@zumbi.com.ar&gt; for the Debian project it can be used elsewhere.</p>
