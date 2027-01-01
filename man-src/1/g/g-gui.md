---
title: "g.gui(1)"
name: "g-gui"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui/"
description: "g.gui – Launches a GRASS graphical user interface (GUI) session. Optionally updates default user interface settings."
---

<p><i></i><b>g.gui</b> - Launches a GRASS graphical user interface (GUI) session. <br/> Optionally updates default user interface settings.</p> <h2>KEYWORDS</h2>
<p>general, GUI, user interface</p> <h2>SYNOPSIS</h2>
<p>g.gui g.gui --help g.gui [-fdn] [ui=string] [workspace=name.gxw] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Start GUI in the foreground <br/> By default the GUI starts in the background and control is immediately returned to the caller. When GUI runs in foregreound, it blocks the command line</dd> 
<dt><b>-d</b></dt> 
<dd>Update default user interface settings</dd> 
<dt><b>-n</b></dt> 
<dd>Do not launch GUI after updating the default user interface settings</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>ui</b>=<i>string</i></dt> 
<dd>User interface <br/> Options: <i>wxpython, text, gtext</i> <br/> Default: <i>wxpython</i> <br/> <b>wxpython</b>: wxPython based GUI (wxGUI) <br/> <b>text</b>: command line interface only <br/> <b>gtext</b>: command line interface with GUI startup screen</dd> 
<dt><b>workspace</b>=<i>name.gxw</i></dt> 
<dd>Name of workspace file to load on start-up <br/> This is valid only for wxGUI (wxpython)</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>g.gui</i> module allows user to start the Graphical User Interface (GUI) from the command line prompt or to change the default User Interface (UI) settings.</p>
<p>GRASS comes with both a wxPython-based GUI aka <i>wxGUI</i> (<b>ui=wxpython</b>) and command line text-based UI (<b>ui=text</b>).</p> <h2>NOTES</h2>
<p>If the <b>-d</b> update flag is given or the GRASS_GUI environmental variable is unset, then the GRASS internal variable GUI is permanently changed and the selected <b>ui</b> will be used as the default UI from then on.</p>
<p>All GRASS internal variables (see <i>g.gisenv</i>) are stored in the user’s home directory in a hidden file called $HOME/.grass8/rc on Unix-based operating systems and %APPDATA%\GRASS8\rc on MS Windows. Note that these GRASS internal variables are not the shell environment variables and the rc file is not a classic UNIX run command file, it just contains persistent GRASS variables.</p> <h2>EXAMPLES</h2> <h3>Set default user interface settings</h3>
<p>Set default user interface setting to command line, text-based UI: <br/>
</p>
<pre>g.gui -d ui=text
</pre>
<p>Set default user interface setting to the graphical user interface (GUI) and <i>launch</i> the GUI: <br/>
</p>
<pre>g.gui -d ui=wxpython
</pre>
<p>Set default user interface setting to the graphical user interface (GUI) but <i>do not launch</i> the GUI: <br/>
</p>
<pre>g.gui -dn ui=wxpython
</pre> <h3>Load workspace from command line</h3>
<p>Start the GUI from command line with an existing workspace: <br/>
</p>
<pre>g.gui workspace=myproject.gxw
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>g.gisenv,</i> <i>GRASS variables</i> <i></i></p>
<p>wxGUI wiki page</p> <h2>AUTHORS</h2>
<p>Martin Landa, FBK-irst, Trento, Italy <br/> Hamish Bowman, Otago University, Dunedin, New Zealand (fine tuning)</p> <h2>SOURCE CODE</h2>
<p>Available at: g.gui source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
