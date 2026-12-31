---

title: "kcc(1)"
name: "kcc"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcc/"
description: "kcc – Kanji code coverter with encoding auto detection"
---

<p>kcc – Kanji code coverter with encoding auto detection</p> <h2>SYNOPSIS</h2>
<pre><code>kcc [ -IOchnvxz ] [ -b bufsize ] [ file ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>kcc</b> is a filter that reads <i>file</i> sequentially, converts kanji encodings and output to stdout. If no file is specified, or specified <b>-</b> as filename, it read from stdin. You can specify kanji encodings for input/output. However, <b>kcc</b> detect input encodig automatically, if you don't specify input encoding.</p>
<p>Available kanji encodings are <small>JIS (7 bit and/or 8 bit), Shift</small> <small>JISEUCDEC.</small> For input encoding, you can mix when these are pair of one of EUC DEC or Shift <small>JIS</small> and 7 bit <small>JIS.</small> <b>SI</b>/<b>SO</b>ESC(I are recognized as halfwidth of JIS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-</b><i>O</i></dt> 
 
<dt><b>-</b><i>IO</i></dt> 
<dd><i>I</i> for input kanji encoding，<i>O</i> for output kanji encoding. When no input encoding specified, it will be detected automatically, and if both of input/output aren't specified, output encoding is 7 bit <small>JIS.</small></dd>
<dd>You can specify one of the followings for the input encoding option, <i>I.</i></dd></dl>
 <dl> 
<dt><b>e</b></dt> 
<dd><small>EUC(available with 7 bit</small> <small>JIS</small> )</dd> 
<dt><b>d</b></dt> 
<dd><small>DEC(available with 7 bit</small> <small>JIS</small> )</dd> 
<dt><b>s</b></dt> 
<dd>Shift <small>JIS(available with 7 bit</small> <small>JIS</small> )</dd> 
<dt><b>j</b>7<b> or </b>k</dt> 
<dd>7 bit <small>JIS</small></dd> 
<dt><b>8</b></dt> 
<dd>8 bit <small>JIS</small></dd>
<dd>You can specify one of the followings for output encoding option, <i>O.</i></dd></dl>
 <dl> 
<dt><b>e</b></dt> 
<dd><small>EUC</small></dd> 
<dt><b>d</b></dt> 
<dd><small>DEC</small></dd> 
<dt><b>s</b></dt> 
<dd>Shift <small>JIS</small></dd> 
<dt><b>j<i>XY</i></b><i> or </i><b><i>7</i><i>XY</i></b></dt> 
<dd>7 bit JIS(using<b>SI</b>/<b>SO</b> for <small>JIS</small> kana designation)</dd> 
<dt><b>k</b><i>XY</i></dt> 
<dd>7 bit JIS(using<b>ESC(I</b> for <small>JIS</small> kana designation)</dd> 
<dt><b>8</b><i>XY</i></dt> 
<dd>8 bit <small>JIS</small></dd>
<dd>By <i>XY</i> in <i>O</i> option, You can specify which escape sequence used in JIS encoding. <b>BJ</b> is default. Supplimental kanji designation is fixed to <b>ESC$(D</b></dd></dl>
 <dl> 
<dt><i>X</i></dt> 
<dd>Kanji is designated by:</dd>
</dl> <dl> 
<dt><b>B</b></dt> 
<dd><b>ESC$B</b>(JIS X0208-1983)</dd> 
<dt><b>@</b></dt> 
<dd><b>ESC$@</b>(JIS X0208-1978)</dd> 
<dt><b>+</b></dt> 
<dd><b>ESC&amp;@ESC$B</b>(JIS X0212-1990)</dd>
</dl> <dl> 
<dt><i>Y</i></dt> 
<dd>Alpha Numerical is designated by:</dd>
</dl> <dl> 
<dt><b>B</b></dt> 
<dd><b>ESC(B</b>(ASCII)</dd> 
<dt><b>J</b></dt> 
<dd><b>ESC(J</b>(JIS Roman; JIS X0201)</dd> 
<dt><b>H</b></dt> 
<dd><b>ESC(H</b>(Swedish; strongly deprecated)</dd>
</dl> <dl> 
<dt><b>-v</b></dt> 
<dd>outputs result of input encoding detection to stderr.</dd> 
<dt><b>-x</b></dt> 
<dd>Extension mode. By auto detection of input encodings, recognize user-defined characters and extended character region ( out of range of EUC, undefined halfwidth kana, control character, <small>C1</small> area and/or extended character region Shift <small>C1</small> <small>JIS</small> ). Distinguish between DEC and <small>EUC</small> is done in this mode.</dd> 
<dt><b>-z</b></dt> 
<dd>Shrink mode. Don't recognize halfwidth kana (except 7 bit <small>JIS</small> ) with input encoding detection. With this option, accuracy of auto detection of input encodings becomes much better for file without halfwidth kana.</dd> 
<dt><b>-h</b></dt> 
<dd>Normally, When converted halfwidth kana to <small>DEC</small> , it becomes fullwidth Katakana. With this option, it becomes Hiragana.</dd> 
<dt><b>-n</b></dt> 
<dd>user-defined characters, extended characters and supplimental kanji characters areconverted to fullwidth white box, and undefined region of halfwidth kana are converted to halfwidth centered dot.</dd> 
<dt><b>-b</b><i> bufsize</i></dt> 
<dd>specify buffer size. 8kbytes is default.</dd> 
<dt><b>-c</b></dt> 
<dd>don't convert but check input encoding and print result to stdout. Different with normal auto-detection, whole contents of file is checked. However, when inconsistency of encodings is found, abort reading and print &quot;data&quot;. Options except <b>-x</b>，<b>-z</b> are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>% kcc -e </b><i>file</i></dt> 
<dd>Input encoding are detect automatically, and output is in <small>EUC</small> encoding.</dd> 
<dt><b>% kcc -sj </b><i>file1 file2</i></dt> 
<dd>Two files in Shift <small>JIS</small> concatinated with converting to <small>JIS.</small></dd> 
<dt><b>% </b><i>command</i><b> | kcc -k+J</b></dt> 
<dd>output of <i>command are converted to</i> <small>JIS(JIS JIS X0208</small> JIS JIS Roman，<b>ESC(I</b> Halfwidth Kana <small>JIS</small> )</dd> 
<dt><b>% kcc -c </b><i>file</i></dt> 
<dd>Encoding of contents of <i>file</i> is detected(no conversion)</dd>
</dl> <h2>BUG</h2>
<p>Auto detection of input encoding is well done for normal case, however, it has the following problems.</p>
<p>7 bit <small>JIS</small> is recognized by escape sequence in certain. EUC and <small>DEC</small> are the same (referred as <small>EUC</small> series). Halfwidth kana of 8 bit <small>JIS</small> is the same as halfwidth kana of Shift <small>JIS</small> (referred as Shift <small>JIS</small> series). However, <small>EUC</small> series and <small>JIS</small> , which are both 8 bit encoding, are sharing the same regions widely. So, the problem in auto detection is detection of these 2 encodings.</p>
<p>Detection of <small>EUC</small> series/Shift <small>JIS</small> series is done in line by line, When it is found that it's not Shift <small>JIS</small> series, or it's not EUC series, encoding is determined. When inconsistensy found, it will be treated as &quot;data&quot; and contents of output is not guaranteed.</p>
<p>While determined between <small>EUC</small> series/Shift <small>JIS</small> series after 8bit code found, conversions are pending and put input data in buffer, however, buffer is fulled, it assumes it's <small>EUC</small> series and forces to start conversion. Rationale. Usually, we can assume that documents with kanji include <small>JIS</small> non-kanji or <small>JIS</small> first standard, it can be detected in certain if it is Shift <small>JIS</small> , which does not share region with <small>EUC.</small> So if it can't be determined, it's very likely to be <small>EUC.</small></p>
<p>8 bit <small>JIS</small> and it has always even number of halfwidth kana sequences, then it will be wrongly detected as EUC kanji. Be ceraful.</p>
<p>If input encoding doesn't have halfwidth kana, use <b>-z</b> and accuracy of detection become much better. This is because shared region are restricted to area of <small>JIS</small> second standards.</p>
<p>Extended region of Shift <small>JIS</small> user-defined area of EUC, control characters <small>C1</small> of EUC, undefined region of halfwidth kana of EUC are out of range of auto detection, so it will fails to detect encodings if input has these characters. Use <b>-x</b> option to specify extended mode, or specify input code.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1)</p> <h2>NOTES</h2>
<p>Usually, user-defined characters, extended characters, supplimental kanji characters are mapped respectively. However characters that is out of range of extended characters become FCFC in hexadecimal when converted to Shift <small>JIS.</small> Although control character region <small>C1</small> of EUC and <small>DEC</small> remains when converted to <small>JIS</small> , these will be deleted when converted to Shift <small>JIS</small> Undefined area of halfwidth kana become halfwidth centered dot when convered to Shift <small>JIS</small> Halfwidth kana become fullwidth kana when converted to <small>DEC.</small></p>
<p>When output is <small>JIS</small> encoding, control characters such as newline, TAB, DEL and white space (halfwidth) will be output in ASCII mode.</p>
<p>When encoding of input is detected wrongly, or input undefined character for expected character sets, output is indefined.</p>
<p>This manual are translated by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt; for Debian system, but you can use it for any purpose.</p>
