---

title: "guake(1)"
name: "guake"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guake/"
description: "guake — A drop-down terminal for GNOME environment."
---

<p> guake &#8212; A drop-down terminal for GNOME environment.</p>
<h2>SYNOPSIS</h2>
<p> <code>guake</code> [<code>-h, --help</code>] [<code>-p, --preferences</code>] [<code>-a, --about</code>] [<code>-q, --quit</code>] [<code>-f, --fullscreen</code>] [<code>-t, --toggle-visiblity</code>] [<code>--show</code>] [<code>--hide</code>] [<code>-s, --select-tab</code>] [<code>-g, --selected-tab</code>] [<code>-e, --execute-command</code>] [<code>-t, --tab-index</code>] [<code>--bgcolor</code>] [<code>--fgcolor</code>] [<code>-r, --rename-current-tab</code>]</p>
<h2>DESCRIPTION</h2>
<p> Guake is a drop-down terminal for GNOME and any other desktop. It aims to provide a quick-access terminal, that show/hide on screen with a simple key pressing. </p>
<h2>OPTIONS</h2>
<p> <code>-h, --help</code> Show summary of options.</p>
<dl>
<dt><code>-t, --toggle-visibility</code></dt>
<dd> Toggle the visibility of guake</dd>
<dt><code>--show</code></dt>
<dd> Display the main window</dd>
<dt><code>--hide</code></dt>
<dd> Hide the main window</dd>
<dt><code>-p, --preferences</code></dt>
<dd> Shows the preferences window of guake</dd>
<dt><code>-a, --about</code></dt>
<dd> Shows the about window of guake</dd>
<dt><code>-n, --new-tab</code></dt>
<dd> Create a new tab in Guake</dd>
<dt><code>-s, --select-tab</code></dt>
<dd> Select a tab given its 0-based index</dd>
<dt><code>-g, --selected-tab</code></dt>
<dd> Return the index of the current tab</dd>
<dt><code>-e, --execute-command</code></dt>
<dd> Execute a command in the selected tab</dd>
<dt><code>-i, --tab-index</code></dt>
<dd> Specify which tab to rename. Default is 0.</dd>
<dt><code>--bgcolor</code></dt>
<dd> Set the hexadecimal (#rrggbb) background color of the selected tab.</dd>
<dt><code>--fgcolor</code></dt>
<dd> Set the hexadecimal (#rrggbb) foreground color of the selected tab</dd>
<dt><code>--rename-tab</code></dt>
<dd> Rename the specified tab. Reset to default if TITLE is a single dash &quot;-&quot;.</dd>
<dt><code>-r, --rename-current-tab</code></dt>
<dd> Rename the current tab. Reset to default if TITLE is a single dash &quot;-&quot;.</dd>
<dt><code>-q, --quit</code></dt>
<dd> Closes the current running guake</dd></dl>
<h2>AUTHOR</h2>
<p> guake was originally written by &lt;gabriel [at] guake-terminal.org&gt; </p>
<p> This manual page was written by Gabriel Falcao Goncalves de Moura &lt;gabriel [at] guake-terminal.org&gt;, for the Debian project (but may be used by others). </p>
