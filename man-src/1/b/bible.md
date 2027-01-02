---
title: "bible(1)"
name: "bible"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bible/"
description: "bible – Lookup words and verses in the Bible (King James version)"
---

<p>bible – Lookup words and verses in the Bible (King James version)</p> <h2>SYNOPSIS</h2>
<pre><code>bible [-f] [-l columns] [-m memlimit] [-p path-list] [-d datafile-name] [verse-reference(s)]</code></pre><h2>DESCRIPTION</h2>
<p><i>Bible</i> writes the text of specified Bible verses to stdout. The text used is the Authorized (King James) version. Commands may be given either on the command line, or interactively. <i>Bible</i> also supports instant searches for verses containing a particular word, or combination of words. The program uses a specially-compressed form of the text that allows for rapid random access, while still compressing the original 4.4 Mbyte text into less than 1.8 Mbytes (plus the &quot;concordance&quot; data file, which requires nearly 900 Kbytes).</p> <h3>Options</h3>
<p>The options to <i>bible</i> are:</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Toggles special output formatting (pretty-printing). By default, pretty-printing is <b>on</b> (a change from earlier versions). When pretty-printing is <b>off</b>, <i>bible</i> precedes each verse with its book/chapter/verse reference. When pretty-printing is <b>on</b>, the book name and chapter are printed on a line by themselves, and only when the chapter or book changes. The start of each verse is indented and preceded by the verse number. The book and chapter names are separated from the text by blank lines to facilitate post-processing by other tools such as <i>adjust</i>. Pretty-printing activates automatic line breaks ( <b>-l</b>)</dd> 
<dt><b>-l</b><i> columns</i></dt> 
<dd>When pretty-printing is <b>off</b>, <i>bible</i> prints one verse per line, even though the text may be much longer than will fit on a single line of a display. This is very handy when the output will be processed by other programs, but it doesn't look very nice. The <b>-l</b> option sets a limit on the length of an output line, causing <i>bible</i> to break lines (only between words) to fit. The <i>columns</i> argument is optional; if it is not specified, <i>bible</i> will use the value of the COLUMNS environment variable minus one. If COLUMNS is not set a default value of 79 is used.</dd> 
<dt><b>-m</b><i> memlimit</i></dt> 
<dd><i>Bible</i> normally allocates up to 1 megabyte for buffers to store uncompressed text. If the <b>-m</b> option is present, <i>bible</i> will set the limit to <i>memlimit</i> kilobytes.</dd> 
<dt><b>-p</b><i> path-list</i></dt> 
<dd><i>Bible</i> normally searches for the text data file first in the current directory, and then in <b>/usr/lib</b>. The <b>-p</b> option may be used to change the search path. <i>Path-list</i> should be a list of directories, each separated by a space (be sure to escape them from the shell).</dd> 
<dt><b>-d</b><i> filename</i></dt> 
<dd><i>Bible</i> normally expects to find the text data in a file named <b>bible.data</b>, and the concordance data in <b>bible.data.conc</b>. If the <b>-d</b> option is present, <i>bible</i> will look for a text data file named <i>filename</i>, and a concordance data file named <i>filename.conc</i> instead.</dd>
</dl> <h3>Verse References</h3>
<p><i>Bible</i> accepts verse references in a variety of forms, including single verses and verse ranges. For example:</p>
<p> <br/> Jn3:16, john3:16,17 ps1:1-6</p>
<p>Most recognizable abbreviations are allowed, and spelling errors are ignored if the book can be made out in the first few characters. No distinction is made between upper and lower case. Multiple references may be provided on an input line, delimited by spaces or commas.</p>
<p>Verse and chapter will be silently coerced into a realistic range, e.g. &quot;Ps1:87&quot; will be treated as Psalm 1:6 since there are only six verses in Psalm 1, and &quot;Rev99:99&quot; will be treated as Revelation 22:21 (the last verse in the Bible). A book name by itself is assumed to be a reference to chapter 1, verse 1 of that book, i.e. &quot;Acts&quot; is the same as &quot;Acts1:1&quot;. Similarly, a book and chapter without a verse is assumed to refer to verse one of that chapter.</p>
<p>A range of verses may be printed by giving a starting and ending reference, separated by a hyphen (&quot;-&quot;). For example, &quot;Gen1:1-Rev22:21&quot; will dump the entire text (about 4.4 MB).</p>
<p><i>Bible</i> keeps track of your current context and will attempt to interpret references in that context. For example if you request &quot;John1:1&quot;, followed by &quot;3:16&quot;, and then &quot;17&quot;, the second reference is assumed to be within the book of John, and the third is assumed to be within chapter 3 of that book. An empty reference, e.g. a blank line on the input, will show the next verse following the last one displayed.</p>
<p>More examples of legal verse references:</p>
<p> <br/> psalms1</p>
<p> <br/> Psalms</p>
<p> <br/> Romans3:23 5:8 6:23</p>
<p> <br/> 1</p>
<p> <br/> 5:1</p>
<p> <br/> 1-22</p>
 <h3>Concordance (Word Searches)</h3>
<p><i>Bible</i> includes a concordance, with which you can immediately find all the verses in which a word appears. The <b>??</b><i>word</i> command will select all the references that include <i>word</i>. <i>Bible</i> will display the number of matching references, if any, but since the number could be quite large, it won't actually list the references until you ask.</p>
<p>In order to list the references from a word search, the <b>?list</b> (or <b>?l</b>) command is used. Likewise, to print the full text of the verses selected by a word search, use the <b>?view</b> (or <b>?v</b>) command.</p>
<p>The lists for multiple words may be combined using the <b>?and</b> <i>word</i> and <b>?or</b> <i>word</i> commands. First create a reference list using the <b>??</b> command. For example,</p>
<p> <br/> ??faith</p>
<p>will find 231 references to the word &quot;faith&quot;. To narrow the list further, the command</p>
<p> <br/> ?and love</p>
<p>will inform you that, while there were 281 references to &quot;love&quot;, only 16 of them were also in the previous reference list (i.e. contained both words). The &quot;combined list&quot; of 16 references produced by the <b>?and</b> <i>word</i> command is the intersection of the two lists, and replaces the original reference list.</p>
<p>The <b>?list</b> and <b>?view</b> commands will now apply to the combined list. You can continue to apply the <b>?and</b> command to the combined list. For example,</p>
<p> <br/> ?and hope</p>
<p>will further narrow the combined list to only two references. Typing <b>?view</b> then displays the full text:</p>
<p> <br/> 1 Thessalonians 1</p>
<p> <br/> 3 Remembering without ceasing your work of faith, and labour of <br/> love, and patience of hope in our Lord Jesus Christ, in the <br/> sight of God and our Father;</p>
<p> <br/> 1 Thessalonians 5</p>
<p> <br/> 8 But let us, who are of the day, be sober, putting on the <br/> breastplate of faith and love; and for an helmet, the hope of salvation.</p>
<p>The <b>?or</b> <i>word</i> command is similar to <b>?and</b>, but it produces a combined reference list that is the union of the two lists. In other words, the list includes those verses in which either of the words appears. For example</p>
<p> <br/> ??angels <br/> ?or angel</p>
<p>will find all 283 verses in wich either word is used.</p>
<p>By default, reference lists cover the entire Bible. But for those times when it is useful to limit them to a particular section of the text, <b>bible</b> provides the <b>?in</b> <i>verse range</i> command. For example</p>
<p> <br/> ?in mt1:1-rev22:21</p>
<p>will limit future reference lists to the New Testament. If you have a current reference list, references that fall outside the limits will be dropped. Note that only a contiguous range of verses may be used. To reset the limits so that the whole text is searched, the command is <b>?in</b> <b>all</b>.</p> <h3>Interactive Use</h3>
<p>For interactive use, invoke <i>bible</i> without any verse references on the command line. You should see a prompt displayed:</p>
<p> <br/> Bible(KJV) [Gen1:1]&gt;</p>
<p>Typing <b>?</b> will print a command summary.</p>
<p>The program accepts three types of interactive command input:</p> <dl> 
<dt>•</dt> 
<dd>Bible verse references, as described above.</dd> 
<dt>•</dt> 
<dd>Concordance (word search) commands, also described above. These commands are: <b>??</b>, <b>?list</b>, <b>?view</b>, <b>?and</b>, <b>?or</b>, and <b>?in</b>.</dd> 
<dt>•</dt> 
<dd>Miscellaneous program control commands:  </dd> 
<dt><b>?, ?h, ?help</b></dt> 
<dd>Prints help text.</dd> 
<dt><b>?f</b></dt> 
<dd>Toggles output formatting modes.</dd> 
<dt><b>?w</b><i>file</i></dt> 
<dd>Begin writing program output to a file. If file exists, output is appended to what's there already.</dd> 
<dt><b>?w</b></dt> 
<dd>Stop writing to a file.</dd> 
<dt><b>&gt;, &lt;</b></dt> 
<dd>Toggle the <i>direction</i> (forward or backward) in which <i>bible</i> will move through the text when a blank line is entered.</dd> 
<dt><b>q, ?bye, ?exit, ?quit, ?q</b></dt> 
<dd>End the program.</dd>
</dl> <h2>BUGS</h2>
<p>References to the one-chapter books of Philemon and 3 John are non-standard in that they require a dummy chapter number. For example, use Phm1:5 instead of Phm5 to get verse 5.</p>
<p>The possessive form <b>'s</b> is handled strangely by the Concordance. The apostrophe has been removed and the <b>s</b> has been treated as if it were a separate word. So, for example, if you wanted to find all references to &quot;refiner's&quot; you would have to first search for &quot;refiner&quot; (using the command <b>??</b><i>refiner)</i> and then combine it with a search for &quot;s&quot; (<b>?and</b> <i>s</i>).</p>
<p>The convention for handling partial verse specifications can be clumsy. A book name by itself, e.g. &quot;Matthew&quot; is taken as a reference to verse 1:1 of that book. So <b>?in</b> <i>matt</i> results in a range limit of a single verse (Mt1:1) instead of the whole book as one might hope. Similarly, <b>?in</b> <i>mt-rev</i> results in a range of Matthew 1:1 to Revelation 1:1, instead of extending all the way to Revelation 22:21.</p> <h2>FILES</h2>
<p>/usr/lib/bible.data <br/> /usr/lib/bible.data.conc</p> <h2>SEE ALSO</h2>
<p>Rev3:20</p> <h2>AUTHOR</h2>
<p>Chip Chapin, Hewlett Packard Company (chip@cup.hp.com).</p>
<p>The current version uses Lempel-Ziv-Welch compression on the data file, though I modified the &quot;compress&quot; program to emit checkpoints at known intervals to facilitate random access to the data. I call this simple technique &quot;windowed compression&quot;, and it could be used for any similar application. The data file can still be uncompressed using the standard &quot;compress&quot; utility if my file header is removed.</p>
<p>I would like to gratefully acknowledge the contribution of the authors of the <i>compress</i> program, which I modified for use in the text storage component of <i>bible</i>. As listed in the <i>compress</i> sources they are: Spencer W. Thomas, Jim McKie, Steve Davies, Ken Turkowski, James A. Woods, Joe Orost.</p>
<p>Matthew Vernon &lt;matthew@debian.org&gt; has substantially updated a the code of this package. His alterations are made available under the terms of the GNU General Public Licence, version 2 or later, as published by the Free Software Foundation.</p>
