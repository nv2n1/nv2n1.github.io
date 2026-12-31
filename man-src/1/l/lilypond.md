---

title: "lilypond(1)"
name: "lilypond"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lilypond/"
description: "LilyPond – manual page for LilyPond 2.24.4 (running Guile 3.0)"
---

<p>LilyPond – manual page for LilyPond 2.24.4 (running Guile 3.0)</p> <h2>SYNOPSIS</h2>
<pre><code>lilypond [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Typeset music and/or produce MIDI from FILE.</p>
<p>LilyPond produces beautiful music notation. For more information, see https://lilypond.org</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--formats</b>=<i>FORMATs</i></dt> 
<dd>dump FORMAT,... Also as separate options:</dd> 
<dt><b>--pdf</b></dt> 
<dd>generate PDF files (default)</dd> 
<dt><b>--svg</b></dt> 
<dd>generate SVG files</dd> 
<dt><b>--png</b></dt> 
<dd>generate PNG files</dd> 
<dt><b>--ps</b></dt> 
<dd>generate PostScript files</dd> 
<dt><b>-E</b>, <b>--eps</b></dt> 
<dd>generate Encapsulated PostScript files</dd> 
<dt><b>-O</b>, <b>--pspdfopt</b>=<i>KEY</i></dt> 
<dd>set ps/pdf optimization to KEY, which is either 'size' (default), 'TeX', or 'TeX-GS'</dd> 
<dt><b>-d</b>, <b>--define-default=SYM</b>[=<i>VAL</i>]</dt> 
<dd>set Scheme option SYM to VAL (default: '#t')</dd> 
<dt><b>-d</b>, <b>--define-default</b>=<i>no-SYM</i></dt> 
<dd>set Scheme option SYM to '#f'</dd> 
<dt><b>-d</b>, <b>--define-default</b>=<i>help</i></dt> 
<dd>show help for Scheme options</dd> 
<dt><b>-e</b>, <b>--evaluate</b>=<i>EXPR</i></dt> 
<dd>evaluate scheme code</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help and exit</dd> 
<dt><b>-H</b>, <b>--header</b>=<i>FIELD</i></dt> 
<dd>dump \header field FIELD to file named BASENAME.FIELD</dd> 
<dt><b>-I</b>, <b>--include</b>=<i>DIR</i></dt> 
<dd>append DIR to search path</dd> 
<dt><b>-i</b>, <b>--init</b>=<i>FILE</i></dt> 
<dd>use FILE as init file</dd> 
<dt><b>-j</b>, <b>--jail</b>=<i>USER</i>,GROUP,JAIL,DIR</dt> 
<dd>chroot to JAIL, become USER:GROUP and cd into DIR</dd> 
<dt><b>-l</b>, <b>--loglevel</b>=<i>LOGLEVEL</i></dt> 
<dd>print log messages according to LOGLEVEL, which is either NONE, ERROR, WARNING, BASIC, PROGRESS, INFO (default), or DEBUG</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>write output to FILE (suffix will be added) or to FOLDER, in which case the file name will be taken from the input file.</dd> 
<dt><b>--relocate</b></dt> 
<dd>(ignored)</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>no progress, only error messages (equivalent to <b>--loglevel</b>=<i>ERROR</i>)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show version number and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>be verbose (equivalent to <b>--loglevel</b>=<i>DEBUG</i>)</dd> 
<dt><b>-w</b>, <b>--warranty</b></dt> 
<dd>show warranty and copyright</dd>
</dl>
<p>You found a bug? Please read https://lilypond.org/bug-reports.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996--2023 by</p>
<dl> 
 
<dd>Han-Wen Nienhuys &lt;hanwen@xs4all.nl&gt; Jan Nieuwenhuizen &lt;janneke@gnu.org&gt; and others.</dd>
</dl>
<p>This program is free software. It is covered by the GNU General Public License and you are welcome to change it and/or distribute copies of it under certain conditions. Invoke as `lilypond <b>--warranty</b>' for more information.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>LilyPond</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>LilyPond</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info LilyPond</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
