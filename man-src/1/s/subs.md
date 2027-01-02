---
title: "subs(1)"
name: "subs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subs/"
description: "subs – convert, join, split, and re-time subtitles"
---

<p>subs – convert, join, split, and re-time subtitles</p> <h2>FORMAT</h2>
<pre>        subs [options] subfile [ subfile ... ]
</pre> <h2>OPTIONS</h2>
<dl> 
<dt>-a coeff, -b time</dt> 
<dd>a and b coefficients in linear transformation u=at+b, where t and u are src and dest times ( default(identity transform) is [a=1,b=0] ). -a can be set as ratio, f.ex. 23.9/25</dd> 
<dt>-c codec</dt> 
<dd>Use codec to write file. Run 'subs -h' for list of installed codecs.</dd> 
<dt>-d</dt> 
<dd>Try to prolong duration of quickly disappearing text. 'Quickly' is less than 0.8 second per line of text.</dd> 
<dt>-e command</dt> 
<dd>Run perl code for each line of text in file. On each run, the text and time variables are initialized, and new values, if any, written to the file. The variables are used for:</dd>
</dl> <dl> 
<dt>$_</dt> 
<dd>subtitle text line</dd> 
<dt>$b</dt> 
<dd>cue beginning</dd> 
<dt>$e</dt> 
<dd>cue end</dd> 
<dt>$i</dt> 
<dd>line number</dd> 
<dt>$n</dt> 
<dd>number of lines</dd> 
<dt>%p</dt> 
<dd>persistent data between runs</dd>
</dl> <p>The -e option can be specified several times</p> <dl> 
<dt>-h</dt> 
<dd>Display help</dd> 
<dt>-i</dt> 
<dd>Edit files in place ( makes backup in .bak files )</dd> 
<dt>-j sec</dt> 
<dd>Time interval between joins, seconds (default 2)</dd> 
<dt>-o file</dt> 
<dd>File to save processed subtitles (default out.sub)</dd> 
<dt>-O</dt> 
<dd>Separate overlapped lines</dd> 
<dt>-p t1 t2 or -P t2 t1</dt> 
<dd>Set a control point, where t1 is time of a phrase spoken in the film and t2 is time when the same phrase as appears in the subtitle. Two points are required for deducing -a and -b coefficients; if only one point is specified, it is assumed that the other one is [0,0]. <p>Times can be relative, f.ex. -p 01:00 +3.5 -p -20 1:00:00</p> <p>Options -P and -p are the same except the argument sequence is reversed. -P is to be used when arguments to -p were typed manually and in wrong order.</p> </dd> 
<dt>-q t1 t2</dt> 
<dd>Restrict changes, if any, in time span t1-t2. Word 'end' can be used as an alias to the end of the file. Default values are '0' and 'end'.</dd> 
<dt>-r rate</dt> 
<dd>Force frame-per-second rate for frame-based subs</dd> 
<dt>-s time</dt> 
<dd>Split in two parts by time</dd> 
<dt>-v</dt> 
<dd>Be verbose</dd> 
<dt>-z file.sub</dt> 
<dd>Zip subtitle files so time information is read from file.sub, while text information is read from the input file(s).</dd>
</dl> <h2>NOTES</h2>
<p>The time format is either [[HH:]MM:]SS[.MSEC] or subtitle format-specific</p> <h2>EXAMPLES</h2>
<p>Warning: -i is a great feature, but use it with certain caution.</p>
<p>If subtitles are shown too early ( 5 seconds):</p>

<pre>  subs -i -b 5 file.sub
</pre>
<p>If subtitles are for a movie in 25 fps, need to be for 24 ( actual for frame-based formats only ).</p>

<pre>  subs -i -a 24/25 file.sub
</pre>
<p>If subtitles start ok, but in 1 hour are late in 7 seconds:</p>

<pre>  subs -i -p 0 0 -p 1:00:00 +7 file.sub
</pre>
<p>Join two parts with 15-second gap</p>

<pre>  subs -o joined.sub -j 15 part1.sub part2.sub
</pre>
<p>Split in two after 50 minutes and half a second ( makes basename.1.sub and basename.2.sub ).</p>

<pre>  subs -o basename.sub -s 50:00.5 toobig.sub
</pre>
<p>Remove closed caption-specific comments such as '[Sneezing]' or '[Music playing]'</p>

<pre>  subs -e 's/[\s-]*\[.*\]\s*\n*//gs' sub.sub
</pre> <h2>BUGS</h2>
<p>Subtitles written as &quot;.smi&quot; format may differ from original.</p> <h2>SEE ALSO</h2>
<p>Subtitles - backend module for this program</p> <h2>AUTHOR</h2>
<p>Dmitry Karasik, &lt;dmitry@karasik.eu.org&gt;.</p>
