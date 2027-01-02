---
title: "inform6(1)"
name: "inform6"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inform6/"
description: "inform – compile Inform interactive fiction story files to Z-machine or Glulx bytecode"
---

<p>inform – compile Inform interactive fiction story files to Z-machine or Glulx bytecode</p> <h2>SYNOPSIS</h2>
<pre><code>inform [options...] infile [outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>inform</b> compiles an Inform version 6 story file (usually with the extension <b>.inf</b>) into Z-machine or Glulx bytecode which can then be executed by a variety of Z-machine or Glulx emulators. If the output filename is not explicitly given on the command line, it will be constructed from the input filename.</p>
<p><b>inform</b>'s mode of operation can be controlled with switches (one or two-character expressions preceded by a dash), path modifiers (starting with a plus sign) and memory strategy modifiers (starting with a dollar sign).</p> <h3>SWITCHES</h3>
<dl> 
<dt><b>-a</b></dt> 
<dd>trace assembly-language (without hex dumps; see <b>-t</b>)</dd> 
<dt><b>-c</b></dt> 
<dd>more concise error messages</dd> 
<dt><b>-d</b></dt> 
<dd>contract double spaces after full stops in text</dd> 
<dt><b>-d2</b></dt> 
<dd>contract double spaces after exclamation and question marks, too</dd> 
<dt><b>-e</b></dt> 
<dd>economy mode (slower): make use of declared abbreviations</dd> 
<dt><b>-f</b></dt> 
<dd>frequencies mode: show how useful abbreviations are</dd> 
<dt><b>-g</b></dt> 
<dd>traces calls to functions (except in the library)</dd> 
<dt><b>-g2</b></dt> 
<dd>traces calls to all functions</dd> 
<dt><b>--help, -h, -h1, -h2</b></dt> 
<dd>print usage information</dd> 
<dt><b>-i</b></dt> 
<dd>ignore default switches set within the file</dd> 
<dt><b>-j</b></dt> 
<dd>list objects as constructed</dd> 
<dt><b>-k</b></dt> 
<dd>output Infix debugging information to &quot;gameinfo.dbg&quot; (and switch <b>-D</b> on)</dd> 
<dt><b>-l</b></dt> 
<dd>list every statement run through Inform</dd> 
<dt><b>-m</b></dt> 
<dd>say how much memory has been allocated</dd> 
<dt><b>-n</b></dt> 
<dd>print numbers of properties, attributes and actions</dd> 
<dt><b>-o</b></dt> 
<dd>print offset addresses</dd> 
<dt><b>-p</b></dt> 
<dd>give percentage breakdown of story file</dd> 
<dt><b>-q</b></dt> 
<dd>keep quiet about obsolete usages</dd> 
<dt><b>-r</b></dt> 
<dd>record all the text to &quot;gametext.txt&quot;</dd> 
<dt><b>-s</b></dt> 
<dd>give statistics</dd> 
<dt><b>-t</b></dt> 
<dd>trace assembly-language (with full hex dumps; see <b>-a</b>)</dd> 
<dt><b>-u</b></dt> 
<dd>work out most useful abbreviations (very very slowly)</dd> 
<dt><b>-v<i>n</i></b></dt> 
<dd>compile to a specific Z-code version; the default is 5. Available versions are:</dd>
</dl> <dl> 
<dt><b>3</b></dt> 
<dd>version-3 (&quot;Standard&quot;) story file</dd> 
<dt><b>4</b></dt> 
<dd>version-4 (&quot;Plus&quot;) story file</dd> 
<dt><b>5</b></dt> 
<dd>version-5 (&quot;Advanced&quot;) story file</dd> 
<dt><b>6</b></dt> 
<dd>version-6 (graphical) story file</dd> 
<dt><b>8</b></dt> 
<dd>version-8 (expanded &quot;Advanced&quot;) story file</dd>
</dl> <dl> 
<dt><b>-w</b></dt> 
<dd>disable warning messages</dd> 
<dt><b>-x</b></dt> 
<dd>print # for every 100 lines compiled</dd> 
<dt><b>-y</b></dt> 
<dd>trace linking system</dd> 
<dt><b>-z</b></dt> 
<dd>print memory map of the Z-machine</dd> 
<dt><b>-B</b></dt> 
<dd>use big memory model (for large version-6/version-7 files)</dd> 
<dt><b>-C<i>n</i></b></dt> 
<dd>select text character set (defaults to 1):</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>plain ASCII only</dd> 
<dt><b>1</b></dt> 
<dd>ISO 8859-1 (Latin1)</dd> 
<dt><b>2</b></dt> 
<dd>ISO 8859-2 (Latin2)</dd> 
<dt><b>3</b></dt> 
<dd>ISO 8859-3 (Latin3)</dd> 
<dt><b>4</b></dt> 
<dd>ISO 8859-4 (Latin4)</dd> 
<dt><b>5</b></dt> 
<dd>ISO 8859-5 (Cyrillic)</dd> 
<dt><b>6</b></dt> 
<dd>ISO 8859-6 (Arabic)</dd> 
<dt><b>7</b></dt> 
<dd>ISO 8859-7 (Greek)</dd> 
<dt><b>8</b></dt> 
<dd>ISO 8859-8 (Hebrew)</dd> 
<dt><b>9</b></dt> 
<dd>ISO 8859-9 (Latin5)</dd> 
<dt><b>u</b></dt> 
<dd>Unicode (UTF-8)</dd>
</dl> <dl> 
<dt><b>-D</b></dt> 
<dd>insert &quot;Constant DEBUG;&quot; automatically</dd> 
<dt><b>-E<i>n</i></b></dt> 
<dd>select error message style (default is Archimedes):</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Archimedes-style error messages</dd> 
<dt><b>1</b></dt> 
<dd>Microsoft-style error messages</dd> 
<dt><b>2</b></dt> 
<dd>Macintosh MPW-style error messages</dd>
</dl> <dl> 
<dt><b>-F1</b></dt> 
<dd>use temporary files to reduce memory consumption</dd> 
<dt><b>-G</b></dt> 
<dd>compile a Glulx game file</dd> 
<dt><b>-H</b></dt> 
<dd>use Huffman encoding to compress Glulx strings</dd> 
<dt><b>-M</b></dt> 
<dd>compile as a Module for future linking</dd> 
<dt><b>-S</b></dt> 
<dd>compile strict error-checking at run-time (on by default)</dd> 
<dt><b>-U</b></dt> 
<dd>insert &quot;Constant USE_MODULES;&quot; automatically</dd> 
<dt><b>-V</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-W<i>n</i></b></dt> 
<dd>header extension table is at least n words (n = 3 to 99)</dd> 
<dt><b>-X</b></dt> 
<dd>compile with INFIX debugging facilities present</dd>
</dl> <h3>PATH MODIFIERS</h3>
<dl> 
<dt><b>--path PATH=dir</b></dt> 
<dd>change <b>PATH</b> to this directory</dd> 
<dt><b>--addpath PATH=dir</b></dt> 
<dd>add this directory to the <b>PATH</b></dd>
</dl> <h3>PATH MODIFIERS (old style)</h3>
<dl> 
<dt><b>+dir</b></dt> 
<dd>set <b>Include_Path</b> to this directory</dd> 
<dt><b>++dir</b></dt> 
<dd>add this directory to <b>Include_Path</b></dd> 
<dt><b>+PATH=dir</b></dt> 
<dd>change <b>PATH</b> to this directory</dd> 
<dt><b>++PATH=dir</b></dt> 
<dd>add this directory to the <b>PATH</b></dd>
</dl> <h3>MEMORY SETTINGS</h3>
<dl> 
<dt><b>--list</b></dt> 
<dd>List current memory allocation settings.</dd> 
<dt><b>--helpopt SETTING</b></dt> 
<dd>explain briefly what <b>SETTING</b> is for</dd> 
<dt><b>--opt SETTING=number</b></dt> 
<dd>change <b>SETTING</b> to given number</dd> 
<dt><b>--define SYMBOL=number</b></dt> 
<dd>define define <b>SYMBOL</b> as a constant in this story</dd> 
<dt><b>--config filename.icl</b></dt> 
<dd>read in a list of commands (in the format above) from this setup file. See <b>INFORM COMMAND LANGUAGE</b> below</dd>
</dl> <h3>MEMORY STRATEGY MODIFIERS (old style)</h3>
<p>Note: it may be necessary to quote these parameters to prevent your shell from expanding them.</p>
<dl> 
<dt><b>$list</b></dt> 
<dd>list current memory allocation settings</dd> 
<dt><b>$?SETTING</b></dt> 
<dd>explain memory setting <b>SETTING</b> (see <b>$list</b> for available parameters)</dd> 
<dt><b>$SETTING=number</b></dt> 
<dd>manually set <b>SETTING</b> to given number</dd> 
<dt><b>$#SYMBOL=number</b></dt> 
<dd>define <b>SYMBOL</b> as a constant in the story</dd> 
<dt><b>(filename.icl)</b></dt> 
<dd>read in a list of commands (in the format above) from this setup file. See <b>INFORM COMMAND LANGUAGE</b> below  </dd>
</dl> <h2>INFORM COMMAND LANGUAGE</h2>
<p>The Switches directive, which enables certain compiler switches to be set from within the source file rather than on the compiler command line, has been superseded by a more powerful mechanism. The special comment characters &quot;!%&quot;, occurring on the very first line or lines of the source file, enable you to specify <b>Inform Command Language</b> (ICL) commands to control the compilation. For example:</p>
<p> <br/> !% -E1G		! Glulx, 'Microsoft' errors <br/> !% -~S		! disable Strict mode <br/> !% +include_path=./test,./,../lib/contrib ! look in 'test' library <br/> !% $MAX_STATIC_MEMORY=20000 <br/> Constant STORY &quot;RUINS&quot;; <br/> ...</p>
<p><b>ICL</b> is described in Section 39 of the Inform Designer's Manual. In brief: each line specifies a single command, starting with &quot;-&quot; to define one or more switches, &quot;+&quot; to define a path variable, or &quot;$&quot; to define a memory setting. Comments are introduced by &quot;$&quot;. The <b>ICL</b> command &quot;compile&quot; is not permitted at the head of a source file.</p>
 <h2>CAVEATS</h2>
<p><b>inform</b> is not capable of creating story files conforming to versions 1 or 2 of the Z-Machine. <br/> Modules cannot be used with Glulx and are deprecated for Z-Machine.</p>
 <h2>DOCUMENTATION</h2>
<p>The canonical documentation for <b>Inform6</b> is the <b>Inform_Designer's Manual</b>. This work can be browsed at <br/> &lt;<i>http://inform-fiction.org/manual/html/contents.html</i>&gt; downloaded from <br/> &lt;<i>http://inform-fiction.org/manual/DM4.pdf</i>&gt; and purchased in hardcopy at <br/> &lt;<i>http://amazon.com/</i>&gt;</p>
<p>Another noteworthy and somewhat more up-to-date resource is the <b>Inform Beginner's Guide</b>. This work can be downloaded at <br/> &lt;<i>http://inform-fiction.org/manual/download_ibg.html</i>&gt;</p>
 <h2>SEE ALSO</h2>
<p><i>zcode-interpreter</i>(6) and the manuals and language reference which can be found online at <br/> &lt;<i>http://inform-fiction.org/manual/</i>&gt; <br/> and <br/> &lt;<i>http://inform-fiction.org/inform6.html</i>&gt;.</p>
 <h2>AUTHOR</h2>
<p>The various iterations of the <b>Inform</b> language were created by Graham Nelson in 1993.</p>
<p>This manpage was written by Jan Nordholz &lt;hesso@pool.math.tu-berlin.de&gt; for the Debian Project and altered by David Griffith &lt;dave@661.org&gt;.</p>
 <h2>DISTRIBUTION</h2>
<p>The compiler and standard library for <b>Inform6</b> are licensed under</p>
<dl> 
<dt>1)</dt> 
<dd>The traditional Inform license as described by the DM4, or</dd> 
<dt>2)</dt> 
<dd>The Artistic License 2.0 .  </dd>
</dl><p><br/>
Here is the relevant bit from the Inform Designer's Manual, 4th edition:</p><p>Copyright on Inform, the program and its source code, its example games and documentation (including this book) is retained by Graham Nelson, who asserts the moral right to be identified as the author under the Copyrights, Designs and Patents Act 1988. Having said this, I am happy for it to be freely distributed to anybody who wants a copy, provided that: (a) distributed copies are not substantially different from those archived by the author, (b) this and other copyright messages are always retained in full, and (c) no profit is involved. (Exceptions to these rules must be negotiated directly with the author.) However, a story file produced with the Inform compiler (and libraries) then belongs to its author, and may be sold for profit if desired, provided that its game banner contains the information that it was compiled by Inform, and the Inform version number.</p>
<p>The Artistic License 2.0 can be found at <br/> https://opensource.org/licenses/Artistic-2.0 <br/> and the file <b>ARTISTIC</b> in the <b>Inform6</b> distribution archive.</p>
