---

title: "sfinfo(1)"
name: "sfinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfinfo/"
description: "sfinfo – display information about audio files"
---

<p>sfinfo – display information about audio files</p> <h2>SYNOPSIS</h2>
<pre><code>sfinfo file1 file2 ...</code></pre><h2>DESCRIPTION</h2>
<p>Given one or more input audio files, <b>sfinfo</b> displays information about the audio data and the sound file itself, like the file format, audio encoding, sampling rate, or duration. The file format must be one of those supported by <b>libaudiofile</b> (currently AIFF, AIFF-compressed, SUN/NeXT audio, WAVE, BICSF, AVR, IFF/8SVX, and NIST SPHERE), an error is emitted otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sfconvert/">sfconvert</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>sfinfo</b> was written by Michael Pruett &lt;michael@68k.org&gt;.</p>
<p>This manual page was written by Daniel Kobras &lt;kobras@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
