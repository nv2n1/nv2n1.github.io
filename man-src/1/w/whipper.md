---
title: "whipper(1)"
name: "whipper"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whipper/"
description: "whipper – A CD ripping utility focusing on accuracy over speed"
---

<p>whipper - A CD ripping utility focusing on accuracy over speed</p> <h2>Synopsis</h2>
<pre><code>whipper [subcommand]
whipper [-R] [-v] [-h] [-e {never failure success always}]</code></pre><h2>Description</h2>
<pre><b>whipper</b> is a CD ripping utility focusing on accuracy over speed that
supports multiple features. As such, <b>whipper</b>:</pre>

<pre>* Detects correct read offset (in samples)
* Detects whether ripped media is a CD-R
* Has ability to defeat cache of drives
* Performs Test &amp; Copy rips
* Verifies rip accuracy using the AccurateRip database
* Uses MusicBrainz for metadata lookup
* Supports reading the pre-emphasis flag embedded into some CDs (and
correctly tags the resulting rip)
* Detects and rips non digitally silent Hidden Track One Audio (HTOA)
* Provides batch ripping capabilities
* Provides templates for file and directory naming
* Supports lossless encoding of ripped audio tracks (FLAC)
* Allows extensibility through external logger plugins</pre>
 <h2>Options</h2>
<pre><b>-h</b> | <b>--help</b>
Show this help message and exit
</pre>

<pre><b>-e</b> | <b>--eject</b>  <i>never failure success always</i>
When to eject disc (default: success)
</pre>

<pre><b>-c</b> | <b>--drive-auto-close</b> <i>True False</i>
Whether to auto close the drive's tray before reading a CD
(default: True)
</pre>

<pre><b>-R</b> | <b>--record</b>
Record API requests for playback
</pre>

<pre><b>-v</b> | <b>--version</b>
Show version information
</pre>
 <h2>Subcommands</h2>
<p><b>whipper</b> gives you a tree of subcommands to work with, namely:</p>

<pre>* accurip
* cd
* drive
* image
* mblookup
* offset</pre>

<pre>For more details on these subcommands, see their respective man pages.</pre>
 <h2>Bugs</h2>
<pre>Bugs can be reported to your distribution's bug tracker or upstream
at &lt;https://github.com/whipper-team/whipper/issues&gt;.</pre>
 <h2>See Also</h2>
<p>whipper-accurip(1), whipper-cd(1), whipper-drive(1), whipper-image(1), whipper-mblookup(1), whipper-offset(1)</p> <h2>Author</h2>
<p>Louis-Philippe Véronneau</p>
