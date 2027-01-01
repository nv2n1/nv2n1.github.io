---
title: "dmenu_run(1)"
name: "dmenu_run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmenu_run/"
description: "dmenu – dynamic menu"
---

<p>dmenu – dynamic menu</p> <h2>SYNOPSIS</h2>
<p>dmenu [-bfiv] [-l lines] [-m monitor] [-p prompt] [-fn font] [-nb color] [-nf color] [-sb color] [-sf color] [-w windowid]</p><p>dmenu_run ...</p><h2>DESCRIPTION</h2>
<p><b>dmenu</b> is a dynamic menu for X, which reads a list of newline-separated items from stdin. When the user selects an item and presses Return, their choice is printed to stdout and dmenu terminates. Entering text will narrow the items to those matching the tokens in the input.</p>
<p><b>dmenu_run</b> is a script used by <i>dwm</i>(1) which lists programs in the user's $PATH and runs the result in their $SHELL.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>dmenu appears at the bottom of the screen.</dd> 
<dt><b>-f</b></dt> 
<dd>dmenu grabs the keyboard before reading stdin if not reading from a tty. This is faster, but will lock up X until stdin reaches end-of-file.</dd> 
<dt><b>-i</b></dt> 
<dd>dmenu matches menu items case insensitively.</dd> 
<dt><b>-l</b><i> lines</i></dt> 
<dd>dmenu lists items vertically, with the given number of lines.</dd> 
<dt><b>-m</b><i> monitor</i></dt> 
<dd>dmenu is displayed on the monitor number supplied. Monitor numbers are starting from 0.</dd> 
<dt><b>-p</b><i> prompt</i></dt> 
<dd>defines the prompt to be displayed to the left of the input field.</dd> 
<dt><b>-fn</b><i> font</i></dt> 
<dd>defines the font or font set used.</dd> 
<dt><b>-nb</b><i> color</i></dt> 
<dd>defines the normal background color. <i>#RGB</i>, <i>#RRGGBB</i>, and X color names are supported.</dd> 
<dt><b>-nf</b><i> color</i></dt> 
<dd>defines the normal foreground color.</dd> 
<dt><b>-sb</b><i> color</i></dt> 
<dd>defines the selected background color.</dd> 
<dt><b>-sf</b><i> color</i></dt> 
<dd>defines the selected foreground color.</dd> 
<dt><b>-v</b></dt> 
<dd>prints version information to stdout, then exits.</dd> 
<dt><b>-w</b><i> windowid</i></dt> 
<dd>embed into windowid.</dd>
</dl> <h2>USAGE</h2>
<p>dmenu is completely controlled by the keyboard. Items are selected using the arrow keys, page up, page down, home, and end.</p>
<dl> 
<dt><b>Tab</b></dt> 
<dd>Copy the selected item to the input field.</dd> 
<dt><b>Return</b></dt> 
<dd>Confirm selection. Prints the selected item to stdout and exits, returning success.</dd> 
<dt><b>Ctrl-Return</b></dt> 
<dd>Confirm selection. Prints the selected item to stdout and continues.</dd> 
<dt><b>Shift-Return</b></dt> 
<dd>Confirm input. Prints the input text to stdout and exits, returning success.</dd> 
<dt><b>Escape</b></dt> 
<dd>Exit without selecting an item, returning failure.</dd> 
<dt><b>Ctrl-Left</b></dt> 
<dd>Move cursor to the start of the current word</dd> 
<dt><b>Ctrl-Right</b></dt> 
<dd>Move cursor to the end of the current word</dd> 
<dt><b>C-a</b></dt> 
<dd>Home</dd> 
<dt><b>C-b</b></dt> 
<dd>Left</dd> 
<dt><b>C-c</b></dt> 
<dd>Escape</dd> 
<dt><b>C-d</b></dt> 
<dd>Delete</dd> 
<dt><b>C-e</b></dt> 
<dd>End</dd> 
<dt><b>C-f</b></dt> 
<dd>Right</dd> 
<dt><b>C-g</b></dt> 
<dd>Escape</dd> 
<dt><b>C-h</b></dt> 
<dd>Backspace</dd> 
<dt><b>C-i</b></dt> 
<dd>Tab</dd> 
<dt><b>C-j</b></dt> 
<dd>Return</dd> 
<dt><b>C-J</b></dt> 
<dd>Shift-Return</dd> 
<dt><b>C-k</b></dt> 
<dd>Delete line right</dd> 
<dt><b>C-m</b></dt> 
<dd>Return</dd> 
<dt><b>C-M</b></dt> 
<dd>Shift-Return</dd> 
<dt><b>C-n</b></dt> 
<dd>Down</dd> 
<dt><b>C-p</b></dt> 
<dd>Up</dd> 
<dt><b>C-u</b></dt> 
<dd>Delete line left</dd> 
<dt><b>C-w</b></dt> 
<dd>Delete word left</dd> 
<dt><b>C-y</b></dt> 
<dd>Paste from primary X selection</dd> 
<dt><b>C-Y</b></dt> 
<dd>Paste from X clipboard</dd> 
<dt><b>M-b</b></dt> 
<dd>Move cursor to the start of the current word</dd> 
<dt><b>M-f</b></dt> 
<dd>Move cursor to the end of the current word</dd> 
<dt><b>M-g</b></dt> 
<dd>Home</dd> 
<dt><b>M-G</b></dt> 
<dd>End</dd> 
<dt><b>M-h</b></dt> 
<dd>Up</dd> 
<dt><b>M-j</b></dt> 
<dd>Page down</dd> 
<dt><b>M-k</b></dt> 
<dd>Page up</dd> 
<dt><b>M-l</b></dt> 
<dd>Down</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>dwm</i>(1), <i><a href="/docs/linux/man/1-stest/">stest</a></i>(1)</p>
