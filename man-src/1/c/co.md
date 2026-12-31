---

title: "co(1)"
name: "co"
section: "1"
letter: "c"
url: "/docs/linux/man/1-co/"
description: "co – check out RCS revisions"
---

<p>co – check out RCS revisions</p> <h2>SYNOPSIS</h2>
<pre><code>co [options] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>co</b> retrieves a revision from each RCS file and stores it into the corresponding working file.</p>
<p>Filenames matching an RCS suffix denote RCS files; all others denote working files. Names are paired as explained in <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1).</p>
<p>Revisions of an RCS file can be checked out locked or unlocked. Locking a revision prevents overlapping updates. A revision checked out for reading or processing (e.g., compiling) need not be locked. A revision checked out for editing and later checkin must normally be locked. Checkout with locking fails if the revision to be checked out is currently locked by another user. (A lock can be broken with <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1).)  Checkout with locking also requires the caller to be on the access list of the RCS file, unless he is the owner of the file or the superuser, or the access list is empty. Checkout without locking is not subject to accesslist restrictions, and is not affected by the presence of locks.</p>
<p>A revision is selected by options for revision or branch number, checkin date/time, author, or state. When the selection options are applied in combination, <b>co</b> retrieves the latest revision that satisfies all of them. If none of the selection options is specified, <b>co</b> retrieves the latest revision on the default branch (normally the trunk, see the <b>-b</b> option of <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1)). A revision or branch number can be attached to any of the options <b>-f</b>, <b>-I</b>, <b>-l</b>, <b>-M</b>, <b>-p</b>, <b>-q</b>, <b>-r</b>, or <b>-u</b>. The options <b>-d</b> (date), <b>-s</b> (state), and <b>-w</b> (author) retrieve from a single branch, the <i>selected</i> branch, which is either specified by one of <b>-f</b>, ..., <b>-u</b>, or the default branch.</p>
<p>A <b>co</b> command applied to an RCS file with no revisions creates a zero-length working file. <b>co</b> always performs keyword substitution (see below).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>[<i>rev</i>]</dt> 
<dd>retrieves the latest revision whose number is less than or equal to <i>rev</i>. If <i>rev</i> indicates a branch rather than a revision, the latest revision on that branch is retrieved. If <i>rev</i> is omitted, the latest revision on the default branch (see the <b>-b</b> option of <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1)) is retrieved. If <i>rev</i> is <b>$</b>, <b>co</b> determines the revision number from keyword values in the working file. Otherwise, a revision is composed of one or more numeric or symbolic fields separated by periods. If <i>rev</i> begins with a period, then the default branch (normally the trunk) is prepended to it. If <i>rev</i> is a branch number followed by a period, then the latest revision on that branch is used. The numeric equivalent of a symbolic field is specified with the <b>-n</b> option of the commands <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1) and <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1).</dd> 
<dt><b>-l</b>[<i>rev</i>]</dt> 
<dd>same as <b>-r</b>, except that it also locks the retrieved revision for the caller.</dd> 
<dt><b>-u</b>[<i>rev</i>]</dt> 
<dd>same as <b>-r</b>, except that it unlocks the retrieved revision if it was locked by the caller. If <i>rev</i> is omitted, <b>-u</b> retrieves the revision locked by the caller, if there is one; otherwise, it retrieves the latest revision on the default branch.</dd> 
<dt><b>-f</b>[<i>rev</i>]</dt> 
<dd>forces the overwriting of the working file; useful in connection with <b>-q</b>. See also <small>FILE MODES</small> below.</dd> 
<dt><b>-kkv</b></dt> 
<dd>Generate keyword strings using the default form, e.g. <b>$Revision: 5.10.1 $</b> for the <b>Revision</b> keyword. A locker's name is inserted in the value of the <b>Header</b>, <b>Id</b>, and <b>Locker</b> keyword strings only as a file is being locked, i.e. by <b>ci -l</b> and <b>co -l</b>. This is the default.</dd> 
<dt><b>-kkvl</b></dt> 
<dd>Like <b>-kkv</b>, except that a locker's name is always inserted if the given revision is currently locked.</dd> 
<dt><b>-kk</b></dt> 
<dd>Generate only keyword names in keyword strings; omit their values. See <small>KEYWORD SUBSTITUTION</small> below. For example, for the <b>Revision</b> keyword, generate the string <b>$Revision$</b> instead of <b>$Revision: 5.10.1 $</b>. This option is useful to ignore differences due to keyword substitution when comparing different revisions of a file. Log messages are inserted after <b>$Log$</b> keywords even if <b>-kk</b> is specified, since this tends to be more useful when merging changes.</dd> 
<dt><b>-ko</b></dt> 
<dd>Generate the old keyword string, present in the working file just before it was checked in. For example, for the <b>Revision</b> keyword, generate the string <b>$Revision: 1.1 $</b> instead of <b>$Revision: 5.10.1 $</b> if that is how the string appeared when the file was checked in. This can be useful for file formats that cannot tolerate any changes to substrings that happen to take the form of keyword strings.</dd> 
<dt><b>-kb</b></dt> 
<dd>Generate a binary image of the old keyword string. This acts like <b>-ko</b>, except it performs all working file input and output in binary mode. This makes little difference on Posix and Unix hosts, but on DOS-like hosts one should use <b>rcs -i -kb</b> to initialize an RCS file intended to be used for binary files. Also, on all hosts, <b><a href="/docs/linux/man/1-rcsmerge/">rcsmerge</a></b>(1) normally refuses to merge files when <b>-kb</b> is in effect.</dd> 
<dt><b>-kv</b></dt> 
<dd>Generate only keyword values for keyword strings. For example, for the <b>Revision</b> keyword, generate the string <b>5.10.1</b> instead of <b>$Revision: 5.10.1 $</b>. This can help generate files in programming languages where it is hard to strip keyword delimiters like <b>$Revision: $</b> from a string. However, further keyword substitution cannot be performed once the keyword names are removed, so this option should be used with care. Because of this danger of losing keywords, this option cannot be combined with <b>-l</b>, and the owner write permission of the working file is turned off; to edit the file later, check it out again without <b>-kv</b>.</dd> 
<dt><b>-p</b>[<i>rev</i>]</dt> 
<dd>prints the retrieved revision on the standard output rather than storing it in the working file. This option is useful when <b>co</b> is part of a pipe.</dd> 
<dt><b>-q</b>[<i>rev</i>]</dt> 
<dd>quiet mode; diagnostics are not printed.</dd> 
<dt><b>-I</b>[<i>rev</i>]</dt> 
<dd>interactive mode; the user is prompted and questioned even if the standard input is not a terminal.</dd> 
<dt><b>-d</b><i>date</i></dt> 
<dd>retrieves the latest revision on the selected branch whose checkin date/time is less than or equal to <i>date</i>. The date and time can be given in free format. The time zone <b>LT</b> stands for local time; other common time zone names are understood. For example, the following <i>date</i>s are equivalent if local time is January 11, 1990, 8pm Pacific Standard Time, eight hours west of Coordinated Universal Time (UTC):</dd>
</dl>  <pre><b>8:00 pm lt</b>
<b>4:00 AM, Jan. 12, 1990</b>	default is UTC
<b>1990-01-12 04:00:00+00</b>	ISO 8601 (UTC)
<b>1990-01-11 20:00:00-08</b>	ISO 8601 (local time)
<b>1990/01/12 04:00:00</b>	traditional RCS format
<b>Thu Jan 11 20:00:00 1990 LT</b>	output of <b>ctime</b>(3) + <b>LT</b>
<b>Thu Jan 11 20:00:00 PST 1990</b>	output of <b>date</b>(1)
<b>Fri Jan 12 04:00:00 GMT 1990</b>
<b>Thu, 11 Jan 1990 20:00:00 -0800</b>	Internet RFC 822
<b>12-January-1990, 04:00 WET</b>
</pre> <p>Most fields in the date and time can be defaulted. The default time zone is normally UTC, but this can be overridden by the <b>-z</b> option. The other defaults are determined in the order year, month, day, hour, minute, and second (most to least significant). At least one of these fields must be provided. For omitted fields that are of higher significance than the highest provided field, the time zone's current values are assumed. For all other omitted fields, the lowest possible values are assumed. For example, without <b>-z</b>, the date <b>20, 10:30</b> defaults to 10:30:00 UTC of the 20th of the UTC time zone's current month and year. The date/time must be quoted if it contains spaces.</p> <dl> 
<dt><b>-M</b>[<i>rev</i>]</dt> 
<dd>Set the modification time on the new working file to be the date of the retrieved revision. Use this option with care; it can confuse <b><a href="/docs/linux/man/1-make/">make</a></b>(1).</dd> 
<dt><b>-s</b><i>state</i></dt> 
<dd>retrieves the latest revision on the selected branch whose state is set to <i>state</i>.</dd> 
<dt><b>-S</b></dt> 
<dd>Enable <i>self-same</i> mode. In this mode, the owner of a lock is unimportant, just that it exists. Effectively, this means the user cannot check out the same revision twice.</dd> 
<dt><b>-T</b></dt> 
<dd>Preserve the modification time on the RCS file even if the RCS file changes because a lock is added or removed. This option can suppress extensive recompilation caused by a <b><a href="/docs/linux/man/1-make/">make</a></b>(1) dependency of some other copy of the working file on the RCS file. Use this option with care; it can suppress recompilation even when it is needed, i.e. when the change of lock would mean a change to keyword strings in the other working file.</dd> 
<dt><b>-w</b>[<i>login</i>]</dt> 
<dd>retrieves the latest revision on the selected branch which was checked in by the user with login name <i>login</i>. If the argument <i>login</i> is omitted, the caller's login is assumed.</dd> 
<dt><b>-j</b><i>joinlist</i></dt> 
<dd>generates a new revision which is the join of the revisions on <i>joinlist</i>. This option is largely obsoleted by <b><a href="/docs/linux/man/1-rcsmerge/">rcsmerge</a></b>(1) but is retained for backwards compatibility.</dd>
</dl> <p>The <i>joinlist</i> is a comma-separated list of pairs of the form <i>rev2</i><b>:</b><i>rev3,</i> where <i>rev2</i> and <i>rev3</i> are (symbolic or numeric) revision numbers. For the initial such pair, <i>rev1</i> denotes the revision selected by the above options <b>-f</b>, ..., <b>-w</b>. For all other pairs, <i>rev1</i> denotes the revision generated by the previous pair. (Thus, the output of one join becomes the input to the next.)</p>
<p>For each pair, <b>co</b> joins revisions <i>rev1</i> and <i>rev3</i> with respect to <i>rev2</i>. This means that all changes that transform <i>rev2</i> into <i>rev1</i> are applied to a copy of <i>rev3</i>. This is particularly useful if <i>rev1</i> and <i>rev3</i> are the ends of two branches that have <i>rev2</i> as a common ancestor. If <i>rev1</i>&lt;<i>rev2</i>&lt;<i>rev3</i> on the same branch, joining generates a new revision which is like <i>rev3,</i> but with all changes that lead from <i>rev1</i> to <i>rev2</i> undone. If changes from <i>rev2</i> to <i>rev1</i> overlap with changes from <i>rev2</i> to <i>rev3,</i> <b>co</b> reports overlaps as described in <b><a href="/docs/linux/man/1-merge/">merge</a></b>(1).</p>
<p>For the initial pair, <i>rev2</i> can be omitted. The default is the common ancestor. If any of the arguments indicate branches, the latest revisions on those branches are assumed. The options <b>-l</b> and <b>-u</b> lock or unlock <i>rev1</i>.</p> <dl> 
<dt><b>-V</b></dt> 
<dd>Print RCS's version number.</dd> 
<dt><b>-V</b><i>n</i></dt> 
<dd>Emulate RCS version <i>n,</i> where <i>n</i> can be <b>3</b>, <b>4</b>, or <b>5</b>. This can be useful when interchanging RCS files with others who are running older versions of RCS. To see which version of RCS your correspondents are running, have them invoke <b>rcs -V</b>; this works with newer versions of RCS. If it doesn't work, have them invoke <b>rlog</b> on an RCS file; if none of the first few lines of output contain the string <b>branch:</b> it is version 3; if the dates' years have just two digits, it is version 4; otherwise, it is version 5. An RCS file generated while emulating version 3 loses its default branch. An RCS revision generated while emulating version 4 or earlier has a time stamp that is off by up to 13 hours. A revision extracted while emulating version 4 or earlier contains abbreviated dates of the form <i>yy</i><b>/</b><i>mm</i><b>/</b><i>dd</i> and can also contain different white space and line prefixes in the substitution for <b>$Log$</b>.</dd> 
<dt><b>-x</b><i>suffixes</i></dt> 
<dd>Use <i>suffixes</i> to characterize RCS files. See <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1) for details.</dd> 
<dt><b>-z</b><i>zone</i></dt> 
<dd>specifies the date output format in keyword substitution, and specifies the default time zone for <i>date</i> in the <b>-d</b><i>date</i> option. The <i>zone</i> should be empty, a numeric UTC offset, or the special string <b>LT</b> for local time. The default is an empty <i>zone</i>, which uses the traditional RCS format of UTC without any time zone indication and with slashes separating the parts of the date; otherwise, times are output in ISO 8601 format with time zone indication. For example, if local time is January 11, 1990, 8pm Pacific Standard Time, eight hours west of UTC, then the time is output as follows:</dd>
</dl>  <pre><i>option</i>	<i>time output</i>
<b>-z</b>	<b>1990/01/12 04:00:00</b>	<i>(default)</i>
<b>-zLT</b>	<b>1990-01-11 20:00:00-08</b>
<b>-z+05:30</b>	<b>1990-01-12 09:30:00+05:30</b>
</pre> <p>The <b>-z</b> option does not affect dates stored in RCS files, which are always UTC.</p> <h2>KEYWORD SUBSTITUTION</h2>
<p>Strings of the form <b>$</b><i>keyword</i><b>$</b> and <b>$</b><i>keyword</i><b>:</b><i>...</i><b>$</b> embedded in the text are replaced with strings of the form <b>$</b><i>keyword</i><b>:</b><i>value</i><b>$</b> where <i>keyword</i> and <i>value</i> are pairs listed below. Keywords can be embedded in literal strings or comments to identify a revision.</p>
<p>Initially, the user enters strings of the form <b>$</b><i>keyword</i><b>$</b><i>.</i> On checkout, <b>co</b> replaces these strings with strings of the form <b>$</b><i>keyword</i><b>:</b><i>value</i><b>$</b><i>.</i> If a revision containing strings of the latter form is checked back in, the value fields will be replaced during the next checkout. Thus, the keyword values are automatically updated on checkout. This automatic substitution can be modified by the <b>-k</b> options.</p>
<p>Keywords and their corresponding values:</p>
<dl> 
<dt><b>$Author$</b></dt> 
<dd>The login name of the user who checked in the revision.</dd> 
<dt><b>$Date$</b></dt> 
<dd>The date and time the revision was checked in. With <b>-z</b><i>zone</i> a numeric time zone offset is appended; otherwise, the date is UTC.</dd> 
<dt><b>$Header$</b></dt> 
<dd>A standard header containing the full RCS file name, the revision number, the date and time, the author, the state, and the locker (if locked). With <b>-z</b><i>zone</i> a numeric time zone offset is appended to the date; otherwise, the date is UTC.</dd> 
<dt><b>$Id$</b></dt> 
<dd>Same as <b>$Header$</b>, except that the RCS file name is without the directory components.</dd> 
<dt><b>$Locker$</b></dt> 
<dd>The login name of the user who locked the revision (empty if not locked).</dd> 
<dt><b>$Log$</b></dt> 
<dd>The log message supplied during checkin, preceded by a header containing the RCS file name, the revision number, the author, and the date and time. With <b>-z</b><i>zone</i> a numeric time zone offset is appended; otherwise, the date is UTC. Existing log messages are <i>not</i> replaced. Instead, the new log message is inserted after <b>$Log:</b>...<b>$</b>. This is useful for accumulating a complete change log in a source file.</dd>
</dl> <p>Each inserted line is prefixed by the string that prefixes the <b>$Log$</b> line. For example, if the <b>$Log$</b> line is “<b>// $Log: tan.cc $</b>”, RCS prefixes each line of the log with “<b>// </b>”. This is useful for languages with comments that go to the end of the line. The convention for other languages is to use a “<b> ∗ </b>” prefix inside a multiline comment. For example, the initial log comment of a C program conventionally is of the following form:</p> 
<pre><b>/∗</b>
∗ $Log$
∗/
</pre> <p>For backwards compatibility with older versions of RCS, if the log prefix is <b>/∗</b> or <b>(∗</b> surrounded by optional white space, inserted log lines contain a space instead of <b>/</b> or <b>(</b>; however, this usage is obsolescent and should not be relied on.</p> <dl> 
<dt><b>$Name$</b></dt> 
<dd>The symbolic name used to check out the revision, if any. For example, <b>co -rJoe</b> generates <b>$Name: Joe $</b>. Plain <b>co</b> generates just <b>$Name:  $</b>.</dd> 
<dt><b>$RCSfile$</b></dt> 
<dd>The RCS file name without directory components.</dd> 
<dt><b>$Revision$</b></dt> 
<dd>The revision number assigned to the revision.</dd> 
<dt><b>$Source$</b></dt> 
<dd>The full RCS file name.</dd> 
<dt><b>$State$</b></dt> 
<dd>The state assigned to the revision with the <b>-s</b> option of <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1) or <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1).</dd>
</dl>
<p>The following characters in keyword values are represented by escape sequences to keep keyword strings well-formed.</p>
 <pre><i>char	escape sequence</i>
tab	<b>\t</b>
newline	<b>\n</b>
space	<b>\040</b>
<b>$	\044</b>
<b>\	\\</b></pre> <h2>FILE MODES</h2>
<p>The working file inherits the read and execute permissions from the RCS file. In addition, the owner write permission is turned on, unless <b>-kv</b> is set or the file is checked out unlocked and locking is set to strict (see <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1)).</p>
<p>If a file with the name of the working file exists already and has write permission, <b>co</b> aborts the checkout, asking beforehand if possible. If the existing working file is not writable or <b>-f</b> is given, the working file is deleted without asking.</p> <h2>FILES</h2>
<p><b>co</b> accesses files much as <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1) does, except that it does not need to read the working file unless a revision number of <b>$</b> is specified.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RCSINIT</b></dt> 
<dd>Options prepended to the argument list, separated by spaces. A backslash escapes spaces within an option. The <b>RCSINIT</b> options are prepended to the argument lists of most RCS commands. Useful <b>RCSINIT</b> options include <b>-q</b>, <b>-V</b>, <b>-x</b>, and <b>-z</b>.</dd> 
<dt><b>RCS_MEM_LIMIT</b></dt> 
<dd>Normally, for speed, commands either memory map or copy into memory the RCS file if its size is less than the <i>memory-limit</i>, currently defaulting to ``unlimited''. Otherwise (or if the initially-tried speedy ways fail), the commands fall back to using standard i/o routines. You can adjust the memory limit by setting <b>RCS_MEM_LIMIT</b> to a numeric value <i>lim</i> (measured in kilobytes). An empty value is silently ignored. As a side effect, specifying <b>RCS_MEM_LIMIT</b> inhibits fall-back to slower routines.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Name of the temporary directory. If not set, the environment variables <b>TMP</b> and <b>TEMP</b> are inspected instead and the first value found is taken; if none of them are set, a host-dependent default is used, typically <b>/tmp</b>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The RCS file name, the working file name, and the revision number retrieved are written to the diagnostic output. The exit status is zero if and only if all operations were successful.</p> <h2>IDENTIFICATION</h2>
<p>Author: Walter F. Tichy. <br/> Manual Page Revision: 5.10.1; Release Date: 2026-07-14. <br/> Copyright © 2010-2022 Thien-Thi Nguyen. <br/> Copyright © 1990, 1991, 1992, 1993, 1994, 1995 Paul Eggert. <br/> Copyright © 1982, 1988, 1989 Walter F. Tichy.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ci/">ci</a></b>(1), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/1-ident/">ident</a></b>(1), <b><a href="/docs/linux/man/1-make/">make</a></b>(1), <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1), <b><a href="/docs/linux/man/1-rcsclean/">rcsclean</a></b>(1), <b><a href="/docs/linux/man/1-rcsdiff/">rcsdiff</a></b>(1), <b><a href="/docs/linux/man/1-rcsmerge/">rcsmerge</a></b>(1), <b><a href="/docs/linux/man/1-rlog/">rlog</a></b>(1), <b><a href="/docs/linux/man/5-rcsfile/">rcsfile</a></b>(5).</p>
<p>Walter F. Tichy, RCS--A System for Version Control, <i>Software--Practice &amp; Experience</i> <b>15</b>, 7 (July 1985), 637-654.</p>
<p>The full documentation for RCS is maintained as a Texinfo manual. If the <b><a href="/docs/linux/man/1-info/">info</a></b>(1) and RCS programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info rcs</b></dd>
</dl>
<p>should give you access to the complete manual. Additionally, the RCS homepage:</p>
<dl> 
 
<dd><b>http://www.gnu.org/software/rcs/</b></dd>
</dl>
<p>has news and links to the latest release, development site, etc.</p> <h2>LIMITS</h2>
<p>Links to the RCS and working files are not preserved.</p>
<p>There is no way to selectively suppress the expansion of keywords, except by writing them differently. In nroff and troff, this is done by embedding the null-character <b>\&amp;</b> into the keyword. <br/>
</p>
