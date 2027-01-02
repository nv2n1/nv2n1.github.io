---
title: "sense_play(1)"
name: "sense_play"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sense_play/"
description: "sense_play – Sense HAT emulator playback"
---

<p>sense_play – Sense HAT emulator playback</p>
<p>Replays readings recorded from a Raspberry Pi Sense HAT, via the Sense HAT emulation library.</p> <h2>SYNOPSIS</h2>
<pre><code>sense_play [-h] [--version] [-q] [-v] [-l FILE] [-P] input</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show this program's version number and exit</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>produce less console output</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>produce more console output</dd>
</dl><dl> 
<dt><b>-l FILE, --log-file FILE</b></dt> 
<dd>log messages to the specified file</dd>
</dl><dl> 
<dt><b>-P, --pdb</b></dt> 
<dd>run under PDB (debug mode)</dd>
</dl><h2>EXAMPLES</h2>
<p>To play back an experiment recorded from the Sense HAT, simply execute <b>sense_play</b> with the filename you wish to play back:</p> 
<pre>$ sense_play experiment.hat
</pre>
<p>Playback will start immediately and continue in real-time (at the recording rate) until the file is exhausted. If you wish to start an emulated script at the same time as playback, you can use the shell's job control facilities:</p> 
<pre>$ sense_play experiment.hat &amp; python experiment.py
</pre>
<p>If <b>-</b> is specified as the input file, <b>sense_play</b> will read its from stdin. This can be used to play back compressed recordings (see Examples under <b>sense_rec</b>) without using any disk space for decompression:</p> 
<pre>$ gunzip -c experiment.hat.gz | sense_play -
</pre>
<p><b>Note:</b></p> <p>If playback is going too slowly (e.g. because the Pi is too busy with other tasks, or because the data cannot be read quickly enough from the SD card), <b>sense_play</b> will skip records and print a warning to the console at the end of playback with the number of records skipped.</p><h2>Author</h2>
<p>Raspberry Pi Foundation</p> <h2>Copyright</h2>
<p>2016-2025 Raspberry Pi Foundation</p>
