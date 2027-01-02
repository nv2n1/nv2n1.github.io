---
title: "squeezelite-pa(1)"
name: "squeezelite-pa"
section: "1"
letter: "s"
url: "/docs/linux/man/1-squeezelite-pa/"
description: "squeezelite – Lightweight headless Squeezebox emulator"
---

<p>squeezelite – Lightweight headless Squeezebox emulator</p> <h2>SYNOPSIS</h2>
<pre><code>squeezelite [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Squeezelite</b> is a small headless Logitech Squeezebox emulator. It is aimed at supporting high quality audio including USB DAC based output at multiple sample rates.</p>
<p>The player is controlled using, and media is streamed from, a Lyrion Music Server instance running somewhere on the local network.</p> <h2>OPTIONS</h2>
<p>This program supports the following options:</p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Show a summary of the available command-line options.</dd> 
<dt><b>-s &lt;server&gt;[:&lt;port&gt;]</b></dt> 
<dd>Connect to the specified Lyrion Music Server, otherwise uses automatic discovery to find server on the local network. This option should only be needed if automatic discovery does not work, or the server is not on the local network segment (e.g. behind a router).</dd> 
<dt><b>-o &lt;output device&gt;</b></dt> 
<dd>Specify the audio output device; the default value is <i>default</i>. Use the <b>-l</b> option to list available output devices. <i>-</i> can be used to output raw samples to standard output.</dd> 
<dt><b>-l</b></dt> 
<dd>List available audio output devices to stdout and exit. These device names can be passed to the <b>-o</b> option in order to select a particular device or configuration to use for audio playback.</dd> 
<dt><b>-a &lt;params&gt;</b></dt> 
<dd>Specify parameters used when opening an audio output device.</dd>
</dl>

<p>For ALSA, the format <b>&lt;b&gt;:&lt;p&gt;:&lt;f&gt;:&lt;m&gt;:&lt;d&gt;</b> is used where <b>&lt;b&gt;</b> is the buffer time in milliseconds (values less than 500) or size in bytes (default <i>40</i>ms); <b>&lt;p&gt;</b> is the period count (values less than 50) or size in bytes (default <i>4</i> periods); <b>&lt;f&gt;</b> is the sample format (possible values: <i>16</i>, <i>24</i>, <i>24_3</i> or <i>32</i>); <b>&lt;m&gt;</b> is whether to use mmap (possible values: <i>0</i> or <i>1</i>). <b>&lt;d&gt;</b> open ALSA output device twice. (possible values: <i>0</i> or <i>1</i>).</p> <p>For Linux PortAudio, the value <b>&lt;l&gt;</b> is simply the target latency in milliseconds.</p> <p>For MacOS, <b>&lt;l&gt;:&lt;r&gt;</b> <b>&lt;l&gt;</b> is target latency in milliseconds. <b>&lt;r&gt;</b> open device in Pro Mode or Play Nice (respective values: <i>0</i> or <i>1</i>).</p> <p>For Windows, <b>&lt;l&gt;:&lt;e&gt;</b> <b>&lt;l&gt;</b> is target latency in milliseconds. <b>&lt;e&gt;</b> use exclusive mode for WASAPI (possible values: <i>0</i> or <i>1</i>).</p> <p>When the output is sent to standard output, the value can be <i>16</i>, <i>24</i> or <i>32</i>, which denotes the sample size in bits. Little Endian only.</p> <dl> 
<dt><b>-b &lt;stream&gt;:&lt;output&gt;</b></dt> 
<dd>Specify internal stream and output buffer sizes in kilobytes. Default is 2048:3445.</dd> 
<dt><b>-c &lt;codec1&gt;,...</b></dt> 
<dd>Restrict codecs to those specified, otherwise load all available codecs. Use <b>squeezelite -?</b> to obtain the list of codecs built into <b>squeezelite</b>.</dd> 
<dt><b>-C &lt;timeout&gt;</b></dt> 
<dd>Close the output device after <b>&lt;timeout&gt;</b> seconds of the player being idle; the default is to always keep the device open as long as the payer is &quot;on&quot;.</dd> 
<dt><b>-d &lt;category&gt;=&lt;level&gt;</b></dt> 
<dd>Set logging level. Categories are: <i>all</i>, <i>slimproto</i>, <i>stream</i>, <i>decode</i>, <i>output</i> or <i>ir</i>. Levels can be: <i>info</i>, <i>debug</i> or <i>sdebug</i>. The option can be repeated to set different log levels for different categories.</dd> 
<dt><b>-e &lt;codec1&gt;,...</b></dt> 
<dd>Explicitly exclude native support of one or more codecs. See also <b>-c</b>, above.</dd> 
<dt><b>-f &lt;logfile&gt;</b></dt> 
<dd>Send logging output to a log file instead of standard output or standard error.</dd> 
<dt><b>-G &lt;GPIO Chip&gt;:&lt;GPIO#&gt;:&lt;H/L&gt;</b></dt> 
<dd>Specify the kernel gpio chip number. Specify the GPIO Line# to use for Amp Power Relay and if the output should be Active High or Low. This cannot be used with the <b>-S</b> option.</dd> 
<dt><b>-i [&lt;filename&gt;]</b></dt> 
<dd>Enable LIRC remote control support. If the optional <b>&lt;filename&gt;</b> is not provided, <i>~/.lircrc</i> is used instead.</dd> 
<dt><b>-m &lt;mac addr&gt;</b></dt> 
<dd>Override the player's MAC address. The format must be colon-delimited hexadecimal, for example: ab:cd:ef:12:34:56. This is usually automatically detected, and should not need to be provided in most circumstances.</dd> 
<dt><b>-M &lt;modelname&gt;</b></dt> 
<dd>Override the player's hardware model name. The default value is <i>SqueezeLite</i>.</dd> 
<dt><b>-n &lt;name&gt;</b></dt> 
<dd>Set the player name. This name is used by the Lyrion Music Server to refer to the player by name. This option is mutually exclusive with <b>-N</b>.</dd> 
<dt><b>-N &lt;filename&gt;</b></dt> 
<dd>Allow the server to set the player's name. The player name is stored in the file pointed to by <b>&lt;filename&gt;</b> so that it can persist between restarts. This option is mutually exclusive with <b>-n</b>.</dd> 
<dt><b>-O &lt;mixer device&gt;</b></dt> 
<dd>Specify mixer device, defaults to <b>&lt;output device&gt;</b>.</dd> 
<dt><b>-p &lt;priority&gt;</b></dt> 
<dd>Set real time priority of output thread (1-99; default <i>45</i>). Not applicable when using PortAudio.</dd> 
<dt><b>-P &lt;filename&gt;</b></dt> 
<dd>Write the process ID (PID) number to the given <b>&lt;filename&gt;</b>. This may be useful when running <b>squeezelite</b> as a daemon.</dd> 
<dt><b>-r &lt;rates&gt;[:&lt;delay&gt;]</b></dt> 
<dd>Specify sample rates supported by the output device; this is required if the output device is switched off when <b>squeezelite</b> is started. The format is either a single maximum sample rate, a range of sample rates in the format <i>&lt;min&gt;</i>-<i>&lt;max&gt;</i>, or a comma-separated list of available rates. Delay is an optional time to wait when switching sample rates between tracks, in milliseconds.</dd> 
<dt><b>-S &lt;power script&gt;</b></dt> 
<dd>Absolute path to script to launch on power commands from LMS. This cannot be used with the <b>-G</b> option.</dd> 
<dt><b>-u|-R [params]</b></dt> 
<dd>Enable upsampling of played audio. The argument is optional; see <b>RESAMPLING</b> (below) for more information. The options <b>-u</b> and <b>-R</b> are synonymous.</dd> 
<dt><b>-D [delay][:format]</b></dt> 
<dd>Output device supports DSD over PCM (DoP) or native. <b>delay</b> to add when switching between PCM and DSD in milliseconds (optional). <b>format</b> dop (default), u8, u16le, u16be, u32le or u32be as required by attached DAC.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable visualiser support. This creates a shared memory segment that contains some of the audio being played, so that an external visualiser can read and process this to create visualisations.</dd> 
<dt><b>-W</b></dt> 
<dd>Read wave and aiff format from header, ignoring server parameters.</dd> 
<dt><b>-L</b></dt> 
<dd>List available volume controls for the output device. Only applicable when using ALSA output.</dd> 
<dt><b>-U &lt;control&gt;</b></dt> 
<dd>Unmute the given ALSA <b>&lt;control&gt;</b> at daemon startup and set it to full volume. Use software volume adjustment for playback. This option is mutually exclusive with the <b>-V</b> option. Only applicable when using ALSA output.</dd> 
<dt><b>-V &lt;control&gt;</b></dt> 
<dd>Use the given ALSA <b>&lt;control&gt;</b> for volume adjustment during playback. This prevents the use of software volume control within <b>squeezelite</b>. This option is mutually exclusive with the <b>-U</b> option. If neither <b>-U</b> nor <b>-V</b> options are provided, no ALSA controls are adjusted while running <b>squeezelite</b> and software volume control is used instead. Only applicable when using ALSA output.</dd> 
<dt><b>-X</b></dt> 
<dd>Use linear volume adjustments instead of in terms of dB (only for hardware volume control).</dd> 
<dt><b>-z</b></dt> 
<dd>Cause <b>squeezelite</b> to run as a daemon. That is, it detaches itself from the terminal and runs in the background.</dd> 
<dt><b>-Z &lt;rate&gt;</b></dt> 
<dd>Report rate to server in helo as the maximum sample rate we can support.</dd> 
<dt><b>-t</b></dt> 
<dd>Display version and license information.</dd>
</dl> <h2>RESAMPLING</h2>
<p>Audio can be resampled or upsampled before being sent to the output device. This can be enabled simply by passing the <b>-u</b> option to <b>squeezelite</b>, but further configuration can be given as an argument to the option.</p>
<p>Resampling is performed using the SoX Resampler library; the documentation for that library and the SoX <i>rate</i> effect many be helpful when configuring upsampling for <b>squeezelite</b>.</p>
<p>The format of the argument is <b>&lt;recipe&gt;:&lt;flags&gt;:&lt;attenuation&gt;:&lt;precision&gt;:&lt;passband_end&gt;:&lt;stopband_start&gt;:&lt;phase_response&gt;</b></p> <h3>recipe</h3>
<p>This part of the argument string is made up of a number of single-character flags: <b>[v|h|m|l|q][L|I|M][s][E|X]</b>. The default value is <b>hL</b>.</p>
<dl> 
<dt><i>v</i>, <i>h</i>, <i>m</i>, <i>l</i> or <i>q</i></dt> 
<dd>are mutually exclusive and correspond to very high, high, medium, low or quick quality.</dd> 
<dt><i>L</i>, <i>I</i> or <i>M</i></dt> 
<dd>correspond to linear, intermediate or minimum phase.</dd> 
<dt><i>s</i></dt> 
<dd>changes resampling bandwidth from the default 95% (based on the 3dB point) to 99%.</dd> 
<dt><i>E</i></dt> 
<dd>exception - avoids resampling if the output device supports the playback sample rate natively.</dd> 
<dt><i>X</i></dt> 
<dd>resamples to the maximum sample rate for the output device (&quot;asynchronous&quot; resampling).</dd> 
<dt><b>Examples</b></dt> 
<dd><b>-u vLs</b> would use very high quality setting, linear phase filter and steep cut-off. <br/> <b>-u hM</b> would specify high quality, with the minimum phase filter. <br/> <b>-u hMX</b> would specify high quality, with the minimum phase filter and async upsampling to max device rate.</dd>
</dl> <h3>flags</h3>
<p>The second optional argument to <b>-u</b> allows the user to specify the following arguments (taken from the <i>soxr.h</i> header file), in hex:</p>

<pre>#define SOXR_ROLLOFF_SMALL     0u  /* &lt;= 0.01 dB */
#define SOXR_ROLLOFF_MEDIUM    1u  /* &lt;= 0.35 dB */
#define SOXR_ROLLOFF_NONE      2u  /* For Chebyshev bandwidth. */
#define SOXR_MAINTAIN_3DB_PT   4u  /* Reserved for internal use. */
#define SOXR_HI_PREC_CLOCK     8u  /* Increase 'irrational' ratio accuracy. */
#define SOXR_DOUBLE_PRECISION 16u  /* Use D.P. calcs even if precision &lt;= 20. */
#define SOXR_VR               32u  /* Experimental, variable-rate resampling. */</pre>
<dl> 
<dt><b>Examples</b></dt> 
<dd><b>-u :2</b> would specify <b>SOXR_ROLLOFF_NONE</b>. <p><b>NB:</b> In the example above the first option, <b>&lt;quality&gt;</b>, has not been specified so would default to <b>hL</b>. Therefore, specifying <b>-u :2</b> is equivalent to having specified <b>-u hL:2</b>.</p> </dd>
</dl> <h3>attenuation</h3>
<p>Internally, data is passed to the SoX resample process as 32 bit integers and output from the SoX resample process as 32 bit integers. Why does this matter? There is the possibility that integer samples, once resampled may be clipped (i.e. exceed the maximum value). By default, if you do not specify an <b>attenuation</b> value, it will default to -1db. A value of <i>0</i> on the command line, i.e. <b>-u ::0</b> will disable the default -1db attenuation being applied.</p>
<p><b>NB:</b> Clipped samples will be logged. Keep an eye on the log file.</p>
<dl> 
<dt><b>Examples</b></dt> 
<dd><b>-u ::6</b> specifies to apply -6db (ie. halve the volume) prior to the resampling process.</dd>
</dl> <h3>precision</h3>
<p>The internal 'bit' precision used in the re-sampling calculations (ie. quality).</p>
<p><b>NB:</b> HQ = 20, VHQ = 28.</p>
<dl> 
<dt><b>Examples</b></dt> 
<dd><b>-u :::28</b> specifies 28-bit precision.</dd>
</dl> <h3>passband_end</h3>
<p>A percentage value between 0 and 100, where 100 is the Nyquist frequency. The default if not explicitly set is <i>91.3</i>.</p>
<dl> 
<dt><b>Examples</b></dt> 
<dd><b>-u ::::98</b> specifies passband ends at 98 percent of the Nyquist frequency.</dd>
</dl> <h3>stopband_start</h3>
<p>A percentage value between 0 and 100, where 100 is the Nyquist frequency. The default if not explicitly set is <i>100</i>.</p>
<dl> 
<dt><b>Examples</b></dt> 
<dd><b>-u :::::100</b> specifies that the stopband starts at the Nyquist frequency.</dd>
</dl> <h3>phase_response</h3>
<p>A value between 0-100, where <i>0</i> is equivalent to the recipe <i>M</i> flag for minimum phase, <i>25</i> is equivalent to the recipe <i>I</i> flag for intermediate phase and <i>50</i> is equivalent to the recipe <i>L</i> flag for linear phase.</p>
<dl> 
<dt><b>Examples</b></dt> 
<dd><b>-u ::::::50</b> specifies linear phase.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>https://wiki.lyrion.org/index.php/Squeezelite</dt> 
 
<dt>https://docs.picoreplayer.org/components/squeezelite</dt> 
 
<dt>https://lyrion.org/</dt> 

</dl>
