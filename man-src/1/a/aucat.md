---
title: "aucat(1)"
name: "aucat"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aucat/"
description: "aucat – audio file manipulation tool"
---

<p><code>aucat</code> – audio file manipulation tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>aucat</code></td> <td>[<code>-dn</code>] [<code>-b</code> <var>size</var>] [<code>-c</code> <var>channels</var>] [<code>-e</code> <var>enc</var>] [<code>-f</code> <var>device</var>] [<code>-g</code> <var>position</var>] [<code>-h</code> <var>fmt</var>] [<code>-i</code> <var>file</var>] [<code>-m</code> <var>min</var>:<var>max</var>/<var>min</var>:<var>max</var>] [<code>-o</code> <var>file</var>] [<code>-p</code> <var>position</var>] [<code>-q</code> <var>port</var>] [<code>-r</code> <var>rate</var>] [<code>-v</code> <var>volume</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>aucat</code> utility can play, record, mix, and process audio files on the fly. During playback, <code>aucat</code> reads audio data concurrently from all played files, mixes it and plays the result on the device. Similarly, it stores audio data recorded from the device into corresponding files. An <i>off-line</i> mode could be used to process audio files without involving audio hardware. Processing includes:</p>

<ul> <li>Change the sound encoding.</li> <li>Route the sound from one channel to another.</li> <li>Control the per-file playback volume.</li>
</ul>
<p>Finally, <code>aucat</code> can accept MIDI messages usable for:</p>

<ul> <li>Volume control.</li> <li>Start, stop and relocate playback and recording.</li>
</ul>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code> <var>size</var></dt> 
<dd>The buffer size of the audio device in frames. Default is 7680.</dd> 
<dt><code>-c</code> <var>channels</var></dt> 
<dd>The audio file channels count. The default is 2, i.e. stereo.</dd> 
<dt><code>-d</code></dt> 
<dd>Increase log verbosity.</dd> 
<dt><code>-e</code> <var>enc</var></dt> 
<dd>Encoding of the audio file. The default is <var>s24</var>. Encoding names use the following scheme: signedness (<var>s</var> or <var>u</var>) followed by the precision in bits, the byte-order (<var>le</var> or <var>be</var>), the number of bytes per sample, and the alignment (<var>msb</var> or <var>lsb</var>). Only the signedness and the precision are mandatory. Examples: <var>u8</var>, <var>s16le</var>, <var>s24le3</var>, <var>s24le4lsb</var>.</dd> 
<dt><code>-f</code> <var>device</var></dt> 
<dd>Use this sndio(7) audio device. Device mode and parameters are determined from audio files. Default is default.</dd> 
<dt><code>-g</code> <var>position</var></dt> 
<dd>Go to the given time position and start playback or recording there. This option is equivalent to an incoming MMC relocate message with the same position. The position is expressed as the number of samples (at device sample rate).</dd> 
<dt><code>-h</code> <var>fmt</var></dt> 
<dd>Audio file type. The following file types are supported:  <dl> 
<dt><code>raw</code></dt> 
<dd>Headerless file.</dd> 
<dt><code>wav</code></dt> 
<dd>Microsoft WAV file format.</dd> 
<dt><code>aiff</code></dt> 
<dd>Apple's audio interchange file format.</dd> 
<dt><code>au</code></dt> 
<dd>Sun/NeXT audio file format.</dd> 
<dt><code>auto</code></dt> 
<dd>Try to guess, depending on the file name. This is the default.</dd> </dl> </dd> 
<dt><code>-i</code> <var>file</var></dt> 
<dd>Play this audio file. If the option argument is ‘-’ then standard input will be used.</dd> 
<dt><code>-m</code> <var>min</var>:<var>max</var>/<var>min</var>:<var>max</var></dt> 
<dd>Map the given range of source channels into the given range of destination channels.</dd> 
<dt><code>-n</code></dt> 
<dd>Off-line mode. Read input files and store the result in the output files, processing them on the fly. This mode is useful to mix, demultiplex, resample or re-encode audio files off-line. It requires at least one input (<code>-i</code>) and one output (<code>-o</code>).</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Record into this audio file. If the option argument is ‘-’ then standard output will be used.</dd> 
<dt><code>-p</code> <var>position</var></dt> 
<dd>Time offset where the beginning of the file belongs. The first sample of the file will be played or recorded when the device reaches the given position. The position is expressed as the number of samples (at device sample rate).</dd> 
<dt><code>-q</code> <var>port</var></dt> 
<dd>Control audio device properties through this MIDI port. This includes per-stream volumes and the ability to synchronously start, stop and relocate audio files.</dd> 
<dt><code>-r</code> <var>rate</var></dt> 
<dd>Sample rate in Hertz of the audio file. The default is <code>48000</code>.</dd> 
<dt><code>-v</code> <var>volume</var></dt> 
<dd>Software volume attenuation of the file to play. The value must be between 1 and 127, corresponding to -42dB and -0dB attenuation in 1/3dB steps. The default is 127, i.e. no attenuation.</dd>
</dl>
<p>On the command line, per-file parameters (<code>-cehmrv</code>) must precede the file definition (<code>-io</code>).</p>
<p>If <code>aucat</code> is sent <code>SIGHUP</code>, <code>SIGINT</code> or <code>SIGTERM</code>, it terminates recording to files.</p> <h2>MIDI CONTROL</h2>
<p><code>aucat</code> can be controlled through MIDI (<code>-q</code>) as follows: a MIDI channel is assigned to each stream, and the volume is changed using the standard volume controller (number 7). The master volume can be changed using the standard master volume system exclusive message.</p>
<p>All audio files are controlled by the following MMC messages:</p>
 <dl> 
<dt>relocate</dt> 
<dd>All files are relocated to the requested time position. If it is beyond the end of a file, the file is temporarily disabled until a valid position is requested.</dd> 
<dt>start</dt> 
<dd>Playback and/or recording is started.</dd> 
<dt>stop</dt> 
<dd>Playback and/or recording is stopped and all files are rewound back to the starting position.</dd>
</dl> <p>MIDI control is intended to be used together with sndiod(8). For instance, the following command will create two devices: the default <var>snd/default</var> and a MMC-controlled one <var>snd/default.mmc</var>:</p> <pre>$ sndiod -r 48000 -z 480 -s default -t slave -s mmc</pre> <p>Programs using <var>snd/default</var> behave normally, while programs using <var>snd/mmc</var> wait for the MMC start signal and start synchronously. Then, the following command will play a file on the <var>snd/mmc</var> audio device, giving full control to MIDI software or hardware connected to the <var>midithru/0</var> MIDI port:</p> <pre>$ aucat -f snd/mmc -q midithru/0 -i file.wav</pre> <p>At this stage, <code>aucat</code> will start, stop and relocate automatically following all user actions in the MIDI sequencer, assuming it's configured to transmit MMC on <var>midithru/0</var> and <var>snd/mmc</var>. Furthermore, the MIDI sequencer could be configured to use the <var>snd/mmc</var> port as MTC clock source, assured to be synchronous to playback of file.wav.</p> <h2>EXAMPLES</h2>
<p>Mix and play two files while recording a third file:</p> <pre>$ aucat -i file1.wav -i file2.wav -o file3.wav</pre> <p>Record channels 2 and 3 into one stereo file and channels 6 and 7 into another stereo file using a 44.1kHz sampling rate for both:</p> <pre>$ aucat -r 44100 -m 2:3/0:1 -o file1.wav -m 6:7/0:1 -o file2.wav</pre> <p>Split a stereo file into two mono files:</p> <pre>$ aucat -n -i stereo.wav -c 1 -m 0:0/0:0 -o left.wav \
	-m 1:1/0:0 -o right.wav</pre> <h2>SEE ALSO</h2>
<p>cdio(1), audio(4), sndio(7), audioctl(8), mixerctl(8), sndiod(8)</p> <h2>BUGS</h2>
<p>Resampling is low quality.</p>
<p>There are limitations inherent to the <var>wav</var>, <var>aiff</var>, and <var>au</var> file formats: not all encodings are supported, file sizes are limited to 2GB, and the files must support the <a href="/docs/linux/man/2-lseek/">lseek</a>(2) operation (e.g. pipes do not support it).</p>
