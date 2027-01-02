---
title: "hangman(6)"
name: "hangman"
section: "6"
letter: "h"
url: "/docs/linux/man/6-hangman/"
description: "hangman – computer version of the game hangman"
---

<p><code>hangman</code> – computer version of the game hangman</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>hangman</code></td> <td>[<code>-d</code> <var>wordlist</var>] [<code>-m</code> <var>minlen</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>In <code>hangman</code>, the computer picks a word from the on-line word list and you must try to guess it. The computer keeps track of which letters have been guessed and how many wrong guesses you have made on the screen in a graphic fashion.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-d</code></dt> 
<dd>Use the specified <var>wordlist</var> instead of the default one named below.</dd> 
<dt><code>-m</code></dt> 
<dd>Set the minimum word length to use. The default is 6 letters.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/share/dict/words</dt> 
<dd>On-line word list</dd>
</dl> <h2>AUTHORS</h2>
<p>Ken Arnold</p>
