---
title: "pospell(1)"
name: "pospell"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pospell/"
description: "pospell – Run a program on the translation strings of a .po-file"
---

<p>pospell – Run a program on the translation strings of a .po-file</p>
 <h2>SYNOPSIS</h2>
<pre><code>pospell [-l language ] [-fsv] -n pofile -p program [-- [ arguments... ]]</code></pre><h2>DESCRIPTION</h2>
<p><b>pospell</b> copies the translations from the <i>pofile</i> to a temporary file (called the <i>spellfile</i>) and then calls <i>program</i> with its <i>arguments</i>. <i>program</i> is supposed to somehow change the <i>spellfile</i>. It is typically a spell checker. Afterwards the possibly changed translations in <i>spellfile</i> is copied back into the <i>pofile</i>.</p>

<p>If <i>pofile</i> is specified as <i>-</i> then <b>pospell</b> will act as a filter, i.e. standard input and standard output will be used.</p>

<p><b>%f</b> in the <i>arguments</i> will be expanded to the name of the <i>spellfile</i>, or <b>-</b> if the -f option is used. Use <b>%%</b> for a real % character.</p>
<p>All comment lines in the <i>pofile</i> are replaced with lines with &quot;#&quot; as the only character in the <i>spellfile</i>. The msgid strings with original text in the <i>pofile</i> are replaced with lines with &quot;&gt;&quot; and &quot;]&quot; as the only characters in the <i>spellfile</i>. The msgstr strings with file headers (i.e. strings without corresponding msgid strings) are replaced with lines with &quot;)&quot; and &quot;]&quot; as the only characters in the <i>spellfile</i>. Don't change or remove these lines from the <i>spellfile</i> - they are used when the <i>spellfile</i> and the <i>pofile</i> are merged together after running the <i>program</i>.</p>
<p>The normal msgstr strings are copied to the <i>spellfile</i> with some changes: 1) The word msgstr and everything else before the string is replaced by a &quot;+&quot; character. 2) Strings with C escape sequences followed by a letter like &quot;one\ttwo&quot; are split to parts like &quot;one\t&quot; &quot;two&quot;. 3) Leading whitespace in continuation lines is removed. The changes of kind 1) and 2) are undone when the <i>spellfile</i> is copied back into the <i>pofile</i>, but removed whitespace will not be restored.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-f</dt> 
<dd>The called program is a filter so don't make a temporary file, but pipe the <i>spellfile</i> to its standard input and read it back from its standard output.</dd> 
<dt>-l language</dt> 
<dd>Only translations with the indicated language code are copied to the <i>spellfile</i>.</dd> 
<dt>-s</dt> 
<dd>Quit with an error message if unrecognized items are found in the <i>pofile</i> or <i>spellfile</i>.  </dd> 
<dt>-v</dt> 
<dd>Print the version and exit.  </dd>
</dl> <h2>FILES</h2>
<p><b>pospell</b> uses one or two temporary files with names given by the <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3) or the <b><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></b>(3) function.</p>
 <h2>BUGS</h2>
<p>If some system call gives an unexpected error <b>pospell</b> will stop immediately with an error message leaving its temporary files.</p>
 <h2>AUTHOR</h2>
<p>Byrial Jensen &lt;byrial@image.dk&gt;</p>
 <h2>SEE ALSO</h2>
<p>The GNU gettext utilities.</p>
<p><b>newsbody</b>(1).</p>
