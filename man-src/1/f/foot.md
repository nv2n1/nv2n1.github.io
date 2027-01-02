---
title: "foot(1)"
name: "foot"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foot/"
description: "foot – Wayland terminal emulator"
---

<p>foot – Wayland terminal emulator</p> <h2>SYNOPSIS</h2>
<p>foot [OPTIONS] foot [OPTIONS] &lt;command&gt; [COMMAND OPTIONS]</p><p>All trailing (non-option) arguments are treated as a command, and its arguments, to execute (instead of the default shell).</p><h2>DESCRIPTION</h2>
<p><b>foot</b> is a Wayland terminal emulator. Running it without arguments will start a new terminal window with your default shell.</p>
<p>You can override the default shell by appending a custom command to the foot command line</p>

<p><b>foot htop</b></p> <h2>OPTIONS</h2>
<p><b>-c</b>,<b>--config</b>=<i>PATH</i></p>
<p>Path to configuration file, see <b>foot.ini</b>(5) for details.</p><p>The configuration file is automatically passed to new terminals spawned via <b>spawn-terminal</b> (see <b>foot.ini</b>(5)).</p> <p><b>-C</b>,<b>--check-config</b></p>
<p>Verify configuration and then exit with 0 if ok, otherwise exit with 230 (see <b>EXIT STATUS</b>).</p>
<p><b>-o</b>,<b>--override</b>=[<i>SECTION</i>.]<i>KEY</i>=<i>VALUE</i></p>
<p>Override an option set in the configuration file. If <i>SECTION</i> is not given, defaults to <i>main</i>.</p>
<p><b>-f</b>,<b>--font</b>=<i>FONT</i></p>
<p>Comma separated list of fonts to use, in fontconfig format (see <b>FONT FORMAT</b>).</p><p>The first font is the primary font. The remaining fonts are fallback fonts that will be used whenever a glyph cannot be found in the primary font.</p>
<p>The fallback fonts are searched in the order they appear. If a glyph cannot be found in any of the fallback fonts, the dynamic fallback list from fontconfig (for the primary font) is searched.</p>
<p>Default: <i>monospace</i>.</p> <p><b>-w</b>,<b>--window-size-pixels</b>=<i>WIDTHxHEIGHT</i></p>
<p>Set initial window width and height, in pixels. Default: <i>700x500</i>.</p>
<p><b>-W</b>,<b>--window-size-chars</b>=<i>WIDTHxHEIGHT</i></p>
<p>Set initial window width and height, in characters. Default: <i>not set</i>.</p>
<p><b>-t</b>,<b>--term</b>=<i>TERM</i></p>
<p>Value to set the environment variable <b>TERM</b> to (see <b>TERMINFO</b> and <b>ENVIRONMENT</b>). Default: <i>foot</i>.</p>
<p><b>-T</b>,<b>--title</b>=<i>TITLE</i></p>
<p>Initial window title. Default: <i>foot</i>.</p>
<p><b>-a</b>,<b>--app-id</b>=<i>ID</i></p>
<p>Value to set the <b>app-id</b> property on the Wayland window to. Default: <i>foot</i> (normal mode), or <i>footclient</i> (server mode).</p>
<p><b>toplevel-tag</b>=<i>TAG</i></p>
<p>Value to set the <b>toplevel-tag</b> property on the Wayland window to. The compositor can use this value for session management, window rules etc. Default: <i>not set</i></p>
<p><b>-m</b>,<b>--maximized</b></p>
<p>Start in maximized mode. If both <b>--maximized</b> and <b>--fullscreen</b> are specified, the <i>last</i> one takes precedence.</p>
<p><b>-F</b>,<b>--fullscreen</b></p>
<p>Start in fullscreen mode. If both <b>--maximized</b> and <b>--fullscreen</b> are specified, the <i>last</i> one takes precedence.</p>
<p><b>-L</b>,<b>--login-shell</b></p>
<p>Start a login shell, by prepending a '-' to argv[0].</p>
<p><b>--pty</b></p>
<p>Display an existing pty instead of creating one. This is useful for interacting with VM consoles.</p><p>This option is not currently supported in combination with <b>-s</b>,<b>--server</b>.</p> <p><b>-D</b>,<b>--working-directory</b>=<i>DIR</i></p>
<p>Initial working directory for the client application. Default: <i>CWD of foot</i>.</p>
<p><b>-s</b>,<b>--server</b>[=<i>PATH</i>|<i>FD</i>]</p>
<p>Run as a server. In this mode, a single foot instance hosts multiple terminals (windows). Use <b>footclient</b>(1) to launch new terminals.</p><p>This saves some memory since for example fonts and glyph caches can be shared between the terminals.</p>
<p>It also saves upstart time since the config has already been loaded and parsed, and most importantly, fonts have already been loaded (and their glyph caches are likely to already have been populated).</p>
<p>Each terminal will have its own rendering threads, but all Wayland communication, as well as input/output to the shell, is multiplexed in the main thread. Thus, this mode might result in slightly worse performance when multiple terminals are under heavy load.</p>
<p>Also be aware that should one terminal crash, it will take all the others with it.</p>
<p>The default path is <b>$XDG_RUNTIME_DIR/foot-$WAYLAND_DISPLAY.sock</b>.</p>
<p>If <b>$XDG_RUNTIME_DIR</b> is not set, the default path is instead <b>/tmp/foot.sock</b>.</p>
<p>If <b>$XDG_RUNTIME_DIR</b> is set, but <b>$WAYLAND_DISPLAY</b> is not, the default path is <b>$XDG_RUNTIME_DIR/foot.sock</b>.</p>
<p>Note that if you change the default, you will also need to use the <b>--server-socket</b> option in <b>footclient</b>(1) and point it to your custom socket path.</p>
<p>If the argument is a number, foot will interpret it as the file descriptor of a socket provided by a supervision daemon (such as systemd or s6), and use that socket as it's own.</p>
<p>Two systemd units (foot-server.{service,socket}) are provided to use that feature with systemd. To use socket activation, only enable the socket unit.</p>
<p>Note that starting <b>foot --server</b> as a systemd service will use the environment of the systemd user instance; thus, you'll need to import <b>$WAYLAND_DISPLAY</b> in it using <b>systemctl --user</b> <b>import-environment WAYLAND_DISPLAY</b>.</p> <p><b>-H</b>,<b>--hold</b></p>
<p>Remain open after child process exits.</p>
<p><b>-p</b>,<b>--print-pid</b>=<i>FILE</i>|<i>FD</i></p>
<p>Print PID to this file, or FD, when successfully started. The file (or FD) is closed immediately after writing the PID. When a <i>FILE</i> as been specified, the file is unlinked at exit.</p><p>This option can only be used in combination with <b>-s</b>,<b>--server</b>.</p> <p><b>-d</b>,<b>--log-level</b>={<b>info</b>,<b>warning</b>,<b>error</b>,<b>none</b>}</p>
<p>Log level, used both for log output on stderr as well as syslog. Default: <i>warning</i>.</p>
<p><b>-l</b>,<b>--log-colorize</b>=[{<b>never</b>,<b>always</b>,<b>auto</b>}]</p>
<p>Enables or disables colorization of log output on stderr. Default: <i>auto</i>.</p>
<p><b>-S</b>,<b>--log-no-syslog</b></p>
<p>Disables syslog logging. Logging is only done on stderr. This option can only be used in combination with <b>-s</b>,<b>--server</b>.</p>
<p><b>-v</b>,<b>--version</b></p>
<p>Show the version number and quit.</p>
<p><b>-e</b></p>
<p>Ignored; for compatibility with <b>xterm -e</b>.</p><p>This option was added in response to several program launchers passing <b>-e</b> to arbitrary terminals, under the assumption that they all implement the same semantics for it as <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1). Ignoring it allows foot to be invoked as e.g. <b>foot -e man foot</b> with the same results as with xterm, instead of producing an &quot;invalid option&quot; error.</p> <h2>KEYBOARD SHORTCUTS</h2>
<p>The following keyboard shortcuts are available by default. They can be changed in <b>foot.ini</b>(5). There are also more actions (disabled by default) available; see <b>foot.ini</b>(5).</p> <h3>NORMAL MODE</h3>
<p><b>shift</b>+<b>page up</b>/<b>page down</b></p>
<p>Scroll up/down in history</p>
<p><b>ctrl</b>+<b>shift</b>+<b>c</b>, <b>XF86Copy</b></p>
<p>Copy selected text to the <i>clipboard</i></p>
<p><b>ctrl</b>+<b>shift</b>+<b>v</b>, <b>XF86Paste</b></p>
<p>Paste from <i>clipboard</i></p>
<p><b>shift</b>+<b>insert</b></p>
<p>Paste from the <i>primary selection</i></p>
<p><b>ctrl</b>+<b>shift</b>+<b>r</b></p>
<p>Start a scrollback search</p>
<p><b>ctrl</b>+<b>+</b>, <b>ctrl</b>+<b>=</b></p>
<p>Increase font size</p>
<p><b>ctrl</b>+<b>-</b></p>
<p>Decrease font size</p>
<p><b>ctrl</b>+<b>0</b></p>
<p>Reset font size</p>
<p><b>ctrl</b>+<b>shift</b>+<b>n</b></p>
<p>Spawn a new terminal. If the shell has been configured to emit the <i>OSC 7</i> escape sequence, the new terminal will start in the current working directory.</p>
<p><b>ctrl</b>+<b>shift</b>+<b>o</b></p>
<p>Activate URL mode, allowing you to &quot;launch&quot; URLs.</p>
<p><b>ctrl</b>+<b>shift</b>+<b>u</b></p>
<p>Activate Unicode input.</p>
<p><b>ctrl</b>+<b>shift</b>+<b>z</b></p>
<p>Jump to the previous, currently not visible, prompt. Requires shell integration.</p>
<p><b>ctrl</b>+<b>shift</b>+<b>x</b></p>
<p>Jump to the next prompt. Requires shell integration.</p> <h3>SCROLLBACK SEARCH</h3>
<p>These keyboard shortcuts affect the search selection:</p>
<p><b>ctrl</b>+<b>r</b></p>
<p>Search <i>backward</i> for the next match. If the search string is empty, the last searched-for string is used.</p>
<p><b>ctrl</b>+<b>s</b></p>
<p>Search <i>forward</i> for the next match. If the search string is empty, the last searched-for string is used.</p>
<p><b>shift</b>+<b>right</b></p>
<p>Extend current selection to the right by one character.</p>
<p><b>shift</b>+<b>left</b></p>
<p>Extend current selection to the left by one character.</p>
<p><b>ctrl</b>+<b>w</b>, <b>ctrl</b>+<b>shift</b>+<b>right</b></p>
<p>Extend current selection (and thus the search criteria) to the end of the word, or the next word if currently at a word separating character.</p>
<p><b>ctrl</b>+<b>shift</b>+<b>w</b></p>
<p>Same as <b>ctrl</b>+<b>w</b>, except that the only word separating characters are whitespace characters.</p>
<p><b>ctrl</b>+<b>shift</b>+<b>left</b></p>
<p>Extend current selection to the left to the last word boundary.</p>
<p><b>shift</b>+<b>down</b></p>
<p>Extend current selection down one line</p>
<p><b>shift</b>+<b>up</b></p>
<p>Extend current selection up one line.</p>
<p><b>ctrl</b>+<b>v</b>, <b>ctrl</b>+<b>shift</b>+<b>v</b>, <b>ctrl</b>+<b>y</b>, <b>XF86Paste</b></p>
<p>Paste from clipboard into the search buffer.</p>
<p><b>shift</b>+<b>insert</b></p>
<p>Paste from primary selection into the search buffer.</p>
<p><b>escape</b>, <b>ctrl</b>+<b>g</b>, <b>ctrl</b>+<b>c</b></p>
<p>Cancel the search</p>
<p><b>return</b></p>
<p>Finish the search and copy the current match to the primary selection. The terminal selection is kept, allowing you to press <b>ctrl</b>+<b>shift</b>+<b>c</b> to copy it to the clipboard.</p>
<p>These shortcuts affect the search box in scrollback-search mode:</p>
<p><b>ctrl</b>+<b>b</b></p>
<p>Moves the cursor in the search box one <b></b>character<b></b> to the left.</p>
<p><b>ctrl</b>+<b>left</b>, <b>alt</b>+<b>b</b></p>
<p>Moves the cursor in the search box one <b></b>word<b></b> to the left.</p>
<p><b>ctrl</b>+<b>f</b></p>
<p>Moves the cursor in the search box one <b></b>character<b></b> to the right.</p>
<p><b>ctrl</b>+<b>right</b>, <b>alt</b>+<b>f</b></p>
<p>Moves the cursor in the search box one <b></b>word<b></b> to the right.</p>
<p><b>Home</b>, <b>ctrl</b>+<b>a</b></p>
<p>Moves the cursor in the search box to the beginning of the input.</p>
<p><b>End</b>, <b>ctrl</b>+<b>e</b></p>
<p>Moves the cursor in the search box to the end of the input.</p>
<p><b>alt</b>+<b>backspace</b>, <b>ctrl</b>+<b>backspace</b></p>
<p>Deletes the <b></b>word before<b></b> the cursor.</p>
<p><b>alt</b>+<b>delete</b>, <b>ctrl</b>+<b>delete</b></p>
<p>Deletes the <b></b>word after<b></b> the cursor.</p>
<p><b>ctrl</b>+<b>u</b></p>
<p>Deletes from the cursor to the start of the input</p>
<p><b>ctrl</b>+<b>k</b></p>
<p>Deletes from the cursor to the end of the input</p>
<p>These shortcuts affect scrolling in scrollback-search mode:</p>
<p><b>shift</b>+<b>page-up</b></p>
<p>Scrolls up/back one page in history.</p>
<p><b>shift</b>+<b>page-down</b></p>
<p>Scroll down/forward one page in history.</p> <h3>URL MODE</h3>
<p><b>t</b></p>
<p>Toggle URL visibility in jump label.</p>
<p><b>escape</b>, <b>ctrl</b>+<b>g</b>, <b>ctrl</b>+<b>c</b>, <b>ctrl</b>+<b>d</b></p>
<p>Exit URL mode without launching a URL.</p> <h3>MOUSE SHORTCUTS</h3>
<p><b>left</b>, single-click</p>
<p>Drag to select; when released, the selected text is copied to the <i>primary</i> selection. This feature is normally <b>disabled</b> whenever the client has enabled <i>mouse tracking</i>, but can be forced by holding <b>shift</b>.</p><p>Holding <b>ctrl</b> will create a block selection.</p> <p><b>left</b>, double-click</p>
<p>Selects the <i>word</i> (separated by spaces, period, comma, parenthesis etc) under the pointer. Hold <b>ctrl</b> to select everything under the pointer up to, and until, the next space characters.</p>
<p><b>left</b>, triple-click</p>
<p>Selects the everything between enclosing quotes, or the entire row if not inside a quote.</p>
<p><b>left</b>, quad-click</p>
<p>Selects the entire row</p>
<p><b>middle</b></p>
<p>Paste from the <i>primary</i> selection</p>
<p><b>right</b></p>
<p>Extend current selection. Clicking immediately extends the selection, while hold-and-drag allows you to interactively resize the selection.</p>
<p><b>ctrl</b>+<b>right</b></p>
<p>Extend the current selection, but force it to be character wise, rather than depending on the original selection mode.</p>
<p><b>wheel</b></p>
<p>Scroll up/down in history</p>
<p><b>ctrl</b>+<b>wheel</b></p>
<p>Increase/decrease font size</p> <h3>TOUCHSCREEN</h3>
<p><b>tap</b></p>
<p>Emulates mouse left button click.</p>
<p><b>drag</b></p>
<p>Scrolls up/down in history.</p><p>Holding for a while before dragging (time delay can be configured) emulates mouse dragging with left button held.</p> <h2>FONT FORMAT</h2>
<p>The font is specified in FontConfig syntax. That is, a colon-separated list of font name and font options.</p>
<p><i>Examples</i>:</p>
<ul> <li>Dina:weight=bold:slant=italic</li> <li>Courier New:size=12</li>
</ul> <h2>URLs</h2>
<p>Foot supports URL detection. But, unlike many other terminal emulators, where URLs are highlighted when they are hovered and opened by clicking on them, foot uses a keyboard driven approach.</p>
<p>Pressing <b>ctrl</b>+<b>shift</b>+<b>o</b> enters <i>&quot;Open URL mode&quot;</i>, where all currently visible URLs are underlined, and is associated with a <i>&quot;jump-label&quot;</i>. The jump-label indicates the <i>key sequence</i> (e.g. <b>&quot;AF&quot;</b>) to use to activate the URL.</p>
<p>The key binding can, of course, be customized, like all other key bindings in foot. See <b>show-urls-launch</b> and <b>show-urls-copy</b> in <b>foot.ini</b>(5).</p>
<p><b>show-urls-launch</b> by default opens the URL with <b>xdg-open</b>. This can be changed with the <b>url-launch</b> option.</p>
<p><b>show-urls-copy</b> is an alternative to <b>show-urls-launch</b>, that changes what activating a URL <i>does</i>; instead of opening it, it copies it to the clipboard. It is unbound by default.</p>
<p>Jump label colors, the URL underline color, and the letters used in the jump label key sequences can be configured.</p> <h2>ALT/META CHARACTERS</h2>
<p>By default, foot prefixes meta characters with <b>ESC</b>. This corresponds to XTerm's <b>metaSendsEscape</b> option set to <b>true</b>.</p>
<p>This can be disabled programmatically with <b>E[?1036l</b> (and enabled again with <b>E[?1036h</b>).</p>
<p>When disabled, foot will instead set the 8:th bit of meta character and then UTF-8 encode it. This corresponds to XTerm's <b>eightBitMeta</b> option set to <b>true</b>.</p>
<p>This can also be disabled programmatically with <b>rmm</b> (Reset Meta Mode, <b>E[?1034l</b>), and enabled again with <b>smm</b> (Set Meta Mode, <b>E[?1034h</b>).</p> <h2>BACKSPACE</h2>
<p>Foot transmits DEL (<b>^?</b>) on backspace. This corresponds to XTerm's <b>backarrowKey</b> option set to <b>false</b>, and to DECBKM being <i>reset</i>.</p>
<p>To instead transmit BS (<b>^H</b>), press <b>ctrl</b>+<b>backspace</b>.</p>
<p>Note that foot does <b>not</b> implement DECBKM, and that the behavior described above <b>cannot</b> be changed.</p>
<p>Finally, pressing <b>alt</b> will prefix the transmitted byte with ESC.</p> <h2>KEYPAD</h2>
<p>By default, <b>Num Lock</b> overrides the run-time configuration keypad mode; when active, the keypad is always considered to be in <i>numerical</i> mode. This corresponds to XTerm's <b>numLock</b> option set to <b>true</b>.</p>
<p>In this mode, the keypad keys always sends either numbers (Num Lock is active) or cursor movement keys (up, down, left, right, page up, page down etc).</p>
<p>This can be disabled programmatically with <b>E[?1035l</b> (and enabled again with <b>E[?1035h</b>).</p>
<p>When disabled, the keypad sends custom escape sequences instead of numbers, when in <i>application</i> mode.</p> <h2>CONFIGURATION</h2>
<p>foot will search for a configuration file in the following locations, in this order:</p>
 <ul> <li><b>XDG_CONFIG_HOME/foot/foot.ini</b> (defaulting to <b>$HOME/.config/foot/foot.ini</b> if unset)</li> <li><b>XDG_CONFIG_DIRS/foot/foot.ini</b> (defaulting to <b>/etc/xdg/foot/foot.ini</b> if unset)</li>
</ul> <p>An example configuration file containing all options with their default value commented out will usually be installed to <b>/etc/xdg/foot/foot.ini</b>.</p>
<p>For more information, see <b>foot.ini</b>(5).</p> <h2>SHELL INTEGRATION</h2> <h3>Current working directory</h3>
<p>New foot terminal instances (bound to <b>ctrl</b>+<b>shift</b>+<b>n</b> by default) will open in the current working directory, if the shell in the &quot;parent&quot; terminal reports directory changes.</p>
<p>This is done with the OSC-7 escape sequence. Most shells can be scripted to do this, if they do not support it natively. See the wiki (https://codeberg.org/dnkl/foot/wiki#user-content-spawning-new-terminal-instances-in-the-current-working-directory) for details.</p> <h3>Jumping between prompts</h3>
<p>Foot can move the current viewport to focus prompts of already executed commands (bound to <b>ctrl</b>+<b>shift</b>+<b>z</b>/<b>x</b> by default).</p>
<p>For this to work, the shell needs to emit an OSC-133;A (<b>\E]133;A\E\\</b>) sequence before each prompt.</p>
<p>In zsh, one way to do this is to add a <i>precmd</i> hook:</p>

<p><b>precmd() {</b></p><p>print -Pn &quot;\e]133;A\e\\&quot;</p><p>}</p>
<p>See the wiki (https://codeberg.org/dnkl/foot/wiki#user-content-jumping-between-prompts) for details, and examples for other shells.</p> <h3>Piping last command's output</h3>
<p>The key binding <b>pipe-command-output</b> can pipe the last command's output to an application of your choice (similar to the other <b>pipe-*</b> key bindings):</p>

<p><b>[key-bindings]</b>
<br/>
pipe-command-output=[sh -c &quot;f=$(mktemp); cat - &gt; $f; footclient emacsclient -nw $f; rm $f&quot;] Control+Shift+g</p>
<p>When pressing <b>ctrl</b>+<b>shift</b>+<b>g</b>, the last command's output is written to a temporary file, then an emacsclient is started in a new footclient instance. The temporary file is removed after the footclient instance has closed.</p>
<p>For this to work, the shell must emit an OSC-133;C (<b>\E]133;C\E\\</b>) sequence before command output starts, and an OSC-133;D (<b>\E]133;D\E\\</b>) when the command output ends.</p>
<p>In fish, one way to do this is to add <i>preexec</i> and <i>postexec</i> hooks:</p>

<p><b>function foot_cmd_start --on-event fish_preexec</b></p><p>echo -en &quot;\e]133;C\e\\&quot;</p><p>end</p><p><b>function foot_cmd_end --on-event fish_postexec</b></p>
<p>echo -en &quot;\e]133;D\e\\&quot;</p><p>end</p>
<p>See the wiki (https://codeberg.org/dnkl/foot/wiki#user-content-piping-last-commands-output) for details, and examples for other shells</p> <h2>TERMINFO</h2>
<p>Client applications use the terminfo identifier specified by the environment variable <b>TERM</b> (set by foot) to determine terminal capabilities.</p>
<p>Foot has two terminfo definitions: <b>foot</b> and <b>foot-direct</b>, with <b>foot</b> being the default.</p>
<p>The difference between the two is in the number of colors they describe; <b>foot</b> describes 256 colors and <b>foot-direct</b> 16.7 million colors (24-bit truecolor).</p>
<p>Note that using the <b>foot</b> terminfo does not limit the number of usable colors to 256; applications can still use 24-bit RGB colors. In fact, most applications work best with <b>foot</b> (including 24-bit colors). Using <b>*-direct</b> terminfo entries has been known to crash some ncurses applications even.</p>
<p>There are however applications that need a <b>*-direct</b> terminfo entry for 24-bit support. Emacs is one such example.</p>
<p>While using either <b>foot</b> or <b>foot-direct</b> is strongly recommended, it is possible to use e.g. <b>xterm-256color</b> as well. This can be useful when remoting to a system where foot's terminfo entries cannot easily be installed.</p>
<p>Note that terminfo entries can be installed in the user's home directory. I.e. if you do not have root access, or if there is no distro package for foot's terminfo entries, you can install foot's terminfo entries manually, by copying <b>foot</b> and <b>foot-direct</b> to <b>~/.terminfo/f/</b>.</p> <h2>XTGETTCAP</h2>
<p><b>XTGETTCAP</b> is an escape sequence initially introduced by XTerm, and also implemented (and extended, to some degree) by Kitty.</p>
<p>It allows querying the terminal for terminfo classic, file-based, terminfo definition. For example, if all applications used this feature, you would no longer have to install foot's terminfo on remote hosts you SSH into.</p>
<p>XTerm's implementation (as of XTerm-370) only supports querying key (as in keyboard keys) capabilities, and three custom capabilities:</p>

<ul> <li>TN - terminal name</li> <li>Co - number of colors (alias for the colors capability)</li> <li>RGB - number of bits per color channel (different semantics from the RGB capability in file-based terminfo definitions!).</li>
</ul>
<p>Kitty has extended this, and also supports querying all integer and string capabilities.</p>
<p>Foot supports this, and extends it even further, to also include boolean capabilities. This means foot's entire terminfo can be queried via <b>XTGETTCAP</b>.</p>
<p>Note that both Kitty and foot handles responses to multi-capability queries slightly differently, compared to XTerm.</p>
<p>XTerm will send a single DCS reply, with ;-separated capability/value pairs. There are a couple of issues with this:</p>

<ul> <li>The success/fail flag in the beginning of the response is always 1 (success), unless the very first queried capability is invalid.</li> <li>XTerm will not respond at all to an invalid capability, unless it's the first one in the XTGETTCAP query.</li> <li>XTerm will end the response at the first invalid capability.</li>
</ul>
<p>In other words, if you send a large multi-capability query, you will only get responses up to, but not including, the first invalid capability. All subsequent capabilities will be dropped.</p>
<p>Kitty and foot on the other hand, send one DCS response for each capability in the multi query. This allows us to send a proper success/fail flag for each queried capability. Responses for all queried capabilities are always sent. No queries are ever dropped.</p> <h2>EXIT STATUS</h2>
<p>Foot will exit with code 230 if there is a failure in foot itself.</p>
<p>In all other cases, the exit code is that of the client application (i.e. the shell).</p> <h2>ENVIRONMENT</h2> <h3>Variables used by foot</h3>
<p><b>SHELL</b></p>
<p>The default child process to run, when no <i>command</i> argument is specified and the <b>shell</b> option in <b>foot.ini</b>(5) is not set.</p>
<p><b>HOME</b></p>
<p>Used to determine the location of the configuration file, see <b>foot.ini</b>(5) for details.</p>
<p><b>XDG_CONFIG_HOME</b></p>
<p>Used to determine the location of the configuration file, see <b>foot.ini</b>(5) for details.</p>
<p><b>XDG_CONFIG_DIRS</b></p>
<p>Used to determine the location of the configuration file, see <b>foot.ini</b>(5) for details.</p>
<p><b>XDG_RUNTIME_DIR</b></p>
<p>Used to construct the default <i>PATH</i> for the <b>--server</b> option, when no explicit argument is given (see above).</p>
<p><b>WAYLAND_DISPLAY</b></p>
<p>Used to construct the default <i>PATH</i> for the <b>--server</b> option, when no explicit argument is given (see above).</p>
<p><b>XCURSOR_THEME</b></p>
<p>The name of the <b><a href="/docs/linux/man/3-xcursor/">Xcursor</a></b>(3) theme to use for pointers (typically set by the Wayland compositor).</p>
<p><b>XCURSOR_SIZE</b></p>
<p>The size to use for <b><a href="/docs/linux/man/3-xcursor/">Xcursor</a></b>(3) pointers (typically set by the Wayland compositor).</p> <h3>Variables set in the child process</h3>
<p><b>TERM</b></p>
<p>terminfo/termcap identifier. This is used by client applications to determine which capabilities a terminal supports. The value is set according to either the <b>--term</b> command-line option or the <b>term</b> config option in <b>foot.ini</b>(5).</p>
<p><b>COLORTERM</b></p>
<p>This variable is set to <b>truecolor</b>, to indicate to client applications that 24-bit RGB colors are supported.</p>
<p><b>PWD</b></p>
<p>Current working directory (at the time of launching foot)</p>
<p><b>SHELL</b></p>
<p>Set to the launched shell, if the shell is valid (it is listed in <b>/etc/shells</b>).</p>
<p>In addition to the variables listed above, custom environment variables may be defined in <b>foot.ini</b>(5).</p> <h3>Variables *unset* in the child process</h3>
<p><b>TERM_PROGRAM</b> <b>TERM_PROGRAM_VERSION</b></p>
<p>These environment variables are set by certain other terminal emulators. We unset them, to prevent applications from misdetecting foot.</p>
<p>In addition to the variables listed above, custom environment variables to unset may be defined in <b>foot.ini</b>(5).</p> <h2>Signals</h2>
<p>The following signals have special meaning in foot:</p>

<ul> <li>SIGUSR1: switch to the dark color theme (<b>[colors-dark]</b>).</li> <li>SIGUSR2: switch to the light color theme (<b>[colors-light]</b>).</li>
</ul>
<p>Note: you can send SIGUSR1/SIGUSR2 to a <b>foot --server</b> process too, in which case all client instances will switch theme. Furthermore, all future client instances will also use the selected theme.</p>
<p>You can also send SIGUSR1/SIGUSR2 to a footclient instance, see <b>footclient</b>(1) for details.</p> <h2>BUGS</h2>
<p>Please report bugs to https://codeberg.org/dnkl/foot/issues</p>
<p>Before you open a new issue, please search existing bug reports, both open and closed ones. Chances are someone else has already reported the same issue.</p>
<p>The report should contain the following:</p>

<ul> <li>Foot version (<b>foot --version</b>).</li> <li>Log output from foot (run <b>foot -d info</b> from another terminal).</li> <li>Which Wayland compositor (and version) you are running.</li> <li>If reporting a crash, please try to provide a <b>bt full</b> backtrace with symbols.</li> <li>Steps to reproduce. The more details the better.</li>
</ul> <h2>IRC</h2>
<p>#foot on irc.libera.chat</p> <h2>SEE ALSO</h2>
<p><b>foot.ini</b>(5), <b>footclient</b>(1)</p>
