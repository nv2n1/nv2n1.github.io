---

title: "shotwell(1)"
name: "shotwell"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shotwell/"
description: "shotwell – Digital photo manager"
---

<p> shotwell &#8211; Digital photo manager</p>
<h2>SYNOPSIS</h2>
<p> <code>shotwell </code>[<i>OPTION</i>]&#8230; [<i>FILE</i>] </p>
<h2>DESCRIPTION</h2>
<p> Shotwell is a digital photo organizer designed for the GNOME desktop environment. It allows you to import photos from disk or camera, organize them in various ways, view them in full-window or fullscreen mode, and export them to share with others. </p>
<h2>OPTIONS</h2>
<p> <code>-h, --help</code> Show help options </p>
<p> <code>-d, --datadir=DIRECTORY</code></p>
<dl>
<dd> Path to Shotwell&#8217;s private data</dd></dl>
<p> <code>--no-runtime-monitoring</code></p>
<dl>
<dd> Do not monitor library directory at runtime for changes</dd></dl>
<p> <code>-f, --fullscreen</code></p>
<dl>
<dd> Open the viewer mode in fullscreen. Has no effect in library mode.</dd></dl>
<p> <code>--no-startup-progress</code></p>
<dl>
<dd> Don&#8217;t display startup progress meter</dd></dl>
<p> <code>-V, --version</code></p>
<dl>
<dd> Show the application&#8217;s version</dd></dl>
<p> <code>--display=DISPLAY</code></p>
<dl>
<dd> X display to use</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>shotwell</p>
<dl>
<dd> </code>Opens Shotwell with the user&#8217;s library.</dd></dl>
<p> <code>shotwell </code><i>FILE</p>
<dl>
<dd> </i>Opens an image file for direct editing. File is not imported into library and unsaved changes are lost on close.</dd></dl>
<h2>NOTES</h2>
<p> Shotwell homepage: <a rel="nofollow" href="https://wiki.gnome.org/Apps/Shotwell">https://wiki.gnome.org/Apps/Shotwell</a> </p>
<p> Report bugs: <a rel="nofollow" href="https://bugzilla.gnome.org/enter_bug.cgi?product=Shotwell">https://bugzilla.gnome.org/enter_bug.cgi?product=Shotwell</a> </p>
<h2>AUTHOR</h2>
<p> This manual page was written by Jim Nelson jim [at] yorba.org and Allison Barlow allison [at] yorba.org. </p>
