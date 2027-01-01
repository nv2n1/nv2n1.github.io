---
title: "snd_sb16(4)"
name: "snd_sb16"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_sb16/"
description: "snd_sbc, snd_sb16, snd_sb8 – Creative Sound Blaster ISA and compatible bridge device driver"
---

<p><code>snd_sbc</code>, <code>snd_sb16</code>, <code>snd_sb8</code> – Creative Sound Blaster ISA and compatible bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_sbc device snd_sb16 device snd_sb8</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_sbc_load="YES"
snd_sb16_load="YES"
snd_sb8_load="YES"</code></pre><p>Non-PnP cards require the following lines in device.hints(5):</p><pre><code>hint.sbc.0.at="isa"
hint.sbc.0.port="0x220"
hint.sbc.0.irq="5"
hint.sbc.0.drq="1"
hint.sbc.0.flags="0x15"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_sbc</code> bridge driver allows the generic audio driver sound(4) to attach to Creative Sound Blaster ISA (mostly SB16 or SB8, known as SoundBlaster Pro) compatible audio cards.</p>
<p>The value of flags specifies the secondary DMA channel. If the secondary DMA channel is C, set the flags to (C | 0x10). For a sound card without the secondary DMA channel, the flags should be set to zero.</p> <h2>HARDWARE</h2>
<p>The <code>snd_sbc</code> driver supports the following sound cards:</p>

<ul> <li>Avance Asound 110</li> <li>Avance Logic ALS100+</li> <li>Avance Logic ALS120</li> <li>Creative SB16</li> <li>Creative SB32</li> <li>Creative AWE64</li> <li>Creative AWE64 Gold</li> <li>Creative ViBRA16C</li> <li>Creative ViBRA16X</li> <li>ESS ES1681</li> <li>ESS ES1688</li> <li>ESS ES1868</li> <li>ESS ES1869</li> <li>ESS ES1878</li> <li>ESS ES1879</li> <li>ESS ES1888</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>sb_dspwr(XX) timed out.</dt> 
<dd>A command to the DSP has timed out. Check the I/O port configuration.</dd> 
<dt>bad irq XX (5/7/9/10 valid)</dt> 
<dd>The IRQ given to the driver is not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_sbc</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Seigo Tanimura &lt;<a href="mailto:tanimura@r.dl.itc.u-tokyo.ac.jp">tanimura@r.dl.itc.u-tokyo.ac.jp</a>&gt;</p>
