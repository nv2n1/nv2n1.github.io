---

title: "help2man(1)"
name: "help2man"
section: "1"
letter: "h"
url: "/docs/linux/man/1-help2man/"
description: "help2man – generate a simple manual page"
---

<p>help2man – generate a simple manual page</p> <h2>SYNOPSIS</h2>
<pre><code>help2man [OPTION]... EXECUTABLE</code></pre><h2>DESCRIPTION</h2>
<p>`help2man' generates a man page out of `--help' and `--version' output.</p>
<dl> 
<dt><b>-n</b>, <b>--name</b>=<i>STRING</i></dt> 
<dd>description for the NAME paragraph</dd> 
<dt><b>-s</b>, <b>--section</b>=<i>SECTION</i></dt> 
<dd>section number for manual page (1, 6, 8)</dd> 
<dt><b>-m</b>, <b>--manual</b>=<i>TEXT</i></dt> 
<dd>name of manual (User Commands, ...)</dd> 
<dt><b>-S</b>, <b>--source</b>=<i>TEXT</i></dt> 
<dd>source of program (FSF, Debian, ...)</dd> 
<dt><b>-L</b>, <b>--locale</b>=<i>STRING</i></dt> 
<dd>select locale (default &quot;C&quot;)</dd> 
<dt><b>-i</b>, <b>--include</b>=<i>FILE</i></dt> 
<dd>include material from `FILE'</dd> 
<dt><b>-I</b>, <b>--opt-include</b>=<i>FILE</i></dt> 
<dd>include material from `FILE' if it exists</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>send output to `FILE'</dd> 
<dt><b>-p</b>, <b>--info-page</b>=<i>TEXT</i></dt> 
<dd>name of Texinfo manual</dd> 
<dt><b>-N</b>, <b>--no-info</b></dt> 
<dd>suppress pointer to Texinfo manual</dd> 
<dt><b>-l</b>, <b>--libtool</b></dt> 
<dd>exclude the `lt-' from the program name</dd> 
<dt><b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>--version</b></dt> 
<dd>print version number, then exit</dd>
</dl>
<p>EXECUTABLE should accept `--help' and `--version' options and produce output on stdout although alternatives may be specified using:</p>
<dl> 
<dt><b>-h</b>, <b>--help-option</b>=<i>STRING</i></dt> 
<dd>help option string</dd> 
<dt><b>-v</b>, <b>--version-option</b>=<i>STRING</i></dt> 
<dd>version option string</dd> 
<dt><b>--version-string</b>=<i>STRING</i></dt> 
<dd>version string</dd> 
<dt><b>--no-discard-stderr</b></dt> 
<dd>include stderr when parsing option output</dd>
</dl> <h2>INCLUDE FILES</h2>
<p>Additional material may be included in the generated output with the <b>--include</b> and <b>--opt-include</b> options. The format is simple:</p>
<p> <br/> [section] <br/> text</p>
<p> <br/> /pattern/ <br/> text</p>
<p>Blocks of verbatim *roff text are inserted into the output either at the start of the given <b>[</b><i>section</i><b>]</b> (case insensitive), or after a paragraph matching <b>/</b><i>pattern</i><b>/.</b></p>
<p>Patterns use the Perl regular expression syntax and may be followed by the <i>i</i>, <i>s</i> or <i>m</i> modifiers (see <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1)).</p>
<p>Lines before the first section or pattern which begin with `-' are processed as options. Anything else is silently ignored and may be used for comments, RCS keywords and the like.</p>
<p>The section output order (for those included) is:</p>
<p> <br/> NAME <br/> SYNOPSIS <br/> DESCRIPTION <br/> OPTIONS <br/> <i>other</i> <br/> ENVIRONMENT <br/> FILES <br/> EXAMPLES <br/> AUTHOR <br/> REPORTING BUGS <br/> COPYRIGHT <br/> SEE ALSO</p>
<p>Any <b>[NAME]</b> or <b>[SYNOPSIS]</b> sections appearing in the include file will replace what would have automatically been produced (although you can still override the former with <b>--name</b> if required).</p>
<p>Other sections are prepended to the automatically produced output for the standard sections given above, or included at <i>other</i> (above) in the order they were encountered in the include file.</p>
<p>Placement of the text within the section may be explicitly requested by using the syntax [&lt;<i>section</i>], [=<i>section</i>] or [&gt;<i>section</i>] to place the additional text before, in place of, or after the default output respectively.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this distribution is available on-line from:</p>
<p> <br/> ftp://ftp.gnu.org/gnu/help2man/</p> <h2>AUTHOR</h2>
<p>Written by Brendan O'Dea &lt;bod@debian.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-help2man@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2020, 2021, 2022 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>help2man</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>help2man</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info help2man</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
