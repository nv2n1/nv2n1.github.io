---
title: "drumstick-dumpmid(1)"
name: "drumstick-dumpmid"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drumstick-dumpmid/"
description: "drumstick-dumpmid – A Drumstick command line utility for decoding MIDI events."
---

<p>drumstick-dumpmid – A Drumstick command line utility for decoding MIDI events.</p> <h2>SYNOPSIS</h2>
<pre><code>drumstick-dumpmid [options]</code></pre><h2>DESCRIPTION</h2>
<p>This program is a Drumstick example and utility program. You can use it to decode standard MIDI events as text.</p> <h2>ARGUMENTS</h2>
<p>The following argument is mandatory:</p>
<p><b>-p|--port=</b> client:port</p>
<p>An ALSA client:port specification that will be subscribed in order to read MIDI events from it. The client portion can be a number or a name, like in &quot;20:0&quot; or &quot;Virtual Piano:0&quot;.</p>
<p>The following arguments are optional:</p>
<p><b>-h|--help</b></p>
<p>Prints a summary of the command-line options and exit.</p>
<p><b>-v|--version</b></p>
<p>Prints the program version number and exit.</p> <h2>LICENSE</h2>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or any later version published by the Free Software Foundation, considering as source code any files used for the production of this manpage.</p> <h2>SEE ALSO</h2>
<p><b>drumstick-playsmf</b>(1), <b>drumstick-vpiano</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Pedro Lopez-Cabanillas</b> &lt;plcl@users.sf.net&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2024 Pedro Lopez-Cabanillas</p>
