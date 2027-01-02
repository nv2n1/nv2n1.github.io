---
title: "trs(1)"
name: "trs"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trs/"
description: "trs – filter replacing strings"
---

<p>trs – filter replacing strings</p> <h2>SYNOPSIS</h2>
<pre><code>trs [-[r]e] 'REPLACE_THIS WITH_THAT [AND_THIS WITH_THAT]...'
trs [-[r]f] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Copy stdin to stdout replacing every occurrence of given strings with other ones. This is similar to <b><a href="/docs/linux/man/1-tr/">tr</a></b>(1), but replaces strings, not only single chars.</p>
<p>Rules (separated by whitespace) can be given directly after <b>-e</b> option, or can be read from <i>FILE</i>. Argument not preceded by <b>-e</b> or <b>-f</b> is guessed to be a script when it contains some whitespace, or a filename otherwise.</p>
<p>Comments are allowed from <b>#</b> until the end of line. The character <b>#</b> in strings must be specified as <b>\\#</b>.</p>
<p>Standard C-like escapes <b>\a \b \e \f \r \t \v \\\</b> <b>\\\</b><i>nnn</i> are recognized. In addition, <b>\s</b> means a space character and <b>\!</b> means an empty string.</p>
<p>Sets of acceptable characters at a given position can be specified between <b>\[</b> and <b>\]</b>. ASCII ranges in sets can be shortly written as <i>FIRST</i><b>-</b><i>LAST.</i> When a set consists of only a single range, <b>\[</b> and <b>\]</b> can be omitted.</p>
<p>When a part of the string to translate is enclosed in <b>\\{</b>...<b>\\}</b>, only that part is replaced. Any text outside <b>\\{</b>...<b>\\}</b> serves as an assertion: a string is translated only if it is preceded by the given text and followed by another one. <b>\{</b> at the beginning or <b>\}</b> at the end of the string can be omitted. Text outside <b>\\{</b>...<b>\\}</b> is treated as untranslated.</p>
<p>Before the beginning of the file and after its end there are only <b>\\</b>'s. Thus, for example, <b>\\n\\{.\\}</b> matches <b>.</b> on a line by itself, including the first line, and the last one even without the <b> </b>marker.</p>
<p>A fragment of the form <b>\\?</b><i>x</i><b>=</b><i>N,</i> where <i>x</i> is a letter <b>A</b>-<b>Za</b>-<b>z</b> and <i>N</i> is a digit <b>0</b>-<b>9</b>, contained in the target text sets the variable <i>x</i> to the value <i>N</i> when that rule succeeds. Similar fragment in the source text causes the given rule to be considered only if that variable has such value. Initially all variables have the value of <b>0</b>. Several assignments or conditions can be present in one rule - they are ANDed together.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-e</b></dt> 
<dd>Give the translation rules directly in the command line.</dd> 
<dt><b>-f</b></dt> 
<dd>Get them from the file specified.</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse every rule. This affects only the next <b>-e</b> or <b>-f</b> option. Of course this doesn't have to give the reverse translation! Any rule containing any of <b>\{\}\[\]\{\}\-</b> is taken in only one direction. You may force any rule to be taken in only one direction by enclosing the string to translate in <b>\\{</b>...<b>\\}</b>.</dd> 
<dt><b>--help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Multiple <b>-e</b> or <b>-f</b> options are allowed. All rules are loaded together then, and earlier ones have precedence.</p> <h2>EXAMPLE</h2>
<pre>$ echo Leeloo |trs -e 'el n e i i aqq o\}\n x o u'
Linux</pre> <h2>DIFFERENCES FROM sed</h2>
<p>The main difference between <b>trs</b> and <b>sed 's///g;</b> ...<b>'</b> (excluding sed's regular expressions) is that sed takes every rule in the order specified and applies it to the whole line of translated file, whereas trs examines every position and tries all rules in this place first. In sed every next rule is fed with the text produced by the previous one, whereas in trs every piece of text can be translated at most once (if more than one rule matches at a given position, the one mentioned earlier wins). That's why sed isn't well suited for translating between character sets. On the other hand, tr translates only single bytes, so it can't be used for Unicode conversions, or TeX / SGML ways for specifying extended characters.</p>
<p>Another example:</p>
<pre>$ echo 642 |trs -e '4 7 72 66 64 4'
42
$ echo 642 |sed 's/4/7/g; s/72/66/g; s/64/4/g'
666</pre>
<p>The string to replace can be empty; there must be something outside <b>\{\}</b> then. In this special case only one such create-from-nothing rule can success at a given position. For example, <b>\}\x80\-\xFF @</b> precedes every character with high byte set with <b>@</b>. The rule of the form <b>some\{ thing</b> doesn't work at the end of a file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tr/">tr</a></b>(1), <b>konwert</b>(1)</p> <h2>COPYRIGHT</h2>
<p>trs is a filter replacing strings. It forms part of the konwert package.</p>
<p>Copyright (c) 1998 Marcin 'Qrczak' Kowalczyk</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p> <h2>AUTHOR</h2>
<pre> __(&quot;&lt;   Marcin Kowalczyk * qrczak@knm.org.pl http://qrczak.home.ml.org/
 \__/       GCS/M d- s+:-- a21 C+++&gt;+++$ UL++&gt;++++$ P+++ L++&gt;++++$ E-&gt;++
  ^^                W++ N+++ o? K? w(---) O? M- V? PS-- PE++ Y? PGP-&gt;+ t
QRCZAK                  5? X- R tv-- b+&gt;++ DI D- G+ e&gt;++++ h! r--%&gt;++ y-</pre>
