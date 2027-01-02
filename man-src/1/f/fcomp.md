---
title: "fcomp(1)"
name: "fcomp"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fcomp/"
description: "fcomp – file compare"
---

<p>fcomp – file compare</p> <h2>SYNOPSIS</h2>
<p>fcomp [ option... ] filename1 filename2</p><p>fcomp -Help</p><p>fcomp -VERSion</p><h2>DESCRIPTION</h2>
<p>The <i>fcomp</i> program is used to compare text files, similar to the <i><a href="/docs/linux/man/1-diff/">diff</a></i>(1) program. Its advantage is that it always produces minimal differences, and so will never mis‐sync when comparing files. Its disadvantage is that it runs slower due to the extra work required to produce optimal differences. However, for files differing by less than a few thousand lines, its performance is adequate. The algorithms used by this utility are also used by the <i>fhist</i>(1) program in order to produce the edit history.</p>
<p>To compare file <i>old</i> to file <i>new</i>, the command:</p> <pre>fcomp old new</pre><p>would be used. This gives the differences involved in converting <b>from</b> file <i>old</i> <b>to</b> file <i>new</i>. This is analogous to the use of the <i><a href="/docs/linux/man/1-cp/">cp</a></i>(1) command. Either the <i>old</i> or <i>new</i> file may be a directory, in which case the comparison is done to the file in the directory with the same name as the other file. An error is given if <i>old</i> and <i>new</i> are both directories.</p><h2>OPTIONS</h2>
<p>The following options are understood:</p>
<dl> 
<dt><b>-BINary</b></dt> 
<dd>This option may be used to compare binary files on a byte‐for‐byte basis. (Each byte is treated as a “line” by the algorithm.) Byte values are displayed in hexadecimal, as are the addresses. Note: this is different behaviour to the <i>fhist</i>(1) option of the same name.</dd> 
<dt><b>-No_BINary</b></dt> 
<dd>This option may be used to avoid comparing binary files. A warnign will be prointed on the standard error, but the program will report success without printing andy other output.</dd> 
<dt><b>-Blank</b></dt> 
<dd>Ignore blank lines in the input files.</dd> 
<dt><b>-Context</b> <i>number</i></dt> 
<dd>This specifies the number of lines of &quot;context&quot; which is displayed. This shows the specified number of lines before and after the actual lines being changed. This is useful to locate and identify the line which is actually being changed, when there are many identical copies of the line in the file.</dd> 
<dt><b>-Edit</b></dt> 
<dd>Output an edit script which is machine readable.</dd> 
<dt><b>-Failures</b> <i>number</i></dt> 
<dd>This stops the comparison if the number of changes exceeds the specified number. Each change is a delete or insert of a single line. This is useful when you are not interested in the results when the files are totally different. Another use is a quick check to see if two files are identical, by using a value of zero.</dd> 
<dt><b>-Help</b></dt> 
<dd>Give some help on how to use the <i>fcomp</i> program.</dd> 
<dt><b>-Join</b> <i>number</i></dt> 
<dd>This merges together lines which have changed, if they are separated by up to the specified number of unchanged lines. This makes a change look bigger, but reduces the &quot;choppiness&quot; of the output by showing fewer regions being changed. This is particularly effective to suppress worthless matchings of single blank lines or comment beginning and ending lines. A useful value for this option is 3 or so.</dd> 
<dt><b>-Matching</b></dt> 
<dd>Output matching lines, rather then changed lines.</dd> 
<dt><b>-Number</b></dt> 
<dd>This outputs the line numbers at the left edge of the output. This isn't normally needed, since the line numbers are displayed in the comment line preceding the lines being displayed. Not outputting the line numbers prevents the terminal from needlessly scrolling for long lines.</dd> 
<dt><b>-Output</b> <i>filename</i></dt> 
<dd>Send the output to this file, rather than the standard output.</dd> 
<dt><b>-Quiet</b></dt> 
<dd>Output only a quick summary of changes needed.</dd> 
<dt><b>-Spaces</b></dt> 
<dd>This option ignores differences in the number of spaces in the two lines. That is, two or more adjacent spaces are handled as a single space. Spaces at the beginning or end of a line are totally ignored.</dd> 
<dt><b>-Upcase</b></dt> 
<dd>Uppercase lines before comparing.</dd> 
<dt><b>-VERSion</b></dt> 
<dd>Show what version of <i>fcomp</i> is running.</dd> 
<dt><b>-What</b></dt> 
<dd>This outputs all of both files together, showing what happened to each line of the first file in order to change to the line in the second file. This output is in &quot;change bar&quot; format, where inserted lines begin with <b>|+</b>, deleted lines begin with <b>|−</b>, and unchanged lines begin with spaces. The presence of the vertical bar makes it easy to search for the changed lines.</dd>
</dl>
<p>All options may be abbreviated; the abbreviation is documented as the upper case letters, all lower case letters and underscores (_) are optional. You must use consecutive sequences of optional letters.</p>
<p>All options are case insensitive, you may type them in upper case or lower case or a combination of both, case is not important.</p>
<p>For example: the arguments &quot;-help, &quot;-HELP&quot; and &quot;-h&quot; are all interpreted to mean the <b>-Help</b> option. The argument &quot;-hlp&quot; will not be understood, because consecutive optional characters were not supplied.</p>
<p>Options and other command line arguments may be mixed arbitrarily on the command line. <br/>
</p>
<p>The GNU long option names are understood. Since all option names for <i>fcomp</i> are long, this means ignoring the extra leading '-'. The &quot;<b>-</b><i>option</i><b>=</b><i>value</i>&quot; convention is also understood. <br/>
</p> <h2>FILE NAME EXPANSION</h2>
<p>As a convenience, if a pathname begins with a period and a environment variable exists with that name, then the value of the environment variable will be used as the actual pathname. For example, if a environment variable of <i>.FOO</i> has the value <i>this.is.a.long.name</i>, then the command</p> <pre>fcomp -o .FOO</pre><p>is actually equivalent to the command</p><pre>fcomp -o this.is.a.long.name</pre><p>If you want to prevent the expansion of a pathname which begins with a period, then you can use an alternate form for the pathname, as in:</p><pre>fcomp -o ./.FOO</pre> <h2>BINARY FILES</h2>
<p>In general, fcomp can handle all text files you throw at it, even international text with unusual encodings. However, fcomp is <i>unable</i> to cope elegantly with files which contain the NUL character.</p>
<p>The <i>fcomp</i>(1) program simply prints a warning, and continues, you need to know that it converts NUL characters into an 0x80 value before performing the comparison.</p>
<p>The <i>fmerge</i>(1) program also converts the NUL character to an 0x80 value before merging, after a warning, and any output file will contain this value, rather than the original NUL character.</p>
<p>The <i>fhist</i>(1) program, however, generates a fatal error if any input file contains NUL characters. This is intended to protect your source files for unintentional corruption. Use <b>-BINary</b> for files which absolutely must contain NUL characters. <br/>
</p> <h2>EXIT STATUS</h2>
<p>The <i>fcomp</i> program will exit with a status of 1 on any error. The <i>fcomp</i> program will only exit with a status of 0 if there are no errors.</p> <h2>REFERENCES</h2>
<p>This program is based on the algorithm in</p>
<p><i>An O(ND) Difference Algorithm and Its Variations</i>, Eugene W. Myers, TR 85‐6, 10‐April‐1985, Department of Computer Science, The University of Arizona, Tuscon, Arizona 85721.</p><p>See also:</p><p><i>A File Comparison Program</i>, Webb Miller and Eugene W. Myers, Software Practice and Experience, Volume 15, No. 11, November 1985.</p> <h2>COPYRIGHT</h2>
<p>fcomp version 1.21.D001 <br/> Copyright (C) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2008, 2009, 2010, 2012 Peter Miller; <br/>
</p>
<p>This program is derived from a work <br/> Copyright (C) 1990 David I. Bell.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;. <br/>
</p> <h2>AUTHORS</h2>
<table> <tr> <td>Peter Miller</td> <td style="text-align: right;">Web:</td> <td>http://miller.emu.id.au/pmiller/</td> </tr> <tr> <td>/\/\*</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr> <tr> <td>David I. Bell</td> <td style="text-align: right;">Web:</td> <td>http://www.canb.auug.org.au/~dbell</td> </tr> <tr> <td></td> <td style="text-align: right;">E‐Mail:</td> <td>dbell@canb.auug.org.au</td> </tr>
</table>
