---

title: "lilypond(1)"
name: "lilypond"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lilypond/"
description: "LilyPond – manual page for LilyPond 2.12.2"
---

<p> LilyPond &#8211; manual page for LilyPond 2.12.2</p>
<h2>SYNOPSIS</h2>
<p> <code>lilypond</code> [<i>OPTION</i>]&#8230; <i>FILE</i>&#8230;</p>
<h2>DESCRIPTION</h2>
<p> Typeset music and/or produce MIDI from FILE. </p>
<p> LilyPond produces beautiful music notation. For more information, see <a rel="nofollow" href="http://lilypond.org">http://lilypond.org</a></p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-d</code>, <code>--define-default=SYM</code>[=<i>VAL</i>]</dt>
<dd> set Scheme option SYM to VAL (default: #t). Use <code>-dhelp</code> for help.</dd>
<dt><code>-e</code>, <code>--evaluate</code>=<i>EXPR</i></dt>
<dd> evaluate scheme code</dd>
<dt><code>-f</code>, <code>--formats</code>=<i>FORMATs</i></dt>
<dd> dump FORMAT,&#8230; Also as separate options:</dd>
<dt><code>--pdf</code></dt>
<dd> generate PDF (default)</dd>
<dt><code>--png</code></dt>
<dd> generate PNG</dd>
<dt><code>--ps</code></dt>
<dd> generate PostScript</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show this help and exit</dd>
<dt><code>-H</code>, <code>--header</code>=<i>FIELD</i></dt>
<dd> dump header field FIELD to file named BASENAME.FIELD</dd>
<dt><code>-I</code>, <code>--include</code>=<i>DIR</i></dt>
<dd> add DIR to search path</dd>
<dt><code>-i</code>, <code>--init</code>=<i>FILE</i></dt>
<dd> use FILE as init file</dd>
<dt><code>-j</code>, <code>--jail</code>=<i>USER</i>, GROUP, JAIL, DIR</dt>
<dd> chroot to JAIL, become USER:GROUP and cd into DIR</dd>
<dt><code>-o</code>, <code>--output</code>=<i>FILE</i></dt>
<dd> write output to FILE (suffix will be added)</dd>
<dt><code>--relocate</code></dt>
<dd> relocate using directory of lilypond program</dd>
<dt><code>-v</code>, <code>--version</code></dt>
<dd> show version number and exit</dd>
<dt><code>-V</code>, <code>--verbose</code></dt>
<dd> be verbose</dd>
<dt><code>-w</code>, <code>--warranty</code></dt>
<dd> show warranty and copyright</dd></dl>
<h2>REPORTING BUGS</h2>
<p> Report bugs via <a rel="nofollow" href="http://post.gmane.org/post.php?group=gmane.comp.gnu.lilypond.bugs">http://post.gmane.org/post.php?group=gmane.comp.gnu.lilypond.bugs</a></p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 1996&#8211;2009 by<br/>
&nbsp;&nbsp;Han-Wen Nienhuys&nbsp;&lt;hanwen [at] xs4all.nl&gt;<br/>
&nbsp;&nbsp;Jan Nieuwenhuizen&nbsp;&lt;janneke [at] gnu.org&gt;<br/>
&nbsp;&nbsp;and others. </p>
<p> This program is free software. It is covered by the GNU General Public License and you are welcome to change it and/or distribute copies of it under certain conditions. Invoke as `lilypond <code>--warranty</code>&#8216; for more information.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>LilyPond</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>LilyPond</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info LilyPond</code></dd></dl>
<p> should give you access to the complete manual. </p>
