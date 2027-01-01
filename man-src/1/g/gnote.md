---

title: "gnote(1)"
name: "gnote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnote/"
description: "gnote – A simple note-taking application for Gnome"
---

<p>gnote – A simple note-taking application for Gnome</p>
 <h2>SYNOPSIS</h2>
<pre><code>gnote [OPTION] ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gnote</b> command.</p>
<p><b>Gnote</b> is a desktop note-taking application for Linux and Unix. Simple and easy to use, but with potential to help you organize the ideas and information you deal with every day.</p>
<p>Gnote's usefulness lies in the ability to relate notes and ideas together, using a WikiWiki-like linking system.</p>
<p>When run without any options, either a Search All Notes window or the Gnote note menu appears in the notification tray area depending on configuration. Selecting a note from a list in Search All Notes or from the menu from notification area displays the note's spatial window.</p>
<p>Changes to notes are saved automatically. Links to URLs, files, and other notes are detected as you type. Rich editing such as highlighting, bold, italics, undo/redo, and variable font sizes are supported.</p>
<p>Global keybindings exist to allow fast access to Gnote notes and dialogs. These keybindings are set in GSettings (see below) and may be activated from any application.</p>
 <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with options starting with two dashes (`--'). A summary of options are included below.</p>
<dl> 
<dt><b>--background</b></dt> 
<dd>Run Gnote in background.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--highlight-search TEXT</b></dt> 
<dd>Search and highlight TEXT in the opened note.</dd> 
<dt><b>--note-path PATH</b></dt> 
<dd>Specify the path of the directory containing the notes.</dd> 
<dt><b>--new-note</b></dt> 
<dd>Create and display a new note.</dd> 
<dt><b>--new-note TITLE</b></dt> 
<dd>Create and display a new note with the title given.</dd> 
<dt><b>--new-window</b></dt> 
<dd>Open a new window.</dd> 
<dt><b>--open-note TITLE/URL</b></dt> 
<dd>Display the existing note matching TITLE or URL.</dd> 
<dt><b>--search</b></dt> 
<dd>Open the search all notes window with the search text.</dd> 
<dt><b>--shell-search</b></dt> 
<dd>Run Gnote as GNOME Shell search provider.</dd> 
<dt><b>--start-here</b></dt> 
<dd>Display the &quot;Start Here&quot; note.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.  </dd>
</dl> <h2>GSETTINGS SETTINGS</h2>
<p>Gnote has several preference settings stored in GSettings. Changes to Settings are applied instantly to any running Gnote instance. You can use DConf-Editor to view all settings and see their descriptions.</p>
 <h2>SEE ALSO</h2>
<p><i>https://gitlab.gnome.org/GNOME/gnote/</i></p>
 <h2>BUGS</h2>
<p>Please enter bug reports in the GNOME issue tracker (https://gitlab.gnome.org/GNOME/gnote/-/issues).</p>
 <h2>AUTHORS</h2>
<p>Hubert Figuiere &lt;hub@figuiere.net&gt;</p>
<dl> 
<dt>Debarshi Ray &lt;debarshir@src.gnome.org&gt;</dt> 
 
<dt>Aurimas Cernius &lt;aurisc4@gmail.com&gt;</dt> 
<dd> <p>This manual page was originally written by Luca Capello &lt;luca@pca.it&gt;. Adapted to Gnote by Hubert Figuiere and Aurimas Cernius</p> </dd>
</dl>
