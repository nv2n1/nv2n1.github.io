---
title: "searchtool(1)"
name: "searchtool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-searchtool/"
description: "GWorkspace – GNUstep Workspace Manager"
---

<p>GWorkspace – GNUstep Workspace Manager</p> <h2>SYNOPSIS</h2>
<pre><code>GWorkspace</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>GWorkspace</b> GNUstep application. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>GWorkspace</b> is the official GNUstep workspace manager. It is a clone of NeXT's workspace manager.</p>
<p>The first time you run <b>GWorkspace</b> you must set some preferences: <br/> <b>GWorkspace</b> needs a default editor to work. It can also be an app-wrapper. To set your editor, open the preferences window and choose “Default Editor” from the pop-up, then click on the “choose” button: from an open-panel you will be able to browse your directories and choose the editor. <br/> <b>GWorkspace</b> lets you open a terminal on the current directory (alt-t). To set your preferred terminal (the default is “xterm”), choose “XTerminal” from the pop-up.</p>
<p>There are several accompanying programs which normally are not intended to be invoked directly by the user. Some of them run as daemons and are launched by <b>GWorkspace</b> itself. Here is a short description:</p> <h3>Recycler</h3>
<p>Acts as a “trashcan”; files deleted from the <b>GWorkspace</b> menu “Move to Recycler” can be restored. Can be docked.</p> <h3>ddbd</h3>
<p>This daemon is responsible for maintaining the <b>GWorkspace</b> database, located at <i>$HOME/GNUstep/Library/ddbd</i>.</p> <h3>fswatcher</h3>
<p>Filesystem watcher daemon.</p> <h3>lsfupdater</h3>
<p>A tool that updates the “Live Folders”.</p> <h3>searchtool</h3>
<p>A helper tool for <b>GWorkspace</b>'s Finder module.</p> <h3>wopen</h3>
<p>A tool to open files via <b>GWorkspace</b>. This program is specifically designed to be invoked by the user. It accepts one argument, the filename to be opened, which can be relative or absolute. <b>GWorkspace</b> must be running.</p> <h2>MODULES</h2>
<p>Besides its standard Contents Inspectors, that is, App, Folder, Image, Sound, Pdf-Ps, Rtf, text, Plist, Strings and Inspector viewers, <b>GWorkspace</b> can dynamically load other modules which you can build separately. It is sufficient to put them in a place where <b>GWorkspace</b> looks for them, for example: ~/GNUstep/Library/GWorkspace. <br/> In the same way you can add other viewers besides the standard Browser, Icon and Small Icons viewers. If you want to write a new inspector or a new viewer, take a look in the Template directory.</p> <h2>LANGUAGES</h2>
<p><b>GWorkspace</b> speaks English, French, German, Italian and Romanian.</p> <h2>OPTIONS</h2>
<p>Like most GNUstep applications, <b>GWorkspace</b> does not support any command-line options (except the standard GNUstep ones).</p> <h2>SEE ALSO</h2>
<p><b>http://www.gnustep.it/enrico/gworkspace/</b> <br/> <b>http://www.gnustep.org/</b> <br/> <b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7) <br/> <b><a href="/docs/linux/man/1-openapp/">openapp</a></b>(1) <br/> <b><a href="/docs/linux/man/1-defaults/">defaults</a></b>(1)</p>
