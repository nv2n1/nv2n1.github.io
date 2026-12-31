---

title: "gtk-launch(1)"
name: "gtk-launch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk-launch/"
description: "gtk-launch – Launch an application"
---

<p>gtk-launch – Launch an application</p> <h2>SYNOPSIS</h2>
<pre><code>gtk-launch [OPTION...] APPLICATION [URI...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gtk-launch</b> launches an application using the given name. The application is started with proper startup notification on a default display, unless specified otherwise.</p>
<p><b>gtk-launch</b> takes at least one argument, the name of the application to launch. The name should match application desktop file name, as residing in /usr/share/application, with or without the '.desktop' suffix.</p>
<p>If called with more than one argument, the rest of them besides the application name are considered URI locations and are passed as arguments to the launched application.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-?</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p>
<p><b>--version</b></p>
<p>Prints the program version and exits.</p>
