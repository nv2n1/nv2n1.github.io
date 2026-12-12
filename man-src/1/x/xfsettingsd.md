---

title: "xfsettingsd(1)"
name: "xfsettingsd"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfsettingsd/"
description: "xfsettingsd – XSettings daemon for Xfce"
---

<p> xfsettingsd &#8211; XSettings daemon for Xfce </p>
<h2>DESCRIPTION</h2>
<h3>Usage:</h3>
<dl>
<dd> xfsettingsd [OPTION&#8230;]</dd></dl>
<h3>Help Options:</h3>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Show help options</dd>
<dt><code>--help-all</code></dt>
<dd> Show all help options</dd>
<dt><code>--help-gtk</code></dt>
<dd> Show GTK+ Options</dd>
<dt><code>--help-sm-client</code></dt>
<dd> Show session management options</dd></dl>
<p> GTK+ Options</p>
<dl>
<dt><code>--class</code>=<i>CLASS</i></dt>
<dd> Program class as used by the window manager</dd>
<dt><code>--name</code>=<i>NAME</i></dt>
<dd> Program name as used by the window manager</dd>
<dt><code>--screen</code>=<i>SCREEN</i></dt>
<dd> X screen to use</dd>
<dt><code>--sync</code></dt>
<dd> Make X calls synchronous</dd>
<dt><code>--gtk-module</code>=<i>MODULES</i></dt>
<dd> Load additional GTK+ modules</dd>
<dt><code>--g-fatal-warnings</code></dt>
<dd> Make all warnings fatal</dd></dl>
<p> Session management options</p>
<dl>
<dt><code>--sm-client-id</code>=<i>ID</i></dt>
<dd> Session management client ID</dd>
<dt><code>--sm-client-disable</code></dt>
<dd> Disable session management</dd></dl>
<h3>Application Options:</h3>
<dl>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> Version information</dd>
<dt><code>--no-daemon</code></dt>
<dd> Do not fork to the background</dd>
<dt><code>--replace</code></dt>
<dd> Replace running xsettings daemon (if any)</dd>
<dt><code>--display</code>=<i>DISPLAY</i></dt>
<dd> X display to use</dd></dl>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2008-2011</p>
<dl>
<dd> The Xfce development team. All rights reserved.</dd></dl>
<p> Please report bugs to &lt;<a rel="nofollow" href="https://bugzilla.xfce.org/">https://bugzilla.xfce.org/</a>&gt;. </p>
