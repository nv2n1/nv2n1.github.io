---
title: "zathurarc(5)"
name: "zathurarc"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zathurarc/"
description: "zathurarc – zathura configuration file"
---

<p>zathurarc – zathura configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/zathurarc, $XDG_CONFIG_HOME/zathura/zathurarc</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zathurarc</i> file is a simple plain text file that can be populated with various commands to change the behaviour and the look of zathura which we are going to describe in the following subsections. Each line (besides empty lines and comments (which start with a prepended #) is evaluated on its own, so it is not possible to write multiple commands in one single line.</p> <h2>COMMANDS</h2> <h3>set - Changing options</h3>
<p>In addition to the built-in <b>:set</b> command zathura offers more options to be changed and makes those changes permanent. To overwrite an option you just have to add a line structured like the following</p> 
<pre>set &lt;option&gt; &lt;new value&gt;
</pre>
<p>The <b>option</b> field has to be replaced with the name of the option that should be changed and the <b>new value</b> field has to be replaced with the new value the option should get. The type of the value can be one of the following:</p> <ul> <li>INT - An integer number</li> <li>FLOAT - A floating point number</li> <li>STRING - A character string</li> <li>BOOL - A boolean value (&quot;true&quot; for true, &quot;false&quot; for false)</li>
</ul><p>In addition we advice you to check the options to get a more detailed view of the options that can be changed and which values they should be set to.</p>
<p>The following example should give some deeper insight of how the <b>set</b> command can be used</p> 
<pre>set option1 5
set option2 2.0
set option3 hello
set option4 hello\ world
set option5 &quot;hello world&quot;
</pre>
<p>Especially for options with strings as values, note that escaping of special characters and white spaces is necessary. In the above example, <b>option4</b> and <b>option5</b> are both set to <b>hello</b> <b>world</b>, but <b>set option6 hello world</b> would set <b>option6</b> only to <b>hello</b>.</p>
<p>For colors, zathura supports HTML color codes and CSS3-style <b>rgb(r,g,b)</b> and <b>rgba(r,g,b,a)</b> values. If you want to use color codes for some options, make sure to quote them accordingly or to escape the hash symbol.</p> 
<pre>set default-fg &quot;#CCBBCC&quot;
set default-fg \#CCBBCC
</pre>
<p>For <b>rgba</b>, note that it parses the color components as integers between 0 and 255 and the alpha component as float between 0 and 1.</p> <h3>include - Including another config file</h3>
<p>This commands allows one to include other configuration files. If a relative path is given, the path will be resolved relative to the configuration file that is currently processed.</p> 
<pre>include another-config
</pre>
<h3>map - Mapping a shortcut</h3>
<p>It is possible to map or remap new key bindings to shortcut functions which allows a high level of customization. The <b>:map</b> command can also be used in the <i>zathurarc</i> file to make those changes permanent:</p> 
<pre>map [mode] &lt;binding&gt; &lt;shortcut function&gt; &lt;argument&gt;
</pre>
<dl> 
<dt><b><i>Mode</i></b></dt> 
<dd>The <b>map</b> command expects several arguments where only the <b>binding</b> as well as the <b>shortcut-function</b> argument is required. Since zathura uses several modes it is possible to map bindings only for a specific mode by passing the <b>mode</b> argument which can take one of the following values:</dd>
</dl> <ul> <li>normal (default)</li> <li>fullscreen</li> <li>presentation</li> <li>index</li>
</ul>
<p>The brackets around the value are mandatory.</p>
<dl> 
<dt><b><i>Single key binding</i></b></dt> 
<dd>The (possible) second argument defines the used key binding that should be mapped to the shortcut function and is structured like the following. On the one hand it is possible to just assign single letters, numbers or signs to it:</dd>
</dl> 
<pre>map a shortcut_function optional_argument
map b shortcut_function optional_argument
map c shortcut_function optional_argument
map 1 shortcut_function optional_argument
map 2 shortcut_function optional_argument
map 3 shortcut_function optional_argument
map ! shortcut_function optional_argument
map ? shortcut_function optional_argument
</pre>
<dl> 
<dt><b><i>Using modifiers</i></b></dt> 
<dd>It is also possible to use modifiers like the Control or Alt button on the keyboard. It is possible to use the following modifiers:</dd>
</dl> <ul> <li>A - Alt</li> <li>C - Control</li> <li>S - Shift</li>
</ul>
<p>If any of the modifiers should be used for a binding, it is required to define the <b>binding</b> with the following structure:</p> 
<pre>map &lt;A-a&gt; shortcut_function
map &lt;C-a&gt; shortcut_function
</pre>
<dl> 
<dt><b><i>Special keys</i></b></dt> 
<dd>zathura allows it also to assign keys like the space bar or the tab button which also have to be written in between angle brackets. The following special keys are currently available:</dd>
</dl> 
<pre>Identifier    Description
BackSpace     Back space
CapsLock      Caps lock
NumLock       Num Lock
ScrollLock    Scroll Lock
Esc           Escape
Down          Arrow down
Up            Arrow up
Left          Arrow left
Right         Arrow right
F1            F1
F2            F2
F3            F3
F4            F4
F5            F5
F6            F6
F7            F7
F8            F8
F9            F9
F10           F10
F11           F11
F12           F12
PageDown      Page Down
PageUp        Page Up
Return        Return
Space         Space
Super         Windows key
Tab           Tab
Print         Print key
KPUp          Numpad Up (where the number 8 is)
KPDown        Numpad Down (where the number 2 is)
KPLeft        Numpad Left (where the number 4 is)
KPRight       Numpad Right (where the number 6 is)
KPBegin       Numpad Center button (where the number 5 is)
KPPrior       Numpad PageUp (where the number 9 is)
KPPageUp      Numpad PageUp (where the number 9 is)
KPNext        Numpad PageDown (where the number 3 is)
KPPageDown    Numpad PageDown (where the number 3 is)
KPHome        Numpad Home (where the number 7 is)
KPEnd         Numpad End (where the number 1 is)
KPInsert      Numpad Insert (where the number 0 is)
KPDelete      Numpad Delete (where the numpad period is)
KPMultiply    Numpad Asterisk
KPAdd         Numpad Plus sign
KPSubtract    Numpad Minus sign
KPDivide      Numpad Slash sign
</pre>
<p>Of course it is possible to combine those special keys with a modifier. The usage of those keys should be explained by the following examples:</p> 
<pre>map &lt;Space&gt; shortcut_function
map &lt;C-Space&gt; shortcut_function
</pre>
<dl> 
<dt><b><i>Mouse buttons</i></b></dt> 
<dd>It is also possible to map mouse buttons to shortcuts by using the following special keys:</dd>
</dl> 
<pre>Identifier Description
Button1    Mouse button 1 (left)
Button2    Mouse button 2 (middle)
Button3    Mouse button 3 (right)
Button4    Mouse button 4
Button5    Mouse button 5
</pre>
<p>They can also be combined with modifiers:</p> 
<pre>map &lt;Button1&gt; shortcut_function
map &lt;C-Button1&gt; shortcut_function
</pre>
<dl> 
<dt><b><i>Buffer commands</i></b></dt> 
<dd>If a mapping does not match one of the previous definition but is still a valid mapping it will be mapped as a buffer command:</dd>
</dl> 
<pre>map abc quit
map test quit
</pre>
<dl> 
<dt><b><i>Shortcut functions</i></b></dt> 
<dd>The following shortcut functions can be mapped:</dd>
</dl> <ul> <li><b>abort</b> <p>Switch back to normal mode.</p> </li> <li><b>adjust_window</b> <p>Adjust page width. Possible arguments are <b>best-fit</b> and <b>width</b>.</p> </li> <li><b>change_mode</b> <p>Change current mode. Pass the desired mode as argument.</p> </li> <li><b>copy_filepath</b> <p>Copy the full path of the currently opened document to the clipboard</p> </li> <li><b>copy_link</b> <p>Copy a link target to the clipboard.</p> </li> <li><b>cycle_first_column</b> <p>In multiple page layout, cycle the column in which the first page is displayed.</p> </li> <li><b>display_link</b>: <p>Display link target.</p> </li> <li><b>exec</b>: <p>Execute an external command. <b>$FILE</b> expands to the current document path, <b>$PAGE</b> to the current page number, and <b>$DBUS</b> to the bus name of the D-Bus interface.</p> </li> <li><b>file_chooser</b>: <p>Open a File Chooser Dialog. Uses the native file chooser on Windows and MacOS, desktop portals when available and otherwise GtkFileChooser.</p> </li> <li><b>focus_inputbar</b> <p>Focus inputbar.</p> </li> <li><b>follow</b> <p>Follow a link.</p> </li> <li><b>goto</b> <p>Go to a certain page.</p> </li> <li><b>jumplist</b> <p>Move forwards/backwards in the jumplist. Pass <b>forward</b> as argument to move to the next entry and <b>backward</b> to move to the previous one.</p> </li> <li><b>navigate</b> <p>Navigate to the next/previous page.</p> </li> <li><b>navigate_index</b> <p>Navigate through the index.</p> </li> <li><b>print</b> <p>Show the print dialog.</p> </li> <li><b>page_mode</b> <p>Set the page sizing mode. Default is <b>equal_none</b>, which doesn't resize individual pages. <b>equal_width</b> and <b>equal_height</b> resizes each page to have the same width and height respectively.</p> </li> <li><b>quit</b> <p>Quit zathura.</p> </li> <li><b>recolor</b> <p>Recolor pages.</p> </li> <li><b>reload</b> <p>Reload the document.</p> </li> <li><b>rotate</b> <p>Rotate the page. Pass <b>rotate-ccw</b> as argument for counterclockwise rotation and <b>rotate-cw</b> for clockwise rotation.</p> </li> <li><b>scroll</b> <p>Scroll.</p> </li> <li><b>search</b> <p>Search next/previous item. Pass <b>forward</b> as argument to search for the next hit and <b>backward</b> to search for the previous hit.</p> </li> <li><b>set</b> <p>Set an option.</p> </li> <li><b>snap_to_page</b> <p>Snaps to the current page. Equivalent to <b>goto &lt;current_page&gt;</b></p> </li> <li><b>toggle_fullscreen</b> <p>Toggle fullscreen.</p> </li> <li><b>toggle_index</b> <p>Show or hide index.</p> </li> <li><b>toggle_inputbar</b> <p>Show or hide inputbar.</p> </li> <li><b>toggle_page_mode</b> <p>Toggle between one and multiple pages per row.</p> </li> <li><b>toggle_single_page_mode</b> <p>Toggle between displaying a page grid or a single page.</p> </li> <li><b>toggle_statusbar</b> <p>Show or hide statusbar.</p> </li> <li><b>zoom</b> <p>Zoom in or out.</p> </li> <li><b>zoom_page</b> <p>Zoom in or out of the current page.</p> </li> <li><b>mark_add</b> <p>Set a quickmark.</p> </li> <li><b>mark_evaluate</b> <p>Go to a quickmark.</p> </li> <li><b>feedkeys</b> <p>Simulate key presses. Note that all keys will be interpreted as if pressing a key on the keyboard. To input uppercase letters, follow the same convention as for key bindings, i.e. for <b>X</b>, use <b>&lt;S-X&gt;</b>.</p> </li>
</ul>
<dl> 
<dt><b><i>Pass arguments</i></b></dt> 
<dd>Some shortcut function require or have optional arguments which influence the behaviour of them. Those can be passed as the last argument:</dd>
</dl> 
<pre>map &lt;C-i&gt; zoom in
map &lt;C-o&gt; zoom out
</pre>
<p>Possible arguments are:</p> <ul> <li>best-fit</li> <li>bottom</li> <li>backward</li> <li>collapse</li> <li>collapse-recursive</li> <li>collapse-all</li> <li>default</li> <li>down</li> <li>expand</li> <li>expand-recursive</li> <li>expand-all</li> <li>forward</li> <li>full-down</li> <li>full-up</li> <li>half-down</li> <li>half-up</li> <li>smooth-down</li> <li>smooth-up</li> <li>in</li> <li>left</li> <li>next</li> <li>out</li> <li>page-bottom</li> <li>page-top</li> <li>previous</li> <li>right</li> <li>rotate-ccw</li> <li>rotate-cw</li> <li>select</li> <li>specific</li> <li>toggle</li> <li>top</li> <li>up</li> <li>width</li> <li>equal_none</li> <li>equal_width</li> <li>equal_height</li>
</ul>
<h3>unmap - Removing a shortcut</h3>
<p>In addition to mapping or remaping custom key bindings it is possible to remove existing ones by using the <b>:unmap</b> command. The command is used in the following way (the explanation of the parameters is described in the <b>map</b> section of this document</p> 
<pre>unmap [mode] &lt;binding&gt;
</pre>
<h2>OPTIONS</h2>
<p>This section describes settings concerning the behaviour of zathura. The settings described here can be changed with <b>set</b>.</p> <dl> 
<dt><b><i>n-completion-items</i></b></dt> 
<dd>Defines the maximum number of displayed completion entries.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 15</li>
</ul>
<dl> 
<dt><b><i>completion-bg</i></b></dt> 
<dd>Defines the background color that is used for command line completion entries</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #232323</li>
</ul>
<dl> 
<dt><b><i>completion-fg</i></b></dt> 
<dd>Defines the foreground color that is used for command line completion entries</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #DDDDDD</li>
</ul>
<dl> 
<dt><b><i>completion-group-bg</i></b></dt> 
<dd>Defines the background color that is used for command line completion group elements</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #000000</li>
</ul>
<dl> 
<dt><b><i>completion-group-fg</i></b></dt> 
<dd>Defines the foreground color that is used for command line completion group elements</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #DEDEDE</li>
</ul>
<dl> 
<dt><b><i>completion-highlight-bg</i></b></dt> 
<dd>Defines the background color that is used for the current command line completion element</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #9FBC00</li>
</ul>
<dl> 
<dt><b><i>completion-highlight-fg</i></b></dt> 
<dd>Defines the foreground color that is used for the current command line completion element</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #232323</li>
</ul>
<dl> 
<dt><b><i>default-bg</i></b></dt> 
<dd>Defines the default background color</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #000000</li>
</ul>
<dl> 
<dt><b><i>default-fg</i></b></dt> 
<dd>Defines the default foreground color</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #DDDDDD</li>
</ul>
<dl> 
<dt><b><i>exec-command</i></b></dt> 
<dd>Defines a command the should be prepended to any command run with exec.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value:</li>
</ul>
<dl> 
<dt><b><i>font</i></b></dt> 
<dd>Defines the font that will be used</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: monospace normal 9</li>
</ul>
<dl> 
<dt><b><i>guioptions</i></b></dt> 
<dd>Shows or hides GUI elements. If it contains 'c', the command line is displayed. If it contains 's', the statusbar is displayed. If it contains 'h', the horizontal scrollbar is displayed. If it contains 'v', the vertical scrollbar is displayed.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: s</li>
</ul>
<dl> 
<dt><b><i>inputbar-bg</i></b></dt> 
<dd>Defines the background color for the inputbar</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #131313</li>
</ul>
<dl> 
<dt><b><i>inputbar-fg</i></b></dt> 
<dd>Defines the foreground color for the inputbar</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #9FBC00</li>
</ul>
<dl> 
<dt><b><i>notification-bg</i></b></dt> 
<dd>Defines the background color for a notification</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #FFFFFF</li>
</ul>
<dl> 
<dt><b><i>notification-fg</i></b></dt> 
<dd>Defines the foreground color for a notification</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #000000</li>
</ul>
<dl> 
<dt><b><i>notification-error-bg</i></b></dt> 
<dd>Defines the background color for an error notification</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #FF1212</li>
</ul>
<dl> 
<dt><b><i>notification-error-fg</i></b></dt> 
<dd>Defines the foreground color for an error notification</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #FFFFFF</li>
</ul>
<dl> 
<dt><b><i>notification-warning-bg</i></b></dt> 
<dd>Defines the background color for a warning notification</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #FFF712</li>
</ul>
<dl> 
<dt><b><i>notification-warning-fg</i></b></dt> 
<dd>Defines the foreground color for a warning notification</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #FFFFFF</li>
</ul>
<dl> 
<dt><b><i>statusbar-bg</i></b></dt> 
<dd>Defines the background color of the statusbar</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #000000</li>
</ul>
<dl> 
<dt><b><i>statusbar-fg</i></b></dt> 
<dd>Defines the foreground color of the statusbar</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #FFFFFF</li>
</ul>
<dl> 
<dt><b><i>statusbar-h-padding</i></b></dt> 
<dd>Defines the horizontal padding of the statusbar and notificationbar</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 8</li>
</ul>
<dl> 
<dt><b><i>statusbar-v-padding</i></b></dt> 
<dd>Defines the vertical padding of the statusbar and notificationbar</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 2</li>
</ul>
<dl> 
<dt><b><i>window-height</i></b></dt> 
<dd>Defines the window height on startup</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 600</li>
</ul>
<dl> 
<dt><b><i>window-width</i></b></dt> 
<dd>Defines the window width on startup</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 800</li>
</ul>
<dl> 
<dt><b><i>abort-clear-search</i></b></dt> 
<dd>Defines if the search results should be cleared on abort.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>adjust-open</i></b></dt> 
<dd>Defines which auto adjustment mode should be used if a document is loaded. Possible options are &quot;best-fit&quot; and &quot;width&quot;.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: best-fit</li>
</ul>
<dl> 
<dt><b><i>page-mode</i></b></dt> 
<dd>Defines the default page sizing mode when opening a document. Possible options are &quot;none&quot;, &quot;equal_width&quot;, and &quot;equal_height&quot;. When set to &quot;equal_width&quot;, all pages are scaled to match the width of the current page. When set to &quot;equal_height&quot;, all pages are scaled to match the height of the current page.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: none</li>
</ul>
<dl> 
<dt><b><i>advance-pages-per-row</i></b></dt> 
<dd>Defines if the number of pages per row should be honored when advancing a page.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>continuous-hist-save</i></b></dt> 
<dd>Tells zathura whether to save document history at each page change or only when closing a document.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>database</i></b></dt> 
<dd>Defines the database backend to use for bookmarks and input history. Possible values are &quot;sqlite&quot; and &quot;null&quot;. If &quot;null&quot; is used, bookmarks and input history will not be stored.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: sqlite</li>
</ul>
<dl> 
<dt><b><i>dbus-raise-window</i></b></dt> 
<dd>Defines whether zathura's window should be raised when receiving certain commands via D-Bus.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>dbus-service</i></b></dt> 
<dd>En/Disables the D-Bus service. If the services is disabled, SyncTeX forward synchronization is not available.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>double-click-follow</i></b></dt> 
<dd>Defines whether double or single click on a link should trigger follow.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>filemonitor</i></b></dt> 
<dd>Defines the file monitor backend used to check for changes in files. Possible values are &quot;glib&quot;, &quot;signal&quot; (if signal handling is supported), and &quot;noop&quot;. The &quot;noop&quot; file monitor does not trigger reloads.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: glib</li>
</ul>
<dl> 
<dt><b><i>first-page-column</i></b></dt> 
<dd>Defines the column in which the first page will be displayed. This setting is stored separately for every value of pages-per-row according to the following pattern &lt;1 page per row&gt;:[&lt;2 pages per row&gt;[: ...]]. The last value in the list will be used for all other number of pages per row if not set explicitly. <p>Per default, the first column is set to 2 for double-page layout, i.e. the value is set to 1:2. A value of 1:1:3 would put the first page in dual-page layout in the first column, and for layouts with more columns the first page would be put in the 3rd column.</p> </dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: 1:2</li>
</ul>
<dl> 
<dt><b><i>highlight-active-color</i></b></dt> 
<dd>Defines the color that is used to show the current selected highlighted element (e.g: current search result)</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: rgba(0,188,0,0.5)</li>
</ul>
<dl> 
<dt><b><i>highlight-color</i></b></dt> 
<dd>Defines the color that is used for highlighting parts of the document (e.g.: show search results)</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: rgba(159,251,0,0.5)</li>
</ul>
<dl> 
<dt><b><i>highlight-fg</i></b></dt> 
<dd>Defines the color that is used for text when highlighting parts of the document (e.g.: number for links).</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: rgba(0,0,0,0.5)</li>
</ul>
<dl> 
<dt><b><i>highlighter-modifier</i></b></dt> 
<dd>Defines the modifier that needs to be pressed together with the left mouse button to draw the highlighter. Possible values are &quot;shift&quot;, &quot;ctrl&quot; and &quot;alt&quot;.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: shift</li>
</ul>
<dl> 
<dt><b><i>incremental-search</i></b></dt> 
<dd>En/Disables incremental search (search while typing).</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>index-active-bg</i></b></dt> 
<dd>Define the background color of the selected element in index mode.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #9FBC00</li>
</ul>
<dl> 
<dt><b><i>index-active-fg</i></b></dt> 
<dd>Defines the foreground color of the selected element in index mode.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #232323</li>
</ul>
<dl> 
<dt><b><i>index-bg</i></b></dt> 
<dd>Define the background color of the index mode.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #232323</li>
</ul>
<dl> 
<dt><b><i>index-fg</i></b></dt> 
<dd>Defines the foreground color of the index mode.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #DDDDDD</li>
</ul>
<dl> 
<dt><b><i>jumplist-size</i></b></dt> 
<dd>Maximum number of positions to remember in the jumplist.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 2000</li>
</ul>
<dl> 
<dt><b><i>link-hadjust</i></b></dt> 
<dd>En/Disables aligning to the left internal link targets, for example from the index.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>link-zoom</i></b></dt> 
<dd>En/Disables the ability of changing zoom when following links.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>nohlsearch</i></b></dt> 
<dd>Dis/Enables the highlighting of search results.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>open-first-page</i></b></dt> 
<dd>Always open documents on the first page. If disabled, zathura will jump to the last remembered position.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>page-cache-size</i></b></dt> 
<dd>Defines the maximum number of pages that could be kept in the page cache. When the cache is full and a new page that isn't cached becomes visible, the least recently viewed page in the cache will be evicted to make room for the new one. Large values for this variable are NOT recommended, because this will lead to consuming a significant portion of the system memory.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 15</li>
</ul>
<dl> 
<dt><b><i>page-v-padding</i></b></dt> 
<dd>Vertical page padding defines the vertical gap in pixels between each rendered page.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 1</li>
</ul>
<dl> 
<dt><b><i>page-h-padding</i></b></dt> 
<dd>Horizontal page padding defines the horizontal gap in pixels between each rendered page.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 1</li>
</ul>
<dl> 
<dt><b><i>page-right-to-left</i></b></dt> 
<dd>Defines whether pages in multi-column view should start from the right side.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>page-thumbnail-size</i></b></dt> 
<dd>Defines the maximum size in pixels of the thumbnail that could be kept in the thumbnail cache per page. The thumbnail is scaled for a quick preview during zooming before the page is rendered. When the page is rendered, the result is saved as the thumbnail only if the size is no more than this value. A larger value increases quality but introduces longer delay in zooming and uses more system memory.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 4194304 (4M)</li>
</ul>
<dl> 
<dt><b><i>pages-per-row</i></b></dt> 
<dd>Defines the number of pages that are rendered next to each other in a row.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 1</li>
</ul>
<dl> 
<dt><b><i>recolor</i></b></dt> 
<dd>En/Disables recoloring</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>recolor-adjust-lightness</i></b></dt> 
<dd>En/Disables adjusting lightness when recoloring.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>recolor-darkcolor</i></b></dt> 
<dd>Defines the color value that is used to represent dark colors in recoloring mode</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #FFFFFF</li>
</ul>
<dl> 
<dt><b><i>recolor-keephue</i></b></dt> 
<dd>En/Disables keeping original hue when recoloring</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>recolor-lightcolor</i></b></dt> 
<dd>Defines the color value that is used to represent light colors in recoloring mode</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #000000</li>
</ul>
<dl> 
<dt><b><i>recolor-reverse-video</i></b></dt> 
<dd>Defines if original image colors should be kept while recoloring.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>render-loading</i></b></dt> 
<dd>Defines if the &quot;Loading...&quot; text should be displayed if a page is rendered.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>render-loading-bg</i></b></dt> 
<dd>Defines the background color that is used for the &quot;Loading...&quot; text.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #FFFFFF</li>
</ul>
<dl> 
<dt><b><i>render-loading-fg</i></b></dt> 
<dd>Defines the foreground color that is used for the &quot;Loading...&quot; text.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: #000000</li>
</ul>
<dl> 
<dt><b><i>scroll-full-overlap</i></b></dt> 
<dd>Defines the proportion of the current viewing area that should be visible after scrolling a full page.</dd>
</dl> <ul> <li>Value type: Float</li> <li>Default value: 0</li>
</ul>
<dl> 
<dt><b><i>scroll-hstep</i></b></dt> 
<dd>Defines the horizontal step size of scrolling by calling the scroll command once</dd>
</dl> <ul> <li>Value type: Float</li> <li>Default value: -1</li>
</ul>
<dl> 
<dt><b><i>scroll-step</i></b></dt> 
<dd>Defines the step size of scrolling by calling the scroll command once</dd>
</dl> <ul> <li>Value type: Float</li> <li>Default value: 40</li>
</ul>
<dl> 
<dt><b><i>scroll-page-aware</i></b></dt> 
<dd>Defines if scrolling by half or full pages stops at page boundaries.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>scroll-wrap</i></b></dt> 
<dd>Defines if the last/first page should be wrapped</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>search-hadjust</i></b></dt> 
<dd>En/Disables horizontally centered search results.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>selection-clipboard</i></b></dt> 
<dd>Defines the X clipboard into which mouse-selected data will be written. When it is &quot;clipboard&quot;, selected data will be written to the CLIPBOARD clipboard, and can be pasted using the Ctrl+v key combination. When it is &quot;primary&quot;, selected data will be written to the PRIMARY clipboard, and can be pasted using the middle mouse button, or the Shift-Insert key combination. The value &quot;false&quot; can be used to disable copying to the clipboard.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: primary</li>
</ul>
<dl> 
<dt><b><i>selection-notification</i></b></dt> 
<dd>Defines if a notification should be displayed after selecting text.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>signature-error-color</i></b></dt> 
<dd>Defines the background color when displaying additional information for signatures with errors.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: rgba(92%,11%,14%,0.9)</li>
</ul>
<dl> 
<dt><b><i>signature-success-color</i></b></dt> 
<dd>Defines the background color when displaying additional information for valid signatures.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: rgba(18%,80%,33%,0.9)</li>
</ul>
<dl> 
<dt><b><i>signature-warning-color</i></b></dt> 
<dd>Defines the background color when displaying additional information for signatures with warnings.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: rgba(100%,84%,0%,0.9)</li>
</ul>
<dl> 
<dt><b><i>single-page-mode</i></b></dt> 
<dd>Defines if documents should be opened in single-page view mode.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>show-directories</i></b></dt> 
<dd>Defines if the directories should be displayed in completion.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>show-hidden</i></b></dt> 
<dd>Defines if hidden files and directories should be displayed in completion.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>show-recent</i></b></dt> 
<dd>Defines the number of recent files that should be displayed in completion. If the value is negative, no upper bounds are applied. If the value is 0, no recent files are shown.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 10</li>
</ul>
<dl> 
<dt><b><i>show-signature-information</i></b></dt> 
<dd>Defines whether additional information on signatures embedded in documents should be displayed.</dd>
</dl> <ul> <li>value type: Boolean</li> <li>Default value false</li>
</ul>
<dl> 
<dt><b><i>statusbar-basename</i></b></dt> 
<dd>Use basename of the file in the statusbar.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>statusbar-home-tilde</i></b></dt> 
<dd>Display a short version of the file path, which replaces $HOME with ~, in the statusbar.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>statusbar-page-percent</i></b></dt> 
<dd>Display (current page / total pages) as a percent in the statusbar.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>synctex</i></b></dt> 
<dd>En/Disables SyncTeX backward synchronization support.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: true</li>
</ul>
<dl> 
<dt><b><i>synctex-edit-modifier</i></b></dt> 
<dd>Defines the modifier that needs to be pressed together with the left mouse button to trigger the SyncTeX backward synchronization. Possible values are &quot;shift&quot;, &quot;ctrl&quot; and &quot;alt&quot;.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value: ctrl</li>
</ul>
<dl> 
<dt><b><i>synctex-editor-command</i></b></dt> 
<dd>Defines the command executed for SyncTeX backward synchronization.</dd>
</dl> <ul> <li>Value type: String</li> <li>Default value:</li>
</ul>
<dl> 
<dt><b><i>vertical-center</i></b></dt> 
<dd>Center the screen at the vertical midpoint of the page by default.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>window-title-basename</i></b></dt> 
<dd>Use basename of the file in the window title.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>window-title-home-tilde</i></b></dt> 
<dd>Display a short version of the file path, which replaces $HOME with ~, in the window title.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>window-title-page</i></b></dt> 
<dd>Display the page number in the window title.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>zoom-center</i></b></dt> 
<dd>En/Disables horizontally centered zooming.</dd>
</dl> <ul> <li>Value type: Boolean</li> <li>Default value: false</li>
</ul>
<dl> 
<dt><b><i>zoom-max</i></b></dt> 
<dd>Defines the maximum percentage that the zoom level can be.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 1000</li>
</ul>
<dl> 
<dt><b><i>zoom-min</i></b></dt> 
<dd>Defines the minimum percentage that the zoom level can be.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 10</li>
</ul>
<dl> 
<dt><b><i>zoom-step</i></b></dt> 
<dd>Defines the amount of percent that is zoomed in or out on each command.</dd>
</dl> <ul> <li>Value type: Integer</li> <li>Default value: 10</li>
</ul>
<h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-zathura/">zathura</a>(1)</p> <h2>Author</h2>
<p>pwmt.org</p> <h2>Copyright</h2>
<p>2009-2026, pwmt.org</p>
