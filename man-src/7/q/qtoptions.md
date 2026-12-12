---
title: "qtoptions(7)"
name: "qtoptions"
section: "7"
letter: "q"
url: "/docs/linux/man/7-qtoptions/"
description: "qtoptions – Common commandline options for all applications based on the Qt toolkit"
---

<p>qtoptions &#8211; Common commandline options for all applications based on the Qt toolkit</p>
<h2>Synopsis</h2>
<dl>
<dt> <i>Qt application</i> [Qt Generic Options]</dt></dl>
<h2>Options</h2>
<dd>The following options apply to all Qt(TM) applications: </dd>
<p> <code>--display</code> <i>displayname</i></p>
<dl>
<dd>Use the X-server display <i>displayname</i>.</dd></dl>
<p> <code>--session</code> <i>sessionId</i></p>
<dl>
<dd>Restore the application for the given <i>sessionId</i>.</dd></dl>
<p> <code>--cmap</code></p>
<dl>
<dd>Causes the application to install a private color map on an 8-bit display.</dd></dl>
<p> <code>--ncols</code> <i>count</i></p>
<dl>
<dd>Limits the number of colors allocated in the color cube on an 8-bit display, if the application is using the QApplication::ManyColor color specification.</dd></dl>
<p> <code>--nograb</code></p>
<dl>
<dd>Tells Qt(TM) to never grab the mouse or the keyboard.</dd></dl>
<p> <code>--dograb</code></p>
<dl>
<dd>Running under a debugger can cause an implicit <code>--nograb</code>, use <code>--dograb</code> to override.</dd></dl>
<p> <code>--sync</code></p>
<dl>
<dd>Switches to synchronous mode for debugging.</dd></dl>
<p> <code>--fn</code>,<code>--font</code> <i>fontname</i></p>
<dl>
<dd>Defines the application font.</dd></dl>
<p> <code>--bg</code>,<code>--background</code> <i>color</i></p>
<dl>
<dd>Sets the default background color and an application palette (light and dark shades are calculated).</dd></dl>
<p> <code>--fg</code>,<code>--foreground</code> <i>color</i></p>
<dl>
<dd>Sets the default foreground color</dd></dl>
<p> <code>--btn</code>,<code>--button</code> <i>color</i></p>
<dl>
<dd>Sets the default button color.</dd></dl>
<p> <code>--name</code> <i>name</i></p>
<dl>
<dd>Sets the application name.</dd></dl>
<p> <code>--title</code> <i>title</i></p>
<dl>
<dd>Sets the application title (caption).</dd></dl>
<p> <code>--visual</code> <i>TrueColor</i></p>
<dl>
<dd>Forces the application to use a <i>TrueColor</i> visual on an 8-bit display.</dd></dl>
<p> <code>--inputstyle</code> <i>inputstyle</i></p>
<dl>
<dd>Sets XIM (X Input Method) input style. Possible values are <i>onthespot</i>, <i>overthespot</i>, <i>offthespot</i> and <i>root</i>.</dd></dl>
<p> <code>--im</code> <i>XIM server</i></p>
<dl>
<dd>Set XIM server.</dd></dl>
<p> <code>--noxim</code></p>
<dl>
<dd>Disable XIM</dd></dl>
<p> <code>--reverse</code></p>
<dl>
<dd>mirrors the whole layout of widgets</dd></dl>
<p> <code>--stylesheet</code> <i>file.qss</i></p>
<dl>
<dd>applies the Qt stylesheet to the application widgets</dd></dl>
<h2>See Also</h2>
<p><i><a href="/docs/linux/man/7-kdeoptions/">kdeoptions</a></i>(7)</p>
<h2>Authors</h2>
<p>Man page written by Lauri Watts&lt;lauri [at] kde.org&gt;</p>
<h2>Author</h2>
<p><code>Lauri Watts</code> &lt;lauri [at] kde.org&gt;</p>
<dl>
<dd>Author.</dd></dl>
