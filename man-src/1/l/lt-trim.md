---
title: "lt-trim(1)"
name: "lt-trim"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lt-trim/"
description: "lt-trim – compiled dictionary trimmer for Apertium"
---

<p><code>lt-trim</code> – compiled dictionary trimmer for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lt-trim</code></td> <td><var>analyser_binary</var> <var>bidix_binary</var> <var>trimmed_analyser_binary</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lt-trim</code> is the application responsible for trimming compiled dictionaries. The analyses (right-side when compiling lr) of analyser_binary are trimmed to the input side of bidix_binary (left-side when compiling lr, right-side when compiling rl), such that only analyses which would pass through ‘lt-proc(1) <code>-b</code> <code>bidix_binary</code>’ are kept.</p>
<p>Both compound tags (“&lt;compound-only-L&gt;”, “&lt;compound-R&gt;”) and join elements (“&lt;j/&gt;” in XML, “+” in the stream) and the group element (“&lt;g/&gt;” in XML, “#” in the stream) should be handled correctly, even combinations of + followed by # in monodix are handled.</p>
<p>Some minor caveats: If you have the capitalised lemma “Foo” in the monodix, but “foo” in the bidix, an analysis “^Foo&lt;tag&gt;$” would pass through bidix when doing lt-proc(1) <code>-b</code>, but will not make it through trimming. Make sure your lemmas have the same capitalisation in the different dictionaries. Also, you should not have literal ‘<code>+</code>’ or ‘<code>#</code>’ in your lemmas. Since lt-comp(1) doesn't escape these, <code>lt-trim</code> cannot know that they are different from “&lt;j/&gt;” or “&lt;g/&gt;”, and you may get @-marked output this way. You can analyse ‘<code>+</code>’ or ‘<code>#</code>’ by having the literal symbol in the “&lt;l&gt;” part and some other string (e.g., “plus”) in the “&lt;r&gt;”.</p>
<p>You should not trim a generator unless you have a <i>very</i> simple translator pipeline, since the output of bidix seldom goes unchanged through transfer.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-s</code>, <code>--match-section</code></dt> 
<dd>A section with this name (id@type) in the analyser will only be trimmed against a section with the same id in the bidix. (The default is to trim all sections of the analyser against all sections of the bidix.) Using this option can some times speed up trimming considerably. For example, if you have some complicated regular expressions, try putting them in a <p> <br/> &lt;section id=&quot;regex&quot; type=&quot;standard&quot;&gt;</p> <p>in both .dix files and passing “regex@standard” to <i>--match-section</i>.</p> <p>This argument may be used multiple times to specify multiple sections that must match by name.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><var>analyser_binary</var></dt> 
<dd>The untrimmed analyser dictionary (a finite state transducer).</dd> 
<dt><var>bidix_binary</var></dt> 
<dd>The dictionary to use as trimmer (a finite state transducer).</dd> 
<dt><var>trimmed_analyser_binary</var></dt> 
<dd>The trimmed analyser dictionary (a finite state transducer).</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-tagger(1), lt-comp(1), lt-expand(1), lt-print(1), lt-proc(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
