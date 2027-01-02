---
title: "similarity-tester(1)"
name: "similarity-tester"
section: "1"
letter: "s"
url: "/docs/linux/man/1-similarity-tester/"
description: "sim – find similarities in C, Java, Pascal, Modula-2, Lisp, Miranda, 8086 assembler code or in text files"
---

<p>sim – find similarities in C, Java, Pascal, Modula-2, Lisp, Miranda, 8086 assembler code or in text files</p> <h2>SYNOPSIS</h2>
<pre><code>sim_c [ -[adefFiMnOpPRsSTuv] -r N -t N -w N -o F ] file ... [ [ / | ] file ... ]
sim_text ...
sim_c++ ...
sim_java ...
sim_pasc ...
sim_m2 ...
sim_lisp ...
sim_mira ...
sim_8086 ...</code></pre><h2>DESCRIPTION</h2>
<p><i>Sim_c</i> reads the C files <i>file ...</i> and looks for segments of text that are similar; two segments of program text are similar if they only differ in layout, comment, identifiers, and the contents of numbers, strings and characters. If any runs of sufficient length are found, they are reported on standard output; the number of significant tokens in the run is given between square brackets.</p>
<p><i>Sim_c++</i> does the same for C++, <i>sim_java</i> for Java, <i>sim_pasc</i> for Pascal, <i>sim_m2</i> for Modula-2, <i>sim_mira</i> for Miranda, <i>sim_lisp</i> for Lisp, and <i>sim_8086</i> for 8086 assembler code. <i>Sim_text</i> works on arbitrary text and it is occasionally useful on shell scripts.</p>
<p>The program can be used for finding copied pieces of code in purportedly unrelated programs (with <b>-s</b> or <b>-S</b>), or for finding accidentally duplicated code in larger projects (with <b>-f</b> or <b>-F</b>).</p>
<p>If a separator <b>/</b> or <b>|</b> is present in the list of input files, the files are divided into a group of &quot;new&quot; files (before the <b>/</b> or <b>|</b>) and a group of &quot;old&quot; files; if there is no <b>/</b> or <b>|</b>, all files are &quot;new&quot;. Old files are never compared to other files. See also the description of the <b>-s</b> and <b>-S</b> options below.</p>
<p>Since the similarity tester needs file names to pinpoint the similarities, it cannot read from standard input.</p>
<p>The similarity tester takes ASCII or UTF-8 text as input, and produces a sorted list of runs in text form (default or with the <b>-d</b> or <b>-n</b> options) or in percentage form (with the <b>-p</b> option). Input in other formats, e.g. <i>.pdf</i> or <i>.doc</i> needs to be converted to ASCII or UTF-8 by preprocessing. Aggregated similarity results can be obtained by doing postprocessing on one of the forms of output.</p>
<p>There are the following options:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>All new files are compared to all files. See the section `Calculating Percentages' below.</dd> 
<dt><b>-d</b></dt> 
<dd>The output is in a <a href="/docs/linux/man/1-diff/">diff</a>(1)-like format instead of the default 2-column format. Recommended for text in languages with non-Latin alphabets.</dd> 
<dt><b>-e</b></dt> 
<dd>Each file is compared to each file in isolation. This will find all similarities between all texts involved, regardless of repetitive text, but may be slow for large numbers of files. See also `Calculating Percentages' below.</dd> 
<dt><b>-f</b></dt> 
<dd>Runs are restricted to segments with balancing parentheses, to isolate potential routine bodies (not in <i>sim_text</i>).</dd> 
<dt><b>-F</b></dt> 
<dd>The names of routines in calls are required to match exactly (not in <i>sim_text</i>).</dd> 
<dt><b>-i</b></dt> 
<dd>The names of the files to be compared are read from standard input, including a possible separator <b>/</b> or <b>|</b>; the file names must be one to a line. This option allows a very large number of file names to be specified; it differs from the @ facility provided by some compilers in that it handles file names only, and does not recognize option arguments.</dd> 
<dt><b>-M</b></dt> 
<dd>Memory usage information is displayed on standard error output.</dd> 
<dt><b>-n</b></dt> 
<dd>Similarities found are summarized by file name, position and size, rather than displayed in full.</dd> 
<dt><b>-o F</b></dt> 
<dd>The output is written to the file named <i>F</i>.</dd> 
<dt><b>-O</b></dt> 
<dd>The option settings used are shown at the beginning of the output.</dd> 
<dt><b>-p</b></dt> 
<dd>The output is given in similarity percentages; see `Calculating Percentages' below; implies <b>-s</b>.</dd> 
<dt><b>-P</b></dt> 
<dd>When reporting percentages, only the main contributor for each file is shown.</dd> 
<dt><b>-r N</b></dt> 
<dd>The minimum run length is set to <i>N</i> units; the default is 24 tokens, except in <i>sim_text</i>, where it is 8 words.</dd> 
<dt><b>-R</b></dt> 
<dd>Directories in the input list are entered recursively, and all files they contain are involved in the comparison.</dd> 
<dt><b>-s</b></dt> 
<dd>The contents of a file are not compared to itself (-s for &quot;not self&quot;).</dd> 
<dt><b>-S</b></dt> 
<dd>The contents of the new files are compared to the old files only - not between themselves.</dd> 
<dt><b>-t N</b></dt> 
<dd>In combination with the <b>-p</b> option, sets the threshold (in percents) below which similarities will not be reported; the default is 1, except in <i>sim_text</i>, where it is 20.</dd> 
<dt><b>-T</b></dt> 
<dd>Suppresses the printing of information about the input files.</dd> 
<dt><b>-u</b></dt> 
<dd>The output is not buffered and not sorted (only when reporting percentages).</dd> 
<dt><b>-v</b></dt> 
<dd>Prints the version number and compilation date on standard output, then stops.</dd> 
<dt><b>-w N</b></dt> 
<dd>The page width used is set to <i>N</i> columns; the default is 80.</dd> 
<dt><b>--</b></dt> 
<dd>(A secret option, which prints the input as the similarity checker sees it, and then stops.)</dd>
</dl>
<p>The <b>-p</b> option results in lines of the form</p>
<pre>        F consists for x % of G material
</pre><p>meaning that x<b> % of F</b>'s text can also be found in G<b>.</b> <b>Note that this relation is not symmetric; it is quite possible for one</b> <b>file to consist for 100 % of text from another file, while the other file</b> <b>consists for only 1 % of text of the first file, if their lengths differ</b> <b>enough.</b> <b>The</b> <b>-P</b> (capital P) option shows the main contributor for each file only. This simplifies the identification of a set of files A[1] ... A[n]<b>,</b> <b>where the concatenation of these files is also present.</b> <b>A threshold can be set using the</b> <b>-t</b> option. Note that the granularity of the recognized text is still governed by the <b>-r</b> option or its default.</p><p>The <b>-r</b> option controls the number of &quot;units&quot; that constitute a run. For the programs that compare programming language code, a unit is a lexical token in the pertinent language; comment and standard preamble material (file inclusion, etc.) is ignored and all strings are considered equal. For <i>sim_text</i> a unit is a &quot;word&quot; which is defined as any sequence of one or more letters, digits, or characters over 127 (177 octal), to accommodate full Unicode (UTF-8).</p>
<p>The programs can handle Unicode (UTF-16) file names under Windows.</p>
<p><i>Sim_text</i> accepts s p a c e d t e x t as normal text.</p>
<p>Once <i>sim</i> has read, stored and preprocessed the input, it will no longer run out of memory. If memory is short it will change automatically to unbuffered, unsorted output (while issuing a warning message).</p> <h2>HOW SIMILARITY IS RECOGNIZED</h2>
<p>Since computers cannot test for similarity, only for equality, all units in the input files are replaced by 16-bit tokens, such that all units that are regarded as similar are reduced to the same token. For example in <i>sim_c</i> all identifiers are replaced by the token IDF and all strings are replaced by the token STR. The secret option <b>--</b> can be used to see the resulting token sequence.</p>
<p>In <i>sim_text</i> each word is reduced to a 16-bit token using a hash function. There is a chance of 1 : 65536 that two different words get the same token value, but because recognized runs of tokens are usually several tokens long, the chances for accidental similarities are very low.</p>
<p>The sequence of tokens obtained this way is then processed as follows.</p>
<p>The default operation cycle of <i>sim</i> starts at the beginning of the token sequence of the first input file or at a position <math> <mrow><mi>X</mi></mrow> </math> in file <math> <mrow><mi>F</mi></mrow> </math> at which the previous cycle has left off. <i>Sim</i> then finds the longest segment <math> <mrow><mi>S</mi></mrow> </math> such that 1) <math> <mrow><mi>S</mi></mrow> </math> is equal to the segment starting at <math> <mrow><mi>X</mi></mrow> </math> ; 2) <math> <mrow><mi>S</mi></mrow> </math> is situated somewhere between position <math> <mrow><mi>X</mi></mrow> </math> in <math> <mrow><mi>F</mi></mrow> </math> and the end of all files; 3) <math> <mrow><mi>S</mi></mrow> </math> does not overlap with the segment starting at <math> <mrow><mi>X</mi></mrow> </math> . If the segment is at least of minimum run size, it is recorded, and the cycle starts again just after the segment at <math> <mrow><mi>X</mi></mrow> </math> ; otherwise it starts again at <math> <mrow><mi>X</mi><mo>+</mo><mn>1</mn></mrow> </math> .</p>
<p>So if the token sequence at <math> <mrow><mi>X</mi></mrow> </math> reads abcabcadefabdabcz<b>, the cycle finds</b> <math> <mrow><mi><b>S</b></mi></mrow> </math> <b> to be the abc</b> just before the end; abca<b> at </b> <math> <mrow><mi><b>X</b></mi><mo><b>+</b></mo><mn><b>3</b></mn></mrow> </math> <b> would be</b> <b>longer but overlaps with the abca</b> at <math> <mrow><mi>X</mi><mo>+</mo><mn>0</mn></mrow> </math> . The cycle then starts at <math> <mrow><mi>X</mi><mo>+</mo><mn>3</mn></mrow> </math> , and will find another match with the abc<b></b> <b>near the end.</b> <b>Finally the ab</b> after the f<b> will be matched with the ab</b> just before the cz<b>.</b> <b>So the following matches are found:</b></p>
<pre><math>
<mrow><mi>X</mi><mo>[</mo><mn>0</mn><mo>:</mo><mn>2</mn><mo>]</mo><mo>=</mo><mi>X</mi><mo>[</mo><mn>13</mn><mo>:</mo><mn>15</mn><mo>]</mo><mo>=</mo></mrow>
</math>
 abc<b></b>
<math>
<mrow><mi><b>X</b></mi><mo><b>[</b></mo><mn><b>3</b></mn><mo><b>:</b></mo><mn><b>5</b></mn><mo><b>]</b></mo><mo><b>=</b></mo><mi><b>X</b></mi><mo><b>[</b></mo><mn><b>13</b></mn><mo><b>:</b></mo><mn><b>15</b></mn><mo><b>]</b></mo><mo><b>=</b></mo></mrow>
</math>
<b> abc</b>
<math>
<mrow><mi>X</mi><mo>[</mo><mn>9</mn><mo>:</mo><mn>10</mn><mo>]</mo><mo>=</mo><mi>X</mi><mo>[</mo><mn>13</mn><mo>:</mo><mn>14</mn><mo>]</mo><mo>=</mo></mrow>
</math>
 ab<b></b>

</pre><p>This way best matches for the text in a file are found in material to the right of it, until the end of all files. The results are asymmetric: given files <i>F1</i>, <i>F2</i>, <i>F3</i>, <i>F4</i>, no matches for <i>F3</i> are reported from <i>F1</i> or <i>F2</i>, for example. As explained below under &quot;Limitations&quot;, this avoids duplicate reports of similarity and helps to keep <i>sim</i> fast.</p><h2>WHAT IS COMPARED TO WHAT</h2>
<p>The area that is searched by <i>sim's</i> cycle is called the <i>range</i>. The default range, which as we have seen above runs from the file under observation to the end of all files, is excellent for finding similarities in program files, and, when doing percentages, for getting an impression of which files are related to which files, but sometimes more control is needed. The following modifications to the range are available:</p>
<p>The <b>-a</b> option includes <i>all</i> text in the range by not stopping the search at the end of the files but rather looping back to the beginning of the files and continuing to the point where the search started. Now matches are also found in files before the present one and the results are symmetric: given files <i>F1</i>, <i>F2</i>, <i>F3</i>, <i>F4</i>, matches for <i>F3</i> will also be reported from <i>F1</i> or <i>F2</i>, if present. But matches may be reported twice, once for file <i>Fa</i> versus file <i>Fb</i>, and once for file <i>Fb</i> versus file <i>Fa</i>. The <b>-a</b> option allows a more accurate determination of similarity percentages.</p>
<p>The <b>-a</b> option is the only way to obtain symmetrical results, with information about both <i>F1</i> vs. <i>F2</i> and <i>F2</i> vs. <i>F1</i>.</p>
<p>The <b>-S</b> option removes the new files from the range, so files are only compared to the old files.</p>
<p>The <b>-s</b> option removes the file itself from the range, so a file will not be compared to itself. This is the default when reporting percentages.</p>
<p>In normal operation the whole range is searched as one unit. The <b>-e</b> option divides up the range into the separate files, and causes <i>sim</i> to compare a file to each of the other files separately. This produces the most detailed information when reporting text similarities, and the best possible results when reporting similarity percentages, but can be quite slow.</p> <h3>A Tabular Representation</h3>
<p>Input files are divided into two groups, new and old. In the absence of control options <i>sim</i> compares the files thus (for 4 new files and 6 old ones):</p>
<pre>                          n e w    /     o l d       &lt;- second file
                        1  2  3  4 / 5  6  7  8  9 10
                      |------------/------------
                 n  1 | c  c  c  c / c  c  c  c  c  c
                 e  2 |    c  c  c / c  c  c  c  c  c
                 w  3 |       c  c / c  c  c  c  c  c
                    4 |          c / c  c  c  c  c  c
       first        / / /  /  /  / / /  /  /  /  /  /
       file  -&gt;     5 |            /
                 o  6 |            /
                 l  7 |            /
                 d  8 |            /
                    9 |            /
                   10 |            /
</pre>
<p>where a c<i> indicates that the first file is compared to the second file,</i> <i>and the /</i> represents the demarcation between new and old files. The comparison range of the first files is clearly visible.</p>
<p>Using the <b>-a</b> option extends this to</p>
<pre>                          n e w    /     o l d       &lt;- second file
                        1  2  3  4 / 5  6  7  8  9 10
                      |------------/------------
                 n  1 | c  c  c  c / c  c  c  c  c  c
                 e  2 | c  c  c  c / c  c  c  c  c  c
                 w  3 | c  c  c  c / c  c  c  c  c  c
                    4 | c  c  c  c / c  c  c  c  c  c
       first        / / /  /  /  / / /  /  /  /  /  /
       file  -&gt;     5 |            /
                 o  6 |            /
                 l  7 |            /
                 d  8 |            /
                    9 |            /
                   10 |            /
</pre>
<p>Using the <b>-S</b> option instead reduces this to</p>
<pre>                          n e w    /     o l d       &lt;- second file
                        1  2  3  4 / 5  6  7  8  9 10
                      |------------/------------
                 n  1 |            / c  c  c  c  c  c
                 e  2 |            / c  c  c  c  c  c
                 w  3 |            / c  c  c  c  c  c
                    4 |            / c  c  c  c  c  c
       first        / / /  /  /  / / /  /  /  /  /  /
       file  -&gt;     5 |            /
                 o  6 |            /
                 l  7 |            /
                 d  8 |            /
                    9 |            /
                   10 |            /
</pre>
<p>Finally, using the <b>-s</b> option changes the default ranges to</p>
<pre>                          n e w    /     o l d       &lt;- second file
                        1  2  3  4 / 5  6  7  8  9 10
                      |------------/------------
                 n  1 |    c  c  c / c  c  c  c  c  c
                 e  2 |       c  c / c  c  c  c  c  c
                 w  3 |          c / c  c  c  c  c  c
                    4 |            / c  c  c  c  c  c
       first        / / /  /  /  / / /  /  /  /  /  /
       file  -&gt;     5 |            /
                 o  6 |            /
                 l  7 |            /
                 d  8 |            /
                    9 |            /
                   10 |            /
</pre><p>and the <b>-a</b>-extended ranges to</p><pre>                          n e w    /     o l d       &lt;- second file
                        1  2  3  4 / 5  6  7  8  9 10
                      |------------/------------
                 n  1 |    c  c  c / c  c  c  c  c  c
                 e  2 | c     c  c / c  c  c  c  c  c
                 w  3 | c  c     c / c  c  c  c  c  c
                    4 | c  c  c    / c  c  c  c  c  c
       first        / / /  /  /  / / /  /  /  /  /  /
       file  -&gt;     5 |            /
                 o  6 |            /
                 l  7 |            /
                 d  8 |            /
                    9 |            /
                   10 |            /
</pre> <h2>LIMITATIONS</h2>
<p>Repetitive input is the bane of similarity checking. If we have a file containing 4 copies of identical text,</p>
<pre>    A1 A2 A3 A4
</pre>
<p>where the numbers serve only to distinguish the identical copies, there are 7 non-overlapping identities: A1=A2<i>, A1=A3</i>, A1=A4<i>,</i> <i>A2=A3</i>, A2=A4<i>, A3=A4</i>, and A1A2=A3A4<i>.</i> <i>Of these, only 3 are meaningful: A1=A2</i>, A2=A3<i>, and A3=A4</i>. And for a table with 20 lines identical to each other, not unusual in a program text, there are 715 non-overlapping identities, of which at most 19 are meaningful. Reporting all 715 of them is clearly unacceptable.</p>
<p>This is remedied by <i>sim's</i> search cycle: for each position in the text, the largest segment is found of which a non-overlapping copy occurs in the text following it. That segment and its copy are then reported and scanning resumes at the position just after the segment. For the above example this results in the two identities A1A2=A3A4<i> and</i> <i>A3=A4</i>, which is quite satisfactory, and for <i>N</i> identical segments roughly <i>2 log N</i> messages are given.</p>
<p>This also works out well when the four identical segments are in different files:</p>
<pre>    File1: A1
    File2: A2
    File3: A3
    File4: A4
</pre><p>Now combined segments like A1A2<i> do not occur, and the algorithm finds</i> <i>the runs A1=A2</i>, A2=A3<i>, and A3=A4</i>, for a total of <i>N-1</i> runs, all informative.</p><h3>Calculating Percentages</h3>
<p>The above approach is unsuitable for obtaining the exact percentage of a file's content that can be found in another file, although indicative results can be obtained. Obtaining exact percentages requires comparing each file pair in isolation; this is what the <b>-ae</b> options do. Under the <b>-ae</b> options a segment File3:A3<b>, recognized in</b> <b>File4</b>, will again be recognized in File1<b> and File2</b>. In the example above it produces the runs</p>
<pre>    File1:A1=File2:A2
    File1:A1=File3:A3
    File1:A1=File4:A4
    File2:A2=File3:A3
    File2:A2=File4:A4
    File2:A2=File1:A1
    File3:A3=File4:A4
    File3:A3=File1:A1
    File3:A3=File2:A2
    File4:A4=File1:A1
    File4:A4=File2:A2
    File4:A4=File3:A3
</pre>
<p>for a total of <i>N(N-1)</i> runs.</p>
<p>When the <b>-e</b> option is used alone. <i>sim</i> will find the following runs:</p>
<pre>    File1:A1=File2:A2
    File1:A1=File3:A3
    File1:A1=File4:A4
    File2:A2=File3:A3
    File2:A2=File4:A4
    File3:A3=File4:A4
</pre><p>for a total of <i>½N(N-1)</i> runs, thus missing half the percentage contributions; in fact, File4<i> is found to have 0% in common with the</i> <i>other files.</i></p><p>If, however, the <b>-a</b> option is used alone. <i>sim</i> finds the following runs:</p>
<pre>    File1:A1=File2:A2
    File2:A2=File3:A3
    File3:A3=File4:A4
    File4:A4=File1:A1
</pre><p>for a total of <i>N</i> runs. This setting misses many of the percentage contributions, but finds something for every file.</p><h2>TIME AND SPACE REQUIREMENTS</h2>
<p>Care has been taken to keep the time requirements of all internal processes (almost) linear in the lengths of the input files, by using various tables.</p>
<p>The time requirements are quadratic in the number of files. This means that, for example, one 64 MB file processes much faster than 8000 8 kB files.</p>
<p>The program requires 6 bytes of memory for each token in the input; 2 bytes per newline (not when doing percentages); and 80 bytes for each run found.</p> <h2>EXAMPLES</h2>
<p>The call</p>
<pre>        sim_c *.c
</pre>
<p>highlights duplicate C code in the directory. (It is useful to remove generated files first.) A call of</p>
<pre>        sim_c -f -F *.c
</pre>
<p>can pinpoint the duplicate code further.</p>
<p>A call</p>
<pre>        sim_text -peu -S new/* &quot;|&quot; old/*
</pre><p>compares each file in new/*<i> to each file in old/*</i>, and if any pair has more that 20% in common, that fact is reported. Usually a similarity of 30% or more is significant; lower than 20% is probably coincidence; and in between is doubtful.</p><p>The u<i> in -peu</i> causes the output to be unbuffered (and unsorted), so if the program is stopped for running out of time, any results already found are not lost.</p>
<p>For large data sets, using -pu<i> rather than -peu</i> may do the job much more quickly, but less accurately.</p>
<p>The |<i> can be used as a separator instead of /</i> on systems where the /<i> as a command-line parameter gets mangled by the command interpreter.</i></p>
<p>These calls are good for plagiarism detection.</p> <h2>BUGS</h2>
<p>Unbuffered, unsorted output is not available for text output, only for percentage output.</p> <h2>AUTHOR</h2>
<p>Dick Grune, Vrije Universiteit, Amsterdam; dick@dickgrune.com.</p>
