---

title: "rlog(1)"
name: "rlog"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rlog/"
description: "rlog – print log messages and other information about RCS files"
---

<p>rlog – print log messages and other information about RCS files</p> <h2>SYNOPSIS</h2>
<pre><code>rlog [ options ] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>rlog</b> prints information about RCS files.</p>
<p>Filenames matching an RCS suffix denote RCS files; all others denote working files. Names are paired as explained in <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1).</p>
<p><b>rlog</b> prints the following information for each RCS file: RCS file name, working file name, head (i.e., the number of the latest revision on the trunk), default branch, access list, locks, symbolic names, suffix, total number of revisions, number of revisions selected for printing, and descriptive text. This is followed by entries for the selected revisions in reverse chronological order for each branch. For each revision, <b>rlog</b> prints revision number, author, date/time, state, number of lines added/deleted (with respect to the previous revision), locker of the revision (if any), and log message. All times are displayed in Coordinated Universal Time (UTC) by default; this can be overridden with <b>-z</b>. Without options, <b>rlog</b> prints complete information. The options below restrict this output.</p>
<dl> 
<dt><b>-L</b></dt> 
<dd>Ignore RCS files that have no locks set. This is convenient in combination with <b>-h</b>, <b>-l</b>, and <b>-R</b>.</dd> 
<dt><b>-R</b></dt> 
<dd>Print only the name of the RCS file. This is convenient for translating a working file name into an RCS file name.</dd> 
<dt><b>-h</b></dt> 
<dd>Print only the RCS file name, working file name, head, default branch, access list, locks, symbolic names, and suffix.</dd> 
<dt><b>-t</b></dt> 
<dd>Print the same as <b>-h</b>, plus the descriptive text.</dd> 
<dt><b>-N</b></dt> 
<dd>Do not print the symbolic names.</dd> 
<dt><b>-b</b></dt> 
<dd>Print information about the revisions on the default branch, normally the highest branch on the trunk.</dd> 
<dt><b>-d</b><i>dates</i></dt> 
<dd>Print information about revisions with a checkin date/time in the ranges given by the semicolon-separated list of <i>dates</i>. A range of the form <i>d1</i><b>&lt;</b><i>d2</i> or <i>d2</i><b>&gt;</b><i>d1</i> selects the revisions that were deposited between <i>d1</i> and <i>d2</i> exclusive. A range of the form <b>&lt;</b><i>d</i> or <i>d</i><b>&gt;</b> selects all revisions earlier than <i>d</i>. A range of the form <i>d</i><b>&lt;</b> or <b>&gt;</b><i>d</i> selects all revisions dated later than <i>d</i>. If <b>&lt;</b> or <b>&gt;</b> is followed by <b>=</b> then the ranges are inclusive, not exclusive. A range of the form <i>d</i> selects the single, latest revision dated <i>d</i> or earlier. The date/time strings <i>d</i>, <i>d1</i>, and <i>d2</i> are in the free format explained in <b><a href="/docs/linux/man/1-co/">co</a></b>(1). Quoting is normally necessary, especially for <b>&lt;</b> and <b>&gt;</b>. Note that the separator is a semicolon.</dd> 
<dt><b>-l</b>[<i>lockers</i>]</dt> 
<dd>Print information about locked revisions only. In addition, if the comma-separated list <i>lockers</i> of login names is given, ignore all locks other than those held by the <i>lockers</i>. For example, <b>rlog -L -R -lwft RCS/*</b> prints the name of RCS files locked by the user <b>wft</b>.</dd> 
<dt><b>-r</b>[<i>revisions</i>]</dt> 
<dd>prints information about revisions given in the comma-separated list <i>revisions</i> of revisions and ranges. A range <i>rev1</i><b>:</b><i>rev2</i> means revisions <i>rev1</i> to <i>rev2</i> on the same branch, <b>:</b><i>rev</i> means revisions from the beginning of the branch up to and including <i>rev</i>, and <i>rev</i><b>:</b> means revisions starting with <i>rev</i> to the end of the branch containing <i>rev</i>. An argument that is a branch means all revisions on that branch. A range of branches means all revisions on the branches in that range. A branch followed by a <b>.</b> means the latest revision in that branch. A bare <b>-r</b> with no <i>revisions</i> means the latest revision on the default branch, normally the trunk.</dd> 
<dt><b>-s</b><i>states</i></dt> 
<dd>prints information about revisions whose state attributes match one of the states given in the comma-separated list <i>states</i>.</dd> 
<dt><b>-w</b>[<i>logins</i>]</dt> 
<dd>prints information about revisions checked in by users with login names appearing in the comma-separated list <i>logins</i>. If <i>logins</i> is omitted, the user's login is assumed.</dd> 
<dt><b>-q</b></dt> 
<dd>This option has no effect; it is provided for consistency with other commands.</dd> 
<dt><b>-T</b></dt> 
<dd>This option has no effect; it is present for compatibility with other RCS commands.</dd> 
<dt><b>-V</b></dt> 
<dd>Print RCS's version number.</dd> 
<dt><b>-V</b><i>n</i></dt> 
<dd>Emulate RCS version <i>n</i> when generating logs. See <b><a href="/docs/linux/man/1-co/">co</a></b>(1) for more.</dd> 
<dt><b>-x</b><i>suffixes</i></dt> 
<dd>Use <i>suffixes</i> to characterize RCS files. See <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1) for details.</dd>
</dl>
<p><b>rlog</b> prints the intersection of the revisions selected with the options <b>-d</b>, <b>-l</b>, <b>-s</b>, and <b>-w</b>, intersected with the union of the revisions selected by <b>-b</b> and <b>-r</b>.</p>
<dl> 
<dt><b>-z</b><i>zone</i></dt> 
<dd>specifies the date output format, and specifies the default time zone for <i>date</i> in the <b>-d</b><i>dates</i> option. The <i>zone</i> should be empty, a numeric UTC offset, or the special string <b>LT</b> for local time. The default is an empty <i>zone</i>, which uses the traditional RCS format of UTC without any time zone indication and with slashes separating the parts of the date; otherwise, times are output in ISO 8601 format with time zone indication. For example, if local time is January 11, 1990, 8pm Pacific Standard Time, eight hours west of UTC, then the time is output as follows:</dd>
</dl>  <pre><i>option</i>	<i>time output</i>
<b>-z</b>	<b>1990/01/12 04:00:00</b>	<i>(default)</i>
<b>-zLT</b>	<b>1990-01-11 20:00:00-08</b>
<b>-z+05:30</b>	<b>1990-01-12 09:30:00+05:30</b>
</pre> <h2>EXAMPLES</h2>
<pre><b>    rlog  -L  -R  RCS/*</b>
<b>    rlog  -L  -h  RCS/*</b>
<b>    rlog  -L  -l  RCS/*</b>
<b>    rlog  RCS/*</b></pre>
<p>The first command prints the names of all RCS files in the subdirectory <b>RCS</b> that have locks. The second command prints the headers of those files, and the third prints the headers plus the log messages of the locked revisions. The last command prints complete information.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RCSINIT</b></dt> 
<dd>Options prepended to the argument list, separated by spaces. A backslash escapes spaces within an option. The <b>RCSINIT</b> options are prepended to the argument lists of most RCS commands. Useful <b>RCSINIT</b> options include <b>-q</b>, <b>-V</b>, <b>-x</b>, and <b>-z</b>.</dd> 
<dt><b>RCS_MEM_LIMIT</b></dt> 
<dd>Normally, for speed, commands either memory map or copy into memory the RCS file if its size is less than the <i>memory-limit</i>, currently defaulting to ``unlimited''. Otherwise (or if the initially-tried speedy ways fail), the commands fall back to using standard i/o routines. You can adjust the memory limit by setting <b>RCS_MEM_LIMIT</b> to a numeric value <i>lim</i> (measured in kilobytes). An empty value is silently ignored. As a side effect, specifying <b>RCS_MEM_LIMIT</b> inhibits fall-back to slower routines.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Name of the temporary directory. If not set, the environment variables <b>TMP</b> and <b>TEMP</b> are inspected instead and the first value found is taken; if none of them are set, a host-dependent default is used, typically <b>/tmp</b>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The exit status is zero if and only if all operations were successful.</p> <h2>IDENTIFICATION</h2>
<p>Author: Walter F. Tichy. <br/> Manual Page Revision: 5.10.1; Release Date: 2026-07-14. <br/> Copyright © 2010-2022 Thien-Thi Nguyen. <br/> Copyright © 1990, 1991, 1992, 1993, 1994, 1995 Paul Eggert. <br/> Copyright © 1982, 1988, 1989 Walter F. Tichy.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ci/">ci</a></b>(1), <b><a href="/docs/linux/man/1-co/">co</a></b>(1), <b><a href="/docs/linux/man/1-ident/">ident</a></b>(1), <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1), <b><a href="/docs/linux/man/1-rcsdiff/">rcsdiff</a></b>(1), <b><a href="/docs/linux/man/1-rcsmerge/">rcsmerge</a></b>(1), <b><a href="/docs/linux/man/5-rcsfile/">rcsfile</a></b>(5).</p>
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
<p>The separator for revision ranges in the <b>-r</b> option used to be <b>-</b> instead of <b>:</b>, but this leads to confusion when symbolic names contain <b>-</b>. For backwards compatibility <b>rlog -r</b> still supports the old <b>-</b> separator, but it warns about this obsolete use.</p>
