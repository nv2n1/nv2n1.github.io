---

title: "ident(1)"
name: "ident"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ident/"
description: "ident – identify RCS keyword strings in files"
---

<p>ident – identify RCS keyword strings in files</p> <h2>SYNOPSIS</h2>
<pre><code>ident [ -q ] [ -V ] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ident</b> searches for all instances of the pattern <b>$</b><i>keyword</i><b>:</b><i> text </i><b>$</b> in the named files or, if no files are named, the standard input.</p>
<p>These patterns are normally inserted automatically by the RCS command <b><a href="/docs/linux/man/1-co/">co</a></b>(1), but can also be inserted manually. The option <b>-q</b> suppresses the warning given if there are no patterns in a file. The option <b>-V</b> prints RCS's version number.</p>
<p><b>ident</b> works on text files as well as object files and dumps. For example, if the C program in <b>f.c</b> contains</p>
<dl> 
 
<dd><b>#include &lt;stdio.h&gt;</b> <br/> static char const rcsid[] = <br/> &quot;$Id: f.c,v 5.4 1993/11/09 17:40:15 eggert Exp $&quot;; <br/> int main() { return printf(&quot;%s\n&quot;, rcsid) == EOF; }</dd>
</dl>
<p>and <b>f.c</b> is compiled into <b>f.o</b>, then the command</p>
<dl> 
 
<dd><b>ident f.c f.o</b></dd>
</dl>
<p>will output</p>
<dl> 
 
<dd> <pre><b>f.c:</b>
<b>    $Id: f.c,v 5.4 1993/11/09 17:40:15 eggert Exp $</b>
<b>f.o:</b>
<b>    $Id: f.c,v 5.4 1993/11/09 17:40:15 eggert Exp $</b>
    </pre> </dd>
</dl>
<p>If a C program defines a string like <b>rcsid</b> above but does not use it, <b>lint</b>(1) may complain, and some C compilers will optimize away the string. The most reliable solution is to have the program use the <b>rcsid</b> string, as shown in the example above.</p>
<p><b>ident</b> finds all instances of the <b>$</b><i>keyword</i><b>:</b><i> text </i><b>$</b> pattern, even if <i>keyword</i> is not actually an RCS-supported keyword. This gives you information about nonstandard keywords like <b>$XConsortium$</b>.</p>
<p>The pattern normally requires a colon and a space immediately after the keyword and a space immediately before the terminating <b>$</b>, but for Subversion 1.2 (and later) compatibility, <b>ident</b> will also recognize the pattern <b>$</b><i>keyword</i><b>::</b><i> text </i><b>$</b> (i.e., two colons and a space) and the pattern <b>$</b><i>keyword</i><b>::</b><i> text #</i><b>$</b> (likewise, with a hash before the terminating <b>$</b>). These are the fixed-width keyword syntax. To summarize, the three recognized patterns are:</p>
<dl> 
 
<dd><b>$</b><i>keyword</i><b>:</b><i> text </i><b>$</b> <br/> <b>$</b><i>keyword</i><b>::</b><i> text </i><b>$</b> <br/> <b>$</b><i>keyword</i><b>::</b><i> text #</i><b>$</b></dd>
</dl> <h2>KEYWORDS</h2>
<p>Here is the list of keywords currently maintained by <b><a href="/docs/linux/man/1-co/">co</a></b>(1). All times are given in Coordinated Universal Time (UTC, sometimes called GMT) by default, but if the files were checked out with <b>co</b>'s <b>-z</b><i>zone</i> option, times are given with a numeric time zone indication appended.</p>
<dl> 
<dt><b>$Author$</b></dt> 
<dd>The login name of the user who checked in the revision.</dd> 
<dt><b>$Date$</b></dt> 
<dd>The date and time the revision was checked in.</dd> 
<dt><b>$Header$</b></dt> 
<dd>A standard header containing the full RCS file name, the revision number, the date and time, the author, the state, and the locker (if locked).</dd> 
<dt><b>$Id$</b></dt> 
<dd>Same as <b>$Header$</b>, except that the RCS file name is without directory components.</dd> 
<dt><b>$Locker$</b></dt> 
<dd>The login name of the user who locked the revision (empty if not locked).</dd> 
<dt><b>$Log$</b></dt> 
<dd>The log message supplied during checkin. For <b>ident</b>'s purposes, this is equivalent to <b>$RCSfile$</b>.</dd> 
<dt><b>$Name$</b></dt> 
<dd>The symbolic name used to check out the revision, if any.</dd> 
<dt><b>$RCSfile$</b></dt> 
<dd>The RCS file name without directory components.</dd> 
<dt><b>$Revision$</b></dt> 
<dd>The revision number assigned to the revision.</dd> 
<dt><b>$Source$</b></dt> 
<dd>The full RCS file name.</dd> 
<dt><b>$State$</b></dt> 
<dd>The state assigned to the revision with the <b>-s</b> option of <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1) or <b><a href="/docs/linux/man/1-ci/">ci</a></b>(1).</dd>
</dl>
<p><b><a href="/docs/linux/man/1-co/">co</a></b>(1) represents the following characters in keyword values by escape sequences to keep keyword strings well-formed.</p>
 <pre><i>char	escape sequence</i>
tab	<b>\t</b>
newline	<b>\n</b>
space	<b>\040</b>
<b>$	\044</b>
<b>\	\\</b></pre> <h2>IDENTIFICATION</h2>
<p>Author: Walter F. Tichy. <br/> Manual Page Revision: 5.10.1; Release Date: 2026-07-14. <br/> Copyright © 2010-2022 Thien-Thi Nguyen. <br/> Copyright © 1990, 1992, 1993 Paul Eggert. <br/> Copyright © 1982, 1988, 1989 Walter F. Tichy.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ci/">ci</a></b>(1), <b><a href="/docs/linux/man/1-co/">co</a></b>(1), <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1), <b><a href="/docs/linux/man/1-rcsdiff/">rcsdiff</a></b>(1), <b><a href="/docs/linux/man/1-rcsmerge/">rcsmerge</a></b>(1), <b><a href="/docs/linux/man/1-rlog/">rlog</a></b>(1), <b><a href="/docs/linux/man/5-rcsfile/">rcsfile</a></b>(5).</p>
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
