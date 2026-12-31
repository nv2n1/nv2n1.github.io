---

title: "musicxml2ly(1)"
name: "musicxml2ly"
section: "1"
letter: "m"
url: "/docs/linux/man/1-musicxml2ly/"
description: "musicxml2ly – manual page for musicxml2ly (LilyPond) 2.24.4"
---

<p>musicxml2ly – manual page for musicxml2ly (LilyPond) 2.24.4</p> <h2>SYNOPSIS</h2>
<pre><code>musicxml2ly [OPTION]... FILE.xml</code></pre><h2>DESCRIPTION</h2>
<p>Convert MusicXML from FILE.xml to LilyPond input. If the given filename is -, musicxml2ly reads from the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show version number and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>--lxml</b></dt> 
<dd>use lxml.etree; uses less memory and cpu time</dd> 
<dt><b>-z</b>, <b>--compressed</b></dt> 
<dd>input file is a compressed MusicXML file (by default, activate if file extension is .mxl)</dd> 
<dt><b>-r</b>, <b>--relative</b></dt> 
<dd>convert pitches in relative mode (default)</dd> 
<dt><b>-a</b>, <b>--absolute</b></dt> 
<dd>convert pitches in absolute mode</dd> 
<dt><b>-l</b>, <b>--language</b>=<i>LANG</i></dt> 
<dd>use LANG for pitch names, e.g. 'deutsch' for note names in German</dd> 
<dt><b>--loglevel</b>=<i>LOGLEVEL</i></dt> 
<dd>Print log messages according to LOGLEVEL (NONE, ERROR, WARNING, PROGRESS (default), DEBUG)</dd> 
<dt><b>--nd</b> <b>--no-articulation-directions</b></dt> 
<dd>do not convert directions (^, _ or -) for articulations, dynamics, etc.</dd> 
<dt><b>--nrp</b> <b>--no-rest-positions</b></dt> 
<dd>do not convert exact vertical positions of rests</dd> 
<dt><b>--nsb</b> <b>--no-system-breaks</b></dt> 
<dd>ignore system breaks</dd> 
<dt><b>--npb</b> <b>--no-page-breaks</b></dt> 
<dd>ignore page breaks</dd> 
<dt><b>--npm</b> <b>--no-page-margins</b></dt> 
<dd>ignore page margins</dd> 
<dt><b>--npl</b> <b>--no-page-layout</b></dt> 
<dd>do not convert the exact page layout and breaks (shortcut for &quot;--nsb <b>--npb</b> <b>--npm</b>&quot; options)</dd> 
<dt><b>--nsd</b> <b>--no-stem-directions</b></dt> 
<dd>ignore stem directions from MusicXML, use lilypond's automatic stemming instead</dd> 
<dt><b>--nb</b> <b>--no-beaming</b></dt> 
<dd>do not convert beaming information, use lilypond's automatic beaming instead</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>set output filename to FILE, stdout if -</dd> 
<dt><b>-m</b>, <b>--midi</b></dt> 
<dd>activate midi-block in .ly file</dd> 
<dt><b>--transpose</b>=<i>TOPITCH</i></dt> 
<dd>set pitch to transpose by the interval between pitch 'c' and TOPITCH</dd> 
<dt><b>--sm</b> <b>--shift-meter</b>=<i>BEATS</i>/BEATTYPE</dt> 
<dd>change the length|duration of notes as a function of a given time signature to make the score look faster or slower, (eg. '4/4' or '2/2')</dd> 
<dt><b>--tc</b> <b>--tab-clef</b>=<i>TABCLEFNAME</i></dt> 
<dd>switch between two versions of tab clefs (&quot;tab&quot; and &quot;moderntab&quot;)</dd> 
<dt><b>--sn</b> <b>--string-numbers</b>=<i>t[rue]</i>/f[alse]</dt> 
<dd>deactivate string number stencil with <b>--string-numbers</b> f[alse]. Default is t[rue]</dd> 
<dt><b>--fb</b> <b>--fretboards</b></dt> 
<dd>converts '&lt;frame&gt;' events to a separate FretBoards voice instead of markups</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs via bug-lilypond@gnu.org</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005--2023 by</p>
<dl> 
 
<dd>Han-Wen Nienhuys &lt;hanwen@xs4all.nl&gt;, Jan Nieuwenhuizen &lt;janneke@gnu.org&gt; and Reinhold Kainhofer &lt;reinhold@kainhofer.com&gt; Patrick L. Schmidt &lt;pls@philomelos.net&gt;</dd>
</dl>
<p>This program is free software. It is covered by the GNU General Public License and you are welcome to change it and/or distribute copies of it under certain conditions. Invoke as `lilypond <b>--warranty</b>' for more information.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>musicxml2ly</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>musicxml2ly</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info musicxml2ly</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
