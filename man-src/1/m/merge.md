---

title: "merge(1)"
name: "merge"
section: "1"
letter: "m"
url: "/docs/linux/man/1-merge/"
description: "merge – three-way file merge"
---

<p>merge – three-way file merge</p> <h2>SYNOPSIS</h2>
<pre><code>merge [ options ] file1 file2 file3</code></pre><h2>DESCRIPTION</h2>
<p><b>merge</b> incorporates all changes that lead from <i>file2</i> to <i>file3</i> into <i>file1</i>. The result ordinarily goes into <i>file1</i>. <b>merge</b> is useful for combining separate changes to an original. Suppose <i>file2</i> is the original, and both <i>file1</i> and <i>file3</i> are modifications of <i>file2</i>. Then <b>merge</b> combines both changes.</p>
<p>A conflict occurs if both <i>file1</i> and <i>file3</i> have changes in a common segment of lines. If a conflict is found, <b>merge</b> normally outputs a warning and brackets the conflict with <b>&lt;&lt;&lt;&lt;&lt;&lt;&lt;</b> and <b>&gt;&gt;&gt;&gt;&gt;&gt;&gt;</b> lines. A typical conflict will look like this:</p>
 <pre><b>&lt;&lt;&lt;&lt;&lt;&lt;&lt;</b><i> file A</i>
<i>lines in file A</i>
<b>=======</b>
<i>lines in file B</i>
<b>&gt;&gt;&gt;&gt;&gt;&gt;&gt;</b><i> file B</i></pre> 
<p>If there are conflicts, the user should edit the result and delete one of the alternatives.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>Output conflicts using the <b>-A</b> style of <b><a href="/docs/linux/man/1-diff3/">diff3</a></b>(1), if supported by <b>diff3</b>. This merges all changes leading from <i>file2</i> to <i>file3</i> into <i>file1</i>, and generates the most verbose output.</dd> 
<dt><b>-E</b>, <b>-e</b></dt> 
<dd>These options specify conflict styles that generate less information than <b>-A</b>. See <b><a href="/docs/linux/man/1-diff3/">diff3</a></b>(1) for details. The default is <b>-E</b>. With <b>-e</b>, <b>merge</b> does not warn about conflicts.</dd> 
<dt><b>-L</b><i> label</i></dt> 
<dd>This option may be given up to three times, and specifies labels to be used in place of the corresponding file names in conflict reports. That is, <b>merge -L x -L y -L z a b c</b> generates output that looks like it came from files <b>x</b>, <b>y</b> and <b>z</b> instead of from files <b>a</b>, <b>b</b> and <b>c</b>.</dd> 
<dt><b>-p</b></dt> 
<dd>Send results to standard output instead of overwriting <i>file1</i>.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet; do not warn about conflicts.</dd> 
<dt><b>-V</b></dt> 
<dd>Print RCS's version number.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 for no conflicts, 1 for some conflicts, 2 for trouble.</p> <h2>IDENTIFICATION</h2>
<p>Author: Walter F. Tichy. <br/> Manual Page Revision: 5.10.1; Release Date: 2026-07-14. <br/> Copyright © 2010-2022 Thien-Thi Nguyen. <br/> Copyright © 1990, 1991, 1992, 1993, 1994, 1995 Paul Eggert. <br/> Copyright © 1982, 1988, 1989 Walter F. Tichy.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-diff3/">diff3</a></b>(1), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-rcsmerge/">rcsmerge</a></b>(1), <b><a href="/docs/linux/man/1-co/">co</a></b>(1).</p>
<p>The full documentation for RCS is maintained as a Texinfo manual. If the <b><a href="/docs/linux/man/1-info/">info</a></b>(1) and RCS programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info rcs</b></dd>
</dl>
<p>should give you access to the complete manual. Additionally, the RCS homepage:</p>
<dl> 
 
<dd><b>http://www.gnu.org/software/rcs/</b></dd>
</dl>
<p>has news and links to the latest release, development site, etc.</p> <h2>BUGS</h2>
<p>It normally does not make sense to merge binary files as if they were text, but <b>merge</b> tries to do it anyway.</p>
