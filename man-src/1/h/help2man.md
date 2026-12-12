---

title: "help2man(1)"
name: "help2man"
section: "1"
letter: "h"
url: "/docs/linux/man/1-help2man/"
description: "help2man – generate a simple manual page"
---

<p> help2man &#8211; generate a simple manual page</p>
<h2>SYNOPSIS</h2>
<p> <code>help2man</code> [<i>OPTION</i>]&#8230; <i>EXECUTABLE</i></p>
<h2>DESCRIPTION</h2>
<p> `help2man&#8217; generates a man page out of `&#8211;help&#8217; and `&#8211;version&#8217; output.</p>
<dl>
<dt><code>-n</code>, <code>--name</code>=<i>STRING</i></dt>
<dd> description for the NAME paragraph</dd>
<dt><code>-s</code>, <code>--section</code>=<i>SECTION</i></dt>
<dd> section number for manual page (1, 6, 8)</dd>
<dt><code>-m</code>, <code>--manual</code>=<i>TEXT</i></dt>
<dd> name of manual (User Commands, &#8230;)</dd>
<dt><code>-S</code>, <code>--source</code>=<i>TEXT</i></dt>
<dd> source of program (FSF, Debian, &#8230;)</dd>
<dt><code>-L</code>, <code>--locale</code>=<i>STRING</i></dt>
<dd> select locale (default &quot;C&quot;)</dd>
<dt><code>-i</code>, <code>--include</code>=<i>FILE</i></dt>
<dd> include material from `FILE&#8217;</dd>
<dt><code>-I</code>, <code>--opt-include</code>=<i>FILE</i></dt>
<dd> include material from `FILE&#8217; if it exists</dd>
<dt><code>-o</code>, <code>--output</code>=<i>FILE</i></dt>
<dd> send output to `FILE&#8217;</dd>
<dt><code>-p</code>, <code>--info-page</code>=<i>TEXT</i></dt>
<dd> name of Texinfo manual</dd>
<dt><code>-N</code>, <code>--no-info</code></dt>
<dd> suppress pointer to Texinfo manual</dd>
<dt><code>-l</code>, <code>--libtool</code></dt>
<dd> exclude the `lt-&#8216; from the program name</dd>
<dt><code>--help</code></dt>
<dd> print this help, then exit</dd>
<dt><code>--version</code></dt>
<dd> print version number, then exit</dd></dl>
<p> EXECUTABLE should accept `&#8211;help&#8217; and `&#8211;version&#8217; options and produce output on stdout although alternatives may be specified using:</p>
<dl>
<dt><code>-h</code>, <code>--help-option</code>=<i>STRING</i></dt>
<dd> help option string</dd>
<dt><code>-v</code>, <code>--version-option</code>=<i>STRING</i></dt>
<dd> version option string</dd>
<dt><code>--version-string</code>=<i>STRING</i></dt>
<dd> version string</dd>
<dt><code>--no-discard-stderr</code></dt>
<dd> include stderr when parsing option output</dd></dl>
<h2>INCLUDE FILES</h2>
<p> Additional material may be included in the generated output with the <code>--include</code> and <code>--opt-include</code> options. The format is simple: </p>
<p>&nbsp;[section]<br/>
&nbsp;text </p>
<p>&nbsp;/pattern/<br/>
&nbsp;text </p>
<p> Blocks of verbatim *roff text are inserted into the output either at the start of the given <code>[</code><i>section</i><code>]</code> (case insensitive), or after a paragraph matching <code>/</code><i>pattern</i><code>/</code>. </p>
<p> Patterns use the Perl regular expression syntax and may be followed by the <i>i</i>, <i>s</i> or <i>m</i> modifiers (see <code><a href="/docs/linux/man/1-perlre/">perlre</a></code>(1)). </p>
<p> Lines before the first section or pattern which begin with `-&#8216; are processed as options. Anything else is silently ignored and may be used for comments, RCS keywords and the like. </p>
<p> The section output order (for those included) is: </p>
<p>&nbsp;NAME<br/>
&nbsp;SYNOPSIS<br/>
&nbsp;DESCRIPTION<br/>
&nbsp;OPTIONS<br/>
&nbsp;ENVIRONMENT<br/>
&nbsp;FILES<br/>
&nbsp;EXAMPLES<br/>
&nbsp;<i>other</i><br/>
&nbsp;AUTHOR<br/>
&nbsp;REPORTING BUGS<br/>
&nbsp;COPYRIGHT<br/>
&nbsp;SEE ALSO </p>
<p> Any <code>[NAME]</code> or <code>[SYNOPSIS]</code> sections appearing in the include file will replace what would have automatically been produced (although you can still override the former with <code>--name</code> if required). </p>
<p> Other sections are prepended to the automatically produced output for the standard sections given above, or included at <i>other</i> (above) in the order they were encountered in the include file.</p>
<h2>AVAILABILITY</h2>
<p> The latest version of this distribution is available on-line from: </p>
<p>&nbsp;<a href="ftp://ftp.gnu.org/gnu/help2man/">ftp://ftp.gnu.org/gnu/help2man/</a></p>
<h2>AUTHOR</h2>
<p> Written by Brendan O&#8217;Dea &lt;bod [at] debian.org&gt;</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;bug-help2man [at] gnu.org&gt;.</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.<br/>
 This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>help2man</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>help2man</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info help2man</code></dd></dl>
<p> should give you access to the complete manual. </p>
