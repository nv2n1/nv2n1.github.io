---
title: "speaker(4)"
name: "speaker"
section: "4"
letter: "s"
url: "/docs/linux/man/4-speaker/"
description: "speaker, spkr – console speaker device driver"
---

<p><code>speaker</code>, <code>spkr</code> – console speaker device driver</p> <h2>SYNOPSIS</h2>
<pre><code>device speaker
#include &lt;dev/speaker/speaker.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The speaker device driver allows applications to control the PC console speaker on an IBM-PC--compatible machine running FreeBSD.</p>
<p>Only one process may have this device open at any given time; <a href="/docs/linux/man/2-open/">open</a>(2) and <a href="/docs/linux/man/2-close/">close</a>(2) are used to lock and relinquish it. An attempt to open when another process has the device locked will return -1 with an <code>EBUSY</code> error indication. Writes to the device are interpreted as `play strings' in a simple ASCII melody notation. An <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) request for tone generation at arbitrary frequencies is also supported.</p>
<p>Sound-generation does not monopolize the processor; in fact, the driver spends most of its time sleeping while the PC hardware is emitting tones. Other processes may emit beeps while the driver is running.</p>
<p>Applications may call <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) on a speaker file descriptor to control the speaker driver directly; definitions for the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) interface are in <code>&lt;dev/speaker/speaker.h&gt;</code>. The <code>tone_t</code> structure used in these calls has two fields, specifying a frequency (in Hz) and a duration (in 1/100ths of a second). A frequency of zero is interpreted as a rest.</p>
<p>At present there are two such <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls. <code>SPKRTONE</code> accepts a pointer to a single tone structure as third argument and plays it. <code>SPKRTUNE</code> accepts a pointer to the first of an array of tone structures and plays them in continuous sequence; this array must be terminated by a final member with a zero duration.</p>
<p>The play-string language is modeled on the PLAY statement conventions of IBM Advanced BASIC 2.0. The <code>MB</code>, <code>MF</code>, and <code>X</code> primitives of PLAY are not useful in a timesharing environment and are omitted. The `octave-tracking' feature and the slur mark are new.</p>
<p>There are 84 accessible notes numbered 1-84 in 7 octaves, each running from C to B, numbered 0-6; the scale is equal-tempered A440 and octave 3 starts with middle C. By default, the play function emits half-second notes with the last 1/16th second being `rest time'.</p>
<p>Play strings are interpreted left to right as a series of play command groups; letter case is ignored. Play command groups are as follows:</p>
<dl> 
<dt><code>CDEFGAB</code></dt> 
<dd>Letters A through G cause the corresponding note to be played in the current octave. A note letter may optionally be followed by an “<i>accidental sign</i>”, one of # + or -; the first two of these cause it to be sharped one half-tone, the last causes it to be flatted one half-tone. It may also be followed by a time value number and by sustain dots (see below). Time values are interpreted as for the L command below.</dd> 
<dt><code>O</code> <b>n</b></dt> 
<dd>If <b>n</b> is numeric, this sets the current octave. <b>n</b> may also be one of <code>L</code> or <code>N</code> to enable or disable octave-tracking (it is disabled by default). When octave-tracking is on, interpretation of a pair of letter notes will change octaves if necessary in order to make the smallest possible jump between notes. Thus ``olbc'' will be played as ``olb&gt;c'', and ``olcb'' as ``olc&lt;b''. Octave locking is disabled for one letter note following &gt;, &lt; and O[0123456]. (The octave-locking feature is not supported in IBM BASIC.)</dd> 
<dt><code>&gt;</code></dt> 
<dd>Bump the current octave up one.</dd> 
<dt><code>&lt;</code></dt> 
<dd>Drop the current octave down one.</dd> 
<dt><code>N</code> <b>n</b></dt> 
<dd>Play note <b>n</b>, <b>n</b> being 1 to 84 or 0 for a rest of current time value. May be followed by sustain dots.</dd> 
<dt><code>L</code> <b>n</b></dt> 
<dd>Sets the current time value for notes. The default is <code>L4</code>, quarter or crotchet notes. The lowest possible value is 1; values up to 64 are accepted. <code>L1</code> sets whole notes, <code>L2</code> sets half notes, <code>L4</code> sets quarter notes, etc.</dd> 
<dt><code>P</code> <b>n</b></dt> 
<dd>Pause (rest), with <b>n</b> interpreted as for <code>L</code> <b>n</b>. May be followed by sustain dots. May also be written <code>~</code>.</dd> 
<dt><code>T</code> <b>n</b></dt> 
<dd>Sets the number of quarter notes per minute; default is 120. Musical names for common tempi are: <pre>        	Tempo    	Beats Per Minute
very slow	Larghissimo
        	Largo    	40-60
         	Larghetto    	60-66
        	Grave
        	Lento
        	Adagio       	66-76
slow    	Adagietto
        	Andante   	76-108
medium   	Andantino
        	Moderato	108-120
fast    	Allegretto
        	Allegro   	120-168
        	Vivace
        	Veloce
        	Presto    	168-208
very fast	Prestissimo</pre> </dd> 
<dt><code>M[LNS]</code></dt> 
<dd>Set articulation. <code>MN</code> (<code>N</code> for normal) is the default; the last 1/8th of the note's value is rest time. You can set <code>ML</code> for legato (no rest space) or <code>MS</code> for staccato (1/4 rest space).</dd>
</dl>
<p>Notes (that is, <code>CDEFGAB</code> or <code>N</code> command character groups) may be followed by sustain dots. Each dot causes the note's value to be lengthened by one-half for each one. Thus, a note dotted once is held for 3/2 of its undotted value; dotted twice, it is held 9/4, and three times would give 27/8.</p>
<p>A note and its sustain dots may also be followed by a slur mark (underscore). This causes the normal micro-rest after the note to be filled in, slurring it to the next one. (The slur feature is not supported in IBM BASIC.)</p>
<p>Whitespace in play strings is simply skipped and may be used to separate melody sections.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/speaker</dt> 
<dd>speaker device file</dd>
</dl> <h2>SEE ALSO</h2>
<p>spkrtest(8)</p> <h2>HISTORY</h2>
<p>The <code>speaker</code> device appeared in FreeBSD 1.0.</p> <h2>AUTHORS</h2>
<p>Eric S. Raymond &lt;<a href="mailto:esr@snark.thyrsus.com">esr@snark.thyrsus.com</a>&gt;, June 1990</p> <h2>PORTED BY</h2><p>Andrew A. Chernov &lt;<a href="mailto:ache@astral.msk.su">ache@astral.msk.su</a>&gt;</p> <h2>BUGS</h2>
<p>Due to roundoff in the pitch tables and slop in the tone-generation and timer hardware (neither of which was designed for precision), neither pitch accuracy nor timings will be mathematically exact. There is no volume control.</p>
<p>The action of two or more sustain dots does not reflect standard musical notation, in which each dot adds half the value of the previous dot modifier, not half the value of the note as modified. Thus, a note dotted once is held for 3/2 of its undotted value; dotted twice, it is held 7/4, and three times would give 15/8. The multiply-by-3/2 interpretation, however, is specified in the IBM BASIC manual and has been retained for compatibility.</p>
<p>In play strings which are very long (longer than your system's physical I/O blocks) note suffixes or numbers may occasionally be parsed incorrectly due to crossing a block boundary.</p>
