---

title: "bidiv(1)"
name: "bidiv"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bidiv/"
description: "bidiv – bidirectional text filter"
---

<p>bidiv – bidirectional text filter</p> <h2>SYNOPSIS</h2>
<pre><code>bidiv [ -plj ] [ -w width ] [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>bidiv</b> is a filter, or viewer, for birectional text stored in logical-order. It converts such text into visual-order text which can be viewed on terminals that do not handle bidirectionality. The output visual-order text is formatted assuming a fixed number of characters per line (automatically determined or given with the <b>-w</b> parameter).</p>
<p><b>bidiv</b> is oriented towards Hebrew, and assumes the input to be a Hebrew and ASCII text encoded in one of the two common logical-order encodings: ISO-8859-8-i or UTF-8. Actually, bidiv guesses the encoding of its input at a character by character basis, so the input might be a mix of ISO-8859-8-i and Hebrew UTF-8. <b>bidiv</b>'s output is visual-order text, in either the ISO-8859-8 or UTF-8 encoding, depending on your locale setting.</p>
<p><b>bidiv</b> reads each <i>file</i> in sequence, converts it into visual order and writes it on the standard output. Thus:</p>

<p><b>$ bidiv file</b></p>
<p>prints <b>file</b> on your terminal (assuming it has the appropriate fonts, but no bidirectionality support), and:</p>

<p><b>$ bidiv file1 file2 | less</b></p>
<p>concatenates <b>file1</b> and <b>file2</b>, and shows the results using the pager <b>less</b>.</p>
<p>If no input file is given, <b>bidiv</b> reads from the standard input file.</p>
<p>For more ideas on how to use <b>bidiv</b>, see the <b>EXAMPLES</b> section below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>Paragraph-based direction (default): When formatting a bidirectional output line, <b>bidiv</b> needs to be aware of that line's base direction. A line whose base direction is RTL (right to left) gets right-justified and its first element appears on the right. Otherwise, the line is left-justified and its first element appears on the left. <p>The <b>-p</b> option tells <b>bidiv</b> to choose a base direction per paragraph, where a paragraph is delimited by an empty line. This is bidiv's default behavior, and usually gives the expected results on most texts and emails.</p> <p>The direction of the entire paragraph is chosen according to the first strongly-directioned character (i.e., an alphabetic character) appearing in the paragraph. Currently, if the first output line of a paragraph has no directional characters (e.g., a line of minus signs before an email signature, or a line containing only numbers) that line is output with the same direction of the previous paragraph, but it does not determine the direction of the rest of the paragraph. If the first line of the first paragraph does not have a direction, the RTL direction is arbitrarily chosen.</p> </dd> 
<dt><b>-l</b></dt> 
<dd>Line-based direction: This option choose an alternative method of choosing each output line's base direction. When this option is enabled, the base direction of each output line is determined on its own (again, according to the first character on the line with a strong direction). This method may give wrong results in the case where a line starts with a word of the opposite direction. This case is rare, but does happen under random line-splitting circumstances, or when the text is defining words of a foreign language.  </dd> 
<dt><b>-j</b></dt> 
<dd>Do not justify: By default, RTL lines are right-justified, i.e., they are padded with spaces on the left when shorter than the required line width (see the <b>-w</b> option). The <b>-j</b> option tells <b>bidiv</b> not to preform this justifications, and leave short lines unpadded.</dd> 
<dt><b>-w </b><i>width</i></dt> 
<dd><b>bidiv</b> formats its output for lines of the given width. Lines are split when longer than this width, and RTL lines are right-justfied to fill that width unless the <b>-j</b> option is given. <p>When the <b>-w</b> option is not given, <b>bidiv</b> uses the value of the <b>COLUMNS</b> variable, which is usually automatically defined by the user's shell. When that both the <b>-w</b> option and the <b>COLUMNS</b> variable are missing, the default of 80 columns is used.</p> </dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>A path name of an input file. If no <i>file</i> is specified, the standard input is used.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>1.</dt> 
<dd>bidiv README | less</dd> 
<dt>2.</dt> 
<dd>man something | bidiv | less <p>(or groff -man -Tlatin1 something.1 |sed 's/.^H\(.\)/\1/g' |../bidiv -w 65)</p> </dd> 
<dt>3.</dt> 
<dd>set &quot;bidiv&quot; as a filter for your mail program (mutt, pine, etc.) for viewing mail with the ISO 8859-8-i character set, and Hebrew UTF-8 mail.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>COLUMNS</b> see <b>-w</b> option.</p> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>All input files were output successfully.</dd> 
<dt><b>&gt;0</b></dt> 
<dd>An error occurred.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Nadav Har'El, http://nadav.harel.org.il.</p>
<p>Please send bug reports and comments to nyh@math.technion.ac.il.</p>
<p>The latest version of this software can be found in <b>ftp://ftp.ivrix.org.il/pub/ivrix/src/cmdline</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b>fribidi</b>(3)</p>
