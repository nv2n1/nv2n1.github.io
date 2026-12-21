---
title: "editrc(5)"
name: "editrc"
section: "5"
letter: "e"
url: "/docs/linux/man/5-editrc/"
description: "editrc – configuration file for editline library"
---

<p><code>editrc</code> – configuration file for editline library</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>editrc</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>editrc</code> file defines various settings to be used by the <a href="/docs/linux/man/3-editline/">editline</a>(3edit) library.</p>
<p>The format of each line is:</p>

<p>[<var>prog</var><code>:</code>]<var>command</var> [<var>arg ...</var>]</p>
<p><var>command</var> is one of the <a href="/docs/linux/man/3-editline/">editline</a>(3edit) builtin commands. Refer to BUILTIN COMMANDS for more information.</p>
<p><var>prog</var> is the program name string that a program defines when it calls <a href="/docs/linux/man/3-el_init/">el_init</a>(3) to set up <a href="/docs/linux/man/3-editline/">editline</a>(3edit), which is usually <var>argv</var><code>[0]</code>. <var>command</var> will be executed for any program which matches <var>prog</var>.</p>
<p><var>prog</var> may also be a <a href="/docs/linux/man/3-regex/">regex</a>(3) style regular expression, in which case <var>command</var> will be executed for any program that matches the regular expression.</p>
<p>If <var>prog</var> is absent, <var>command</var> is executed for all programs.</p> <h2>BUILTIN COMMANDS</h2>
<p>The <code>editline</code> library has some builtin commands, which affect the way that the line editing and history functions operate. These are based on similar named builtins present in the <a href="/docs/linux/man/1-tcsh/">tcsh</a>(1) shell.</p>
<p>The following builtin commands are available:</p>
<dl> 
<dt><code>bind</code> [<code>-aeklrsv</code>] [<var>key</var> [<var>command</var>]]</dt> 
<dd>Without options and arguments, list all bound keys and macros, and the editor command or input string to which each one is bound. If only <var>key</var> is supplied, show the binding for that key or macro. If <var>key command</var> is supplied, bind the editor <var>command</var> to that key or macro. <p>The options are as follows:</p> <dl> 
<dt><code>-a</code></dt> 
<dd>List or change key bindings in the <a href="/docs/linux/man/1-vi/">vi</a>(1) mode alternate (command mode) key map.</dd> 
<dt><code>-e</code></dt> 
<dd>Bind all keys to the standard GNU Emacs-like bindings.</dd> 
<dt><code>-k</code></dt> 
<dd><var>key</var> is interpreted as a symbolic arrow key name, which may be one of <code>up</code>, <code>down</code>, <code>left</code> or <code>right</code>.</dd> 
<dt><code>-l</code></dt> 
<dd>List all editor commands and a short description of each.</dd> 
<dt><code>-r</code></dt> 
<dd>Remove the binding of the key or macro <var>key</var>.</dd> 
<dt><code>-s</code></dt> 
<dd>Define a keyboard macro rather than a key binding or command macro: <var>command</var> is taken as a literal string and appended to the input queue whenever <var>key</var> is typed. Bound keys and macros in <var>command</var> are themselves reinterpreted, and this continues for ten levels of interpretation.</dd> 
<dt><code>-v</code></dt> 
<dd>Bind all keys to the standard <a href="/docs/linux/man/1-vi/">vi</a>(1)-like bindings.</dd> </dl> <p>The editline(7edit) manual documents all editor commands and contains more information about macros and the input queue.</p> <p><var>key</var> and <var>command</var> can contain control characters of the form ‘<code>^</code><var>character</var>’ (e.g. ‘<code>^A</code>’), and the following backslashed escape sequences:</p>  <dl> 
<dt><code>\a</code></dt> 
<dd>Bell</dd> 
<dt><code>\b</code></dt> 
<dd>Backspace</dd> 
<dt><code>\e</code></dt> 
<dd>Escape</dd> 
<dt><code>\f</code></dt> 
<dd>Formfeed</dd> 
<dt><code>\n</code></dt> 
<dd>Newline</dd> 
<dt><code>\r</code></dt> 
<dd>Carriage return</dd> 
<dt><code>\t</code></dt> 
<dd>Horizontal tab</dd> 
<dt><code>\v</code></dt> 
<dd>Vertical tab</dd> 
<dt><code>\</code><var>nnn</var></dt> 
<dd> The ASCII character corresponding to the octal number <var>nnn</var>.</dd> </dl> <p>‘<code>\</code>’ nullifies the special meaning of the following character, if it has any, notably ‘<code>\</code>’ and ‘<code>^</code>’.</p> </dd> 
<dt><code>echotc</code> [<code>-sv</code>] <var>arg</var> <var>...</var></dt> 
<dd>Exercise terminal capabilities given in <var>arg</var>. If <var>arg</var> is ‘<code>baud</code>’, ‘<code>cols</code>’, ‘<code>lines</code>’, ‘<code>rows</code>’, ‘<code>meta</code>’, or ‘<code>tabs</code>’, the value of that capability is printed, with “yes” or “no” indicating that the terminal does or does not have that capability. <p><code>-s</code> returns an empty string for non-existent capabilities, rather than causing an error. <code>-v</code> causes messages to be verbose.</p> </dd> 
<dt><code>edit</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>Enable or disable the <code>editline</code> functionality in a program.</dd> 
<dt><code>history</code> <code>list</code> | <code>size</code> <var>n</var> | <code>unique</code> <var>n</var></dt> 
<dd>The ‘<code>list</code>’ command lists all entries in the history. The ‘<code>size</code>’ command sets the history size to <var>n</var> entries. The ‘<code>unique</code>’ command controls if history should keep duplicate entries. If <var>n</var> is non zero, only keep unique history entries. If <var>n</var> is zero, then keep all entries (the default).</dd> 
<dt><code>settc</code> <var>cap</var> <var>val</var></dt> 
<dd>Set the terminal capability <var>cap</var> to <var>val</var>, as defined in <a href="/docs/linux/man/5-termcap/">termcap</a>(5). No sanity checking is done.</dd> 
<dt><code>setty</code> [<code>-a</code>] [<code>-d</code>] [<code>-q</code>] [<code>-x</code>] [<code>+</code><var>mode</var>] [<code>-</code><var>mode</var>] [<var>mode</var>] [<var>char</var><code>=</code><var>c</var>]</dt> 
<dd>Control which tty modes that <code>editrc</code> won't allow the user to change. <code>-d</code>, <code>-q</code> or <code>-x</code> tells <code>setty</code> to act on the ‘edit’, ‘quote’ or ‘execute’ set of tty modes respectively; defaulting to <code>-x</code>. <p>Without other arguments, <code>setty</code> lists the modes in the chosen set which are fixed on (<code>+</code><var>mode</var>) or off (<code>-</code><var>mode</var>). <code>-a</code> lists all tty modes in the chosen set regardless of the setting. With <code>+</code><var>mode</var>, <code>-</code><var>mode</var> or <var>mode</var>, fixes <var>mode</var> on or off or removes control of <var>mode</var> in the chosen set.</p> <p><code>Setty</code> can also be used to set tty characters to particular values using <var>char</var><code>=</code><var>value</var>. If <var>value</var> is empty then the character is set to <code>_POSIX_VDISABLE</code>.</p> </dd> 
<dt><code>telltc</code></dt> 
<dd>List the values of all the terminal capabilities (see <a href="/docs/linux/man/5-termcap/">termcap</a>(5)).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>EDITRC</code></dt> 
<dd>Names the default configuration file for the <a href="/docs/linux/man/3-editline/">editline</a>(3edit) library.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.editrc</dt> 
<dd>Last resort user configuration file for the <a href="/docs/linux/man/3-editline/">editline</a>(3edit) library if no other file is specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-editline/">editline</a>(3edit), <a href="/docs/linux/man/3-regex/">regex</a>(3), <a href="/docs/linux/man/5-termcap/">termcap</a>(5), editline(7edit)</p> <h2>AUTHORS</h2>
<p>The <code>editline</code> library was written by Christos Zoulas, and this manual was written by Luke Mewburn, with some sections inspired by <a href="/docs/linux/man/1-tcsh/">tcsh</a>(1).</p>
