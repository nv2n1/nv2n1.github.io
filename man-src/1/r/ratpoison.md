---
title: "ratpoison(1)"
name: "ratpoison"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ratpoison/"
description: "ratpoison – window manager without mouse dependency"
---

<p><code>ratpoison</code> – window manager without mouse dependency</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ratpoison</code></td> <td>[<code>-hv</code>]</td> </tr>
</table><table> <tr> <td><code>ratpoison</code></td> <td>[<code>-d</code> <var>dpy</var>] [<code>-s</code> <var>num</var>] [<code>-f</code> <var>file</var>]</td> </tr>
</table><table> <tr> <td><code>ratpoison</code></td> <td>[<code>-d</code> <var>dpy</var>] [<code>-s</code> <var>num</var>] [<code>-i</code>] <code>-c</code> <var>command</var> [<code>-c</code> <var>command ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ratpoison</code> is a Window Manager without fat library dependencies, fancy graphics or rat dependence.</p>
<p>The screen can be split into non-overlapping frames. All windows are kept maximized inside their frames.</p>
<p>All interaction with the window manager is done through keystrokes. <code>ratpoison</code> has a prefix map to minimize key clobbering.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code>, <code>--command</code></dt> 
<dd>Send ratpoison a command. There must be a ratpoison instance running as window manager for the given display/screen for this to work. Do not forget to quote the command if it contains spaces. For example: <p><code><code>ratpoison</code> <code>-c</code> &quot;<var>echo hello world</var>&quot;</code></p> </dd> 
<dt><code>-d</code>, <code>--display</code> <var>display</var></dt> 
<dd>Set the X display to use or send commands to.</dd> 
<dt><code>-f</code>, <code>--file</code> <var>filename</var></dt> 
<dd>Specify an alternate configuration file. If this is not given, <code>ratpoison</code> will try $HOME/.ratpoisonrc and if that does not exist /etc/ratpoisonrc and execute each command when starting up.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Show summary of options.</dd> 
<dt><code>-i</code>, <code>--interactive</code></dt> 
<dd>Execute commands given with <code>-c</code> or <code>--command</code> in interactive mode. That means it will behave exactly as if called with <code>C-t :</code> like prompting for missing arguments and things like that.</dd> 
<dt><code>-s</code>, <code>--screen</code> <var>number</var></dt> 
<dd>Only use the specified screen.</dd> 
<dt><code>-v</code>, <code>--version</code></dt> 
<dd>Show version of program.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>To avoid conflicts with other programs, all default ratpoison key bindings start with an escape key, per default <code>C-t</code> (read Control-t). Some important default key bindings:</p>
<dl> 
<dt><code>C-t ?</code></dt> 
<dd>Show key bindings</dd> 
<dt><code>C-t c</code></dt> 
<dd>Start an X terminal</dd> 
<dt><code>C-t n</code></dt> 
<dd>Switch to next window</dd> 
<dt><code>C-t p</code></dt> 
<dd>Switch to previous window</dd> 
<dt><code>C-t 1</code> | <code>2</code> | <code>3</code> | <code>4</code> | <code>5</code> | <code>6</code> | <code>7</code> | <code>8</code> | <code>9</code></dt> 
<dd>Switch to window number 1 | 2 | ...</dd> 
<dt><code>C-t k</code></dt> 
<dd>Close the current window</dd> 
<dt><code>C-t K</code></dt> 
<dd>XKill the current application</dd> 
<dt><code>C-t s</code> | <code>S</code></dt> 
<dd>Split the current frame into two vertical | horizontal ones</dd> 
<dt><code>C-t Tab</code> | <code>Left</code> | <code>Up</code> | <code>Right</code> | <code>Down</code></dt> 
<dd>Switch to the next | left | top | right | bottom frame.</dd> 
<dt><code>C-t Q</code></dt> 
<dd>Make the current frame the only one</dd> 
<dt><code>C-t :</code></dt> 
<dd>Execute a ratpoison command</dd>
</dl>
<p>Further default key bindings can be found in parentheses after the commands in the next section.</p> <h2>COMMANDS AND DEFAULT ALIASES</h2>
<dl> 
<dt><code>abort</code></dt> 
<dd>(<code>C-t C-g</code>) Do nothing and that successfully. (Useful if you pressed <code>C-t</code> in error).</dd> 
<dt><code>addhook</code> <var>event command</var></dt> 
<dd>Add a hook: run <var>command</var> whenever <var>event</var> is called. Possible events are: <dl> 
<dt><code>deletewindow</code></dt> 
<dd>Run after a window is withdrawn.</dd> 
<dt><code>newwindow</code></dt> 
<dd>Run after a new window is mapped.</dd> 
<dt><code>key</code></dt> 
<dd>Run whenever a top level key is pressed (by default <code>C-t</code>).</dd> 
<dt><code>quit</code></dt> 
<dd>Run before exiting <code>ratpoison</code>.</dd> 
<dt><code>restart</code></dt> 
<dd>Run before restarting <code>ratpoison</code>.</dd> 
<dt><code>switchframe</code></dt> 
<dd>Run after a frame actually switched, but before the window in it is focused.</dd> 
<dt><code>switchgroup</code></dt> 
<dd>Run after selecting a new group.</dd> 
<dt><code>switchscreen</code></dt> 
<dd>Run when the user switches to a different screen.</dd> 
<dt><code>switchwin</code></dt> 
<dd>Run after a new window is selected. (With dedication, it may already be inactive again, if it was put into another frame)</dd> </dl> </dd> 
<dt><code>alias</code> <var>alias command</var></dt> 
<dd>Add <var>alias</var> as new way to call <var>command</var>.</dd> 
<dt><code>bind</code> <var>key command</var></dt> 
<dd>alias for &quot;<code>definekey</code> <code>root</code> <var>key command</var>&quot;</dd> 
<dt><code>banish</code></dt> 
<dd>(<code>C-t b</code>) Banish the rat cursor to the lower right corner of the screen.</dd> 
<dt><code>banishrel</code></dt> 
<dd>Banish the rat cursor to the lower right corner of the current window. If there isn't a window in the current frame, it banishes the rat cursor to the lower right corner of the frame.</dd> 
<dt><code>chdir</code> [<var>directory</var>]</dt> 
<dd>If the optional argument is given, change the current directory of <code>ratpoison</code> to <var>directory</var>. If nothing is given, change it to the value of the environment variable &quot;<code>HOME</code>&quot;.</dd> 
<dt><code>clrunmanaged</code></dt> 
<dd>Clears the unmanaged window list.</dd> 
<dt><code>cnext</code></dt> 
<dd>Like <code>next</code> but switch to the next window with another resource class than the current one. (That means the next window belonging to another type of application than the current one.)</dd> 
<dt><code>cprev</code></dt> 
<dd>Like <code>prev</code> but switch to the previous window with another resource class than the current one. (That means the previous window belonging to another type of application than the current one.)</dd> 
<dt><code>colon</code> <var>ratpoison-command</var> (<code>C-t :</code>)</dt> 
<dd>Execute <var>ratpoison-command</var> interactively. (i.e. ask for possible missing arguments.)</dd> 
<dt><code>cother</code></dt> 
<dd>Like <code>other</code> but switch to the window of the current group that was last accessed and has another resource class but is not currently visible.</dd> 
<dt><code>curframe</code> (<code>C-t F</code>)</dt> 
<dd>Show a bar marking the current frame.</dd> 
<dt><code>definekey</code> <var>keymap key command</var></dt> 
<dd>Add a new key binding in <var>keymap</var> for <var>key</var> to execute <var>command</var>. Default keymaps are <code>top</code> normally only containing <code>C-t</code>, which reads a key from <code>root</code>, containing all the normal commands. <p>Note that you have to describe &quot;:&quot; by &quot;colon&quot;, &quot;!&quot; by &quot;exclam&quot; and so on. If you cannot guess a name of a key, try either <code>C-t</code> <var>key</var> and look at the error message, or try <code>:describekey</code> <code>root</code> and pressing the key.</p> </dd> 
<dt><code>dedicate</code> [<code>0</code> | <code>1</code>]</dt> 
<dd>Consider the current frame dedicated/chaste (<code>1</code>) or promiscuous (<code>0</code>). <p>A dedicated frame will not accept new windows. When new windows are to be focused, they will be opened in a non-dedicated frame instead.</p> <p>If no argument is given, toggle the current dedicateness. By default no windows are dedicated.</p> </dd> 
<dt><code>delete</code> (<code>C-t k</code>)</dt> 
<dd>Close the current window.</dd> 
<dt><code>delkmap</code> <var>keymap</var></dt> 
<dd>Deletes the keymap named <var>keymap</var>, that was generated with <code>newkmap</code>. The keymaps <code>top</code> (or whatever was specified by <code>set</code> <var>topkmap</var>) and <code>root</code> cannot be deleted.</dd> 
<dt><code>describekey</code> <var>keymap</var></dt> 
<dd>Grab the next key. Similar to <code>readkey</code>, <code>describekey</code> shows only the command in <var>keymap</var>, that would be executed by <code>readkey</code>.</dd> 
<dt><code>echo</code> <var>text</var></dt> 
<dd>Show <var>text</var> as <code>ratpoison</code> message.</dd> 
<dt><code>escape</code> <var>key</var></dt> 
<dd>Update the default escape key to <var>key</var>. <p>Strictly speaking it updates the <code>readkey</code> <code>root</code> command in the keymap <code>top</code> to <var>key</var>, the <code>other</code> binding in <code>root</code> to <var>key</var>, and <code>meta</code> binding in <code>root</code> to <var>key</var> without modifiers or <code>C-</code><var>key</var> if <var>key</var> has no modifiers. (If <code>set</code> <code>topkmap</code> was called with an argument other than <code>top</code> that will be used instead of <code>top</code>.)</p> </dd> 
<dt><code>exchangedown</code> (<code>C-t C-Down</code>)</dt> 
<dd>Exchange the window in the current frame with the window in the frame below the current frame.</dd> 
<dt><code>exchangeleft</code> (<code>C-t C-Left</code>)</dt> 
<dd>Exchange the window in the current frame with the window in the frame left of the current frame.</dd> 
<dt><code>exchangeright</code> (<code>C-t C-Right</code>)</dt> 
<dd>Exchange the window in the current frame with the window in the frame right of the current frame.</dd> 
<dt><code>exchangeup</code> (<code>C-t C-Up</code>)</dt> 
<dd>Exchange the window in the current frame with the window in the frame above the current frame.</dd> 
<dt><code>exec</code> <var>shell-command</var> (<code>C-t !</code>)</dt> 
<dd>Spawn a shell executing <var>shell-command</var>.</dd> 
<dt><code>execa</code> <var>shell-command</var></dt> 
<dd>Spawn a shell executing <var>shell-command</var>, without remembering the current frame, so that _NET_WM_PID declaring programs will be placed into the frame active when they open a window instead of the frame active when <code>ratpoison</code> gets this command.</dd> 
<dt><code>execf</code> <var>frame shell-command</var></dt> 
<dd>Spawn a shell executing <var>shell-command</var>, showing _NET_WM_PID supporting programs in the given frame instead of the frame selected when this program is run.</dd> 
<dt><code>fdump</code> [<var>screenno</var>]</dt> 
<dd>Output the defining data for all frames of the current screen, or for screen number <var>screenno</var> if this is specified.</dd> 
<dt><code>focus</code> (<code>C-t Tab</code>)</dt> 
<dd>Focus the next frame.</dd> 
<dt><code>focuslast</code></dt> 
<dd>Switch to the last selected focus.</dd> 
<dt><code>focusleft</code> (<code>C-t Left</code>)</dt> 
<dd>Switch to the frame to the left of the current one.</dd> 
<dt><code>focusdown</code> (<code>C-t Down</code>)</dt> 
<dd>Switch to the frame beneath the current one.</dd> 
<dt><code>focusright</code> (<code>C-t Right</code>)</dt> 
<dd>Switch to the frame to the right of the current one.</dd> 
<dt><code>focusprev</code></dt> 
<dd>Focus the previous frame.</dd> 
<dt><code>focusup</code> (<code>C-t Up</code>)</dt> 
<dd>Switch to the frame above the current one.</dd> 
<dt><code>frestore</code> <var>frames</var></dt> 
<dd>Replace the current frames with the ones specified in <var>frames</var> in the format as generated by <code>fdump</code>.</dd> 
<dt><code>fselect</code> [<var>frameno</var>] (<code>C-t f</code>)</dt> 
<dd>If an argument is supplied, switch to a frame given by number <var>frameno</var>. <p>If no argument is given, show a frame selector in each frame and wait for a key to be pressed. If the key matches an existing frame selector, this frame gets focused.</p> <p>Frame selectors are by default the numbers starting with zero, but they can be changed by <code>set</code>ting <var>framesels</var>.</p> </dd> 
<dt><code>gdelete</code> [<var>group</var>]</dt> 
<dd>If the optional argument <var>group</var> is supplied, delete <var>group</var>. Otherwise delete the current group. If the last group is deleted, a new group with name <code>default</code> is created. The group has to be empty, otherwise it cannot be deleted.</dd> 
<dt><code>getenv</code> <var>variable</var></dt> 
<dd>Output the value of the environment variable <var>variable</var>.</dd> 
<dt><code>getsel</code></dt> 
<dd>Paste the current X Selection into the current window.</dd> 
<dt><code>gmerge</code> <var>group</var></dt> 
<dd>Move all windows from group <var>group</var> into the current group.</dd> 
<dt><code>gmove</code> <var>group</var></dt> 
<dd>Move the current window into group <var>group</var>.</dd> 
<dt><code>gnew</code> <var>group</var></dt> 
<dd>Create a new group with name <var>group</var> and select it. Most window commands only see (and thus select, consider next, previous or last) windows within the group active when they are issued.</dd> 
<dt><code>gnewbg</code> <var>group</var></dt> 
<dd>Create a new group named <var>group</var>, but do not select it.</dd> 
<dt><code>gnext</code></dt> 
<dd>Select the next group. Most window commands only see windows in the effective group.</dd> 
<dt><code>gnumber</code> [<var>old new</var>]</dt> 
<dd>Give the number <var>new</var> to the group with the number <var>old</var> or the current group.</dd> 
<dt><code>gother</code></dt> 
<dd>Select the last accessed group. Most window commands only see windows in the effective group.</dd> 
<dt><code>gprev</code></dt> 
<dd>Select the prior group. Most window commands only see windows in the effective group.</dd> 
<dt><code>gravity</code> [<code>nw</code> | <code>w</code> | <code>sw</code> | <code>n</code> | <code>c</code> | <code>s</code> | <code>ne</code> | <code>e</code> | <code>se</code>]</dt> 
<dd>Change how in its frame the current window is aligned.</dd> 
<dt><code>grename</code></dt> 
<dd>Rename current group.</dd> 
<dt><code>groups</code></dt> 
<dd>Output a list of all groups with their number.</dd> 
<dt><code>gselect</code> <var>group</var></dt> 
<dd>Select the group named <var>group</var>.</dd> 
<dt><code>help</code> [<var>keymap</var>]</dt> 
<dd>If the optional parameter <var>keymap</var> is given, list all keybindings in this keymap, otherwise list all key bindings in keymap <code>root</code>.</dd> 
<dt><code>hsplit</code> [<var>l</var><code>/</code><var>p</var> | [<code>-</code>]<var>pixels</var>] (<code>C-t S</code>)</dt> 
<dd>Split the current frame into left frame and a right frame. If no parameter is given, split in halves. If two numbers separated by a slash (‘<code>/</code>’) are given, the left one is <var>l</var> times the <var>p</var>th part and the right one (<var>p</var> <code>-</code> <var>l</var>) times the <var>p</var>th part of the prior width. Otherwise the right half is <var>pixels</var> wide or the left one is <var>pixels</var> wide, depending whether there is ‘<code>-</code>’ in front of the number or not.</dd> 
<dt><code>inext</code></dt> 
<dd>Like <code>next</code> but switch to the next window with the same resource class as the current one. (That means the next window belonging to the same application as the current one.)</dd> 
<dt><code>info</code> (<code>C-t i</code>)</dt> 
<dd>Output the current the width, height, window number and window name of the current window. (What name means is chosen by “<code>set</code> <var>winname</var>”.)</dd> 
<dt><code>iprev</code></dt> 
<dd>Like <code>prev</code> but switch to the previous window with the same resource class as the current one. (That means the previous window belonging to the same application as the current one.)</dd> 
<dt><code>iother</code></dt> 
<dd>Like <code>other</code> but switch to the window of the current group that was last accessed and has the same resource class but is not currently visible.</dd> 
<dt><code>kill</code> (<code>C-t K</code>)</dt> 
<dd>Close the X-connection of the X-client responsible for the current window.</dd> 
<dt><code>lastmsg</code> (<code>C-t m</code>)</dt> 
<dd>Reshow the last message.</dd> 
<dt><code>license</code> (<code>C-t V</code>)</dt> 
<dd>Show <code>ratpoison</code>'s license.</dd> 
<dt><code>link</code> <var>key</var> [<var>keymap</var>]</dt> 
<dd>Do what <var>key</var> is bound to in the keymap <var>keymap</var> if supplied. Otherwise what <var>key</var> is bound to in keymap <code>root</code>.</dd> 
<dt><code>listhook</code> <var>event</var></dt> 
<dd>List all commands specified with <code>addhook</code> to be executed when even <var>event</var> occurs.</dd> 
<dt><code>meta</code> [<var>key</var>] (<code>C-t t</code>)</dt> 
<dd>Send the escape key (that which normally is <code>C-t</code>) to the current window. If a <var>key</var> is specified, this is sent instead. Note that some applications by default ignore the synthetic key that is sent using this command as it is considered a security hole. xterm is one such application.</dd> 
<dt><code>msgwait</code> [<var>seconds</var>]</dt> 
<dd>Set the duration the message window is shown. If <var>seconds</var> is zero, wait infinitely. This command is deprecated, please set the <var>msgwait</var> variable instead.</dd> 
<dt><code>newkmap</code> <var>keymap</var></dt> 
<dd>Generate a new keymap named <var>keymap</var>. This keymap can be used to add new key-command mappings to it with <code>definekey</code> and can be called with <code>readkey</code>.</dd> 
<dt><code>newwm</code> <var>new-window-manager</var></dt> 
<dd>Quit <code>ratpoison</code> and execute <var>new-window-manager</var> instead.</dd> 
<dt><code>next</code> (<code>C-t Return</code> | <code>C-t n</code> | <code>C-t space</code>)</dt> 
<dd>Switch to the next window in the current group.</dd> 
<dt><code>nextscreen</code> (<code>C-t N</code>)</dt> 
<dd>Switch to the next screen. (If you have multiple physical ones.)</dd> 
<dt><code>number</code> <var>new</var> [<var>old</var>]</dt> 
<dd>Give the number <var>new</var> to the window with the number <var>old</var> or the current window.</dd> 
<dt><code>only</code> (<code>C-t Q</code>)</dt> 
<dd>Remove all frames on the current screen except the current frame and maximize this one to the size of the whole screen.</dd> 
<dt><code>other</code> (<code>C-t C-t</code>)</dt> 
<dd>Switch to the window of the current group that was last accessed but is not currently visible.</dd> 
<dt><code>prev</code> (<code>C-t p</code>)</dt> 
<dd>Switch to the previous window in the current group.</dd> 
<dt><code>prevscreen</code> (<code>C-t P</code>)</dt> 
<dd>Switch to the previous screen. (If you have multiple physical ones.)</dd> 
<dt><code>prompt</code> [<var>prompt</var>]</dt> 
<dd><code>ratpoison</code> will ask the user for input, showing <var>prompt</var> (or a single colon, if no argument is given) and output the input the user has made. Note that this command probably does not make much sense in interactive mode.</dd> 
<dt><code>putsel</code> <var>x-selection</var></dt> 
<dd>Replace the X selection with the text <var>x-selection</var>. It can be inserted into the current window with <code>getsel</code>.</dd> 
<dt><code>quit</code></dt> 
<dd>Quit <code>ratpoison</code>.</dd> 
<dt><code>ratinfo</code></dt> 
<dd>Display the x y coordinates of the rat cursor relative to the screen.</dd> 
<dt><code>ratrelinfo</code></dt> 
<dd>Display the x y coordinates of the rat cursor relative to the current window or current frame if no window is focused</dd> 
<dt><code>ratwarp</code> <var>x y</var></dt> 
<dd>Move the rat cursor to the position (<var>x</var>, <var>y</var>).</dd> 
<dt><code>ratrelwarp</code> <var>deltax deltay</var></dt> 
<dd>Move the rat cursor to (<var>deltax</var>, <var>deltay</var>), relative to the current position.</dd> 
<dt><code>ratclick</code> [<var>button</var>]</dt> 
<dd>Simulate a rat click with <var>button</var> (button 1=left button if none given).</dd> 
<dt><code>rathold</code> {<code>up</code> | <code>down</code>} [<var>button</var>]</dt> 
<dd>Simulate pressing|releasing rat button <var>button</var> (1=left button if none given).</dd> 
<dt><code>readkey</code> <var>keymap</var></dt> 
<dd>Grab the next key pressed, and execute the command associated to this key in <var>keymap</var>. To show it is waiting for a key, <code>ratpoison</code> will change the rat cursor to a square if <var>waitcursor</var> is set. This command is perhaps best described with its usage in the default configuration: by pressing <code>C-t</code>, which is the only key in the keymap top , the command &quot;<code>readkey</code> <code>root</code>&quot; is executed. The next key then executes the command in keymap <code>root</code> belonging to this command.</dd> 
<dt><code>redisplay</code> (<code>C-t l</code>)</dt> 
<dd>Extend the current window to the whole size of its current frame and redisplay it. (Useful to redisplay normal windows or bring transient windows to the full size of the frame as only normal windows are maximized by <code>ratpoison</code>)</dd> 
<dt><code>redo</code> (<code>C-t U</code>)</dt> 
<dd>Revert the last <code>undo</code> of frame changes.</dd> 
<dt><code>remhook</code> <var>event command</var></dt> 
<dd>Remove command <var>command</var> from the list of commands to be called when event <var>event</var> is hit. (The command has to specified, as an event can have multiple commands attached to it.) Use &quot;<code>listhook</code> <var>hook</var>&quot; to get a list of all attached commands.</dd> 
<dt><code>remove</code> (<code>C-t R</code>)</dt> 
<dd>Remove the current frame and extend some frames around to fill the remaining gap.</dd> 
<dt><code>removedown</code> (<code>C-t M-Down</code>)</dt> 
<dd>Kill frames directly below the current frame, extending the current frame as much as possible.</dd> 
<dt><code>removeleft</code> (<code>C-t M-Left</code>)</dt> 
<dd>Kill frames directly left of the current frame, extending the current frame as much as possible.</dd> 
<dt><code>removeup</code> (<code>C-t M-Up</code>)</dt> 
<dd>Kill frames directly above the current frame, extending the current frame as much as possible.</dd> 
<dt><code>removeright</code> (<code>C-t M-Right</code>)</dt> 
<dd>Kill frames directly right of the current frame, extending the current frame as much as possible.</dd> 
<dt><code>resize</code> [<var>deltax deltay</var>] (<code>C-t r</code>)</dt> 
<dd>If <var>deltax</var> and <var>deltay</var> are supplied, resize the current frame by that (i.e. move the bottom right corner by the given offsets and then move this frame and resize adjacent frames to make the frames fill the whole screen again.) <p>If in interactive mode no arguments are supplied, resize the current frame interactively:</p>  <dl> 
<dt><code>Return</code></dt> 
<dd>finish resizing</dd> 
<dt><code>C-g</code>, <code>Escape</code></dt> 
<dd>abort resizing</dd> 
<dt><code>C-n</code>, <code>Down</code>, <code>j</code></dt> 
<dd>grow vertically</dd> 
<dt><code>C-p</code>, <code>Up</code>, <code>k</code></dt> 
<dd>shrink vertically</dd> 
<dt><code>C-f</code>, <code>Right</code>, <code>l</code></dt> 
<dd>grow horizontally</dd> 
<dt><code>C-b</code>, <code>Up</code>, <code>h</code></dt> 
<dd>shrink horizontally</dd> 
<dt><code>s</code></dt> 
<dd>shrink to size of current window</dd> </dl> <p>While resizing interactively, changes are in multiples of the amount of pixels given by <code>set</code> <code>resizeunit</code> (by default 10).</p> </dd> 
<dt><code>restart</code></dt> 
<dd>Restart <code>ratpoison</code>.</dd> 
<dt><code>rudeness</code> [<var>rudeness</var>]</dt> 
<dd>This command is deprecated, please use the <var>rudeness</var> variable instead.</dd> 
<dt><code>sdump</code></dt> 
<dd>Output the list of all screens. The screens are separated by commas. Each screen is shown as 6 values: its number, its x-coordinate, its y-coordinate, its width, its height and if it is currently selected (1=true, 0=false).</dd> 
<dt><code>select</code> {<code>-</code> | <var>name</var> | <var>number</var>} (<code>C-t '</code>)</dt> 
<dd>If a number is given, switch to the window with number <var>number</var>. If a name is given, switch to the window in the current group with name <var>name</var>. Blank the current frame, if <code>-</code> is given.</dd> 
<dt><code>set</code> [<var>variable</var> [<var>value</var>]]</dt> 
<dd>If no argument is given, output all <code>ratpoison</code> variables and their values. <p>If one argument is given, output the value of <code>ratpoison</code> variable <var>variable</var>. Otherwise set <var>variable</var> to <var>value</var>. What values are valid depends on the variable. See the section VARIABLES later in this document for details.</p> </dd> 
<dt><code>setenv</code> <var>variable value</var></dt> 
<dd>Set the environment variable <var>variable</var> to <var>value</var>. (Environment variables will be passed to all programs started from <code>ratpoison</code>.)</dd> 
<dt><code>sfdump</code></dt> 
<dd>Output all frames similar to <code>fdump</code>, but not limited to one screen, but all screens at once and with the screen number after each frame.</dd> 
<dt><code>sfrestore</code> <var>frames</var></dt> 
<dd>Replace the current frames with the ones specified in <var>frames</var> in the format as generated by <code>sfdump</code>.</dd> 
<dt><code>shrink</code></dt> 
<dd>Shrink the current frame to the size of the current window with in.</dd> 
<dt><code>split</code> [<var>split</var>] (<code>C-t s</code>)</dt> 
<dd>alias for <code>vsplit</code></dd> 
<dt><code>source</code> <var>file</var></dt> 
<dd>Read <var>file</var> and execute each line as <code>ratpoison</code> command.</dd> 
<dt><code>sselect</code> <var>screennumber</var></dt> 
<dd>Switch to the screen <var>screennumber</var>. (If you have multiple physical ones.)</dd> 
<dt><code>startup_message</code> {<code>on</code> | <code>off</code>}</dt> 
<dd>Select whether <code>ratpoison</code> will show a startup message or not. This command is deprecated, please use the <var>startupmessage</var> variable instead.</dd> 
<dt><code>swap</code> <var>dest-frame</var> [<var>src-frame</var>] (<code>C-t x</code>)</dt> 
<dd>Exchange the window in <var>src-frame</var> (or the current frame if there is no second argument) with the window <var>dest-frame</var> (or ask interactively which frame to swap with if there is no argument).</dd> 
<dt><code>time</code> (<code>C-t a</code>)</dt> 
<dd>Output current data and time.</dd> 
<dt><code>title</code> <var>newname</var> (<code>C-t A</code>)</dt> 
<dd>Overwrite the title of the current window with <var>newname</var>. All following <code>ratpoison</code> commands will only know the window under the new name.</dd> 
<dt><code>tmpwm</code> <var>tmpwm</var></dt> 
<dd>Temporarily give control over to the other window manager <var>tmpwm</var>, reclaiming control when that WM terminates.</dd> 
<dt><code>unalias</code> <var>alias</var></dt> 
<dd>Remove the alias <var>alias</var>.</dd> 
<dt><code>unbind</code> <var>key</var></dt> 
<dd>alias for <p><code><code>undefinekey</code> <var>root key</var></code></p> </dd> 
<dt><code>undefinekey</code> <var>keymap key</var></dt> 
<dd>Remove the binding for <var>key</var> from <var>keymap</var>.</dd> 
<dt><code>undo</code> (<code>C-t _</code>, <code>C-t u</code>)</dt> 
<dd>Un-do the last change to the frameset. (Like splitting, resizing, deleting, ...) <p>The amount of steps that can be undone is specified by the variable <var>maxundos</var>.</p> </dd> 
<dt><code>unmanage</code> [<var>name</var>]</dt> 
<dd>Add <var>name</var> to the list of unmanaged windows. Thus, windows of this name will not be managed but allowed to choose their position themselves. <p>In non-interactive mode calling it without arguments will print the list.</p> <p>The list can be cleared again by calling <code>clrunmanaged</code>.</p> </dd> 
<dt><code>unsetenv</code> <var>variable</var></dt> 
<dd>Remove variable <var>variable</var> from the list of environment variables.</dd> 
<dt><code>verbexec</code> <var>cmdline</var></dt> 
<dd>Spawn a shell executing <var>cmdline</var> after showing a message with the command.</dd> 
<dt><code>version</code> (<code>C-t v</code>)</dt> 
<dd>Output version and compile time information.</dd> 
<dt><code>vsplit</code> [<var>l</var><code>/</code><var>p</var> | <var>pixels-from-top</var> | <code>-</code><var>pixels-from-bottom</var>] (<code>C-t s</code>)</dt> 
<dd>Split the current frame into upper frame and a lower frame. If no parameter is given, split in halves. If two numbers separated by a slash (“<code>/</code>”) are given, the upper one is <var>l</var> times the <var>p</var>th part and the lower one (<var>p</var> <code>-</code> <var>l</var>) times the <var>p</var>th part of the prior height. Otherwise the lower one is <var>pixels from bottom</var> wide or the upper one <var>pixels from top</var> high, depending whether there is a “<code>-</code>” in front of the number or not.</dd> 
<dt><code>warp</code> {<code>on</code> | <code>off</code>}</dt> 
<dd>Select if focusing a window moves the rat cursor to the place it had been last time this window was focused, or not. This command is deprecated, please set the <var>warp</var> variable instead.</dd> 
<dt><code>windows</code> [<var>format</var>] (<code>C-t w</code>)</dt> 
<dd>In interactive mode, show the list of all windows in the current group for the duration specified by the variable <var>msgwait</var>. If <var>msgwait</var> was zero, toggle between indefinitely showing and not showing. <p>The messages are shown in columns or rows depending on the value of <var>winliststyle</var> in the format set by <code>set</code> <var>winfmt</var>. The following substitutions happen in format:</p>  <dl> 
<dt><code>%a</code></dt> 
<dd>application name (resource name)</dd> 
<dt><code>%c</code></dt> 
<dd>resource class</dd> 
<dt><code>%f</code></dt> 
<dd>frame number</dd> 
<dt><code>%g</code></dt> 
<dd>gravity of the window</dd> 
<dt><code>%h</code></dt> 
<dd>height of the window</dd> 
<dt><code>%H</code></dt> 
<dd>unit to resize the window vertically (height_inc)</dd> 
<dt><code>%i</code></dt> 
<dd>X Window ID</dd> 
<dt><code>%p</code></dt> 
<dd>process ID</dd> 
<dt><code>%l</code></dt> 
<dd>last access number</dd> 
<dt><code>%M</code></dt> 
<dd>string <code>Maxsize</code>, if it specifies a maximum size</dd> 
<dt><code>%n</code></dt> 
<dd>window number</dd> 
<dt><code>%s</code></dt> 
<dd>window status (‘<code>*</code>’ is active window, ‘<code>+</code>’ would be chosen by <code>other</code>, ‘<code>-</code>’ otherwise)</dd> 
<dt><code>%S</code></dt> 
<dd>screen number</dd> 
<dt><code>%t</code></dt> 
<dd>window name (see <code>set</code> <var>winname</var>),</dd> 
<dt><code>%T</code></dt> 
<dd>the string “<code>Transient</code>”, if it is a transient window</dd> 
<dt><code>%w</code></dt> 
<dd>width of the window</dd> 
<dt><code>%W</code></dt> 
<dd>unit to resize the window horizontally (width_inc)</dd> 
<dt><code>%x</code></dt> 
<dd>xine screen number</dd> 
<dt><code>%%</code></dt> 
<dd>litteral ‘<code>%</code>’</dd> </dl> <p>Additionally there can be a positive decimal integer number between the percent sign and the format string to specify the length this value should be truncated to if longer. (For example: <code>%20t</code>)</p> <p>In non-interactive mode, output the list of windows in the current group line by line. The format string can be overwritten by the optional parameter <var>format</var>.</p> </dd>
</dl> <h2>VARIABLES</h2>
<p><code>ratpoison</code> variables can be shown and set with <code>set</code>. The following variables are supported:</p>
<dl> 
<dt><code>resizeunit</code> <var>pixels</var></dt> 
<dd>Set the amount of pixels interactive <code>resize</code> will add/subtract in each step. <p>Default is 5.</p> </dd> 
<dt><code>maxundos</code> <var>number</var></dt> 
<dd>The maximal amount of step <code>ratpoison</code> can undo with the <code>undo</code> command. <p>Default is 20.</p> </dd> 
<dt><code>wingravity</code> {<code>nw</code> | <code>w</code> | <code>sw</code> | <code>n</code> | <code>c</code> | <code>s</code> | <code>ne</code> | <code>e</code> | <code>se</code>}</dt> 
<dd>Set the default gravity new normal windows will get. Possible values are the same as in the <code>gravity</code> command, which changes the gravity of an existing window: cardinal points or numbers 1 to 9. <p>Default is <code>nw</code>.</p> </dd> 
<dt><code>maxsizegravity</code> {<code>nw</code> | <code>w</code> | <code>sw</code> | <code>n</code> | <code>c</code> | <code>s</code> | <code>ne</code> | <code>e</code> | <code>se</code>}</dt> 
<dd>Set the default gravity new self-maximized windows will get. Possible values are the same as in the <code>gravity</code> command, which changes the gravity of an existing window: cardinal points or numbers 1 to 9. <p>Default is <code>c</code>.</p> </dd> 
<dt><code>transgravity</code> {<code>nw</code> | <code>w</code> | <code>sw</code> | <code>n</code> | <code>c</code> | <code>s</code> | <code>ne</code> | <code>e</code> | <code>se</code>}</dt> 
<dd>Set the default gravity new transient windows will get. Possible values are the same as in the <code>gravity</code> command, which changes the gravity of an existing window: cardinal points or numbers 1 to 9. <p>Default is <code>c</code>.</p> </dd> 
<dt><code>bargravity</code> {<code>nw</code> | <code>w</code> | <code>sw</code> | <code>n</code> | <code>c</code> | <code>s</code> | <code>ne</code> | <code>e</code> | <code>se</code>}</dt> 
<dd>Select the location where message and prompt bars appear. <p>Default is <code>ne</code>.</p> </dd> 
<dt><code>font</code> <var>font</var></dt> 
<dd>Make <code>ratpoison</code> use font <var>font</var>.</dd> 
<dt><code>padding</code> <var>left top right bottom</var></dt> 
<dd>Set how much space at the borders of the screen will not be used. <p>Default is <code>0 0 0 0</code>.</p> </dd> 
<dt><code>border</code> <var>pixels</var></dt> 
<dd>Selects how thick the frame around windows is. <p>Default is <code>1</code>.</p> </dd> 
<dt><code>barborder</code> <var>pixels</var></dt> 
<dd>Selects how thick the frame around <code>ratpoison</code>'s prompt or message windows is. <p>Default is <code>1</code>.</p> </dd> 
<dt><code>inputwidth</code> <var>pixels</var></dt> 
<dd>Determine the width of the input window. <p>Default is <code>200</code>.</p> </dd> 
<dt><code>barinpadding</code> {<code>0</code> | <code>1</code>}</dt> 
<dd>If there is padding, determines whether the bar appears at the edge of the screen (<code>1</code>) or at the edge of the window area (<code>0</code>). <p>Default is <code>0</code>.</p> </dd> 
<dt><code>topkmap</code> <var>kmap</var></dt> 
<dd>Make <var>kmap</var> the top keymap <code>ratpoison</code> grabs directly. <p>The default value is <code>top</code>.</p> </dd> 
<dt><code>waitcursor</code> {<code>0</code> | <code>1</code>}</dt> 
<dd>Determine whether to change the rat cursor when waiting for a key (<code>1</code>) or not (<code>0</code>) See <code>readkey</code> and <code>describekey</code>. <p>Default is <code>1</code>.</p> </dd> 
<dt><code>winfmt</code> <var>format</var></dt> 
<dd>Choose the default format for the the <code>windows</code> command. <p>Default is <code>%n%s%t</code>.</p> </dd> 
<dt><code>winname</code> {<code>title</code> | <code>name</code> | <code>class</code>}</dt> 
<dd>Choose what is considered the &quot;name&quot; of the window by <code>ratpoison</code>:  <dl> 
<dt>title</dt> 
<dd>The title of the window.</dd> 
<dt>name</dt> 
<dd>The resource name of the window.</dd> 
<dt>class</dt> 
<dd>The resource class i.e. the name of the application.</dd> </dl> <p>Default is <code>title</code>.</p> </dd> 
<dt><code>fgcolor</code> <var>color</var></dt> 
<dd>The foreground color of the windows <code>ratpoison</code> creates. <p>Default is <code>black</code>.</p> </dd> 
<dt><code>bgcolor</code> <var>color</var></dt> 
<dd>The background color of the windows <code>ratpoison</code> creates. <p>Default is <code>white</code>.</p> </dd> 
<dt><code>fwcolor</code> <var>color</var></dt> 
<dd>The border color of the focused window. <p>Default is <code>black</code>.</p> </dd> 
<dt><code>bwcolor</code> <var>color</var></dt> 
<dd>The border color of unfocused windows. <p>Default is <code>black</code>.</p> </dd> 
<dt><code>barpadding</code> <var>x y</var></dt> 
<dd>Set horizontal padding of <code>ratpoison</code> windows to <var>x</var> and vertical padding to <var>y</var>. <p>Default is <code>4 0</code>.</p> </dd> 
<dt><code>winliststyle</code> {<code>row</code> | <code>column</code>}</dt> 
<dd>Determines whether windows are shown in rows or in columns. <p>Default is column.</p> </dd> 
<dt><code>framesels</code> <var>selectors</var></dt> 
<dd>Override the frame selectors <code>fselect</code> uses. The first character is the selector for the first frame, the second character is the selector for the second frame and so on. <p>Using this variable, one can directly access more than 10 frames.</p> <p>Default is an empty string, which is equivalent to &quot;0123456789&quot;.</p> </dd> 
<dt><code>historysize</code> <var>number</var></dt> 
<dd>Specify maximum number of values kept in input history. <p>Default is <code>20</code>.</p> </dd> 
<dt><code>historycompaction</code> {<code>0</code> | <code>1</code>}</dt> 
<dd>Decide if new input lines added to history delete older equal lines from history. <p>Default is <code>1</code> (on).</p> </dd> 
<dt><code>historyexpansion</code> {<code>0</code> | <code>1</code>}</dt> 
<dd>Decide if history expansion using ! is available. (Can only be activated when compiled with readline's libhistory.)</dd> 
<dt><code>msgwait</code> <var>seconds</var></dt> 
<dd>The duration the message window is shown. If <var>seconds</var> is zero, wait infinitely.</dd> 
<dt><code>framemsgwait</code> <var>seconds</var></dt> 
<dd>The duration the ‘<code>Current frame</code>’ indicator is shown. If <var>seconds</var> is zero, wait until the next interactive command. If <var>seconds</var> is <code>-1</code>, don't show any message.</dd> 
<dt><code>startupmessage</code> <code>0</code> | <code>1</code></dt> 
<dd>Decide whether to show a greeting message at startup.</dd> 
<dt><code>warp</code> <code>0</code> | <code>1</code></dt> 
<dd>Decide if focusing a window moves the rat cursor to the place it had been last time this window was focused, or not. <p>Default is <code>0</code> (off).</p> </dd> 
<dt><code>rudeness</code> <var>number</var></dt> 
<dd>Show or set what kind of windows are allowed to jostle into the foreground. <p><var>number</var> is a bitwise OR of the following values:</p>  <dl> 
<dt>1</dt> 
<dd>Transient windows may raise.</dd> 
<dt>2</dt> 
<dd>Normal windows may raise.</dd> 
<dt>4</dt> 
<dd>New transient windows end up in the foreground.</dd> 
<dt>8</dt> 
<dd>New normal windows end up in the foreground.</dd> </dl> <p>Default is all allowed i.e. 15.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.ratpoisonrc</dt> 
<dd>Configuration file read at startup time, if present.</dd> 
<dt>/etc/ratpoisonrc</dt> 
<dd>Fallback configuration file, if ~/.ratpoisonrc is not found.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>ratpoison</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>AUTHORS</h2>
<p>Upstream author is Shawn Betts &lt;<a href="mailto:sabetts@gmail.com">sabetts@gmail.com</a>&gt;.</p>
<p>See the /usr/share/doc/ratpoison/AUTHORS file for other contributors.</p>
<p>This manual page was written by Bernhard R. Link &lt;<a href="mailto:brlink@debian.org">brlink@debian.org</a>&gt;. The conversion to the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) language (<a href="http://mdocml.bsd.lv">http://mdocml.bsd.lv</a>) was done by Jeremie Courreges-Anglas &lt;<a href="mailto:jca@wxcvbn.org">jca@wxcvbn.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Please report any bug you find to the ratpoison mailing-list, &lt;<a href="mailto:ratpoison-devel@nongnu.org">ratpoison-devel@nongnu.org</a>&gt;.</p>
