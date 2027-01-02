---
title: "ecasoundrc(5)"
name: "ecasoundrc"
section: "5"
letter: "e"
url: "/docs/linux/man/5-ecasoundrc/"
description: "ecasoundrc – ecasound rcfile"
---

<p>ecasoundrc – ecasound rcfile</p> <h2>SYNOPSIS</h2>
<pre><code>{prefix}/share/ecasound/ecasoundrc (for instance ’/usr/local/share/ecasound/ecasoundrc’) $HOME/.ecasound/ecasoundrc</code></pre><h2>DESCRIPTION</h2>
<p><b>ecasoundrc</b> is the main configuration file for ecasound. Any user-specific modification should be done to $HOME/.ecasound/ecasoundrc, not to the global resource file. Ecasound also allows one to disable the normal policy and only read from a specific resource file (see ecasound (1) and documentation for the <b>-R</b> option).</p>
<p>The format is quite simple. One line consists of a configuration variable and its value. Variable and value are separated with either ’=’ or ’ ’. Lines beginning with a &quot;#&quot; are ignored (comment lines).</p> <h2>VARIABLES</h2>
<dl> 
<dt>midi-device</dt> 
<dd>MIDI-device. If the device name is given in <i>rawmidi,/dev/midi*</i> format, OSS/Linux or OSS/Lite drivers are used. Device <i>rawmidi,/dev/snd/midiCxDy</i> opens an ALSA raw-MIDI device with card number ’x’ and device number ’y’. See ecasound (1) man page (the ’-Md option) for more info. Defaults to <i>rawmidi,/dev/midi</i>.</dd> 
<dt>default-output</dt> 
<dd>Output device to use by default. If a chainsetup with zero outputs, but with one or more inputs, is connected, a default output is added and all the chains are connected to it. If the special-case value ’autodetect’ is specified, ecasound will try to auto-detect a suitable device (JACK -&gt; ALSA -&gt; OSS -&gt; rtnull). Defaults to <i>autodetect</i>.</dd> 
<dt>default-audio-format</dt> 
<dd>Default values for sample format, channel count, sampling rate and channel interleaving. Syntax is the same as used by ecasound’s <i>-f</i> option (see ecasound (1)). Defaults to <i>s16_le,2,44100,i</i>.</dd> 
<dt>default-to-precise-sample-rates</dt> 
<dd>Whether to ignore sample rate differences (and possibly avoid resampling). Currently only affects OSS-devices. Defaults to <i>false</i>.</dd> 
<dt>default-mix-mode</dt> 
<dd>If <i>default-mix-mode</i> is <i>sum</i>, engine will mix multiple channels into one output channel by summing all input channels. In mode <i>avg</i>, mixing is done by taking the average of all input channels. The <i>avg</i> mode is safe from clipping, while <i>sum</i> is closer to the way analog mixers work. Defaults to <i>avg</i>.</dd> 
<dt>bmode-defaults-nonrt</dt> 
<dd>Selects the default parameters to use with buffering mode ’nonrt’ (other modes are ’rt’ and ’rtlowlatency). Parameters are given as a comma-separated tuple of values: 1) buffersize (number,-b), 2) raised priority (true/false,-r), 3) sched_priority (number,-r:X), 4) double buffering (true/false,-z:db), 5) db-bufsize (number,-z:db,X), and 6) max intbuf (true/false,-z:intbuf). Defaults to <i>1024,false,50,false,100000,true</i>.</dd> 
<dt>bmode-defaults-rt</dt> 
<dd>See ’bmode-defaults-nonrt’. Defaults to <i>1024,true,50,true,100000,true</i>.</dd> 
<dt>bmode-defaults-rtlowlatency</dt> 
<dd>See ’bmode-defaults-nonrt’. Defaults to <i>256,true,50,true,100000,false</i>.</dd> 
<dt>resource-directory</dt> 
<dd>Directory for global ecasound configuration files. Defaults to <i>{prefix-dir}/share/ecasound</i>. Note! User-specific resource files can be be stored to ’$(HOME)/.ecasound/’. For instance you can add your own presets definitions to ’$(HOME)/.ecasound/effect_presets’.</dd> 
<dt>resource-file-genosc-envelopes</dt> 
<dd>Configuration file for generic oscillators. Is located in the resource directory. Defaults to <i>generic_oscillators</i>.</dd> 
<dt>resource-file-effect-presets</dt> 
<dd>Configuration file for effect presets. Is located in the resource directory. Defaults to <i>effect_presets</i>.</dd> 
<dt>ladspa-plugin-directory</dt> 
<dd>Directory containing LADSPA effect plugins. Defaults to <i>{prefix-dir}/lib/ladspa</i>. If environment variable <i>LADSPA_PATH</i> exists, directories specified in it are automatically searched for plugins. Note! To match the syntax of the <i>LADSPA_PATH</i> environment variable, ’ladspa-plugin-directory’ can contain multiple directories, separated by ’:’ characters.</dd> 
<dt>ext-cmd-text-editor</dt> 
<dd>If <i>ext-cmd-text-editor-use-getenv</i> is <i>false</i> or &quot;EDITOR&quot; is null, value of this field is used.</dd> 
<dt>ext-cmd-text-editor-use-getenv</dt> 
<dd>Should ecasound try to query environment variable &quot;EDITOR&quot;. Defaults to <i>true</i>.</dd> 
<dt>ext-cmd-mp3-input</dt> 
<dd>Command for starting mp3 input. Ecasound expects to read signed, 16bit, little-endian stereo audio samples from its standard input. Ecsound will query other audio format parameters by parsing the mp3 file header. Before execution, %f is replaced with path to the input mp3. If exists, &quot;%o&quot; is replaced with he start offset in mp3 frames. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default, <i>mpg123</i> is launched.</dd> 
<dt>ext-cmd-mp3-output</dt> 
<dd>Command for starting mp3 output. Ecasound will write stereo, signed, 16bit, little-endian samples to standard output. Sample rate is configurable. Before execution, %f is replaced with path to the output mp3, %S with sample rate in kHz, and %B with encoding bitrate in kbps. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default Ecasound will try to launch <i>lame</i>. As a special exception (added to Ecasound 2.7.0), if the output program is &quot;lame&quot; and options include &quot;--big-endian&quot;, Ecasound will detect this and output big-endian samples.</dd> 
<dt>ext-cmd-ogg-input</dt> 
<dd>Command for starting Ogg Vorbis input. Ecasound expects that audio samples are written to standard output. It should be noted that Ecasound is not able to query the audio format parameters from ogg files, so these need to be set manually by the user. Before execution, %f is replaced with path to the input ogg. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default Ecasound will try to launch (ogg123).</dd> 
<dt>ext-cmd-ogg-output</dt> 
<dd>Command for starting Ogg Vorbis output. Ecasound will write samples in little-endian format to standard output. Other audio parameters are configurable. Before execution, %f is replaced with path to the output ogg, %c, %s and %b with matching audio format parameters, and %B with encoding bitrate in kbps. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default Ecasound will try to launch (oggenc).</dd> 
<dt>ext-cmd-mikmod</dt> 
<dd>Command for starting mikmod input. Ecasound expects that signed, 16bit, stereo audio samples are written to standard output. Before execution, %f is replaced with file path, and %s with selected sample rate. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default Ecasound will try to launch <i>mikmod</i>.</dd> 
<dt>ext-cmd-timidity</dt> 
<dd>Command for starting timidity++ input. Ecasound expects that signed, 16bit, stereo audio samples are written to standard output. Before execution, %f is replaced with file path, and %s with sample rate. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default Ecasound will try to launch <i>timidity</i>.</dd> 
<dt>ext-cmd-flac-input</dt> 
<dd>Command for starting FLAC input. Ecasound expects that audio samples are written to standard output. It should be noted that Ecasound is not able to query the audio format parameters from FLAC files, so these need to be set manually by the user. Before execution, %f is replaced with path to the input FLAC file. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default Ecasound will try to launch (flac).</dd> 
<dt>ext-cmd-flac-output</dt> 
<dd>Command for starting FLAC output. Ecasound will write samples to standard output. All audio parameters are configurable. Before execution, %f is replaced with path to the output flac, %c, %b and %s with matching audio format parameters, %I with either ’signed’ or ’unsigned’, and %E with either ’little’ or ’big’. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default Ecasound will try to launch (flac).</dd> 
<dt>ext-cmd-aac-input</dt> 
<dd>Command for starting AAC input. Ecasound expects that signed, 16bit, stereo, big-endian audio samplesare written to standard output. It should be noted that	Ecasound is not able to query the input sample rate, so this needs to be set manually by the user. Before execution, %f is replaced with path to the input AAC file. Note! FAAC must be compiled with MP4 support. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default Ecasound will try to laucnh <i>faad</i>.</dd> 
<dt>ext-cmd-aac-output</dt> 
<dd>Command for starting AAC output. Ecasound will write big-endian audio samples to standard output. All other audio parameters are configurable. Before execution, %f is replaced with path to the output AAC file, %c, %b and %s with matching audio format parameters. Note! FAAC must be compiled with MP4 support. Double-quotes and backslash-espacing can be used to include white-space to individual parameters. By default Ecasound will try to launch <i>faac</i>.</dd>
</dl> <h2>DEPRECATED</h2>
<dl> 
<dt>ext-cmd-wave-editor</dt> 

</dl> <h2>SEE ALSO</h2>
<p>ecasound (1), ecatools (1), ecasound-iam (1)</p> <h2>AUTHOR</h2>
<p>Kai Vehmanen, &lt;kvehmanen -at- eca -dot- cx &lt;kvehmanen -at- eca -dot- cx&gt;&gt;</p>
