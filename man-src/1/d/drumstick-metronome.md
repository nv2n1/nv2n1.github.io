---
title: "drumstick-metronome(1)"
name: "drumstick-metronome"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drumstick-metronome/"
description: "drumstick-metronome – A Drumstick command line utility for playing a metronome pattern."
---

<p>drumstick-metronome – A Drumstick command line utility for playing a metronome pattern.</p> <h2>SYNOPSIS</h2>
<pre><code>drumstick-metronome [options]</code></pre><h2>DESCRIPTION</h2>
<p>This program is a Drumstick example and utility program. You can use it to play a MIDI metronome pattern.</p> <h2>ARGUMENTS</h2>
<p>The following arguments are required:</p>
<p><b>-p|--port=</b> client:port</p>
<p>An ALSA client:port specification that will be subscribed in order to send MIDI events to it. The client portion can be a number or a name, like in &quot;20:0&quot; or &quot;KMidimon:0&quot;.</p>
<p>The following arguments are optional:</p>
<p><b>-b|--bpm=</b> BPM</p>
<p>Tempo in beats per minute. Default is 120 BPM.</p>
<p><b>-h|--help</b></p>
<p>Prints a summary of the command-line options and exit.</p>
<p><b>-v|--version</b></p>
<p>Prints the program version number and exit.</p> <h2>LICENSE</h2>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or any later version published by the Free Software Foundation, considering as source code any files used for the production of this manpage.</p> <h2>SEE ALSO</h2>
<p><b>drumstick-dumpmid</b>(1), <b>drumstick-playsmf</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Pedro Lopez-Cabanillas</b> &lt;plcl@users.sf.net&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2024 Pedro Lopez-Cabanillas</p>
