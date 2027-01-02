---
title: "na_record(1)"
name: "na_record"
section: "1"
letter: "n"
url: "/docs/linux/man/1-na_record/"
description: "na_record – record waveform from audio device"
---

<p><code>na_record</code> – record waveform from audio device</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>na_record</code></td> <td>[<code>-h</code>] [<code>-f</code> <var>sampling rate</var>] [<code>-audiodevice</code> <var>device</var>] [<code>-time</code> <var>seconds</var>] [<code>-o</code> <var>file</var>] [<code>-otype</code> <var>type</var>] [<code>-ostype</code> <var>sample type</var>] [<code>-F</code> <var>sample rate</var>] [<code>-obo</code> <var>MSB</var> | <var>LSB</var> | <var>native</var>] [<code>-oswap</code>] [<code>-p</code> <var>audio device protocol</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>na_record</code> records digital audio data from the system's audio input device and writes it to the specified file. It supports a variety of output file formats and native audio devices.</p>
<p>The following option flags are recognized:</p>
 <dl> 
<dt><code>-h</code></dt> 
<dd>Prints a short summary of usage to standard output.</dd> 
<dt><code>-f</code> <var>sampling rate</var></dt> 
<dd>Sets the input sampling rate (in samples per second, i.e. Hz). Not all devices support all sampling rates, so it may be desirable to set this separately from the output sampling rate.</dd> 
<dt><code>-audiodevice</code> <var>device</var></dt> 
<dd>Sets the audio device to record from, if supported by the audio protocol chosen (e.g. /dev/dsp, /dev/audio)</dd> 
<dt><code>-time</code> <var>seconds</var></dt> 
<dd>Stops recording after the specified number of seconds.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Writes sound output to the specified file</dd> 
<dt><code>-otype</code> <var>type</var></dt> 
<dd>Specifies the file format to use for output. Supported types currently include nist, est, dsps, snd, riff, aiff, audlab, raw, and ascii. The <code>-h</code> flag will show the most accurate list. The default type is nist.</dd> 
<dt><code>-F</code> <var>sampling rate</var></dt> 
<dd>Sets the output sampling rate (again, in samples per second, i.e. Hz). If this differs from the input sampling rate, resampling will be done. Defaults to 16000Hz.</dd> 
<dt><code>-obo</code> <var>byte order</var></dt> 
<dd>Sets the output byte order. Supported values are MSB, LSB, and native. Many file formats have their own byte order, or are byte order independent, so this isn't tremendously useful except for raw data. The default is the native byte order for the system audio device.</dd> 
<dt><code>-oswap</code></dt> 
<dd>Swap bytes when saving to output.</dd> 
<dt><code>-ostype</code> <var>sample type</var></dt> 
<dd>Sets the sample type of the output. Supported values are short, mulaw, byte, or ascii. Again, this is usually implied by the file format, so should only be used for raw data. The default is short (i.e. 16-bit PCM).</dd> 
<dt><code>-p</code> <var>audio device protocol</var></dt> 
<dd>Selects an audio device protocol (i.e. type of audio device) to use. This varies between different installations of Speech Tools, but defaults to the most 'native' audio device, usually Open Sound System on Linux and *BSD and /dev/audio on Solaris.</dd>
</dl> <h2>ENVIRONMENT</h2> <dl> 
<dt><code>NA_PLAY_PROTOCOL</code></dt> 
<dd>Audio protocol to use (as in the <code>-p</code> flag)</dd> 
<dt><code>NA_PLAY_HOST</code></dt> 
<dd>Host to record audio from when using a network audio protocol.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To record five seconds of audio from /dev/dsp1 (on Linux) to foo.wav in RIFF format at 32kHz:</p>
<p><code>$ na_record -time 5 -audiodevice /dev/dsp1 -o foo.wav -otype RIFF -f 32000</code></p><p>To record one second of audio to bar.wav in raw format in 8kHz mu-law:</p><p><code>$ na_record -time 1 -o bar.wav -otype raw -ostype mulaw -f 8000</code></p> <h2>BUGS</h2>
<p>The <code>-time</code> argument only accepts integer values (though the usage message implies otherwise)</p> <h2>SEE ALSO</h2>
<p>na_play(1)</p>
