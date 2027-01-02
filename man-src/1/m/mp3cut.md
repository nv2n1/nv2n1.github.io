---
title: "mp3cut(1)"
name: "mp3cut"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mp3cut/"
description: "mp3cut – cut and assemble MP3 files"
---

<p><b>mp3cut</b> - cut and assemble MP3 files</p> <h2>SYNOPSIS</h2>
<pre><code>mp3cut [ -o outputfile ] [ -T title ] [ -A artist ] [ -N album-name ] [ -t [hh:]mm:ss[+ms]-[hh:]mm:ss[+ms] ] mp3file [[ -t ... ] mp3file1 ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mp3cut</b> utility cuts and assembles MP3 files according to the time specifications given on the command line. The mp3 output is written to the outputfile. If no <b>outputfile</b> is given on the command-line, the name for the outputfile is created from the name of the first mp3 file by adding <b>output.mp3</b> at the end. The <b>-t</b> flag specifies which part of the mp3 file following it will be extracted.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-o outputfile</dt> 
<dd>Specify where the output is to be written.</dd> 
<dt>-T title</dt> 
<dd>Specify the title ID3 tag for the output file.</dd> 
<dt>-A artist</dt> 
<dd>Specify the artist ID3 tag for the output file.</dd> 
<dt>-N album-name</dt> 
<dd>Specify the album name ID3 tag for the output file.</dd> 
<dt>-t [hh:]mm:ss[+ms]-[hh:]mm:ss[+ms]</dt> 
<dd>Specify which part of the following mp3file will be included in the output file. <p> <br/> hh = hours <br/> mm = minutes <br/> ss = seconds <br/> ms = milliseconds</p> <p>If the starting time is omitted, <b>00:00:00+00</b> is used as starting time. If the ending time is omitted, the end of the MP3 file is used as ending time.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>mp3cut -o output.mp3 -t 23:42+500-01:23:42+750 input.mp3</dt> 
<dd>Cut the segment from 23 minutes, 42 seconds and 500 milliseconds to 1 hour, 23 minutes, 42 seconds and 750 milliseconds from input.mp3 and write the output to output.mp3.  </dd> 
<dt>mp3cut -t 00:01-00:02 input1.mp3 -t -15:23 input2.mp3 -t 9:87+500- input3.mp3</dt> 
<dd>Append the segments from input1.mp3, input2.mp3 and input3.mp3 and write the output to input1.output.mp3.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Manuel Odendahl &lt;manuel@bl0rg.net&gt;, Florian Wesch &lt;dividuum@bl0rg.net&gt;</p>
