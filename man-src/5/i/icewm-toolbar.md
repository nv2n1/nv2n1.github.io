---
title: "icewm-toolbar(5)"
name: "icewm-toolbar"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-toolbar/"
description: "icewm-toolbar – The toolbar file is responsible for configuring quick launch application icons that are placed on the icewm(1) panel."
---

<h3>NAME</h3>
<pre> icewm-toolbar - icewm toolbar configuration file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/toolbar
 $XDG_CONFIG_HOME/icewm/toolbar
 $HOME/.icewm/toolbar
 /etc/X11/icewm/toolbar
 /usr/share/icewm/toolbar
</pre> <h3>DESCRIPTION</h3>
<p>The <i>toolbar</i> file is responsible for configuring quick launch application icons that are placed on the <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) panel. It contains names of quick to launch applications with icons for the task bar. Each non-empty non-comment line starts with the keyword <b>prog</b>. After one or more spaces follows a name, which is displayed in a tool tip whenever the mouse cursor hovers over the toolbar icon. This name may be a double quoted string. Then follows the bare name of the icon to use without extensions. This icon will be shown in the toolbar. The last component is a shell command line that will be executed whenever the user presses the icon in the toolbar. For example, the following line in toolbar will create a button with tool tip &quot;Mozilla Firefox&quot; with the <i>firefox</i> icon which launches <b><a href="/docs/linux/man/1-firefox/">firefox</a></b>(1) when clicked:</p>

<pre>    prog  &quot;Mozilla Firefox&quot;  firefox  /usr/bin/firefox --private-window
</pre> <h3>FORMAT</h3>
<p>The format of the file contains one of the following line syntax:</p>

<p><b>prog</b> <b>&quot;</b><i>title</i><b>&quot;</b> <i>icon</i> <i>program</i> <i>options</i></p>
<p>Where,</p>
<dl> 
<dt><b>prog</b></dt> 
<dd>The literal string <b>prog</b>.</dd> 
<dt><b>&quot;</b><i>title</i><b>&quot;</b></dt> 
<dd>The title of the toolbar item, which will appear as a tool-tip for the program button, enclosed in double quotes (&quot;&quot;&quot;).</dd> 
<dt><i>icon</i></dt> 
<dd>The icon to display on the toolbar button. May be specified as a single dash (&quot;-&quot;) when no icon is provided. When no icon is provided, the <i>title</i> text will be displayed on the button in place of the icon.</dd> 
<dt><i>program</i></dt> 
<dd>The executable program (full path or executable name) to run when the button is pressed.</dd> 
<dt><i>options</i></dt> 
<dd>Options and arguments that are passed to <i>program</i>.</dd>
</dl>
<p>Lines beginning with a hash (&quot;#&quot;) are comment lines. Comment lines and blank lines are ignored.</p>
<p>Please note that all keywords from <b>icewm-menu</b>(5) are permitted here as well.</p> <h3>EXAMPLES</h3>
<p>Following is an example that places a number of toolbar buttons on the <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) panel:</p>

<pre>    prog &quot;File Manager&quot; file-manager.png pcmanfm
    prog &quot;Web Browser&quot; web-browser.png /usr/lib/firefox/firefox
    prog &quot;Terminal&quot; terminal.png roxterm
    prog &quot;Graphical Editor&quot; text-editor.png gvim -f
    prog &quot;Calculator&quot; accessories-calculator.png calculator
    prog &quot;Run Command&quot; gtk-execute.png xde-run
    prog &quot;Network&quot; gtk-network.png pcmanfm ~/Network
    prog &quot;Logout&quot; system-log-out.png xde-logout
</pre> <h3>FILES</h3>
<p>Locations for the <i>toolbar</i> file are as follows:</p>

<pre> $ICEWM_PRIVCFG/toolbar
 $XDG_CONFIG_HOME/icewm/toolbar
 $HOME/.icewm/toolbar
 /etc/X11/icewm/toolbar
 /usr/share/icewm/toolbar
</pre>
<p>The locations are searched in the order listed; the first file found is read and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b>icewm-programs</b>(5), <b>icewm-menu</b>(5), <b><a href="/docs/linux/man/1-icewm-menu-fdo/">icewm-menu-fdo</a></b>(1).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
