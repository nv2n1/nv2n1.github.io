---

title: "xine-bugreport(1)"
name: "xine-bugreport"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xine-bugreport/"
description: "xine-check – a checker for the xine video player"
---

<p>xine-check – a checker for the xine video player</p>
 <h2>SYNOPSIS</h2>
<pre><code>xine-check [-q] [-v] [-B] [-b]
xine-bugreport [-q] [-v] [-B]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page explains the xine-checker program. <b>xine-check</b> is a program, which tests the xine video player installation for common problems.</p>
<p>If you experience any problem with or while running <b>xine</b>, running <b>xine-check</b> might provide useful hints for problem tracking.</p>
<p><b>xine-check</b> tests the operating system settings, installation of plugins, CD/DVD drive settings and video support parameters.</p>
<p>If run as <b>xine-bugreport,</b> it will produce a terse system description and guide you through the process of reporting a bug. This is the preferred way to report xine bugs, as it's easier for you and provides the developers with a more complete bugreport.</p>
 <h2>OPTIONS</h2>
<p>The program follows usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options are included below. For a complete description, see <i>README</i> and <i>FAQ</i> in <i>/usr/share/doc/xine-ui</i> or on the xine home page.</p>
<dl> 
<dt>-h, --help</dt> 
<dd>Show summary of options and version number.</dd>
</dl>
<p>The remaining options, labelled <b>XINE-CHECK options:</b> when listed with &quot;xine-check --help&quot;, are explained here.</p>
<dl> 
<dt>-q, --quiet</dt> 
<dd>Only give a single one-line messages, even if problems are found. Normally <b>xine-check</b> provides hints for every problem found to help solve the problem.</dd> 
<dt>-v, --verbose</dt> 
<dd>Enable extended output describing each check in detail, which produces a kind of frequently asked questions (FAQ) list.</dd> 
<dt>-B, --batch</dt> 
<dd>Turn off pause after long messages. Normally <b>xine-check</b> waits for confirmation after a problem was found or a long message was printed.</dd> 
<dt>-b, --bug</dt> 
<dd>Produce a bug report. This is the same as calling <b>xine-bugreport</b> directly.  </dd>
</dl> <h2>BUGS</h2>
<p>none, of course ;-) Well, there are surely a few of those. You can probably best ask for support (and report bugs) on our mailing list at &lt;xine-user@lists.sf.net&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xine/">xine</a></b>(1), <b><a href="/docs/linux/man/1-aaxine/">aaxine</a></b>(1), <b>xine-lib</b>(3), <a href="http://www.xine-project.org/"><b>http://www.xine-project.org/</b></a></p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Philipp Hahn &lt;pmhahn@users.sf.net&gt; for the xine project.</p>
 <h2>COPYRIGHT NOTICE</h2>
<p>Copyright © 2002 Siggi Langauf</p>
