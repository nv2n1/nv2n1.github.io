---
title: "crip(1)"
name: "crip"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crip/"
description: "crip – a terminal-based ripper/encoder/tagger tool"
---

<p>crip – a terminal-based ripper/encoder/tagger tool</p> <h2>SYNOPSIS</h2>
<pre><code>crip [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>crip</b> is a terminal-based ripper/encoder/tagger tool for creating Ogg Vorbis/FLAC files under UNIX/Linux.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b> Print help and exit.</p>
<p><b>-v</b>, <b>--version</b> Print version of crip and exit.</p>
<p><b>-e codec</b> Encode to vorbis or flac (default = vorbis).</p>
<p><b>-s media</b> Specify the source media (default = CD).</p>
<p><b>-g genre</b> Specify the music genre (default = classical).</p>
<p><b>-q [on/off]</b> Classical-stype questioning (default = off).</p>
<p><b>-m [on/off]</b> Map european to american-only chars (default = off).</p>
<p><b>-t [on/off]</b> Trim leading/tailing silence (default = off).</p>
<p><b>-n [on/off]</b> Normalize the audio (default = off).</p>
<p><b>-V voltresh</b> Volume threshold for normalizing (default = 1.078) (only used when normalizing is enabled).</p>
<p><b>-r [on/off]</b> Remove files after encoding (default = on).</p>
<p><b>-E editor</b> Editor to use (default = sensible-editor).</p>
<p><b>-u [on/off/both]</b> Use editor to name the files (default = on) (as opposed to the command-line).</p>
<p><b>-o flags</b> Flags to pass to oggenc (default = '-q 4').</p>
<p><b>-f flags</b> Flags to pass to flac (default = '--best --replay-gain').</p>
<p><b>-c flags</b> Flags to pass to cdparanoia (default = '-v -z').</p>
<p><b>-d device</b> CDrom device to read from (default = /dev/cdrom).</p>
<p><b>-w [on/off]</b> Skip the ripping (makes empty .wav files) (default = off) (useful if you already have the .wav files to encode).</p>
<p><b>-p [on/off]</b> Prompt to continue after ripping (default = off) (useful pause to edit .wav files before encoding).</p>
<p><b>-x [on/off]</b> Eject CD when done ripping (default = off)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggenc/">oggenc</a></b>(1) <b><a href="/docs/linux/man/1-flac/">flac</a></b>(1) <b><a href="/docs/linux/man/1-cdparanoia/">cdparanoia</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Florian Ragwitz &lt;florian.ragwitz@s2004.tu-chemnitz.de&gt;, for the Debian project (but may be used by others).</p>
