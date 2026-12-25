---
title: "alacritty-msg(1)"
name: "alacritty-msg"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alacritty-msg/"
description: "alacritty-msg – Send messages to Alacritty."
---

<p>alacritty-msg – Send messages to Alacritty.</p> <h2>SYNOPSIS</h2>
<pre><code>This command communicates with running Alacritty instances through
    a socket, making it possible to control Alacritty without directly accessing
    it.</code></pre><h2>OPTIONS</h2>
<p><b>-s, --socket</b> <i>&lt;SOCKET&gt;</i></p>

<p>Path for IPC socket communication.</p> <h2>MESSAGES</h2>
<p><b>create-window</b></p>

<p>Create a new window in the same Alacritty process.</p><p><b>FLAGS</b></p>
<p><b>--hold</b></p>
<p>Remain open after child process exits.</p> <p><b>OPTIONS</b></p>
<p><b>--working-directory</b> <i>&lt;WORKING_DIRECTORY&gt;</i></p>
<p>Start the shell in the specified working directory.</p>
<p><b>-T, --title</b> <i>&lt;TITLE&gt;</i></p>

<p>Defines the window title.</p><p>Default: <i>Alacritty</i></p> <p><b>--class</b> <i>&lt;GENERAL&gt;</i> | <i>&lt;GENERAL&gt;</i>,<i>&lt;INSTANCE&gt;</i></p>

<p>Defines window class/app_id on X11/Wayland.</p><p>Default: <i>Alacritty,Alacritty</i></p> <p><b>-o, --option</b> <i>&lt;OPTION&gt;...</i></p>

<p>Override configuration file options.</p><p>Example: <i>alacritty msg create-window -o 'cursor.style=&quot;Beam&quot;'</i></p> <p><b>-e, --command</b> <i>&lt;COMMAND&gt;...</i></p>

<p>Command and args to execute (must be last argument).</p> <p><b>config</b></p>

<p>Update the Alacritty configuration.</p><p><b>ARGS</b></p>
<p><b>&lt;CONFIG_OPTIONS&gt;...</b></p>
<p>Configuration file options.</p><p>Example: <i>alacritty msg config 'cursor.style=&quot;Beam&quot;'</i></p> <p><b>FLAGS</b></p>
<p><b>-r, --reset</b></p>
<p>Clear all runtime configuration changes.</p> <p><b>OPTIONS</b></p>
<p><b>-w, --window-id</b> <i>&lt;WINDOW_ID&gt;</i></p>
<p>Window ID for the new config.</p><p>Use <i>-1</i> to apply this change to all windows.</p>
<p>Default: <i>$ALACRITTY_WINDOW_ID</i></p> <p><b>get-config</b></p>

<p>Read runtime Alacritty configuration.</p><p><b>OPTIONS</b></p>
<p><b>-w, --window-id</b> <i>&lt;WINDOW_ID&gt;</i></p>
<p>Window ID for the config request.</p><p>Use <i>-1</i> to get the global config.</p>
<p>Default: <i>$ALACRITTY_WINDOW_ID</i></p> <h2>SEE ALSO</h2>
<p><b>alacritty</b>(1), <b>alacritty</b>(5), <b>alacritty-bindings</b>(5)</p> <h2>BUGS</h2>
<p>Found a bug? Please report it at <i>https://github.com/alacritty/alacritty/issues</i>.</p> <h2>MAINTAINERS</h2>
<ul> <li>Christian Duerr &lt;contact@christianduerr.com&gt;</li> <li>Kirill Chibisov &lt;contact@kchibisov.com&gt;</li>
</ul>
