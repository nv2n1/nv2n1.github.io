---
title: "snd_uaudio(4)"
name: "snd_uaudio"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_uaudio/"
description: "snd_uaudio – USB audio and MIDI device driver"
---

<p><code>snd_uaudio</code> – USB audio and MIDI device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device usb device snd_uaudio</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_uaudio_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_uaudio</code> driver provides support for USB audio class devices and USB MIDI class devices.</p>
<p>A USB audio device consists of a number of components: input terminals (e.g. USB digital input), output terminals (e.g. speakers), and a number of units in between (e.g. volume control).</p>
<p>Refer to the ‘<code>USB Audio Class Specification</code>’ for more information.</p> <h2>SEE ALSO</h2>
<p>sound(4), usb(4)</p>
<p><cite>USB Audio Class Specifications, <a href="http://www.usb.org/developers/docs/devclass_docs/">http://www.usb.org/developers/docs/devclass_docs/</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>snd_uaudio</code> driver first appeared in FreeBSD 4.7.</p> <h2>AUTHORS</h2>
<p>This manual page was adopted from NetBSD 1.6 and modified for FreeBSD by Hiten Pandya &lt;<a href="mailto:hmp@FreeBSD.org">hmp@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The PCM framework in FreeBSD only supports synchronous device detach. That means all mixer and DSP character devices belonging to a given USB audio device must be closed when receiving an error on a DSP read, a DSP write or a DSP IOCTL request. Else the USB audio driver will wait for this to happen, preventing enumeration of new devices on the parenting USB controller.</p>
<p>Some USB audio devices might refuse to work properly unless the sample rate is configured the same for both recording and playback, even if only simplex is used. See the <var>dev.pcm.%d.[play|rec].vchanrate</var> sysctls.</p>
<p>The PCM framework in FreeBSD currently doesn't support the full set of USB audio mixer controls. Some mixer controls are only available as <var>dev.pcm.%d.mixer</var> sysctls.</p>
