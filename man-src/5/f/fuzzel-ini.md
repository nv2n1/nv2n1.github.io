---
title: "fuzzel.ini(5)"
name: "fuzzel-ini"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fuzzel-ini/"
description: "fuzzel.ini – configuration file for fuzzel(1)"
---

<p>fuzzel.ini – configuration file for <b>fuzzel</b>(1)</p> <h2>DESCRIPTION</h2>
<p><b>fuzzel</b> uses the standard <i>unix configuration format</i>, with section based key/value pairs. The default section is usually unnamed, i.e. not prefixed with a <i>[section]</i>. However it can also be explicitly named <i>[main]</i>, say if it needs to be reopened after any of the other sections.</p>
<p>fuzzel will search for a configuration file in the following locations, in this order:</p>
 <ul> <li><b>XDG_CONFIG_HOME/fuzzel/fuzzel.ini</b> (defaulting to <b>~/.config/fuzzel/fuzzel.ini</b> if unset)</li> <li><b>XDG_CONFIG_DIRS/fuzzel/fuzzel.ini</b> (defaulting to <b>/etc/xdg/fuzzel/fuzzel.ini</b> if unset)</li>
</ul> <p>An example configuration file containing all options with their default value commented out will usually be installed to <b>/etc/xdg/fuzzel/fuzzel.ini</b>.</p> <h2>SECTION: main</h2>
<p><b>include</b></p>
<p>Absolute path to configuration file to import.</p><p>The import file has its own section scope. I.e. the including configuration is still in the default section after the include, regardless of which section the included file ends in.</p>
 <ul> <li>The path must be an absolute path, or start with <b>~/</b>.</li> <li>Multiple include directives are allowed, but only one path per directive.</li> <li>Nested imports are allowed.</li>
</ul> <p>Default: <i>not set</i>.</p> <p><b>output</b></p>
<p>Output (monitor) to display on. You can list the available outputs with <b>wlr-randr</b> or with Sway using <b>swaymsg -t get_outputs</b>.</p><p>Example: <i>DP-1</i></p>
<p>Default: Not set-- let the compositor choose output.</p> <p><b>font</b></p>
<p>Comma separated list of fonts to use, in fontconfig format. That is, a font name followed by a list of colon-separated options. Most noteworthy is <b>:size=n</b>, which is used to set the font size. Note that the font size is also affected by the <b>dpi-aware</b> option.</p><p>Examples:</p> <ul> <li>Dina:weight=bold:slant=italic</li> <li>Courier New:size=12</li> <li>Fantasque Sans Mono:fontfeatures=ss01</li>
</ul> <p>Default: <i>monospace</i>.</p> <p><b>use-bold</b></p>
<p>Boolean. When set, fuzzel may use bold fonts. For example, for the currently selected item. Default: <i>no</i></p>
<p><b>dpi-aware</b></p>
<p><b>auto</b>, <b>yes</b>, or <b>no</b>.</p><p>When set to <b>yes</b>, fonts are sized using the monitor's DPI, making a font of a given size have the same physical size, regardless of monitor.</p>
<p>In this mode, the monitor's scaling factor is ignored; doubling the scaling factor will <b>not</b> double the font size.</p>
<p>When set to <b>no</b>, the monitor's DPI is ignored. The font is instead sized using the monitor's scaling factor; doubling the scaling factor <b>does</b> double the font size.</p>
<p>Finally, if set to <b>auto</b>, fonts will be sized using the monitor's DPI if <i>all</i> monitors have a scaling factor of 1. If at least one monitor as a scaling factor larger than 1 (regardless of whether the fuzzel window is mapped on that monitor or not), fonts will be scaled using the scaling factor.</p>
<p>Note that this option typically does not work with bitmap fonts, which only contains a pre-defined set of sizes, and cannot be dynamically scaled. Whichever size (of the available ones) that best matches the DPI or scaling factor, will be used.</p>
<p>Also note that if the font size has been specified in pixels (<b>:pixelsize=</b><i>N</i>, instead of <b>:size=</b><i>N</i>), DPI scaling (<b>dpi-aware=yes</b>) will have no effect (the specified pixel size will be used as is). But, if the monitor's scaling factor is used to size the font (<b>dpi-aware=no</b>), the font's pixel size will be multiplied with the scaling factor.</p>
<p>Default: <i>auto</i>.</p> <p><b>placeholder</b></p>
<p>Text to display as placeholder in the input box. Default: empty.</p>
<p><b>prompt</b></p>
<p>String to use as input prompt. Note that trailing spaces are trimmed, unless the string is quoted. Default: <i>&quot;&gt; &quot;</i>.</p>
<p><b>icon-theme</b></p>
<p>Icon theme. Note that the name is case sensitive. Default: <i>hicolor</i>.</p>
<p><b>icons-enabled</b></p>
<p>Boolean. When enabled, application icons (from the selected <b>icon-theme</b>) will be rendered. Default: <i>yes</i>.</p>
<p><b>hide-before-typing</b></p>
<p>Boolean. When enabled, application list will be hidden until the first letter is typed. When the prompt is cleared again, the list will appear. Default: <i>no</i>.</p>
<p><b>fields</b></p>
<p>Comma separated list of XDG Desktop entry fields to match against.</p><p>Even though fuzzel only displays the application names, matching can (and by default is) be done against other fields as well. Supported fields are:</p>

<ul> <li>filename</li> <li>name</li> <li>generic</li> <li>exec</li> <li>categories</li> <li>keywords</li> <li>comment</li>
</ul>
<p>&quot;filename&quot; is the &quot;.desktop&quot; file name.</p>
<p>Default: <i>filename,name,generic</i>.</p> <p><b>password-character</b></p>
<p>Default character to use with the command line option <b>--password</b>. Note that this can be overridden on the command line, by explicitly specifying the character with <b>--password=X</b>. Default: <i>*</i>.</p>
<p><b>match-mode</b></p>
<p>One of <b>exact</b>, <b>fzf</b> and <b>fuzzy</b>.</p><p><b>exact</b>: what you type is matched exactly against each field in the <b>fields</b> list.</p>
<p><b>fzf</b>: fzf-style matching, where substrings from what you have typed are matched against each field in the <b>fields</b> list.</p>
<p><b>fuzzy</b>: levenshtein-based fuzzy matching of what you have typed against each field in the <b>fields</b> list.</p>
<p>Default: <i>fzf</i></p> <p><b>sort-result</b></p>
<p>Boolean. Whether to sort the result or not. Disabling sorting means no comparisons will be made between match results. I.e. launch count, match length, etc will be ignored. This effectively disables the cache (though, the cache is still updated on exit).</p><p>This can improve search latency when searching very large data sets.</p>
<p>Default: <i>yes</i></p> <p><b>match-counter</b></p>
<p>Boolean. When enabled, the match count and total count is displayed on the right-hand side of the input prompt. Disabling the counter also improves performance when loading a very large number of dmenu entries from STDIN.</p><p>Default: <i>no</i>.</p> <p><b>filter-desktop</b></p>
<p>Boolean. Filter desktop files based on the value of XDG_CURRENT_DESKTOP.</p>
<p><b>show-actions</b></p>
<p>Boolean. Some desktop files define &quot;actions&quot;, in addition to the application itself. Examples are &quot;new window&quot;, &quot;preferences&quot;, etc. When this option is enabled, those actions will be listed by fuzzel. Default: <i>no</i>.</p>
<p><b>terminal</b></p>
<p>terminal command to use when launching 'terminal' programs, e.g. &quot;xterm -e&quot;. Default: <i>$TERMINAL -e</i>.</p>
<p><b>list-executables-in-path</b></p>
<p>Boolean. When enabled, the list will include executables from the PATH environment variable. Default: <i>no</i>.</p>
<p><b>launch-prefix</b></p>
<p>Prefix to add before argv of executed program. If set, fuzzel will pass the Desktop File ID of the chosen application (see the Desktop Entry specification) in the FUZZEL_DESKTOP_FILE_ID environment variables. Default: <i>not set</i>.</p>
<p><b>anchor</b></p>
<p>Set window anchor, i.e. where on screen the window will be displayed. You can choose one from:</p>
<ul> <li>top-left</li> <li>top</li> <li>top-right</li> <li>left</li> <li>center</li> <li>right</li> <li>bottom-left</li> <li>bottom</li> <li>bottom-right</li>
</ul>
<p>Default: <i>center</i></p> <p><b>x-margin</b></p>
<p>Horizontal margin away from the anchor point in pixels. Default: <i>0</i>.</p><p>Note: this option has no effect when anchor=center, top or bottom.</p> <p><b>y-margin</b></p>
<p>Vertical margin away from the anchor point in pixels. Default: <i>0</i>.</p><p>Note: this option has no effect when anchor=center, left or right.</p> <p><b>lines</b></p>
<p>Number of matches to show. Default: <i>15</i>.</p>
<p><b>width</b></p>
<p>Window width, in characters. Border and margins are not included in this. Default: <i>30</i>.</p>
<p><b>tabs</b></p>
<p>Number of spaces a tab is expanded to. Default: <i>8</i>.</p>
<p><b>horizontal-pad</b></p>
<p>Horizontal padding, in pixels, between border and content. Default: <i>40</i>.</p>
<p><b>vertical-pad</b></p>
<p>Vertical padding, in pixels, between border and content. Default: <i>8</i>.</p>
<p><b>inner-pad</b></p>
<p>Vertical padding between prompt and match list, in pixels. Default: <i>0</i>.</p>
<p><b>image-size-ratio</b></p>
<p>The ratio of the large image displayed when there are only a &quot;few&quot; matches, compared to the full window size. Set to 1 to disable the the large images. Default: <i>0.5</i>.</p>
<p><b>line-height</b></p>
<p>Override line height from font metrics. Default: use font metrics.</p>
<p><b>letter-spacing</b></p>
<p>Additional letter spacing. Negative values are allowed. Default: <i>0</i>.</p>
<p><b>layer</b></p>
<p>Which layer to render the fuzzel window on. Valid values are <b>top</b> and <b>overlay</b>.</p><p><b>top</b> renders above normal windows, but typically below fullscreen windows and lock screens.</p>
<p><b>overlay</b> renders on top of both normal windows and fullscreen windows. Note that the order is undefined if several windows use the same layer. Since e.g. lock screens typically use <b>overlay</b>, that means fuzzel may or may not appear on top of a lock screen.</p>
<p>Default: <i>overlay</i></p> <p><b>keyboard-focus</b></p>
<p>Keyboard focusing mode, valid modes are <b>exclusive</b> and <b>on-demand</b>.</p><p><b>exclusive</b> locks keyboard focus to fuzzel, receiving all keyboard input until closed.</p>
<p><b>on-demand</b> makes fuzzel focus like a regular window, allowing other windows to take keyboard focus by e.g. clicking on them. By default switching keyboard focus will immediately close fuzzel, using <b>exit-on-keyboard-focus-loss=no</b> allows interacting with other windows while fuzzel is open.</p>
<p>Default: <i>exclusive</i></p> <p><b>exit-on-keyboard-focus-loss</b></p>
<p>Boolean. If true, exit when the fuzzel window loses keyboard focus.</p><p>Setting this to false can be useful on compositors where enabling &quot;focus-follows-mouse&quot; causes fuzzel to exit as soon as the mouse is moved over another window. Sway (&lt;= 1.7) exhibits this behavior, for example.</p>
<p>Default: <i>yes</i></p> <p><b>render-workers</b></p>
<p>Number of threads to use for rendering. Set to 0 to disable multithreading. Default: the number of available logical CPUs (including SMT). Note that this is not always the best value. In some cases, the number of physical <i>cores</i> is better.</p>
<p><b>match-workers</b></p>
<p>Number of threads to use for matching. Set to 0 to disable multithreading. Default: the number of available logical CPUs (including SMT). Note that this is not always the best value. In some cases, the number of physical <i>cores</i> is better.</p>
<p><b>delayed-filter-ms</b></p>
<p>Time, in milliseconds, to delay refiltering when there are more matches than <b>delayed-filter-limit</b>. Default: <i>300</i>.</p>
<p><b>delayed-filter-limit</b></p>
<p>When there are more matches than this, switch from immediate refiltering to delayed refiltering (see <b>delayed-filter-ms</b>). Default: <i>20000</i>.</p>
<p><b>cache</b></p>
<p>Specify the default cache location. If unset, <b>$XDG_CACHE_HOME/fuzzel</b> will be used. Set to <b>/dev/null</b> to disable caching. Default: <i>not set</i>.</p> <h2>SECTION: colors</h2>
<p>All color values are in RGBA.</p>
<p><b>background</b></p>
<p>Background color. Default: <i>fdf6e3ff</i>.</p>
<p><b>text</b></p>
<p>Text (foreground) color of unselected entries. Default: <i>657b83ff</i>.</p>
<p><b>prompt</b></p>
<p>Text (foreground) color of prompt character(s). Default: <i>586e75ff</i>.</p>
<p><b>placeholder</b></p>
<p>Text (foreground) color of the placeholder string. Default: <i>93a1a1ff</i>.</p>
<p><b>input</b></p>
<p>Text (foreground) color of input string. Default: <i>657b83ff</i>.</p>
<p><b>match</b></p>
<p>Text (foreground) color of the matched substring. Default: <i>cb4b16ff</i>.</p>
<p><b>selection</b></p>
<p>Background color of the selected entry. Default: <i>eee8d5ff</i>.</p>
<p><b>selection-text</b></p>
<p>Text (foreground) color of the selected entry. Default: <i>586e75ff</i>.</p>
<p><b>selection-match</b></p>
<p>Text (foreground) color of the matched substring of the selected entry. Default: <i>cb4b16ff</i>.</p>
<p><b>counter</b>=<i>HEX</i></p>
<p>The color of the match count stats printed at the right-hand side of the input prompt. See <b>COLORS</b>. Default: <i>93a1a1ff</i>.</p>
<p><b>border</b></p>
<p>Border color. Default: <i>002b36ff</i>.</p> <h2>SECTION: border</h2>
<p><b>width</b></p>
<p>Width of the border, in pixels. Default: <i>1</i>.</p>
<p><b>radius</b></p>
<p>Amount of corner &quot;roundness&quot;. Default: <i>10</i>.</p> <h2>SECTION: dmenu</h2>
<p><b>mode</b></p>
<p>One of <b>text</b> or <b>index</b>. Determines what fuzzel prints on stdout when an entry is selected: <b>text</b> prints the entry itself, <b>index</b> prints the index of the selected entry. Index values start at zero for the first entry. Default: <i>text</i>.</p>
<p><b>exit-immediately-if-empty</b></p>
<p>Boolean. If enabled, fuzzel will not run at all (i.e. it will not open a window, and will not print anything on stdout) if there's nothing on stdin. Default: <i>no</i>.</p> <h2>SECTION: key-bindings</h2>
<p>This section lets you override the default key bindings.</p>
<p>The general format is <i>action=combo1...comboN</i>. That is, each action may have one or more key combinations, space separated. Each combination is in the form <i>mod1+mod2+key</i>. The names of the modifiers and the key <b>must</b> be valid XKB key names.</p>
<p>Note that if <b>Shift</b> is one of the modifiers, the <i>key</i> <b>must not</b> be in upper case. For example, <b>Control+Shift+V</b> will never trigger, but <b>Control+Shift+v</b> will.</p>
<p>Note that <b>Alt</b> is usually called <b>Mod1</b>.</p>
<p><b>xkbcli interactive-wayland</b> can be useful for finding keysym names.</p>
<p>A key combination can only be mapped to <b>one</b> action. Lets say you want to bind <b>Control+k</b> to <b>next</b>. Since this is the default shortcut for <b>delete-line-forward</b>, you must unmap the default binding. This can be done by setting <i>action=none</i>; e.g. <b>delete-line-forward=none</b>.</p>
<p><b>cancel</b></p>
<p>Quit fuzzel without executing anything. Default: <i>Control+g</i> <i>Control+c Control+bracketleft Escape</i>.</p>
<p><b>execute</b></p>
<p>Execute the currently selected entry. Or, in dmenu mode, print the selected entry on stdout. Default: <i>Return KP_Enter Control+y</i>.</p>
<p><b>execute-or-next</b></p>
<p>If there is a single match, execute it. Or, in dmenu mode, print the selected entry on stdout. If there are more than one match, select the next entry. Wraps around when the last entry has been reached. Default: <i>Tab</i>.</p>
<p><b>execute-input</b></p>
<p>Execute the raw input as is, regardless of whether it matches anything in the list or not. In dmenu mode, prints the selected entry on stdout instead. Default: <i>Shift+Return Shift+KP_Enter</i>.</p>
<p><b>cursor-left</b></p>
<p>Moves the cursor one <b></b>character<b></b> to the left. Default: <i>Left</i> <i>Control+b</i>.</p>
<p><b>cursor-left-word</b></p>
<p>Moves the cursor one <b></b>word<b></b> to the left. Default: <i>Control+Left</i> <i>Mod1+b</i>.</p>
<p><b>cursor-right</b></p>
<p>Moves the cursor one <b></b>character<b></b> to the right. Default: <i>Right</i> <i>Control+f</i>.</p>
<p><b>cursor-right-word</b></p>
<p>Moves the cursor one <b></b>word<b></b> to the right. Default: <i>Control+Right Mod1+f</i>.</p>
<p><b>cursor-home</b></p>
<p>Moves the cursor to the beginning of the input. Default: <i>Home</i> <i>Control+a</i>.</p>
<p><b>cursor-end</b></p>
<p>Moves the cursor to the end of the input. Default: <i>End</i> <i>Control+e</i>.</p>
<p><b>delete-input</b></p>
<p>There is no standalone binding to clear the input. Use <i>Control+a</i> to go into the beginning of the input, followed the <b>delete-line-forward</b> binding. By default, <i>Control+k</i>.</p>
<p><b>delete-line-backward</b></p>
<p>Deletes everything before the cursor. Default: <i>Control+u</i>.</p>
<p><b>delete-line-forward</b></p>
<p>Deletes everything after the cursor. Default: <i>Control+k</i>.</p>
<p><b>delete-prev</b></p>
<p>Deletes the <b></b>character before<b></b> the cursor. Default: <i>BackSpace Control+h</i>.</p>
<p><b>delete-prev-word</b></p>
<p>Deletes the <b></b>word before<b></b> the cursor. Default: <i>Mod1+BackSpace</i> <i>Control+BackSpace Control+w</i>.</p>
<p><b>delete-next</b></p>
<p>Deletes the <b></b>character after<b></b> the cursor. Default: <i>Delete</i>.</p>
<p><b>delete-next-word</b></p>
<p>Deletes the <b></b>word after<b></b> the cursor. Default: <i>Mod1+d</i> <i>Control+Delete</i>.</p>
<p><b>insert-selected</b></p>
<p>Copies the selected entry to the prompt, replacing the current prompt. In application mode, the <b>Exec</b> line is inserted, and in dmenu mode the entry itself is used. Default: <i>Control+Tab</i>.</p>
<p><b>expunge</b></p>
<p>Removes the currently selected entry from the cache (of most commonly launched applications). Default: <i>Shift+Delete</i>.</p>
<p><b>clipboard-paste</b></p>
<p>Pastes from the <i>clipbard</i>. Default: <i>Control+v</i> <i>XF86Paste</i>.</p>
<p><b>primary-paste</b></p>
<p>Pastes from the <i>primary selection</i>. This action is also bound to the middle mouse button (this is currently not configurable). Default: <i>Shift+Insert</i> <i>Shift+KP_Insert</i>.</p>
<p><b>prev</b></p>
<p>Select the previous entry. Does <b>not</b> wrap around when the first entry has been reached. Default: <i>Up Control+p</i>.</p>
<p><b>prev-with-wrap</b></p>
<p>Select the previous entry. Wraps around when the first entry has been reached. Default: <i>ISO_Left_Tap</i>. (Shift+Tab)</p>
<p><b>prev-page</b></p>
<p>Switch to the previous page. Default: <i>PageUp KP_PageUp</i>.</p>
<p><b>next</b></p>
<p>Select the next entry. Does <b>not</b> wrap around when the last entry has been reached. Default: <i>Down Control+n</i>.</p>
<p><b>next-with-wrap</b></p>
<p>Select the next entry. Wraps around when the last entry has been reached. Default: <i>unbound</i>.</p>
<p><b>next-page</b></p>
<p>Switch to the next page. Default: <i>Page_Down KP_Page_Down</i>.</p>
<p><b>first</b></p>
<p>Select the first entry, on the first page. Default: <i>Control+Home</i>.</p>
<p><b>last</b></p>
<p>Select the last entry, on the last page. Default: <i>Control+End</i>.</p>
<p><b>custom-1</b>, <b>custom-2</b>, ..., <b>custom-19</b></p>
<p>Execute the currently selected entry, then exit with a non-zero exit code. <b>custom-1</b> exits with exit code 10, <b>custom-2</b> with 11, <b>custom-3</b> with 12, and so on.</p><p>Default:</p> <ul> <li>custom-1: <i>Mod1+1</i></li> <li>custom-2: <i>Mod1+2</i></li> <li>custom-3: <i>Mod1+3</i></li> <li>custom-4: <i>Mod1+4</i></li> <li>custom-5: <i>Mod1+5</i></li> <li>custom-6: <i>Mod1+6</i></li> <li>custom-7: <i>Mod1+7</i></li> <li>custom-8: <i>Mod1+8</i></li> <li>custom-9: <i>Mod1+9</i></li> <li>custom-10: <i>Mod1+10</i></li> <li>custom-11: <i>Mod1+11</i></li> <li>custom-12: <i>Mod1+12</i></li> <li>custom-13: <i>Mod1+13</i></li> <li>custom-14: <i>Mod1+14</i></li> <li>custom-15: <i>Mod1+15</i></li> <li>custom-16: <i>Mod1+16</i></li> <li>custom-17: <i>Mod1+17</i></li> <li>custom-18: <i>Mod1+18</i></li> <li>custom-19: <i>Mod1+19</i></li>
</ul> <h2>SEE ALSO</h2>
<ul> <li><b>fuzzel</b>(1)</li> <li><b>https://specifications.freedesktop.org/desktop-entry-spec/desktop-entry-spec-latest.html</b></li> <li><b>https://codeberg.org/dnkl/fuzzel</b></li>
</ul>
