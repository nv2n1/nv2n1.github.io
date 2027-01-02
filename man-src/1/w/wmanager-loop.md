---
title: "wmanager-loop(1)"
name: "wmanager-loop"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmanager-loop/"
description: "wmanager-loop – loop running window managers chosen with wmanager"
---

<p><code>wmanager-loop</code> – loop running window managers chosen with wmanager</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wmanager-loop</code></td> <td>[<var>OPTIONS ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>wmanager-loop</code> program starts either the window manager specified by the <code>WM</code> variable or the first window manager listed in ~/.wmanagerrc (or an X terminal emulator if none), and when it exits, runs wmanager(1) to prompt the user for the next window manager. It loops doing this until the user chooses “Exit this session” in wmanager(1). Any options given to <code>wmanager-loop</code> will be passed on to wmanager(1).</p>
<p>If the <code>WM</code> environment variable is set, the <code>wmanager-loop</code> program tries to interpret it as a window manager specification in the following ways in the specified order:</p>
<ul> <li>a full path to an executable file to run as the window manager;</li> <li>the name of a window manager listed in the /.wmanagerrc file; e.g. “fluxbox” would match the following line:  <p><code>fluxbox=/usr/bin/startfluxbox</code></p> </li> <li>the program name of a window manager listed in the /.wmanagerrc file; e.g. “startfluxbox” would match the above example.</li> <li>the start of such a program name; e.g. “start” would match the above example.</li> <li>the end of such a program name; e.g. “box” would match the above example.</li>
</ul>
<p>If the <code>WM</code> variable is set and there is more than one line in ~/.wmanagerrc that matches the specification, <code>wmanager-loop</code> will exit with an error message.</p>
<p>As mentioned above, if no window manager is specified in the <code>WM</code> environment variable or found in the ~/.wmanagerrc file, the <code>wmanager-loop</code> program attempts to start an X terminal emulator. If the <code>WMTERM</code> environment variable is set, the <code>wmanager-loop</code> program uses it as the path to the emulator. Otherwise it searches the user's path for a program named “x-terminal-emulator”, “urxvt”, “rxvt”, or “xterm” in this order, and starts the first one found using its full path. If none of the common terminal emulators on the above list is found, the <code>wmanager-loop</code> program just runs “xterm” in the hope that something will come up on the user's display.</p> <h2>ENVIRONMENT</h2>
<p>The <code>wmanager-loop</code> program uses the following environment variables:</p>
<dl> 
<dt><code>WM</code></dt> 
<dd>The name, path, or partial path to the first window manager to execute.</dd> 
<dt><code>WMTERM</code></dt> 
<dd>The name of the X terminal emulator to execute if no window manager could be found in the ~/.wmanagerrc file. If not specified, the <code>wmanager-loop</code> program searches the user's path as described above.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To start using <code>wmanager-loop</code>, create a ~/.wmanagerrc file - generally with wmanagerrc-update(1) - and add something like the following at the end of your ~/.xsession file:</p>

<p><code>exec wmanager-loop -geometry +570+585</code></p> <h2>SEE ALSO</h2>
<p>wmanager(1), wmanagerrc-update(1)</p> <h2>HISTORY</h2>
<p>The <code>wmanager-loop</code> program was written by Tommi Virtanen in 2000 and later modified by Peter Pentchev. This manual page was originally written in perldoc format by Tommi Virtanen in 2000, and converted to mdoc format and updated by Peter Pentchev in 2008.</p> <h2>AUTHORS</h2>
<p>Tommi Virtanen ⟨tv@debian.org⟩ <br/> Peter Pentchev ⟨roam@ringlet.net⟩</p>
