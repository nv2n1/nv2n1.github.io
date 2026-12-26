---

title: "speaker-test(1)"
name: "speaker-test"
section: "1"
letter: "s"
url: "/docs/linux/man/1-speaker-test/"
description: "speaker-test – command-line speaker test tone generator for ALSA"
---

<p>speaker-test – command-line speaker test tone generator for ALSA</p> <h2>SYNOPSIS</h2>
<pre><code>speaker-test [-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>speaker-test</b> generates a tone that can be used to test the speakers of a computer.</p>
<p><b>speaker-test</b> by default will test the <i>default</i> device. If you want to test another sound device you will have first to get a list of all of the sound cards in your system and the devices associated with those cards. Notice that there might be for example, one device for analog sound, one for digital sound and one for HDMI sound. To get the list of available cards and devices you can run <b>aplay -L</b>.</p>

<pre>$ aplay -L
null
    Discard all samples (playback) or generate zero samples (capture)
default:CARD=ICH5
    Intel ICH5, Intel ICH5
    Default Audio Device
front:CARD=ICH5,DEV=0
    Intel ICH5, Intel ICH5
    Front speakers
surround40:CARD=ICH5,DEV=0
    Intel ICH5, Intel ICH5
    4.0 Surround output to Front and Rear speakers
(...)</pre>

<p>in the above example, there are four devices listed: null, default, front and surround40. So, if you want to test the last device you can run <b>speaker-test -Dsurround40:ICH5 -c 6</b>. The <b>-c</b> option will indicate that the six audio channels in the device have to be tested.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> | <b>--channels</b> <i>NUM</i></dt> 
<dd><i>NUM</i> channels in stream  </dd> 
<dt><b>-D</b> | <b>--device</b> <i>NAME</i></dt> 
<dd>PCM device name <i>NAME</i>  </dd> 
<dt><b>-f</b> | <b>--frequency</b> <i>FREQ</i></dt> 
<dd>sine wave of <i>FREQ</i> Hz  </dd> 
<dt><b>--help</b></dt> 
<dd>Print usage help  </dd> 
<dt><b>-b</b> | <b>--buffer</b> <i>TIME</i></dt> 
<dd>Use buffer size of <i>TIME</i> microseconds. When 0 is given, use the maximal buffer size. The default value is 0.  </dd> 
<dt><b>-p</b> | <b>--period</b> <i>TIME</i></dt> 
<dd>Use period size of <i>TIME</i> microseconds. When 0 is given, the periods given by <b>-P</b> option is used. The default value is 0.  </dd> 
<dt><b>-P</b> | <b>--nperiods</b> <i>PERIODS</i></dt> 
<dd>Use number of periods. The default value is 4.  </dd> 
<dt><b>-r</b> | <b>--rate</b> <i>RATE</i></dt> 
<dd>stream of <i>RATE</i> Hz  </dd> 
<dt><b>-t</b> | <b>--test</b> <b>pink</b>|<b>st2095</b>|<b>sine</b>|<b>wav</b></dt> 
<dd><b>-t pink</b> means use pink noise (default). <p>Pink noise is perceptually uniform noise -- that is, it sounds like every frequency at once. If you can hear any tone it may indicate resonances in your speaker system or room.</p> <p><b>-t st2095</b> means use bandlimited pink noise at -18.5dB AES FS, generated according to SMPTE ST-2095:1-2015. In addition to speaker localization it may be used for system calibration, for example 85dB for thater drivers, with an extra +10dB for subwoofers. Per the spec, it is intended &quot;to be used in calibrating the sound pressure level and electroacoustic response of a cinema B-chain system.&quot; Note that sampling rates less than 48KHz are outside the scope of the spec, and an attempt will be made to construct a reduced rate filter.</p> <p><b>-t sine</b> means to use sine wave.</p> <p><b>-t wav</b> means to play WAV files, either pre-defined files or given via <b>-w</b> option.</p> <p>You can pass the number from 1 to 3 as a backward compatibility.</p>  </dd> 
<dt><b>-l</b> | <b>--nloops</b> <i>COUNT</i></dt> 
<dd> <p>Specifies the number of loops. Zero means to run infinitely.</p> <p>When <b>-s</b> option below with a valid channel is given, <b>speaker-test</b> will perform always a single-shot without looping.</p>  </dd> 
<dt><b>-s</b> | <b>--speaker</b> <i>CHANNEL</i></dt> 
<dd>Do a single-shot speaker test for the given channel. The channel number starts from 1. The channel number corresponds to left, right, rear-left, rear-right, center, LFE, side-left, side-right, and so on. <p>For example, when 1 is passed, it tests the left channel only once rather than both channels with looping.</p>  </dd> 
<dt><b>-w</b> | <b>--wavfile</b> <i>FILE</i></dt> 
<dd>Use the given WAV file for the playback instead of pre-defined WAV files.  </dd> 
<dt><b>-W</b> | <b>--wavdir</b> <i>DIRECTORY</i></dt> 
<dd>Specify the directory containing WAV files for playback. The default path is <i>/usr/share/sounds/alsa</i>.  </dd> 
<dt><b>-m</b> | <b>--chmap</b> <i>MAP</i></dt> 
<dd>Pass the channel map to override. If the playback in a specific channel order or channel positions is required, pass the channel position strings to this option.  </dd> 
<dt><b>-X</b> | <b>--force-frequency</b></dt> 
<dd>Allow supplied <i>FREQ</i> to be outside the default range of 30-8000Hz. A minimum of 1Hz is still enforced.  </dd>
</dl> <h2>USAGE EXAMPLES</h2>
<p>Produce stereo sound from one stereo jack:</p>
<pre>  speaker-test -Dplug:front -c2
</pre>
<p>Produce 4 speaker sound from two stereo jacks:</p>
<pre>  speaker-test -Dplug:surround40 -c4
</pre>
<p>Produce 5.1 speaker sound from three stereo jacks:</p>
<pre>  speaker-test -Dplug:surround51 -c6
</pre>
<p>To send a nice low 75Hz tone to the Woofer and then exit without touching any other speakers:</p>
<pre>  speaker-test -Dplug:surround51 -c6 -s1 -f75
</pre>
<p>To do a 2-speaker test using the spdif (coax or optical) output:</p>
<pre>  speaker-test -Dplug:spdif -c2
</pre>
<p>Play in the order of front-right and front-left from the front PCM</p>
<pre>  speaker-test -Dplug:front -c2 -mFR,FL
</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aplay/">aplay</a>(1)</b></p>
 <h2>AUTHOR</h2>
<p>The speaker-test program was written by James Courtier-Dutton. Pink noise support was added by Nathan Hurst. Further extensions by Takashi Iwai. SMPTE ST-2095:1 band-limited pink noise added by Rick Sayre.</p>
