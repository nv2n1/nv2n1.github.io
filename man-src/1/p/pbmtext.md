---

title: "pbmtext(1)"
name: "pbmtext"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbmtext/"
description: "pbmtext – render text into a PBM image"
---

<p>pbmtext – render text into a PBM image</p>
 <h2>SYNOPSIS</h2>
<p>pbmtext [-wchar] [-font fontfile] [-builtin fontname] [-space pixels] [-lspace pixels] [-nomargins] [-width pixels] [-load-entire-font] [-verbose] [-dry-run] [-text-dump] [text]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pbmtext</b> takes the specified text, either a single line from the command line or multiple lines from standard input, and renders it into a PBM graphical image.</p>
<p>The text rendered is all the non-option command line arguments, separated by spaces, except that if there are no non-option command line arguments, it is Standard Input.</p>

<p>In the image, each line of input is a line of output. Lines are <br/> delimited by newline characters.</p>
<p>The program renders any character in an input line that is not in the font <br/> as a space. Note that control characters usually aren't in the font, but <br/> some fonts have glyphs for them. The newline characters that delimit lines <br/> in of Standard Input are not in any line.</p>
<p>Tab characters are rendered as a number of spaces; any entry in the font <br/> for the tab code point is irrelevant. The number of spaces is such as to <br/> create tab stops every 8 characters. Note that this is not useful if the <br/> font is proportional.</p>

<p>The image is just wide enough for the longest line of text, plus margins, and just high enough to contain the lines of text, plus margins.</p>
<p>The left and right margins are twice the width of the widest character in the font; the top and bottom margins are the height of the tallest character in the font. But if the text is only one line, all the margins are half of this. You can use the <b>-nomargins</b> option to eliminate the margins.</p>
<p><b>pbmtext</b> renders left to right. It cannot render vertically or right to left.</p>
<p><b>pbmtextps</b> does the same thing as <b>pbmtext</b>, but uses Ghostscript to generate the characters, which means you can use Postscript fonts. But it also means you have to have Ghostscript installed and it isn't as fast. Also, <b>pbmtextps</b> generates only one line of text, whereas <b>pbmtext</b> can create multiple lines.</p>
<p><b>pbmtext</b> is meant for simple text. If you're working with a <i>document</i>, you would be better off using a document formatting program to &quot;print&quot; to a Postscript file, then feeding that Postscript to <b>pstopnm</b>.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pbmtext</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-wchar</b></dt> 
<dd> <p>By default, <b>pbmtext</b> takes a single-byte character stream as input. When you specify <b>-wchar</b>, it treats input text as a multibyte character stream encoded according to the current locale. Normally, the user would supply a BDF font file encoded in ISO-10646-1 with a <b>-font</b> option.</p> <p>With <b>-wchar</b>, you cannot supply the text on the command line; it must be fed from standard input.</p> <p>This option was new in Netpbm 10.82 (March 2018).</p>   </dd> 
<dt><b>-font</b></dt> 
 
<dt><b>-builtin</b></dt> 
<dd><b>-builtin</b> selects a font among those built into Netpbm. <p><b>-font</b> selects a font that you supply yourself either as an X Window System BDF (Bitmap Distribution Format) file or as a PBM file in a special form.</p> <p>The default is the built in font &quot;bdf.&quot;</p> <p>&quot;bdf&quot; is Times-Roman 15 pixels high. (That's about 14 point type printed at 75 dpi).</p> <p>&quot;fixed&quot; is a built in fixed width font.</p> <p>For information about other fonts, and how to make one of your own, see Fonts below.</p>   </dd> 
<dt><b>-space</b> <i>pixels</i></dt> 
<dd>Add <i>pixels</i> pixels of space between characters. This is in addition to whatever space surrounding characters is built into the font, which is usually enough to produce a reasonable string of text. <p><i>pixels</i> may be fractional, in which case the number of pixels added varies so as to achieve the specified average. For example <b>-space=1.5</b> causes half the spaces to be 1 pixel and half to be 2 pixels.</p> <p><i>pixels</i> may be negative to crowd text together, but the author has not put much thought or testing into how this works in every possible case, so it might cause disastrous results.</p>  </dd> 
<dt><b>-lspace</b> <i>pixels</i></dt> 
<dd>Add <i>pixels</i> pixels of space between lines. This is in addition to whatever space above and below characters is built into the font, which is usually enough to produce a reasonable line spacing. <p><i>pixels</i> must be a whole number.</p> <p><i>pixels</i> may be negative to crowd lines together, but the author has not put much thought or testing into how this works in every possible case, so it might cause disastrous results.</p>  </dd> 
<dt><b>-nomargins</b></dt> 
<dd>By default, <b>pbmtext</b> adds margins all around the image as described above. This option causes <b>pbmtext</b> not to add any margins. <p>Note that there may still be space beyond the edges of the type because a character itself may include space at its edges. To eliminate all surrounding background, so the type touches all four edges of the image, use <b>pnmcrop</b>.</p>  </dd> 
<dt><b>-width</b> <i>pixels</i></dt> 
<dd>This specifies how much horizontal space the text is supposed to fit into. <p>If the input is one line, <b>pbmtext</b> breaks it into multiple lines as needed to fit the specified width. It breaks it between characters, but does not pay attention to white space; it may break in the middle of a word and a line may begin or end with white space.</p> <p>If the input is multiple lines, <b>pbmtext</b> assumes you already have line breaks where they make sense, and <b>pbmtext</b> simply truncates each line as needed to fit the specified width.</p>  </dd> 
<dt><b>-load-entire-font</b></dt> 
<dd> <p>When you use a BDF font, <b>pbmtext</b> will normally load from the font <br/> only the characters needed for your text, not wasting time loading other <br/> characters. With this option, <b>pbmtext</b> will instead read the entire <br/> font. It won't make any difference in the rendered output, but it lets <br/> you check the integrity of the font file.</p> <p>This option was new in Netpbm 10.91 (June 2020). Before that, <b>pbmtext</b> always reads the entire font.</p>  </dd> 
<dt><b>-verbose</b></dt> 
<dd>This makes <b>pbmtext</b> issue informtional messages about its processing.  </dd> 
<dt><b>-dry-run</b></dt> 
<dd> <p>With this option, instead of outputting an image of the text, <b>pbmtext</b> just writes to Standard Output a message telling the dimensions of the image it would have produced.</p> <p>You can specify only one of <b>-dry-run</b> and <b>-text-dump</b>.</p> <p>This option was new in Netpbm 10.75 (June 2016).</p>  </dd> 
<dt><b>-text-dump</b></dt> 
<dd>This option causes <b>pbmtext</b> just to write to Standard Output the text in ASCII that would be rendered. The output reflects any text formatting, unprintable character substitution, tab expansion, etc. It is for diagnosing problems. This option was new in Netpbm 10.82 (March 2018). <p>When <b>-wchar</b> is in effect, the output text will be in the encoding specified by the current locale.</p> <p>You can specify only one of <b>-dry-run</b> and <b>-text-dump</b>.</p> <p>This option was new in Netpbm 10.82 (March 2018).</p>     </dd>
</dl> <h2>USAGE</h2>
<p>Often, you want to place text over another image. One way to do this is with <b>ppmlabel</b>. For more flexible (but complex) drawing of text on an image, there is <b>ppmdraw</b>. These do not give you the font options that <b>pbmtext</b> does, though.</p>
<p>Another way is to use <b>pbmtext</b> to create an image containing the text, then use <b>pamcomp</b> to overlay the text image onto your base image. To make only the text (and not the entire rectangle containing it) cover the base image, you will need to give <b>pamcomp</b> a mask, via its <b>-alpha</b> option. You can just use the text image itself as the mask, as long as you also specify the <b>-invert</b> option to <b>pamcomp</b>.</p>
<p>If you want to overlay colored text instead of black, just use <b>ppmchange</b> to change all black pixels to the color of your choice before overlaying the text image. But still use the original black and white image for the transparency mask.</p>
<p>If you want the text at an angle, use <b>pnmrotate</b> on the text image (and transparency mask) before overlaying.</p>
 <h2>FONTS</h2>
<p>There are three kinds of fonts you an use with <b>pbmtext</b>:</p>

<ul> <li>built in</li> <li>BDF</li> <li>PBM   </li>
</ul> <h3>Built In Fonts</h3>
<p>There are two built in fonts: <b>bdf</b> and <b>fixed</b>. You select these fonts with a <b>-builtin</b> option.</p>
<p><b>bdf</b> is the default when you specify no font information on the command line. <i>The naming reflects the fact that it shares many</i> <i>characteristics of BDF style fonts. When this font was implemented,</i> <i></i><b>pbmtext</b><i> did not have the ability to read arbitrary BDF fonts</i> <i>specified by the </i><b>-font</b><i> option. There is no external font file</i> <i>involved.</i><b></b></p>
<p><b>bdf</b> is encoded in ISO 8859-1 (Latin 1, 8-bit). In addition to English it can handle most West European languages (Spanish, French, German, Swedish ...) This set lacks the Euro currency sign.</p>
<p><b>fixed</b> is ASCII (7-bit) only.</p>
<p>While it is not an error to do so, you should not use the above built-in fonts with <b>-wchar</b>.</p>

 <h3>BDF Font</h3>
<p>BDF is an ancient font format that at one time was standard for the X Window System. Now, you don't see it very often. Until about 2024, you could find some BDF fonts on the Xfree86 web site. Today, you can get the full package of the BDF fonts from XFree86 from the <a href="http://netpbm.sourceforge.net/bdffont.tgz">Netpbm web site</a> .</p>
 <h3>PBM Font</h3>
<p>To create a font as a PBM file (to use with the <b>-font</b> option), you just create a PBM image of the text matrix below.</p>
<p>The first step is to display text matrix below on the screen, e.g. in an X11 window.</p>

<pre>    M &quot;,/^_[`jpqy| M
    /  !&quot;#$%&amp;'()*+ /
    &lt; ,-./01234567 &lt;
    &gt; 89:;&lt;=&gt;?@ABC &gt;
    @ DEFGHIJKLMNO @
    _ PQRSTUVWXYZ[ _
    { \]^_`abcdefg {
    } hijklmnopqrs }
    ~ tuvwxyz{|}~  ~
    M &quot;,/^_[`jpqy| M
</pre>
<p>Make sure it's a fixed width font -- This should display as a perfect rectangle.</p>
<p>Also, try to use a simple display program. Pbmtext divides this into a matrix of cells, all the same size, each containing one character, so it is important that whatever you use to display it display with uniform horizontal and vertical spacing. Fancy word processing programs sometimes stretch characters in both directions to fit certain dimensions, and that won't work. Sometimes a display program scales a font to show a character larger or smaller than its natural size. That too won't often work because the rounding involved in such scaling causes non-uniform distances between characters.</p>
<p>If you display the text matrix improperly, the usual symptom is that when you try to use the font, <b>pbmtext</b> fails with an error message telling you that the number of lines in the font isn't divisible by 11, or it can't find the blank band around the inner rectangle. Sometimes the symptom is that one of the characters displays with a piece of the character that is next to it in the matrix. For example, &quot;l&quot; might display with a little piece of the &quot;m&quot; attached on its right.</p>
<p>Do a screen grab or window dump of that text, using for instance <b>xwd</b>, <b>xgrabsc</b>, or <b>screendump</b>. Convert the result into a pbm file. If necessary, use <b>pamcut</b> to remove anything you grabbed in addition to the text pictured above (or be a wimp and use a graphical editor such as Gimp). Finally, run it through <b>pnmcrop</b> to make sure the edges are right up against the text. <b>pbmtext</b> can figure out the sizes and spacings from that.</p>
<p>There are some historical computer fonts, such as that used by the original IBM PC, in the form that you can screen-grab and turn into a PBM font file available from <b>Stewart</b> C Russell&quot; (1). There are fonts with various duodecimal digit glyphs at <a href="http://treisaran.deviantart.com/gallery/38695571/NetPBM-Fonts"> <br/> treisara.deviantart.com</a> .</p>
<p>PBM fonts cannot be used with <b>-wchar</b>.</p>

 <h2>MULTI-BYTE INPUT</h2>
<p>In the past, English text was encoded in 7-bit ASCII. 8-bit and multibyte encodings were needed only for non-English languages. This is not the case today. As of this writing, 90% of all web pages are encoded in UTF-8. While many of them are actually restricted to 7-bit ASCII, which is a subset of UTF-8, English text encoded in UTF-8 commonly employs &quot;66 99&quot; style quotation marks, which do not appear in ASCII.</p>
<p>If your input text is UTF-8, you should use <b>-wchar</b>. You may have to tweak the locale setting. <b>pbmtext</b> recognizes code points up to 65535. This is sufficient for the vast majority of text written in modern languages.</p>
<p>In the default single-byte (or &quot;narrow&quot;) character mode, <b>pbmtext</b> can handle 7-bit and 8-bit character sets. Examples are ASCII, ISO 8859 family, koi8-r/u and VISCII. It is up to the user to supply a BDF file covering the necessary glyphs with the &quot;-font&quot; option. The font file must be in the right encoding.</p>
<p><b>pbmtext</b> does not inspect the encoding of the font file.</p>

 <h2>LIMITATIONS</h2>
<p>If the text is from Standard Input, no line may be longer than 4999 characters. If one is, the program aborts with an appropriate error message.</p>
<p>If the text is from Standard Input and contains a null character, the results are abnormal. Lines may be truncated, and a single line may be considered multiple lines. Normal text does not contain null characters, so this isn't a big problem.</p>

 <h2>TIPS</h2>
<p>If you get garbled output, check the input text encoding and font file encoding. When using <b>-wchar</b>, also check the current locale.</p>
<p>To convert the encoding of a text file, use <b>iconv</b> or <b>luit</b>.</p>
<p>To check the encoding of a BDF file, examine the CHARSET_REGISTRY line and the next line, which should be CHARSET_ENCODING:</p>

<pre>    $ grep -A1 CHARSET_REGISTRY font-a.bdf
    CHARSET_REGISTRY &quot;ISO8859&quot;
    CHARSET_ENCODING &quot;1&quot;
    
    $ grep -A1 CHARSET_REGISTRY font-b.bdf
    CHARSET_REGISTRY &quot;ISO10646&quot;
    CHARSET_ENCODING &quot;1&quot;

</pre>
<p>The latter is Unicode. BDF files coded in ISO 16046-1 usually work for Western European languages, because ISO 16046-1 expands ISO 8859-1 (also called &quot;Latin-1&quot;) while maintaining the first 256 code points. ISO 8859-1 itself is a superset of ASCII. Run the above command and verify the necessary glyphs are present.</p>
<p><b>IMPORTANT:</b> For input text, a different rule applies. If you feed ISO 8859-1 text to <b>pbmtext -wchar</b> set up for UTF-8, the output will be garbled. Unicode provides several encoding schemes and different ones are in effect for input text and font. <i>The difference between Unicode</i> <i>codepoint and the various encodings is a formidable stumbling block; beware of</i> <i>web pages that get the concept wrong.</i></p>
<p>75% of the BDF files in the font collection available from <a href="http://netpbm.sourceforge.net/bdffont.tgz">the Netpbm website</a> are in ISO 10646-1. Many have the Euro sign, Greek letters, etc., but they are placed at code points available to <b>pbmtext</b> only with <b>-wchar</b>.</p>
<p>Before <b>pbmtext</b> had the <b>-wchar</b> option, one often had to produce a BDF file in an 8-bit encoding from a master BDF file encoded in ISO 10646-1.</p>
<p>There are several programs that perform BDF encoding conversion. If you have the X Window System installed, first look for <b>ucs2any</b>. If you don't, you can download <b>ucs2any.pl</b> from <b>Unicode fonts and tools</b> for X11&quot; (1). This website has much useful information on fonts.</p>
<p>Another converter is <b>trbdf</b>, included in the &quot;trscripts&quot; package, available in some GNU/Linux distributions.</p>
<p>BDF files encoded in ISO 8859-2, ISO 8859-7, koi8-r, etc. are available from <b>ISO 8859 Alphabet</b> Soup&quot; (1) and its sister page <b>The Cyrillic Charset</b> Soup&quot; (1). Though the information is dated, these pages give a good overview of 8-bit character sets.</p>
<p>To convert OTF or TTF font files to BDF, use <b>otf2bdf</b> by Mike Leisher or <b>otftobdf</b> (part of the <b>libotf</b> package, which is part of the <a href="https://www.nongnu.org/m17n/"> <br/> <b>m17n</b></a> project).</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pbmtextps/">pbmtextps</a></b>(1), <b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1), <b><a href="/docs/linux/man/1-pnmcrop/">pnmcrop</a></b>(1), <b><a href="/docs/linux/man/1-pamcomp/">pamcomp</a></b>(1), <b><a href="/docs/linux/man/1-ppmchange/">ppmchange</a></b>(1), <b><a href="/docs/linux/man/1-pnmrotate/">pnmrotate</a></b>(1), <b><a href="/docs/linux/man/1-ppmlabel/">ppmlabel</a></b>(1), <b><a href="/docs/linux/man/1-ppmdraw/">ppmdraw</a></b>(1), <b><a href="/docs/linux/man/1-pstopnm/">pstopnm</a></b>(1), <b>pbm</b>(1), <b></b> <a href="http://www.pango.org">Pango</a> <b>,</b> <b></b><b></b> <a href="http://cairographics.org">Cairo</a> <b></b></p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1993 by Jef Poskanzer and George Phillips</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pbmtext.html</b></dd>
</dl>
