---

title: "xfsettingsd(1)"
name: "xfsettingsd"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfsettingsd/"
description: "xfsettingsd – XSettings daemon for Xfce"
---

<p>xfsettingsd – XSettings daemon for Xfce</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>xfsettingsd [OPTION...]</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ Options</dd> 
<dt><b>--help-sm-client</b></dt> 
<dd>Show session management options</dd>
</dl>
<p>GTK+ Options</p>
<dl> 
<dt><b>--class</b>=<i>CLASS</i></dt> 
<dd>Program class as used by the window manager</dd> 
<dt><b>--name</b>=<i>NAME</i></dt> 
<dd>Program name as used by the window manager</dd> 
<dt><b>--screen</b>=<i>SCREEN</i></dt> 
<dd>X screen to use</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X calls synchronous</dd> 
<dt><b>--gtk-module</b>=<i>MODULES</i></dt> 
<dd>Load additional GTK+ modules</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal</dd>
</dl>
<p>Session management options</p>
<dl> 
<dt><b>--sm-client-id</b>=<i>ID</i></dt> 
<dd>Session management client ID</dd> 
<dt><b>--sm-client-disable</b></dt> 
<dd>Disable session management</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Version information</dd> 
<dt><b>--no-daemon</b></dt> 
<dd>Do not fork to the background</dd> 
<dt><b>--replace</b></dt> 
<dd>Replace running xsettings daemon (if any)</dd> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X display to use</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2011</p>
<dl> 
 
<dd>The Xfce development team. All rights reserved.</dd>
</dl>
<p>Please report bugs to &lt;https://bugzilla.xfce.org/&gt;.</p>
