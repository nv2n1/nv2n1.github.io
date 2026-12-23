---

title: "x-terminal-emulator(1)"
name: "x-terminal-emulator"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x-terminal-emulator/"
description: "Alacritty – A fast, cross-platform, OpenGL terminal emulator."
---

<p>Alacritty – A fast, cross-platform, OpenGL terminal emulator.</p> <h2>SYNOPSIS</h2>
<pre><code>Alacritty is a modern terminal emulator that comes with sensible
    defaults, but allows for extensive configuration. By integrating with other
    applications, rather than reimplementing their functionality, it manages to
    provide a flexible set of features with high performance.</code></pre><h2>FLAGS</h2>
<p><b>-h, --help</b></p>

<p>Prints help information.</p>
<p><b>--hold</b></p>

<p>Remain open after child process exits.</p>
<p><b>--daemon</b></p>

<p>Do not spawn an initial window.</p>
<p><b>--print-events</b></p>

<p>Print all events to STDOUT.</p>
<p><b>-q</b></p>

<p>Reduces the level of verbosity (the min level is <b>-qq</b>).</p>
<p><b>--ref-test</b></p>

<p>Generates ref test</p>
<p><b>-v</b></p>

<p>Increases the level of verbosity (the max level is <b>-vvv</b>).</p>
<p><b>-V, --version</b></p>

<p>Prints version information.</p> <h2>OPTIONS</h2>
<p><b>--class</b> <i>&lt;GENERAL&gt;</i> | <i>&lt;GENERAL&gt;</i>,<i>&lt;INSTANCE&gt;</i></p>

<p>Defines the window class hint on Linux.</p><p>When only the general class is passed, instance will be set to the same value.</p>
<p>On Wayland the general class sets the <i>app_id</i>, while the instance class is ignored.</p>
<p>Default: <i>Alacritty,Alacritty</i></p> <p><b>-e, --command</b> <i>&lt;COMMAND&gt;...</i></p>

<p>Command and args to execute (must be last argument).</p>
<p><b>--config-file</b> <i>&lt;CONFIG_FILE&gt;</i></p>

<p>Specify alternative configuration file.</p><p>Alacritty doesn't create the config file for you, but it looks for one in the following locations on UNIX systems:</p>
 <dl> 
<dt>1.</dt> 
<dd><i>$XDG_CONFIG_HOME/alacritty/alacritty.toml</i></dd> 
<dt>2.</dt> 
<dd><i>$XDG_CONFIG_HOME/alacritty.toml</i></dd> 
<dt>3.</dt> 
<dd><i>$HOME/.config/alacritty/alacritty.toml</i></dd> 
<dt>4.</dt> 
<dd><i>$HOME/.alacritty.toml</i></dd> 
<dt>5.</dt> 
<dd><i>/etc/alacritty/alacritty.toml</i></dd>
</dl> <p>On Windows, the config file will be looked for in:</p>
 <dl> 
<dt>1.</dt> 
<dd><i>%APPDATA%\alacritty\alacritty.toml</i></dd>
</dl> <p><b>--embed</b> <i>&lt;PARENT&gt;</i></p>

<p>X11 window ID to embed Alacritty within (decimal or hexadecimal with <i>0x</i> prefix).</p>
<p><b>-o, --option</b> <i>&lt;OPTION&gt;...</i></p>

<p>Override configuration file options.</p><p>Example: <i>alacritty -o 'cursor.style=&quot;Beam&quot;'</i></p> <p><b>--socket</b> <i>&lt;SOCKET&gt;</i></p>

<p>Path for IPC socket creation.</p>
<p><b>-T, --title</b> <i>&lt;TITLE&gt;</i></p>

<p>Defines the window title.</p><p>Default: <i>Alacritty</i></p> <p><b>--working-directory</b> <i>&lt;WORKING_DIRECTORY&gt;</i></p>

<p>Start the shell in the specified working directory.</p> <h2>SUBCOMMANDS</h2>
<p><b>msg</b></p>

<p>Send IPC socket messages (see <b>alacritty-msg</b>(1)).</p>
<p><b>migrate</b></p>

<p>Migrate the configuration file.</p><p><b>-c, --config-file</b> <i>&lt;CONFIG_FILE&gt;</i></p>

<p>Path to the configuration file.</p>
<p><b>-d, --dry-run</b></p>

<p>Only output TOML config to STDOUT.</p>
<p><b>-i, --skip-imports</b></p>

<p>Do not recurse over imports.</p>
<p><b>--skip-renames</b></p>

<p>Do not move renamed fields to their new location.</p>
<p><b>-s, --silent</b></p>

<p>Do not output to STDOUT.</p>
<p><b>-h, --help</b></p>

<p>Print help information.</p> <h2>SEE ALSO</h2>
<p><b>alacritty-msg</b>(1), <b>alacritty</b>(5), <b>alacritty-bindings</b>(5)</p> <h2>BUGS</h2>
<p>Found a bug? Please report it at <i>https://github.com/alacritty/alacritty/issues</i>.</p> <h2>MAINTAINERS</h2>
<ul> <li>Christian Duerr &lt;contact@christianduerr.com&gt;</li> <li>Kirill Chibisov &lt;contact@kchibisov.com&gt;</li>
</ul>
