---
title: "keditbookmarks(1)"
name: "keditbookmarks"
section: "1"
letter: "k"
url: "/docs/linux/man/1-keditbookmarks/"
description: "keditbookmarks – Bookmark Organizer and Editor"
---

<p>keditbookmarks – Bookmark Organizer and Editor</p> <h2>SYNOPSIS</h2>
<pre><code>keditbookmarks [Qt-options] [KDE-options] [options] [file]</code></pre><h2>DESCRIPTION</h2>
<p>Bookmark Organizer and Editor</p> <h2>OPTIONS</h2> <h3>Arguments:</h3>
<dl> 
<dt><b>file</b></dt> 
<dd>File to edit</dd>
</dl> <h3>Options:</h3>
<dl> 
<dt><b>--importmoz &lt;filename&gt;</b></dt> 
<dd>Import bookmarks from a file in Mozilla format</dd> 
<dt><b>--importns &lt;filename&gt;</b></dt> 
<dd>Import bookmarks from a file in Netscape (4.x and earlier) format</dd> 
<dt><b>--importie &lt;filename&gt;</b></dt> 
<dd>Import bookmarks from a file in Internet Explorer's Favorites format</dd> 
<dt><b>--importopera &lt;filename&gt;</b></dt> 
<dd>Import bookmarks from a file in Opera format</dd> 
<dt><b>--exportmoz &lt;filename&gt;</b></dt> 
<dd>Export bookmarks to a file in Mozilla format</dd> 
<dt><b>--exportns &lt;filename&gt;</b></dt> 
<dd>Export bookmarks to a file in Netscape (4.x and earlier) format</dd> 
<dt><b>--exporthtml &lt;filename&gt;</b></dt> 
<dd>Export bookmarks to a file in a printable HTML format</dd> 
<dt><b>--exportie &lt;filename&gt;</b></dt> 
<dd>Export bookmarks to a file in Internet Explorer's Favorites format</dd> 
<dt><b>--exportopera &lt;filename&gt;</b></dt> 
<dd>Export bookmarks to a file in Opera format</dd> 
<dt><b>--address &lt;address&gt;</b></dt> 
<dd>Open at the given position in the bookmarks file</dd> 
<dt><b>--customcaption &lt;caption&gt;</b></dt> 
<dd>Set the user-readable caption, for example &quot;Konsole&quot;</dd> 
<dt><b>--nobrowser</b></dt> 
<dd>Hide all browser related functions</dd> 
<dt><b>--dbusObjectName &lt;name&gt;</b></dt> 
<dd>A unique name that represents this bookmark collection, usually the kinstance name. This should be &quot;konqueror&quot; for the Konqueror bookmarks, &quot;kfile&quot; for KFileDialog bookmarks, etc. The final DBus object path is /KBookmarkManager/dbusObjectName</dd>
</dl> <h3>Generic options:</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show help about options</dd> 
<dt><b>--help-qt</b></dt> 
<dd>Show Qt specific options</dd> 
<dt><b>--help-kde</b></dt> 
<dd>Show KDE specific options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all options</dd> 
<dt><b>--author</b></dt> 
<dd>Show author information</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information</dd> 
<dt><b>--license</b></dt> 
<dd>Show license information</dd> 
<dt><b>--</b></dt> 
<dd>End of options</dd>
</dl> <h3>KDE options:</h3>
<dl> 
<dt><b>--caption &lt;caption&gt;</b></dt> 
<dd>Use 'caption' as name in the titlebar</dd> 
<dt><b>--icon &lt;icon&gt;</b></dt> 
<dd>Use 'icon' as the application icon</dd> 
<dt><b>--config &lt;filename&gt;</b></dt> 
<dd>Use alternative configuration file</dd> 
<dt><b>--nocrashhandler</b></dt> 
<dd>Disable crash handler, to get core dumps</dd> 
<dt><b>--waitforwm</b></dt> 
<dd>Waits for a WM_NET compatible windowmanager</dd> 
<dt><b>--style &lt;style&gt;</b></dt> 
<dd>sets the application GUI style</dd> 
<dt><b>--geometry &lt;geometry&gt;</b></dt> 
<dd>sets the client geometry of the main widget - see man X for the argument format</dd>
</dl> <h3>Qt options:</h3>
<dl> 
<dt><b>--display &lt;displayname&gt;</b></dt> 
<dd>Use the X-server display 'displayname'</dd> 
<dt><b>--session &lt;sessionId&gt;</b></dt> 
<dd>Restore the application for the given 'sessionId'</dd> 
<dt><b>--cmap</b></dt> 
<dd>Causes the application to install a private color map on an 8-bit display</dd> 
<dt><b>--ncols &lt;count&gt;</b></dt> 
<dd>Limits the number of colors allocated in the color cube on an 8-bit display, if the application is using the QApplication::ManyColor color specification</dd> 
<dt><b>--nograb</b></dt> 
<dd>tells Qt to never grab the mouse or the keyboard</dd> 
<dt><b>--dograb</b></dt> 
<dd>running under a debugger can cause an implicit -nograb, use -dograb to override</dd> 
<dt><b>--sync</b></dt> 
<dd>switches to synchronous mode for debugging</dd> 
<dt><b>--fn, --font &lt;fontname&gt;</b></dt> 
<dd>defines the application font</dd> 
<dt><b>--bg, --background &lt;color&gt;</b></dt> 
<dd>sets the default background color and an application palette (light and dark shades are calculated)</dd> 
<dt><b>--fg, --foreground &lt;color&gt;</b></dt> 
<dd>sets the default foreground color</dd> 
<dt><b>--btn, --button &lt;color&gt;</b></dt> 
<dd>sets the default button color</dd> 
<dt><b>--name &lt;name&gt;</b></dt> 
<dd>sets the application name</dd> 
<dt><b>--title &lt;title&gt;</b></dt> 
<dd>sets the application title (caption)</dd> 
<dt><b>--visual TrueColor</b></dt> 
<dd>forces the application to use a TrueColor visual on an 8-bit display</dd> 
<dt><b>--inputstyle &lt;inputstyle&gt;</b></dt> 
<dd>sets XIM (X Input Method) input style. Possible values are onthespot, overthespot, offthespot and root</dd> 
<dt><b>--im &lt;XIM server&gt;</b></dt> 
<dd>set XIM server</dd> 
<dt><b>--noxim</b></dt> 
<dd>disable XIM</dd> 
<dt><b>--reverse</b></dt> 
<dd>mirrors the whole layout of widgets</dd> 
<dt><b>--stylesheet</b></dt> 
<dd>&lt;file.qss&gt; applies the Qt stylesheet to the application widgets</dd>
</dl> <h2>SEE ALSO</h2>
<p>Full user documentation is available through the KDE Help Center. You can also enter the URL <b>help:/keditbookmarks/</b> directly into konqueror or you can run <b>`khelpcenter help:/keditbookmarks/'</b> from the command-line.</p> <h2>AUTHORS</h2>
<pre>David Faure &lt;faure@kde.org&gt;
Alexander Kellett &lt;lypanov@kde.org&gt;
</pre>
