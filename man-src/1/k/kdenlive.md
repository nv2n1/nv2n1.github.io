---

title: "kdenlive(1)"
name: "kdenlive"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kdenlive/"
description: "kdenlive – An open source non-linear video editor."
---

<p>kdenlive – An open source non-linear video editor.</p> <h2>SYNOPSIS</h2>
<pre><code>kdenlive [Qt-options] [KDE-options] [options] [file]</code></pre><h2>DESCRIPTION</h2>
<p>Kdenlive is an open source non-linear video editor which supports a large number of formats for editing. It relies on several other open source projects, such as FFmpeg and MLT video framework.</p> <h2>OPTIONS</h2> <h3>Arguments:</h3>
<dl> 
<dt><b>file</b></dt> 
<dd>Document to open</dd>
</dl> <h3>Options:</h3>
<dl> 
<dt><b>--mlt-path &lt;path&gt;</b></dt> 
<dd>Set the path for MLT environment</dd> 
<dt><b>--mlt-log &lt;verbose/debug&gt;</b></dt> 
<dd>Set MLT log level</dd>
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
<dt><b>--qwindowtitle &lt;caption&gt;</b></dt> 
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
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>KDENLIVE_RENDER_LOG</b></dt> 
<dd>If $<b>KDENLIVE_RENDER_LOG</b> is set, a log will be written to /tmp/kdenlive_render.log.XXXXXXXX, that contains information about the result of calling melt, ffmpeg, etc. This can be used for debugging.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kdenlive_render/">kdenlive_render</a></b>(1). Please see the homepage at <b>https://www.kdenlive.org/</b></p> <h2>AUTHORS</h2>
<pre>Jean-Baptiste Mardelle &lt;jb@kdenlive.org&gt;</pre>
