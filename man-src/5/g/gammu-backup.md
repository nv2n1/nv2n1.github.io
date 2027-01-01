---
title: "gammu-backup(5)"
name: "gammu-backup"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gammu-backup/"
description: "gammu-backup – gammu(1) backup file format."
---

<p>gammu-backup – <a href="/docs/linux/man/1-gammu/">gammu</a>(1) backup file format.</p>
<p>The backup format is text file encoded in either ASCII or UCS-2-BE encodings.</p>
<p>This file use ini file syntax, see INI file format.</p> <h2>EXAMPLES</h2>
<p>If you will backup settings to Gammu text file, it will be possible to edit it. It's easy: many things in this file will be written double - once in Unicode, once in ASCII. When you will remove Unicode version Gammu will use ASCII on <b>restore</b> (and you can easy edit ASCII text) and will convert it according to your OS locale. When will be available Unicode version of text, it will be used instead of ASCII (useful with Unicode phones - it isn't important, what locale is set in computer and no conversion Unicode -&gt; ASCII and ASCII -&gt; Unicode is done).</p>
<p>You can use any editor with regular expressions function to edit backup text file. Examples of such editors can be vim &lt;http://www.vim.org/&gt; or TextPad &lt;http://www.textpad.com/&gt; which both do support regular expressions.</p>
<p>Remove info about voice tags</p>
<p>Find:</p> 
<pre>^Entry\([0-9][0-9]\)VoiceTag = \(.*\)\n
</pre>
<p>Replace:</p> 
<pre>&lt;blank&gt;
</pre>
<p>Change all numbers starting from +3620, +3630, +3660, +3670 to +3620</p>
<p>Find:</p> 
<pre>Type = NumberGeneral\nEntry\([0-9][0-9]\)Text = &quot;\+36\(20\|30\|60\|70\)\n
</pre>
<p>Replace:</p> 
<pre>Type = NumberMobile\nEntry\1Text = &quot;\+3620
</pre>
<p>Change phone numbers type to mobile for numbers starting from +3620, +3630,... and removing the corresponding TextUnicode line</p>
<p>Find:</p> 
<pre>Type = NumberGeneral\nEntry\([0-9][0-9]\)Text = &quot;\+36\([2367]0\)\([^\&quot;]*\)&quot;\nEntry\([0-9][0-9]\)TextUnicode = \([^\n]*\)\n
</pre>
<p>Replace:</p> 
<pre>Type = NumberMobile\nEntry\1Text = &quot;\+36\2\3&quot;\n
</pre>
<p><b>See also:</b></p> <p>Converting file formats</p><h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
