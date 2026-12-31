---

title: "abc2abc(1)"
name: "abc2abc"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abc2abc/"
description: "abc2abc – a simple abc checker/re-formatter/transposer"
---

<p>abc2abc – a simple abc checker/re-formatter/transposer</p> <h2>SYNOPSIS</h2>
<pre><code>abc2abc file [ -s ] [ -n ] [ -b ] [ -r ] [ -e ] [ -t semitones ] [ -nda ] [ -u ] [ -d ] [ -v ] [ -Vvoice number] [-Pvoice number] [-nokeys] [ -nokeyf] [ -usekey(sharps/flats)] [-useclef(treble/clef)] [ -OCC ]</code></pre><h2>DESCRIPTION</h2>
<p><b>abc2abc</b> is a simple abc checker/re-formatter/transposer. It will check whether the <i>file</i> given on the command line obeys basic abc syntax.</p>
<p>If you want to check an abc tune, it is recommended that you use <b>abc2midi</b> with the <b>-c</b> option. This performs extra checks that <b>abc2abc</b> does not do.</p>
<p>The output of <b>abc2abc</b> goes to standard output. Use redirection to save it to a file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>Rework spacing in the file (which affects how notes are beamed together when the music is printed out). This option does not appear to be working correctly.</dd> 
<dt><b>-n</b><i> X</i></dt> 
<dd>Reformats the abc file with line breaks every <i>X</i> bars.</dd> 
<dt><b>-b</b></dt> 
<dd>Don't do bar checking.</dd> 
<dt><b>-r</b></dt> 
<dd>Don't do repeat checking.</dd> 
<dt><b>-e</b></dt> 
<dd>Don't report errors.</dd> 
<dt><b>-t</b><i> n</i></dt> 
<dd>Transpose tune by <i>n</i> semitones. This function will also work with K: none or one of -nokeys or -nokeyf. If a voice is assigned to channel 10 (drum channel) using a %%MIDI channel 10 command, then this voice is never transposed.  </dd> 
<dt><b>-nda</b></dt> 
<dd>Convert double accidentals in guitar chord to another chord though strictly not correct.</dd> 
<dt><b>-u</b></dt> 
<dd>Update notation; the older notation <b>+ +</b> for chords is replaced by <b>[]</b> and <b>s s</b> for slurs is replaced by <b>()</b>.</dd> 
<dt><b>-OCC</b></dt> 
<dd>Accept the old notation for chord. Normally this is turned off, since it conflicts with abc draft standard version 2.0 for decorations (eg. +crescendo(+).</dd> 
<dt><b>-d</b></dt> 
<dd>Re-notate the tune with all note lengths doubled. The unit length specified by the L: field command is halved (e.g. L:1/8 to L:1/16).</dd> 
<dt><b>-v</b></dt> 
<dd>Re-notate the tune with all note lengths halved. The unit length specified by the L: field command is doubled (e.g. L:1/8 to L:1/4).</dd> 
<dt><b>-ver</b></dt> 
<dd>Prints version number and exits.</dd> 
<dt><b>-V</b><i> X[,Y...]</i></dt> 
<dd>For multivoiced abc files (i.e. contains V: field commands), only voices <i>X[,Y,...]</i> are copied.</dd> 
<dt><b>-P</b><i> X,[,Y...]</i></dt> 
<dd>For multivoiced abc files (i.e. contains V: field commands), all voices except <i>X[,Y...]</i> remain the same. Voices X,Y... are modified according the other runtime parameters.</dd> 
<dt><b>-X</b><i> n</i></dt> 
<dd>For a file containing many tunes, the X: reference numbers are renumbered sequentially starting from number <i>n</i>.</dd> 
<dt><b>-xref</b><i> n</i></dt> 
<dd>Only the tune with X: n is processed.</dd> 
<dt><b>-nokeys</b></dt> 
<dd>No key signature will be assumed. Instead, sharps and naturals will be placed wherever they are needed.</dd> 
<dt><b>-nokeyf</b></dt> 
<dd>No key signature will be assumed. Instead, flats and naturals will be placed wherever they are needed.</dd> 
<dt><b>-usekey sf</b></dt> 
<dd>This will force abc2abc to output the notes in the key signature keys[sf] where sf specifies the number of flats (-negative) or sharps (+positive) in the key signature. It is a number between -5 and +5 inclusive.</dd> 
<dt><b>-useclef</b></dt> 
<dd>This works with only the -t (transpose) and provided the abc file does not already have a clef command in the K: field. It does not support voices.</dd>
</dl>
<p>* Normally abc2abc will convert the deprecated notation for decorations (eg. !ppp!) to the abc version 2.0 draft standard (eg. +ppp+). If you do not wish to change to this standard include the -OCC flag.</p>
 <h2>SEE ALSO</h2>
<p><i>abcmtex</i>(1), <i><a href="/docs/linux/man/1-abc2midi/">abc2midi</a></i>(1), <i><a href="/docs/linux/man/1-midi2abc/">midi2abc</a></i>(1), <i><a href="/docs/linux/man/1-mftext/">mftext</a></i>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Anselm Lingnau &lt;lingnau@tm.informatik.uni-frankfurt.de&gt; and is now supported by Seymour Shlien &lt;fy733@ncf.ca&gt; for the GNU/Linux system.</p> <h2>VERSION</h2>
<p>This man page describes abc2abc version 2.04 from January 22 2020.</p>
