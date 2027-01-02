---
title: "tkdesk(1)"
name: "tkdesk"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tkdesk/"
description: "TkDesk – a Graphical File and Desktop Manager for the X Window System"
---

<p>TkDesk – a Graphical File and Desktop Manager for the X Window System</p> <h2>SYNOPSIS</h2>
<pre><code>tkdesk [-configdir dir] [-debug] [-default] [-develop] [-iconic] [-layout file] [-startdir dir] [-twm] [-?|--help]</code></pre><h2>DESCRIPTION</h2>
<p>TkDesk provides a rich set of functions to help you manage your files and efficiently navigate your file systems. It also provides several desktop and system managing capabilities such as accessing the external devices of your workstation, starting programs, monitoring the system load and mailbox etc.</p>
<p>The main parts of TkDesk are the following:</p>
<p>1. One or more <i>file browser windows</i> (or just &quot;browsers&quot;). These display the contents of the currently selected directory in the rightmost listbox and the contents of a configurable number of parent directories in the listboxes left to it. In addition this window contains a menu bar, a button bar, and a status bar.</p>
<p>2. One or more <i>file list windows.</i> These display the contents of just the currently selected directory. These windows also contain a menu bar, a button bar, and may also contain a status bar.</p>
<p>3. An <i>application bar</i> (or &quot;appbar&quot;). This is a set of buttons displaying icons or other graphical output that can be configured to execute certain commands. All of the buttons provide a possibly cascaded popup menu that is accessed by pressing the right mouse button over any appbar button. Files may be dragged from any file browser or list window and dropped onto appbar buttons that have been configured to be drag'n'drop targets. The contents of the appbar is configured in the &quot;AppBar&quot; configuration file (located in &quot;~/.tkdesk&quot;).</p>
<p>4. The <i>built-in editor</i> (or just &quot;editor&quot;). The editor provides multiple buffers in the same window, virtually unlimited &quot;undo&quot;, marks, search and replace, etc. Files may be dropped onto any editor window from TkDesk's file listboxes or the desktop.</p> <h2>BASIC USAGE</h2>
<p>The listboxes contained in the file browser and list windows display the contents of their respective directory. They provide the following mouse button bindings:</p>
<dl> 
<dt>Single-1</dt> 
<dd>Select the file under the mouse pointer, deselect all others.</dd> 
<dt>Control-Single-1</dt> 
<dd>Select or deselect the file under the mouse pointer, without deselecting any other file.</dd> 
<dt>Shift-Single-1</dt> 
<dd>Select all files between and including the one under the mouse pointer and the one that was last selected by Single-1 or Control-Single-1. Deselect all others.</dd> 
<dt>Double-1</dt> 
<dd>Select and open the file under the mouse pointer, deselect all others. The command that will be used to open the file is the first entry of the file's popup menu (see next item).</dd> 
<dt>Control-Double-1</dt> 
<dd>Select the file under the mouse pointer, and ask for a command to be executed on that file.</dd> 
<dt>Press-2</dt> 
<dd>Used to initiate a drag and drop operation. Valid drop targets are all other file listboxes, appbar buttons that have been configured to be drag'n'drop targets, editor windows, and the root window (a.k.a. desktop).</dd> 
<dt>Press-3</dt> 
<dd>Display the file's or directory's popup menu. The contents of these menus are configured in the &quot;Popups&quot; configuration file (located in &quot;~/.tkdesk&quot;).</dd>
</dl>
<p>The display options of any file listbox can be configured through the menubutton right above the listbox, displaying the name of the displayed directory, and the file mask currently set. It can also be used as a drag and drop source (by pressing mouse button 2) and target.</p>
<p>TkDesk makes heavy use of cascading popup menus. Basically in every text entry field that's used for entering paths of file names pressing the right mouse button brings up a popup menu of parent directories. Next to most test entry field there is a menu button displaying a turned-over triangle that gives access to a menu containing a history of entered strings.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-configdir <i>dir</i></dt> 
<dd>By default TkDesk reads its configuration either from the files contained in the directory &quot;~/.tkdesk&quot; (see section <i>FILES</i> below), or if it does not exist, from TkDesk's library directory (usually &quot;/usr/local/lib/TkDesk&quot;). This options lets TkDesk load its configuration files from directory <i>dir.</i></dd> 
<dt>-debug</dt> 
<dd>Switch on &quot;debug mode&quot;. This generates some output on stderr that may be used for debugging purposes.</dd> 
<dt>-default</dt> 
<dd>Let TkDesk read its configuration from its library directory. This means that TkDesk will start using the default configuration.</dd> 
<dt>-develop</dt> 
<dd>Switch on &quot;development mode&quot;. This adds a &quot;Development&quot; submenu to the &quot;TkDesk&quot; menu.</dd> 
<dt>-iconic</dt> 
<dd>Open all file browser and list windows in iconic state when TkDesk starts up.</dd> 
<dt>-layout <i>file</i></dt> 
<dd>Load and save TkDesk's window layout from and to <i>file.</i> If <i>file</i> doesn't exist the default layout is used.</dd> 
<dt>-startdir <i>dir</i></dt> 
<dd>Display <i>dir</i> in the first file browser window that's opened.</dd> 
<dt>-twm</dt> 
<dd>Some window managers, namely <i>twm</i> cannot handle icon windows correctly. TkDesk uses these for colored icons. This options switches to monochrome icons.</dd> 
<dt>-?, --help</dt> 
<dd>Displays the command line options available.</dd>
</dl> <h2>FILES</h2>
<p>All of the following configuration files are accessible directly inside the &quot;Configuration&quot; submenu of the &quot;TkDesk&quot; menu. The default application bar contains the same menu in the first button (the one with the comet).</p>
<dl> 
<dt>~/.tkdesk/AppBar</dt> 
<dd>Definition of the application bar.</dd> 
<dt>~/.tkdesk/ButtonBar</dt> 
<dd>Definition of the button bars used in file browser and file list windows, and of directory-specific button bars.</dd> 
<dt>~/.tkdesk/Commands</dt> 
<dd>Contains a list of menu entries that will be added to the &quot;Commands&quot; menu.</dd> 
<dt>~/.tkdesk/Directories</dt> 
<dd>Definition of the contents of the &quot;Directory&quot; menu and of actions performed when specific directories are opened.</dd> 
<dt>~/.tkdesk/FileTags</dt> 
<dd>Defines how files and directories are displayed, both by default and on a per-object basis (using shell-like &quot;glob&quot; patterns).</dd> 
<dt>~/.tkdesk/Local</dt> 
<dd>Initially, this file does not exist. If it does though, it is sourced (evaluated) when TkDesk starts up. This is the right place to put any local extensions.</dd> 
<dt>~/.tkdesk/Popups</dt> 
<dd>Definition of the file- and directory-specific popup menus. Also contains the definition of the popup menu used in the &quot;Copy, Move, ...&quot; dialog.</dd> 
<dt>~/.tkdesk/Sounds</dt> 
<dd>Defines which command should be used for playing sounds, if any, plus defines which sounds should be played at which TkDesk event.</dd> 
<dt>~/.tkdesk/System</dt> 
<dd>Contains definitions of colours and fonts to be used, which commands should be used for copying, deleting etc. Also contains options that affect the built-in editor and some other configuration variables.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The static version of TkDesk is affected just by one environment variable:</p>
<dl> 
<dt>TKDESK_LIBRARY</dt> 
<dd>This determines where TkDesk will look for its library (by default usually &quot;/usr/local/lib/TkDesk&quot;).</dd>
</dl>
<p>The dynamically linked version is affected by the following variables:</p>
<dl> 
<dt>TCL_LIBRARY</dt> 
<dd>Location of the Tcl library files.</dd> 
<dt>TK_LIBRARY</dt> 
<dd>Location of the Tk library files.</dd>
</dl>
<p>Note that other more general variables like PATH may also affect TkDesk.</p> <h2>SEE ALSO</h2>
<p>cd-tkdesk(1), ed-tkdesk(1), od-tkdesk(1)</p> <h2>AUTHOR</h2>
<p>Christian Bolik (Christian.Bolik@mainz.netsurf.de)</p> <h2>BUGS</h2>
<p>TkDesk may still have problems with files containing spaces, brackets, and braces. This is due to the fact that the largest part of TkDesk is written using Tcl, the Tool Command Language created by John Ousterhout, for which these characters are &quot;special&quot; in some respects.</p>
<p>If you can't get the application bar back on the screen, delete the line starting with &quot;Toplevel dsk_appbar&quot; from the file ~/.tkdesk/_layout and restart TkDesk.</p>
<p>Some Sun machines seem to have problems with Drag&amp;Drop. It seems these problems go away when a more recent X server is used.</p>
