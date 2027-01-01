---

title: "fntsample(1)"
name: "fntsample"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fntsample/"
description: "fntsample – PDF and PostScript font samples generator"
---

<p>fntsample – PDF and PostScript font samples generator</p>
 <h2>SYNOPSIS</h2>
<pre><code>fntsample [ OPTIONS ] -f FONT-FILE -o OUTPUT-FILE
fntsample -h</code></pre><h2>DESCRIPTION</h2>
<p><b>fntsample</b> program can be used to generate font samples that show Unicode coverage of the font and are similar in appearance to Unicode charts. Samples can be saved into PDF (default) or PostScript file.</p> <h2>OPTIONS</h2>
<p><b>fntsample</b> supports the following options.</p>
<dl> 
<dt><b>--blocks-file, -b </b><i>BLOCKS-FILE</i></dt> 
<dd>Read Unicode blocks information from <i>BLOCKS-FILE</i>.</dd> 
<dt><b>--font-file, -f </b><i>FONT-FILE</i></dt> 
<dd>Make samples of <i>FONT-FILE</i>.</dd> 
<dt><b>--font-index, -n </b><i>IDX</i></dt> 
<dd>Font index for <i>FONT-FILE</i> specified using <b>--font-file</b> option. Useful for files that contain multiple fonts, like TrueType Collections (.ttc). By default font with index 0 is used.</dd> 
<dt><b>--output-file, -o </b><i>OUTPUT-FILE</i></dt> 
<dd>Write output to <i>OUTPUT-FILE</i>.</dd> 
<dt><b>--other-font-file, -d </b><i>OTHER-FONT</i></dt> 
<dd>Compare <i>FONT-FILE</i> with <i>OTHER-FONT</i>. Glyphs added to <i>FONT-FILE</i> will be highlighted.</dd> 
<dt><b>--other-index, -m </b><i>IDX</i></dt> 
<dd>Font index for <i>OTHER-FONT</i> specified using <b>--other-font-file</b> option.</dd> 
<dt><b>--postscript-output, -s</b></dt> 
<dd>Use PostScript format for output instead of PDF.</dd> 
<dt><b>--svg, -g</b></dt> 
<dd>Use SVG format for output. The generated document contains one page. Use range selection options to specify which.</dd> 
<dt><b>--print-outline, -l</b></dt> 
<dd>Print document outlines data to standard output. This data can be used to add outlines (aka bookmarks) to resulting PDF file with <b>pdfoutline</b> program.</dd> 
<dt><b>--write-outline, -w</b></dt> 
<dd>Write document outlines directly (only in PDF output).</dd> 
<dt><b>--include-range, -i </b><i>RANGE</i></dt> 
<dd>Show characters in <i>RANGE</i>.</dd> 
<dt><b>--exclude-range, -x </b><i>RANGE</i></dt> 
<dd>Do not show characters in <i>RANGE</i>.</dd> 
<dt><b>--style, -t &quot;</b><i>STYLE</i><b>: </b><i>VAL</i><b>&quot;</b></dt> 
<dd>Set <i>STYLE</i> to value <i>VAL</i>. Run <b>fntsample</b> with option <b>--help</b> to see list of styles and default values.</dd> 
<dt><b>--no-embed, -e</b></dt> 
<dd>Draw the outlines of the glyphs instead of embedding them in the PDF file. This can be used when embedding the font is not desired or not allowed.</dd> 
<dt><b>--help, -h</b></dt> 
<dd>Display help text and exit.</dd>
</dl>
<p>Parameter <i>RANGE</i> for <b>-i</b> and <b>-x</b> can be given as one integer or a pair of integers delimited by minus sign (-). Integers can be specified in decimal, hexadecimal (0x...) or octal (0...) format. One integer of a pair can be missing (-N can be used to specify all characters with codes less or equal to N, and N- for all characters with codes greather or equal to N). Multiple <b>-i</b> and <b>-x</b> options can be used.</p> <h2>COLORS</h2>
<p>Glyph cells can have one of several background colors. Meaning of those colors is following:</p>
<dl> 
<dt><b>white</b></dt> 
<dd>normal glyph present in the font, this includes space glyphs that are usually invisible;</dd> 
<dt><b>gray</b></dt> 
<dd>this glyph is defined in Unicode but not present in the font;</dd> 
<dt><b>blue</b></dt> 
<dd>this is a control character;</dd> 
<dt><b>black</b></dt> 
<dd>this glyph is not defined in Unicode;</dd> 
<dt><b>yellow</b></dt> 
<dd>this is a new glyph (only when used with <b>-d</b>).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SOURCE_DATE_EPOCH</b></dt> 
<dd>If $<b>SOURCE_DATE_EPOCH</b> is set, its value is interpreted as Unix timestamp to be used for creation date of generated PDF files. This is useful for making builds that use <b>fntsample</b> reproducible.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Make PDF samples for <i>font.ttf</i> and write them to file <i>samples.pdf</i>: <br/>
</p> <pre>fntsample -f font.ttf -o samples.pdf</pre> <p>Make PDF samples for <i>font.ttf</i>, compare it with <i>oldfont.ttf</i> and highlight new glyphs. Write output to file <i>samples.pdf</i>: <br/>
</p> <pre>fntsample -f font.ttf -d oldfont.ttf -o samples.pdf</pre> <p>Make PostScript samples for <i>font.ttf</i> and write output to file <i>samples.ps</i>. Show only glyphs for characters with codes less or equal to U+04FF but exclude U+0370-U+03FF: <br/>
</p> <pre>fntsample -f font.ttf -s -o samples.ps -i -0x04FF -x 0x0370-0x03FF</pre> <p>Make PDF samples for <i>font.ttf</i> and save output to file <i>samples.pdf</i> adding outlines to it: <br/>
</p> <pre>fntsample -f font.ttf -o temp.pdf -l &gt; outlines.txt
pdfoutline temp.pdf outlines.txt samples.pdf</pre> <h2>AUTHOR</h2>
<p>Copyright © Ievgenii Meshcheriakov &lt;eugen@debian.org&gt; <br/> Homepage: &lt;https://github.com/eugmes/fntsample&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfoutline/">pdfoutline</a></b>(1)</p>
