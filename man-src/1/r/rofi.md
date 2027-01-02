---
title: "rofi(1)"
name: "rofi"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rofi/"
description: "rofi – A window switcher, application launcher, ssh dialog, dmenu replacement and more"
---

<p><b>rofi</b> - A window switcher, application launcher, ssh dialog, dmenu replacement and more</p> <h2>SYNOPSIS</h2>
<pre><code>rofi [ -show mode ]|[ -dmenu ]|[ -e msg ] CONFIGURATION</code></pre><h2>DESCRIPTION</h2>
<p><b>rofi</b> is an X11 pop-up window switcher, run dialog, dmenu replacement, and more. It focuses on being fast to use and have minimal distraction. It supports keyboard and mouse navigation, type to filter, tokenized search and more.</p> <h2>USAGE</h2>
<p><b>rofi</b>’s main functionality is to assist in your workflow, allowing you to quickly switch between windows, start applications or log into a remote machine via <b>ssh</b>. There are different <i>modes</i> for different types of actions. <b>rofi</b> is a standalone application and should not be integrated into scripts. For integration into scripts it has a special mode that functions as a (drop-in) replacement for <b><a href="/docs/linux/man/1-dmenu/">dmenu</a>(1)</b>. See emulating dmenu below.</p> <h3>Running rofi</h3>
<p>To launch <b>rofi</b> directly in a certain mode, specify a mode with <b>rofi -show &lt;mode&gt;</b>. To show the <b>drun</b> dialog:</p>
<dl> 
 
<dd> <pre>    rofi -show drun
    </pre> </dd>
</dl>
<p>A useful setup in minimalistic window managers is to combine <b>drun</b>, <b>run</b> with <b>window</b> mode:</p>
<dl> 
 
<dd> <pre>  rofi -show combi -modes combi -combi-modes &quot;window,drun,run&quot;
    </pre> </dd>
</dl>
<p>In this setup it first list all open applications, then all installed applications. So if you type firefox and hit return, it will switch to the running firefox, or launch it when it is not running.</p> <h3>Emulating dmenu</h3>
<p><b>rofi</b> can emulate <b><a href="/docs/linux/man/1-dmenu/">dmenu</a>(1)</b> (a dynamic menu for X11) when launched with the <b>-dmenu</b> flag.</p>
<p>For more information see <b>rofi-dmenu(5)</b>.</p> <h3>Display Error message</h3>
<p><b>rofi</b> error dialog can also be called from the command line.</p>
<dl> 
 
<dd> <pre>    rofi -e &quot;my message&quot;
    </pre> </dd>
</dl>
<p>Markup support can be enabled, see CONFIGURATION options.</p> <h2>CONFIGURATION</h2>
<p>There are currently three methods of setting configuration options (evaluated in order below):</p>
<dl> 
<dt>•</dt> 
<dd>System configuration file (for example <b>/etc/rofi.rasi</b>). It first checks <b>XDG_CONFIG_DIRS</b>, and then <b>SYSCONFDIR</b> (that is passed at compile time). It loads the first config file it finds, it does not merge multiple system configuration files.</dd> 
<dt>•</dt> 
<dd>Rasi theme file: The new <i>theme</i> format can be used to set configuration values.</dd> 
<dt>•</dt> 
<dd>Command-line options: Arguments passed to <b>rofi</b>.</dd>
</dl>
<p>To get a template config file, run: <b>rofi -dump-config &gt;</b> <b>config.rasi</b></p>
<p>This will contain (commented) all current configuration options, modified options are uncommented.</p>
<p>To get a template config file that sets the icon-theme run: <b>rofi</b> <b>-icon-theme hicolor -dump-config</b>.</p>
<p>It is <b>strongly</b> recommended to use this as a starting point for your configuration.</p>
<p>An empty configuration section in the config file looks like:</p>
<dl> 
 
<dd> <pre>configuration {
 // set config options here
}
    </pre> </dd>
</dl>
<p>Most of the configuration options mentioned below (beside options like <b>-show</b>, <b>-dump-config</b> that apply to a single run) can be set here.</p>
<p>For example to set the dpi value to 72:</p>
<dl> 
 
<dd> <pre>configuration {
 dpi: 72;
}
    </pre> </dd>
</dl>
<p>The configuration system supports the following types:</p>
<dl> 
<dt>•</dt> 
<dd>string</dd> 
<dt>•</dt> 
<dd>integer (signed and unsigned)</dd> 
<dt>•</dt> 
<dd>char</dd> 
<dt>•</dt> 
<dd>boolean</dd> 
<dt>•</dt> 
<dd>lists</dd>
</dl>
<p>For the syntax of these options, see the <b>rofi-theme(5)</b> manpage.</p>
<p>For use on the command line, Boolean options have a non-default command-line syntax. Example to enable option X:</p>
<dl> 
 
<dd> <pre>    -X
    </pre> </dd>
</dl>
<p>To disable option X:</p>
<dl> 
 
<dd> <pre>    -no-X
    </pre> </dd>
</dl>
<p>Below is a list of the most important options:</p> <h3>General</h3>
<dl> 
<dt><b>-help</b></dt> 
<dd>The help option shows the full list of command-line options and the current set values. These include dynamic (run-time generated) options.</dd> 
<dt><b>-info</b></dt> 
<dd>The info option shows useful information to include when reporting an issue. This includes compile time options, detected monitors and more. Please check the output for any personal information before posting online.</dd> 
<dt><b>-version</b></dt> 
<dd>Show the <b>rofi</b> version and exit.</dd> 
<dt><b>-dump-config</b></dt> 
<dd>Dump the current active configuration, in rasi format, to stdout and exit. Information about the rasi format can be found in the <b>rofi-theme(5)</b> manpage.</dd> 
<dt><b>-dump-theme</b></dt> 
<dd>Dump the current active theme, in rasi format, to stdout and exit.</dd> 
<dt><b>-rasi-validate</b> <i>filename</i></dt> 
<dd>Try to parse the file and return 0 when successful, non-zero when failed.</dd> 
<dt><b>-list-keybindings</b></dt> 
<dd>List all known keybindings without trying to parse them. This can be used to look for duplicate bindings.</dd> 
<dt><b>-threads</b> <i>num</i></dt> 
<dd>Specify the number of threads <b>rofi</b> should use:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>0: Autodetect the number of supported hardware threads.</dd> 
<dt>•</dt> 
<dd>1: Disable threading</dd> 
<dt>•</dt> 
<dd>2..n: Specify the maximum number of threads to use in the thread pool.</dd>
</dl>
<p>Default: Autodetect</p> <dl> 
<dt><b>-display</b> <i>display</i></dt> 
<dd>The X server to contact. Default is <b>$DISPLAY</b>.</dd> 
<dt><b>-dmenu</b></dt> 
<dd>Run <b>rofi</b> in dmenu mode. This allows for interactive scripts. In <b>dmenu</b> mode, <b>rofi</b> reads from STDIN, and output to STDOUT. A simple example, displaying three pre-defined options:</dd>
<dd> <pre>    echo -e &quot;Option #1\nOption #2\nOption #3&quot; | rofi -dmenu
    </pre> </dd></dl>
<p>Or get the options from a script:</p>
<dl> 
 
<dd> <pre>    ~/my_script.sh | rofi -dmenu
    </pre> </dd>
</dl>
<p>See the <b>rofi-dmenu(5)</b> manpage for more information.</p> <dl> 
<dt><b>-show</b> <i>mode</i></dt> 
<dd>Open <b>rofi</b> in a certain mode. Available modes are <b>window</b>, <b>run</b>, <b>drun</b>, <b>ssh</b>, <b>combi</b>. The special argument <b>keys</b> can be used to open a searchable list of supported key bindings (see the <b>rofi-keys(5)</b> manpage)</dd>
</dl> <p>To show the run-dialog:</p>
<dl> 
 
<dd> <pre>    rofi -show run
    </pre> </dd>
</dl>
<p>If <b>-show</b> is the last option passed to rofi, the first enabled modes is shown.</p> <dl> 
<dt><b>-modes</b> <i>mode1,mode2</i></dt> 
<dd>Specify an ordered, comma-separated list of modes to enable. Enabled modes can be changed at runtime. Default key is <b>Ctrl+Tab</b>. If no modes are specified, all configured modes will be enabled. To only show the <b>run</b> and <b>ssh</b> launcher:</dd>
<dd> <pre>    rofi -modes &quot;run,ssh&quot; -show run
    </pre> </dd></dl>
<p>Custom modes can be added using the internal <b>script</b> mode. Each such mode has two parameters:</p>
<dl> 
 
<dd> <pre>&lt;name&gt;:&lt;script&gt;
    </pre> </dd>
</dl>
<p>Example: Have a mode called `Workspaces' using the <b>i3_switch_workspaces.sh</b> script:</p>
<dl> 
 
<dd> <pre>    rofi -modes &quot;window,run,ssh,Workspaces:i3_switch_workspaces.sh&quot; -show Workspaces
    </pre> </dd>
</dl>
<p>Notes: The i3 window manager dislikes commas in the command when specifying an exec command. For that case, <b>#</b> can be used as a separator.</p>
<p><b>TIP</b>: The name is allowed to contain spaces:</p>
<dl> 
 
<dd> <pre>    rofi -modes &quot;My File Browser:fb.sh&quot; -show &quot;My File Browser&quot;
    </pre> </dd>
</dl> <dl> 
<dt><b>-case-sensitive</b></dt> 
<dd>Start in case-sensitive mode. This option can be changed at run-time using the <b>-kb-toggle-case-sensitivity</b> key binding.</dd> 
<dt><b>-case-smart</b></dt> 
<dd>Start in case-smart mode behave like vim’s <b>smartcase</b>, which determines case-sensitivity by input. When enabled, this will suppress <b>-case-sensitive</b> config.</dd> 
<dt><b>-cycle</b></dt> 
<dd>Cycle through the result list. Default is `true'.</dd> 
<dt><b>-filter</b> <i>filter</i></dt> 
<dd>Filter the list by setting text in input bar to <i>filter</i></dd> 
<dt><b>-config</b> <i>filename</i></dt> 
<dd>Load an alternative configuration file.</dd> 
<dt><b>-cache-dir</b> <i>filename</i></dt> 
<dd>Directory that is used to place temporary files, like history.</dd> 
<dt><b>-scroll-method</b> <i>method</i></dt> 
<dd>Select the scrolling method. 0: Per page, 1: continuous.</dd> 
<dt><b>-normalize-match</b></dt> 
<dd>Normalize the string before matching, so <b>o</b> will match <b>ö</b>, and <b>é</b> matches <b>e</b>. This is not a perfect implementation, but works. For now, it disables highlighting of the matched part.</dd> 
<dt><b>-no-lazy-grab</b></dt> 
<dd>Disables lazy grab, this forces the keyboard being grabbed before gui is shown.</dd> 
<dt><b>-no-plugins</b></dt> 
<dd>Disable plugin loading.</dd> 
<dt><b>-plugin-path</b> <i>directory</i></dt> 
<dd>Specify the directory where <b>rofi</b> should look for plugins.</dd> 
<dt><b>-show-icons</b></dt> 
<dd>Show application icons in <b>drun</b> and <b>window</b> modes.</dd> 
<dt><b>-icon-theme</b></dt> 
<dd>Specify icon theme to be used. If not specified default theme from DE is used, <i>Adwaita</i> and <i>gnome</i> themes act as fallback themes.</dd> 
<dt><b>-markup</b></dt> 
<dd>Use Pango markup to format output wherever possible.</dd> 
<dt><b>-normal-window</b></dt> 
<dd>Make <b>rofi</b> react like a normal application window. Useful for scripts like Clerk that are basically an application.</dd> 
<dt><b>-transient-window</b></dt> 
<dd>Make <b>rofi</b> react like a modal dialog that is transient to the currently focused window. Useful when you use a keyboard shortcut to run and show on the window you are working with.</dd> 
<dt><b>-[no-]steal-focus</b></dt> 
<dd>Make rofi steal focus on launch and restore close to window that held it when launched.</dd> 
<dt><b>-refilter-timeout-limit</b></dt> 
<dd>The time (in ms) boundary filter may take before switch from instant to delayed filter mode.</dd>
</dl> <p>Default: 300</p>
<p>A fallback icon can be specified for each mode:</p>
<dl> 
 
<dd> <pre>configuration {
    &lt;mode&gt;{
      fallback-icon: &quot;&lt;icon name&gt;&quot;;
    }
}
    </pre> </dd>
</dl>
<p>Example</p>
<dl> 
 
<dd> <pre>configuration {
    run,drun {
      fallback-icon: &quot;application-x-addon&quot;;
    }
}
    </pre> </dd>
</dl> <h3>Matching</h3>
<dl> 
<dt><b>-matching</b> <i>method</i></dt> 
<dd>Specify the matching algorithm used. Currently, the following methods are supported:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>normal</b>: match the int string</dd> 
<dt>•</dt> 
<dd><b>regex</b>: match a regex input</dd> 
<dt>•</dt> 
<dd><b>glob</b>: match a glob pattern</dd> 
<dt>•</dt> 
<dd><b>fuzzy</b>: do a fuzzy match</dd> 
<dt>•</dt> 
<dd><b>prefix</b>: match prefix</dd>
</dl>
<p>Default: <i>normal</i></p>
<p>Multiple matching methods can be specified in a comma separated list. The matching up/down keybinding allows cycling through at runtime.</p>
<p>Note: glob matching might be slow for larger lists</p> <dl> 
<dt><b>-tokenize</b></dt> 
<dd>Tokenize the input.</dd> 
<dt><b>-drun-categories</b> <i>category1</i>,<i>category2</i></dt> 
<dd>Only show desktop files that are present in the listed categories.</dd> 
<dt><b>-drun-exclude-categories</b> <i>category1</i>,<i>category2</i></dt> 
<dd>Exclude desktop files that are present in the listed categories.</dd> 
<dt><b>-drun-match-fields</b> <i>field1</i>,<i>field2</i>,...</dt> 
<dd>When using <b>drun</b>, match only with the specified Desktop entry fields. The different fields are:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b>: the application’s name</dd> 
<dt>•</dt> 
<dd><b>generic</b>: the application’s generic name</dd> 
<dt>•</dt> 
<dd><b>exec</b>: the application’s executable</dd> 
<dt>•</dt> 
<dd><b>categories</b>: the application’s categories</dd> 
<dt>•</dt> 
<dd><b>comment</b>: the application comment</dd> 
<dt>•</dt> 
<dd><b>all</b>: all the above</dd>
</dl>
<p>Default: <i>name,generic,exec,categories,keywords</i></p> <dl> 
<dt><b>-drun-display-format</b></dt> 
<dd>The format string for the <b>drun</b> dialog:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b>: the application’s name</dd> 
<dt>•</dt> 
<dd><b>generic</b>: the application’s generic name</dd> 
<dt>•</dt> 
<dd><b>exec</b>: the application’s executable</dd> 
<dt>•</dt> 
<dd><b>categories</b>: the application’s categories</dd> 
<dt>•</dt> 
<dd><b>comment</b>: the application comment</dd> 
<dt>•</dt> 
<dd><b>url</b>: The url in case of a link type desktop file</dd>
</dl>
<p>Pango markup can be used to formatting the output.</p>
<p>Default: <b>{name} [&lt;span weight='light'</b> <b>size='small'&gt;&lt;i&gt;({generic})&lt;/i&gt;&lt;/span&gt;]</b></p>
<p>Note: Only fields enabled in <b>-drun-match-fields</b> can be used in the format string.</p> <dl> 
<dt><b>-[no-]drun-show-actions</b></dt> 
<dd>Show actions present in the Desktop files.</dd>
</dl> <p>Default: false</p> <dl> 
<dt><b>-window-match-fields</b> <i>field1</i>,<i>field2</i>,...</dt> 
<dd>When using window mode, match only with the specified fields. The different fields are:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>title</b>: window’s title</dd> 
<dt>•</dt> 
<dd><b>class</b>: window’s class</dd> 
<dt>•</dt> 
<dd><b>role</b>: window’s role</dd> 
<dt>•</dt> 
<dd><b>name</b>: window’s name</dd> 
<dt>•</dt> 
<dd><b>desktop</b>: window’s current desktop</dd> 
<dt>•</dt> 
<dd><b>all</b>: all the above</dd>
</dl>
<p>For Wayland, the list of accepted fields is different:</p>
<dl> 
<dt>•</dt> 
<dd><b>title</b>: window’s title</dd> 
<dt>•</dt> 
<dd><b>app-id</b>: Wayland Application ID or XWayland window’s class</dd> 
<dt>•</dt> 
<dd><b>class</b>: same as app-id</dd> 
<dt>•</dt> 
<dd><b>all</b>: all of the above</dd>
</dl>
<p>Default: <i>all</i></p> <dl> 
<dt><b>-matching-negate-char</b> <i>string</i></dt> 
<dd>Set the character used to negate the query (i.e. if it does <b>not</b> match the next keyword). Set to `' to disable. It takes the first ASCII character from the string.</dd>
</dl> <p>Default: `-'</p> <h3>Filtered menu sort</h3>
<dl> 
<dt><b>-[no]-sort</b></dt> 
<dd>Enable, disable sort for filtered menu. This setting can be changed at runtime (see <b>-kb-toggle-sort</b>).</dd> 
<dt><b>-sorting-method</b> `method' to specify the sort method.</dt> 
<dd>There are 2 methods:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>levenshtein</b> (Default)</dd> 
<dt>•</dt> 
<dd><b>fzf</b></dd>
</dl> <h3>Layout and Theming</h3>
<p><b>IMPORTANT:</b> In newer <b>rofi</b> releases, all the theming options have been moved into the new theme format. They are no longer normal <b>rofi</b> options that can be passed directly on the command line (there are too many). Small snippets can be passed on the command line: <b>rofi -theme-str</b> <b>'window {width: 50%;}'</b> to override a single setting. They are merged into the current theme. They can also be appended at the end of the <b>rofi</b> config file to override parts of the theme.</p>
<p>Most of the following options are <b>deprecated</b> and should not be used. Please use the new theme format to customize <b>rofi</b>. More information about the new format can be found in the <b>rofi-theme(5)</b> manpage.</p>
<dl> 
<dt><b>-location</b></dt> 
<dd>Specify where the window should be located. The numbers map to the following locations on screen:</dd>
<dd> <pre>      1 2 3
      8 0 4
      7 6 5
    </pre> </dd></dl>
<p>Default: <i>0</i></p> <dl> 
<dt><b>-fixed-num-lines</b></dt> 
<dd>Keep a fixed number of visible lines.</dd> 
<dt><b>-sidebar-mode</b></dt> 
<dd>Open in sidebar-mode. In this mode, a list of all enabled modes is shown at the bottom (See <b>-modes</b> option). To show sidebar, use:</dd>
<dd> <pre>    rofi -show run -sidebar-mode 
    </pre> </dd></dl> <dl> 
<dt><b>-hover-select</b></dt> 
<dd>Automatically select the entry the mouse is hovering over. This option is best combined with custom mouse bindings. To utilize hover-select and accept an entry in a single click, use:</dd>
<dd> <pre>    rofi -show run -hover-select -me-select-entry '' -me-accept-entry MousePrimary
    </pre> </dd></dl> <dl> 
<dt><b>-eh</b> <i>number</i></dt> 
<dd>Set row height (in chars) Default: <i>1</i></dd> 
<dt><b>-auto-select</b></dt> 
<dd>When one entry is left, automatically select it.</dd> 
<dt><b>-m</b> <i>num</i>, <b>-m</b> <i>name</i>, <b>-monitor</b> <i>num</i>, <b>-monitor</b> <i>name</i></dt> 
<dd>Select monitor to display <b>rofi</b> on. It accepts as input: <i>primary</i> (if primary output is set), the <i>xrandr</i> output name, or integer number (in order of detection). Negative numbers are handled differently:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>-1</b>: the currently focused monitor.</dd> 
<dt>•</dt> 
<dd><b>-2</b>: the currently focused window (that is, <b>rofi</b> will be displayed on top of the focused window).</dd> 
<dt>•</dt> 
<dd><b>-3</b>: Position of mouse (overrides the location setting to get normal context menu behavior.)</dd> 
<dt>•</dt> 
<dd><b>-4</b>: the monitor with the focused window.</dd> 
<dt>•</dt> 
<dd><b>-5</b>: the monitor that shows the mouse pointer.</dd>
</dl>
<p>Default: <i>-5</i></p>
<p>See <b>rofi -h</b> output for the detected monitors, their position, and size.</p> <dl> 
<dt><b>-theme</b> <i>filename</i></dt> 
<dd>Path to theme file, or name of an installed theme. See <b>rofi-theme(5)</b> manpage on how themes are resolved.</dd> 
<dt><b>-theme-str</b> <i>string</i></dt> 
<dd>Allow theme parts to be specified on the command line as an override.</dd>
</dl> <p>For example:</p>
<dl> 
 
<dd> <pre>    rofi -theme-str '#window { fullscreen: true; }'
    </pre> </dd>
</dl>
<p>This option can be specified multiple times. This is now the method to tweak the theme via the command line.</p> <dl> 
<dt><b>-dpi</b> <i>number</i></dt> 
<dd>Override the default DPI setting.</dd>
</dl> <p>On X11:</p>
<dl> 
<dt>•</dt> 
<dd>If set to <b>0</b>, it tries to auto-detect based on X11 screen size (similar to i3 and GTK).</dd> 
<dt>•</dt> 
<dd>If set to <b>1</b>, it tries to auto-detect based on the size of the monitor that <b>rofi</b> is displayed on (similar to latest Qt 5).</dd>
</dl>
<p>On Wayland:</p>
<dl> 
<dt>•</dt> 
<dd>If set to <b>0</b> or <b>1</b>, it tries to auto-detect if there is one monitor, or if there is a <b>-monitor</b> name specified.</dd>
</dl> <dl> 
<dt><b>-selected-row</b> <i>selected row</i></dt> 
<dd>Select a certain row.</dd>
</dl> <p>Default: <i>0</i></p> <h3>PATTERN setting</h3>
<dl> 
<dt><b>-terminal</b></dt> 
<dd>Specify which terminal to start.</dd>
<dd> <pre>    rofi -terminal xterm
    </pre> </dd></dl>
<p>Pattern: <i>{terminal}</i></p>
<p>Default: <i>x-terminal-emulator</i></p> <dl> 
<dt><b>-ssh-client</b> <i>client</i></dt> 
<dd>Override the used <b>ssh</b> client.</dd>
</dl> <p>Pattern: <i>{ssh-client}</i></p>
<p>Default: <i>ssh</i></p> <h3>SSH settings</h3>
<dl> 
<dt><b>-ssh-command</b> <i>cmd</i></dt> 
<dd>Set the command to execute when starting an ssh session. The pattern <i>{host}</i> is replaced by the selected ssh entry.</dd>
</dl> <p>Pattern: <i>{ssh-client}</i></p>
<p>Default: <i>{terminal} -e {ssh-client} {host}</i></p> <dl> 
<dt><b>-parse-hosts</b></dt> 
<dd>Parse the <b>/etc/hosts</b> file for entries.</dd>
</dl> <p>Default: <i>disabled</i></p> <dl> 
<dt><b>-[no-]parse-known-hosts</b></dt> 
<dd>Parse the <b>~/.ssh/known_hosts</b> file for entries.</dd>
</dl> <p>Default: <i>enabled</i></p> <h3>Run settings</h3>
<dl> 
<dt><b>-run-command</b> <i>cmd</i></dt> 
<dd>Set command (<i>{cmd}</i>) to execute when running an application. See <i>PATTERN</i>.</dd>
</dl> <p>Default: <i>{cmd}</i></p>
<p>Example to run applications in a dedicated cgroup with systemd. Requires a shell to escape and interpolate the unit name correctly.</p>
<dl> 
 
<dd> <pre>&quot;bash -c 'systemd-run --user --unit=app-rofi-\$(systemd-escape {cmd})-\$RANDOM {cmd}'&quot;
    </pre> </dd>
</dl> <dl> 
<dt><b>-run-shell-command</b> <i>cmd</i></dt> 
<dd>Set command to execute when running an application in a shell. See <i>PATTERN</i>.</dd>
</dl> <p>Default: <i>{terminal} -e {cmd}</i></p> <dl> 
<dt><b>-run-list-command</b> <i>cmd</i></dt> 
<dd>If set, use an external tool to generate a list of executable commands. Uses <b>run-command</b>.</dd>
</dl> <p>Default: <i>{cmd}</i></p> <h3>Window switcher settings</h3>
<dl> 
<dt><b>-window-format</b> <i>format</i></dt> 
<dd>Format what is being displayed for windows.</dd>
</dl> <p><i>format</i>: {field[:len]}</p>
<p><i>field</i>:</p>
<dl> 
<dt>•</dt> 
<dd><b>w</b>: desktop name</dd> 
<dt>•</dt> 
<dd><b>t</b>: title of window</dd> 
<dt>•</dt> 
<dd><b>n</b>: name</dd> 
<dt>•</dt> 
<dd><b>r</b>: role</dd> 
<dt>•</dt> 
<dd><b>c</b>: class</dd>
</dl>
<p><i>len</i>: maximum field length (0 for auto-size). If length is negative, the entry will be unchanged. If length is positive, the entry will be truncated or padded to fill that length.</p>
<p>default: {w} {c} {t}</p> <dl> 
<dt><b>-window-command</b> <i>cmd</i></dt> 
<dd>Set command to execute on selected window for an alt action (<b>-kb-accept-alt</b>). See <i>PATTERN</i>.</dd>
</dl> <p>Default: <i>“wmctrl -i -R {window}”</i></p> <dl> 
<dt><b>-window-thumbnail</b></dt> 
<dd>Show window thumbnail (if available) as icon in the window switcher.</dd>
</dl> <p>You can stop rofi from exiting when closing a window (allowing multiple to be closed in a row).</p>
<dl> 
 
<dd> <pre>configuration {
  window {
      close-on-delete: false;
  }
}
    </pre> </dd>
</dl>
<p>You can hide the currently active window with the `hide-active-window' setting:</p>
<dl> 
 
<dd> <pre>configuration {
  window {
      hide-active-window: true;
  }
}
    </pre> </dd>
</dl>
<p>or pass <b>-window-hide-active-window true</b> on command line.</p>
<p>You can prefer the icon theme above the window set icon with the `prefer-icon-theme' setting:</p>
<dl> 
 
<dd> <pre>configuration {
  window {
      prefer-icon-theme: true;
  }
}
    </pre> </dd>
</dl>
<p>or pass <b>-window-prefer-icon-theme true</b> on command line.</p> <h3>Combi settings</h3>
<dl> 
<dt><b>-combi-modes</b> <i>mode1</i>,<i>mode2</i></dt> 
<dd>The modes to combine in combi mode. For syntax to <b>-combi-modes</b>, see <b>-modes</b>. To get one merge view, of <b>window</b>,<b>run</b>, and <b>ssh</b>:</dd>
<dd> <pre>    rofi -show combi -combi-modes &quot;window,run,ssh&quot; -modes combi
    </pre> </dd></dl>
<p><b>NOTE</b>: The i3 window manager dislikes commas in the command when specifying an exec command. For that case, <b>#</b> can be used as a separator.</p> <dl> 
<dt><b>-combi-display-format</b></dt> 
<dd>The format string for entries in the <b>combi</b> dialog:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>mode</b>: the mode display name</dd> 
<dt>•</dt> 
<dd><b>text</b>: the entry text</dd>
</dl>
<p>Pango markup can be used to formatting the output.</p>
<p>Default: {mode} {text}</p>
<p>Note: This setting is ignored if <b>combi-hide-mode-prefix</b> is enabled.</p> <h3>History</h3>
<dl> 
<dt><b>-[no-]disable-history</b></dt> 
<dd>Disable or re-enable history</dd> 
<dt><b>-max-history-size</b> <i>number</i></dt> 
<dd>Maximum number of entries to store in history. Defaults to 25. (WARNING: can cause slowdowns when set too high)</dd>
</dl> <h3>Message dialog</h3>
<dl> 
<dt><b>-e</b> <i>message</i></dt> 
<dd>Pops up a message dialog (used internally for showing errors) with <i>message</i>. Message can be multi-line.</dd>
</dl> <p>Passing <b>-e -</b> reads (blocking) from standard in and displays this.</p> <h3>File browser settings</h3>
<p>File browser behavior can be controlled via the following options:</p>
<dl> 
 
<dd> <pre>configuration {
   filebrowser {
      /** Directory the file browser starts in. */
      directory: &quot;/some/directory&quot;;
      /**
        * Sorting method. Can be set to:
        *   - &quot;name&quot;
        *   - &quot;mtime&quot; (modification time)
        *   - &quot;atime&quot; (access time)
        *   - &quot;ctime&quot; (change time)
        */
      sorting-method: &quot;name&quot;;
      /** Group directories before files. */
      directories-first: true;
      /** Show hidden files. */
      show-hidden: false;
      /** return 1 on cancel. */
      cancel-returns-1: true;
      /** command */
      command: &quot;xdg-open&quot;;
   }
}
    </pre> </dd>
</dl>
<p>These options can also be passed on the commandline, for example:</p>
<dl> 
 
<dd> <pre>rofi -filebrowser-cancel-returns-1 true -show filebrowser
    </pre> </dd>
</dl>
<p>The <b>show-hidden</b> can also be triggered with the <b>kb-delete-entry</b> keybinding.</p> <h3>Recursive Browser settings</h3>
<p>Recursive file browser behavior can be controlled via the following options:</p>
<dl> 
 
<dd> <pre>configuration {
   recursivebrowser {
      /** Directory the file browser starts in. */
      directory: &quot;/some/directory&quot;;
      /** return 1 on cancel. */
      cancel-returns-1: true;
      /** filter entries using regex */
      filter-regex: &quot;(.*cache.*|.*\.o)&quot;;
      /** command */
      command: &quot;xdg-open&quot;;
   }
}
    </pre> </dd>
</dl> <h3>Entry history</h3>
<p>The number of previous inputs for the entry box can be modified by setting max-history on the entry box.</p>
<dl> 
 
<dd> <pre>configuration {
    entry  {
        max-history: 30;
    }
}
    </pre> </dd>
</dl>
<p>By default the file is stored in the systems cache directory, in a file called <b>rofi-entry-history.txt</b>.</p> <h3>Other</h3>
<dl> 
<dt><b>-drun-use-desktop-cache</b></dt> 
<dd>Build and use a cache with the content of desktop files. Usable for systems with slow hard drives.</dd> 
<dt><b>-drun-reload-desktop-cache</b></dt> 
<dd>If <b>drun-use-desktop-cache</b> is enabled, rebuild a cache with the content of desktop files.</dd> 
<dt><b>-drun-url-launcher</b> <i>command</i></dt> 
<dd>Command to open a Desktop Entry that is a Link.</dd> 
<dt><b>-pid</b> <i>path</i></dt> 
<dd>Make <b>rofi</b> create a pid file and check this on startup. The pid file prevents multiple <b>rofi</b> instances from running simultaneously. This is useful when running <b>rofi</b> from a key-binding daemon.</dd> 
<dt><b>-replace</b></dt> 
<dd>If rofi is already running, based on pid file, try to kill that instance.</dd> 
<dt><b>-display-{mode}</b> <i>string</i></dt> 
<dd>Set the name to use for mode. This is used as prompt and in combi-browser.</dd>
</dl> <p>It is now preferred to use the configuration file:</p>
<dl> 
 
<dd> <pre>configuration {
  {mode} {
    display-name: *string*;
  }
}
    </pre> </dd>
</dl> <dl> 
<dt><b>-[no-]click-to-exit</b></dt> 
<dd>Click the mouse outside the <b>rofi</b> window to exit.</dd>
</dl> <p>Default: <i>enabled</i></p> <dl> 
<dt><b>-global-kb</b> <b>-no-global-kb</b></dt> 
<dd>(wayland) Override the compositor’s keybindings, so that <b>rofi</b> can re-use them.</dd>
</dl> <p>Default: <i>disabled</i></p> <dl> 
<dt><b>-xserver-i300-workaround</b></dt> 
<dd>Workaround for bug in Xserver. See issue #611 and #1642 on the rofi issue tracker.</dd>
</dl> <p>Default: <i>disabled</i></p> <h2>PATTERN</h2>
<p>To launch commands (for example, when using the ssh launcher), the user can enter the used command-line. The following keys can be used that will be replaced at runtime:</p>
<dl> 
<dt>•</dt> 
<dd><b>{host}</b>: the host to connect to</dd> 
<dt>•</dt> 
<dd><b>{terminal}</b>: the configured terminal (see -terminal)</dd> 
<dt>•</dt> 
<dd><b>{ssh-client}</b>: the configured ssh client (see -ssh-client)</dd> 
<dt>•</dt> 
<dd><b>{cmd}</b>: the command to execute</dd> 
<dt>•</dt> 
<dd><b>{window}</b>: the window ID of the selected window (in <b>window-command</b>)</dd>
</dl>
<p>It processes the string as follows: <b>{key}</b> is replaced by its value, if <b>{key}</b> is not set it is removed. If the <b>{key}</b> is in between <b>[]</b> all the text between <b>[]</b> is removed if <b>{key}</b> is not set. Otherwise key is replaced and the <b>[]</b> are removed.</p>
<p>For example: <b>{ssh-client} [-p {port}] {host}</b></p> <h2>THEMING</h2>
<p>Please see <b>rofi-theme(5)</b> manpage for more information on theming.</p> <h2>KEY BINDINGS</h2>
<p>Please see the <b>rofi-keys(5)</b> manpage for the keybindings and how to set them up.</p>
<p>The keybinding can also be used for actions, when the action is executed the mentioned keystroke is inserted:</p> <h3>Timeout</h3>
<p>You can configure an action to be taken when rofi has not been interacted with for a certain amount of seconds. You can specify a keybinding to trigger after X seconds.</p>
<dl> 
 
<dd> <pre>configuration {
  timeout {
      delay:  15;
      action: &quot;kb-cancel&quot;;
  }
}
    </pre> </dd>
</dl> <h3>Input change</h3>
<p>When the input of the textbox changes:</p>
<dl> 
 
<dd> <pre>configuration {
  inputchange {
      action: &quot;kb-row-first&quot;;
  }
}
    </pre> </dd>
</dl> <h2>Available Modes</h2> <h3>window</h3>
<p>Show a list of all the windows and allow switching between them. Pressing the <b>delete-entry</b> binding (<b>shift-delete</b>) will close the window. Pressing the <b>accept-custom</b> binding (<b>control-enter</b> or <b>shift-enter</b>) will run a command on the window. (See option <b>window-command</b> );</p>
<p>If there is no match, it will try to launch the input.</p> <h3>windowcd</h3>
<p>Shows a list of the windows on the current desktop and allows switching between them. Pressing the <b>delete-entry</b> binding (<b>shift-delete</b>) will kill the window. Pressing the <b>accept-custom</b> binding (<b>control-enter</b> or <b>shift-enter</b>) will run a command on the window. (See option <b>window-command</b> );</p>
<p>If there is no match, it will try to launch the input.</p> <h3>run</h3>
<p>Shows a list of executables in <b>$PATH</b> and can launch them (optional in a terminal).</p>
<dl> 
<dt>•</dt> 
<dd>Pressing the <b>delete-entry</b> binding (<b>shift-delete</b>) will remove this entry from the run history.</dd> 
<dt>•</dt> 
<dd>Pressing the <b>accept-custom</b> binding (<b>control-enter</b>) will run the command as entered in the entry box.</dd> 
<dt>•</dt> 
<dd>Pressing the <b>accept-alt</b> binding (<b>shift-enter</b>) will run the command in a terminal.</dd>
</dl>
<p>When pressing the <b>mode-complete</b> binding (<b>Control-l</b>), you can use the File Browser mode to launch the application with a file as the first argument.</p> <h3>drun</h3>
<p>Same as the <b>run</b> launches, but the list is created from the installed desktop files. It automatically launches them in a terminal if specified in the Desktop File.</p>
<dl> 
<dt>•</dt> 
<dd>Pressing the <b>delete-entry</b> binding (<b>shift-delete</b>) will remove this entry from the run history.</dd> 
<dt>•</dt> 
<dd>Pressing the <b>accept-custom</b> binding (<b>control-enter</b>) will run the command as entered in the entry box.</dd> 
<dt>•</dt> 
<dd>Pressing the <b>accept-alt</b> binding (<b>shift-enter</b>) will run the command in a terminal.</dd>
</dl>
<p>When pressing the <b>mode-complete</b> binding (<b>Control-l</b>), you can use the File Browser mode to launch the application passing a file as argument if specified in the desktop file.</p>
<p>The DRUN mode tries to follow the XDG Desktop Entry Specification (https://freedesktop.org/wiki/Specifications/desktop-entry-spec/) and should be compatible with applications using this standard. Some applications create invalid desktop files, <b>rofi</b> will discard these entries. See the debugging section for more info on DRUN mode, this will print why desktop files are discarded.</p>
<p>There are a few advanced options to tweak the behaviour:</p>
<dl> 
 
<dd> <pre>configuration {
   drun {
      /** Scan the current users desktop for desktop files. */
      scan-desktop: true;
      /** Parse user desktop files. */
      parse-user:   true;
      /** Parse system desktop files. */
      parse-system: false;
      /** Disable DBusActivatable */
      DBusActivatable: false;
   }
}
    </pre> </dd>
</dl> <h3>ssh</h3>
<p>Shows a list of SSH targets based on your <b>ssh</b> config file, and allows to quickly <b>ssh</b> into them.</p> <h3>keys</h3>
<p>Shows a searchable list of key bindings.</p> <h3>script</h3>
<p>Allows custom scripted Modes to be added, see the <b>rofi-script(5)</b> manpage for more information.</p> <h3>combi</h3>
<p>Combines multiple modes in one list. Specify which modes are included with the <b>-combi-modes</b> option.</p>
<p>When using the combi mode, a <i>!bang</i> can be used to filter the results by modes. All modes that match the bang as a prefix are included. For example, say you have specified <b>-combi-modes</b> <b>run,window,windowcd</b>. If your query begins with the bang <b>!w</b>, only results from the <b>window</b> and <b>windowcd</b> modes are shown, even if the rest of the input text would match results from <b>run</b>.</p>
<p>If no match, the input is handled by the first combined modes.</p> <h2>FAQ</h2> <h3>The text in the window switcher is not nicely aligned</h3>
<p>Try using a mono-space font or tabs + the tab-stops setting..</p> <h3>The window is completely black</h3>
<p>Check quotes used on the command-line: you might have used <b>“</b> (“smart quotes”) instead of <b>&quot;</b> (“machine quotes”).</p> <h3>What does the icon in the top right show?</h3>
<p>The indicator shows:</p>
<dl> 
<dt>•</dt> 
<dd>`` Case insensitive and no sorting.</dd> 
<dt>•</dt> 
<dd><b>-</b> Case sensitivity enabled, no sorting.</dd> 
<dt>•</dt> 
<dd><b>+</b> Case insensitive and Sorting enabled</dd> 
<dt>•</dt> 
<dd><b>±</b> Sorting and Case sensitivity enabled”</dd>
</dl> <h3>Why do I see different icons for run,drun and window mode</h3>
<p>Each of these modes uses different methods of resolving the icon:</p>
<dl> 
<dt>•</dt> 
<dd>Window: It first uses the icon that the application exposes via the X11 Server, if none is set it does a lookup of the window Class name in the icon theme.</dd> 
<dt>•</dt> 
<dd>drun: It uses the icon set in the desktop file.</dd> 
<dt>•</dt> 
<dd>run: It does a lookup using the executable name.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Some basic usage examples of <b>rofi</b>:</p>
<p>Show the run dialog:</p>
<dl> 
 
<dd> <pre>    rofi -modes run -show run
    </pre> </dd>
</dl>
<p>Show the run dialog, and allow switching to Desktop File run dialog (<b>drun</b>):</p>
<dl> 
 
<dd> <pre>    rofi -modes run,drun -show run
    </pre> </dd>
</dl>
<p>Combine the run and Desktop File run dialog (<b>drun</b>):</p>
<dl> 
 
<dd> <pre>    rofi -modes combi -show combi -combi-modes run,drun
    </pre> </dd>
</dl>
<p>Combine the run and Desktop File run dialog (<b>drun</b>), and allow switching to window switcher:</p>
<dl> 
 
<dd> <pre>    rofi -modes combi,window -show combi -combi-modes run,drun
    </pre> </dd>
</dl>
<p>Pop up a text message claiming that this is the end:</p>
<dl> 
 
<dd> <pre>    rofi -e &quot;This is the end&quot;
    </pre> </dd>
</dl>
<p>Pop up a text message in red, bold font claiming that this is still the end:</p>
<dl> 
 
<dd> <pre>    rofi -e &quot;&lt;span color='red'&gt;&lt;b&gt;This is still the end&lt;/b&gt;&lt;/span&gt;&quot; -markup
    </pre> </dd>
</dl>
<p>Show all key bindings:</p>
<dl> 
 
<dd> <pre>    rofi -show keys
    </pre> </dd>
</dl> <h2>i3</h2>
<p>In i3 (http://i3wm.org/) you want to bind <b>rofi</b> to be launched on key release. Otherwise, it cannot grab the keyboard. See also the i3 manual (http://i3wm.org/docs/userguide.html):</p>
<p>Some tools (such as <b>import</b> or <b>xdotool</b>) might be unable to run upon a KeyPress event, because the keyboard/pointer is still grabbed. For these situations, the <b>--release</b> flag can be used, as it will execute the command after the keys have been released.</p> <h2>Hyprland</h2>
<p>Hyprland’s animations make the launching of <b>Rofi</b> feel slower then needed. To avoid this, add the following rule to your hyprland.conf file:</p>
<dl> 
 
<dd> <pre>layerrule = noanim,^(rofi)$
    </pre> </dd>
</dl>
<p>This disables the animations on the <b>Rofi</b> window.</p> <h2>LICENSE</h2>
<dl> 
 
<dd> <pre>    MIT/X11
    Permission is hereby granted, free of charge, to any person obtaining
    a copy of this software and associated documentation files (the
    &quot;Software&quot;), to deal in the Software without restriction, including
    without limitation the rights to use, copy, modify, merge, publish,
    distribute, sublicense, and/or sell copies of the Software, and to
    permit persons to whom the Software is furnished to do so, subject to
    the following conditions:
    The above copyright notice and this permission notice shall be
    included in all copies or substantial portions of the Software.
    THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS
    OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
    MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
    IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
    CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
    TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
    SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
    </pre> </dd>
</dl> <h2>WEBSITE</h2>
<p><b>rofi</b> website can be found here (https://github.com/davatorium/rofi/)</p> <h2>SUPPORT</h2>
<p><b>rofi</b> support can be obtained:</p>
<dl> 
<dt>•</dt> 
<dd>GitHub Discussions (https://github.com/davatorium/rofi/discussions)</dd> 
<dt>•</dt> 
<dd>IRC (irc://irc.libera.chat:6697/#rofi) (#rofi on irc.libera.chat),</dd>
</dl> <h2>DEBUGGING</h2>
<p>For more information see <b>rofi-debugging(5)</b> manpage.</p> <h2>ISSUE TRACKER</h2>
<p>The <b>rofi</b> issue tracker can be found here (https://github.com/davatorium/rofi/issues) Before creating an issue, consider posting a question on the discussion forum (https://github.com/davatorium/rofi/discussions) first. When creating an issue, please read this (https://github.com/davatorium/rofi/blob/master/.github/CONTRIBUTING.md) first.</p> <h2>SEE ALSO</h2>
<p><b>rofi-sensible-terminal(1)</b>, <b><a href="/docs/linux/man/1-dmenu/">dmenu</a>(1)</b>, <b>rofi-debugging(5)</b>, <b>rofi-theme(5)</b>, <b>rofi-script(5)</b>, <b>rofi-keys(5)</b>,<b>rofi-theme-selector(1)</b>,<b>rofi-dmenu(5)</b></p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Qball Cow &lt;qball@blame.services&gt;</dd> 
<dt>•</dt> 
<dd>Rasmus Steinke &lt;rasi@xssn.at&gt;</dd> 
<dt>•</dt> 
<dd>Morgane Glidic &lt;sardemff7+rofi@sardemff7.net&gt;</dd>
</dl>
<p>Original code based on work by: Sean Pringle (https://github.com/seanpringle/simpleswitcher) &lt;sean.pringle@gmail.com&gt;</p>
<p>For a full list of authors, check the <b>AUTHORS</b> file.</p>
