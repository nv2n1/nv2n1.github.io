---
title: "Term::ReadLine::Zoid::Base(3)"
name: "term-readline-zoid-base"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-readline-zoid-base/"
description: "Term::ReadLine::Zoid::Base – atomic routines"
---

<p>Term::ReadLine::Zoid::Base – atomic routines</p> <h2>DESCRIPTION</h2>
<p>This module contains some atomic operations used by all Term::ReadLine::Zoid objects. It is intended as a base class.</p>
<p>At the very least, to child class needs to define a &quot;default()&quot; function to handle key bindings and a &quot;draw()&quot; function which in turn calls &quot;print()&quot;. Also the attributes &quot;IN&quot; and &quot;OUT&quot; should contain valid filehandles.</p> <h2>METHODS</h2> <h3>ANSI stuff</h3>
<dl> 
<dt>&quot;cursor_at($x, $y)&quot;</dt> 
<dd>Positions the cursor on screen, dimensions are 1-based.</dd> 
<dt>&quot;clear_screen()&quot;</dt> 
<dd>Clear screen.</dd> 
<dt>&quot;title($string)&quot;</dt> 
<dd>Set terminal title to $string. When using for example <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) this is the window name.</dd> 
<dt>&quot;print_length($string)&quot;</dt> 
<dd>Returns the printable length of $string, not counting (some) ansi sequences.</dd>
</dl> <h3>Private api</h3>
<p>Methods for use in overload classes. <i>Avoid using these methods from the application.</i></p>
<dl> 
<dt>&quot;bell()&quot;</dt> 
<dd>Notify the user of an error or limit.</dd> 
<dt>&quot;loop()&quot;</dt> 
<dd>Low level function used by readline. Calls &quot;draw()&quot; and &quot;do_key()&quot;.</dd> 
<dt>&quot;beat()&quot;</dt> 
<dd>Method called by intervals while waiting for input, to be overloaded.</dd> 
<dt>&quot;read_key()&quot;</dt> 
<dd>Returns one key read from input (this is the named key, not the char when mapped).</dd> 
<dt>&quot;do_key($key)&quot;</dt> 
<dd>Execute a key, calls subroutine for a key binding or the default binding. If $key is undefined &quot;read_key()&quot; is called first.</dd> 
<dt>&quot;press($string)&quot;</dt> 
<dd>Do chars in $string like they were typed on the keyboard. Used for testing puposes and to make macros possible. <p>If you give more then one argument, these are considered individual characters, use this to press named keys.</p> </dd> 
<dt>&quot;unread_key($string)&quot;</dt> 
<dd>Unshifts characters on the read buffer, arguments the same as &quot;press()&quot;.</dd> 
<dt>&quot;key_name($chr)&quot;</dt> 
<dd>Returns a name for a character or character sequence.</dd> 
<dt>&quot;key_binding($key, $mode)&quot;</dt> 
<dd>Returns the keybinding for $key in $mode, mode defaults to the current one.</dd> 
<dt>&quot;bindchr($chr, $key)&quot;</dt> 
<dd>Bind a key name to a character, or a character sequence. All bindings of this kind are global (you're using only one keyboard, right ?).</dd> 
<dt>&quot;recalc_chr_map()&quot;</dt> 
<dd>Recalculates the chr map, you need to call this after deleting from %chr_names.</dd> 
<dt>&quot;print($lines, $pos)&quot;</dt> 
<dd>Low level function used by draw. Both arguments need to be array references.</dd>
</dl> <h2>BUGS</h2>
<p>Undefined behaviour when the buffer has more lines then the terminal.</p>
<p>Please mail the author if you find any other bugs.</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;</p>
<p>Copyright (c) 2004 Jaap G Karssenberg. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Term::ReadLine::Zoid</p>
