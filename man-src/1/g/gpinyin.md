---

title: "gpinyin(1)"
name: "gpinyin"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpinyin/"
description: "gpinyin – use Hanyu Pinyin Chinese in groff documents"
---

<p>gpinyin - use Hanyu Pinyin Chinese in <i>groff</i> documents</p> <h2>Synopsis</h2>
<table> <tr> <td><code>gpinyin</code></td> <td>[<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>gpinyin</code></td> <td><b>-h</b></td> </tr>
</table><table> <tr> <td><code>gpinyin</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>gpinyin</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>gpinyin</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>gpinyin</i> is a preprocessor for <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) that facilitates use of Hanyu Pinyin in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) files. Pinyin is a method for writing the Mandarin Chinese language with the Latin alphabet. Mandarin consists of more than four hundred base syllables, each spoken with one of five different tones. Changing the tone applied to the syllable generally alters the meaning of the word it forms. In Pinyin, a syllable is written in the Latin alphabet and a numeric tone indicator can be appended to each syllable.</p>
<p>Each <i>input-file</i> is a file name or the character “<b>-</b>” to indicate that the standard input stream should be read. As usual, the argument “<b>--</b>” can be used in order to force interpretation of all remaining arguments as file names, even if an <i>input-file</i> argument begins with a “<b>-</b>”. <b>-h</b> and <b>--help</b> display a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p> <h3>Pinyin sections</h3>
<p>Pinyin sections in <i>groff</i> files are enclosed by two <b>.pinyin</b> requests with different arguments. The starting request is</p> <pre>.pinyin start
</pre><p>or</p><pre>.pinyin begin
</pre><p>and the ending request is</p><pre>.pinyin stop
</pre><p>or</p><pre>.pinyin end
</pre><p>.</p><h3>Syllables</h3>
<p>In Pinyin, each syllable is represented by one to six letters drawn from the fifty-two upper- and lowercase letters of the Unicode basic Latin character set, plus the letter “U” with dieresis (umlaut) in both cases—in other words, the members of the set “[a–zA–ZüÜ]”.</p>
<p>In <i>groff</i> input, all basic Latin letters are written as themselves. The “u with dieresis” can be written as “\[:u]” in lowercase or “\[:U]” in uppercase. Within <b>.pinyin</b> sections, <i>gpinyin</i> supports the form “ue” for lowercase and the forms “Ue” and “UE” for uppercase.</p> <h3>Tones</h3>
<p>Each syllable has exactly one of five <i>tones</i>. The fifth tone is not explicitly written at all, but each of the first through fourth tones is indicated with a diacritic above a specific vowel within the syllable.</p>
<p>In a <i>gpinyin</i> source file, these tones are written by adding a numeral in the range 0 to 5 after the syllable. The tone numbers 1 to 4 are transformed into accents above vowels in the output. The tone numbers 0 and 5 are synonymous.</p>
<p>[The tone mark table is omitted from this rendering of the man page because the selected output device “html” lacks the character repertoire to display it. Try another output device.]</p>
<p>The neutral tone number can be omitted from a word-final syllable, but not otherwise.</p> <h2>Authors</h2>
<p><i>gpinyin</i> was written by <a href="mailto:groff-bernd.warken-72@web.de">Bernd Warken</a>.</p> <h2>See also</h2>
<p>Useful documents on the World Wide Web related to Pinyin include</p>
<p><a href="http://www.foolsworkshop.com/ptou/index.html"><i>Pinyin to Unicode</i></a>,
<br/>
<a href="http://www.mandarintools.com/"><i>On-line Chinese Tools</i></a>,
<br/>
<a href="http://www.pinyin.info/index.html"><i>Pinyin.info: a guide to the writing of Mandarin Chinese in romanization</i></a>,
<br/>
<a href="http://www.pinyin.info/rules/where.html">“Where do the tone marks go?”</a>,
<br/>
<a href="http://git.savannah.gnu.org/gitweb/?p=cjk.git;a=blob_plain;f=doc/pinyin.txt;hb=HEAD"><i>pinyin.txt</i> from the CJK macro package for TeX</a>,
</p><p>and</p><p><br/>
<a href="http://git.savannah.gnu.org/gitweb/?p=cjk.git;a=blob_plain;f=texinput/pinyin.sty;hb=HEAD"><i>pinyin.sty</i> from the CJK macro package for TeX</a>.</p>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) and <i><a href="/docs/linux/man/1-grog/">grog</a></i>(1) explain how to view <i>roff</i> documents.</p>
<p><i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) and <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7) are comprehensive references covering the language elements of GNU <i>troff</i> and the available glyph repertoire, respectively.</p>
