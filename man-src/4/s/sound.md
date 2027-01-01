---
title: "sound(4)"
name: "sound"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sound/"
description: "sound, pcm, snd – FreeBSD PCM audio device infrastructure"
---

<p><code>sound</code>, <code>pcm</code>, <code>snd</code> – FreeBSD PCM audio device infrastructure</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device sound</p><h2>DESCRIPTION</h2>
<p>The <code>sound</code> driver is the main component of the FreeBSD sound system. It works in conjunction with a bridge device driver on supported devices and provides PCM audio record and playback once it attaches. Each bridge device driver supports a specific set of audio chipsets and needs to be enabled together with the <code>sound</code> driver. PCI and ISA PnP audio devices identify themselves so users are usually not required to add anything to /boot/device.hints.</p>
<p>Some of the main features of the <code>sound</code> driver are: multichannel audio, per-application volume control, dynamic mixing through virtual sound channels, true full duplex operation, bit perfect audio, rate conversion and low latency modes.</p>
<p>The <code>sound</code> driver is enabled by default, along with several bridge device drivers. Those not enabled by default can be loaded during runtime with kldload(8) or during boot via <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5). The following bridge device drivers are available:</p>

<ul> <li>snd_ad1816(4)</li> <li>snd_ai2s(4) (enabled by default on powerpc)</li> <li>snd_als4000(4)</li> <li>snd_atiixp(4)</li> <li>snd_audiocs(4) (enabled by default on sparc64)</li> <li>snd_cmi(4) (enabled by default on amd64, i386)</li> <li>snd_cs4281(4)</li> <li>snd_csa(4) (enabled by default on amd64, i386)</li> <li>snd_davbus(4) (enabled by default on powerpc)</li> <li>snd_ds1(4)</li> <li>snd_emu10k1(4)</li> <li>snd_emu10kx(4) (enabled by default on amd64, i386)</li> <li>snd_envy24(4)</li> <li>snd_envy24ht(4)</li> <li>snd_es137x(4) (enabled by default on amd64, i386, sparc64)</li> <li>snd_ess(4)</li> <li>snd_fm801(4)</li> <li>snd_gusc(4)</li> <li>snd_hda(4) (enabled by default on amd64, i386)</li> <li>snd_hdspe(4)</li> <li>snd_ich(4) (enabled by default on amd64, i386)</li> <li>snd_maestro(4)</li> <li>snd_maestro3(4)</li> <li>snd_mss(4)</li> <li>snd_neomagic(4)</li> <li>snd_sb16</li> <li>snd_sb8</li> <li>snd_sbc(4)</li> <li>snd_solo(4)</li> <li>snd_spicds(4)</li> <li>snd_t4dwave(4) (enabled by default on sparc64)</li> <li>snd_uaudio(4) (enabled by default on amd64, i386, powerpc, sparc64)</li> <li>snd_via8233(4) (enabled by default on amd64, i386)</li> <li>snd_via82c686(4)</li> <li>snd_vibes(4)</li>
</ul>
<p>Refer to the manual page for each bridge device driver for driver specific settings and information.</p> <h3>Legacy Hardware</h3>
<p>For old legacy ISA cards, the driver looks for MSS cards at addresses <code>0x530</code> and <code>0x604</code>. These values can be overridden in /boot/device.hints. Non-PnP sound cards require the following lines in device.hints(5):</p> <pre>hint.pcm.0.at=&quot;isa&quot;
hint.pcm.0.irq=&quot;5&quot;
hint.pcm.0.drq=&quot;1&quot;
hint.pcm.0.flags=&quot;0x0&quot;</pre> <p>Apart from the usual parameters, the flags field is used to specify the secondary DMA channel (generally used for capture in full duplex cards). Flags are set to 0 for cards not using a secondary DMA channel, or to 0x10 + C to specify channel C.</p> <h3>Boot Variables</h3>
<p>In general, the module snd_foo corresponds to <code>device snd_foo</code> and can be loaded by the boot loader(8) via <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) or from the command line using the kldload(8) utility. Options which can be specified in /boot/loader.conf include:</p> <dl> 
<dt><var>snd_driver_load</var></dt> 
<dd>(“<code>NO</code>”) If set to “<code>YES</code>”, this option loads all available drivers.</dd> 
<dt><var>snd_hda_load</var></dt> 
<dd>(“<code>NO</code>”) If set to “<code>YES</code>”, only the Intel High Definition Audio bridge device driver and dependent modules will be loaded.</dd> 
<dt><var>snd_foo_load</var></dt> 
<dd>(“<code>NO</code>”) If set to “<code>YES</code>”, load driver for card/chipset foo.</dd>
</dl> <p>To define default values for the different mixer channels, set the channel to the preferred value using hints, e.g.: <var>hint.pcm.0.line</var>=&quot;<code>0</code>&quot;. This will mute the input channel per default.</p> <h3>Multichannel Audio</h3>
<p>Multichannel audio, popularly referred to as “surround sound” is supported and enabled by default. The FreeBSD multichannel matrix processor supports up to 18 interleaved channels, but the limit is currently set to 8 channels (as commonly used for 7.1 surround sound). The internal matrix mapping can handle reduction, expansion or re-routing of channels. This provides a base interface for related multichannel <code>ioctl</code>() support. Multichannel audio works both with and without VCHANs.</p>
<p>Most bridge device drivers are still missing multichannel matrixing support, but in most cases this should be trivial to implement. Use the <var>dev.pcm.%d.[play|rec].vchanformat</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) to adjust the number of channels used. The current multichannel interleaved structure and arrangement was implemented by inspecting various popular UNIX applications. There were no single standard, so much care has been taken to try to satisfy each possible scenario, despite the fact that each application has its own conflicting standard.</p> <h3>EQ</h3>
<p>The Parametric Software Equalizer (EQ) enables the use of “tone” controls (bass and treble). Commonly used for ear-candy or frequency compensation due to the vast difference in hardware quality. EQ is disabled by default, but can be enabled with the <var>hint.pcm.%d.eq</var> tunable.</p> <h3>VCHANs</h3>
<p>Each device can optionally support more playback and recording channels than physical hardware provides by using “virtual channels” or VCHANs. VCHAN options can be configured via the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface but can only be manipulated while the device is inactive.</p> <h3>VPC</h3>
<p>FreeBSD supports independent and individual volume controls for each active application, without touching the master <code>sound</code> volume. This is sometimes referred to as Volume Per Channel (VPC). The VPC feature is enabled by default.</p> <h3>Loader Tunables</h3>
<p>The following loader tunables are used to set driver configuration at the loader(8) prompt before booting the kernel, or they can be stored in /boot/loader.conf in order to automatically set them before booting the kernel. It is also possible to use kenv(1) to change these tunables before loading the <code>sound</code> driver. The following tunables can not be changed during runtime using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p>
<dl> 
<dt><var>hint.pcm.%d.eq</var></dt> 
<dd>Set to 1 or 0 to explicitly enable (1) or disable (0) the equalizer. Requires a driver reload if changed. Enabling this will make bass and treble controls appear in mixer applications. This tunable is undefined by default. Equalizing is disabled by default.</dd> 
<dt><var>hint.pcm.%d.vpc</var></dt> 
<dd>Set to 1 or 0 to explicitly enable (1) or disable (0) the VPC feature. This tunable is undefined by default. VPC is however enabled by default.</dd>
</dl> <h3>Runtime Configuration</h3>
<p>There are a number of <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables available which can be modified during runtime. These values can also be stored in /etc/sysctl.conf in order to automatically set them during the boot process. <var>hw.snd.*</var> are global settings and <var>dev.pcm.*</var> are device specific.</p>
<dl> 
<dt><var>hw.snd.compat_linux_mmap</var></dt> 
<dd>Linux <a href="/docs/linux/man/2-mmap/">mmap</a>(2) compatibility. The following values are supported (default is 0): <dl> 
<dt>-1</dt> 
<dd>Force disabling/denying PROT_EXEC <a href="/docs/linux/man/2-mmap/">mmap</a>(2) requests.</dd> 
<dt>0</dt> 
<dd>Auto detect proc/ABI type, allow <a href="/docs/linux/man/2-mmap/">mmap</a>(2) for Linux applications, and deny for everything else.</dd> 
<dt>1</dt> 
<dd>Always allow PROT_EXEC page mappings.</dd> </dl> </dd> 
<dt><var>hw.snd.default_auto</var></dt> 
<dd>Automatically assign the default sound unit. The following values are supported (default is 1): <dl> 
<dt>0</dt> 
<dd>Do not assign the default sound unit automatically.</dd> 
<dt>1</dt> 
<dd>Use the best available sound device based on playing and recording capabilities of the device.</dd> 
<dt>2</dt> 
<dd>Use the most recently attached device.</dd> </dl> </dd> 
<dt><var>hw.snd.default_unit</var></dt> 
<dd>Default sound card for systems with multiple sound cards. When using devfs(5), the default device for /dev/dsp. Equivalent to a symlink from /dev/dsp to /dev/dsp<var>${hw.snd.default_unit}</var>.</dd> 
<dt><var>hw.snd.feeder_eq_exact_rate</var></dt> 
<dd>Only certain rates are allowed for precise processing. The default behavior is however to allow sloppy processing for all rates, even the unsupported ones. Enable to toggle this requirement and only allow processing for supported rates.</dd> 
<dt><var>hw.snd.feeder_rate_max</var></dt> 
<dd>Maximum allowable sample rate.</dd> 
<dt><var>hw.snd.feeder_rate_min</var></dt> 
<dd>Minimum allowable sample rate.</dd> 
<dt><var>hw.snd.feeder_rate_polyphase_max</var></dt> 
<dd>Adjust to set the maximum number of allowed polyphase entries during the process of building resampling filters. Disabling polyphase resampling has the benefit of reducing memory usage, at the expense of slower and lower quality conversion. Only applicable when the SINC interpolator is used. Default value is 183040. Set to 0 to disable polyphase resampling.</dd> 
<dt><var>hw.snd.feeder_rate_quality</var></dt> 
<dd>Sample rate converter quality. Default value is 1, linear interpolation. Available options include: <dl> 
<dt>0</dt> 
<dd>Zero Order Hold, ZOH. Very fast, but with poor quality.</dd> 
<dt>1</dt> 
<dd>Linear interpolation. Fast, quality is subject to personal preference. Technically the quality is poor however, due to the lack of anti-aliasing filtering.</dd> 
<dt>2</dt> 
<dd>Bandlimited SINC interpolator. Implements polyphase banking to boost the conversion speed, at the cost of memory usage, with multiple high quality polynomial interpolators to improve the conversion accuracy. 100% fixed point, 64bit accumulator with 32bit coefficients and high precision sample buffering. Quality values are 100dB stopband, 8 taps and 85% bandwidth.</dd> 
<dt>3</dt> 
<dd>Continuation of the bandlimited SINC interpolator, with 100dB stopband, 36 taps and 90% bandwidth as quality values.</dd> 
<dt>4</dt> 
<dd>Continuation of the bandlimited SINC interprolator, with 100dB stopband, 164 taps and 97% bandwidth as quality values.</dd> </dl> </dd> 
<dt><var>hw.snd.feeder_rate_round</var></dt> 
<dd>Sample rate rounding threshold, to avoid large prime division at the cost of accuracy. All requested sample rates will be rounded to the nearest threshold value. Possible values range between 0 (disabled) and 500. Default is 25.</dd> 
<dt><var>hw.snd.latency</var></dt> 
<dd>Configure the buffering latency. Only affects applications that do not explicitly request blocksize / fragments. This tunable provides finer granularity than the <var>hw.snd.latency_profile</var> tunable. Possible values range between 0 (lowest latency) and 10 (highest latency).</dd> 
<dt><var>hw.snd.latency_profile</var></dt> 
<dd>Define sets of buffering latency conversion tables for the <var>hw.snd.latency</var> tunable. A value of 0 will use a low and aggressive latency profile which can result in possible underruns if the application cannot keep up with a rapid irq rate, especially during high workload. The default value is 1, which is considered a moderate/safe latency profile.</dd> 
<dt><var>hw.snd.maxautovchans</var></dt> 
<dd>Global VCHAN setting that only affects devices with at least one playback or recording channel available. The sound system will dynamically create up to this many VCHANs. Set to “0” if no VCHANs are desired. Maximum value is 256.</dd> 
<dt><var>hw.snd.report_soft_formats</var></dt> 
<dd>Controls the internal format conversion if it is available transparently to the application software. When disabled or not available, the application will only be able to select formats the device natively supports.</dd> 
<dt><var>hw.snd.report_soft_matrix</var></dt> 
<dd>Enable seamless channel matrixing even if the hardware does not support it. Makes it possible to play multichannel streams even with a simple stereo sound card.</dd> 
<dt><var>hw.snd.verbose</var></dt> 
<dd>Level of verbosity for the /dev/sndstat device. Higher values include more output and the highest level, four, should be used when reporting problems. Other options include: <dl> 
<dt>0</dt> 
<dd>Installed devices and their allocated bus resources.</dd> 
<dt>1</dt> 
<dd>The number of playback, record, virtual channels, and flags per device.</dd> 
<dt>2</dt> 
<dd>Channel information per device including the channel's current format, speed, and pseudo device statistics such as buffer overruns and buffer underruns.</dd> 
<dt>3</dt> 
<dd>File names and versions of the currently loaded sound modules.</dd> 
<dt>4</dt> 
<dd>Various messages intended for debugging.</dd> </dl> </dd> 
<dt><var>hw.snd.vpc_0db</var></dt> 
<dd>Default value for <code>sound</code> volume. Increase to give more room for attenuation control. Decrease for more amplification, with the possible cost of sound clipping.</dd> 
<dt><var>hw.snd.vpc_autoreset</var></dt> 
<dd>When a channel is closed the channel volume will be reset to 0db. This means that any changes to the volume will be lost. Enabling this will preserve the volume, at the cost of possible confusion when applications tries to re-open the same device.</dd> 
<dt><var>hw.snd.vpc_mixer_bypass</var></dt> 
<dd>The recommended way to use the VPC feature is to teach applications to use the correct <code>ioctl</code>(): <code>SNDCTL_DSP_GETPLAYVOL, SNDCTL_DSP_SETPLAYVOL,</code> <code>SNDCTL_DSP_SETRECVOL, SNDCTL_DSP_SETRECVOL.</code> This is however not always possible. Enable this to allow applications to use their own existing mixer logic to control their own channel volume.</dd> 
<dt><var>hw.snd.vpc_reset</var></dt> 
<dd>Enable to restore all channel volumes back to the default value of 0db.</dd> 
<dt><var>dev.pcm.%d.bitperfect</var></dt> 
<dd>Enable or disable bitperfect mode. When enabled, channels will skip all dsp processing, such as channel matrixing, rate converting and equalizing. The pure <code>sound</code> stream will be fed directly to the hardware. If VCHANs are enabled, the bitperfect mode will use the VCHAN format/rate as the definitive format/rate target. The recommended way to use bitperfect mode is to disable VCHANs and enable this sysctl. Default is disabled.</dd> 
<dt><var>dev.pcm.%d.[play|rec].vchans</var></dt> 
<dd>The current number of VCHANs allocated per device. This can be set to preallocate a certain number of VCHANs. Setting this value to “0” will disable VCHANs for this device.</dd> 
<dt><var>dev.pcm.%d.[play|rec].vchanformat</var></dt> 
<dd>Format for VCHAN mixing. All playback paths will be converted to this format before the mixing process begins. By default only 2 channels are enabled. Available options include: <dl> 
<dt>s16le:1.0</dt> 
<dd>Mono.</dd> 
<dt>s16le:2.0</dt> 
<dd>Stereo, 2 channels (left, right).</dd> 
<dt>s16le:2.1</dt> 
<dd>3 channels (left, right, LFE).</dd> 
<dt>s16le:3.0</dt> 
<dd>3 channels (left, right, rear center).</dd> 
<dt>s16le:4.0</dt> 
<dd>Quadraphonic, 4 channels (front/rear left and right).</dd> 
<dt>s16le:4.1</dt> 
<dd>5 channels (4.0 + LFE).</dd> 
<dt>s16le:5.0</dt> 
<dd>5 channels (4.0 + center).</dd> 
<dt>s16le:5.1</dt> 
<dd>6 channels (4.0 + center + LFE).</dd> 
<dt>s16le:6.0</dt> 
<dd>6 channels (4.0 + front/rear center).</dd> 
<dt>s16le:6.1</dt> 
<dd>7 channels (6.0 + LFE).</dd> 
<dt>s16le:7.1</dt> 
<dd>8 channels (4.0 + center + LFE + left and right side).</dd> </dl> </dd> 
<dt><var>dev.pcm.%d.[play|rec].vchanmode</var></dt> 
<dd>VCHAN format/rate selection. Available options include: <dl> 
<dt>fixed</dt> 
<dd>Channel mixing is done using fixed format/rate. Advanced operations such as digital passthrough will not work. Can be considered as a “legacy” mode. This is the default mode for hardware channels which lack support for digital formats.</dd> 
<dt>passthrough</dt> 
<dd>Channel mixing is done using fixed format/rate, but advanced operations such as digital passthrough also work. All channels will produce sound as usual until a digital format playback is requested. When this happens all other channels will be muted and the latest incoming digital format will be allowed to pass through undisturbed. Multiple concurrent digital streams are supported, but the latest stream will take precedence and mute all other streams.</dd> 
<dt>adaptive</dt> 
<dd>Works like the “passthrough” mode, but is a bit smarter, especially for multiple <code>sound</code> channels with different format/rate. When a new channel is about to start, the entire list of virtual channels will be scanned, and the channel with the best format/rate (usually the highest/biggest) will be selected. This ensures that mixing quality depends on the best channel. The downside is that the hardware DMA mode needs to be restarted, which may cause annoying pops or clicks.</dd> </dl> </dd> 
<dt><var>dev.pcm.%d.[play|rec].vchanrate</var></dt> 
<dd>Sample rate speed for VCHAN mixing. All playback paths will be converted to this sample rate before the mixing process begins.</dd> 
<dt><var>dev.pcm.%d.polling</var></dt> 
<dd>Experimental polling mode support where the driver operates by querying the device state on each tick using a callout(9) mechanism. Disabled by default and currently only available for a few device drivers.</dd>
</dl> <h3>Recording Channels</h3>
<p>On devices that have more than one recording source (ie: mic and line), there is a corresponding /dev/dsp%d.r%d device. The mixer(8) utility can be used to start and stop recording from an specific device.</p> <h3>Statistics</h3>
<p>Channel statistics are only kept while the device is open. So with situations involving overruns and underruns, consider the output while the errant application is open and running.</p> <h3>IOCTL Support</h3>
<p>The driver supports most of the OSS <code>ioctl</code>() functions, and most applications work unmodified. A few differences exist, while memory mapped playback is supported natively and in Linux emulation, memory mapped recording is not due to VM system design. As a consequence, some applications may need to be recompiled with a slightly modified audio module. See <code>&lt;sys/soundcard.h&gt;</code> for a complete list of the supported <code>ioctl</code>() functions.</p> <h2>FILES</h2>
<p>The <code>sound</code> drivers may create the following device nodes:</p>

<dl> 
<dt>/dev/audio%d.%d</dt> 
<dd>Sparc-compatible audio device.</dd> 
<dt>/dev/dsp%d.%d</dt> 
<dd>Digitized voice device.</dd> 
<dt>/dev/dspW%d.%d</dt> 
<dd>Like /dev/dsp, but 16 bits per sample.</dd> 
<dt>/dev/dsp%d.p%d</dt> 
<dd>Playback channel.</dd> 
<dt>/dev/dsp%d.r%d</dt> 
<dd>Record channel.</dd> 
<dt>/dev/dsp%d.vp%d</dt> 
<dd>Virtual playback channel.</dd> 
<dt>/dev/dsp%d.vr%d</dt> 
<dd>Virtual recording channel.</dd> 
<dt>/dev/sndstat</dt> 
<dd>Current <code>sound</code> status, including all channels and drivers.</dd>
</dl>
<p>The first number in the device node represents the unit number of the <code>sound</code> device. All <code>sound</code> devices are listed in /dev/sndstat. Additional messages are sometimes recorded when the device is probed and attached, these messages can be viewed with the dmesg(8) utility.</p>
<p>The above device nodes are only created on demand through the dynamic devfs(5) clone handler. Users are strongly discouraged to access them directly. For specific sound card access, please instead use /dev/dsp or /dev/dsp%d.</p> <h2>EXAMPLES</h2>
<p>Use the sound metadriver to load all <code>sound</code> bridge device drivers at once (for example if it is unclear which the correct driver to use is):</p>

<p><code>kldload snd_driver</code></p>
<p>Load a specific bridge device driver, in this case the Intel High Definition Audio driver:</p>

<p><code>kldload snd_hda</code></p>
<p>Check the status of all detected <code>sound</code> devices:</p>

<p><code>cat /dev/sndstat</code></p>
<p>Change the default sound device, in this case to the second device. This is handy if there are multiple <code>sound</code> devices available:</p>

<p><code>sysctl hw.snd.default_unit=1</code></p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>pcm%d:play:%d:dsp%d.p%d: play interrupt timeout, channel dead</dt> 
<dd>The hardware does not generate interrupts to serve incoming (play) or outgoing (record) data.</dd> 
<dt>unsupported subdevice XX</dt> 
<dd>A device node is not created properly.</dd>
</dl> <h2>SEE ALSO</h2>
<p>snd_ad1816(4), snd_ai2s(4), snd_als4000(4), snd_atiixp(4), snd_audiocs(4), snd_cmi(4), snd_cs4281(4), snd_csa(4), snd_davbus(4), snd_ds1(4), snd_emu10k1(4), snd_emu10kx(4), snd_envy24(4), snd_envy24ht(4), snd_es137x(4), snd_ess(4), snd_fm801(4), snd_gusc(4), snd_hda(4), snd_hdspe(4), snd_ich(4), snd_maestro(4), snd_maestro3(4), snd_mss(4), snd_neomagic(4), snd_sbc(4), snd_solo(4), snd_spicds(4), snd_t4dwave(4), snd_uaudio(4), snd_via8233(4), snd_via82c686(4), snd_vibes(4), devfs(5), device.hints(5), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), dmesg(8), kldload(8), mixer(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p>
<p><cite>Cookbook formulae for audio EQ biquad filter coefficients, by Robert Bristow-Johnson, <a href="http://www.musicdsp.org/files/Audio-EQ-Cookbook.txt">http://www.musicdsp.org/files/Audio-EQ-Cookbook.txt</a>.</cite></p>
<p><cite>Julius O'Smith's Digital Audio Resampling, <a href="http://ccrma.stanford.edu/~jos/resample/">http://ccrma.stanford.edu/~jos/resample/</a>.</cite></p>
<p><cite>Polynomial Interpolators for High-Quality Resampling of Oversampled Audio, by Olli Niemitalo, <a href="http://www.student.oulu.fi/~oniemita/dsp/deip.pdf">http://www.student.oulu.fi/~oniemita/dsp/deip.pdf</a>.</cite></p>
<p><cite>The OSS API, <a href="http://www.opensound.com/pguide/oss.pdf">http://www.opensound.com/pguide/oss.pdf</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>sound</code> device driver first appeared in FreeBSD 2.2.6 as <code>pcm</code>, written by Luigi Rizzo. It was later rewritten in FreeBSD 4.0 by Cameron Grant. The API evolved from the VOXWARE standard which later became OSS standard.</p> <h2>AUTHORS</h2>
<p>Luigi Rizzo &lt;<a href="mailto:luigi@iet.unipi.it">luigi@iet.unipi.it</a>&gt; initially wrote the <code>pcm</code> device driver and this manual page. Cameron Grant &lt;<a href="mailto:gandalf@vilnya.demon.co.uk">gandalf@vilnya.demon.co.uk</a>&gt; later revised the device driver for FreeBSD 4.0. Seigo Tanimura &lt;<a href="mailto:tanimura@r.dl.itc.u-tokyo.ac.jp">tanimura@r.dl.itc.u-tokyo.ac.jp</a>&gt; revised this manual page. It was then rewritten for FreeBSD 5.2.</p> <h2>BUGS</h2>
<p>Some features of your sound card (e.g., global volume control) might not be supported on all devices.</p>
