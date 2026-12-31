---

title: "xvkbd(1)"
name: "xvkbd"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xvkbd/"
description: "xvkbd – virtual keyboard for X window system"
---

<p>xvkbd – virtual keyboard for X window system</p>
 <h2>DESCRIPTION</h2>
<p><i>xvkbd</i> is a virtual (graphical) keyboard program for X Window System which provides a facility to enter characters onto other clients (software) by clicking on a keyboard displayed on the screen. This may be used for systems without a hardware keyboard such as kiosk terminals or handheld devices. This program also has a facility to send characters specified as the command line option to another client.</p>
<p>The standard keyboard layout is based on the traditional US layout, but some other keyboard layout (see &quot;Screenshot&quot;) are also supported. The default window size may be too large for systems with small screen, but it can be configured to use smaller space (220x90 pixels, for example). For details, see also &quot;Screenshot&quot; and &quot;How to Customize <i>xvkbd</i>&quot; below, and resouce files in the distribution.</p>
<p><i>xvkbd</i> version 2.1 and later support word completion and <i>xvkbd</i> version 4.0 and later will now learns the used words for word completion , which may make it easier to enter long words with <i>xvkbd</i>.</p>
<p><i>IMPORTANT NOTE:</i> When invoking <i>xvkbd</i> from display managers such as XDM, GDM, etc., always use <i>xvkbd</i> with <b>-secure</b> option or you will have serious security risk.</p>
 <h2>Environment</h2>
<p><i>xvkbd</i> will work on X11R5 or X11R6. It is tested on <i>redhat Linux</i> and <i>Solaris</i>, and it will work also on most UNIX-like systems.</p>
<p>This program uses <i>Xaw</i> (use of <i>Xaw3d</i> is recommended) and no special library is required.</p>
  <h2>Input Keys</h2>
<p>When <i>xvkbd</i> is started, the image of a keyboard will be displayed on the screen. Clicking any key on the <i>xvkbd</i> window will send the character to the focused window as if the key had been actually typed with the hardware keyboard.</p>
<p>If you want to input upper-case alphabets or other characters on the upper position on the keyboard, you should click the key after selecting <i>Shift</i> by clicking it, or click the key with mouse button 3 (maybe right button) or mouse button 4. In the similar manner, if you want to input <i>Control</i>ed characters, you should click the key after clicking <i>Control</i>, or click the key with mouse button 2 (maybe middle button). <i>Alt</i> and <i>Meta</i> can be used in the similar manner with <i>Control</i>, but there are no shortcuts with mouse buttons.</p>
 <h2>``Quick Modifiers''</h2>
<p><i>xvkbd</i> 2.5 and later support another way to input characters with modifiers such as <i>Shift</i>, <i>Control</i>, <i>AltGr</i>, etc., which may be useful especially for machines with touch panels such as PDAs - we would call it <i>&quot;Quick Modifiers&quot;</i>.</p>
<p><i>Quick Modifiers</i> can be enabled/disabled by the ``<i>Enable &quot;Quick Modifiers?</i>'' entry on the property panel. If <i>Quick Modifiers</i> is enabled, it will be activated by pressing a key on the <i>xvkbd</i> window, move the pointer outside of the key, and then release the mouse button or equivalent.</p>
<p>The direction of the pointer motion will select the modifier:</p>

<pre>  up        - Shift
  right     - AltGr
  right-up  - Shift AltGr
  left      - Control
  left-up   - Shift Control
  down      - Meta
  left-down - Alt</pre>

 <h2>Setting Input Focus</h2>
<p>If you are using a window manager and clients where you can set input focus by clicking mouse button on the window (and you don't have to keep pointer in the window after that), you can simply set input focus in the normal way and then click keys on the <i>xvkbd</i> window - the character will be sent to the selected position.</p>
<p>If you are using a window manager or clients where you must keep the pointer in the input field to input from the keyboard, or if the input focus is switched to the <i>xvkbd</i> window when you clicked on the key on the <i>xvkbd</i> window, you must make <i>xvkbd</i> to set input focus explicitly by clicking the <i>Focus</i> button on the <i>xvkbd</i> window and then click on the input field. This input focus can be cleared by clicking <i>Focus</i> button with mouse button 3, or simply clicking <i>Focus</i> button twice.</p>
 <h2>Word Completion</h2>
<p>Choosing ``<i>Word Completion...</i>'' in the main menu will popup the <i>Word Completion</i> panel.</p>
<p>When you entered characters by clicked keys on the <i>xvkbd</i> window as usual while the <i>Word Completion</i> panel open, words started with the characters will be listed in the panel, and you can enter the remaining characters of the selected word by clicking one of the words in the list.</p>
<p> <br/> When ``<i>Integrate Completion Panel?</i>'' on the property panel is set on, <br/> completion panel will be displayed on the main window when required. <br/> .PP The dictionary (list of words) file is <b>/usr/share/xvkbd/words.english</b> by default, but it can be changed with <i>Static Dictionary</i> on the property panel.</p>
<p> <br/> In addition, <i>xvkbd</i> records the used words and those scores in <b>$HOME/.xvkbd.words</b>.</p>
 <h2>Main Menu</h2>
<p>Pressing the ``xvkbd'' logo on the main keyboard (placed near left-bottom corner in the default configuration) will popup the main menu.</p>
<p>The menu contains following items:</p>
<dl> 
<dt><i>About...</i></dt> 
<dd>Show short description of this program.</dd> 
<dt><i>Manual...</i></dt> 
<dd>Launch manual page reader.</dd> 
<dt><i>Keypad...</i></dt> 
<dd>Open the Keypad panel.</dd> 
<dt><i>Sun Function Keys...</i></dt> 
<dd>Open the Sun Function Keys panel.</dd> 
<dt><i>Dead Keys...</i></dt> 
<dd>Open the Dead Keys panel which can be used to enter Latin characters with accent symbol in double stroke.</dd> 
<dt><i>Word Completion...</i></dt> 
<dd>Open the Word Completion panel.</dd> 
<dt><i>Change Keyboard Layout...</i></dt> 
<dd>Open a popup window to change the keyboard layout. In the default configuration, Default (US), Belgian, Danish, French, German, Icelandic, Italian, Japanese (JIS-X-6002), Japanese (JIS-X-6004), Korean, Norwegian, Portuguese, Russian, Spanish, Swedish, Swiss/German, United Kingdom and Latin-1 are available.</dd> 
<dt><i>Edit Function Keys...</i></dt> 
<dd>Open a popup window to edit string assigned to function keys. See also &quot;Assigning Text to Function Keys&quot;.</dd> 
<dt><i>Show Keypad?</i></dt> 
<dd>Toggle show/hide of the keypad on the main window.</dd> 
<dt><i>Show Function Keys?</i></dt> 
<dd>Toggle show/hide of the function keys on the main window.</dd> 
<dt><i>Property...</i></dt> 
<dd>Popup the Property panel.</dd> 
<dt><i>Connect to Remote Display...</i></dt> 
<dd>Open a panel to specify the name of a remote display (in the meaning of the X Window System) to connect, so that following key events will be sent to windows on the remote display.</dd> 
<dt><i>Revert to Local Display</i></dt> 
<dd>Disconnect from the remote display so that following key events will be sent to windows on the local display.  </dd>
</dl> <h2>Property Panel</h2>
<dl> 
<dt><i>Enable &quot;Quick Modifiers&quot;?</i></dt> 
<dd>Toggle enable/disable of the <i>Quick Modifiers</i> feature.</dd> 
<dt><i>Lock Shift?</i></dt> 
<dd>Toggle locking/momentary of <i>Shift</i> keys.</dd> 
<dt><i>Lock AltGr?</i></dt> 
<dd>Toggle locking/momentary of <i>AltGr</i> key.</dd> 
<dt><i>Lock Control, Alt and Meta?</i></dt> 
<dd>Toggle locking/momentary of <i>Control</i>, <i>Alt</i> and <i>Meta</i> keys.</dd> 
<dt><i>Always on Top?</i></dt> 
<dd>If this entry is set ON, <i>xvkbd</i> attempts to keep the <i>xvkbd</i> window always on the top of the display (i.e. not to be hidden by other windows). This feature is experimental, and care should be taken as this feature can cause problem in some situations.</dd> 
<dt><i>Behave as Toolbar Window?</i></dt> 
<dd><i>xvkbd</i> attempts to be a toolbar window when it is used with some kind of window managers such as Matchbox window manager.</dd> 
<dt><i>Use XTEST Extension?</i></dt> 
<dd>XTEST extension will be used if this entry is checked. If this entry is set inactive, the X server does not support XTEST extension.</dd> 
<dt><i>Jump Pointer?</i></dt> 
<dd>If this entry is set ON, <i>xvkbd</i> will temporary jump the pointer to the focused window, if XTEST extension is to be used to simulate keyboard events.</dd> 
<dt><i>Key-Click Sound</i></dt> 
<dd>Set on/off and duration of key-click sound.</dd> 
<dt><i>Automatic Click</i></dt> 
<dd>Set on/off of the automatic click feature and the delay before automatic click is activated. If this feature is set, <i>xvkbd</i> will work as if left mouse button is clicked when mouse pointer is moved on a button and stays long enough. You may want to set <i>Jump Pointer?</i> to OFF to avoid auto-repeating.</dd> 
<dt><i>Completion:</i></dt> 
 
<dt> <br/> <i>Static Dictionary</i></dt> 
<dd>Set the filename to be used for word completion. <br/> This setting take precedence over the `<b>xvkbd.dictFile</b>' resource <br/> and the <b>-dict</b> option. <br/> Default: <b>/usr/share/xvkbd/words.english</b></dd> 
<dt> <br/> <i>Dynamic Dictionary Weight</i></dt> 
<dd>This parameter controls &quot;learning&quot; of recently used words. <br/> When this value is set 0, <i>xvkbd</i> will not learn used words. <br/> With higher value setting, <i>xvkbd</i> will quickly <br/> learn the used words and effectively ignores frequency information <br/> in the Static Dictionary. <br/> Default: 1.</dd> 
<dt> <br/> <i>Insert Blank after Completion?&quot;</i></dt> 
<dd>If this button is set on, <br/> <i>xvkbd</i> will insert blank (' ') automatically after word completion <br/> if the next character is not blank nor punctuations.</dd> 
<dt> <br/> <i>Integrate Completion Panel?&quot;</i></dt> 
<dd>If this button is set on, <br/> word completion panel will be inegrated at top of the main window <br/> and will be activated when required.  </dd>
</dl> <h2>Options</h2>
<p><i>xvkbd</i> accept following command line options, in addition to general options such as `<b>-display</b>'.</p>
<dl> 
<dt><b>-version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>-xsendevent</b></dt> 
<dd>Make <i>xvkbd</i> to use <i>XSendEvent()</i> to simulate keyboard events, as it was in <i>xvkbd</i> version 1.0. <i>xvkbd</i> version 1.1 and later will try to use XTEST extension instead in the default configuration. Because it is not unusual applications to ignore keyboard events generated with <b>-xsendevent</b>, you shouldn't use <b>-xsendevent</b> option unless it is really required. <p>If XTEST extension is not supported by the X server, <i>xvkbd</i> will automatically switch to this mode.</p> <p>Resource `<b>xvkbd.xtest: false</b>' has the same function.</p> </dd> 
<dt><b>-no-sync</b></dt> 
<dd>Normally, <i>xvkbd</i> attempts to synchronize with the destinating client step by step. This can cause problem when the client (or the X server) responded too slow. In such situation, maybe this <b>-no-sync</b> can solve the problem. <p>Resource `<b>xvkbd.noSync: true</b>' has the same function.</p> </dd> 
<dt><b>-no-jump-pointer</b></dt> 
<dd>Make <i>xvkbd</i> not to jump the pointer when sending events. In the default, <i>xvkbd</i> will temporary jump the pointer to the focused window, if input focus is set explicitly via <i>Focus</i> button, and XTEST extension is to be used to simulate keyboard events. <p>Resource `<b>xvkbd.jumpPointer: false</b>' has the same function.</p> </dd> 
<dt><b>-no-back-pointer</b></dt> 
<dd>Make <i>xvkbd</i> not to jump the pointer back to the original position after events has been sent. Maybe this can be useful when using <i>xvkbd</i> to move the pointer position. <p>Resource `<b>xvkbd.jumpPointerBack: false</b>' has the same function.</p> </dd> 
<dt><b>-modal</b></dt> 
<dd>Make labels on keys in the <i>xvkbd</i> window to be set independently for each of four shift states, not shifted, <i>Shift</i>, <i>AltGr</i> and <i>Shift</i>-<i>AltGr</i>. This is useful when you want to make the <i>xvkbd</i> window very small. <p>See also &quot;Customizing Keyboard Layout&quot; and resouce files in the distribution.</p> <p>Resource `<b>xvkbd.modalKeytop: true</b>' has the same function.</p> </dd> 
<dt><b>-geometry [<i>width</i>x<i>height</i>][<b>+</b><i>xoff</i><b>+</b><i>yoff</i><b>]</b></b></dt> 
<dd>Set window geometry (size and position). <p>You can use form like <b>-geometry 400x130</b> to specify the window size, <b>-geometry +100+100</b> to specify the window position from left/top edge of the screen, and <b>-geometry 400x130+100+100</b> to specify both the size and the position. You can specify position from right/bottom edge of the screen by using <b>-</b> instead of <b>+</b>, but please note that you must take account of size of the window border. (If you specify `<b>-geometry -0-0</b>', the window will not fit in the screen.)</p> <p>This can be set by <b>xvkbd.windowGeometry</b> resource (note that it is not <b>xvkbd.geometry</b>), too.</p> </dd> 
<dt><b>-no-resize</b></dt> 
<dd>Disable resize of the <i>xvkbd</i> window. <p>Resource `<b>xvkbd.resizable: false</b>' has the same function.</p> </dd> 
<dt><b>-no-repeat</b></dt> 
<dd>Do not auto-repeat even if key is depressed long time. <p>If auto-repeat is enabled (this is the default), time before start auto-repeat can be set as `<b>xvkbd*Repeater.initialDelay: 600</b>', and period of repeat can be set as `<b>xvkbd*Repeater.minimumDelay: 100</b>' (unit of there parameters are milli-seconds).</p> <p>Resource `<b>xvkbd.autoRepeat: false</b>' has the same function.</p> </dd> 
<dt><b>-no-functionkey</b></dt> 
<dd>Do not display function keys. <p>Resource `<b>xvkbd.functionkey: false</b>' has the same function.</p> </dd> 
<dt><b>-no-keypad</b></dt> 
<dd>Do not display keypad. <p>Resource `<b>xvkbd.keypad: false</b>' has the same function.</p> </dd> 
<dt><b>-compact</b></dt> 
<dd>Do not display function keys nor keypad. <p>Resource `<b>xvkbd.compact: true</b>' has the same function.</p> </dd> 
<dt><b>-keypad</b></dt> 
<dd>Display only keypad. This option will be ignored if `<b>-no-keypad</b>' or `<b>-compact</b>' is specified. <p>Resource `<b>xvkbd.keypadOnly: true</b>' has the same function.</p> </dd> 
<dt><b>-text </b><i>string</i></dt> 
<dd>Send the string to the focused window (see also `<b>-window</b>' option). <p>If this option is specified, <i>xvkbd</i> will not open its window and terminate soon after sending the string.</p> <p>The string can contain:</p> </dd>
</dl>
<dl> 
<dt> - </dt> 
<dd><b>\r</b> - Return</dd> 
<dt> - </dt> 
<dd><b>\t</b> - Tab</dd> 
<dt> - </dt> 
<dd><b>\b</b> - Backspace</dd> 
<dt> - </dt> 
<dd><b>\e</b> - Escape</dd> 
<dt> - </dt> 
<dd><b>\d</b> - Delete</dd> 
<dt> - </dt> 
<dd><b>\S</b> - Shift (modify the next character; please note that modify with ``<b>\S</b>'' will be ignored in many cases. For example, ``<b>a\Cb\ScD\CE</b>'' will be interpreted as <b>a</b>, Control-<b>b</b>, <b>c</b>, Shift-<b>D</b>, and Control-Shift-<b>E</b>.)</dd> 
<dt> - </dt> 
<dd><b>\C</b> - Control (modify the next character)</dd> 
<dt> - </dt> 
<dd><b>\A</b> - Alt (modify the next character)</dd> 
<dt> - </dt> 
<dd><b>\M</b> - Meta (modify the next character)</dd> 
<dt> - </dt> 
<dd><b>\W</b> - Super (modify the next character) <br/> .IP &quot; - &quot; 6 <b>\[</b><i>keysym</i><b>]</b> - the keysym <i>keysym</i> (e.g., <b>\[Left]</b>), which will be processed in the similar matter with other general characters</dd> 
<dt> - </dt> 
<dd><b>\{</b><i>keysym</i><b>}</b> - the keysym <i>keysym</i> (e.g., <b>\{Left}</b>), which will be processed in more primitive matter and can also be used for modofier keys such as <i>Control_L</i>, <i>Meta_L</i>, etc.; also, <b>\{+</b><i>keysym</i><b>}</b> and <b>\{+</b><i>keysym</i><b>}</b> will simulate press and release of the key, respectively</dd> 
<dt> - </dt> 
<dd><b>\D</b><i>digit</i> - delay <i>digit</i> * 100 ms</dd> 
<dt> - </dt> 
<dd><b>\x</b><i>value</i> - move mouse pointer (use &quot;+&quot; or &quot;-&quot; for relative motion)</dd> 
<dt> - </dt> 
<dd><b>\y</b><i>value</i> - move mouse pointer (use &quot;+&quot; or &quot;-&quot; for relative motion)</dd> 
<dt> - </dt> 
<dd><b>\m</b><i>digit</i> - simulate click of the specified mouse button</dd>
</dl>
<dl> 
<dt><b>-file </b><i>filename</i></dt> 
<dd>Send the contents of the specified file to the focused window (see also `<b>-window</b>' option). If ``<b>-</b>'' was specified as the <i>filename</i>, string to be sent will be read from the standard input (stdin). <p>If this option is specified, <i>xvkbd</i> will not open its window and terminate soon after sending the string.</p> </dd> 
<dt><b>-utf16</b></dt> 
<dd>When used with <b>-file</b> option, make <i>xvkbd</i> to accept UTF16 characters in the file.</dd> 
<dt><b>-delay </b><i>value</i></dt> 
<dd>Put <i>value</i> ms of delay for evey characters when sending characters with <b>-text</b> or <b>-file</b>. Maybe this is useful when problem arises when characters are entered too fast. <p>Resource `<b>xvkbd.textDelay: </b><i>value</i>' has the same function.</p> </dd> 
<dt><b>-window </b><i>window</i></dt> 
<dd>Specify the ID (hexadecimal value leaded with `<b>0x</b>', or decimal value), the name (instance name or class name) of the window, or the title of the window to set input focus. It is possible to use wildcard characters `<b>*</b>' and `<b>?</b>' to match the window name or the window title. <p>If this is not specified, <i>xvkbd</i> will use input focus under control of the window manager, unless focus is specified explicitly via <i>Focus</i> button. Even if this option is specified, you can set input focus to other windows using <i>Focus</i> button, or clear the input focus.</p> <p>If there are two or more windows which have the name specified with this option, the window which was found first will be selected.</p> </dd> 
<dt><b>-widget </b><i>widget-name</i></dt> 
<dd>Specify the name of the widget to set the input focus. To use this feature, the client must support <i>Editres</i> protocol. In general, this option will be used with `<b>-window</b>' option. <p>If you want to set input focus to the widget <b>foo.bar.zot</b>, you can write <b>zot</b>, <b>bar.zot</b> or <b>foo.bar.zot</b> as <i>widget-name</i>. To avoid confusion, the <i>widget-name</i> should match with a single widget of the client.</p> <p>For example,</p> <p> <br/> <b>xvkbd -window xarchie -widget searchText -text &quot;\Ca\Ckabc\r</b>&quot;</p> <p> <br/> will enter the string ``<b>abc</b>'' to the ``Search Term'' field of a <b>xarchie</b> window.</p> </dd> 
<dt><b>-remote-display </b><i>display</i></dt> 
<dd>Specify the display (in the meaning of the X Window System) to connect; <br/> see also <i>Connect to Remote Display...</i>.</dd> 
<dt><b>-true-keypad</b></dt> 
<dd>If this option is specified, <i>xvkbd</i> will attempt to use <i>keysym</i>s such as <i>XK_KP_1</i> instead of <i>XK_1</i>. <p>Resource `<b>xvkbd.keypadKeysym: true</b>' has the same function.</p> </dd> 
<dt><b>-dict </b><i>filename</i></dt> 
<dd>Specify the default dictionary (list of words) file to be used for word completion. The `<i>Completion Dictionary</i>' filename set on the Property panel takes precedence over this. <p>Resource `<b>xvkbd.dictFile: </b><i>filename</i>' has the same function.</p> <p>See also ``Making your own completion dictionary''.</p> </dd> 
<dt><b>-minimizable</b></dt> 
<dd>Make <i>xvkbd</i> window can be minimized (iconified) even if no window manager is in use. When this feature is enabled, small triangle will be displayed at left ot the <i>xvkbd</i> main menu, and <i>xvkbd</i> window will be minimized when the triangle is clicked. <p>Resource `<b>xvkbd.minimizable: true</b>' has the same function.</p> </dd> 
<dt><b>-secure</b></dt> 
<dd>Disable invocation of external commands, including user assigned command and the online manual reader. Connection to another displays would also be disabled. This option may be useful when <i>xvkbd</i> is to be run with some kind of privileges. <p>Resource `<b>xvkbd.secure: true</b>' has the same function.</p> </dd> 
<dt><b>-nonexitable</b></dt> 
<dd>Disable termination of the <i>xvkbd</i> program. This option may be useful when <i>xvkbd</i> is to be run automatically for systems with no keyboards and users should not terminate the <i>xvkbd</i>. <p>Resource `<b>xvkbd.nonexitable: true</b>' has the same function.</p> </dd> 
<dt><b>-xdm</b></dt> 
<dd>Same as <b>-secure -nonexitable</b>. When <i>xvkbd</i> is to be run for login screen, it would be suggested to use this option.</dd> 
<dt><b>-modifiers </b><i>modifiers</i></dt> 
<dd>Normally, <i>xvkbd</i> will activate modifiers (control, shift, etc.) only while sending characters. If modifiers were specified with this option, the specified modifiers will be activated while corresponding key on the <i>xvkbd</i> window is in active. For example, you can specify <b>-modifiers shift,control,meta,alt</b> to apply this for those four modifiers. Maybe this can be useful when attempting to decorate the mouse operations with the modifiers. Please note that the modifiers will also be applied when attempting to click on the <i>xvkbd</i> window and which can prevent the correct operation in some situations. <p>Resource `<b>xvkbd.positiveModifiers: </b><i>modifiers...</i>' has the same function.</p> </dd> 
<dt><b>-debug</b></dt> 
<dd>Make <i>xvkbd</i> to output debug information. It also disables keyboard width adjustment, to help adjusting key size when making keyboard layout file. It also make <i>xvkbd</i> to accept signals SIGINT and SIGQUIT, which otherwise be ignored.</dd> 
<dt><b>-version</b></dt> 
<dd>Output version information and exit.  </dd>
</dl> <h2>Screenshot</h2>
<dl> 
<dt>Default (US)</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-normal.gif</dd> 
<dt>Belgian</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-belgian.gif</dd> 
<dt>Danish</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-danish.gif</dd> 
<dt>French</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-french.gif <p>http://t-sato.in.coocan.jp/xvkbd/xvkbd-french2.gif</p> </dd> 
<dt>German</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-german.gif</dd> 
<dt>Icelandic</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-icelandic.gif</dd> 
<dt>Italian</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-italian.gif</dd> 
<dt>Japanese (JIS-X-6002)</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-jisx6002.gif</dd> 
<dt>Japanese (JIS-X-6004)</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-jisx6004.gif</dd> 
<dt>Norwegian</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-norwegian.gif</dd> 
<dt>Portuguese</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-portuguese.gif</dd> 
<dt>Spanish</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-spanish.gif</dd> 
<dt>Swedish</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-swedish.gif</dd> 
<dt>Swiss/German</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-swissgerman.gif</dd> 
<dt>United Kingdom</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-uk.gif</dd> 
<dt>Latin-1</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-latin1.gif</dd> 
<dt>Small Keyboard (maybe suitable for PDAs)</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-small.gif</dd> 
<dt>Hebrew</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-hebrew.gif</dd> 
<dt>Greek</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-greek.gif</dd> 
<dt>Turkish</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-turkish.gif</dd> 
<dt>Slovene</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-slovene.gif</dd> 
<dt>Korean</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-korean.gif</dd> 
<dt>Russian (Cyrillic)</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-russian.gif  </dd>
</dl> <h2>Download</h2>
<dl> 
<dt><i>Latest Official Release</i></dt> 
<dd> <p><i>http://t-sato.in.coocan.jp/xvkbd/xvkbd-4.0.tar.gz</i> <br/> - source of version 4.0 (2019-08-31)</p> </dd> 
<dt>previous release</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-3.9.tar.gz <br/> - source of version 3.9 (2018-02-25) <p>http://t-sato.in.coocan.jp/xvkbd/xvkbd-3.8.tar.gz <br/> - source of version 3.8 (2017-06-06)</p> <p>http://t-sato.in.coocan.jp/xvkbd/xvkbd-3.7.tar.gz <br/> - source of version 3.7 (2015-09-12)</p> </dd>
</dl>
<p><i>xvkbd</i> is distributed under the terms of the GNU General Public License.</p>
  <h2>xmkmf</h2>
<dl> 
<dt> o </dt> 
<dd><i>untar</i> the source in a directory, and move to the directory</dd> 
<dt> o </dt> 
<dd>If you wish to use genuine <i>Xaw</i> instead of <i>Xaw3d</i>, edit <b>Imakefile</b> and remove (or comment-out) `<b>#define XAW3D</b>'. <p>When you are installing <i>xvkbd</i> (for example) in very old systems, you may also want to remove `<b>#define XTEST</b>' and `<b>#define I18N</b>' to disable XTEST and internationalization facility respectively.</p> </dd> 
<dt> o </dt> 
<dd>Run: <b>xmkmf; make install install.man</b>  </dd>
</dl> <h2>configure</h2>
<p>Alternatively, maybe you can:</p>
<dl> 
<dt> o </dt> 
<dd><i>untar</i> the source in a directory, and move to the directory</dd> 
<dt> o </dt> 
<dd>Run: <b>./configure; make; make install</b>  </dd>
</dl>  <h2>How to Customize <i>xvkbd</i></h2>
<p>Some degree of customization of <i>xvkbd</i> is possible by setting resources. Some resources are already described above, and resources to customizing keyboard layout are described below.</p>
<p>To set resources, you can:</p>
<dl> 
<dt> o </dt> 
<dd>put them in your <b>$HOME/.Xdefaults</b> file, or</dd> 
<dt> o </dt> 
<dd>load them via <i><a href="/docs/linux/man/1-xrdb/">xrdb</a></i>(1), or</dd> 
<dt> o </dt> 
<dd>set the filename to the <b>$XENVIRONMENT</b> environment variable, or</dd> 
<dt> o </dt> 
<dd>put them in application default directory as `<b>XVkbd-</b><i>suffix</i>' and set resource ``<b>xvkbd.customization: -</b><i>suffix</i>'', or</dd> 
<dt> o </dt> 
<dd>put them in application default directory as <b>XVkbd</b>.</dd>
</dl>
<p>Here, <i>application default directory</i> can be either of:</p>
<dl> 
<dt> o </dt> 
<dd>directories specified with <b>$XUSERFILESEACHPATH</b>, <b>$XAPPLRESDIR</b> or else <b>$HOME</b> environment variable</dd> 
<dt> o </dt> 
<dd>system's application default directory specified with <b>$XFILESEACHPATH</b> environment variable, or else the directory specified when compiling the X (e.g., <b>/usr/lib/X11/app-defaults</b>)</dd>
</dl>
<p>When the application default file is to be stored in the system's application default directory, the file must contain ``<b>#include &quot;XVkbd-common&quot;</b>'' near top of the file.</p>
<p><i>xvkbd</i> is distributed with some application default files, and they will be installed in the system's application default directory.</p>
 <h2>Making Window Small</h2>
<p>Size (and position) of <i>xvkbd</i> window can be set by `<b>xvkbd.windowGeometry</b>' resource. When making window small, you may need to choose the smaller font, too.</p>

<pre>  xvkbd.windowGeometry: 220x90
  xvkbd.compact: true
  xvkbd*Font: 6x12</pre>

<p>You may also want to set:</p>

<pre>  xvkbd.modalKeytop: true</pre>
<p> <br/> to display only the labels for the current shift state, instead of trying to always display all of them in the small keytop.</p>
<p>See also <b>XVkbd-small.ad</b> in the <i>xvkbd</i> distribution.</p>
 <h2>Removing Unwanted Keys</h2>
<p>Keys on <i>xvkbd</i> window can be removed by setting their width to 1. The resource name of the keys that start with a capital letter (and of the <b>space</b> key) is the same as the key itself, the others are of the form <i>&lt;row&gt;,&lt;col&gt;</i> (counting from zero).</p>
<p>To remove <i>Compose</i> key and make <i>Shift</i> key larger, you can write:</p>

<pre>  xvkbd*Multi_key.width: 1
  xvkbd*Shift_R.width: 75</pre>

<p>To remove right <i>Alt</i> and <i>Meta</i> key, you can write:</p>

<pre>  xvkbd*Alt_R.width: 1
  xvkbd*Meta_R.width: 1</pre>

 <h2>Customizing Keyboard Layout</h2>
<p>Layout of keys on the <i>xvkbd</i> window can be customized with following resources:</p>
<dl> 
<dt><b>xvkbd.NormalKeys</b></dt> 
<dd>list of keys available when neighter of <i>Shift</i> and <i>AltGr</i> are selected</dd> 
<dt><b>xvkbd.ShiftKeys</b></dt> 
<dd>list of keys available when <i>Shift</i> is selected</dd> 
<dt><b>xvkbd.AltgrKeys</b></dt> 
<dd>list of keys available when <i>AltGr</i> is selected</dd> 
<dt><b>xvkbd.ShiftAltgrKeys</b></dt> 
<dd>list of keys available when both <i>AltGr</i> and <i>Shift</i> are selected</dd> 
<dt><b>xvkbd.KeyLabels</b></dt> 
<dd>list of labels displayed on the keys</dd> 
<dt><b>xvkbd.NormalKeyLabels</b></dt> 
<dd>list of labels displayed on the keys <br/> when neither of <i>Shift</i> and <i>AltGr</i> are selected.</dd> 
<dt><b>xvkbd.ShiftKeyLabels</b></dt> 
<dd>list of labels displayed on the keys <br/> when <i>Shift</i> is selected</dd> 
<dt><b>xvkbd.AltgrKeyLabels</b></dt> 
<dd>list of labels displayed on the keys <br/> when <i>AltGr</i> is selected</dd> 
<dt><b>xvkbd.ShiftAltgrKeyLabels</b></dt> 
<dd>list of labels displayed on the keys <br/> when both <i>AltGr</i> and <i>Shift</i> are selected</dd>
</dl>
<p>Four resources to set labels on the keys (<b>xvkbd.NormalKeyLabels</b>, <b>xvkbd.ShiftKeyLabels</b>, <b>xvkbd.AltgrKeyLabels</b> and <b>xvkbd.ShiftAltgrKeyLabels</b>) will be used instead of <b>xvkbd.KeyLabels</b> when <b>xvkbd.modalKeytop</b> resoruce is set <b>true</b>.</p>
<p>In all of those resources, each keys are separated by spaces, and rows of keys are terminated with `<b> \n\</b>' (note that `<b>\n</b>' must have space before it). Please refer <b>XVkbd-german.ad</b> and <b>XVkbd-latin1.ad</b> in the <i>xvkbd</i> distribution for more about these resources.</p>
<p><b>XVkbd-german</b> and <b>XVkbd-latin1</b> will be installed in the system's application default directory, and setting the resource ``<b>xvkbd.customization: -german</b>'' will make <i>xvkbd</i> to use the German layout. For another method to activate those settings, please refer &quot;How to Customize <i>xvkbd</i>&quot; above.</p>
 <h2>Assigning Text to Function Keys</h2>
<p>Text can be assigned to each function keys (and, actually, to most other keys). If text is assigned to the function key, clicking on the key will send the assigned text instead of the function key itself. When pointer is on a key where text is assigned, the text will be displayed near the key.</p>
<p>The setting will be read from a text file which contains text for each function keys as:</p>

<pre>  F1 text for F1
  F2 text for F2
  s:F1 text for Shift-F1
  c:F1 text for Control-F1
  m:F1 text for Meta-F1
  a:F1 text for Alt-F1
  ...</pre>

<p>`<b>s:</b>', `<b>c:</b>', `<b>m:</b>' and `<b>a:</b>' before the keys name indicates four modifiers (<i>Shift</i>, <i>Control</i>, <i>Meta</i> and <i>Alt</i>) respectively.</p>
<p>If the first character of the assigned string is `<b>!</b>', the string will be used as command to be executed when the key is clicked. To assign string starting with `<b>!</b>' or `<b>\</b>', put `<b>\</b>' before the string.</p>
<p>The file is <b>$HOME/.xvkbd</b> in default, and it can be changed by setting the filename with <b>xvkbd.keyFile</b> resource.</p>
<p>For <b>F1</b> to <b>F12</b> with or without <i>Shift</i> modifier, it is possible to edit the assigned string on a panel popped up via &quot;<i>Edit Function Keys...</i>&quot; in the main menu.</p>
  <h2>Notes</h2>
<dl> 
<dt> o </dt> 
<dd>On <i>XFree86</i>, resolution switch with <i>Ctrl + Alt + Keypad-Plus</i> and <i>Ctrl + Alt + Keypad-Minus</i> may be simulated. However, <i>Ctrl + Alt + Backspace</i> will not be simulated.</dd> 
<dt> o </dt> 
<dd><i>Shift</i> is used to decide key to be sent and it will not used to set modifier bit when sending the event. You can use <b>xev</b> command to check what is actually sent.</dd> 
<dt> o </dt> 
<dd>If <i>Alt</i> or <i>Meta</i> is not defined as modifier, the key can't be used as modifier. You can use `<b>xmodmap -pm</b>' to check how modifiers are defined.</dd> 
<dt> o </dt> 
<dd><i>Num Lock</i> (and maybe other modifiers) on the physical keyboard may not work correctly when <i>xvkbd</i> is in use.  </dd>
</dl> <h2>Additional Informations</h2>
<dl> 
<dt>ChangeLog</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/ChangeLog</dd> 
<dt>FAQ - Possible Problems and Solutions</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/faq.html</dd> 
<dt>Hints to use <b>xvkbd -text</b></dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/xvkbd-text.html</dd> 
<dt>Note about how to send key events</dt> 
<dd>http://t-sato.in.coocan.jp/xvkbd/events.html  </dd>
</dl> <h2>Author</h2>
<p><i>xvkbd</i> was written by Tom Sato, and it is distributed under the terms of the GNU General Public License Version 2 or any later version.</p>
<p>Please send any feedback (such as bug reports, requests or comments) to Tom Sato &lt;VEF00200@nifty.com&gt;.</p>
<p>The latest version of this software and more information about it may be available at http://t-sato.in.coocan.jp/xvkbd/.</p>
