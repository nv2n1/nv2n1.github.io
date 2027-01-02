---
title: "Fvwm2ConsoleC.pl(1)"
name: "fvwm2consolec-pl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm2consolec-pl/"
description: "FvwmConsoleC.pl – Command editor for fvwm command input interface"
---

<p>FvwmConsoleC.pl – Command editor for fvwm command input interface</p> <h2>SYNOPSIS</h2>
<pre><code>FvwmConsole -e /usr/X11/lib/fvwm/FvwmConsoleC.pl</code></pre><h2>COPYRIGHT</h2>
<p>Copyright 1996, Toshi Isogai. No guarantees or warranties are provided. Use this program at your own risk. Permission to use this program for any purpose is given, as long as the copyright is kept intact.</p>

 <h2>DESCRIPTION</h2>
<p>FvwmConsoleC.pl offers editing capabilities while the user is entering the line. By default, the line editing commands are similar to those of emacs. It also offers <b>substitution</b> , which replaces a pattern to a string before it sends the command.</p>
 <h2>FUNCTIONS</h2>
<p>Functions are bound to a key or key combination to be invoked. The followings are functions available and their default key bindings.</p> <dl> 
<dt><b>bind</b></dt> 
<dd><i>Meta-k, Ctrl-x Ctrl-b</i> <br/> List up key bindings and substitutions.</dd> 
<dt><b>boh</b></dt> 
<dd>Move to the beginning of history.</dd> 
<dt><b>boh_ign_mode</b> <i>Esc-&lt;</i></dt> 
<dd>Move to the beginning of history. If it is in search mode, continue.</dd> 
<dt><b>bol</b></dt> 
<dd><i>Home, Ctrl-a</i> <br/> Move cursor to the beginning of the line.</dd> 
<dt><b>bs[(n)]</b> <i>BackSpace, Ctrl-h</i></dt> 
<dd>Backspace n times. default of n is 1.</dd> 
<dt><b>cancel</b></dt> 
<dd><i>Ctrl-x Ctrl-k</i> <br/> Cancel the current input.</dd> 
<dt><b>del_back_line</b></dt> 
<dd>Delete the line from the beginning to the cursor.</dd> 
<dt><b>del_back_word</b> <i>Ctrl-w</i></dt> 
<dd>Delete the word from the beginning to the cursor.</dd> 
<dt><b>del_char [(n)]</b> <i>Delete, Ctrl-d</i></dt> 
<dd>Delete n characters from the cursor to the right. Default of n is 1.</dd> 
<dt><b>del_forw_line</b> <i>Ctrl-k</i></dt> 
<dd>Delete the line from the cursor to the end.</dd> 
<dt><b>del_forw_word</b> <i>Meta-d</i></dt> 
<dd>Delete the word from the cursor to the end.</dd> 
<dt><b>del_line</b> <i>Ctrl-u</i></dt> 
<dd>Delete the entire line.</dd> 
<dt><b>enter</b></dt> 
<dd><i>Enter, Ctrl-j, Ctrl-m</i> <br/> Perform substitution if applicable and send the line to fvwm.</dd> 
<dt><b>enter_wo_subst</b> <i>Meta-Enter</i></dt> 
<dd>Send the line to fvwm without any substitution.</dd> 
<dt><b>eoh</b></dt> 
<dd>Move to the end of history.</dd> 
<dt><b>eoh_ign_mode</b> <i>Esc-&gt;</i></dt> 
<dd>Move to the end of history. If it is in search mode, continue.</dd> 
<dt><b>eol</b></dt> 
<dd><i>End, Ctrl-e</i> <br/> Move the cursor to the end of line.</dd> 
<dt><b>ins_char (str)</b></dt> 
<dd>Insert string at the cursor.</dd> 
<dt><b>ins_last_word</b> <i>Esc-.</i></dt> 
<dd>Insert the last argument of the previous command at the cursor.</dd> 
<dt><b>ins_nth_word</b> <i>Meta-[1..9]</i></dt> 
<dd>Insert the n-th argument of the previous command at the cursor.</dd> 
<dt><b>list_func</b> <i>Meta-l</i></dt> 
<dd>List up available editing functions.</dd> 
<dt><b>next_char</b> <i>Right, Ctrl-f</i></dt> 
<dd>Move the cursor to the next character.</dd> 
<dt><b>next_line</b> <i>Down, Ctrl-n</i></dt> 
<dd>Move to the next line in history.</dd> 
<dt><b>next_word</b> <i>Meta-f</i></dt> 
<dd>Move the cursor to the next word.</dd> 
<dt><b>prefix</b></dt> 
<dd>Wait for the next character typed in for multi-key binding.</dd> 
<dt><b>prev_char</b> <i>Left, Ctrl-b</i></dt> 
<dd>Move the cursor to the previous character.</dd> 
<dt><b>prev_line</b> <i>Up, Ctrl-p</i></dt> 
<dd>Move to the previous line in history.</dd> 
<dt><b>prev_word</b> <i>Meta-b</i></dt> 
<dd>Move the cursor to the previous word.</dd> 
<dt><b>quote</b></dt> 
<dd><i>Ctrl-q</i> <br/> Insert the next character typed into the buffer literally.</dd> 
<dt><b>search</b></dt> 
<dd><i>Ctrl-s</i> <br/> Search pattern in history.</dd> 
<dt><b>search_rev</b> <i>Ctrl-r</i></dt> 
<dd>Search pattern in history in reverse order.</dd> 
<dt><b>subst</b></dt> 
<dd><i>Meta-s</i> <br/> Substitute all patterns to strings and reprint the line. The substitutions are not nested and performed in the order that they are defined.</dd>
</dl>  <h2>CONFIGURATION</h2>
<p>The key binding can be overridden or defined in fvwm module configuration.</p>

<p>*FvwmConsole: Key \ck prev_line</p>
<p>Non-space character sequence need not be quoted. In order to undefine, omit the last argument.</p>

<p>*FvwmConsole: Key \ck</p>
<p>Note that non-meta character is case sensitive. \c means control key, \e means escape, and \m is alt key. <br/> It also accepts Subst configuration. Users often input long fvwm command repeatedly. Subst will replace particular input sequence to user defined string. Example:</p>

<p>*FvwmConsole: Subst '^bigx' 'Exec xterm -g 120x60+0+0 -fn 10x20 -fg black -bg lemonchiffon'</p>
<p>Typing 'bigx&lt;return&gt;' in FvwmConsole will launch xterm. '^' denotes the beginning of line in <b>regular expression.</b> 'pl' in the middle of the command will not be replaced. Although the format looks different, it takes Perl regular expression. It just uses single or double quote as the delimiter. Single or double quotes have no difference, although they have to match, and cannot include itself in the string.</p>

<p>*FvwmConsole: Subst '^g\s*(\d+)' 'Desk 0 0\nGotoPage 0 $1\nFocus'</p>
<p>Entering 'g4' or 'g 4' will jump to desk 0 page 0 4 and focus.</p>
 <h2>INVOCATION</h2>
<p>FvwmConsoleC.pl should be invoked by FvwmConsole.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fvwmconsole/">FvwmConsole</a>(1x), <a href="/docs/linux/man/1-perlre/">perlre</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Toshi Isogai</p>
