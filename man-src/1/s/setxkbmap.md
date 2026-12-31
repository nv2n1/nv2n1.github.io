---

title: "setxkbmap(1)"
name: "setxkbmap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setxkbmap/"
description: "setxkbmap – set the keyboard using the X Keyboard Extension"
---

<p>setxkbmap – set the keyboard using the X Keyboard Extension</p> <h2>SYNOPSIS</h2>
<pre><code>setxkbmap [ args ] [ layout [ variant [ option ... ] ] ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>setxkbmap</b> command maps the keyboard to use the layout determined by the options specified on the command line.</p>
<p>An XKB keymap is constructed from a number of components which are compiled only as needed. The source for all of the components can be found in <i>/usr/share/X11/xkb</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-compat <i>name</i></b></dt> 
<dd>Specifies the name of the compatibility map component used to construct a keyboard layout.</dd> 
<dt><b>-config <i>file</i></b></dt> 
<dd>Specifies the name of an XKB configuration file which describes the keyboard to be used.</dd> 
<dt><b>-device <i>device</i></b></dt> 
<dd>Specifies the numeric device id of the input device to be updated with the new keyboard layout. If not specified, the core keyboard device of the X server is updated.</dd> 
<dt><b>-display <i>display</i></b></dt> 
<dd>Specifies the display to be updated with the new keyboard layout.</dd> 
<dt><b>-geometry <i>name</i></b></dt> 
<dd>Specifies the name of the geometry component used to construct a keyboard layout.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints a message describing the valid input to <i>setxkbmap</i>.</dd> 
<dt><b>-I <i>directory</i></b></dt> 
<dd>Adds a directory to the list of directories to be used to search for specified layout or rules files.</dd> 
<dt><b>-keycodes <i>name</i></b></dt> 
<dd>Specifies the name of the keycodes component used to construct a keyboard layout.</dd> 
<dt><b>-keymap <i>name</i></b></dt> 
<dd>Specifies the name of the keymap description used to construct a keyboard layout.</dd> 
<dt><b>-layout <i>name</i></b></dt> 
<dd>Specifies the name of the layout used to determine the components which make up the keyboard description. The <i>-layout</i> option may only be used once. Multiple layouts can be specified as a comma-separated list.</dd> 
<dt><b>-model <i>name</i></b></dt> 
<dd>Specifies the name of the keyboard model used to determine the components which make up the keyboard description. Only one model may be specified on the command line.</dd> 
<dt><b>-option <i>name</i></b></dt> 
<dd>Specifies the name of an option to determine the components which make up the keyboard description; multiple options may be specified, one per <i>-option</i> flag. Note that <b>setxkbmap</b> adds options specified in the command line to the options that were set before (as saved in root window properties). If you want to replace all previously specified options, use the <i>-option</i> flag with an empty argument first.</dd> 
<dt><b>-print</b></dt> 
<dd>With this option <b>setxkbmap</b> just prints component names in a format acceptable by <b>xkbcomp</b> (an XKB keymap compiler) and exits. The option can be used for tests instead of a verbose option and in cases when one needs to run both the <b>setxkbmap</b> and the <b>xkbcomp</b> in chain (see below).</dd> 
<dt><b>-query</b></dt> 
<dd>With this option <b>setxkbmap</b> just prints the current rules, model, layout, variant, and options, then exits.</dd> 
<dt><b>-rules <i>file</i></b></dt> 
<dd>Specifies the name of the rules file used to resolve the requested layout and model to a set of component names.</dd> 
<dt><b>-symbols <i>name</i></b></dt> 
<dd>Specifies the name of the symbols component used to construct a keyboard layout.</dd> 
<dt><b>-synch</b></dt> 
<dd>Force synchronization for X requests.</dd> 
<dt><b>-types <i>name</i></b></dt> 
<dd>Specifies the name of the types component used to construct a keyboard layout.</dd> 
<dt><b>-variant <i>name</i></b></dt> 
<dd>Specifies which variant of the keyboard layout should be used to determine the components which make up the keyboard description. The <i>-variant</i> option may only be used once. Multiple variants can be specified as a comma-separated list and will be matched with the layouts specified with <i>-layout</i>.</dd> 
<dt><b>-verbose|-v [<i>level</i>]</b></dt> 
<dd>Specifies level of verbosity in output messages. Valid levels range from 0 (least verbose) to 10 (most verbose). The default verbosity level is 5. If no level is specified, each <i>-v</i> or <i>-verbose</i> flag raises the level by 1.</dd> 
<dt><b>-version</b></dt> 
<dd>Prints the program's version number.</dd>
</dl> <h2>USING WITH xkbcomp</h2>
<p>If you have an Xserver and a client shell running on different computers and some XKB configuration files on those machines are different, you can get problems specifying a keyboard map by model, layout, and options names. This is because <b>setxkbmap</b> converts its arguments to names of XKB configuration files according to files that are on the client-side computer, then sends these file names to the server where <b>xkbcomp</b> has to compose a complete keyboard map using files which the server has. Thus if the sets of files differ in some way, the names that <b>setxkbmap</b> generates can be unacceptable on the server side. You can solve this problem by running the <b>xkbcomp</b> on the client side too. With the <i>-print</i> option <b>setxkbmap</b> just prints the file names in an appropriate format to its stdout and this output can be piped directly to the <b>xkbcomp</b> input. For example, the command</p>
<p><b>setxkbmap us -print | xkbcomp - $DISPLAY</b></p>
<p>makes both steps run on the same (client) machine and loads a keyboard map into the server.</p>
 <h2>XWAYLAND</h2>
<p>Xwayland is an X server that uses a Wayland Compositor as backend. Xwayland acts as translation layer between the X protocol and the Wayland protocol but does not manage the keymaps - these are handled by the Wayland Compositor.</p>
<p>Changing the keymap with <b>setxkbmap</b> is not supported by Xwayland. In most instances, using <b>setxkbmap</b> on Xwayland is indicative of a bug in a shell script and <b>setxkbmap</b> will print a warning. Use the Wayland Compositor's native XKB configuration methods instead.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xkbcomp/">xkbcomp</a>(1), <a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a>(7)</p> <h2>FILES</h2>
<p><i>/usr/share/X11/xkb</i></p>
