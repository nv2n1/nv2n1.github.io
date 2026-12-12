---

title: "convert-ly(1)"
name: "convert-ly"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convert-ly/"
description: "convert-ly – manual page for convert-ly 2.12.2"
---

<p> convert-ly &#8211; manual page for convert-ly 2.12.2</p>
<h2>SYNOPSIS</h2>
<p> <code>convert-ly</code> [<i>OPTION</i>]&#8230; <i>FILE</i></p>
<h2>DESCRIPTION</h2>
<p> Update LilyPond input to newer version. By default, update from the version taken from the ersion command, to the current LilyPond version.Examples:</p>
<dl>
<dd> <tt>$ convert-ly -e old.ly</tt><br/>
 <tt>$ convert-ly --from=2.3.28 --to=2.5.21 foobar.ly &gt; foobar-new.ly</tt></dd></dl>
<h2>OPTIONS</h2>
<dl>
<dt><code>--version</code></dt>
<dd> show version number and exit</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show this help and exit</dd>
<dt><code>-f</code>, <code>--from</code>=<i>VERSION</i></dt>
<dd> start from VERSION [default: ersion found in file]</dd>
<dt><code>-e</code>, <code>--edit</code></dt>
<dd> edit in place</dd>
<dt><code>-n</code>, <code>--no-version</code></dt>
<dd> do not add ersion command if missing</dd>
<dt><code>-c</code>, <code>--current-version</code></dt>
<dd> force updating ersion number to 2.12.2</dd>
<dt><code>-s</code>, <code>--show-rules</code></dt>
<dd> show rules [default: <code>-f</code> 0, <code>-t</code> 2.12.2]</dd>
<dt><code>-t</code>, <code>--to</code>=<i>VERSION</i></dt>
<dd> convert to VERSION [default: 2.12.2]</dd>
<dt><code>-w</code>, <code>--warranty</code></dt>
<dd> show warranty and copyright</dd></dl>
<h2>REPORTING BUGS</h2>
<p> Report bugs via <a rel="nofollow" href="http://post.gmane.org/post.php?group=gmane.comp.gnu.lilypond.bugs">http://post.gmane.org/post.php?group=gmane.comp.gnu.lilypond.bugs</a></p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>convert-ly</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>convert-ly</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info convert-ly</code></dd></dl>
<p> should give you access to the complete manual. </p>
