---

title: "orca(1)"
name: "orca"
section: "1"
letter: "o"
url: "/docs/linux/man/1-orca/"
description: "orca – a scriptable screen reader"
---

<p>orca – a scriptable screen reader</p> <h2>SYNOPSIS</h2>
<pre><code>orca [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>orca</b> is a screen reader for people with visual impairments, it provides alternative access to the desktop by using speech synthesis and braille.</p>
<p><b>orca</b> works with applications and toolkits that support the Assistive Technology Service Provider Interface (AT-SPI), which is the primary assistive technology infrastructure for Linux. Applications and toolkits supporting the AT-SPI include the GNOME GTK toolkit, the Java platform's Swing toolkit, LibreOffice, Gecko, WebKitGTK, and Qt.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-r, --replace</b></dt> 
<dd>Replace a currently running <b>orca</b> process. By default, if <b>orca</b> detects an existing <b>orca</b> process for the same session, it will not start a new <b>orca</b> process. This option will kill and clean up after any existing <b>orca</b> process and then start a new <b>orca</b> in its place.</dd> 
<dt><b>-s, --setup</b></dt> 
<dd>Set up user preferences using the GUI. If <b>orca</b> is already running, the preferences dialog will be shown in the running instance.</dd> 
<dt><b>-l, --list-apps</b></dt> 
<dd>Print the known running applications. This is used primarily for debugging purposes to see if <b>orca</b> can talk to the accessibility infrastructure. Note that if <b>orca</b> is already running, this will not kill the other <b>orca</b> process. It will just list the currently running applications, and you will see <b>orca</b> listed twice: once for the existing <b>orca</b> and once for this instance.</dd> 
<dt><b>-p, --profile </b><i>NAME</i></dt> 
<dd>Load the specified user profile.</dd> 
<dt><b>--speech-system </b><i>NAME</i></dt> 
<dd>Use the specified speech system.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug output for <b>orca</b> and send all debug output to a file with a name of the form 'debug-YYYY-MM-DD-HH:MM:SS.out' in the current directory. The YYYY-MM-DD-HH:MM:SS portion will be replaced with the current date and time.</dd> 
<dt><b>--debug-file </b><i>FILE</i></dt> 
<dd>Enable debug output for <b>orca</b> and send all debug output to the given <i>FILE</i>.</dd> 
<dt><b>--approve-extension </b><i>FILENAME</i></dt> 
<dd>Approve a user extension for loading. The extension file must exist in <i>~/.local/share/orca/extensions/</i>.</dd> 
<dt><b>--revoke-extension </b><i>FILENAME</i></dt> 
<dd>Revoke approval for a user extension.  </dd>
</dl> <h2>KEYBOARD SETTINGS</h2>
<p>Orca provides two keyboard modes, Desktop and Laptop keyboard layout. <b>Orca</b> uses the desktop's default keyboard shortcuts to navigate and interact with applications. Use learn mode to discover all available commands.</p>
<p>The following key bindings use the <b>Orca_Modifier</b> key, which is <b>Insert</b> in desktop keyboard layout and <b>Caps_Lock</b> in laptop keyboard layout.</p>
<dl> 
<dt><b>Orca_Modifier+H</b></dt> 
<dd>Enter learn mode. Press Escape to exit.</dd> 
<dt><b>Orca_Modifier+Space</b></dt> 
<dd>Open the preferences dialog.</dd> 
<dt><b>Orca_Modifier+Ctrl+Space</b></dt> 
<dd>Open the preferences dialog for the current application.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.local/share/orca/</i></dt> 
<dd>User preferences directory.</dd> 
<dt><i>~/.local/share/orca/extensions/</i></dt> 
<dd>User extensions directory.</dd> 
<dt><i>~/.local/share/orca/orca-customizations.py</i></dt> 
<dd>User customizations configuration file (deprecated).   </dd>
</dl> <h2>AUTHOR</h2>
<p><b>Orca</b> originated as a community effort led by the Sun Microsystems Inc. Accessibility Program Office and with contributions from many community members.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><b>Orca repository and issue tracker</b> <a href="https://gitlab.gnome.org/GNOME/orca">&lt;https://gitlab.gnome.org/GNOME/orca&gt;</a></dd>
</dl>
