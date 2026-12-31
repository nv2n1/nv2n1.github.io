---

title: "gtypist(1)"
name: "gtypist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtypist/"
description: "gtypist – a typing tutor with lessons for different keyboards and languages"
---

<p>gtypist – a typing tutor with lessons for different keyboards and languages</p> <h2>SYNOPSIS</h2>
<pre><code>gtypist [ options... ] [ script-file ]</code></pre><h2>DESCRIPTION</h2>
<p>`gtypist' is a typing tutor with several lessons for different keyboards and languages. New lessons can be written by the user easily.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <b>--personal-best</b></dt> 
<dd>track personal best typing speeds</dd> 
<dt><b>-e</b> % <b>--max-error=</b>%</dt> 
<dd>default maximum error percentage (default 3.0); valid values are between 0.0 and 100.0</dd> 
<dt><b>-n</b> <b>--notimer</b></dt> 
<dd>turn off WPM timer in drills</dd> 
<dt><b>-t</b> <b>--term-cursor</b></dt> 
<dd>use the terminal's hardware cursor</dd> 
<dt><b>-f</b> P <b>--curs-flash</b>=<i>P</i></dt> 
<dd>cursor flash period P*.1 sec (default 10); valid values are between 0 and 512; this is ignored if <b>-t</b> is specified</dd> 
<dt><b>-c</b> F,B <b>--colours</b>=<i>F</i>,B</dt> 
<dd>set initial display colours where available</dd> 
<dt><b>-s</b> <b>--silent</b></dt> 
<dd>don't beep on errors</dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>same as <b>-s</b>, <b>--silent</b></dd> 
<dt><b>-l</b> L <b>--start-label</b>=<i>L</i></dt> 
<dd>start the lesson at label 'L'</dd>
</dl>
<p><b>-w</b> <b>--word-processor</b> try to mimic word processors</p>
<dl> 
<dt><b>-k</b> <b>--no-skip</b></dt> 
<dd>forbid the user to skip exercises</dd> 
<dt><b>-i</b> <b>--show-errors</b></dt> 
<dd>highlight errors with reverse video</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>print this message</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-S</b> <b>--always-sure</b></dt> 
<dd>do not ask confirmation questions</dd> 
<dt><b>--banner-colors</b>=<i>F</i>,B,P,V set top banner colours (background, foreground,</dt> 
<dd>package and version respectively)</dd> 
<dt><b>--scoring</b>=<i>wpm</i>,cpm</dt> 
<dd>set scoring mode (words per minute or characters per minute)</dd>
</dl>
<p>If not supplied, script-file defaults to '/usr/local/share/gtypist/gtypist.typ'. The path $GTYPIST_PATH is searched for script files.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>To run the default lesson in english `gtypist.typ':</dd> 
 
<dd>gtypist</dd> 
 
<dd>To run the lesson in spanish:</dd> 
 
<dd>gtypist esp.typ</dd> 
 
<dd>To instruct gtypist to look for lesson `bar.typ' in a non standard directory:</dd> 
 
<dd>GTYPIST_PATH=&quot;/home/foo&quot; gtypist bar.typ</dd> 
 
<dd>To run the lesson in the file `test.typ' of directory `temp', starting at label `TEST1', using the terminal's cursor, and run silently:</dd> 
 
<dd>gtypist -t -q -l TEST1 /temp/test.typ</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Simon Baldwin</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gtypist@gnu.org</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1998, 1999, 2000, 2001, 2002, 2003 Simon Baldwin. <br/> Copyright © 2003, 2004, 2008, 2011 GNU Typist Development Team. This program comes with ABSOLUTELY NO WARRANTY; for details please see the file 'COPYING' supplied with the source code. <br/> This is free software, and you are welcome to redistribute it under certain conditions; again, see 'COPYING' for details. This program is released under the GNU General Public License.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gtypist</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gtypist</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gtypist</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
