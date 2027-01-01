---

title: "shotwell(1)"
name: "shotwell"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shotwell/"
description: "shotwell – Digital photo manager"
---

<p>shotwell – Digital photo manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>shotwell [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Shotwell is a digital photo organizer designed for the GNOME desktop environment. It allows you to import photos from disk or camera, organize them in various ways, view them in full-window or fullscreen mode, and export them to share with others.</p>
 <h2>OPTIONS</h2>
<p><b>-h, --help</b> Show help options</p>
<p><b>-d, --datadir=FOLDER</b></p>
<p>Path to Shotwell's private data. Using -d stand-alone without --profile --create is considered deprecated and should not be used anymore.</p>
<p><b>--no-runtime-monitoring</b></p>
<p>Do not monitor library folder at runtime for changes</p>
<p><b>-f, --fullscreen</b></p>
<p>Open the viewer mode in fullscreen. Has no effect in library mode.</p>
<p><b>--no-startup-progress</b></p>
<p>Don't display startup progress meter</p>
<p><b>-V, --version</b></p>
<p>Show the application's version</p>
<p><b>--display=DISPLAY</b></p>
<p>X display to use</p>
<p><b>-p, --show-metadata</b></p>
<p>Dump all Exif, IPTC and XMP metadata of FILE</p>
<p><b>-i, --profile=PROFILE</b></p>
<p>Start shotwell with a different profile. A profile consists of a set of settings and a new private data dir. The data dir can be overriden by secifying --datadir as well.</p>
<p><b>-l, --list-profiles</b></p>
<p>Show the available profiles</p>
<p><b>-b, --profile-browser</b></p>
<p>Show the available profiles in a dialog, with managing capabilities and the ability to start Shotwell with a specific profile by double-clicking.</p> <h2>EXAMPLES</h2>
<p><b>shotwell</b></p>
<p>Opens Shotwell with the user's library.</p>
<p><b>shotwell </b><i>FILE</i></p>
<p>Opens an image file for direct editing. File is not imported into library and unsaved changes are lost on close.</p>
<p><b>shotwell --profile=&quot;Development environment&quot;</b></p>
<p>Opens shotwell using the profile named &quot;Development environment&quot;.</p>
 <h2>NOTES</h2>
<p>Shotwell homepage: https://wiki.gnome.org/Apps/Shotwell</p>
<p>Report bugs: https://gitlab.gnome.org/GNOME/shotwell/issues</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Jim Nelson jim@yorba.org and Allison Barlow allison@yorba.org.</p>
