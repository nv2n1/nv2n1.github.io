---

title: "wvgain(1)"
name: "wvgain"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wvgain/"
description: "wvgain – add ReplayGain information to wavpack files"
---

<p><code>wvgain</code> – add ReplayGain information to wavpack files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wvgain</code></td> <td>[<code>-acdinqsvz</code>] <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>wvgain</code> perceptually analyzes WavPack audio files for volume, calculates ReplayGain information based on this, and adds the appropriate APEv2 tag fields. ReplayGain-enabled players will use this information to produce the same perceived loudness on all tracks. Both individual track and whole album ReplayGain information can be calculated. On multicore machines multiple threads are used to improve the speed by about 2x, unless the <code>-1</code> option is specified.</p> <h3>OPTIONS</h3>
<dl> 
<dt><code>-a</code></dt> 
<dd>album mode (all files scanned are considered an album)</dd> 
<dt><code>-c</code></dt> 
<dd>clean ReplayGain values from all files</dd> 
<dt><code>-d</code></dt> 
<dd>display calculated values only (no files are modified)</dd> 
<dt><code>-i</code></dt> 
<dd>ignore .wvc file (forces hybrid lossy)</dd> 
<dt><code>-n</code></dt> 
<dd>new files only (skip files with track info, or album info if album mode specified)</dd> 
<dt><code>-q</code></dt> 
<dd>quiet (keep console output to a minimum)</dd> 
<dt><code>-s</code></dt> 
<dd>show stored values only (no analysis)</dd> 
<dt><code>-t</code></dt> 
<dd>use multithreading to improve performance</dd> 
<dt><code>-1</code></dt> 
<dd>don't use multithreading to improve performance</dd> 
<dt><code>-v</code></dt> 
<dd>write program version to stdout</dd> 
<dt><code>-z[</code><var>n</var>]</dt> 
<dd>don't set (n = 0 or omitted) or set (n = 1) console title to indicate progress (leaves &quot;WvGain Completed&quot;)</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wavpack/">wavpack</a>(1), wvtag(1), <a href="/docs/linux/man/1-wvunpack/">wvunpack</a>(1), <a href="www.wavpack.com">www.wavpack.com</a></p> <h2>AUTHORS</h2>
<p>David Bryant &lt;<a href="mailto:david@wavpack.com">david@wavpack.com</a>&gt; <br/> Sebastian Dröge &lt;<a href="mailto:slomo@debian.org">slomo@debian.org</a>&gt; <br/> Jan Starý &lt;<a href="mailto:hans@stare.cz">hans@stare.cz</a>&gt;</p>
