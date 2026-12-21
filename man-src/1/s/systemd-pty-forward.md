---
title: "systemd-pty-forward(1)"
name: "systemd-pty-forward"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-pty-forward/"
description: "systemd-pty-forward – Run a command with a custom terminal background color or title"
---

<p>systemd-pty-forward – Run a command with a custom terminal background color or title</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-pty-forward [OPTIONS...] {COMMAND}</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-pty-forward</b> can be used to run a command with a custom terminal background color or title.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--background=</b><b></b><i>COLOR</i></p>
<p>Change the terminal background color to the specified ANSI color as long as the command runs. The color specified should be an ANSI X3.64 SGR background color, i.e. strings such as &quot;40&quot;, &quot;41&quot;, ..., &quot;47&quot;, &quot;48;2;...&quot;, &quot;48;5;...&quot;. See <b>ANSI Escape Code (Wikipedia)</b>[1] for details.</p><p>Example: &quot;--background=44&quot; for a blue background.</p>
<p>Added in version 258.</p> <p><b>--title=</b><b></b><i>TITLE</i></p>
<p>Change the terminal title to the specified string as long as the command runs.</p><p>Added in version 258.</p> <p><b>--quiet</b>, <b>-q</b></p>
<p>Suppresses additional informational output while running.</p><p>Added in version 258.</p> <p><b>--read-only</b></p>
<p>Do not accept any user input on standard input.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>ANSI Escape Code (Wikipedia)</dd>
</dl>
<p>https://en.wikipedia.org/wiki/ANSI_escape_code#SGR_(Select_Graphic_Rendition)_parameters</p>
