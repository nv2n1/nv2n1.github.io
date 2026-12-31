---

title: "midi2abc(1)"
name: "midi2abc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-midi2abc/"
description: "midi2abc – program to convert MIDI format files to abc notation"
---

<p><b>midi2abc</b> - program to convert MIDI format files to abc notation</p> <h2>SYNOPSIS</h2>
<pre><code>midi2abc -f infile [-xa] [-ga] [-a acbeats] [-m time signature] [-ppu parts per unit] [-aul denominator of unit length] [-gu] [-b bars] [-Q tempo] [-u pulses] [-k key] [-c channel] [-obpl] [-bpl bars] [-bps bars] [-o filename] [-s] [-sr units] [-sum] [-nb] [-nt] [-splitvoices] [-midigram] [-mftext] [-mftextpulses] [-nogr] [-title string] [-origin string][-midinotes]</code></pre><h2>DESCRIPTION</h2>
<p><i>midi2abc</i> takes a MIDI format file and converts it to something as close as possible to abc text format. The user then has to add text fields not present in the MIDI header and possibly tidy up the abc note output.</p>
<p>The output of midi2abc is printed to the screen. To save it to a file, use the redirection operator, (e.g. <i>midi2abc -f file.mid &gt; file.abc</i>) or specify the output file using the -o option.</p>
<p>Use only one or none of the options -u -gu, -b and -Q. Midi2abc normally converts the MIDI time units into quantum units normally corresponding to the abc 1/16th note or 1/32nd note. If none of these is present, the program will use the PPQN information in the MIDI header to compute the suitable conversion factor. For most MIDI files on the web, it is recommended to rely on the MIDI header information and not use any of the options other than the formatting options.</p>
<p>The program will extract the time signature information from the MIDI file if it is present. Otherwise it will assume 4/4 or you could specify it with -m. option.</p>
<p>If the tune has an anacrusis, you can use either the -ga or -xa option to estimate the its length. Alternatively, you can specify its value using the -a option. The anacrusis is specified in half unit lengths, where the unit length is defined by the L: field. For example if L: 1/8, then a quarter note would be indicated by the value 4, (4 1/16 units).</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-a <i>acbeats</i></b></dt> 
<dd>where acbeats specifies the anacrusis in half unit lengths.</dd> 
<dt><b>-xa</b></dt> 
<dd>extract the anacrusis from file by finding the first strong note</dd> 
<dt><b>-ga</b></dt> 
<dd>guess the anacrusis by minimizing the number of ties across bars</dd> 
<dt><b>-m <i>time signature</i></b></dt> 
<dd>time signature</dd> 
<dt><b>-b <i>bars</i></b></dt> 
<dd>number of bars wanted in output</dd> 
<dt><b>-Q <i>tempo</i></b></dt> 
<dd>tempo in quarter-notes per minute</dd> 
<dt><b>-u pulses<i></i></b></dt> 
<dd>Allows you to specify directly the number of midi pulses per abc time unit.</dd> 
<dt><b>-ppu parts per abc unit length<i></i></b></dt> 
<dd>Normally, the smallest note unit that midi2abc can extract is half the L: unit length.This is called the quantum unit. Thus for L: 1/8, midi2abc can extract 1/16 notes but not 1/32 notes. You can change this by specifying -ppu 4 for example. The number of parts should be a power of 2.</dd> 
<dt><b>-aul denominator of abc unit length<i></i></b></dt> 
<dd>Normally midi2abc chooses a unit length of 1/8 or 1/16 depending upon the time signature. For time signatures smaller than 3/4 the L: 1/16 is used and for larger time signatures L: 1/8 is used. You can specify the unit length to be used using this parameter. Thus -aul 32 will cause midi2abc to use a unit length of 1/32 nd note.</dd> 
<dt><b>-gu</b></dt> 
<dd>Tells midi2abc to estimate the number of midi pulses per abc time unit from the note duration or spacing in the MIDI file.</dd> 
<dt><b>-gk</b></dt> 
<dd>Tells midi2abc to guess the key signature by minimizing the number of accidentals even if the key signature is already specified in the MIDI file. By default the key signature is the one specified in the MIDI file. If it is not specified, then the program guesses the key signature by minimizing accidentals.</dd> 
<dt><b>-k <i>key</i></b></dt> 
<dd>key signature: -6 to 6 sharps.</dd> 
<dt><b>-c <i>channel</i></b></dt> 
<dd>select only this midi channel.</dd> 
<dt><b>-f <i>infile</i></b></dt> 
<dd>input file in midi format</dd> 
<dt><b>-o <i>output file</i></b></dt> 
<dd>specifies the output abc file name.</dd> 
<dt><b>-s</b></dt> 
<dd>do not discard very short notes.</dd> 
<dt><b>-sr <i>quantum units</i></b></dt> 
<dd>do not notate a short rest smaller than the specified size after a note. If the size (in quantum units) is zero, nothing is done. For larger values, the rest is absorbed into the preceding note. In other words, the preceding note is lengthened to include that rest.</dd> 
<dt><b>-sum</b></dt> 
<dd>print a short summary of the input midi file.</dd> 
<dt><b>-nb</b></dt> 
<dd>do not look for broken rhythms</dd> 
<dt><b>-nt</b></dt> 
<dd>do not look for triplets</dd> 
<dt><b>-obpl</b></dt> 
<dd>Print only one bar per line instead of 4. For complex music this improves the readability and avoids some problems with some abc to postscript converters. This option is deprecated.</dd> 
<dt><b>-nogr</b></dt> 
<dd>(No note grouping.) Inserts a space between all notes. It makes a less pretty postscript file but it is easier to edit.</dd> 
<dt><b>-bpl nbars<i></i></b></dt> 
<dd>Print nbars of music on every line followed by a backslash.</dd> 
<dt><b>-bps nbars<i></i></b></dt> 
<dd>When nbars have been printed (including those lines joined by a backslash continuation) go to a new line (with no backslash).</dd> 
<dt><b>-splitvoices</b></dt> 
<dd>This parameter handles polyphonic chords by splitting an entire voice into multiple voices. (A polyphonic chord is a chord composed of notes that do not start or end at the same time.) Normally, midi2abc joins the longer notes to the notes in the following chord using ties. Here is an example: [Bd-]d [Bd-]d|. This should be separated into two voices ideally Bz Bz and d2 d2. However, the separation is not unique. Bz d2 and d2 Bz are also ok.</dd> 
<dt><b>-midigram</b></dt> 
<dd>When this option appears, all other options are ignored and no abc file is produced. Instead a list of all notes in the MIDI file are printed in a fixed format. Each line represents a pair of MIDI note on/off event. The line contains the on/off time of the note, its track number, channel number, midi pitch and midi velocity. The last record indicates the duration of the MIDI file in MIDI pulse units. The output is designed to go into a graphical user interface which will produce a graphical representation (piano roll).</dd> 
<dt><b>-mftext</b></dt> 
<dd>When this option appears, all other options are ignored and no abc file is produced. Instead a list of all the MIDI commands are printed. The output is designed to go into a graphical user interface provided by runabc.tcl.</dd> 
<dt><b>-mftextpulses</b></dt> 
<dd>Same as -mftext except the time units is in midi pulses.</dd> 
<dt><b>-title string<i></i></b></dt> 
<dd>Replaces the default title field following T: with the given string.</dd> 
<dt><b>-origin string<i></i></b></dt> 
<dd>Adds an O: field with the given string.</dd> 
<dt><b>-midinotes</b></dt> 
<dd>Like -mftext, this option outputs the midi pitches present in the midi file, where middle C is 60, the deviation of the note from the equal tempered scale in units of cents, and the pitch value in cents of the note relative to C. If the pitchbend is used, then its value follows cents in parentheses. There are 100 cents in the semitone interval. Thus a pitch half way between C and C# would have a cent value of 50. There are 1200 cents in an octave, so the pitch value of D natural would be 200. The pitch value of B natural is 1100. These values are useful for verifying the pitch values in an equaltempered scale divided into more than 12 tones. The pitch values are determined from the pitchbend value in the midi file, which is normally 8192. However, for some midi players the pitch can also be altered using sysex (System Exclusive) messages. In particular, Jef Moine's abc2svg uses the latter rather than pitchbends which act on all the notes in a channel.       </dd>
</dl> <h3>FEATURES</h3>
<p>* The key is chosen so as to minimize the number of accidentals. Alternatively, the user can specify the key numerically (a positive number is the number of sharps, a negative number is minus the number of flats).</p>
<p>* Note length can be set by specifying the total number of bars or the tempo of the piece. Alternatively the note length can be read from the file. However, by default it is deduced in a heuristic manner from the inter-note distances. This means that you do not have to use the MIDI clock as a metronome when playing in a tune from a keyboard.</p>
<p>* Barlines are automatically inserted. The user specifies the number of measures in the anacrusis before the first barline and the time signature.</p>
<p>* The program can guess how the length of the anacrusis, either by looking for the first strong note or minimizing the number of notes split by a tie across a barline.</p>
<p>* Where a note extends beyond a bar break, it is split into two tied notes.</p>
<p>* The output has 4 bars per line.</p>
<p>* Enough accidental signs are put in the music to ensure that no pitch errors occur if a barline is added or deleted.</p>
<p>* The program attempts to group notes sensibly in each bar.</p>
<p>* Triplets and broken rhythm (a&gt;b) are supported.</p>
<p>* Chords are identified.</p>
<p>* Text information from the original MIDI file is included as comments.</p>
<p>* The -c option can be used to select only 1 MIDI channel. Events on other channels are ignored.</p> <h3>LIMITATIONS</h3>
<p>midi2abc does not ...</p>
<p>* Supply tune title, composer or any other field apart from X: , K:, Q:, M: and L: - these must be added by hand afterwards, though they may have been included in the text of the MIDI file.</p>
<p>* Support duplets, quadruplets, other esoteric features.</p>
<p>* Support mid-tune key or time signature changes.</p>
<p>* Deduce repeats. The output is just the notes in the input file.</p>
<p>* Recover an abc tune as supplied to abc2midi. However, if you want to do this, &quot;midi2abc -xa -f file.mid&quot; comes close.</p> <h2>SEE ALSO</h2>
<p>abc2ps(1), <a href="/docs/linux/man/1-abc2midi/">abc2midi</a>(1), <a href="/docs/linux/man/1-abc2abc/">abc2abc</a>(1)</p> <h2>AUTHOR</h2>
<p>James Allwright &lt;J.R.Allwright@westminster.ac.uk&gt;</p> <h2>SUPPORTED</h2>
<p>Seymour Shlien &lt;fy733@ncf.ca&gt;</p> <h2>VERSION</h2>
<p>This man page describes midi2abc version 2.91 from March 09 2008.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1999 James Allwright</p>
<p>midi2abc does not work correctly if lyrics are embedded in the same track as the notes. If you are producing the MIDI file using abc2midi, use the -STFW option to ensure that the lyrics are put in a separate track.</p>
<p>midi2abc is supplied &quot;as is&quot; without any warranty. It is free software and can be used, copied, modified and distributed without fee under the terms of the GNU General Public License.</p>
