---
title: "whipper-cd-rip(1)"
name: "whipper-cd-rip"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whipper-cd-rip/"
description: "whipper-cd-rip – Rips a CD"
---

<p>whipper-cd-rip - Rips a CD</p> <h2>Synopsis</h2>
<pre><code>whipper cd rip [options]
whipper cd rip -h</code></pre><h2>Options</h2>
<pre><b>-h</b> | <b>--help</b>
Show this help message and exit
</pre>

<pre><b>-R</b> <i>&lt;RELEASE_ID&gt;</i> | <b>--release-id</b> <i>&lt;RELEASE_ID&gt;</i>
MusicBrainz release id to match to (if there are multiple)
</pre>

<pre><b>-p</b> | <b>--prompt</b>
Prompt if there are multiple matching releases
</pre>

<pre><b>-c</b> <i>&lt;COUNTRY&gt;</i> | <b>--country</b> <i>&lt;COUNTRY&gt;</i>
Filter releases by country
</pre>

<pre><b>-L</b> <i>&lt;LOGGER&lt;</i> | <b>--logger</b> <i>&lt;LOGGER&gt;</i>
Logger to use
</pre>

<pre><b>-o</b> <i>&lt;OFFSET&gt;</i> | <b>--offset</b> <i>&lt;OFFSET&gt;</i>
Sample read offset
</pre>

<pre><b>-x</b> | <b>--force-overread</b>
Force overreading into the lead-out portion of the disc. Works only if
the patched cdparanoia package is installed and the drive supports this
feature
</pre>

<pre><b>-O</b> <i>&lt;OUTPUT_DIRECTORY&gt;</i> | <b>--output-directory</b> <i>&lt;OUTPUT_DIRECTORY&gt;</i>
Output directory; will be included in file paths in log
</pre>

<pre><b>-W</b> <i>&lt;WORKING_DIRECTORY&gt;</i> | <b>--working-directory</b> <i>&lt;WORKING_DIRECTORY&gt;</i>
Working directory; whipper will change to this directory and files will
be created relative to it when not absolute
</pre>

<pre><b>--track-template</b> <i>&lt;TRACK_TEMPLATE&gt;</i>
Template for track file naming
</pre>

<pre><b>--disc-template</b> <i>&lt;DISC_TEMPLATE&gt;</i>
Template for disc file naming
</pre>

<pre><b>-U</b> | <b>--unknown</b>
whether to continue ripping if the CD is unknown
</pre>

<pre><b>--cdr</b>
whether to continue ripping if the disc is a CD-R
</pre>

<pre><b>-C</b> | <b>--cover-art</b> <i>file embed complete</i>
Fetch cover art and save it as standalone file, embed into FLAC files or
perform both actions: file, embed, complete option values respectively
</pre>

<pre><b>-r</b> | <b>--max-retries</b> <i>&lt;RETRIES&gt;</i>
Number of rip attempts before giving up if can't rip a track. This
defaults to 5; 0 means infinity.
</pre>

<pre><b>-k</b> | <b>--keep-going</b>
continue ripping further tracks instead of giving up if a track can't be
ripped
</pre>
 <h2>Template schemes</h2>
<pre>Tracks are named according to the track template, filling in the variables
and adding the file extension. Variables exclusive to the track template are:</pre>

<pre>- %t: track number
- %a: track artist
- %n: track title
- %s: track sort name</pre>

<pre>Disc files (.cue, .log, .m3u) are named according to the disc template,
filling in the variables and adding the file extension. Variables for both
disc and track template are:</pre>

<pre>- %A: release artist
- %S: release sort name
- %B: release barcode
- %C: release catalog number
- %c: release disambiguation comment
- %d: release title (with disambiguation)
- %D: disc title (without disambiguation)
- %I: MusicBrainz Disc ID
- %M: total number of discs in the chosen release
- %N: number of current disc
- %T: medium title
- %y: release year
- %r: release type, lowercase
- %R: release type, normal case
- %x: audio extension, lowercase
- %X: audio extension, uppercase</pre>

<pre>Paths to track files referenced in .cue and .m3u files will be made
relative to the directory of the disc files.</pre>

<pre>All files will be created relative to the given output directory.
Log files will log the path to tracks relative to this directory</pre>
 <h2>See Also</h2>
<p>whipper(1), whipper-cd(1), whipper-cd-info(1)</p> <h2>Author</h2>
<p>Louis-Philippe Véronneau</p>
