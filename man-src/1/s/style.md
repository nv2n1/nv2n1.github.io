---
title: "style(1)"
name: "style"
section: "1"
letter: "s"
url: "/docs/linux/man/1-style/"
description: "style – analyse surface characteristics of a document"
---

<p>style – analyse surface characteristics of a document</p> <h2>SYNOPSIS</h2>
<pre><code>style [-L language] [-l length] [-r ari] [file...]
style [--language language] [--print-long length] [--print-ari ari] [file...]
style -h|--help
style --version</code></pre><h2>DESCRIPTION</h2>
<p><b>Style</b> analyses the surface characteristics of the writing style of a document. It prints various readability grades, length of words, sentences and paragraphs. It can further locate sentences with certain characteristics. If no files are given, the document is read from standard input.</p>
<p>Numbers are counted as words with one syllable. A sentence is a sequence of words, that starts with a capitalised word and ends with a full stop, double colon, question mark or exclamation mark. A single letter followed by a dot is considered an abbreviation, so it does not end a sentence. Various multi-letter abbreviations are recognized, they do not end a sentence as well. A paragraph consists of two or more new line characters.</p> <h3>Readability grades</h3>
<p><b>Style</b> understands <i><a href="/docs/linux/man/1-cpp/">cpp</a></i>(1) <b>#line</b> lines for being able to give precise locations when printing sentences.</p>
<dl> 
<dt>Kincaid formula</dt> 
<dd>The Kincaid Formula was developed for U.S. Navy training manuals; it ranges in difficulty from 5.5 to 16.3. It is probably best applied to technical documents, because it is based on adult training manuals rather than school book text. Dialogs (often found in fictional texts) are usually a series of short sentences, which lowers the score. On the other hand, scientific texts with many long scientific terms are rated higher, although they are not necessarily harder to read for people who are familiar with those terms. <p>Kincaid = 11.8*syllables/wds+0.39*wds/sentences-15.59</p> </dd> 
<dt>Automated Readability Index</dt> 
<dd>The Automated Readability Index is typically higher than Kincaid and Coleman-Liau, but lower than Flesch. <p>ARI = 4.71*chars/wds+0.5*wds/sentences-21.43</p> </dd> 
<dt>Coleman-Liau Formula</dt> 
<dd>The Coleman-Liau Formula usually gives a lower grade than Kincaid, ARI and Flesch when applied to technical documents. <p>Coleman-Liau = 5.88*chars/wds-29.5*sent/wds-15.8</p> </dd> 
<dt>Flesch Reading Ease formula</dt> 
<dd>Developed by Rudolph Flesch in 1948, the Flesch Reading Ease formula is based on school texts covering grades 3 to 12. It is widespread, especially in the USA, because it is computed easily and produces good results. The index ranges from 0 (hard) to 100 (easy). Standard English documents average around 60 to 70. Applying it to German documents gives poor results because of the different language structure. <p>Flesch Index = 206.835-84.6*syll/wds-1.015*wds/sent</p> </dd> 
<dt>Fog Index</dt> 
<dd>The Fog index was developed by Robert Gunning. Its value is a school grade. The “ideal” Fog Index level is 7 or 8. A level above 12 indicates the writing sample is too hard for most people to read. Texts less than 100 words will not produce meaningful results. Note that a correct implementation would not count words of three or more syllables that are proper names, combinations of easy words, or made three syllables by suffixes such as –ed, –es, or –ing. <p>Fog Index = 0.4*(wds/sent+100*((wds &gt;= 3 syll)/wds))</p> </dd> 
<dt>Lix formula</dt> 
<dd>The Lix formula developed by Björnsson from Sweden is very simple and employs a mapping table as well: <p>Lix = wds/sent+100*(wds &gt;= 6 char)/wds</p>  </dd>
</dl> <table> <tr> <td>Index</td> <td style="text-align: center;">34</td> <td style="text-align: center;"></td> <td style="text-align: center;">38</td> <td style="text-align: center;"></td> <td style="text-align: center;">41</td> <td style="text-align: center;"></td> <td style="text-align: center;">44</td> <td style="text-align: center;"></td> <td style="text-align: center;">48</td> <td style="text-align: center;"></td> <td style="text-align: center;">51</td> <td style="text-align: center;"></td> <td style="text-align: center;">54</td> <td style="text-align: center;"></td> <td style="text-align: center;">57</td> </tr> <tr> <td>School year</td> <td style="text-align: center;"></td> <td style="text-align: center;">5</td> <td style="text-align: center;"></td> <td style="text-align: center;">6</td> <td style="text-align: center;"></td> <td style="text-align: center;">7</td> <td style="text-align: center;"></td> <td style="text-align: center;">8</td> <td style="text-align: center;"></td> <td style="text-align: center;">9</td> <td style="text-align: center;"></td> <td style="text-align: center;">10</td> <td style="text-align: center;"></td> <td style="text-align: center;">11</td> </tr>
</table> <dl> 
<dt>SMOG Grading</dt> 
<dd>The SMOG Grading for English texts was developed by McLaughlin in 1969. Its result is a school grade. <p>SMOG Grading = square root of (((wds &gt;= 3 syll)/sent)*30) + 3</p> <p>It was adapted to German by Bamberger and Vanecek in 1984, who changed the constant +3 to -2.</p> </dd>
</dl> <h3>Word usage</h3>
<p>The word usage counts are intended to help identify excessive use of particular parts of speech.</p>
<dl> 
<dt>Verb Phrases</dt> 
<dd>The category of verbs labeled &quot;to be&quot; identifies phrases using the passive voice. Use the passive voice sparingly, in favor of more direct verb forms. The flag <b>-p</b> causes <b>style</b> to list all occurrences of the passive voice.</dd>
</dl>
<p>The verb category &quot;aux&quot; measures the use of modal auxiliary verbs, such as &quot;can&quot;, &quot;could&quot;, and &quot;should&quot;. Modal auxiliary verbs modify the mood of a verb.</p>
<dl> 
<dt>Conjunctions</dt> 
<dd>The conjunctions counted by style are coordinating and subordinating. Coordinating conjunctions join grammatically equal sentence fragments, such as a noun with a noun, a phrase with a phrase, or a clause to a clause. Coordinating conjunctions are &quot;and,&quot; &quot;but,&quot; &quot;or,&quot; &quot;yet,&quot; and &quot;nor.&quot;</dd>
</dl>
<p>Subordinating conjunctions connect clauses of unequal status. A subordinating conjunction links a subordinate clause, which is unable to stand alone, to an independent clause. Examples of subordinating conjunctions are &quot;because,&quot; &quot;although,&quot; and &quot;even if.&quot;</p>
<dl> 
<dt>Pronouns</dt> 
<dd>Pronouns are contextual references to nouns and noun phrases. Documents with few pronouns generally lack cohesiveness and fluidity. Too many pronouns may indicate ambiguity.</dd> 
<dt>Nominalizations</dt> 
<dd>Nominalizations are verbs that are changed to nouns. Style recognizes words that end in &quot;ment,&quot; &quot;ance,&quot; &quot;ence,&quot; or &quot;ion&quot; as nominalizations. Examples are &quot;endowment,&quot; &quot;admittance,&quot; and &quot;nominalization.&quot; Too much nominalization in a document can sound abstract and be difficult to understand. The flag <b>-N</b> causes <b>style</b> to list all nominalizations. The flag <b>-n</b> prints all sentences with either the passive voice or a nominalization.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-L</b> <i>language</i>, <b>--language</b> <i>language</i></dt> 
<dd>set the document language (<b>de</b>, <b>en</b>, <b>nl</b>).</dd> 
<dt><b>-l</b> <i>length</i>, <b>--print-long</b> <i>length</i></dt> 
<dd>print all sentences longer than <i>length</i> words.</dd> 
<dt><b>-r</b> <i>ari</i>, <b>--print-ari</b> <i>ari</i></dt> 
<dd>print all sentences whose readability index (ARI) is greater than <i>ari</i>.</dd> 
<dt><b>-p</b> <i>passive</i>, <b>--print-passive</b></dt> 
<dd>print all sentences phrased in the passive voice.</dd> 
<dt><b>-N</b> <i>nominalizations</i>, <b>--print-nom</b></dt> 
<dd>print all sentences containing nominalizations.</dd> 
<dt><b>-n</b> <i>nominalizations-passive</i>, <b>--print-nom-passive</b></dt> 
<dd>print all sentences phrased in the passive voice or containing nominalizations.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short usage message.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version.</dd>
</dl> <h2>ERRORS</h2>
<p>On usage errors, 1 is returned. Termination caused by lack of memory is signalled by exit code 2.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LC_MESSAGES</b>=<b>de</b>|<b>en</b>|<b>nl</b></dt> 
<dd>specifies the default document language. The default language is <b>en</b>.</dd> 
<dt><b>LC_CTYPE</b>=<b>iso-8859-1</b></dt> 
<dd>specifies the document character set. The default character set is ASCII.</dd>
</dl> <h2>AUTHOR</h2>
<p>This program is GNU software, copyright 1997–2007 Michael Haardt &lt;michael@moria.de&gt;.</p>
<p>It contains contributions by Jason Petrone &lt;jpetrone@acm.org&gt;, Uschi Stegemeier &lt;uschi@morwain.de&gt; and Hans Lodder.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p> <h2>HISTORY</h2>
<p>There was a style command on old UNIX systems, which is now part of the AT&amp;T DWB package. The original version was bound to roff by enforcing a call to deroff.</p> <h2>SEE ALSO</h2>
<p>deroff(1), diction(1)</p>
<p>Cherry, L.L.; Vesterman, W.: <i>Writing Tools—The STYLE and DICTION</i> <i>programs</i>, Computer Science Technical Report 91, Bell Laboratories, Murray Hill, N.J. (1981), republished as part of the 4.4BSD User's Supplementary Documents by O'Reilly.</p>
<p>Coleman, M. and Liau,T.L. (1975). 'A computer readability formula designed for machine scoring', Journal of Applied Psychology, 60(2), 283-284.</p>
