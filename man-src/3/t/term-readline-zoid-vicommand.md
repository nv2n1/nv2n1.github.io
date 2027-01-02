---
title: "Term::ReadLine::Zoid::ViCommand(3)"
name: "term-readline-zoid-vicommand"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-readline-zoid-vicommand/"
description: "Term::ReadLine::Zoid::ViCommand – a readline command mode"
---

<p>Term::ReadLine::Zoid::ViCommand – a readline command mode</p> <h2>SYNOPSIS</h2>
<pre><code>This class is used as a mode under Term::ReadLine::Zoid, see there for usage details.</code></pre><h2>DESCRIPTION</h2>
<p>This mode provides a &quot;vi command mode&quot; as specified by the posix spec for the <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) utility. It intends to include at least all key-bindings mentioned by the posix spec for the vi mode in <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1). It also contains some extensions borrowed from <b><a href="/docs/linux/man/1-vim/">vim</a></b>(1) and some private extensions.</p>
<p>This mode has a &quot;kill buffer&quot; that stores the last killed text so it can be yanked again. This buffer has only one value, it isn't a &quot;kill ring&quot;.</p> <h2>KEY MAPPING</h2>
<p>Since ViCommand inherits from MultiLine, which in turn inherits from Term::ReadLine::Zoid, key bindings are also inherited unless explicitly overloaded.</p>
<p>Control-d is ignored in this mode.</p>
<dl> 
<dt>escape</dt> 
<dd>Reset the command mode.</dd> 
<dt>return</dt> 
 
<dt>^J</dt> 
<dd>Return the current edit line to the application for execution.</dd> 
<dt>^Z</dt> 
<dd>Send a SIGSTOP to the process of the application. Might not work when the application ignores those, which is something shells tend to do.</dd> 
<dt>i</dt> 
<dd>Switch back to insert mode.</dd> 
<dt>I</dt> 
<dd>Switch back to insert mode at the begin of the edit line.</dd> 
<dt>a</dt> 
<dd>Enter insert mode after the current cursor position.</dd> 
<dt>A</dt> 
<dd>Enter insert mode at the end of the edit line.</dd> 
<dt>m</dt> 
<dd>Switch to multiline insert mode, see Term::ReadLine::Zoid::MultiLine. (private extension)</dd> 
<dt>M</dt> 
<dd>Switch to multiline insert mode at the end of the edit buffer. (private extension)</dd> 
<dt>R</dt> 
<dd>Enter insert mode with replace toggled on. (vim extension)</dd> 
<dt>#</dt> 
<dd>Makes current edit line a comment that will be listed in the history, but won't be executed. <p>Only works if the 'comment_begin' option is set.</p> </dd> 
<dt>=</dt> 
<dd>Display possible shell word completions, does not modify the edit line.</dd> 
<dt>\</dt> 
<dd>Do pathname completion (using File::Glob) and insert the largest matching part in the edit line.</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>Do pathname completion but inserts <b>all</b> matches.</dd>
</dl>
<dl> 
<dt>[<i>count</i>] @ <i>char</i></dt> 
<dd>Regard the contents of the alias _char as a macro with editing commands. This seems a rather obfuscated feature of the posix spec to me. See also below for the alias command. <p>Note that the <i>count</i> argument is not posix compliant, but it seems silly not to use it.</p> </dd> 
<dt>[<i>count</i>] ~</dt> 
<dd>Reverse case for <i>count</i> characters.</dd> 
<dt>[<i>count</i>] .</dt> 
<dd>Repeat the last non-motion command. If no count is specified the original count of the command is used.</dd> 
<dt>v</dt> 
<dd>Edit the buffer with the editor specified by the &quot;EDITOR&quot; environment variable or the editor option, defaults to 'vi'. <p>This function requires the File::Temp module from cpan, which in turn needs File::Spec and other packages. If these are not available this functions is disabled.</p> </dd> 
<dt>[<i>count</i>] l</dt> 
 
<dt>[<i>count</i>] <i>space</i></dt> 
<dd>Move the cursor to the right.</dd> 
<dt>[<i>count</i>] h</dt> 
<dd>Move the cursor to the left.</dd> 
<dt>[<i>count</i>] w</dt> 
 
<dt>[<i>count</i>] W</dt> 
<dd>Move the cursor to the begin of the next word or bigword. <p>(A bigword exists of non-whitespace chars, while a word exists of alphanumeric chars only.)</p> </dd> 
<dt>[<i>count</i>] e</dt> 
 
<dt>[<i>count</i>] E</dt> 
<dd>Move the cursor to the end of the current word or bigword.</dd> 
<dt>[<i>count</i>] b</dt> 
 
<dt>[<i>count</i>] B</dt> 
<dd>Move the cursor to the begin of the current word or bigword.</dd> 
<dt>^</dt> 
<dd>Move the cursor to the first non-whitespace on the edit line.</dd> 
<dt>$</dt> 
<dd>Move the cursor to the end of the edit line.</dd> 
<dt>0</dt> 
<dd>Move the cursor to the begin of the edit line.</dd> 
<dt>[<i>count</i>] |</dt> 
<dd>Set the cursor to position <i>count</i> (1-based).</dd> 
<dt>[<i>count</i>] f <i>char</i></dt> 
<dd>Set cursor to <i>count</i>'th occurrence of <i>char</i> to the right. The cursor is placed on <i>char</i>.</dd> 
<dt>[<i>count</i>] F <i>char</i></dt> 
<dd>Set cursor to <i>count</i>'th occurrence of <i>char</i> to the left. The cursor is placed on <i>char</i>.</dd> 
<dt>[<i>count</i>] t <i>char</i></dt> 
<dd>Set cursor to <i>count</i>'th occurrence of <i>char</i> to the right. The cursor is placed before <i>char</i>.</dd> 
<dt>[<i>count</i>] T <i>char</i></dt> 
<dd>Set cursor to <i>count</i>'th occurrence of <i>char</i> to the left. The cursor is placed after <i>char</i>.</dd> 
<dt>[<i>count</i>] ;</dt> 
<dd>Repeat the last 'f', 'F', 't', or 'T' command. Count of last command is ignored.</dd> 
<dt>[<i>count</i>] ,</dt> 
<dd>Like ';' but with direction reversed.</dd> 
<dt>[<i>count</i>] c <i>motion</i></dt> 
<dd>Delete characters between the current position and the position after the <i>motion</i>, <i>count</i> applies to <i>motion</i>. After the deletion enter insert mode. <p>The &quot;motion&quot; 'c' deletes the current edit line.</p> </dd> 
<dt>C</dt> 
<dd>Delete from cursor to end of line and enter insert mode.</dd> 
<dt>S</dt> 
<dd>Delete current line and enter insert mode.</dd> 
<dt>[<i>count</i>] r <i>char</i></dt> 
<dd>Replace the character under the cursor (and the <i>count</i> characters next to it) with <i>char</i>.</dd> 
<dt>[<i>count</i>] _</dt> 
<dd>Insert a white space followed by the last (or <i>count</i>'th) bigword from the previous history entry ans enter insert mode. <p>Quotes are not respected by this function.</p> </dd> 
<dt>[<i>count</i>] x</dt> 
<dd>Delete <i>count</i> characters and place them in the save buffer.</dd> 
<dt>[<i>count</i>] X</dt> 
<dd>Delete <i>count</i> characters before the cursor position and place them in the save buffer. <p>('x' is like 'delete', 'X' like backspace)</p> </dd> 
<dt>[<i>count</i>] d <i>motion</i></dt> 
<dd>Delete from the current cursor position to the position resulting from <i>count</i> times <i>motion</i>. The deleted part will be placed in the save buffer. <p>The &quot;motion&quot; 'd' deletes the current line.</p> </dd> 
<dt>D</dt> 
<dd>Delete from the cursor position until the end of the line and put the deleted part in the save buffer.</dd> 
<dt>[<i>count</i>] y <i>motion</i></dt> 
<dd>Yank (copy) characters from the current cursor position to the position resulting from <i>count</i> times <i>motion</i> to the save buffer. <p>the &quot;motion&quot; 'y' yanks the current line.</p> </dd> 
<dt>Y</dt> 
<dd>Like y but from cursor till end of line.</dd> 
<dt>[<i>count</i>] p</dt> 
<dd>Insert <i>count</i> copies of the the save buffer after the cursor.</dd> 
<dt>[<i>count</i>] P</dt> 
<dd>Insert <i>count</i> copies of the the save buffer before the cursor.</dd> 
<dt>u</dt> 
<dd>Undo the last command that changed the edit line.</dd> 
<dt>U</dt> 
<dd>Undo all changes. <p>TODO all changes since when ? since entering the command mode ?</p> </dd> 
<dt>[<i>count</i>] k</dt> 
 
<dt>[<i>count</i>] -</dt> 
<dd>Go <i>count</i> lines backward in history.</dd> 
<dt>[<i>count</i>] j</dt> 
 
<dt>[<i>count</i>] +</dt> 
<dd>Go <i>count</i> lines forward in history.</dd> 
<dt>[<i>number</i>] G</dt> 
<dd>Go to history entry number <i>number</i>, or to the first history entry.</dd> 
<dt>n</dt> 
<dd>Repeat the last history search by either the '/' or '?' minibuffers or the incremental search mode.</dd> 
<dt>N</dt> 
<dd>Repeat the last history search in the oposite direction.</dd> 
<dt>:</dt> 
<dd>Opens a command mini buffer. This is a very minimalistic execution environment that can for instance be used to modify options if the application doesn't provide a method to do so. Also it is used for quick hacks ;) <p>The execution of this buffer happens entirely without returning to the application.</p> <p>(This is a vim extension)</p> </dd> 
<dt>/</dt> 
<dd>Opens a mini buffer where you can type a pattern to search backward through the history. <p>The search patterns are not globs (as posix would have them), but are evaluated as perl regexes.</p> <p>An empty pattern repeats the previous search.</p> </dd> 
<dt>?</dt> 
<dd>Like '/' but searches in the forward direction.</dd> 
<dt>^A</dt> 
<dd>If cursor is on a number, increment it. (This is a vim extension) <p>FIXME bit buggy</p> </dd> 
<dt>^X</dt> 
<dd>If cursor is on a number, decrement it. (This is a vim extension) <p>FIXME bit buggy</p> </dd>
</dl> <h2>COMMANDS</h2>
<p>These can be used from the &quot;:&quot; mini buffer. Some commands are borrowed from vim, but no guarantee what so ever.</p>
<dl> 
<dt><b>quit</b></dt> 
<dd>Return undef to the application (like '^D' in insert mode).</dd> 
<dt><b>set</b> [<i>+o</i>|<i>-o</i>] [<i>option</i>=<i>value</i>]</dt> 
<dd>Set a key-value pair in the options hash When the arg '+o' is given (or the option is preceded by 'no') the option is deleted. <p>Can be used to change the ReadLine behaviour independent from the application.</p> </dd> 
<dt><b>ascii</b></dt> 
<dd>Output ascii values for the char in the edit line on the cursor position.</dd> 
<dt><b>testchr</b></dt> 
<dd>Wait for a character input and output ascii values for it.</dd> 
<dt><b>bindchr</b> <i>chr</i>=<i>keyname</i></dt> 
<dd>Map a char (or char sequence) to a key name.</dd> 
<dt><b>bindkey</b> <i>chr</i>=sub { <i>code</i> }</dt> 
<dd>Map a char (or char sequence) to a key name.</dd> 
<dt><b>!</b>, <b>shell</b> <i>shellcode</i></dt> 
<dd>Eval a system command. The '%' character in this string will be replace with the name of a tmp file containing the edit buffer. After execution this tmp file will be read back into the edit buffer. Of course you can use an backslash to escape a literal '%'. <p>Note that this tmp file feature only works if you have File::Temp installed.</p> </dd> 
<dt><b>eval</b> <i>perlcode</i></dt> 
<dd>Eval some perlcode for the most evil instant hacks. The ReadLine object can be called as $self.</dd> 
<dt><b>alias</b> <i>char</i>=<i>macro</i></dt> 
<dd>Define a macro in an alias with a one character name. These can be executed with the '@' command. Non alphanumeric keys like &quot;\n&quot; and &quot;\e&quot; can be inserted with the standard perl escape sequences. You need to use &quot;\\&quot; for a literal '\'.</dd>
</dl> <h2>ATTRIBS</h2>
<p>These can be accessed through the &quot;Attribs&quot; method (defined by the parent class).</p>
<dl> 
<dt>aliases</dt> 
<dd>This option is refers to a hash with aliases, used for the key binding for '@'. Note that all aliases have a one character name prefixed with a &quot;_&quot;, this is due to historic implementations where the same hash is used for system aliases. We <b>don't</b> support aliases for the shell command, to have that you should define your own shell subroutine (see below).</dd> 
<dt>editor</dt> 
<dd>Editor command used for the 'v' binding. The string is run by the shell command. This option defaults to the EDITOR environment variable or to &quot;vi %&quot;.</dd> 
<dt>shell</dt> 
<dd>The value can be set to a CODE ref to handle the shell command from the mini-buffer and the 'v' key binding. It should return the exit status of the command (like the perlfunc &quot;system()&quot;).</dd>
</dl> <h2>AUTHOR</h2>
<p>Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;</p>
<p>Copyright (c) 2004 Jaap G Karssenberg. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Term::ReadLine::Zoid</p>
