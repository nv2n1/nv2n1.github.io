---
title: "rofi-dmenu(5)"
name: "rofi-dmenu"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rofi-dmenu/"
description: "rofi dmenu mode – Rofi dmenu emulation"
---

<p><b>rofi dmenu mode</b> - Rofi dmenu emulation</p> <h2>DESCRIPTION</h2>
<p>To integrate <b>rofi</b> into scripts as simple selection dialogs, <b>rofi</b> supports emulating <b><a href="/docs/linux/man/1-dmenu/">dmenu</a>(1)</b> (A dynamic menu for X11).</p>
<p>The website for <b>dmenu</b> can be found here (http://tools.suckless.org/dmenu/).</p>
<p><b>rofi</b> does not aim to be 100% compatible with <b>dmenu</b>. There are simply too many flavors of <b>dmenu</b>. The idea is that the basic usage command-line flags are obeyed, theme-related flags are not. Besides, <b>rofi</b> offers some extended features (like multi-select, highlighting, message bar, extra key bindings).</p> <h2>BASIC CONCEPT</h2>
<p>In <b>dmenu</b> mode, <b>rofi</b> reads data from standard in, splits them into separate entries and displays them. If the user selects a row, this is printed out to standard out, allowing the script to process it further.</p>
<p>By default separation of rows is done on new lines, making it easy to pipe the output a one application into <b>rofi</b> and the output of rofi into the next.</p> <h2>USAGE</h2>
<p>By launching <b>rofi</b> with the <b>-dmenu</b> flag it will go into dmenu emulation mode.</p>
<dl> 
 
<dd> <pre>ls | rofi -dmenu
    </pre> </dd>
</dl> <h3>DMENU DROP-IN REPLACEMENT</h3>
<p>If <b>argv[0]</b> (calling command) is dmenu, <b>rofi</b> will start in dmenu mode. This way, it can be used as a drop-in replacement for dmenu. Just copy or symlink <b>rofi</b> to dmenu in <b>$PATH</b>.</p>
<dl> 
 
<dd> <pre>ln -s /usr/bin/rofi /usr/bin/dmenu
    </pre> </dd>
</dl> <h3>DMENU VS SCRIPT MODE</h3>
<p>Script mode is used to extend <b>rofi</b>, dmenu mode is used to extend a script. The two do share much of the same input format. Please see the <b>rofi-script(5)</b> manpage for more information.</p> <h3>DMENU SPECIFIC COMMANDLINE FLAGS</h3>
<p>A lot of these options can also be modified by the script using special input. See the <b>rofi-script(5)</b> manpage for more information about this syntax.</p>
<dl> 
<dt><b>-sep</b> <i>separator</i></dt> 
<dd>Separator for <b>dmenu</b>. Example: To show a list of `a' to `e' with `|' as a separator:</dd>
<dd> <pre>echo &quot;a|b|c|d|e&quot; | rofi -sep '|' -dmenu
    </pre> </dd></dl> <dl> 
<dt><b>-p</b> <i>prompt</i></dt> 
<dd>Specify the prompt to show in <b>dmenu</b> mode. For example, select `monkey', a,b,c,d, or e.</dd>
<dd> <pre>echo &quot;a|b|c|d|e&quot; | rofi -sep '|' -dmenu -p &quot;monkey&quot;
    </pre> </dd></dl>
<p>Default: <i>dmenu</i></p> <dl> 
<dt><b>-l</b> <i>number of lines to show</i></dt> 
<dd>Maximum number of lines the menu may show before scrolling.</dd>
<dd> <pre>rofi -dmenu -l 25
    </pre> </dd></dl>
<p>Default: <i>15</i></p> <dl> 
<dt><b>-i</b></dt> 
<dd>Makes <b>dmenu</b> searches case-insensitive</dd> 
<dt><b>-a</b> <i>X</i></dt> 
<dd>Active row, mark <i>X</i> as active. Where <i>X</i> is a comma-separated list of <a href="/docs/linux/man/1-python/">python</a>(1)-style indices and ranges, e.g. indices start at 0, -1 refers to the last row with -2 preceding it, ranges are left-open and right-close, and so on. You can specify:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>A single row: `5'</dd> 
<dt>•</dt> 
<dd>A range of (last 3) rows: `-3:'</dd> 
<dt>•</dt> 
<dd>4 rows starting from row 7: `7:11' (or in legacy notation: `7-10')</dd> 
<dt>•</dt> 
<dd>A set of rows: `2,0,-9'</dd> 
<dt>•</dt> 
<dd>Or any combination: `5,-3:,7:11,2,0,-9'</dd>
</dl> <dl> 
<dt><b>-u</b> <i>X</i></dt> 
<dd>Urgent row, mark <i>X</i> as urgent. See <b>-a</b> option for details.</dd> 
<dt><b>-only-match</b></dt> 
<dd>Only return a selected item, do not allow custom entry. This mode always returns an entry. It will not return if no matching entry is selected.</dd> 
<dt><b>-no-custom</b></dt> 
<dd>Only return a selected item, do not allow custom entry. This mode returns directly when no entries given.</dd> 
<dt><b>-format</b> <i>format</i></dt> 
<dd>Allows the output of dmenu to be customized (N is the total number of input entries):</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>`s' selected string</dd> 
<dt>•</dt> 
<dd>`i' index (0 - (N-1))</dd> 
<dt>•</dt> 
<dd>`d' index (1 - N)</dd> 
<dt>•</dt> 
<dd>`q' quote string</dd> 
<dt>•</dt> 
<dd>`p' Selected string stripped from Pango markup (Needs to be a valid string)</dd> 
<dt>•</dt> 
<dd>`f' filter string (user input)</dd> 
<dt>•</dt> 
<dd>`F' quoted filter string (user input)</dd>
</dl>
<p>Default: `s'</p> <dl> 
<dt><b>-select</b> <i>string</i></dt> 
<dd>Select first line that matches the given string</dd> 
<dt><b>-mesg</b> <i>string</i></dt> 
<dd>Add a message line below the filter entry box. Supports Pango markup. For more information on supported markup, see here (https://docs.gtk.org/Pango/pango_markup.html)</dd> 
<dt><b>-dump</b></dt> 
<dd>Dump the filtered list to stdout and quit. This can be used to get the list as <b>rofi</b> would filter it. Use together with <b>-filter</b> command.</dd> 
<dt><b>-input</b> <i>file</i></dt> 
<dd>Reads from <i>file</i> instead of stdin.</dd> 
<dt><b>-password</b></dt> 
<dd>Hide the input text. This should not be considered secure!</dd> 
<dt><b>-markup-rows</b></dt> 
<dd>Tell <b>rofi</b> that DMenu input is Pango markup encoded, and should be rendered. See here (https://docs.gtk.org/Pango/pango_markup.html) for details about Pango markup.</dd> 
<dt><b>-multi-select</b></dt> 
<dd>Allow multiple lines to be selected. Adds a small selection indicator to the left of each entry.</dd> 
<dt><b>-sync</b></dt> 
<dd>Force <b>rofi</b> mode to first read all data from stdin before showing the selection window. This is original dmenu behavior.</dd>
</dl> <p>Note: the default asynchronous mode will also be automatically disabled if used with conflicting options, such as <b>-dump</b>, <b>-only-match</b> or <b>-auto-select</b>.</p> <dl> 
<dt><b>-window-title</b> <i>title</i></dt> 
<dd>Set name used for the window title. Will be shown as Rofi - <i>title</i></dd> 
<dt><b>-w</b> <i>windowid</i></dt> 
<dd>Position <b>rofi</b> over the window with the given X11 window ID.</dd> 
<dt><b>-keep-right</b></dt> 
<dd>Set ellipsize mode to start. So, the end of the string is visible.</dd> 
<dt><b>-display-columns</b></dt> 
<dd>A comma seperated list of columns to show.</dd> 
<dt><b>-display-column-separator</b></dt> 
<dd>The column separator. This is a regex.</dd>
</dl> <p><i>default</i>: ’</p> <dl> 
<dt><b>-ballot-selected-str</b> <i>string</i></dt> 
<dd>When multi-select is enabled, prefix this string when element is selected.</dd>
</dl> <p><i>default</i>: “☑”</p> <dl> 
<dt><b>-ballot-unselected-str</b> <i>string</i></dt> 
<dd>When multi-select is enabled, prefix this string when element is not selected.</dd>
</dl> <p><i>default</i>: “☐”</p> <dl> 
<dt><b>-ellipsize-mode</b> (start|middle|end)</dt> 
<dd>Set ellipsize mode on the listview.</dd>
</dl> <p><i>default</i> “end”</p> <h2>PARSING ROW OPTIONS</h2>
<p>Extra options for individual rows can be also set. See the <b>rofi-script(5)</b> manpage for details; the syntax and supported features are identical.</p> <h2>RETURN VALUE</h2>
<dl> 
<dt>•</dt> 
<dd><b>0</b>: Row has been selected accepted by user.</dd> 
<dt>•</dt> 
<dd><b>1</b>: User cancelled the selection.</dd> 
<dt>•</dt> 
<dd><b>10-28</b>: Row accepted by custom keybinding.</dd>
</dl> <h2>SEE ALSO</h2>
<p>rofi(1), rofi-sensible-terminal(1), <a href="/docs/linux/man/1-dmenu/">dmenu</a>(1), rofi-theme(5), rofi-script(5), rofi-theme-selector(1), <a href="/docs/linux/man/7-ascii/">ascii</a>(7)</p> <h2>AUTHOR</h2>
<p>Qball Cow &lt;qball@gmpclient.org&gt;</p>
<p>Rasmus Steinke &lt;rasi@xssn.at&gt;</p>
<p>Morgane Glidic &lt;sardemff7+rofi@sardemff7.net&gt;</p>
<p>Original code based on work by: Sean Pringle &lt;sean.pringle@gmail.com&gt;</p>
<p>For a full list of authors, check the AUTHORS file.</p>
