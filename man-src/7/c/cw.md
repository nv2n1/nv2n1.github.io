---
title: "cw(7)"
name: "cw"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cw/"
description: "CW – the international Morse code"
---

<p>CW – the international Morse code</p> <h2>DESCRIPTION</h2>
<p>CW is an abbreviation for &quot;continuous wave&quot;, the commonly used technical term for Morse code communication. A basic knowledge or understanding of Morse code is a requirement for Radio Amateurs and Marine Radio Operators in many parts of the world.</p> <h3>MORSE CODE TIMINGS</h3>
<p>In Morse code, a dot or dash is referred to as an element. The basic timing unit is the dot period. This is the time taken to send a dot, not including any space before or after the dot. The lengths of all other elements are then derived from this basic unit, using the following rules:</p>
<dl> 
 
<dd>The duration of a dash is three dots.</dd> 
 
<dd>The time between each element (dot or dash) is one dot length.</dd> 
 
<dd>The space between characters is three dot lengths.</dd> 
 
<dd>The space between words is seven dot lengths.</dd>
</dl>
<p>The following formula calculates the dot period in microseconds from the Morse code speed in words per minute:</p>
<dl> 
 
<dd> <pre>dot period = ( 1200000 / speed )</pre> </dd>
</dl>
<p>This formula arises from the use of the word PARIS as a 'standard' word for calibrating Morse code speed. PARIS is 50 units long when sent in Morse code. Analysis of English plain-text indicates that the average word is 50 units, including spaces.</p> <h3>MORSE CODE CHARACTERS</h3>
<p>The following list shows the IS0 8859-1 (Latin-1) characters that have commonly understood representations in Morse code:</p>
<dl> 
 
<dd>ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789&quot;$()+-./:;=?_@ and space</dd>
</dl>
<p>In addition, following ISO 8859-1 and ISO 8859-2 accented characters are also part of the generally accepted international Morse code:</p>
<dl> 
 
<dd>ÜÄÇÖÉÈÀÑ (S with cedilla), (Z with caron/hacek),</dd>
</dl>
<p>Finally, <b>libcw</b> adds the following ASCII characters as extensions to single character procedural signals:</p>
<dl> 
 
<dd>&lt;&gt;!&amp;^~</dd>
</dl> <h3>MORSE CODE CHARACTER TABLES</h3>
<p>The following table shows the Morse code equivalents for the ISO 8859-1, accented ISO 8859-1, and accented ISO 8859-2 characters above. The ASCII portion of this table is taken from the <i>ARRL Handbook</i>, and the accented extensions from various other sources:</p>
<table> <tr> <td>Ch</td> <td>Code</td> <td>Ch</td> <td>Code</td> </tr> <tr> </tr> <tr> <td>A</td> <td>.-</td> <td>B</td> <td>-...</td> </tr> <tr> <td>C</td> <td>-.-.</td> <td>D</td> <td>-..</td> </tr> <tr> <td>E</td> <td>.</td> <td>F</td> <td>..-.</td> </tr> <tr> <td>G</td> <td>--.</td> <td>H</td> <td>....</td> </tr> <tr> <td>I</td> <td>..</td> <td>J</td> <td>.---</td> </tr> <tr> <td>K</td> <td>-.-</td> <td>L</td> <td>.-..</td> </tr> <tr> <td>M</td> <td>--</td> <td>N</td> <td>-.</td> </tr> <tr> <td>O</td> <td>---</td> <td>P</td> <td>.--.</td> </tr> <tr> <td>Q</td> <td>--.-</td> <td>R</td> <td>.-.</td> </tr> <tr> <td>S</td> <td>...</td> <td>T</td> <td>-</td> </tr> <tr> <td>U</td> <td>..-</td> <td>V</td> <td>...-</td> </tr> <tr> <td>W</td> <td>.--</td> <td>X</td> <td>-..-</td> </tr> <tr> <td>Y</td> <td>-.--</td> <td>Z</td> <td>--..</td> </tr> <tr> </tr> <tr> <td>0</td> <td>-----</td> <td>1</td> <td>.----</td> </tr> <tr> <td>2</td> <td>..---</td> <td>3</td> <td>...--</td> </tr> <tr> <td>4</td> <td>....-</td> <td>5</td> <td>.....</td> </tr> <tr> <td>6</td> <td>-....</td> <td>7</td> <td>--...</td> </tr> <tr> <td>8</td> <td>---..</td> <td>9</td> <td>----.</td> </tr> <tr> </tr> <tr> <td>&quot;</td> <td>.-..-.</td> <td>'</td> <td>.----.</td> </tr> <tr> <td>$</td> <td>...-..-</td> <td>(</td> <td>-.--.</td> </tr> <tr> <td>)</td> <td>-.--.-</td> <td>+</td> <td>.-.-.</td> </tr> <tr> <td>,</td> <td>--..--</td> <td>-</td> <td>-....-</td> </tr> <tr> <td>.</td> <td>.-.-.-</td> <td>/</td> <td>-..-.</td> </tr> <tr> <td>:</td> <td>---...</td> <td>;</td> <td>-.-.-.</td> </tr> <tr> <td>=</td> <td>-...-</td> <td>?</td> <td>..--..</td> </tr> <tr> <td>_</td> <td>..--.-</td> </tr>
</table>
<table> <tr> <td>Ch</td> <td>Code</td> <td>Ch</td> <td>Code</td> </tr> <tr> </tr> <tr> <td>Ü</td> <td>..--</td> <td>Ä</td> <td>.-.-</td> </tr> <tr> <td>Ç</td> <td>-.-..</td> <td>Ö</td> <td>---.</td> </tr> <tr> <td>É</td> <td>..-..</td> <td>À</td> <td>.-..-</td> </tr> <tr> <td>À</td> <td>.--.-</td> <td>Ñ</td> <td>--.--</td> </tr> <tr> <td> (S+cedilla)</td> <td>----</td> <td> (Z+caron/hacek)</td> <td>--..-</td> </tr>
</table>
<p>In addition to the above standard characters, the following characters are conventionally used for punctuation and procedural signals as follows:</p>
<table> <tr> <td>Ch</td> <td>Code</td> <td>Ch</td> <td>Code</td> </tr> <tr> </tr> <tr> <td>&quot;</td> <td>.-..-.</td> <td>'</td> <td>.----.</td> </tr> <tr> <td>$</td> <td>...-..-</td> <td>(</td> <td>-.--.</td> </tr> <tr> <td>)</td> <td>-.--.-</td> <td>+</td> <td>.-.-.</td> </tr> <tr> <td>,</td> <td>--..--</td> <td>-</td> <td>-....-</td> </tr> <tr> <td>.</td> <td>.-.-.-</td> <td>/</td> <td>-..-.</td> </tr> <tr> <td>:</td> <td>---...</td> <td>;</td> <td>-.-.-.</td> </tr> <tr> <td>=</td> <td>-...-</td> <td>?</td> <td>..--..</td> </tr> <tr> <td>_</td> <td>..--.-</td> <td>@</td> <td>.--.-.</td> </tr>
</table>
<p>and the following are non-conventional extensions implemented by <b>libcw</b>:</p>
<table> <tr> <td>Ch</td> <td>Code</td> <td>Ch</td> <td>Code</td> </tr> <tr> </tr> <tr> <td>&lt;</td> <td>...-.-</td> <td>&gt;</td> <td>-...-.-</td> </tr> <tr> <td>!</td> <td>...-.</td> <td>&amp;</td> <td>.-...</td> </tr> <tr> <td>^</td> <td>-.-.-</td> <td>~</td> <td>.-.-..</td> </tr>
</table>
<p>An alternative view of punctuation and procedural signals is as combination Morse characters:</p>
<table> <tr> <td>Ch</td> <td>Prosig</td> <td>Ch</td> <td>Prosig</td> </tr> <tr> </tr> <tr> <td>&quot;</td> <td>[AF]</td> <td>'</td> <td>[WG]</td> </tr> <tr> <td>$</td> <td>[SX]</td> <td>(</td> <td>[KN]</td> </tr> <tr> <td>)</td> <td>[KK]</td> <td>+</td> <td>[AR]</td> </tr> <tr> <td>,</td> <td>[MIM]</td> <td>-</td> <td>[DU]</td> </tr> <tr> <td>.</td> <td>[AAA]</td> <td>/</td> <td>[DN]</td> </tr> <tr> <td>:</td> <td>[OS]</td> <td>;</td> <td>[KR]</td> </tr> <tr> <td>=</td> <td>[BT]</td> <td>?</td> <td>[IMI]</td> </tr> <tr> <td>_</td> <td>[IQ]</td> <td>@</td> <td>[AC]</td> </tr> <tr> <td>&lt;</td> <td>[VA],[SK]</td> <td>&gt;</td> <td>[BK]</td> </tr> <tr> <td>!</td> <td>[SN]</td> <td>&amp;</td> <td>[AS]</td> </tr> <tr> <td>^</td> <td>[KA]</td> <td>~</td> <td>[AL]</td> </tr>
</table> <h2>NOTES</h2>
<p>Despite the fact that this manual page constantly and consistently refers to Morse code elements as dots and dashes, DO NOT think in these terms when trying to learn Morse code. Always think of them as 'dit's and 'dah's.</p> <h2>SEE ALSO</h2>
<p>Man pages for <b>libcw</b>(3,LOCAL), <b>cw</b>(1,LOCAL), <b>cwgen</b>(1,LOCAL), <b>cwcp</b>(1,LOCAL), and <b>xcwcp</b>(1,LOCAL).</p>
