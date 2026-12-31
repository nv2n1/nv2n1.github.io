---

title: "rcsmerge(1)"
name: "rcsmerge"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcsmerge/"
description: "rcsmerge – merge RCS revisions"
---

<p>rcsmerge – merge RCS revisions</p> <h2>SYNOPSIS</h2>
<pre><code>rcsmerge [options] file</code></pre><h2>DESCRIPTION</h2>
<p><b>rcsmerge</b> incorporates the changes between two revisions of an RCS file into the corresponding working file.</p>
<p>Filenames matching an RCS suffix denote RCS files; all others denote working files. Names are paired as explained in <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1).</p>
<p>At least one revision must be specified with one of the options described below, usually <b>-r</b>. At most two revisions may be specified. If only one revision is specified, the latest revision on the default branch (normally the highest branch on the trunk) is assumed for the second revision. Revisions may be specified numerically or symbolically.</p>
<p><b>rcsmerge</b> prints a warning if there are overlaps, and delimits the overlapping regions as explained in <b><a href="/docs/linux/man/1-merge/">merge</a></b>(1). The command is useful for incorporating changes into a checked-out revision.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>Output conflicts using the <b>-A</b> style of <b><a href="/docs/linux/man/1-diff3/">diff3</a></b>(1), if supported by <b>diff3</b>. This merges all changes leading from <i>file2</i> to <i>file3</i> into <i>file1</i>, and generates the most verbose output.</dd> 
<dt><b>-E</b>, <b>-e</b></dt> 
<dd>These options specify conflict styles that generate less information than <b>-A</b>. See <b><a href="/docs/linux/man/1-diff3/">diff3</a></b>(1) for details. The default is <b>-E</b>. With <b>-e</b>, <b>rcsmerge</b> does not warn about conflicts.</dd> 
<dt><b>-k</b><i>subst</i></dt> 
<dd>Use <i>subst</i> style keyword substitution. See <b><a href="/docs/linux/man/1-co/">co</a></b>(1) for details. For example, <b>-kk -r1.1 -r1.2</b> ignores differences in keyword values when merging the changes from <b>1.1</b> to <b>1.2</b>. It normally does not make sense to merge binary files as if they were text, so <b>rcsmerge</b> refuses to merge files if <b>-kb</b> expansion is used.</dd> 
<dt><b>-p</b>[<i>rev</i>]</dt> 
<dd>Send the result to standard output instead of overwriting the working file.</dd> 
<dt><b>-q</b>[<i>rev</i>]</dt> 
<dd>Run quietly; do not print diagnostics.</dd> 
<dt><b>-r</b>[<i>rev</i>]</dt> 
<dd>Merge with respect to revision <i>rev</i>. Here an empty <i>rev</i> stands for the latest revision on the default branch, normally the head.</dd> 
<dt><b>-T</b></dt> 
<dd>This option has no effect; it is present for compatibility with other RCS commands.</dd> 
<dt><b>-V</b></dt> 
<dd>Print RCS's version number.</dd> 
<dt><b>-V</b><i>n</i></dt> 
<dd>Emulate RCS version <i>n</i>. See <b><a href="/docs/linux/man/1-co/">co</a></b>(1) for details.</dd> 
<dt><b>-x</b><i>suffixes</i></dt> 
<dd>Use <i>suffixes</i> to characterize RCS files. See <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1) for details.</dd> 
<dt><b>-z</b><i>zone</i></dt> 
<dd>Use <i>zone</i> as the time zone for keyword substitution. See <b><a href="/docs/linux/man/1-co/">co</a></b>(1) for details.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Suppose you have released revision 2.8 of <b>f.c</b>. Assume furthermore that after you complete an unreleased revision 3.4, you receive updates to release 2.8 from someone else. To combine the updates to 2.8 and your changes between 2.8 and 3.4, put the updates to 2.8 into file f.c and execute</p>
<p><b> rcsmerge -p -r2.8 -r3.4 f.c &gt;f.merged.c</b></p>
<p>Then examine <b>f.merged.c</b>. Alternatively, if you want to save the updates to 2.8 in the RCS file, check them in as revision 2.8.1.1 and execute <b>co -j</b>:</p>
<p><b> ci -r2.8.1.1 f.c</b> <br/> <b> co -r3.4 -j2.8:2.8.1.1 f.c</b></p>
<p>As another example, the following command undoes the changes between revision 2.4 and 2.8 in your currently checked out revision in <b>f.c</b>.</p>
<p><b> rcsmerge -r2.8 -r2.4 f.c</b></p>
<p>Note the order of the arguments, and that <b>f.c</b> will be overwritten.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RCSINIT</b></dt> 
<dd>Options prepended to the argument list, separated by spaces. A backslash escapes spaces within an option. The <b>RCSINIT</b> options are prepended to the argument lists of most RCS commands. Useful <b>RCSINIT</b> options include <b>-q</b>, <b>-V</b>, <b>-x</b>, and <b>-z</b>.</dd> 
<dt><b>RCS_MEM_LIMIT</b></dt> 
<dd>Normally, for speed, commands either memory map or copy into memory the RCS file if its size is less than the <i>memory-limit</i>, currently defaulting to ``unlimited''. Otherwise (or if the initially-tried speedy ways fail), the commands fall back to using standard i/o routines. You can adjust the memory limit by setting <b>RCS_MEM_LIMIT</b> to a numeric value <i>lim</i> (measured in kilobytes). An empty value is silently ignored. As a side effect, specifying <b>RCS_MEM_LIMIT</b> inhibits fall-back to slower routines.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Name of the temporary directory. If not set, the environment variables <b>TMP</b> and <b>TEMP</b> are inspected instead and the first value found is taken; if none of them are set, a host-dependent default is used, typically <b>/tmp</b>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 for no overlaps, 1 for some overlaps, 2 for trouble.</p> <h2>IDENTIFICATION</h2>
<p>Author: Walter F. Tichy. <br/> Manual Page Revision: 5.10.1; Release Date: 2026-07-14. <br/> Copyright © 2010-2022 Thien-Thi Nguyen. <br/> Copyright © 1990, 1991, 1992, 1993, 1994, 1995 Paul Eggert. <br/> Copyright © 1982, 1988, 1989 Walter F. Tichy.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ci/">ci</a></b>(1), <b><a href="/docs/linux/man/1-co/">co</a></b>(1), <b><a href="/docs/linux/man/1-ident/">ident</a></b>(1), <b><a href="/docs/linux/man/1-merge/">merge</a></b>(1), <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1), <b><a href="/docs/linux/man/1-rcsdiff/">rcsdiff</a></b>(1), <b><a href="/docs/linux/man/1-rlog/">rlog</a></b>(1), <b><a href="/docs/linux/man/5-rcsfile/">rcsfile</a></b>(5).</p>
<p>Walter F. Tichy, RCS--A System for Version Control, <i>Software--Practice &amp; Experience</i> <b>15</b>, 7 (July 1985), 637-654.</p>
<p>The full documentation for RCS is maintained as a Texinfo manual. If the <b><a href="/docs/linux/man/1-info/">info</a></b>(1) and RCS programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info rcs</b></dd>
</dl>
<p>should give you access to the complete manual. Additionally, the RCS homepage:</p>
<dl> 
 
<dd><b>http://www.gnu.org/software/rcs/</b></dd>
</dl>
<p>has news and links to the latest release, development site, etc.</p>
