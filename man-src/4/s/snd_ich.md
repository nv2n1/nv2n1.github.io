---
title: "snd_ich(4)"
name: "snd_ich"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_ich/"
description: "snd_ich – Intel ICH AC'97 and compatible bridge device driver"
---

<p><code>snd_ich</code> – Intel ICH AC'97 and compatible bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_ich</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_ich_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_ich</code> bridge driver allows the generic audio driver sound(4) to attach to Intel ICH AC'97 and compatible audio devices.</p>
<p>Some later chips, like ICH6/ICH7, depending on wiring can instead implement newer Intel HD Audio specification, which is supported by snd_hda(4) driver.</p> <h2>HARDWARE</h2>
<p>The <code>snd_ich</code> driver supports the following audio devices:</p>

<ul> <li>AMD 768</li> <li>AMD 8111</li> <li>Intel 443MX</li> <li>Intel ICH</li> <li>Intel ICH revision 1</li> <li>Intel ICH2</li> <li>Intel ICH3</li> <li>Intel ICH4</li> <li>Intel ICH5</li> <li>Intel ICH6</li> <li>Intel ICH7</li> <li>NVIDIA nForce</li> <li>NVIDIA nForce2</li> <li>NVIDIA nForce2 400</li> <li>NVIDIA nForce3</li> <li>NVIDIA nForce3 250</li> <li>NVIDIA nForce4</li> <li>SiS 7012</li>
</ul> <h2>SEE ALSO</h2>
<p>snd_hda(4), sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_ich</code> device driver first appeared in FreeBSD 4.2.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Jorge Mario G. Mazo &lt;<a href="mailto:jgutie11@eafit.edu.co">jgutie11@eafit.edu.co</a>&gt;.</p>
