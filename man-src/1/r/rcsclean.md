---

title: "rcsclean(1)"
name: "rcsclean"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcsclean/"
description: "rcsclean – clean up working files"
---

<p>rcsclean – clean up working files</p> <h2>SYNOPSIS</h2>
<pre><code>rcsclean [options] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rcsclean</b> removes files that are not being worked on. <b>rcsclean -u</b> also unlocks and removes files that are being worked on but have not changed.</p>
<p>For each <i>file</i> given, <b>rcsclean</b> compares the working file and a revision in the corresponding RCS file. If it finds a difference, it does nothing. Otherwise, it first unlocks the revision if the <b>-u</b> option is given, and then removes the working file unless the working file is writable and the revision is locked. It logs its actions by outputting the corresponding <b>rcs -u</b> and <b>rm -f</b> commands on the standard output.</p>
<p>Files are paired as explained in <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1). If no <i>file</i> is given, all working files in the current directory are cleaned. Filenames matching an RCS suffix denote RCS files; all others denote working files.</p>
<p>The number of the revision to which the working file is compared may be attached to any of the options <b>-n</b>, <b>-q</b>, <b>-r</b>, or <b>-u</b>. If no revision number is specified, then if the <b>-u</b> option is given and the caller has one revision locked, <b>rcsclean</b> uses that revision; otherwise <b>rcsclean</b> uses the latest revision on the default branch, normally the root.</p>
<p><b>rcsclean</b> is useful for <b>clean</b> targets in makefiles. See also <b><a href="/docs/linux/man/1-rcsdiff/">rcsdiff</a></b>(1), which prints out the differences, and <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1), which normally reverts to the previous revision if a file was not changed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b><i>subst</i></dt> 
<dd>Use <i>subst</i> style keyword substitution when retrieving the revision for comparison. See <b><a href="/docs/linux/man/1-co/">co</a></b>(1) for details.</dd> 
<dt><b>-n</b>[<i>rev</i>]</dt> 
<dd>Do not actually remove any files or unlock any revisions. Using this option will tell you what <b>rcsclean</b> would do without actually doing it.</dd> 
<dt><b>-q</b>[<i>rev</i>]</dt> 
<dd>Do not log the actions taken on standard output.</dd> 
<dt><b>-r</b>[<i>rev</i>]</dt> 
<dd>This option has no effect other than specifying the revision for comparison.</dd> 
<dt><b>-T</b></dt> 
<dd>Preserve the modification time on the RCS file even if the RCS file changes because a lock is removed. This option can suppress extensive recompilation caused by a <b><a href="/docs/linux/man/1-make/">make</a></b>(1) dependency of some other copy of the working file on the RCS file. Use this option with care; it can suppress recompilation even when it is needed, i.e. when the lock removal would mean a change to keyword strings in the other working file.</dd> 
<dt><b>-u</b>[<i>rev</i>]</dt> 
<dd>Unlock the revision if it is locked and no difference is found.</dd> 
<dt><b>-V</b></dt> 
<dd>Print RCS's version number.</dd> 
<dt><b>-V</b><i>n</i></dt> 
<dd>Emulate RCS version <i>n</i>. See <b><a href="/docs/linux/man/1-co/">co</a></b>(1) for details.</dd> 
<dt><b>-x</b><i>suffixes</i></dt> 
<dd>Use <i>suffixes</i> to characterize RCS files. See <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1) for details.</dd> 
<dt><b>-z</b><i>zone</i></dt> 
<dd>Use <i>zone</i> as the time zone for keyword substitution; see <b><a href="/docs/linux/man/1-co/">co</a></b>(1) for details.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>rcsclean *.c *.h</b></p>
<p>removes all working files ending in <b>.c</b> or <b>.h</b> that were not changed since their checkout.</p>

<p><b>rcsclean</b></p>
<p>removes all working files in the current directory that were not changed since their checkout.</p> <h2>FILES</h2>
<p><b>rcsclean</b> accesses files much as <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1) does.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RCSINIT</b></dt> 
<dd>Options prepended to the argument list, separated by spaces. A backslash escapes spaces within an option. The <b>RCSINIT</b> options are prepended to the argument lists of most RCS commands. Useful <b>RCSINIT</b> options include <b>-q</b>, <b>-V</b>, <b>-x</b>, and <b>-z</b>.</dd> 
<dt><b>RCS_MEM_LIMIT</b></dt> 
<dd>Normally, for speed, commands either memory map or copy into memory the RCS file if its size is less than the <i>memory-limit</i>, currently defaulting to ``unlimited''. Otherwise (or if the initially-tried speedy ways fail), the commands fall back to using standard i/o routines. You can adjust the memory limit by setting <b>RCS_MEM_LIMIT</b> to a numeric value <i>lim</i> (measured in kilobytes). An empty value is silently ignored. As a side effect, specifying <b>RCS_MEM_LIMIT</b> inhibits fall-back to slower routines.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Name of the temporary directory. If not set, the environment variables <b>TMP</b> and <b>TEMP</b> are inspected instead and the first value found is taken; if none of them are set, a host-dependent default is used, typically <b>/tmp</b>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The exit status is zero if and only if all operations were successful. Missing working files and RCS files are silently ignored.</p> <h2>IDENTIFICATION</h2>
<p>Author: Walter F. Tichy. <br/> Manual Page Revision: 5.10.1; Release Date: 2026-07-14. <br/> Copyright © 2010-2022 Thien-Thi Nguyen. <br/> Copyright © 1990, 1991, 1992, 1993 Paul Eggert. <br/> Copyright © 1982, 1988, 1989 Walter F. Tichy.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ci/">ci</a></b>(1), <b><a href="/docs/linux/man/1-co/">co</a></b>(1), <b><a href="/docs/linux/man/1-ident/">ident</a></b>(1), <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1), <b><a href="/docs/linux/man/1-rcsdiff/">rcsdiff</a></b>(1), <b><a href="/docs/linux/man/1-rcsmerge/">rcsmerge</a></b>(1), <b><a href="/docs/linux/man/1-rlog/">rlog</a></b>(1), <b><a href="/docs/linux/man/5-rcsfile/">rcsfile</a></b>(5).</p>
<p>Walter F. Tichy, RCS--A System for Version Control, <i>Software--Practice &amp; Experience</i> <b>15</b>, 7 (July 1985), 637-654.</p>
<p>The full documentation for RCS is maintained as a Texinfo manual. If the <b><a href="/docs/linux/man/1-info/">info</a></b>(1) and RCS programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info rcs</b></dd>
</dl>
<p>should give you access to the complete manual. Additionally, the RCS homepage:</p>
<dl> 
 
<dd><b>http://www.gnu.org/software/rcs/</b></dd>
</dl>
<p>has news and links to the latest release, development site, etc.</p> <h2>BUGS</h2>
<p>At least one <i>file</i> must be given in older Unix versions that do not provide the needed directory scanning operations.</p>
