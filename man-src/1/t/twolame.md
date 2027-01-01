---

title: "twolame(1)"
name: "twolame"
section: "1"
letter: "t"
url: "/docs/linux/man/1-twolame/"
description: "twolame – an optimised MPEG Audio Layer 2 (MP2) encoder"
---

<p>twolame – an optimised MPEG Audio Layer 2 (MP2) encoder</p> <h2>SYNOPSIS</h2>
<pre><code>twolame [options] &lt;infile&gt; [outfile]</code></pre><h2>DESCRIPTION</h2>
<p>TwoLAME is an optimised MPEG Audio Layer 2 (MP2) encoder based on tooLAME by Mike Cheng, which in turn is based upon the ISO dist10 code and portions of LAME. Encoding is performed by the libtwolame library backend.</p> <h2>OPTIONS</h2> <h3>Input File</h3>
<p>twolame uses libsndfile for reading the input sound file, so the input file can be in any format supported by libsndfile. To read raw PCM audio from STDIN, then use - as the input filename.</p> <h3>Output File</h3>
<p>If no output filename is specified, then suffix of the input filename is automatically changed to .mp2. To write the encoded audio to STDOUT then use - as the output filename.</p> <h3>Input Options</h3>
<p>-r, --raw-input</p>
<p>Specifies that input is raw signed PCM audio. If audio is stereo, than audio samples are interleaved between the two channels.</p>
<p>-x, --byte-swap</p>
<p>Force byte-swapping of the input. Endian detection is performed automatically by libsndfile, so this option shouldn’t normally be needed.</p>
<p>-s, --samplerate &lt;int&gt;</p>
<p>If inputting raw PCM sound, you must specify the sample rate of the audio in Hz. Valid sample rates: 16000, 22050, 24000, 32000, 44100, 48000Hz. Default sample rate is 44100Hz.</p>
<p>--samplesize &lt;int&gt;</p>
<p>Specifies the sample size (in bits) of the raw PCM audio. Valid sample sizes: 8, 16, 24, 32. Default sample size is 16-bit.</p>
<p>-N, --channels &lt;int&gt;</p>
<p>If inputting raw PCM sound, you must specify the number of channels in the input audio. Default number of channels is 2.</p>
<p>-g, --swap-channels</p>
<p>Swap the Left and Right channels of a stereo input file.</p>
<p>--scale &lt;float&gt;</p>
<p>Scale the input audio prior to encoding. All of the input audio is multiplied by specified value. Value between 0 and 1 will reduce the audio gain, and a value above 1 will increase the gain of the audio.</p>
<p>--scale-l &lt;float&gt;</p>
<p>Same as --scale, but only affects the left channel.</p>
<p>--scale-r &lt;float&gt;</p>
<p>Same as --scale, but only affects the right channel.</p> <h3>Output Options</h3>
<p>-m, --mode &lt;char&gt;</p>
<p>Choose the mode of the resulting audio. Default is auto.</p>
<p>•&quot;a&quot; auto - choose mode automatically based on the input</p>

<p>•&quot;s&quot; stereo</p>

<p>•&quot;d&quot; dual channel</p>

<p>•&quot;j&quot; joint stereo</p>

<p>•&quot;m&quot; mono</p> <p>-a, --downmix</p>
<p>If the input file is stereo then, downmix the left and right input channels into a single mono channel.</p>
<p>-b, --bitrate &lt;int&gt;</p>
<p>Sets the total bitrate (in kbps) for the output file. The default bitrate depends on the number of input channels and samplerate.</p> <pre>------------------------------
Sample Rate   Mono    Stereo
------------------------------
48000         96      192
44100         96      192
32000         80      160
24000         48      96
22050         48      96
16000         32      64
------------------------------</pre> <p>-P, --psyc-mode &lt;int&gt;</p>
<p>Choose the psycho-acoustic model to use (-1 to 4). Model number -1 is turns off psycho-acoustic modelling and uses fixed default values instead. Please see the file <i>psycho</i> for a full description of each of the models available. Default model is 3.</p>
<p>-v, --vbr</p>
<p>Enable VBR mode. See <i>vbr</i> documentation file for details. Default VBR level is 5.0.</p>
<p>-V, --vbr-level &lt;float&gt;</p>
<p>Enable VBR mode and set quality level. The higher the number the better the quality. Maximum range is -50 to 50 but useful range is -10 to 10. See <i>vbr</i> documentation file for details.</p>
<p>-l, --ath &lt;float&gt;</p>
<p>Set the ATH level. Default level is 0.0.</p>
<p>-q, --quick &lt;int&gt;</p>
<p>Enable quick mode. Only re-calculate psycho-acoustic model every specified number of frames.</p>
<p>-S, --single-frame</p>
<p>Enables single frame mode: only a single frame of MPEG audio is output and then the program terminates.</p> <h3>Miscellaneous Options</h3>
<p>-c, --copyright</p>
<p>Turn on Copyright flag in output bitstream.</p>
<p>-o, --non-original</p>
<p>Turn off Original flag in output bitstream.</p>
<p>--original</p>
<p>Turn on Original flag in output bitstream.</p>
<p>-p, --protect</p>
<p>Enable CRC error protection in output bitstream. An extra 16-bit checksum is added to frames.</p>
<p>-d, --padding</p>
<p>Turn on padding in output bitstream.</p>
<p>-R, --reserve &lt;int&gt;</p>
<p>Reserve specified number of bits in the each from of the output bitstream.</p>
<p>-e, --deemphasis &lt;char&gt;</p>
<p>Set the de-emphasis type (n/c/5). Default is none.</p>
<p>-E, --energy</p>
<p>Turn on energy level extensions.</p> <h3>Verbosity Options</h3>
<p>-t, --talkativity &lt;int&gt;</p>
<p>Set the amount of information to be displayed on stderr (0 to 10). Default is 2.</p>
<p>--quiet</p>
<p>Don’t send any messages to stderr, unless there is an error. (Same as --talkativity=0)</p>
<p>--brief</p>
<p>Only display a minimal number of messages while encoding. This setting is quieter than the default talkativity setting. (Same as --talkativity=1)</p>
<p>--verbose</p>
<p>Display an increased number of messages on stderr. This setting is useful to diagnose problems. (Same as --talkativity=4)</p> <h2>RETURN CODES</h2>
<p>If encoding completes successfully, then twolame will return 0. However if encoding is not successful, then it will return one of the following codes.</p>

<p>•1 (No encoding performed)</p>

<p>•2 (Error opening input file)</p>

<p>•4 (Error opening output file)</p>

<p>•6 (Error allocating memory)</p>

<p>•8 (Error in chosen encoding parameters)</p>

<p>•10 (Error reading input audio)</p>

<p>•12 (Error occurred while encoding)</p>

<p>•14 (Error writing output audio)</p> <h2>EXAMPLES</h2>
<p>This will encode sound.wav to sound.mp2 using the default constant bitrate of 192 kbps and using the default psycho-acoustic model (model 3):</p>
 <pre>twolame sound.wav</pre> <p>Constant bitrate of 160kbps and joint stereo encoding, saved to file sound_160.mp2:</p>
 <pre>twolame -b 160 -m j sound.aiff sound_160.mp2</pre> <p>Encode sound.wav to newfile.mp2 using psycho-acoustic model 2 and encoding with variable bitrate:</p>
 <pre>twolame -P 2 -v sound.wav newfile.mp2</pre> <p>Same as example above, except that the negative value of the &quot;-V&quot; argument means that the lower bitrates will be favoured over the higher ones:</p>
 <pre>twolame -P 2 -V -5 sound.wav newfile.mp2</pre> <p>Resample audio file using sox and pipe straight through twolame:</p>
 <pre>sox sound_11025.aiff -t raw -r 16000 | twolame -r -s 16000 - - &gt; out.mp2</pre> <h2>AUTHORS</h2>
<p>The twolame frontend was (re)written by Nicholas J Humfrey. The libtwolame library is based on toolame by Mike Cheng. For a full list of authors, please see the AUTHORS file.</p> <h2>RESOURCES</h2>
<p>TwoLAME web site: <b>http://www.twolame.org/</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-lame/">lame</a>(1), <a href="/docs/linux/man/1-mpg123/">mpg123</a>(1), <a href="/docs/linux/man/1-madplay/">madplay</a>(1), <a href="/docs/linux/man/1-sox/">sox</a>(1)</p> <h2>COPYING</h2>
<p>Copyright © 2004-2018 The TwoLAME Project. Free use of this software is granted under the terms of the GNU Lesser General Public License (LGPL).</p> <h2>AUTHOR</h2>
<p><b>Nicholas J Humfrey</b> &lt;njh@aelius.com&gt;</p>
<p>Author.</p>
