---
title: "na_play(1)"
name: "na_play"
section: "1"
letter: "n"
url: "/docs/linux/man/1-na_play/"
description: "na_record – play waveform files on audio device"
---

<p><code>na_record</code> – play waveform files on audio device</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>na_play</code></td> <td>[<code>-h</code>] [<code>-itype</code> <var>type</var>] [<code>-n</code> <var>channels</var>] [<code>-f</code> <var>sample rate</var>] [<code>-ibo</code> <var>byteorder</var>] [<code>-iswap</code>] [<code>-istype</code> <var>type</var>] [<code>-c</code> <var>channel</var>] [<code>-start</code> <var>time</var>] [<code>-end</code> <var>time</var>] [<code>-from</code> <var>sample</var>] [<code>-to</code> <var>sample</var>] [<code>-p</code> <var>protocol</var>] [<code>-command</code> <var>command</var>] [<code>-basic</code>] [<code>-quality</code> <var>high</var> | <var>low</var>] [<code>-server</code> <var>host</var>] [<code>-scale</code> <var>scale</var>] [<code>-v</code>] [<code>-wait</code>] <var>input files ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>na_play</code> plays digital audio data to the system's audio input device from the specified file(s). It supports a variety of file formats and native audio devices.</p>
<p>The following option flags are recognized:</p>
 <dl> 
<dt><code>-h</code></dt> 
<dd>Prints a short summary of usage to standard output.</dd> 
<dt><code>-itype</code> <var>type</var></dt> 
<dd>Input file type. Usually, the input type can be determined from the file's headers, so this option is not required except for raw (unheadered) data. Supported types are currently: nist, est, esps, snd, riff, aiff, audlab, raw, ascii.</dd> 
<dt><code>-n</code> <var>channels</var></dt> 
<dd>Number of channels, in an unheadered input file. Again, this can usually be determined from the headers. Default is 1.</dd> 
<dt><code>-f</code> <var>sampling rate</var></dt> 
<dd>Sampling rate, for an unheadered input file. Default is 16000.</dd> 
<dt><code>-ibo</code> <var>byte order</var></dt> 
<dd>Byte order, for an unheadered input file. Default is system byte order. Recognized values are: MSB, LSB, native, nonnative.</dd> 
<dt><code>-iswap</code></dt> 
<dd>Swap bytes in an unheadered input file.</dd> 
<dt><code>-istype</code> <var>type</var></dt> 
<dd>Sample type for an unheadered input file. Recognized values are: short, mulaw, byte, ascii.</dd> 
<dt><code>-c</code> <var>channel</var></dt> 
<dd>Select a single channel (starting at 0) for playback. This option plays only the specified channel and discards all others.</dd> 
<dt><code>-start</code> <var>time</var></dt> 
<dd>Select a subsection of the file, starting at this time (specified in seconds).</dd> 
<dt><code>-end</code> <var>time</var></dt> 
<dd>Select a subsection of the file, ending at this time (specified in seconds).</dd> 
<dt><code>-from</code> <var>sample</var></dt> 
<dd>Select a subsection of the file, starting at this offset (specified in number of samples).</dd> 
<dt><code>-to</code> <var>sample</var></dt> 
<dd>Select a subsection of the file, ending at this offset (specified in number of samples).</dd> 
<dt><code>-p</code> <var>protocol</var></dt> 
<dd>Use the specified audio device protocol. The list of supported types varies between platforms, and can be obtained using the <code>-h</code> flag.</dd> 
<dt><code>-command</code> <var>command</var></dt> 
<dd>If the &quot;audio_command&quot; protocol is specified, this argument must be given to select the command used to play the waveform. A temporary file is created and passed in the environment variable FILE. The sample rate is passed in the environment varialbe SR.</dd> 
<dt><code>-basic</code></dt> 
<dd>Treat unheadered input files as 8kHz mu-law data (i.e. audio/basic MIME type)</dd> 
<dt><code>-quality</code> <var>high</var> | <var>low</var></dt> 
<dd>Select the quality of output. &quot;high&quot; will ensure that proper resampling is used. &quot;low&quot; means to play as fast as possible with a minimum of processor time.</dd> 
<dt><code>-server</code> <var>host</var></dt> 
<dd>Specifies the host to play sound on, when using a network-aware audio protocol (such as NAS)</dd> 
<dt><code>-scale</code> <var>scale</var></dt> 
<dd>Change the gain (volume) of the signal. The argument is a number relative to 1.0, which is the default.</dd> 
<dt><code>-v</code></dt> 
<dd>Be verbose (i.e. print file names when playing)</dd> 
<dt><code>-wait</code></dt> 
<dd>Pause for a keystroke between each file.</dd>
</dl> <h2>ENVIRONMENT</h2> <dl> 
<dt><code>NA_PLAY_PROTOCOL</code></dt> 
<dd>Audio protocol to use (as in the <code>-p</code> flag)</dd> 
<dt><code>NA_PLAY_COMMAND</code></dt> 
<dd>Command used to play audio when using the audio_command protocol.</dd> 
<dt><code>NA_PLAY_HOST</code></dt> 
<dd>Host to play audio on when using a network audio protocol.</dd> 
<dt><code>NA_PLAY_QUALITY</code></dt> 
<dd>Playback quality (low or high)</dd>
</dl> <h2>EXAMPLES</h2>
<p>To play the section of foo.wav from 1.5 to 3.2 seconds:</p>
<p><code>$ na_play -start 1.5 -end 3.2 foo.wav</code></p><p>To play samples 3600 to 42000 of channel 1 of bar.wav:</p><p><code>$ na_play -from 3600 -to 4200 -c 1 foo.wav</code></p> <h2>BUGS</h2>
<p>The usage information isn't entirely correct. The audio_command protocol generates temporary files insecurely.</p> <h2>SEE ALSO</h2>
<p>na_record(1)</p>
