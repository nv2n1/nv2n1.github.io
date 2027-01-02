---
title: "fuzzel(1)"
name: "fuzzel"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fuzzel/"
description: "fuzzel – Wayland app launcher and picker"
---

<p>fuzzel – Wayland app launcher and picker</p> <h2>SYNOPSIS</h2>
<pre><code>fuzzel [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>As a launcher, <b>fuzzel</b> lists all available XDG applications in a searchable window.</p>
<p>With the <b>--dmenu</b> flag, fuzzel works like a general-purpose picker like dmenu, rofi or fzf. Options to choose from are provided on the STDIN and the selected option is printed to STDOUT.</p>
<p>The search box supports Emacs-like key bindings.</p>
<p>Many things can be configured with <b>fuzzel.ini</b>(5) or command line options:</p>
<p><b>--config</b>=<i>PATH</i></p>
<p>Path to configuration file, see <b>fuzzel.ini</b>(5) for details.</p>
<p><b>--check-config</b></p>
<p>Verify configuration and then exit with 0 if ok, otherwise exit with 1.</p>
<p><b>--cache</b>=<i>PATH</i></p>
<p>Use a custom cache location. Fuzzel uses this file to cache the most commonly launched applications (to be able to sort them at the top).</p><p>You can also use this option to enable caching of dmenu entries. It is recommended that you use a separate cache file for each &quot;type&quot; of dmenu invocation; i.e. one for the browser history, another for emojis etc.</p>
<p>Set to /dev/null to disable caching.</p>
<p>Default: <i>XDG_CACHE_HOME/fuzzel</i></p> <p><b>-o</b>,<b>--output</b>=<i>OUTPUT</i></p>
<p>Specifies the monitor to display the window on. Autocompletion is available for zsh and fish, or you can list the available outputs with <b>wlr-randr</b> or with Sway using <b>swaymsg -t get_outputs</b>.</p><p>Example: <i>DP-1</i></p>
<p>Default: Let the compositor choose output.</p> <p><b>-f</b>,<b>--font</b>=<i>FONT</i>[,<i>FALLBACK1</i>,<i>FALLBACK2</i>,...]</p>
<p>Comma separated list of primary font, and fallback fonts, in FontConfig format. See <b>FONT FORMAT</b>. Default: <i>monospace</i>.</p>
<p><b>--use-bold</b></p>
<p>Allow fuzzel to use bold fonts.</p>
<p><b>-D</b>,<b>--dpi-aware</b>=<i>no|yes|auto</i></p>
<p>When set to <b>yes</b>, fonts are sized using the monitor's DPI, making a font of a given point size have the same physical size, regardless of monitor.</p><p>In this mode, the monitor's scaling factor is ignored; doubling the scaling factor will <b>not</b> double the font size.</p>
<p>When set to <b>no</b>, the monitor's DPI is ignored. The font is instead sized using the monitor's scaling factor; doubling the scaling factor <b>does</b> double the font size.</p>
<p>Finally, if set to <b>auto</b>, fonts will be sized using the monitor's DPI if <i>all</i> monitors have a scaling factor of 1. If at least one monitor as a scaling factor larger than 1 (regardless of whether the fuzzel window is mapped on that monitor or not), fonts will be scaled using the scaling factor.</p>
<p>Note that this option typically does not work with bitmap fonts, which only contains a pre-defined set of sizes, and cannot be dynamically scaled. Whichever size (of the available ones) that best matches the DPI or scaling factor, will be used.</p>
<p>Also note that if the font size has been specified in pixels (<b>:pixelsize=</b><i>N</i>, instead of <b>:size=</b><i>N</i>), DPI scaling (<b>dpi-aware=yes</b>) will have no effect (the specified pixel size will be used as is). But, if the monitor's scaling factor is used to size the font (<b>dpi-aware=no</b>), the font's pixel size will be multiplied with the scaling factor.</p>
<p>Default: <i>auto</i></p> <p><b>-p</b>,<b>--prompt</b>=<i>PROMPT</i></p>
<p>Prompt to use. Default: <i>&gt; </i>.</p>
<p><b>--prompt-only</b>=<i>PROMPT</i></p>
<p>Same as <b>--prompt</b>, but in <b>--dmenu</b> mode it also:</p><ul> <li>does not read anything from STDIN</li> <li>sets <b>--lines</b> to 0</li>
</ul>
<p>In non-dmenu mode it behaves exactly like <b>--prompt</b>.</p> <p><b>--placeholder</b>=<i>TEXT</i></p>
<p>Text to display as placeholder in the input box. Default: empty.</p>
<p><b>--search</b>=<i>TEXT</i></p>
<p>Initial search/filter string. This option pre-fills the input box with the specified string, letting you pre-filter the result.</p>
<p><b>-i</b></p>
<p>Ignored; for compatibility with other, similar utilities (where <b>-i</b> means &quot;case insensitive search&quot;).</p>
<p><b>--icon-theme</b>=<i>NAME</i></p>
<p>Icon theme to use. Note that this option is case sensitive; the name must match the theme's folder name.</p><p>Example: <i>Adwaita</i>.</p>
<p>Default: <i>hicolor</i>.</p> <p><b>-I</b>,<b>--no-icons</b></p>
<p>Do not render any icons.</p>
<p><b>--hide-before-typing</b></p>
<p>Hide application list until something is typed.</p>
<p><b>-F</b>,<b>--fields</b>=<i>FIELDS</i></p>
<p>Comma separated list of XDG Desktop entry fields to match against:</p>
<ul> <li><b>filename</b>: the .desktop file's filename</li> <li><b>name</b>: the application's name (title)</li> <li><b>generic</b>: the application's generic name</li> <li><b>exec</b>: the applications's executable, as specified in the desktop file. Note: may include command line options as well.</li> <li><b>keywords</b>: the application's keywords</li> <li><b>categories</b>: the application's categories</li> <li><b>comment</b>: the application's comment</li>
</ul>
<p>Default: <i>filename,name,generic</i></p> <p><b>--password</b>=[<i>CHARACTER</i>]</p>
<p>Password input. Render all typed text as <i>CHARACTER</i>. If <i>CHARACTER</i> is omitted, a <b>*</b> will be used.</p>
<p><b>-T</b>,<b>--terminal</b>=<i>TERMINAL ARGS</i></p>
<p>Command to launch XDG applications with the property <b>Terminal=true</b> (<i>htop</i>, for example). Example: <i>xterm -e</i>. Default: <i>not set</i>.</p>
<p><b>-a</b>,<b>--anchor</b>=<i>ANCHOR</i></p>
<p>Set window anchor, i.e. where on screen the window will be displayed. You can choose one from:</p>
<ul> <li>top-left</li> <li>top</li> <li>top-right</li> <li>left</li> <li>center</li> <li>right</li> <li>bottom-left</li> <li>bottom</li> <li>bottom-right</li>
</ul>
<p>Default: <i>center</i></p> <p><b>--x-margin</b>=<i>MARGIN</i></p>
<p>Horizontal margin away from the anchor point in pixels. Default: <i>0</i>.</p><p>Note: this option has no effect when anchor=center, top or bottom.</p> <p><b>--y-margin</b>=<i>MARGIN</i></p>
<p>Vertical margin away from the anchor point in pixels. Default: <i>0</i>.</p><p>Note: this option has no effect when anchor=center, left or right.</p> <p><b>--select</b>=<i>STRING</i></p>
<p>Select the first entry that matches the given string (case insensitive).</p>
<p><b>--select-index</b>=INDEX</p>
<p>Select the entry with index, not compatible with --select.</p>
<p><b>-l</b>,<b>--lines</b>=COUNT</p>
<p>The (maximum) number of matches to display. This dictates the window height. Default: <i>15</i>.</p>
<p><b>-w</b>,<b>--width</b></p>
<p>Window width, in characters. Margins and borders not included. Default: <i>30</i>.</p>
<p><b>--tabs</b>=<i>COUNT</i></p>
<p>Number of spaces a tab is expanded to. Default: <i>8</i>.</p>
<p><b>-x</b>,<b>--horizontal-pad</b>=<i>PAD</i></p>
<p>Horizontal padding between border and icons and text. In pixels, subject to output scaling. Default: <i>40</i>.</p>
<p><b>-y</b>,<b>--vertical-pad</b>=<i>PAD</i></p>
<p>Vertical padding between border and text. In pixels, subject to output scaling. Default: <i>8</i>.</p>
<p><b>-P</b>,<b>--inner-pad</b>=<i>PAD</i></p>
<p>Vertical padding between prompt and match list. In pixels, subject to output scaling. Default: <i>0</i>.</p>
<p><b>-b</b>,<b>--background</b>=<i>HEX</i></p>
<p>Background color. See <b>COLORS</b>. Default: <i>fdf6e3ff</i>.</p>
<p><b>-t</b>,<b>--text-color</b>=<i>HEX</i></p>
<p>Text color. See <b>COLORS</b>. Default: <i>657b83ff</i>.</p>
<p><b>--prompt-color</b>=<i>HEX</i></p>
<p>Text (foreground) color of prompt character(s). See <b>COLORS</b>. Default: <i>586e75ff</i>.</p>
<p><b>--placeholder-color</b>=<i>HEX</i></p>
<p>Text (foreground) color of the placeholder string. See <b>COLORS</b>. Default: <i>93a1a1ff</i>.</p>
<p><b>--input-color</b>=<i>HEX</i></p>
<p>Text (foreground) color of input string. See <b>COLORS</b>. Default: <i>657b83ff</i>.</p>
<p><b>-m</b>,<b>--match-color</b>=<i>HEX</i></p>
<p>The color of matching substring(s). As you start typing in the search box, the matching part in each application's name is highlighted with this color. See <b>COLORS</b>. Default: <i>cb4b16ff</i>.</p>
<p><b>-s</b>,<b>--selection-color</b>=<i>HEX</i></p>
<p>The color to use as background of the currently selected application. See <b>COLORS</b>. Default: <i>eee8d5ff</i>.</p>
<p><b>-S</b>,<b>--selection-text-color</b>=<i>HEX</i></p>
<p>The text color of the currently selected application. See <b>COLORS</b>. Default: <i>586e75ff</i>.</p>
<p><b>-M</b>,<b>--selection-match-color</b>=<i>HEX</i></p>
<p>The color of matching substring(s) of the currently selected application. As you start typing in the search box, the matching part in each application's name is highlighted with this color. See <b>COLORS</b>. Default: <i>cb4b16ff</i>.</p>
<p><b>--counter-color</b>=<i>HEX</i></p>
<p>The color of the match count stats printed at the right-hand side of the input prompt. See <b>COLORS</b>. Default: <i>93a1a1ff</i>.</p>
<p><b>-B</b>,<b>--border-width</b>=<i>INT</i></p>
<p>The width of the surrounding border, in pixels (subject to output scaling). Default: <i>1</i>.</p>
<p><b>-r</b>,<b>--border-radius</b>=<i>INT</i></p>
<p>The corner curvature, subject to output scaling. Larger means more rounded corners. 0 disables rounded corners. Default: <i>10</i>.</p>
<p><b>-C</b>,<b>--border-color</b>=<i>HEX</i></p>
<p>The color of the border. See <b>COLORS</b>. Default: <i>002b36ff</i>.</p>
<p><b>--show-actions</b></p>
<p>Include desktop actions in the list. Desktop actions are alternative actions some desktop entries have. Examples include &quot;New Window&quot;, &quot;New Document&quot;, etc.</p>
<p><b>--match-mode</b>=<i>exact</i>|<i>fzf</i>|<i>fuzzy</i></p>
<p>Defines how what you type is matched. See <b>fuzzel.ini</b>(5) for details. The default is <b>fzf</b>.</p>
<p><b>--no-sort</b></p>
<p>Do not sort the result.</p>
<p><b>--counter</b></p>
<p>Display the match count.</p>
<p><b>--filter-desktop</b>=[<i>no</i>]</p>
<p>Filter the visible desktop entries based on the value of XDG_CURRENT_DESKTOP. If the optional parameter is &quot;no&quot;, explicitly disables filtering.</p>
<p><b>--fuzzy-min-length</b>=<i>VALUE</i></p>
<p>Search strings shorter than this will not by fuzzy matched. Default: <i>3</i>.</p>
<p><b>--fuzzy-max-length-discrepancy</b>=<i>VALUE</i></p>
<p>Maximum allowed length difference between the search string, and a fuzzy match. Larger values result in more fuzzy matches. Default: <i>2</i>.</p>
<p><b>--fuzzy-max-distance</b>=<i>VALUE</i></p>
<p>Maximum allowed levenshtein distance between the search string, and a fuzzy match. Larger values result in more fuzzy matches. Default: <i>1</i>.</p>
<p><b>--line-height</b>=<i>HEIGHT</i></p>
<p>Override line height from font metrics. In points by default, but can be specified as pixels by appending 'px' (i.e. <b>--line-height=16px</b>). Default: <i>not set</i>.</p>
<p><b>--letter-spacing</b>=<i>AMOUNT</i></p>
<p>Additional space between letters. In points by default, but can be specified as pixels by appending 'px' (i.e. <b>letter-spacing=5px</b>). Negative values are supported. Default: <i>0</i>.</p>
<p><b>--layer</b>=<i>top</i>|<i>overlay</i></p>
<p>Which layer to render the fuzzel window on. Valid values are <b>top</b> and <b>overlay</b>.</p><p><b>top</b> renders above normal windows, but typically below fullscreen windows and lock screens.</p>
<p><b>overlay</b> renders on top of both normal windows and fullscreen windows. Note that the order is undefined if several windows use the same layer. Since e.g. lock screens typically use <b>overlay</b>, that means fuzzel may or may not appear on top of a lock screen.</p>
<p>Default: <i>top</i></p> <p><b>--keyboard-focus</b>=<i>exclusive</i>|<i>on-demand</i></p>
<p>Keyboard focusing mode, valid modes are <b>exclusive</b> and <b>on-demand</b>.</p><p><b>exclusive</b> locks keyboard focus to fuzzel, receiving all keyboard input until closed.</p>
<p><b>on-demand</b> makes fuzzel focus like a regular window, allowing other windows to take keyboard focus by e.g. clicking on them. By default switching keyboard focus will immediately close fuzzel, using <b>--no-exit-on-keyboard-focus-loss</b> allows interacting with other windows while fuzzel is open.</p>
<p>Default: <i>exclusive</i></p> <p><b>--no-exit-on-keyboard-focus-loss</b></p>
<p>Do not exit when losing keyboard focus. This can be useful on compositors where enabling &quot;focus-follows-mouse&quot; causes fuzzel to exit as soon as the mouse is moved over another window. Sway (at least up to, and including 1.7) exhibits this behavior.</p>
<p><b>--launch-prefix</b>=<i>COMMAND</i></p>
<p>Command to launch XDG applications with. If set, fuzzel will pass the Desktop File ID of the chosen application (see the Desktop Entry specification) in the FUZZEL_DESKTOP_FILE_ID environment variables. Default: <i>not set</i>.</p>
<p><b>--list-executables-in-path</b></p>
<p>Include executables from the PATH environment variable. Applies to the normal application mode, not the dmenu mode.</p>
<p><b>--render-workers</b>=<i>COUNT</i></p>
<p>Number of threads to use for rendering. Set to 0 to disable multithreading. Default: the number of available logical CPUs (including SMT). Note that this is not always the best value. In some cases, the number of physical <i>cores</i> is better.</p>
<p><b>--match-workers</b>=<i>COUNT</i></p>
<p>Number of threads to use for matching. Set to 0 to disable multithreading. Default: the number of available logical CPUs (including SMT). Note that this is not always the best value. In some cases, the number of physical <i>cores</i> is better.</p>
<p><b>--delayed-filter-ms</b>=<i>TIME_MS</i></p>
<p>Time, in milliseconds, to delay refiltering when there are more matches than <b>--delayed-filter-limit</b>. Default: <i>300</i>.</p>
<p><b>--delayed-filter-limit</b>=<i>N</i></p>
<p>When there are more matches than this, switch from immediate refiltering to delayed refiltering (see <b>--delayed-filter-ms</b>). Default: <i>20000</i>.</p>
<p><b>-d</b>,<b>--dmenu</b></p>
<p>dmenu compatibility mode. In this mode, the list entries are read from stdin (newline separated). The selected entry is printed to stdout. If the input string does not match any of the entries, the input string is printed as is on stdout.</p><p>Alternatively, you can symlink the fuzzel binary to <b>dmenu</b>. Fuzzel will then start in dmenu mode, without the <b>--dmenu</b> argument.</p>
<p>Fuzzel also supports icons, using Rofi's extended dmenu protocol. To set an icon for an entry, append <b>\0icon\x1f&lt;icon-name&gt;</b>. Example:</p>

<p>echo -en &quot;Firefox\0icon\x1ffirefox&quot; | fuzzel --dmenu</p> <p><b>--dmenu0</b></p>
<p>Like <b>--dmenu</b>, but input is NUL separated instead of newline separated. Note that in this mode, icons are not supported.</p>
<p><b>--index</b></p>
<p>Print selected entry's index instead of its text. Index values start with zero for the first entry. dmenu mode only.</p>
<p><b>--with-nth</b>=<i>N</i></p>
<p>Display the N:th column (tab separated) of each input line. When selected, the full input line is printed on stdout. dmenu mode only.</p><p>Example:</p> <pre>printf &quot;1tFirstn2tSecond&quot; | fuzzel -d --with-nth=2</pre> <p>This will display the entries <b>First</b> and <b>Second</b>. When one of them is selected, the full input line (tabs included) are printed on stdout.</p>
<p>Setting it to <b>0</b> is the same as not specifying <b>--with-nth</b> at all.</p> <p><b>--accept-nth</b>=<i>N</i></p>
<p>Output the N:th column (tab separated) of each input line to stdout. dmenu mode only.</p><p>Example:</p> <pre>printf &quot;1tFirstn2tSecond&quot; | fuzzel -d --accept-nth=2</pre> <p>This will display the entries <b>1 First</b> and <b>2 Second</b>. Depending on which one is selected, <b>First</b> or <b>Second</b> will be printed to stdout.</p>
<p>Setting it to <b>0</b> is the same as not specifying <b>--accept-nth</b> at all.</p> <p><b>-R</b>,<b>--no-run-if-empty</b></p>
<p>Exit immediately, without showing the UI, if stdin is empty. dmenu mode only.</p>
<p><b>--log-level</b>={<b>info</b>,<b>warning</b>,<b>error</b>,<b>none</b>}</p>
<p>Log level, used both for log output on stderr as well as syslog. Default: <i>warning</i>.</p>
<p><b>--log-colorize</b>=[{<b>never</b>,<b>always</b>,<b>auto</b>}]</p>
<p>Enables or disables colorization of log output on stderr.</p>
<p><b>--log-no-syslog</b></p>
<p>Disables syslog logging. Logging is only done on stderr.</p>
<p><b>-v</b>,<b>--version</b></p>
<p>Show the version number and quit</p> <h2>CONFIGURATION</h2>
<p>fuzzel will search for a configuration file in the following locations, in this order:</p>
 <ul> <li><b>XDG_CONFIG_HOME/fuzzel/fuzzel.ini</b> (defaulting to <b>~/.config/fuzzel/fuzzel.ini</b> if unset)</li> <li><b>XDG_CONFIG_DIRS/fuzzel/fuzzel.ini</b> (defaulting to <b>/etc/xdg/fuzzel/fuzzel.ini</b> if unset)</li>
</ul> <p>An example configuration file containing all options with their default value commented out will usually be installed to <b>/etc/xdg/fuzzel/fuzzel.ini</b>.</p>
<p>For more information, see <b>fuzzel.ini</b>(5).</p> <h2>LOCALIZATION</h2>
<p>Fuzzel uses the localized strings from the .desktop files by default. To disable this, run fuzzel with <b>LC_MESSAGES=C</b>.</p> <h2>FONT FORMAT</h2>
<p>The font is specified in FontConfig syntax. That is, a colon-separated list of font name and font options.</p>
<p><i>Examples</i>:</p>
<ul> <li>Dina:weight=bold:slant=italic</li> <li>Arial:size=12</li>
</ul> <h2>COLORS</h2>
<p>All colors must be specified as a RGBA quadruple, in hex format, without a leading '0x'.</p>
<p><i>EXAMPLES</i>:</p>
<ul> <li>white: <b>ffffffff</b> (no transparency)</li> <li>black: <b>000000ff</b> (no transparency)</li> <li>black: <b>00000010</b> (semi-transparent)</li> <li>red: <b>ff0000ff</b> (no transparency)</li>
</ul>
<p>The default color scheme is <i>Solarized</i>.</p> <h2>FILES</h2>
<p><i>$XDG_CACHE_HOME/fuzzel</i></p>
<p>Stores a list of applications and their launch count. This allows fuzzel to sort frequently launched applications at the top.</p>
<p><i>$XDG_RUNTIME_DIR/fuzzel-$WAYLAND_DISPLAY.lock</i></p>
<p>Lock file, used to prevent multiple fuzzel instances from running at the same time.</p> <h2>SEE ALSO</h2>
<ul> <li><b>fuzzel.ini</b>(5)</li> <li><b>https://specifications.freedesktop.org/desktop-entry-spec/desktop-entry-spec-latest.html</b></li> <li><b>https://codeberg.org/dnkl/fuzzel</b></li>
</ul>
