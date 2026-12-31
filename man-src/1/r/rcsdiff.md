---

title: "rcsdiff(1)"
name: "rcsdiff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcsdiff/"
description: "rcsdiff – compare RCS revisions"
---

<p>rcsdiff – compare RCS revisions</p> <h2>SYNOPSIS</h2>
<pre><code>rcsdiff [ -ksubst ] [ -q ] [ -rrev1 [ -rrev2 ] ] [ -T ] [ -V[n] ] [ -xsuffixes ] [ -zzone ] [ diff options ] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>rcsdiff</b> runs <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) to compare two revisions of each RCS file given.</p>
<p>Filenames matching an RCS suffix denote RCS files; all others denote working files. Names are paired as explained in <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1).</p>
<p>The option <b>-q</b> suppresses diagnostic output. Zero, one, or two revisions may be specified with <b>-r</b>. The option <b>-k</b><i>subst</i> affects keyword substitution when extracting revisions, as described in <b><a href="/docs/linux/man/1-co/">co</a></b>(1); for example, <b>-kk -r1.1 -r1.2</b> ignores differences in keyword values when comparing revisions <b>1.1</b> and <b>1.2</b>. To avoid excess output from locker name substitution, <b>-kkvl</b> is assumed if (1) at most one revision option is given, (2) no <b>-k</b> option is given, (3) <b>-kkv</b> is the default keyword substitution, and (4) the working file's mode would be produced by <b>co -l</b>. See <b><a href="/docs/linux/man/1-co/">co</a></b>(1) for details about <b>-T</b>, <b>-V</b>, <b>-x</b> and <b>-z</b>. Otherwise, all options of <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) that apply to regular files are accepted, with the same meaning as for <b>diff</b>.</p>
<p>If both <i>rev1</i> and <i>rev2</i> are omitted, <b>rcsdiff</b> compares the latest revision on the default branch (by default the trunk) with the contents of the corresponding working file. This is useful for determining what you changed since the last checkin.</p>
<p>If <i>rev1</i> is given, but <i>rev2</i> is omitted, <b>rcsdiff</b> compares revision <i>rev1</i> of the RCS file with the contents of the corresponding working file.</p>
<p>If both <i>rev1</i> and <i>rev2</i> are given, <b>rcsdiff</b> compares revisions <i>rev1</i> and <i>rev2</i> of the RCS file.</p>
<p>Both <i>rev1</i> and <i>rev2</i> may be given numerically or symbolically.</p> <h2>EXAMPLE</h2>
<p>The command</p>
<p><b> rcsdiff f.c</b></p>
<p>compares the latest revision on the default branch of the RCS file to the contents of the working file <b>f.c</b>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RCSINIT</b></dt> 
<dd>Options prepended to the argument list, separated by spaces. A backslash escapes spaces within an option. The <b>RCSINIT</b> options are prepended to the argument lists of most RCS commands. Useful <b>RCSINIT</b> options include <b>-q</b>, <b>-V</b>, <b>-x</b>, and <b>-z</b>.</dd> 
<dt><b>RCS_MEM_LIMIT</b></dt> 
<dd>Normally, for speed, commands either memory map or copy into memory the RCS file if its size is less than the <i>memory-limit</i>, currently defaulting to ``unlimited''. Otherwise (or if the initially-tried speedy ways fail), the commands fall back to using standard i/o routines. You can adjust the memory limit by setting <b>RCS_MEM_LIMIT</b> to a numeric value <i>lim</i> (measured in kilobytes). An empty value is silently ignored. As a side effect, specifying <b>RCS_MEM_LIMIT</b> inhibits fall-back to slower routines.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Name of the temporary directory. If not set, the environment variables <b>TMP</b> and <b>TEMP</b> are inspected instead and the first value found is taken; if none of them are set, a host-dependent default is used, typically <b>/tmp</b>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 for no differences during any comparison, 1 for some differences, 2 for trouble.</p> <h2>IDENTIFICATION</h2>
<p>Author: Walter F. Tichy. <br/> Manual Page Revision: 5.10.1; Release Date: 2026-07-14. <br/> Copyright © 2010-2022 Thien-Thi Nguyen. <br/> Copyright © 1990, 1991, 1992, 1993 Paul Eggert. <br/> Copyright © 1982, 1988, 1989 Walter F. Tichy.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ci/">ci</a></b>(1), <b><a href="/docs/linux/man/1-co/">co</a></b>(1), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-ident/">ident</a></b>(1), <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1), <b><a href="/docs/linux/man/1-rcsmerge/">rcsmerge</a></b>(1), <b><a href="/docs/linux/man/1-rlog/">rlog</a></b>(1).</p>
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
