---

title: "yaps(1)"
name: "yaps"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaps/"
description: "YAPS – converts an abc file to a PostScript file"
---

<p><b>YAPS</b> - converts an abc file to a PostScript file</p> <h2>SYNOPSIS</h2>
<pre><code>yaps abc file [-d] [-e &lt;list&gt;] [-E] [-l] [-M XXXxYYY] [-N] [-k nn] [-o file name] [-P -ss] [-s XX] [-V][-ver] [-x] [-OCC]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>For debugging only. Displays the internal data structures used in the program.</dd> 
<dt><b>-e &lt;list&gt;</b></dt> 
<dd>Draws tunes with reference numbers in a comma separated list. Spaces are not allowed but a range of reference numbers can be specified. For example, 1,3,7-10.</dd> 
<dt><b>-E</b></dt> 
<dd>Generates Encapsulated Postscript output.</dd> 
<dt><b>-M XXXxYYY</b></dt> 
<dd>Set margin sizes in points where 28.3 points = 1cm and 72 points = 1 inch.</dd> 
<dt><b>-N</b></dt> 
<dd>Adds page numbering.</dd> 
<dt><b>-k [nn]</b></dt> 
<dd>Adds bar numbering. If number nn is included, then every nn'th bar is numbered. Otherwise all bars are numbered.</dd> 
<dt><b>-o filename</b></dt> 
<dd>Specifies the output postscript file name.</dd> 
<dt><b>-P ss</b></dt> 
<dd>Specifies the paper size where 0 is A4 and 1 is US Letter or XXXxYYY sets the paper size in point units. <br/> units.</dd> 
<dt><b>-s XX</b></dt> 
<dd>Specifies the scaling factor (default is 0.7)</dd> 
<dt><b>-V</b></dt> 
<dd>Voices are printed out separately for a multi-voice tune. Otherwise they <br/> are interleaved.  </dd> 
<dt><b>-ver</b></dt> 
<dd>Prints version number and exits.</dd> 
<dt><b>-x</b></dt> 
<dd>Print tune number in X: field</dd> 
<dt><b>-OCC</b></dt> 
<dd>Required if the tune uses the old convention for chords delineated with +..+ instead of [...].  </dd>
</dl> <h2>FEATURES</h2>
<p>* Uses the abc2midi parsing code, so hopefully compatibility with abc2midi will be good.</p>
<p>* Measures the width of lyric text for lyric typesetting.</p>
<p>* Uses dynamically extensible data structures in most places, so you should not be restricted by compiled-in limits.</p>
<p>* Multiple voices drawn with notes played at the same time aligned.</p>
<p>* Supports special characters using ISO latin 1 font. Special characters are created with a TeX-like code e.g. ´E or a 3 digit octal code e.g. 315 .</p>
<p>* Supports the following clefs : baritone, tenor, alto, mezzo, soprano, treble, bass. Recommended use is</p>
<p>* Invisible rests (x) are displayed like normal rests.</p>
<p>* Nonnumeric voice id's, eg. V: soprano are accepted.</p>
<p> <br/> I:clef=bass</p>
<p>To make it easier to enter tunes in clefs othan than treble clef, yaps supports I:octave=-1 to indicate that a C in the tune represents the note one octave below the pitch defined in the abc standard. These may be combined in one I: statement e.g.</p>
<p>I:clef=bass octave=-2</p>
<p>You can also use clefs that are one, two or three octaves higher or lower than normal using e.g. treble-8, treble+15, treble-22. The clef is drawn with a small 8, 15 or 22 above or below the clef symbol. The clef= and octave= commands may also go in the K: field e.g.</p>
<p>K:G clef=bass-8 octave=-3</p>
<p>Note that there is an incompatibility between the behaviour of yaps and the behaviour of abc2ps 1.3.3. abc2ps 1.3.3 does not support the I:octave=N command, but selecting certain clefs causes it to automatically transpose by several octaves. You can produce abc that works for both by following the clef change with an I:octave=N command to do the transpose that abc2ps does automatically.</p>
<p>* Produces boxed part labels.</p>
<p>* Supports the segno symbol with !segno! and coda with !coda! . Other musical instructions such as !fine! and !D.C.! come out as text. * Supports the U: field for abbreviating symbols to single characters. e.g.</p>
<p>U:S = !segno!</p>
<p>allows S to be used to produce the segno symbol. Currently this only allows new symbols to be defined and does not allow the existing pre-defined symbols M,L,R,H and T to be altered.</p>
<p>* Supports the !red! and !black! instructions for switching from black to red or vice-versa.</p>
<p>* Supports the following abc2ps extensions to abc :</p>
<p> <br/> %%newpage - start a new page, <br/> %%vskip N - adds vertical space of N points. If N is followed by <br/> 'cm' or 'in' the units are taken as centimetres or <br/> inches instead of points e.g. 4cm. <br/> %%text - print text <br/> %%centre (or %%center for Americans) - print centred text. <br/> If %%text or %%centre appear in the header, the text appears above <br/> the tune.</p>
<p> <br/> %%staffsep SIZE - set the vertical blank space between 2 consecutive <br/> music staves.</p>
<p> <br/> %%titleleft N - select title placed to the left or centred. N = 1 <br/> places the title on the left while N = 0 centres it. <br/> %%titlecaps - title is displayed in upper case (capital) letters. <br/> %%textfont NAME SIZE - select font called NAME and point size SIZE <br/> for text produced by %%text or %%centre. If only NAME is given, the <br/> font stays the same size. Likewise, if '-' is given as the NAME, <br/> only the font size changes. <br/> %%titlefont NAME SIZE - select font for title. <br/> %%subtitlefont NAME SIZE - select font for titles after the first <br/> title. <br/> %%composerfont NAME SIZE - select font for words in C: and O: fields <br/> and part specifier (P: in header). <br/> %%wordsfont NAME SIZE - select font for words in W: fields. <br/> %%partsfont NAME SIZE - select font for boxed parts and <br/> !instruction! . <br/> %%vocalfont NAME SIZE - select font for words in w: fields. <br/> %%gchordfont NAME SIZE - select font for guitar chords in the music. <br/> (It is advisable not to change the font name for the last two, since <br/> the program calculates the width of strings using default fonts) <br/> %%titlespace, %%subtitlespace, %%textspace, %%composerspace, <br/> %%wordsspace, %%partsspace, %%vocalspace and %%gchordspace <br/> determine the amount of space left above the relevant type <br/> of text. Each of these should be followed by a size in points <br/> or value in centrimetres or inches. <br/> e.g. %%composerfont 3 <br/> %%titlefont 2cm</p>
<p>* Supports placing of accompaniment chords either above or below the <br/> stave.</p>
<p> <br/> %%chordsabove - places accompaniment chords above the stave <br/> (default). <br/> %%chordsbelow - places accompaniment chords below the stave.</p>
<p>* Supports optional text enclosed in quotes before and after the <br/> tempo specification in the Q: field. This extension comes from <br/> abc2ps.</p>
 <h2>AUTHOR</h2>
<p>James Allwright &lt;J.R.Allwright@westminster.ac.uk&gt;</p> <h2>SUPPORTED</h2>
<p>Seymour Shlien &lt;fy733@ncf.ca&gt;</p>
<p>More complete documentation can be found in abcguide.txt which comes with the abcMIDI distribution package.</p> <h2>VERSION</h2>
<p>This man page describes version 1.39 August 13 2005.</p>
