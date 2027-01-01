---
title: "snd_emu10kx(4)"
name: "snd_emu10kx"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_emu10kx/"
description: "snd_emu10kx – Creative SoundBlaster Live! and Audigy sound cards device driver"
---

<p><code>snd_emu10kx</code> – Creative SoundBlaster Live! and Audigy sound cards device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_emu10kx</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_emu10kx_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_emu10kx</code> bridge driver allows the generic audio driver sound(4) to attach to Creative sound cards based on the EMU10K1, CA0100, CA0101, CA0102 and CA0108 DSPs.</p>
<p>The <code>snd_emu10kx</code> sound cards have a PCM part, which is accessible through one to five pcm(4) devices (see MULTICHANNEL PLAYBACK for details), and MPU401-compatible MIDI I/O controller, which is accessible through the midi device. Wave table synthesizer support is not available.</p> <h2>HARDWARE</h2>
<p>The <code>snd_emu10kx</code> driver supports the following sound cards:</p>

<ul> <li>Creative Sound Blaster Live! (EMU10K1 Chipset). Both PCM and MIDI interfaces are available.</li> <li>Creative Sound Blaster Audigy (CA0100 and CA0101 Chipset). PCM and two MIDI interfaces available.</li> <li>Creative Sound Blaster Audigy 2 and Creative Sound Blaster Audigy 4 (CA0102 Chipset). PCM support is limited to 48kHz/16 bit stereo (192kHz/24 bit part of this chipset is not supported).</li> <li>Creative Sound Blaster Audigy 2 Value (CA0108 Chipset). PCM support is limited to 48kHz/16 bit stereo (192kHz/24 bit part of this chipset is not supported). There is no MIDI support for this card.</li>
</ul>
<p>The <code>snd_emu10kx</code> driver does <i>not</i> support the following sound cards (although they have names similar to some supported ones):</p>

<ul> <li>Creative Sound Blaster Live! 24-Bit, identified by FreeBSD as &quot;<code>emu10k1x Soundblaster Live! 5.1</code>&quot;.</li> <li>Creative Sound Blaster Audigy LS / ES, identified by FreeBSD as &quot;<code>CA0106-DAT Audigy LS</code>&quot;.</li> <li>All other Creative sound cards with -DAT chipsets.</li> <li>All Creative X-Fi series sound cards.</li>
</ul> <h2>MULTICHANNEL PLAYBACK</h2>
<p>By default the <code>snd_emu10kx</code> driver is loaded with multichannel playback capabilities enabled. If you do not set the <code>hint.emu10kx.0.multichannel_disabled</code> option in your <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) configuration file you will get up to five DSP devices, one for each sound card output. You can use additional software (like <i>audio/pulseaudio</i> from <i>The Ports Collection</i>) to do sound stream demultiplexing. Only “FRONT” output can play and record sound from external sources (like line or S/PDIF inputs).</p> <h2>MULTICHANNEL RECORDING</h2>
<p>By default multichannel recording capabilities are not enabled when you load the <code>snd_emu10kx</code> driver. If you enable the <code>hint.emu10kx.0.multichannel_recording</code> option in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) you will get one more DSP device that is rate-locked to 48kHz/16bit/mono. This is actually 48kHz/16bit/32 channels on SB Live! cards and 48kHz/16bit/64channels on Audigy cards, but the current implementation of the sound subsystem does not support such an amount of PCM channels. This device can not be opened for read, thus confusing many applications.</p>
<p>Within a multichannel stream, the first half (0-15 or 0-31) is a copy of all DSP outputs, the second half (15-30 or 32-63) is a copy of some DSP inputs. On Live! cards the last substream (31) is used as a sync stream and is always set to 0xc0de. Audigy cards do not need such sync data, because a stream always starts with substream 0.</p> <h3>SB Live! substream map (in byte offsets, each substream is 2 bytes LE)</h3>
<dl> 
<dt><code>Offset</code></dt> 
<dd>Substream</dd> 
<dt>+0x00..+0x1E</dt> 
<dd>PCM streams 0..15</dd> 
<dt>+0x20, +0x22</dt> 
<dd>Empty</dd> 
<dt>+0x24..+0x2A</dt> 
<dd>PCM inputs: front left, front right, rear left, rear right, center, sub</dd> 
<dt>+0x2C..+0x3C</dt> 
<dd>DSP inputs 0..8:</dd> 
<dt>+0x3E</dt> 
<dd>sync substream (0xc0de)</dd>
</dl> <h3>Audigy substream map (in byte offsets, each substream is 2 bytes LE)</h3>
<dl> 
<dt><code>Offset</code></dt> 
<dd>Substream</dd> 
<dt>+0x00..+0x3E</dt> 
<dd>PCM streams 0..31</dd> 
<dt>+0x40..+0x5E</dt> 
<dd>PCM inputs: front LR, rear LR, center, sub, ...</dd> 
<dt>+0x60..+0x7E</dt> 
<dd>DSP inputs 0..16</dd>
</dl> <h2>OSS MIXER CONTROLS</h2>
<p>These are the controls available through the standard OSS programming interface. You can use mixer(8) to change them.</p>
<p>On EMU10K1-based cards the OSS mixer directly controls the AC97 codec. On newer cards the OSS mixer controls some parameters of the AC97 codec and some DSP-based mixer controls.</p>
<dl> 
<dt>&quot;vol&quot;</dt> 
<dd>mixer control for the overall sound volume.</dd> 
<dt>&quot;pcm&quot;</dt> 
<dd>mixer control for the PCM playback volume. It controls only front output volume in multichannel mode and all output volume in single channel mode.</dd> 
<dt>&quot;rec&quot;</dt> 
<dd>mixer control acts very differently on EMU10K1 and other cards. On EMU10K1 cards it controls the AC97 codec recording level. On non-EMU10K1 cards it controls the amount of AC97 “stereo mix” <br/> entering the DSP. AC97 recording level and AC97 recording source are fixed on CA0100, CA0101, CA0102 and CA0108 cards. The AC97 recording levels are always set to maximum and recording source is always “<code>stereo mix</code>”.</dd> 
<dt>&quot;dig1&quot;</dt> 
<dd>is a CD S/PDIF (on-card) volume control</dd> 
<dt>&quot;dig2&quot;</dt> 
<dd>is an AudigyDrive S/PDIF (Audigy series) or TOSLink (SB Live! series) volume control</dd> 
<dt>&quot;dig3&quot;</dt> 
<dd>is an on-card S/PDIF volume control</dd> 
<dt>&quot;line2&quot;</dt> 
<dd>is AudigyDrive &quot;Line In 2&quot; volume control</dd> 
<dt>&quot;line3&quot;</dt> 
<dd>is AudigyDrive &quot;AUX In 2&quot; volume control</dd>
</dl>
<p>Other OSS mixer controls control the inputs of the AC97 codec.</p> <h2>PRIVATE DEVICE CONTROLS</h2>
<p>You can control some of EMU10Kx's operation and configuration parameters through <var>dev.emu10kx.</var>⟨<var>X</var>⟩ sysctls. These <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) values are temporary and should not be relied upon.</p> <h2>DRIVER CONFIGURATION</h2>
<p>Loader tunables are used to set driver configuration. Tunables can be set at the loader(8) prompt before booting the kernel or they can be stored in /boot/loader.conf. These tunables cannot be changed from a machine <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) entry after boot, but you can change them using kenv(1) before loading the <code>snd_emu10kx</code> driver.</p>
<dl> 
<dt><var>hint.emu10kx.</var>⟨<var>X</var>⟩<var>.disabled</var></dt> 
<dd>Disables loading a driver instance.</dd> 
<dt><var>hint.emu10kx.</var>⟨<var>X</var>⟩<var>.multichannel_disabled</var></dt> 
<dd>Disables multichannel playback support, when one card is represented as several PCM devices.</dd> 
<dt><var>hint.emu10kx.</var>⟨<var>X</var>⟩<var>.multichannel_recording</var></dt> 
<dd>Enables experimental multichannel recording support.</dd> 
<dt><var>hint.emu10kx.</var>⟨<var>X</var>⟩<var>.debug</var></dt> 
<dd>Set debug output level. <dl> 
<dt>0</dt> 
<dd>No additional debug options enabled</dd> 
<dt>1</dt> 
<dd>Enables all DSP outputs to be connected, even those that are known to be unused on a particular card.</dd> 
<dt>2</dt> 
<dd>Additional debug messages about in-driver events will be printed.</dd> 
<dt>2</dt> 
<dd>Additional debug messages will be printed when memory allocation fails.</dd> </dl> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/emu10kx?</dt> 
<dd><code>snd_emu10kx</code> management interface</dd>
</dl> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_emu10kx</code> device driver first appeared in FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The PCM part of the driver is based on the snd_emu10k1(4) SB Live! driver by Cameron Grant &lt;<a href="mailto:cg@FreeBSD.org">cg@FreeBSD.org</a>&gt;. The MIDI interface is based on the snd_emu10k1(4) MIDI interface code by Mathew Kanner &lt;<a href="mailto:matk@FreeBSD.org">matk@FreeBSD.org</a>&gt;. The <code>snd_emu10kx</code> device driver and this manual page were written by Yuriy Tsibizov.</p> <h2>BUGS</h2>
<p>The driver does not detect lost S/PDIF signals and produces noise when S/PDIF is not connected and S/PDIF volume is not zero.</p>
<p>The PCM driver cannot detect the presence of Live!Drive or AudigyDrive breakout boxes and tries to use them (and list their connectors in the mixer).</p>
<p>The MIDI driver cannot detect the presence of Live!Drive or AudigyDrive breakout boxes and tries to enable the IR receiver on them anyway.</p>
