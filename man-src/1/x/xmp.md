---

title: "xmp(1)"
name: "xmp"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmp/"
description: "xmp – Extended Module Player"
---

<p>xmp – Extended Module Player</p> <h2>SYNOPSIS</h2>
<pre><code>xmp [-a, --amplify factor] [-A, --amiga] [-b, --bits bits] [-C, --show-comments] [-c, --stdout] [-D device-specific parameters] [-d, --driver driver] [-e, --player-mode mode] [-F, --nofilter] [-f, --frequency rate] [--fix-sample-loop] [-h, --help] [-I, --instrument-path] [-i, --interpolation type] [--load-only] [-L, --list-formats] [-l, --loop] [--loop-all] [-M, --mute channel-list] [-m, --mono] [--mixer_voices num] [-N, --null] [--nocmd] [-o, --output-file filename] [-P, --pan num] [-p, --default-pan num] [--probe-only] [-q, --quiet] [-R, --random] [-S, --solo channel-list] [-s, --start pos] [-t, --time time] [-u, --unsigned] [--vblank] [-V, --version] [-v, --verbose] [-Z, --all-sequences] [-z, --sequence num] modules</code></pre><h2>DESCRIPTION</h2>
<p><b>xmp</b> is a tracked music module player. It plays many module formats including Fasttracker II (XM), Noise/Fast/Protracker (MOD), Scream Tracker 3 (S3M) and Impulse Tracker (IT). Run xmp --list-formats for a complete list of supported formats.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --amplify</b> <i>factor</i></dt> 
<dd>Amplification factor for the software mixer. Valid amplification factors range from 0 to 3. Default is 1. . Warning: higher amplification factors may cause distorted or noisy output.</dd> 
<dt><b>-A, --amiga</b></dt> 
<dd>Use a mixer which models the sound of an Amiga 500, with or without the led filter.</dd> 
<dt><b>-b, --bits</b> <i>bits</i></dt> 
<dd>Set the software mixer resolution (8, 16, 24, or 32 bits). If omitted, the audio device will be opened at 16-bit resolution.</dd> 
<dt><b>-C, --show-comments</b></dt> 
<dd>Display module comment text, if any.</dd> 
<dt><b>-c, --stdout</b></dt> 
<dd>Mix the module to stdout.</dd> 
<dt><b>-D</b> <i>device-specific parameter</i></dt> 
<dd>Pass a configuration parameter to the device driver. See the <b>DEVICE DRIVER PARAMETERS</b> section below for a list of known parameters.</dd> 
<dt><b>-d, --driver</b> <i>driver</i></dt> 
<dd>Select the output driver. If not specified, <b>xmp</b> will try to probe each available driver.</dd> 
<dt><b>-e, --player-mode</b> <i>mode</i></dt> 
<dd>Force play mode or emulation of a specific tracker. Valid player modes are: <b>auto</b> (autodetection), <b>mod</b> (generic mod player mode), <b>noisetracker</b>, <b>protracker</b> (Protracker 1/2), <b>s3m</b> (generic S3M player mode), <b>st3</b> (Scream Tracker 3), <b>st3gus</b> (Scream Tracker 3 with GUS card), <b>xm</b> (generic XM player mode), <b>ft2</b> (Fasttracker II), <b>it</b> (Impulse Tracker), or <b>itsmp</b> (Impulse Tracker in sample mode). When a specific tracker is specified, <b>xmp</b> will try to emulate quirks and bugs for accurate replay. Default is autodetection.</dd> 
<dt><b>-F, --nofilter</b></dt> 
<dd>Disable IT lowpass filter effect and envelopes.</dd> 
<dt><b>-f, --frequency</b> <i>rate</i></dt> 
<dd>Set the software mixer sampling rate in hertz.</dd> 
<dt><b>--fix-sample-loop</b></dt> 
<dd>Halve sample loop start values. Use it to work around bad conversions from 15-instrument modules and to correctly play NoisePacker v2 and certain UNIC files.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show a short summary of command-line options.</dd> 
<dt><b>-I, --instrument-path</b> <i>path</i></dt> 
<dd>Set the pathname to the directory containing external samples.</dd> 
<dt><b>-i, --interpolation</b> <i>type</i></dt> 
<dd>Select interpolation type. Available types are <b>nearest</b> for nearest-neighbor interpolation, <b>linear</b> for linear interpolation, and <b>spline</b> for cubic spline interpolation. Default is cubic spline.</dd> 
<dt><b>--load-only</b></dt> 
<dd>Load module and exit.</dd> 
<dt><b>-L, --list-formats</b></dt> 
<dd>List supported module formats.</dd> 
<dt><b>-l, --loop</b></dt> 
<dd>Enable module looping.</dd> 
<dt><b>--loop-all</b></dt> 
<dd>Loop over the entire module list.</dd> 
<dt><b>-M, --mute</b> <i>channel-list</i></dt> 
<dd>Mute the specified channels. <i>channel-list</i> is a comma-separated list of decimal channel ranges. Example: 0,2-4,8-16.</dd> 
<dt><b>-m, --mono</b></dt> 
<dd>Force mono output (default is stereo in stereo-capable devices).</dd> 
<dt><b>--mixer-voices</b> <i>num</i></dt> 
<dd>Set the maximum number of virtual channels (default is 128).</dd> 
<dt><b>-N, --null</b></dt> 
<dd>Load and mix module, but discard output data (same as --device=null).</dd> 
<dt><b>--nocmd</b></dt> 
<dd>Disable interactive commands.</dd> 
<dt><b>-o, --output-file</b> <i>filename</i></dt> 
<dd>Set the output file name when mixing to raw or WAV files. If '-' is given as the file name, the output will be sent to stdout.</dd> 
<dt><b>-P, --pan</b> <i>num</i></dt> 
<dd>Set the percentual panning amplitude.</dd> 
<dt><b>-P, --default-pan</b> <i>num</i></dt> 
<dd>Set the percentual default pan setting for modules that don't set their own pan values. Useful to reduce LRRL pan separation on headphones. This parameter does not affect the Amiga 500 classic mixer.</dd> 
<dt><b>--probe-only</b></dt> 
<dd>Exit after probing the audio device.</dd> 
<dt><b>-R, --random</b></dt> 
<dd>Play modules in random order.</dd> 
<dt><b>-r, --reverse</b></dt> 
<dd>Reverse left/right stereo channels.</dd> 
<dt><b>-S, --solo</b> <i>channel-list</i></dt> 
<dd>Play only the specified channels. <i>channel-list</i> is a comma-separated list of decimal channel ranges. Example: 0,2-4,8-16.</dd> 
<dt><b>-s, --start</b> <i>pos</i></dt> 
<dd>Start playing the module from the position <i>pos</i>.</dd> 
<dt><b>-t, --time</b> <i>time</i></dt> 
<dd>Specifies the maximum playing time to <i>time</i> seconds.</dd> 
<dt><b>-u, --unsigned</b></dt> 
<dd>Tell the software mixer to use unsigned samples when mixing to a file (default is signed).</dd> 
<dt><b>--vblank</b></dt> 
<dd>Force Amiga vblank-based timing (no CIA tempo setting).</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version information.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode (incremental). If specified more than once, the verbosity level will be increased (no messages will be displayed when the player runs in background).</dd> 
<dt><b>-Z, --all-sequences</b></dt> 
<dd>Play all hidden or alternative pattern sequences (subsongs) in module.</dd> 
<dt><b>-z, --sequence</b> <i>num</i></dt> 
<dd>Play hidden or alternative pattern sequence <i>num</i> (0 is the main sequence).</dd>
</dl> <h2>DEVICE DRIVER PARAMETERS</h2>
<p>Use the option <b>-D</b> to send parameters directly to the device drivers. Multiple <b>-D</b> options can be specified in the command line.</p>
<p>File output options:</p>
<dl> 
<dt><b>-D</b> <i>endian=big</i></dt> 
<dd>Generate big-endian 16-bit samples (default is the machine byte ordering).</dd> 
<dt><b>-D</b> <i>endian=little</i></dt> 
<dd>Generate little-endian 16-bit samples (default is the machine byte ordering).</dd>
</dl>
<p>ALSA driver options:</p>
<dl> 
<dt><b>-D</b> <i>buffer=value</i></dt> 
<dd>Set buffer size in ms. Default value is 250.</dd> 
<dt><b>-D</b> <i>period=value</i></dt> 
<dd>Set period time in ms. Default value is 50.</dd> 
<dt><b>-D</b> <i>card=name</i></dt> 
<dd>Choose the ALSA device to use. Default value is &quot;default&quot;.</dd>
</dl>
<p>OSS driver options:</p>
<dl> 
<dt><b>-D</b> <i>frag=num,size</i></dt> 
<dd>Set the maximum number of fragments to <i>num</i> and the size of each fragment to <i>size</i> bytes (must be a power of two). The number and size of fragments set a tradeoff between the buffering latency and sensibility to system load. To get better synchronization, reduce the values. To avoid gaps in the sound playback, increase the values.</dd> 
<dt><b>-D</b> <i>dev=device_name</i></dt> 
<dd>Set the audio device to open. Default is /dev/dsp.</dd> 
<dt><b>-D</b> <i>nosync</i></dt> 
<dd>Don't sync the OSS audio device between modules.</dd>
</dl>
<p>BSD driver options:</p>
<dl> 
<dt><b>-D</b> <i>gain=value</i></dt> 
<dd>Set the audio gain. Valid values range from 0 to 255. The default is 128.</dd> 
<dt><b>-D</b> <i>buffer=size</i></dt> 
<dd>Set the size in bytes of the audio buffer. Default value is 32 Kb.</dd>
</dl>
<p>CoreAudio driver options:</p>
<dl> 
<dt><b>-D</b> <i>buffer=value</i></dt> 
<dd>Set buffer size in ms. Default value is 250.</dd>
</dl>
<p>HP-UX and Solaris driver options:</p>
<dl> 
<dt><b>-D</b> <i>gain=value</i></dt> 
<dd>Set the audio gain. Valid values range from 0 to 255. The default is 128.</dd> 
<dt><b>-D</b> <i>port={s|h|l}</i></dt> 
<dd>Set the audio port. Valid arguments are <i>s</i> for the internal speaker, <i>h</i> for headphones and <i>l</i> for line out. The default is the internal speaker.</dd> 
<dt><b>-D</b> <i>buffer=size</i></dt> 
<dd>Set the size in bytes of the audio buffer. The default value is 32 Kb.</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p>The following single key commands can be used when playing modules:</p>
<dl> 
<dt><b>q, Esc</b></dt> 
<dd>Stop the currently playing module and quit the player.</dd> 
<dt><b>f, Right</b></dt> 
<dd>Jump to the next pattern.</dd> 
<dt><b>b, Left</b></dt> 
<dd>Jump to the previous pattern.</dd> 
<dt><b>n, Up</b></dt> 
<dd>Jump to the next module.</dd> 
<dt><b>p, Down</b></dt> 
<dd>Jump to the previous module.</dd> 
<dt><b>Space</b></dt> 
<dd>Pause or unpause module replay.</dd> 
<dt><b>1</b>, <b>2</b>, <b>3</b>, <b>4</b>, <b>5</b>, <b>6</b>, <b>7</b>, <b>8</b>, <b>9</b>, <b>0</b></dt> 
<dd>Mute/unmute channels 1 to 10.</dd> 
<dt><b>!</b></dt> 
<dd>Unmute all channels.</dd> 
<dt><b>h</b>, <b>?</b></dt> 
<dd>Display available commands.</dd> 
<dt><b>X</b></dt> 
<dd>Display current mixer type.</dd> 
<dt><b>Z</b></dt> 
<dd>Display current sequence.</dd> 
<dt><b>z</b></dt> 
<dd>Toggle subsong explorer mode.</dd> 
<dt><b>l</b></dt> 
<dd>Toggle module/sequence looping.</dd> 
<dt><b>m</b></dt> 
<dd>Display module information.</dd> 
<dt><b>i</b></dt> 
<dd>Display combined instrument/sample list.</dd> 
<dt><b>I</b></dt> 
<dd>Display instrument list.</dd> 
<dt><b>S</b></dt> 
<dd>Display sample list.</dd> 
<dt><b>c</b></dt> 
<dd>Display comment, if any.</dd> 
<dt><b>&lt;</b></dt> 
<dd>Change to previous sequence (subsong).</dd> 
<dt><b>&gt;</b></dt> 
<dd>Change to next sequence (subsong).</dd>
</dl>
<p>Interactive mode can be disabled using the <b>--nocmd</b> command line option.</p> <h2>EXAMPLES</h2>
<p>Play module and save output in a .wav file:</p>
<dl> 
 
<dd>xmp -ofilename.wav module.mod</dd>
</dl>
<p>Play module muting channels 0 to 3 and 6:</p>
<dl> 
 
<dd>xmp --mute=0-3,6 module.mod.gz</dd>
</dl>
<p>Play modules in /dev/dsp using the default device settings (unsigned 8bit, 8 kHz mono):</p>
<dl> 
 
<dd>xmp -o/dev/dsp -f8000 -m -b8 -u module.lha</dd>
</dl>
<p>Play all XM modules in the /mod directory and all subdirectories in random order, ignoring any configuration set in the xmp.conf file:</p>
<dl> 
 
<dd>xmp --norc -R `find /mod -name &quot;*.xm&quot; -print`</dd>
</dl> <h2>FILES</h2>
<p>/etc/xmp/xmp.conf, $HOME/.xmp/xmp.conf, /etc/xmp/modules.conf, $HOME/.xmp/modules.conf</p> <h2>AUTHORS</h2>
<p>Claudio Matsuoka and Hipolito Carraro Jr.</p>
