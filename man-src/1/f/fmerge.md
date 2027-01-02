---
title: "fmerge(1)"
name: "fmerge"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fmerge/"
description: "fmerge – merge files"
---

<p>fmerge – merge files</p> <h2>SYNOPSIS</h2>
<p>fmerge [ option... ] basefile fileA fileB</p><p>fmerge -Help</p><p>fmerge -VERSion</p><h2>DESCRIPTION</h2>
<p>The <i>fmerge</i> program is used to compare the changes between two different descendants of a base file, and creates an output file which contains both sets of changes. This is useful when two users both take the same version of a file and make independent edits to it, and then later want to create a file which contains both sets of edits. In such a use, the original file that both sets of edits is derived from is called the <i>base file</i>. The two files containing the edits are called <i>file A</i> and <i>file B</i>.</p>
<p>The command:</p>
<p>fmerge basefile fileA fileB -o outputfile</p><p>produces the output file which contains the edits contained in <i>file A</i> and <i>file B</i>, based on the <i>base file .</i> If the <b>-Output</b> option was not used, or if no outputfile is specified, then the merged lines are typed to the standard output. The order of specifying <i>file A and</i> <i>file B</i> is usually unimportant.</p><p>The <i>fmerge</i> program can also be used to remove earlier edits made to a module. To do this, make the version containing the edits you want to delete be the basefile. Make the version previous to the edit you want deleted be file A. Finally, make the most recent version of the file which contains the other edits (including the one you want deleted) be file B. Then the result of merging will be the newest version of the module minus the changes made by the edit you wanted removed. For example, if three successive versions of some module have the names <i>edit10</i>, <i>edit11</i> and <i>edit12</i>, and you want the changes done by <i>edit11</i> to be undone, but still want the changes done by <i>edit12</i>, then you use the command:</p>
<p>fmerge edit11 edit10 edit12 -o outputfile</p>
<p>While merging the two sets of edits, fmerge may discover conflicts. A conflict occurs when the same line of the base file is changed by both of the two sets of edits. The change can be due to new lines being inserted, lines being deleted, or both. When conflicts occur, the output file contains conflict identification lines, which are lines containing the string <i>'/−/−/−/'</i>. These lines indicate the region where the two sets of edits are incompatible. You must then edit the output file and remove these lines, and in addition correct the conflicts manually in order to produce the correct result.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<dl> 
<dt><b>-Conflicts</b> [ <i>conflictfile</i> ]</dt> 
<dd></dd>
</dl>
<p>Since conflicts due to deletions are invisible in the output file, and inserts do not specify which of the two edits inserted the lines, there is an alternative output format from the <i>fmerge</i> program. This output format describes what happens to each line of the base file, so that conflicts are easier to detect and fix. The command:</p><p>fmerge basefile fileA fileB -c conflictfile</p><p>produces the file describing the results of the merge in detail. If the <b>-Conflicts</b> option is specified without any conflictfile name, then the conflicts are send to the standard output.</p><p>If there are conflicts, and the <b>-Conflicts</b> options is not specified, the <i>fmerge</i> program will exit with a status of 1.</p>
<p>The conflict file contains lines which contain three characters and then some text. The first three characters describe what is happening to the base file at that point. These characters are the following:</p> <dl> 
<dt>IA</dt> 
<dd>This line was inserted by file A.</dd> 
<dt>DA</dt> 
<dd>This line was deleted by file A.</dd> 
<dt>IB</dt> 
<dd>This line was inserted by file B.</dd> 
<dt>DB</dt> 
<dd>This line was deleted by file B.</dd> 
<dt>&lt;blanks&gt;</dt> 
<dd>This line is unchanged.</dd> 
<dt>X</dt> 
<dd>This is a conflict identification line.</dd> 
<dt>U</dt> 
<dd>There are unspecified unchanged lines here.</dd>
</dl> <p>Each set of conflicts is flagged by three identification lines. The first line indicates the beginning of the conflict, and specifies the line numbers for the base file and two divergent files. The second conflict identification line separates lines changed by file A from lines changed by file B. The third conflict identification indicates the end of the conflict.</p>
<p>You can edit this conflict file to remove the conflicts. This involves deleting the conflict identification lines, and changing the conflicting lines as necessary to fix the conflict. While doing this, remember to leave three blank characters at the front of any new lines you insert while correcting the conflicts. When you are done, there should be no lines which begin with an 'X' in the file. All other lines can remain. Then you can use the command:</p>
<p>fmerge conflictfile -o outputfile</p><p>to create the new output file which has the desired data. Once again, if no <i>-Output</i> option or outputfile is used, the output is send to the standard output.</p>
<dl> 
<dt><b>-Unchanged</b> <i>number</i></dt> 
<dd></dd>
</dl>
<p>Besides physical conflicts, there can be logical conflicts. These are changes made to different lines in the base file such that the program is no longer correct. Such conflicts cannot be detected by a program, and so these must be checked manually. In order to make this process easier, the <b>-Unchanged</b> option can be used to reduce the size of the conflict file to only include regions near changed lines. This file can then be examined in order to detect possible logical conflicts. As an example, the command:</p><p>fmerge basefile fileA fileB -c -u 3</p><p>will send to the standard output all changes made by either sets of edits, with only three unchanged lines surrounding each edit.</p><p>When using the <b>-Unchanged</b> option, the conflict file will contain lines starting with 'U'. These represent unchanged lines, and the number following the letter is the number of unchanged lines. The resulting conflict file cannot be read to produce an output file because of the missing lines. If this is attempted, an error will be generated.</p>
<p>It is possible to use both <b>-Output</b> and <b>-Conflicts</b> in the same command. Thus you can produce the output file which you hope is correct, and also produce the conflict file which you can use to check for logical conflicts.</p> <dl> 
<dt><b>-Verbose</b> [ <i>number</i> ]</dt> 
<dd></dd>
</dl>
<p>This option can be specified with any other action, and outputs status information about the progress of the action. This is useful for debugging of problems, or just for amusement when the system is slow or a large file is being processed. It accepts a numeric argument to indicate the verbosity for output. The levels are as follows:</p><dl> 
<dt>0</dt> 
<dd>No output at all (except for errors).</dd> 
<dt>1</dt> 
<dd>Single‐line output describing action (default).</dd> 
<dt>2</dt> 
<dd>Detailed status as action proceeds.</dd>
</dl> <dl> 
<dt><b>-Failures</b> <i>number</i></dt> 
<dd>This option restricts the number of physical conflicts that are allowed before failing. This is used if you are not interested in the results if there are too many conflicts.</dd> 
<dt><b>-Help</b></dt> 
<dd>Give some help on how to use the <i>fmerge</i> program.</dd> 
<dt><b>-Ignore</b></dt> 
<dd>Ignore all conflicts.</dd> 
<dt><b>-Ignore_Identical_Conflicts</b></dt> 
<dd>The option may be used to suppress conflicts which make identical deletes, or identical inserts, or identical changes. This is often desirable when merging two source code branches.</dd> 
<dt><b>-VERSion</b></dt> 
<dd>Show what version of <i>fmerge</i> is running.</dd>
</dl>
<p>All options may be abbreviated; the abbreviation is documented as the upper case letters, all lower case letters and underscores (_) are optional. You must use consecutive sequences of optional letters.</p>
<p>All options are case insensitive, you may type them in upper case or lower case or a combination of both, case is not important.</p>
<p>For example: the arguments &quot;-help, &quot;-HELP&quot; and &quot;-h&quot; are all interpreted to mean the <b>-Help</b> option. The argument &quot;-hlp&quot; will not be understood, because consecutive optional characters were not supplied.</p>
<p>Options and other command line arguments may be mixed arbitrarily on the command line. <br/>
</p>
<p>The GNU long option names are understood. Since all option names for <i>fmerge</i> are long, this means ignoring the extra leading '-'. The &quot;<b>-</b><i>option</i><b>=</b><i>value</i>&quot; convention is also understood. <br/>
</p> <h2>FILE NAME EXPANSION</h2>
<p>As a convenience, if a pathname begins with a period and a environment variable exists with that name, then the value of the environment variable will be used as the actual pathname. For example, if a environment variable of <i>.FOO</i> has the value <i>this.is.a.long.name</i>, then the command</p> <pre>fmerge -o .FOO</pre><p>is actually equivalent to the command</p><pre>fmerge -o this.is.a.long.name</pre><p>If you want to prevent the expansion of a pathname which begins with a period, then you can use an alternate form for the pathname, as in:</p><pre>fmerge -o ./.FOO</pre> <h2>BINARY FILES</h2>
<p>In general, fmerge can handle all text files you throw at it, even international text with unusual encodings. However, fmerge is <i>unable</i> to cope elegantly with files which contain the NUL character.</p>
<p>The <i>fcomp</i>(1) program simply prints a warning, and continues, you need to know that it converts NUL characters into an 0x80 value before performing the comparison.</p>
<p>The <i>fmerge</i>(1) program also converts the NUL character to an 0x80 value before merging, after a warning, and any output file will contain this value, rather than the original NUL character.</p>
<p>The <i>fhist</i>(1) program, however, generates a fatal error if any input file contains NUL characters. This is intended to protect your source files for unintentional corruption. Use <b>-BINary</b> for files which absolutely must contain NUL characters. <br/>
</p> <h2>EXIT STATUS</h2>
<p>The <i>fmerge</i> program will exit with a status of 1 on any error. The <i>fmerge</i> program will only exit with a status of 0 if there are no errors.</p> <h2>REFERENCES</h2>
<p>This program is based on the algorithm in</p>
<p><i>An O(ND) Difference Algorithm and Its Variations</i>, Eugene W. Myers, TR 85‐6, 10‐April‐1985, Department of Computer Science, The University of Arizona, Tuscon, Arizona 85721.</p><p>See also:</p><p><i>A File Comparison Program</i>, Webb Miller and Eugene W. Myers, Software Practice and Experience, Volume 15, No. 11, November 1985.</p> <h2>COPYRIGHT</h2>
<p>fmerge version 1.21.D001 <br/> Copyright (C) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2008, 2009, 2010, 2012 Peter Miller; <br/>
</p>
<p>This program is derived from a work <br/> Copyright (C) 1990 David I. Bell.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;. <br/>
</p> <h2>AUTHORS</h2>
<table> <tr> <td>Peter Miller</td> <td style="text-align: right;">Web:</td> <td>http://miller.emu.id.au/pmiller/</td> </tr> <tr> <td>/\/\*</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr> <tr> <td>David I. Bell</td> <td style="text-align: right;">Web:</td> <td>http://www.canb.auug.org.au/~dbell</td> </tr> <tr> <td></td> <td style="text-align: right;">E‐Mail:</td> <td>dbell@canb.auug.org.au</td> </tr>
</table>
