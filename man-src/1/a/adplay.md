---

title: "adplay(1)"
name: "adplay"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adplay/"
description: "adplay – AdPlay/UNIX console-based OPL2 audio player"
---

<p>adplay – AdPlay/UNIX console-based OPL2 audio player</p> <h2>SYNOPSIS</h2>
<pre><code>adplay [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>AdPlay/UNIX is AdPlug's UNIX console-based frontend. It tries to play back all given FILEs, using one of many available output mechanisms.</p>
<p>AdPlay/UNIX plays endlessly, if only one file is given. With multiple files, it plays them in a sequence and exits after the last file. The same can also be accomplished with only one file, by using the <b>-o</b> option. When using the disk writer, <b>-o</b> is implied.</p> <h2>EXIT STATUS</h2>
<p><b>adplay</b> returns 0 on successful operation. 1 is returned otherwise.</p> <h2>OUTPUT MECHANISMS</h2>
<p>AdPlay/UNIX can play back using many different output mechanisms, which can be selected with the <b>-O</b> argument. The availability of a method depends on compile-time settings. Available methods are printed out after the help text, displayed with <b>--help</b>.</p>
<p>Next is a brief description of all output mechanisms, following their abbreviations:</p> <h3>oss -- Open Sound System (OSS) driver</h3>
<p>This output method is available on most Linux and other UNIX systems.</p> <h3>null -- Total silence</h3>
<p>Discards anything sent to it. It can be useful for testing purposes.</p> <h3>disk -- Disk writer</h3>
<p>Writes its output to a file in Microsoft RIFF WAVE format.</p> <h3>esound -- EsounD output</h3>
<p>Creates a socket connection to an EsounD server and streams the audio to it.</p> <h3>qsa -- QNX Sound Architecture (QSA) driver</h3>
<p>Uses the QNX system's standard output method.</p> <h3>sdl -- Simple Directmedia Layer (SDL) driver</h3>
<p>Uses the SDL library for sound output. The library has a broader platform support than any of the other output methods. Thus, it could be useful on some exotic systems.</p> <h3>alsa -- Advanced Linux Sound Architecture (ALSA) driver</h3>
<p>Uses the standard output method on newer Linux systems.</p> <h3>ao -- libao driver</h3>
<p>Libao is a cross-platform audio library with very broad platform support. Might be useful on systems, where SDL is not available, and generally to do tricky things.</p> <h2>OPTIONS</h2>
<p>The order of the option commandline parameters is not important, except for the <b>-d</b> option, which always has to be specified after an <b>-O</b> option.</p> <h3>Output selection:</h3>
<dl> 
<dt><b>-O, --output=OUTPUT</b></dt> 
<dd>Specify output mechanism. Available mechanisms depend on compilation settings and are printed on <b>--help</b> output. A reasonable default is automatically selected, based on the availability of the output mechanisms.</dd>
</dl> <h3>OSS driver (oss) specific:</h3>
<dl> 
<dt><b>-d --device=FILE</b></dt> 
<dd>Set sound output device file to FILE. This is <b>/dev/dsp</b> by default.</dd>
</dl> <h3>Disk writer (disk) specific:</h3>
<dl> 
<dt><b>-d --device=FILE</b></dt> 
<dd>Write sound data to FILE. The data is written in Microsoft RIFF WAVE format (little-endian). You can specify a single '-' to write to stdout instead. This option has no default and must be specified when the disk writer is to be used!</dd>
</dl> <h3>EsounD output (esound) specific:</h3>
<dl> 
<dt><b>-d --device=URL</b></dt> 
<dd>Connect to &quot;hostname:port&quot; combination in URL. Example: &quot;myhost.sound.net:1234&quot;. The default is &quot;localhost:16001&quot;.</dd>
</dl> <h3>ALSA driver (alsa) specific:</h3>
<dl> 
<dt><b>-d --device=DEVICE</b></dt> 
<dd>Set sound output device to DEVICE. This is <b>plughw:0,0</b> by default.</dd>
</dl> <h3>Playback quality:</h3>
<dl> 
<dt><b>-8, --8bit</b></dt> 
<dd>Use only 8-bit samples for playback.</dd> 
<dt><b>--16bit</b></dt> 
<dd>Use only 16-bit samples for playback (default).</dd> 
<dt><b>-f, --freq=FREQ</b></dt> 
<dd>Set playback frequency to FREQ, in Hz. This is 44100Hz by default.</dd> 
<dt><b>--stereo</b></dt> 
<dd>Use only stereo samples for playback. The sound stream is just doubled, no further audio processing is done. This option is pretty useless unless you have very obscure audio hardware that only accepts stereo streams. AdPlug only generates mono streams because the OPL2 only generates mono sound.</dd> 
<dt><b>--mono</b></dt> 
<dd>Use only mono samples for playback (default if AdPlug &lt;= 2.1.)</dd> 
<dt><b>--surround</b></dt> 
<dd>Use only stereo samples for playback, but generate them from two mono OPL2 chips. One OPL2 chip is very slightly transposed to produce a pleasant harmonic/surround sound effect (default if AdPlug &gt;= 2.2.)</dd> 
<dt><b>-b --buffer=SIZE</b></dt> 
<dd>Set sound buffer size to SIZE samples. If you notice sound skipping with the default setting, try a greater buffer size. Note that this is measured in samples, not bytes! This is 2048 samples by default. Only the OSS, SDL, ALSA and libao output drivers support this option.</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-i --instruments</b></dt> 
<dd>Display instrument names (if available).</dd> 
<dt><b>-r --realtime</b></dt> 
<dd>Display realtime playback information, while playing. This will display a one-line status bar, containing essential playback information.</dd> 
<dt><b>-m --message</b></dt> 
<dd>Display the song message (if available).</dd>
</dl> <h3>Playback:</h3>
<dl> 
<dt><b>-s --subsong=N</b></dt> 
<dd>Play subsong number N, instead of the default subsong of the file. Only useful for file formats that support multiple subsongs.</dd> 
<dt><b>-o --once</b></dt> 
<dd>Don't loop endlessly. This will exit <b>adplay</b> after the song ended. This is the default when multiple <b>FILEs</b> are given.</dd> 
<dt><b>-l --loop=N</b></dt> 
<dd>Loop N times then stop. Due to technical limitations of the adplug library, a &quot;loop&quot; is considered to be the time between the start of playback and when looping first occurs. Accordingly, playback may actually halt at an unexpected point, especially when combined with <b>-s</b>. This implies <b>-o</b>.</dd>
</dl> <h3>Miscellaneous:</h3>
<dl> 
<dt><b>-D, --database=FILE</b></dt> 
<dd>Additionally use database file FILE. This option may be specified multiple times. Each database file is additionally merged with the others, creating one large database on the fly.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Be more quiet.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be more verbose.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>AUTHOR</h2>
<p>Simon Peter &lt;dn.tlp@gmx.net&gt;</p>
