---
title: "diction(1)"
name: "diction"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diction/"
description: "diction – print wordy and commonly misused phrases in sentences"
---

<p>diction – print wordy and commonly misused phrases in sentences</p> <h2>SYNOPSIS</h2>
<pre><code>diction [-b] [-d] [-f file [-n|-L language]] [file...]
diction [--beginner] [--ignore-double-words] [--file file [--no-default-file|--language language]] [file...]
diction -h|--help
diction --version</code></pre><h2>DESCRIPTION</h2>
<p><b>Diction</b> finds all sentences in a document that contain phrases from a database of frequently misused, bad or wordy diction. It further checks for double words. If no files are given, the document is read from standard input. Each found phrase is enclosed in <b>[ ]</b> (brackets). Suggestions and advice, if any and if asked for, are printed headed by a right arrow <b>-&gt;</b>. A sentence is a sequence of words, that starts with a capitalised word and ends with a full stop, double colon, question mark or exclaimation mark. A single letter followed by a dot is considered an abbreviation, so it does not terminate a sentence. Various multi-letter abbreviations are recognized, they do not terminate a sentence as well, neither do fractional numbers.</p>
<p><b>Diction</b> understands <i><a href="/docs/linux/man/1-cpp/">cpp</a></i>(1) <b>#line</b> lines for being able to give precise locations when printing sentences.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--beginner</b></dt> 
<dd>Complain about mistakes typically made by beginners.</dd> 
<dt><b>-d</b>, <b>--ignore-double-words</b></dt> 
<dd>Ignore double words and do not complain about them.</dd> 
<dt><b>-s</b>, <b>--suggest</b></dt> 
<dd>Suggest better wording, if any.</dd> 
<dt><b>-f</b> <i>file</i>, <b>--file</b> <i>file</i></dt> 
<dd>Read the user specified database from the specified <i>file</i> in addition to the default database.</dd> 
<dt><b>-n</b>, <b>--no-default-file</b></dt> 
<dd>Do not read the default database, so only the user-specified database is used.</dd> 
<dt><b>-L</b> <i>language</i>, <b>--language</b> <i>language</i></dt> 
<dd>Set the phrase file language (<i>de</i>, <b>en</b>, <b>nl</b>).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short usage message.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version.</dd>
</dl> <h2>ERRORS</h2>
<p>On usage errors, 1 is returned. Termination caused by lack of memory is signalled by exit code 2.</p> <h2>EXAMPLE</h2>
<p>The following example first removes all roff constructs and headers from a document and feeds the result to diction with a German database:</p> <p>deroff -s file.mm | diction -L de | fmt</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LC_MESSAGES</b>=<b>de</b>|<b>en</b>|<b>nl</b></dt> 
<dd>specifies the message language and is also used as default for the phrase language. The default language is <b>en</b>.</dd>
</dl> <h2>FILES</h2>
<pre>${prefix}/share/diction/*	databases for various languages</pre>
<p>The file consists of lines, one per entry. Each line is divided by one or two tabs into two parts: Left is the text to match and right is the suggestion. The text to match either starts with a space to match a full word or with letters to match suffixes. If it ends with a tilde, it matches a prefix.</p>
<p>The suggestion may be empty to mark fill words, contain an explanation or start with an equal sign followed by text to match for referring to the explanation of that text. The right part can consist of an exclamation mark to mark exceptions that should not be matched.</p>
<p>If both parts are separated by two tabs, then this entry concerns mistakes typically made by beginners.</p>
<p>Empty lines or lines starting with a hash are ignored.</p> <h2>AUTHOR</h2>
<p>This program is GNU software, copyright 1997–2017 Michael Haardt &lt;michael@moria.de&gt;.</p>
<p>The English phrase file contains contributions by Wil Baden, Kimberly Hanks Gary D. Kline, Greg Lindahl &lt;lindahl@pbm.com&gt;, Beth Morris and Jeremy C. Reed. The Dutch phrase file was contributed by Hans Lodder.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p> <h2>HISTORY</h2>
<p>There has been a diction command on old UNIX systems, which is now part of the AT&amp;T DWB package. The original version was bound to roff by enforcing a call to deroff. This version is a reimplementation and must run in a pipe with <b>deroff</b>(1) if you want to process roff documents. Similarly, you can run it in a pipe with <b>dehtml</b>(1) or <b><a href="/docs/linux/man/1-detex/">detex</a></b>(1) to process HTML or TeX documents.</p> <h2>SEE ALSO</h2>
<p>deroff(1), <a href="/docs/linux/man/1-fmt/">fmt</a>(1), style(1)</p>
<p>Cherry, L.L.; Vesterman, W.: <i>Writing Tools—The STYLE and DICTION</i> <i>programs</i>, Computer Science Technical Report 91, Bell Laboratories, Murray Hill, N.J. (1981), republished as part of the 4.4BSD User's Supplementary Documents by O'Reilly.</p>
<p>Strunk, William: <i>The elements of style</i>, Ithaca, N.Y.: Priv. print., 1918, http://coba.shsu.edu/help/strunk/</p>
<p>There is a huge and actively maintained Standard American English database at: https://mrsatterly.com/diction.html</p>
