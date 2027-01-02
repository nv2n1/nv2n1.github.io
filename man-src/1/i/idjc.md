---
title: "idjc(1)"
name: "idjc"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idjc/"
description: "idjc – Be a dj on the internet"
---

<p>idjc – Be a dj on the internet</p> <h2>SYNOPSIS</h2>
<pre><code>idjc [-h] [-v] {run,new,rm,auto,noauto,ls}</code></pre><h2>DESCRIPTION</h2>
<p><b>idjc</b> is a powerful yet easy to use application for individuals interested in streaming live radio shows over the Internet via Shoutcast or Icecast servers or for making podcasts.</p>
<p>Features include two main media players with a crossfader, a jingles player, microphone signal processing (limiter, noise gate, etc.), IRC announcements, automatic stream start/stop and reconnection, simultaneous mp3 and Ogg streaming, up to 12 mono or 6 stereo audio input channels, a DSP interface, a VoIP integration feature, MIDI control surface support, audio level meters.</p>
<p>It uses GTK+ for the user interface and JACK Audio Connection Kit to facilitate the inclusion of third-party audio applications that also support JACK within the audio chain.</p> <h3>Options</h3>
<p><b>-h, --help</b></p>
<p>Show a help message.</p>
<p><b>-v, --version</b></p>
<p>Print the version number and exit.</p> <h3><b>Sub-commands</b> (each has its own man page)</h3>
<p><b>run</b></p>
<p>Run the main idjc application. (This is the default option)</p>
<p><b>new</b></p>
<p>Make a new profile.</p>
<p><b>rm</b></p>
<p>Remove an existing profile or profiles.</p>
<p><b>auto</b></p>
<p>Select which profile is to automatically launch.</p>
<p><b>noauto</b></p>
<p>Remove auto-launch.</p>
<p><b>ls</b></p>
<p>List the available profiles. Also show uptimes.</p> <h2>REPORTING BUGS</h2>
<p>Send your bug reports, feature requests, general comments, patches etc. to &lt;http://www.sourceforge.net/projects/idjc&gt;</p>
<p>You will need to make an account in order to post.</p>
<p>Report translation bugs to the appropriate translator whose details can be found in the 'Help/About' section of the <b>idjc</b> main menu.</p> <h2>SEE ALSO</h2>
<p>&lt;http://idjc.sourceforge.net&gt;</p>
<p><b>idjc-run</b>(1),<b> idjc-new</b>(1),<b> idjc-rm</b>(1)</p>
<p><b>idjc-ls</b>(1),<b> idjc-auto</b>(1),<b> idjc-noauto</b>(1)</p>
<p><b><a href="/docs/linux/man/1-jackd/">jackd</a></b>(1)</p>
