---
title: "pw-reserve(1)"
name: "pw-reserve"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-reserve/"
description: "pw-reserve – The PipeWire device reservation utility"
---

<p>pw-reserve – The PipeWire device reservation utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-reserve [options]</code></pre><h2>DESCRIPTION</h2>
<p>Reserves a device using the DBus org.freedesktop.ReserveDevice1 device reservation scheme [1], waiting until terminated by SIGINT or another signal.</p>

<p>It can also request other applications to release a device. This can be used to make audio servers such as PipeWire, Pulseaudio, JACK, or other applications that respect the device reservation protocol, to ignore a device, or to release a sound device they are already using so that it can be used by other applications.</p>
 <h2>OPTIONS</h2>
<p><b>-r | --release</b></p>
<p>Request any client currently holding the device to release it, and try to reserve it after that. If this option is not given and the device is already in use, <b>pw-reserve</b> will exit with error status.</p>
<p><b>-n NAME | --name=NAME</b></p>
<p>Name of the device to reserve. By convention, this is</p>
<dl> 
<dt>•</dt> 
<dd>Audio<i>N</i>: for ALSA card number <i>N</i></dd>
</dl>
<p><b>pw-reserve</b> can reserve any device name, however PipeWire does not currently support other values than listed above.</p> <p><b>-a NAME | --appname=NAME</b></p>
<p>Application name to use when reserving the device.</p>
<p><b>-p PRIO | --priority=PRIO</b></p>
<p>Priority to use when reserving the device.</p>
<p><b>-m | --monitor</b></p>
<p>Monitor reservations of a given device, instead of reserving it.</p>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>--version</b></p>
<p>Show version information.</p> <h2>EXIT STATUS</h2>
<p>If the device reservation succeeds, <b>pw-reserve</b> does not exit until terminated with a signal. It exits with status 0 if terminated by SIGINT or SIGTERM in this case.</p>

<p>Otherwise, it exits with nonzero exit status.</p>
 <h2>EXAMPLES</h2>
<p><b>pw-reserve</b> -n Audio0</p>

<p>Reserve ALSA card 0, and exit with error if it is already reserved.</p>

<p><b>pw-reserve</b> -n Audio0 -r</p>

<p>Reserve ALSA card 0, requesting any applications that have reserved the device to release it for us.</p>
 <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p>[1] https://git.0pointer.net/reserve.git/tree/reserve.txt - A simple device reservation scheme with DBus</p>
