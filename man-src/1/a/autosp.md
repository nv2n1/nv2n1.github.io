---

title: "autosp(1)"
name: "autosp"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autosp/"
description: "autosp – preprocessor to generate note-spacing commands for MusiXTeX scores"
---

<p>autosp – preprocessor to generate note-spacing commands for MusiXTeX scores</p>
 <h2>SYNOPSIS</h2>
<p>autosp [-v | --version | -h | --help]</p><p>autosp [-d | --dotted] [-l | --log] infile[.aspc] [outfile[.tex]]</p><h2>DESCRIPTION</h2>
<p>This program makes it easier to create MusiXTeX scores by converting (non-standard) commands of the form \anotes ... \en (or \an ... \en) into one or more conventional note-spacing commands (\notes \Notes \NOtes ...), determined by the actual note values, with \sk spacing commands inserted as necessary. The coding for an entire measure can be entered one part at a time, without concern for note-spacing changes within the part or spacing requirements of other parts.</p>
<p>For example, if applied to</p>
<pre>    \anotes\qa J\qa K&amp;\ca l\qa m\ca n\en 
</pre><p><b>autosp</b> generates</p><pre>    \Notes\qa J\sk\qa K\sk&amp;\ca l\qa m\sk\ca n\en
</pre>
<p>Typically, an \anotes command generates several conventional note-spacing commands.</p>
<p>If the <i>infile</i> argument does not have an .aspc extension, input is taken from <i>infile</i>.aspc if that file exists.</p>
<p>If the <i>outfile</i> argument does not have a .tex extension, output is sent to <i>outfile</i>.tex. If no <i>outfile</i> argument is provided, output will go to <i>infile</i>.tex (or to <i>infile</i>.ltx if a \documentclass declaration is encountered).</p>
<p>For \anotes commands, line breaks and spaces may precede note segments, allowing more flexible source formatting; the line breaks and spaces will be elided from the output.</p>
<p>For example,</p>
<pre>  \an
    \ibl0K0\qb0K\nbbl0\qb0{.K}\tbbbl0\tbbl0\tql0L&amp;
    \ibbl1m{-2}\qb1{.m}\tbbbl1\tbbl1\qb1l\tql1k\en
</pre><p>is acceptable and generates</p><pre>  \notesp\ibl0K0\qb0K&amp;\ibbl1m{-2}\qb1{.m}\en
  \nnotes\sk&amp;\tbbbl1\tbbl1\qb1l\en
  \notesp\nbbl0\qb0{.K}&amp;\tql1k\en
  \nnotes\tbbbl0\tbbl0\tql0L&amp;\sk\en
</pre>

<p>If the <b>-l</b> ( <b>--log</b> ) option is used, a very detailed log <i>infile</i>.alog is generated.</p>
<p>If the <b>-d</b> ( <b>--dotted</b> ) option is used, <i>dotted</i> beam notes of the form \qb{<i>n</i>}{<b>.</b><i>p</i>} are <i>not</i> given extra space; it is assumed that the subsequent note will be shifted by a \roff-like command or a spacing command such as \qsk or \hqsk. Commands of the form \qlp{<i>p</i>}, \qlpp{<i>p</i>}, ..., \qpb{<i>n</i>}{<i>p</i>} and \qppb{<i>n</i>}{<i>p</i>} are always spaced as indicated.</p>
<p>If there is a single staff, consecutive whole-bar rest bars are merged into a multi-bar rest. Bar-centered rests can be coded using the standard \def\atnextbar notation but the non-standard command \Cpause (or \Cp) in a note segment also generates a bar-centered rest.</p>
<p>Spacing commands \sk and \bsk in the source are discarded, but not &quot;small&quot; skips \hsk, \qsk, \tqsk, \hqsk or \qqsk, or the small &quot;backward&quot; skips \hbsk, \bqsk, \btsk, or \bhsk. Moreover, non-standard commands \QQsk, \HQsk \TQsk and \Qsk in the source generate &quot;global&quot; skips; i.e., the effect of \qqsk, \hqsk, \tqsk or \qsk, respectively, in <i>every</i> staff. These ensure that staffs remain synchronized if additional spacing is needed in any staff(s).</p>
<p>Global skips may also be obtained within collective-coding sequences by using up to four successive commas to get the effects of \QQsk, \HQsk, \TQsk or \Qsk, respectively. Global skips \tqsk (or, for double-flats, \qsk) are automatically inserted before accidentals ('^', '_', '=', '&lt;', '&gt;') on collective-coding notes (except when the preceding note is &quot;virtual&quot;; i.e., a skip). If this automatic additional spacing is <i>not</i> wanted in some context, it may be avoided by replacing the accidental in the collective-coding sequence by any of the <i>explicit</i> accidental commands: \sh, \fl, \na, \smallsh, \bigsh, etc. If the automatic spacing is insufficient, the spacing may be increased by adding sufficient commas or using a conventional notes command instead of \an.</p>

<p>A note segment can be completely empty, but if a note segment should start with or contain a &quot;space,&quot; the note-value of that space must be made explicit with a command of the form \ha{*}, \qa{.*}, \qa{*}, \ca{*}, etc.</p>
<p>From version 2017-06-14, the effects of \TransformNotes calls are implemented by the <b>autosp</b> pre-processor. This enables use of musixlyr in <b>autosp</b> scores; musixlyr.tex is incompatible with the musixtnt.tex implementation of \TransformNotes.</p>
<p>All other conventional MusiXTeX commands are output exactly as given in the input.</p>

 <h2>OPERATION</h2>
<p><b>autosp</b> determines the spacing for ordinary notes from the note commands themselves; for example,</p>
<dl> 
<dt>+</dt> 
<dd>\qa, \qu, \ql, \qp result in \NOtes;</dd> 
<dt>+</dt> 
<dd>\ca, \cu, \cl, \ds result in \Notes;</dd>
</dl>
<p>and so on.</p>
<p>The spacing for <i>beamed</i> notes is determined by the beam multiplicity, so that \ib... results in \Notes, \ibb... results in \notes, etc.</p>
<p>Collective coding of note sequences (including accidentals and dots) is handled by expanding the sequence into a sequence of individual note commands.</p>

<p><b>autosp</b> scales notes by the relevant instrument-size value.</p>
 <h2>LIMITATIONS</h2>
<p><b>autosp</b> assumes that &amp; and | (rather than \nextinstrument and \nextstaff) are used to separate instruments and staffs.</p>

<p>Appoggiaturas and grace notes are recognized by the use of \tinynotesize; note-spacing of 1.45\elemskip is used. If this isn't suitable and can't be corrected with a small skip, a \vnotes command with any desired spacing can be used.</p>
<p><b>autosp</b> supports <i>x-tuplets</i> introduced using \xtuplet{<i>x</i>} or \xxtuplet{<i>x:y</i>} and <i>triplets</i> introduced using any of the following commands (regardless of any re-definition of \txt or \tuplettxt):</p>
<pre>  \triolet
  \uptrio
  \downtrio
  \uptuplet
  \downtuplet
</pre><p><b>autosp</b> assumes that an x-tuplet is to be played in (<i>x</i>-1)/<i>x</i> of the apparent x-tuplet duration. So, for example, a triplet in eighths is assumed to be played in the time of one quarter note. If this assumption isn't valid, the x-tuplet must be coded explicitly using a suitable \vnotes command; see the first measure of barsant2.aspc for an example of a non-standard x-tuplet: a 5-tuple of 64th notes with an intended duration of <i>six</i> 64ths.</p><p>In some polyrhythmic scores, the \txt numeral may be displaced, even if the notes themselves are correctly spaced. In these cases, it is possible to suppress the normal output of \txt by using the non-standard commands \Triolet (no arguments) or \Xtuplet{k}\ and placing a numeral at the correct location using \zcn (i.e., \zcharnote).</p>
<p><b>autosp</b> can deal with simultaneous x-tuplets in multiple staffs provided the x values and total note durations are identical.</p>
<p>In some baroque scores, particularly by J.S. Bach, a beamed sixteenth note is vertically aligned with the third note of a triplet of eighth notes in another staff (implying that they should be sounded simultaneously); e.g.,</p>
<pre>    \ibl0L0\qb0{.L}\tqql0L
</pre><p>would be played as if notated</p><pre>    \uptrio{b}10\ql L\hroff{\cl L}
</pre><p>The following coding will align the beamed sixteenth note with the third note of a triplet in another staff:</p><pre>    \ibl0L0\qb0{.L}\hbsk\tqql0L
</pre><p>and, similarly, for triplets of sixteenth notes:</p><pre>    \ibbu0J0\qb0{.J}\hbsk\nqqqu0J\qb0{.J}\hbsk\tqqqu0J
</pre><p>Generally, user-defined macros are not processed or expanded; however, definitions of the form</p><pre>    \def\atnextbar{\znotes ... \en}
</pre><p>generate definitions that do take account of \TransformNotes.</p><p>All staffs are assumed to have the same meter; see kinder2.aspc for an example of how to work around this.</p>
<p><b>autosp</b> may not be effective for music with more than one voice in a single staff. It might be advisable to use a separate staff for each voice, to avoid \anotes when necessary, or to omit certain voices initially and add them into the resulting TeX file.</p>
 <h2>EXAMPLES</h2>
<p>See files quod2.aspc, kinder2.aspc, geminiani.aspc and barsant2.aspc for scores suitable for input to <b>autosp</b>. The program <b>tex2aspc</b> can be used to convert &quot;legacy&quot; MusiXTeX scores to .aspc format.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-msxlint/">msxlint</a></b>(1) <b><a href="/docs/linux/man/1-tex2aspc/">tex2aspc</a></b>(1)</p>
<p>musixdoc.pdf</p>
 <h2>AUTHOR</h2>
<p>This program and manual page were written by Bob Tennent &lt;rdt@cs.queensu.ca&gt;.</p>
