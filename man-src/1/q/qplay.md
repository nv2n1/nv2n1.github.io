---
title: "qplay(1)"
name: "qplay"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qplay/"
description: "qplay – convert QBASIC play strings to PCM"
---

<p>qplay – convert QBASIC play strings to PCM</p> <h2>Syntax</h2>
<p><b>qplay</b> [<b>-i</b> <i>part</i>] [<b>-q</b> <i>part</i>] [<b>-r</b> <i>rate</i>] [<i>file</i>...] <b>| aplay -f dat -c 1</b></p> <h2>Description</h2>
<p>qplay will convert QBASIC-style strings for its &quot;PLAY&quot; command to linear 16-bit raw PCM. Normally, you will be wanting to pipe it into a raw PCM player like <b><a href="/docs/linux/man/1-aplay/">aplay</a></b>(1) to actually output it to a sound device. Be sure to lower the volume beforehand to avoid nasty surprises that come with square waves. By default, bsvplay will mix 1:1 square:sine waves to give a medium tone hardness.</p> <h2>Options</h2>
<dl> 
<dt><b>-q</b> <i>part</i></dt> 
<dd>Part to mix square waves in (default: 1.0)</dd> 
<dt><b>-i</b> <i>part</i></dt> 
<dd>Part to mix sine waves in (default: 1.0). If <b>-q2 -i1</b> is specified for example, the final PCM output will consist of 2/3*squarepcm + 1/3*sinpcm.</dd> 
<dt><b>-r</b> <i>rate</i></dt> 
<dd>PCM sample rate (default: 48000 Hz)</dd>
</dl> <h2>File format / PLAY statements</h2>
<p>The file format qplay expects is of course not BASIC, but raw PLAY command strings. Lines that start with a leading hash mark ('<b>#</b>') are ignored.</p>
<p>Commands are case insensitive and whitespace is mostly ignored. The original QBasic manpage is slightly incorrect; below is what qplay supports.</p> <h3>Octave commands</h3>
<dl> 
<dt><b>o</b><i>n</i></dt> 
<dd>Sets the current octave. There are seven octaves, <i>n</i> = 0–6.</dd> 
<dt><b>&gt;</b></dt> 
<dd>Increases octave by 1. The upper octave limit in QBasic was 6; qplay has a limit of 9.</dd> 
<dt><b>&lt;</b></dt> 
<dd>Decreases octave by 1. Octave cannot drop below 0.</dd>
</dl> <h3>Tone commands</h3>
<dl> 
<dt><b>A</b> - <b>G</b></dt> 
<dd>Plays a note in the range A–G. The number sign (<b>#</b>) or the plus sign (<b>+</b>) after a note specifies sharp; a minus sign (<b>-</b>) specifies flat. <b>N</b> <i>n</i> Plays note <i>n</i>. The range for <i>n</i> is 0–84 (in the seven possible octaves, there are 84 notes); <i>n</i> = 0 means a rest.</dd>
</dl> <h3>Suffixes</h3>
<dl> 
<dt><b>#</b> or <b>+</b></dt> 
<dd>Follows a specified note and turns it into a sharp.</dd> 
<dt><b>-</b></dt> 
<dd>Follows a specified note and turns it into a flat.</dd>
</dl> <h3>Duration commands</h3>
<dl> 
<dt><b>L</b> <i>n</i></dt> 
<dd>Sets the length of each note. L4 is a quarter note, L1 is a whole note, etc. The range for <i>n</i> is 1–64. The length may also follow the note when a change of length only is desired for a particualr note. For example, A16 can be equivalent to L16A.</dd> 
<dt><b>MN</b></dt> 
<dd>Sets &quot;music normal&quot; so that each note will play 7/8 of the time determined by the length (L).</dd> 
<dt><b>ML</b></dt> 
<dd>Sets &quot;music legato&quot; so that each note will play the full period set by lengt (L).</dd> 
<dt><b>MS</b></dt> 
<dd>Sets &quot;music staccato&quot; so that each note will play 3/4 of the time determined by the length (L).</dd>
</dl> <h3>Tempo commands</h3>
<dl> 
<dt><b>P</b> <i>n</i></dt> 
<dd>Specifies a pause, ranging from 1–64. This option corresponds to the length of each note, set with L n. <b>T</b> <i>n</i> Sets the &quot;tempo&quot;, or the number of L4 quarter notes in one minute. The range for n is 32–255. The default for n is 120.</dd> 
<dt><b> .</b></dt> 
<dd>A period after a note causes the note to play 3/2 times the length determined by L (length) times T (tempo). The period has the same meaning as in a musical score. Multiple periods can appear after a note. Each period adds a length equal to one-half the length of the previous period. For example, the command <b>A.</b> plays 1 + 1/2, or 3/2 times the length, and <b>A..</b> plays 1 + 1/2 + 1/4, or 7/4 times the length. Periods can appear after a pause (P). In this case, the pause length is scaled in the same way notes are scaled.</dd>
</dl> <h3>Variables</h3>
<dl> 
<dt><b>X(</b><i>var</i><b>)</b></dt> 
<dd>Play the string in the variable <i>var</i>.</dd>
</dl>
<p>Variable definitions in qplay syntax are for example:</p>

<pre>	$var = &quot;CDEF&quot;;</pre>
<p>and they must stand on a single line.</p> <h2>Examples</h2>
<pre>	echo &quot;L16O2CDEFGAB&gt;CDEFGAB&gt;L4C&quot; | qplay - | aplay -fdat -c1</pre>
<p>will play a tone ladder.</p> <h2>See also</h2>
<p><b><a href="/docs/linux/man/1-aplay/">aplay</a></b>(1), <b>bsvplay</b>(1), <b>hxtools</b>(7)</p>
