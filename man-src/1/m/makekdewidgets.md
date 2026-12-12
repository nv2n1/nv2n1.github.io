---

title: "makekdewidgets(1)"
name: "makekdewidgets"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makekdewidgets/"
description: "makekdewidgets – Builds Qt(TM) widget plugins from an ini style description file."
---

<p> makekdewidgets &#8211; Builds Qt(TM) widget plugins from an ini style description file. </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>makekdewidgets</code> [Qt(TM)-options] [KDE-options] <i>file</i></dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>makekdewidgets</code></p>
<dd>builds Qt(TM) widget plugins from an ini style description file.</dd>
<h2>OPTIONS</h2>
<p> <code>Arguments:</code> </p>
<p> <i>file</i></p>
<dl>
<dd> Input file</dd></dl>
<p> <code>Options:</code> </p>
<p> <code>-o &lt;file&gt;</code></p>
<dl>
<dd> Output file</dd></dl>
<p> <code>-n &lt;plugin name&gt;</code></p>
<dl>
<dd> Name of the plugin class to generate [WidgetsPlugin]</dd></dl>
<p> <code>-g &lt;group&gt;</code></p>
<dl>
<dd> Default widget group name to display in designer [Custom]</dd></dl>
<p> <code>-p &lt;pixmap dir&gt;</code></p>
<dl>
<dd> Embed pixmaps from a source directory</dd></dl>
<p> <code>Generic options:</code> </p>
<p> <code>--help</code></p>
<dl>
<dd> Show help about options</dd></dl>
<p> <code>--help-qt</code></p>
<dl>
<dd> Show Qt(TM) specific options</dd></dl>
<p> <code>--help-kde</code></p>
<dl>
<dd> Show KDE specific options</dd></dl>
<p> <code>--help-all</code></p>
<dl>
<dd> Show all options</dd></dl>
<p> <code>--author</code></p>
<dl>
<dd> Show author information</dd></dl>
<p> <code>-v, --version</code></p>
<dl>
<dd> Show version information</dd></dl>
<p> <code>--license</code></p>
<dl>
<dd> Show license information</dd></dl>
<p> <code>KDE Options:</code> </p>
<p> <code>--caption &lt;caption&gt;</code></p>
<dl>
<dd> Use &#8216;caption&#8217; as name in the titlebar</dd></dl>
<p> <code>--icon &lt;icon&gt;</code></p>
<dl>
<dd> Use &#8216;icon&#8217; as the application icon</dd></dl>
<p> <code>--miniicon &lt;icon&gt;</code></p>
<dl>
<dd> Use &#8216;icon&#8217; as the application icon</dd></dl>
<p> <code>--config &lt;filename&gt;</code></p>
<dl>
<dd> Use alternative configuration file</dd></dl>
<p> <code>--dcopserver &lt;server&gt;</code></p>
<dl>
<dd> Use the DCOP server specified by &#8216;server&#8217;</dd></dl>
<p> <code>--nocrashhandler</code></p>
<dl>
<dd> Disable crash handler to get core dumps</dd></dl>
<p> <code>--waitforwm</code></p>
<dl>
<dd> Waits for a WM_NET compatible windowmanager</dd></dl>
<p> <code>--style &lt;style&gt;</code></p>
<dl>
<dd> Sets the application GUI style</dd></dl>
<p> <code>--geometry &lt;geometry&gt;</code></p>
<dl>
<dd> Sets the client geometry of the main widget &#8211; see man X for the argument format</dd></dl>
<p> <code>Qt(TM) options:</code> </p>
<p> <code>--display &lt;displayname&gt;</code></p>
<dl>
<dd> Use the X-server display &#8216;displayname&#8217;</dd></dl>
<p> <code>--session &lt;sessionId&gt;</code></p>
<dl>
<dd> Restore the application for the given &#8216;sessionId&#8217;</dd></dl>
<p> <code>--cmap</code></p>
<dl>
<dd> Causes the application to install a private color map on an 8-bit display</dd></dl>
<p> <code>--ncols &lt;count&gt;</code></p>
<dl>
<dd> Limits the number of colors allocated in the color cube on an 8-bit display, if the application is using the QApplication::ManyColor color specification</dd></dl>
<p> <code>--nograb</code></p>
<dl>
<dd> Tells Qt(TM) to never grab the mouse or the keyboard</dd></dl>
<p> <code>--sync</code></p>
<dl>
<dd> Switches to synchronous mode for debugging</dd></dl>
<p> <code>--fn, --font &lt;fontname&gt;</code></p>
<dl>
<dd> Defines the application font</dd></dl>
<p> <code>--bg, --background &lt;color&gt;</code></p>
<dl>
<dd> Sets the default background color and an application palette (light and dark shades are calculated)</dd></dl>
<p> <code>--fg, --foreground &lt;color&gt;</code></p>
<dl>
<dd> Sets the default foreground color</dd></dl>
<p> <code>--btn, --button &lt;color&gt;</code></p>
<dl>
<dd> Sets the default button color</dd></dl>
<p> <code>--name &lt;name&gt;</code></p>
<dl>
<dd> Sets the application name</dd></dl>
<p> <code>--title &lt;title&gt;</code></p>
<dl>
<dd> Sets the application title (caption)</dd></dl>
<p> <code>--visual TrueColor</code></p>
<dl>
<dd> Forces the application to use a TrueColor visual on an 8-bit display</dd></dl>
<p> <code>--inputstyle &lt;inputstyle&gt;</code></p>
<dl>
<dd> Sets XIM (X Input Method) input style. Possible values are onthespot, overthespot, offthespot, and root</dd></dl>
<p> <code>--im &lt;XIM server&gt;</code></p>
<dl>
<dd> Sets XIM server</dd></dl>
<p> <code>--noxim</code></p>
<dl>
<dd> Disable XIM</dd></dl>
<p> <code>--reverse</code></p>
<dl>
<dd> Mirrors the whole layout of widgets</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a rel="nofollow" href="http://developer.kde.org">http://developer.kde.org</a></code></p>
<dl>
<dd> KDE Developer&#8217;s Corner website</dd></dl>
<h2>BUGS</h2>
<p> Please use m[blue]<code>bugs.kde.org</code>m[][1] to report bugs, do not mail the authors directly.</p>
<h2>AUTHOR</h2>
<p> <code>Ian Reinhart Geiser</code> &lt;geiseri [at] kde.org&gt;</p>
<dl>
<dd> Author.</dd></dl>
<h2>NOTES</h2>
<dl>
<dt> 1.</dt>
<dd> bugs.kde.org</dd>
<dl>
<dd> <a rel="nofollow" href="http://bugs.kde.org">http://bugs.kde.org</a></dd></dl>
</dl>
