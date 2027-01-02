---
title: "PDF::Builder::Docs(3)"
name: "pdf-builder-docs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-docs/"
description: "PDF::Builder::Docs – Additional documentation for Builder module"
---

<p>PDF::Builder::Docs – Additional documentation for Builder module</p> <h2>SOME SPECIAL NOTES</h2> <h3>Software Development Kit</h3>
<p>There are four levels of involvement with PDF::Builder. Depending on what you want to do, different kinds of installs are recommended.</p>
<dl> 
<dt>1.</dt> 
<dd>Simply installing PDF::Builder as a prerequisite for running some other package. All you need to do is install the CPAN package for PDF::Builder, and it will load the .pm files into your Perl library. If the other package prereqs PDF::Builder, its installer may download and install PDF::Builder automatically. <p>Note that PDF::Builder has a number of <i>optional</i> prerequisites. It will happily install and run without them, but advanced functionality (possibly including that needed by another package) will <b>not</b> be available unless you manually install the desired packages. See &quot;Optional Libraries&quot; or the &quot;README&quot; file for the list of optional packages.</p> </dd> 
<dt>2.</dt> 
<dd>You want to write a Perl program that uses PDF::Builder functions. In addition to installing PDF::Builder from CPAN, you will want documentation on it. Obtain a copy of the product from GitHub (https://github.com/PhilterPaper/Perl-PDF-Builder) or as a gzipped tar file from CPAN. This includes a utility to build (from POD) a library of HTML documents, as well as examples (examples/ directory) and contributed sample programs (contrib/ directory).</dd> 
<dt>3.</dt> 
<dd>You want to modify PDF::Builder files. In addition to the CPAN and GitHub distributions, you <i>may</i> choose to keep a local Git repository for tracking your changes. Depending on whether or not your PDF::Builder copy is being used for production purposes, you may want to do your editing and testing in the Perl library installation (<i>live</i>) or in a different place. The &quot;t&quot; tests (t/ directory) and examples provide good regression tests to ensure that you haven't broken anything. If you do your editing on the live code, don't forget when done to copy the changes back into the master version you keep!</dd> 
<dt>4.</dt> 
<dd>You want to contribute to the development of PDF::Builder. You will need a local Git repository (and a GitHub account), so that when you've got it all done, you can issue a &quot;Pull Request&quot; to bring it to our attention. We can't guarantee that your work will be incorporated into the project, but at least we will look at it. From time to time, a new CPAN version will be issued.</dd>
</dl>
<p>If you want to make substantial changes for public use, and can't come to a meeting of minds with us, you can even start your own GitHub project and register a new CPAN project (that's what we did, <i>forking</i> PDF::API2). Please don't just assume that we don't want your changes -- at least propose what you want to do in writing, so we can consider it. We're always looking for people to help out and expand PDF::Builder.</p> <h3>Optional Libraries</h3>
<p>PDF::Builder can make use of some optional libraries, which are not <i>required</i> for a successful installation. If you want improved speed and capabilities for certain functions, you may want to install and use these libraries. PDF::Builder's &quot;README&quot; file lists the minimum versions needed, and &quot;INFO/Prereq_fixes&quot; lists known updates needed for some.</p>
<ul> <li>Perl::Critic <p>Needed if running &quot;tools/1_pc.pl&quot; to check the library content.</p> </li> <li>Graphics::TIFF <p>PDF::Builder inherited a rather slow, buggy, and limited TIFF image library from PDF::API2. If Graphics::TIFF (available on CPAN, uses libtiff.a) is installed, PDF::Builder will use that instead, unless you specify that it is to use the old, pure Perl library. The only time you might want to consider this is when you need to pass an open filehandle to &quot;image_tiff&quot; instead of a file name. See resolved bug reports RT 84665 and RT 118047, as well as &quot;image_tiff&quot;, for more information.</p> </li> <li>Image::PNG::Libpng <p>PDF::Builder inherited a rather slow and buggy pure Perl PNG image library from PDF::API2. If Image::PNG::Libpng (available on CPAN, uses libpng.a) is installed, PDF::Builder will use that instead, unless you specify that it is to use the old, pure Perl library. Using the new library will give you improved speed, the ability to use 16 bit samples, and the ability to read interlaced PNG files. See resolved bug report RT 124349, as well as &quot;image_png&quot;, for more information.</p> </li> <li>HarfBuzz::Shaper <p>This library enables PDF::Builder to handle complex scripts (Arabic, Devanagari, etc.) as well as non-LTR writing systems. It is also useful for Latin and other simple scripts, for ligatures and improved kerning. HarfBuzz::Shaper is based on a set of HarfBuzz libraries, which it will attempt to build if they are not found. See &quot;textHS&quot; for more information.</p> </li> <li>Text::Markdown <p>This library is used if you want to format &quot;Markdown&quot; style code in PDF::Builder, via the column() method. It translates a certain dialect of Markdown into HTML, which is then further processed.</p> </li> <li>HTML::TreeBuilder <p>This library is used to format HTML input into a data structure which PDF::Builder can interpret, via the column() method. Note that if Markdown input is used, it will also need HTML::TreeBuilder to handle the HTML the Markdown is translated to.</p> </li> <li>Pod::Simple::XHTML <p>This library is used if you wish to generate the HTML documentation from the POD and PM source, using &quot;docs/buildDoc.pl&quot;. Note that the full set of documentation can also be found online at https://www.catskilltech.com/FreeSW/product/PDF-Builder/title/PDF%3A%3ABuilder/freeSW_full under the &quot;Documentation&quot; link. This online documentation is updated at every CPAN release, but not necessarily when the GitHub repository is updated.</p> </li> <li>SVGPDF <p>This library is used to convert SVG image files into PDF primitives, so SVG images may be included in a PDF.</p> </li>
</ul>
<p>Note that the installation process will <b>not</b> attempt to install these libraries automatically. If you don't wish to use one or more of them, you are free to not install the optional librarie(s). If you may want to make use of one or more, consider installing them <i>before</i> installing PDF::Builder, so that any t-tests and/or examples that make use of these libraries may be run during installation and checkout of PDF::Builder. Remember, you can <i>always</i> install an optional library later, if you want to make use of it.</p> <h3>Strings (Character Text)</h3>
<p>Perl, and hence PDF::Builder, use strings that support the full range of Unicode characters. When importing strings into a Perl program, for example by reading text from a file, you must be aware of what their character encoding is. Single-byte encodings (default is 'latin1'), represented as bytes of value 0x00 through 0xFF (0..255), will produce different results if you do something that depends on the encoding, such as sorting, searching, or comparing any two non-ASCII characters. This also applies to any characters (text) hard coded into the Perl program.</p>
<p>You can always decode the text from external encoding (ASCII, UTF-8, Latin-3, etc.) into the Perl (internal) UTF-8 multibyte encoding. This uses one to four bytes to represent each character. See pragma &quot;utf8&quot; and module &quot;Encode&quot; for details about decoding text. Note that only TrueType fonts (&quot;ttfont&quot;) can make direct use of UTF-8-encoded text. Other font types (core, T1, etc.) can only use single-byte encoded text. If your text is ASCII, Latin-1, or CP-1252, you <i>can</i> just leave the Perl strings as the default single-byte encoding.</p>
<p>Then, there is the matter of encoding the <i>output</i> to match up with available font character sets. You're not actually <i>translating</i> the text on output, but are telling the output system (and Reader) what encoding the output byte stream represents, and what character glyphs they should generate.</p>
<p>If you confine your text to plain ASCII (0x00 .. 0x7F byte values) or even Latin-1 or CP-1252 (0x00 .. 0xFF byte values), you can use default (non-UTF-8) Perl strings and use the default output encoding (WinAnsiEncoding), which is more-or-less Windows CP-1252 (a superset in turn, of ISO-8859-1 Latin-1). If your text uses any other characters, you will need to be aware of what encoding your text strings are (in the Perl string and for declaring output glyph generation). See &quot;Core Fonts&quot;, &quot;PS Fonts&quot; and &quot;TrueType Fonts&quot; in &quot;FONT METHODS&quot; for additional information.</p> <h3>Supported Perl Versions</h3>
<p>PDF::Builder intends to support all major Perl versions that were released in the past six years, plus one, in order to continue working for the life of most long-term-stable (LTS) server distributions. See the &lt;https://www.cpan.org/src/&gt; table <b>First release in each branch of Perl</b> x.xxxx0 &quot;Major&quot; release dates.</p>
<p>For example, a version of PDF::Builder released on 2018-06-05 would support the last major version of Perl released <i>on or after</i> 2012-06-05 (5.18), and then one before that, which would be 5.16. Alternatively, the last major version of Perl released <i>before</i> 2012-06-05 is 5.16.</p>
<p>The intent is to avoid expending unnecessary effort in supporting very old (obsolete) versions of Perl.</p>
<p><i>Anticipated Support Cutoff Dates</i></p>
<p><b>Note</b> that these are <i>not</i> hard and fast dates. In particular, we develop on Strawberry Perl, which sometimes falls a little behind the official Perl release!</p>
<p>Also, due to user requests to allow <i>new</i> releases of PDF::Builder to run on earlier versions of Perl, we will try to stretch the lifetime of earlier Perl versions. Eventually, some older Perl versions will have to be dropped if and when we start making use of newer Perl operators and constructs. Nevertheless, it is still <i>not</i> a good idea to continue to use very old Perl versions that are beyond their support cutoff dates -- they become vulnerable to security attacks, and bugs do not get fixed.</p>
<ul> <li>5.28 current minimum supported version. Out of support, so use at your own risk.</li> <li>5.30 future minimum supported version, until next PDF::Builder release after 20 June, 2026.</li> <li>5.32 future minimum supported version, until next PDF::Builder release after 20 May, 2027.</li> <li>5.34 not released under Strawberry Perl, expected to be skipped</li> <li>5.36 future minimum supported version, until next PDF::Builder release after 28 May, 2028. This is currently our primary development version.</li> <li>5.38 future minimum supported version, until next PDF::Builder release after 02 Jul, 2029.</li> <li>5.40 future minimum supported version, until next PDF::Builder release after 09 June, 2030. This is currently the maximum tested version.</li> <li>5.42 future minimum supported version, until next PDF::Builder release after 03 July, 2031.</li>
</ul>
<p>If you need to use this module on a server with an extremely out-of-date version of Perl, consider using either plenv or Perlbrew to run a newer version of Perl without needing admin privileges.</p>
<p>On the other hand, any feature in PDF::Builder should continue to work unchanged for the life of most long-term-stable (LTS) server distributions. Their lifetime is usually about six (6) years. Note that this does <b>not</b> constitute a statement of warranty, but that we <i>intend</i> to try to keep any particular release of PDF::Builder working for a period of years. Of course, it helps if you periodically update your Perl installation to something released in the recent past.</p>
<p><i>Some Internal Details</i></p>
<p>Some of the following may be a bit scary or confusing to beginners, so don't be afraid to skip over it until you're ready for it...</p>
<p>Perl (and PDF::Builder) internally use strings which are either single-byte (ISO-8859-1/Latin-1) or multibyte UTF-8 encoded (there is an internal flag marking the string as UTF-8 or not). If you work <i>strictly</i> in ASCII or Latin-1 or CP-1252 (each a superset of the previous), you should be OK in not doing anything special about your string encoding. You can just use the default Perl single byte strings (internally marked as <i>not</i> UTF-8) and the default output encoding (WinAnsiEncoding).</p>
<p>If you intend to use input from a variety of sources, you should consider decoding (converting) your text to UTF-8, which will provide an internally consistent representation (and your Perl code itself should be saved in UTF-8, in case you want to use any hard coded non-ASCII characters). In any string, non-ASCII characters (0x80 or higher) would be converted to the Perl UTF-8 internal representation, via &quot;$string = Encode::decode(MY_ENCODING, $input);&quot;. &quot;MY_ENCODING&quot; would be a string like 'latin1', 'cp-1252', 'utf8', etc. Similar capabilities are available for declaring a <i>file</i> to be in a certain encoding.</p>
<p>Be aware that if you use UTF-8 encoding for your text, that only TrueType font output (&quot;ttfont&quot;) can handle it directly. Corefont and Type1 output will require that the text will have to be converted back into a single-byte encoding (using &quot;Encode::encode&quot;), which may need to be declared with &quot;encode&quot; (for &quot;corefont&quot; or &quot;psfont&quot;). If you have any characters <i>not</i> found in the selected single-byte <i>encoding</i> (but <i>are</i> found in the font itself), you will need to use &quot;automap&quot; to break up the font glyphs into 256 character planes, map such characters to 0x00 .. 0xFF in the appropriate plane, and switch between font planes as necessary.</p>
<p>Core and Type1 fonts (output) use the byte values in the string (single-byte encoding only!) and provide a byte-to-glyph mapping record for each plane. TrueType outputs a group of four hexadecimal digits representing the &quot;CId&quot; (character ID) of each character. The CId does not correspond to either the single-byte or UTF-8 internal representations of the characters.</p>
<p>The bottom line is that you need to know what the internal representation of your text is, so that the output routines can tell the PDF reader about it (via the PDF file). The text will not be translated upon output, but the PDF reader needs to know what the encoding in use is, so it knows what glyph to associate with each byte (or byte sequence).</p>
<p>Note that some operating systems and Perl flavors are reputed to be strict about encoding names. For example, <b>latin1</b> (an alias) may be rejected as invalid, while <b>iso-8859-1</b> (a canonical value) will work.</p>
<p>By the way, it is recommended that you be using <i>at least</i> Perl 5.10 if you are going to be using any non-ASCII characters. Perl 5.8 may be a little unpredictable in handling such text.</p> <h3>Rendering Order</h3>
<p>For better or worse, for compatibility purposes, PDF::Builder continues the same rendering model as used by PDF::API2 (and possibly its predecessors). That is, all graphics <i>for one graphics object</i> are put into one record, and all text output <i>for one text object</i> goes into another record. Which one is output first, is whichever is declared first. This can lead to unexpected results, where items are rendered in (apparently) the wrong order. That is, text and graphics items are not necessarily output (rendered) in the same order as they were created in code. Two items in the same object (e.g., $text) <i>will</i> be rendered in the same order as they were coded, but items from different objects may not be rendered in the expected order. The following example (source code and annotated PDF excerpts) will hopefully illustrate the issue:</p>

<pre> use strict;
 use warnings;
 use PDF::Builder;
 # demonstrate text and graphics object order
 # 
 my $fname = &quot;objorder&quot;;
 my $paper_size = &quot;Letter&quot;;
 # see the text and graphics stream contents
 my $pdf = PDF::Builder-&gt;new(compress =&gt; 'none');
 $pdf-&gt;mediabox($paper_size);
 my $page = $pdf-&gt;page();
 # adjust path for your operating system
 my $fontTR = $pdf-&gt;ttfont('C:\\Windows\\Fonts\\timesbd.ttf');
    # or 'C:/Windows/Fonts/timesbd.ttf' will also work on Windows
</pre>
<p>For the first group, you might expect the &quot;under&quot; line to be output, then the filled circle (disc) partly covering it, then the &quot;over&quot; line covering the disc, and finally a filled rectangle (bar) over both lines. What actually happened is that the $grfx graphics object was declared first, so everything in that object (the disc and bar) is output first, and the text object $text (both lines) comes afterwards. The result is that the text lines are on <i>top</i> of the graphics drawings.</p>

<pre> # ----------------------------
 # 1. text, orange ball over, text over, bar over
 my $grfx1 = $page-&gt;gfx();
 my $text1 = $page-&gt;text();
 $text1-&gt;font($fontTR, 20);  # 20 pt Times Roman bold
 $text1-&gt;fillcolor('black');
 $grfx1-&gt;strokecolor('blue');
 $grfx1-&gt;fillcolor('orange');
 $text1-&gt;translate(50,700);
 $text1-&gt;text_left(&quot;This text should be under everything.&quot;);
 $grfx1-&gt;circle(100,690, 30);
 $grfx1-&gt;fillstroke();
 $text1-&gt;translate(50,670);
 $text1-&gt;text_left(&quot;This text should be over the ball and under the bar.&quot;);
 $grfx1-&gt;rect(160,660, 20,70);
 $grfx1-&gt;fillstroke();
 % ---------------- group 1: define graphics object first, then text
 11 0 obj &lt;&lt; /Length 690 &gt;&gt; stream   % obj 11 is graphics for (1)
  0 0 1 RG    % stroke blue
 1 0.647059 0 rg   % fill orange
 130 690 m ... c h B   % draw and fill circle
 160 660 20 70 re B   % draw and fill bar
 endstream endobj
 12 0 obj &lt;&lt; /Length 438 &gt;&gt; stream   % obj 12 is text for (1)
   BT  
 /TiCBA 20 Tf   % Times Roman Bold 20pt
 0 0 0 rg   % fill black
 1 0 0 1 50 700 Tm   % position text
 &lt;0037 ... 0011&gt; Tj   % &quot;under&quot; line
 1 0 0 1 50 670 Tm   % position text
 &lt;0037 ... 0011&gt; Tj   % &quot;over&quot; line
   ET   
 endstream endobj
</pre>
<p>The second group is the same as the first, with the only difference being that the text object was declared first, and then the graphics object. The result is that the two text lines are rendered first, and then the disc and bar are drawn <i>over</i> them.</p>

<pre> # ----------------------------
 # 2. (1) again, with graphics and text order reversed
 my $text2 = $page-&gt;text();
 my $grfx2 = $page-&gt;gfx();
 $text2-&gt;font($fontTR, 20);  # 20 pt Times Roman bold
 $text2-&gt;fillcolor('black');
 $grfx2-&gt;strokecolor('blue');
 $grfx2-&gt;fillcolor('orange');
 $text2-&gt;translate(50,600);
 $text2-&gt;text_left(&quot;This text should be under everything.&quot;);
 $grfx2-&gt;circle(100,590, 30);
 $grfx2-&gt;fillstroke();
 $text2-&gt;translate(50,570);
 $text2-&gt;text_left(&quot;This text should be over the ball and under the bar.&quot;);
 $grfx2-&gt;rect(160,560, 20,70);
 $grfx2-&gt;fillstroke();
 % ---------------- group 2: define text object first, then graphics
 13 0 obj &lt;&lt; /Length 438 &gt;&gt; stream    % obj 13 is text for (2)
   BT  
 /TiCBA 20 Tf   % Times Roman Bold 20pt
 0 0 0 rg   % fill black
 1 0 0 1 50 600 Tm   % position text
 &lt;0037 ... 0011&gt; Tj   % &quot;under&quot; line
 1 0 0 1 50 570 Tm   % position text
 &lt;0037 ... 0011&gt; Tj   % &quot;over&quot; line
   ET   
 endstream endobj
 14 0 obj &lt;&lt; /Length 690 &gt;&gt; stream   % obj 14 is graphics for (2)
  0 0 1 RG   % stroke blue
 1 0.647059 0 rg   % fill orange
 130 590 m ... h B   % draw and fill circle
 160 560 20 70 re B   % draw and fill bar
 endstream endobj
</pre>
<p>The third group defines two text and two graphics objects, in the order that they are expected in. The &quot;under&quot; text line is output first, then the orange disc graphics is output, partly covering the text. The &quot;over&quot; text line is now output -- it's actually <i>over</i> the disc, but is orange because the previous object stream (first graphics object) left the fill color (also used for text) as orange, because we didn't explicitly set the fill color before outputting the second text line. This is not &quot;inheritance&quot; so much as it is whatever the graphics (drawing) state (used for both &quot;graphics&quot; and &quot;text&quot;) is left in at the end of one object, it's the state at the beginning of the next object. If you wish to control this, consider surrounding the graphics or text calls with save() and restore() calls to save and restore (push and pop) the graphics state to what it was at the save(). Finally, the bar is drawn over everything.</p>

<pre> # ----------------------------
 # 3. (2) again, with two graphics and two text objects
 my $text3 = $page-&gt;text();
 my $grfx3 = $page-&gt;gfx();
 $text3-&gt;font($fontTR, 20);  # 20 pt Times Roman bold
 my $text4 = $page-&gt;text();
 my $grfx4 = $page-&gt;gfx();
 $text4-&gt;font($fontTR, 20);  # 20 pt Times Roman bold
 $text3-&gt;fillcolor('black');
 $grfx3-&gt;strokecolor('blue');
 $grfx3-&gt;fillcolor('orange');
 # $text4-&gt;fillcolor('yellow');
 # $grfx4-&gt;strokecolor('red');
 # $grfx4-&gt;fillcolor('purple');
 $text3-&gt;translate(50,500);
 $text3-&gt;text_left(&quot;This text should be under everything.&quot;);
 $grfx3-&gt;circle(100,490, 30);
 $grfx3-&gt;fillstroke();
 $text4-&gt;translate(50,470);
 $text4-&gt;text_left(&quot;This text should be over the ball and under the bar.&quot;);
 $grfx4-&gt;rect(160,460, 20,70);
 $grfx4-&gt;fillstroke();
 % ---------------- group 3: define text1, graphics1, text2, graphics2
 15 0 obj &lt;&lt; /Length 206 &gt;&gt; stream   % obj 15 is text1 for (3)
   BT  
 /TiCBA 20 Tf   % Times Roman Bold 20pt
 0 0 0 rg  % fill black
 1 0 0 1 50 500 Tm   % position text
 &lt;0037 ... 0011&gt; Tj   % &quot;under&quot; line
   ET   
 endstream endobj
 16 0 obj &lt;&lt; /Length 671 &gt;&gt; stream   % obj 16 is graphics1 for (3) circle
  0 0 1 RG   % stroke blue
 1 0.647059 0 rg   % fill orange
 130 490 m ... h B   % draw and fill circle
 endstream endobj
 17 0 obj &lt;&lt; /Length 257 &gt;&gt; stream   % obj 17 is text2 for (3)
   BT  
 /TiCBA 20 Tf   % Times Roman Bold 20pt
 1 0 0 1 50 470 Tm   % position text
 &lt;0037 ... 0011&gt; Tj   % &quot;over&quot; line
   ET   
 endstream endobj
 18 0 obj &lt;&lt; /Length 20 &gt;&gt; stream   % obj 18 is graphics for (3) bar
  160 460 20 70 re B   % draw and fill bar
 endstream endobj
</pre>
<p>The fourth group is the same as the third, except that we define the fill color for the text in the second line. This makes it clear that the &quot;over&quot; line (in yellow) was written <i>after</i> the orange disc, and still before the bar.</p>

<pre> # ----------------------------
 # 4. (3) again, a new set of colors for second group
 my $text3 = $page-&gt;text();
 my $grfx3 = $page-&gt;gfx();
 $text3-&gt;font($fontTR, 20);  # 20 pt Times Roman bold
 my $text4 = $page-&gt;text();
 my $grfx4 = $page-&gt;gfx();
 $text4-&gt;font($fontTR, 20);  # 20 pt Times Roman bold
 $text3-&gt;fillcolor('black');
 $grfx3-&gt;strokecolor('blue');
 $grfx3-&gt;fillcolor('orange');
 $text4-&gt;fillcolor('yellow');
 $grfx4-&gt;strokecolor('red');
 $grfx4-&gt;fillcolor('purple');
 $text3-&gt;translate(50,400);
 $text3-&gt;text_left(&quot;This text should be under everything.&quot;);
 $grfx3-&gt;circle(100,390, 30);
 $grfx3-&gt;fillstroke();
 $text4-&gt;translate(50,370);
 $text4-&gt;text_left(&quot;This text should be over the ball and under the bar.&quot;);
 $grfx4-&gt;rect(160,360, 20,70);
 $grfx4-&gt;fillstroke();
 % ---------------- group 4: define text1, graphics1, text2, graphics2 with colors for 2
 19 0 obj &lt;&lt; /Length 206 &gt;&gt; stream   % obj 19 is text1 for (4)
   BT  
 /TiCBA 20 Tf   % Times Roman Bold 20pt
 0 0 0 rg  % fill black
 1 0 0 1 50 400 Tm   % position text
 &lt;0037 ... 0011&gt; Tj   % &quot;under&quot; line
   ET   
 endstream endobj
 20 0 obj &lt;&lt; /Length 671 &gt;&gt; stream   % obj 20 is graphics1 for (4) circle
  0 0 1 RG   % stroke blue
 1 0.647059 0 rg   % fill orange
 130 390 m ... h B   % draw and fill circle
 endstream endobj
 21 0 obj &lt;&lt; /Length 266 &gt;&gt; stream   % obj 21 is text2 for (4)
   BT  
 /TiCBA 20 Tf   % Times Roman Bold 20pt
 1 1 0 rg   % fill yellow
 1 0 0 1 50 370 Tm   % position text
 &lt;0037 ... 0011&gt; Tj   % &quot;over&quot; line
   ET   
 endstream endobj
 22 0 obj &lt;&lt; /Length 52 &gt;&gt; stream   % obj 22 is graphics for (4) bar
  1 0 0 RG   % stroke red
 0.498039 0 0.498039 rg   % fill purple
 160 360 20 70 re B   % draw and fill rectangle (bar)
 endstream endobj
 # ----------------------------
 $pdf-&gt;saveas(&quot;$fname.pdf&quot;);
</pre>
<p>The separation of text and graphics means that only some text methods are available in a graphics object, and only some graphics methods are available in a text object. There is much overlap, but they differ. There's really no reason the code couldn't have been written (in PDF::API2, or earlier) as outputting to a single object, which would keep everything in the same order as the method calls. An advantage would be less object and stream overhead in the PDF file. The only drawback might be that an object might more easily overflow and require splitting into multiple objects, but that should be rare.</p>
<p>You should always be able to manually split an object by simply ending output to the first object, and picking up with output to the second object, <i>so long</i> <i>as it was created immediately after the first object.</i> The graphics state at the end of the first object should be the initial state at the beginning of the second object. <b>However,</b> use caution when dealing with text objects -- the PDF specification states that the Text matrices are <i>not</i> carried over from one object to the next (<b>BT</b> resets them), so you may need to reset some settings.</p>

<pre> $grfx1 = $page-&gt;gfx();
 $grfx2 = $page-&gt;gfx();
 # write a huge amount of stuff to $grfx1
 # write a huge amount of stuff to $grfx2, picking up where $grfx1 left off
</pre>
<p><i>Rendering with a shared (mixed) object</i></p>
<p>In any case, now that you understand the rendering order and how the order of object declarations affects it, how text and graphics are drawn can now be completely controlled as desired. There is really no need to add another &quot;both&quot; type object that will handle all graphics and text objects, as that would probably be a major code bloat for very little benefit. However, it could be considered in the future if there is a demonstrated need for it, such as serious PDF file size bloat due to the extra object overhead when interleaving text and graphics output.</p>
<p>There is not currently a general facility for mixed-use objects, but a limited example is the current implementation of underline, line-through, and overline text (within column() markup); which are performed within the text object, temporarily exiting (ET) to graphics mode to draw the lines, and then returning (BT) to text mode. This was done so that baseline coordinate adjustments could be easily made. Since &quot;BT&quot; resets some text settings, this needs to be done with care!</p>
<p>A number of PDF-producing products out there mix their text and graphics into a single object. So long as PDF::Builder is <i>not</i> expecting to pick apart a &quot;text&quot; or &quot;graphics&quot; stream from an existing PDF file, in order to look inside it, this should not be expected to cause any problems. However, if you add a new text-only or graphics-only object to an existing PDF via PDF::Builder, you need to be aware of the rendering order. Presumably the new object(s) will be <i>after</i> the original one, but you should be aware of what's going on. A text, graphics, or mixed object is all the same to a PDF reader, which cares only for who has the lower object number (to be rendered first).</p>
<p><i>Graphics state left by existing PDFs</i></p>
<p>There was a problem recently reported (ticket 231) which suggested that the expected rendering order of output wasn't being respected. What it turned out to be was that a utility (&quot;Canva&quot;) used to generate a template PDF, was writing graphics commands to a single stream (a mixed graphics and text stream, rather than separate streams, but that's not important here). Apparently it was leaving the PDF it created with a graphics state of <b>transparent</b> &quot;fill&quot; mode. Further text (as well as filled graphics draws) added by the user in PDF::Builder (open PDF, open_page, add graphics and text in new streams) was still being drawn, but was made invisible when rendered! Remember that text is by default (render mode 0) drawn only with fill, not outlined. The solution was to first use the egstate() call to set transparency back to 0 (off), making &quot;fill&quot; opaque again. See &quot;examples/060_transparency&quot; for a code sample, or ticket 231.</p> <h3>Notes on Reader support of features</h3>
<p>PDF Readers are complex pieces of software, written by different groups at different times. Thus, they may differ in how they support features and handle non-standard (i.e., not quite meeting standards) content! Most Readers out there support all or most features up through PDF 1.7, and some support PDF 2.x features. Note that PDF::Builder supports PDF 1.4 for the most part, with a few PDF 1.5 features added. Most any Reader out there <i>should</i> (in theory) support any PDF produced with PDF::Builder.</p>
<p>There is no official <i>reference implementation</i> of a Reader, although Adobe's Acrobat Reader (<i>AAR</i>, a free download) is so prevalent that it is almost a <i>de facto</i> standard. At least, we <i>try</i> to get PDF::Builder and its tests and examples to run on AAR. Sometimes it can be difficult, as, for example, the handling of save (<b>q</b>) and restore (<b>Q</b>) operators (commands) within a text stream. The PDF standard sort of suggests that these apply only to the Graphics Stream, and possibly shouldn't appear in a Text Stream. Most Readers appear to just ignore q and Q within a text stream, and AAR usually seems to, but certain combinations of stream size and compression seem to trigger a warning in AAR upon load! This particular case is now a moot point, as save() and restore() have been reverted to being no-ops (with a single warning message given if found) in a Text Stream.</p>
<p>We have been advised that certain stream operators may not be strictly allowed within certain parts of a stream (particularly certain graphics state operators after path construction has started). No Reader seems to give problems with this at the moment, but users should be aware that the ordering of their PDF::Builder calls <i>may</i> need to be updated at some point, to get PDFs usable on all Readers. If necessary, we will add code to enforce this (or at least, warn of potential problems). Please feel free to report if you find such restrictions are necessary.</p>
<p>Also note that not all <i>filters</i> (including compression methods) may be supported on all Readers. For example, at this time, AAR (and a number of other Readers) apparently do not support CCITT Group 4 Fax compression (for some TIFF images). This remains under investigation.</p> <h3>PDF Versions Supported</h3>
<p>When creating a PDF file using the functions in PDF::Builder, the output is marked as PDF 1.4. This does not mean that all <i>PDF</i> functionality up through 1.4 is supported! There are almost surely features missing as far back as the PDF 1.0 standard.</p>
<p>The big problem is when a PDF of version 1.5 or higher is imported or opened in PDF::Builder. If it contains content that is actually unsupported by this software, there is a chance that something will break. This does not guarantee that a PDF marked as &quot;1.7&quot; will go down in flames when read by PDF::Builder, or that a PDF written back out will break in a Reader, but the possibility is there. Much PDF writer software simply marks its output as the highest version of PDF at the time (usually 1.7), even if there is no content beyond, say, 1.2. There is <i>some</i> handling of PDF 1.5 items in PDF::Builder, such as cross reference streams, but support beyond 1.4 is very limited. All we can say is to be careful when handling PDFs whose version is above 1.4, and test thoroughly, as they may break at some point.</p>
<p>PDF::Builder includes a simple version control mechanism, where the initial PDF version to be output (default 1.4) can be set by the programmer. Input PDFs greater than 1.4 (current output level) will receive a warning (can be suppressed) that the output level will be raised to that level. The use of PDF features greater than the current output level will likewise trigger a warning that the output level is to be raised to the necessary level. If this is not desired, you should avoid using those PDF features which are higher than the desired PDF output level.</p> <h3>History</h3>
<p>PDF::API2 was originally written by Alfred Reibenschuh, derived from Martin Hosken's Text::PDF via the Text::PDF::API wrapper. In 2009, Otto Hirr started the PDF::API3 fork, but it never went anywhere. In 2011, PDF::API2 maintenance was taken over by Steve Simms. In 2017, PDF::Builder was forked by Phil M. Perry, who desired a more aggressive schedule of new features and bug fixes than Simms was providing, although some of Simms's work <i>has</i> been ported from PDF::API2.</p>
<p>According to Alfred Reibenschuh's 2005 presentation &quot;pdfapi2_for_fun_and_profit_APW2005.pdf&quot; (on http://pdfapi2.sourceforge.net, an unmaintained site), the history of PDF::API2 (the predecessor to PDF::Builder) goes as such:</p>
<ul> <li>First Code implemented based on PDFlib-0.6 (AFPL)</li> <li>Changed to Text::PDF with a total rewrite as Text::PDF::API (procedural)</li> <li>Unmaintainable Code triggered rewrite into new Namespace PDF::API2 (object-oriented, LGPL)</li> <li>Object-Structure streamlined in 0.4x</li>
</ul>
<p>At Simms's request, the name of the new offering was changed from PDF::API4 to PDF::Builder, to reduce the chance of confusion due to parallel development. Perry's intent is to keep all internal methods as upwardly compatible with PDF::API2 as possible, although it is likely that there will be some drift (incompatibilities) over time. At least initially, any program written based on PDF::API2 should be convertible to PDF::Builder simply by changing &quot;API2&quot; anywhere it occurs to &quot;Builder&quot;. See the INFO/KNOWN_INCOMP known incompatibilities file for further information.</p>
<p><i>Thanks...</i></p>
<p>Many users have helped out by reporting bugs and requesting enhancements. A special shout out goes to those who have contributed code and tests, or coordinated their package development with the needs of PDF::Builder: Ben Bullock, Cary Gravel, Gregor Herrmann, Petr Pisar, Jeffrey Ratcliffe, Steve Simms (via PDF::API2 fixes), and Johan Vromans. Drop me a line if I've overlooked your contribution!</p> <h2>DETAILED NOTES ON METHODS</h2>
<p><b>Note:</b> older versions of this package named various (hash element) options with leading dashes (hyphens) in the name, e.g., '-encode'. The use of a dash is now optional, and options are documented with names <i>not</i> using dashes. While the use of dashed option names is deprecated and discouraged, they will remain legal for some time to come. At some point in the future, it is possible that support for dashed names will be withdrawn, so it would be good practice to start using undashed names in new and revised code.</p> <h3>After saving a file...</h3>
<p>Note that a PDF object such as $pdf cannot continue to be used after saving an output PDF file or string with $pdf-&gt;save(), saveas(), or stringify(). There is some cleanup and other operations done internally which make the object unusable for further operations. You will likely receive an error message about <b>can't call method new_obj on an undefined value</b> if you try to keep using a PDF object.</p> <h3>IntegrityCheck</h3>
<p>The PDF::Builder methods that open an existing PDF file, pass it by the integrity checker method, &quot;$self-&gt;IntegrityCheck(level, content)&quot;. This method servers two purposes: 1) to find any &quot;/Version&quot; settings that override the PDF version found in the PDF heading, and 2) perform some basic validations on the contents of the PDF.</p>
<p>The &quot;level&quot; parameter accepts the following values:</p>
<dl> 
<dt>0</dt> 
<dd>Do not output any diagnostic messages; just return any version override.</dd> 
<dt>1</dt> 
<dd>Output error-level (serious) diagnostic messages, as well as returning any version override. <p>Errors include, in no place was the /Root object specified, or if it was, the indicated object was not found. An object claims another object as its child (/Kids list), but another object has already claimed that child. An object claims a child, but that child does not list a Parent, or the child lists a different Parent.</p> </dd> 
<dt>2</dt> 
<dd>Output error- (serious) and warning- (less serious) level diagnostic messages, as well as returning any version override. <b>This is the default.</b></dd> 
<dt>3</dt> 
<dd>Output error- (serious), warning- (less serious), and note- (informational) level diagnostic messages, as well as returning any version override. <p>Notes include, in no place was the (optional) /Info object specified, or if it was, the indicated object was not found. An object was referenced, but no entry for it was found among the objects. (This may be OK if the object is not defined, or is on the free list, as the reference will then be ignored.) An object is defined, but it appears that no other object is referencing it.</p> </dd> 
<dt>4</dt> 
<dd>Output error-, warning-, and note-level diagnostic messages, as well as returning any version override. Also dump the diagnostic data structure.</dd> 
<dt>5</dt> 
<dd>Output error-, warning-, and note-level diagnostic messages, as well as returning any version override. Also dump the diagnostic data structure and the $self data structure (generally useful only if you have already read in the PDF file).</dd>
</dl>
<p>The version is a string (e.g., '1.5') if found, otherwise &quot;undef&quot; (undefined value) is returned.</p>
<p>For controlling the &quot;automatic&quot; call to IntegrityCheck (via opens), the level may be given with the option (flag) &quot;diaglevel =&gt; <i>n</i>&quot;, where &quot;n&quot; is between 0 and 5.</p> <h3>Preferences - set user display preferences</h3>
<dl> 
<dt>$pdf-&gt;preferences(%options)</dt> 
<dd>Controls viewing preferences for the PDF.</dd>
</dl>
<p><i>Page Mode Options</i></p>
<dl> 
<dt>fullscreen</dt> 
<dd>Full-screen mode, with no menu bar, window controls, or any other window visible.</dd> 
<dt>thumbs</dt> 
<dd>Thumbnail images visible.</dd> 
<dt>outlines</dt> 
<dd>Document outline visible.</dd>
</dl>
<p><i>Page Layout Options</i></p>
<dl> 
<dt>singlepage</dt> 
<dd>Display one page at a time.</dd> 
<dt>onecolumn</dt> 
<dd>Display the pages in one column.</dd> 
<dt>twocolumnleft</dt> 
<dd>Display the pages in two columns, with odd-numbered pages on the left.</dd> 
<dt>twocolumnright</dt> 
<dd>Display the pages in two columns, with odd-numbered pages on the right.</dd>
</dl>
<p><i>Viewer Options</i></p>
<dl> 
<dt>hidetoolbar</dt> 
<dd>Specifying whether to hide tool bars.</dd> 
<dt>hidemenubar</dt> 
<dd>Specifying whether to hide menu bars.</dd> 
<dt>hidewindowui</dt> 
<dd>Specifying whether to hide user interface elements.</dd> 
<dt>fitwindow</dt> 
<dd>Specifying whether to resize the document's window to the size of the displayed page.</dd> 
<dt>centerwindow</dt> 
<dd>Specifying whether to position the document's window in the center of the screen.</dd> 
<dt>displaytitle</dt> 
<dd>Specifying whether the window's title bar should display the document title taken from the Title entry of the document information dictionary.</dd> 
<dt>afterfullscreenthumbs</dt> 
<dd>Thumbnail images visible after Full-screen mode.</dd> 
<dt>afterfullscreenoutlines</dt> 
<dd>Document outline visible after Full-screen mode.</dd> 
<dt>printscalingnone</dt> 
<dd>Set the default print setting for page scaling to none.</dd> 
<dt>simplex</dt> 
<dd>Print single-sided by default.</dd> 
<dt>duplexflipshortedge</dt> 
<dd>Print duplex by default and flip on the short edge of the sheet.</dd> 
<dt>duplexfliplongedge</dt> 
<dd>Print duplex by default and flip on the long edge of the sheet.</dd>
</dl>
<p><i>Page Fit Options</i></p>
<p>These options are used for the &quot;firstpage&quot; layout, as well as for Annotations, Named Destinations and Outlines. For Annotations and Named Destinations, the first form given is for the fit as a hash element (option), while the second is as given as a list (before any options).</p>
<dl> 
<dt>'fit' =&gt; 1</dt> 
 
<dt>'fit'</dt> 
<dd>Display the page designated by $page, with its contents magnified just enough to fit the entire page within the window both horizontally and vertically. If the required horizontal and vertical magnification factors are different, use the smaller of the two, centering the page within the window in the other dimension. Bottom line: the entire page is shown, as large as possible.</dd> 
<dt>'fith' =&gt; $top</dt> 
 
<dt>'fith', $top</dt> 
<dd>Display the page designated by $page, with the vertical coordinate $top positioned at the top edge of the window and the contents of the page magnified just enough to fit the entire width of the page within the window. Bottom line: like 'fit', but scrolled vertically to put desired y coordinate at the very top edge.</dd> 
<dt>'fitv' =&gt; $left</dt> 
 
<dt>'fitv', $left</dt> 
<dd>Display the page designated by $page, with the horizontal coordinate $left positioned at the left edge of the window and the contents of the page magnified just enough to fit the entire height of the page within the window. Bottom line: like 'fit', but scrolled horizontally to put desired x coordinate at the very left edge.</dd> 
<dt>'fitr' =&gt; [ $left, $bottom, $right, $top ]</dt> 
 
<dt>'fitr', $left, $bottom, $right, $top</dt> 
<dd>Display the page designated by $page, with its contents magnified just enough to fit the rectangle specified by the coordinates $left, $bottom, $right, and $top entirely within the window both horizontally and vertically. If the required horizontal and vertical magnification factors are different, use the smaller of the two, centering the rectangle within the window in the other dimension. Bottom line: defines a <i>viewport</i> into the page by giving its corners. Cf. 'xyz', but all 4 corners of the viewport rectangle are given.</dd> 
<dt>'fitb' =&gt; 1</dt> 
 
<dt>'fitb'</dt> 
<dd>Display the page designated by $page, with its contents magnified just enough to fit its bounding box entirely within the window both horizontally and vertically. If the required horizontal and vertical magnification factors are different, use the smaller of the two, centering the bounding box within the window in the other dimension. Similar to 'fit'.</dd> 
<dt>'fitbh' =&gt; $top</dt> 
 
<dt>'fitbh', $top</dt> 
<dd>Display the page designated by $page, with the vertical coordinate $top positioned at the top edge of the window and the contents of the page magnified just enough to fit the entire width of its bounding box within the window. Like 'fitb', but scrolled vertically so that $top is at the top edge of the display.</dd> 
<dt>'fitbv' =&gt; $left</dt> 
 
<dt>'fitbv', $left</dt> 
<dd>Display the page designated by $page, with the horizontal coordinate $left positioned at the left edge of the window and the contents of the page magnified just enough to fit the entire height of its bounding box within the window. Like 'fitb', but scrolled horizontally so that $left is at the left edge of the display.</dd> 
<dt>'xyz' =&gt; [ $left, $top, $zoom ]</dt> 
 
<dt>'xyz', $left, $top, $zoom</dt> 
<dd>Display the page designated by $page, with the coordinates &quot;[$left, $top]&quot; positioned at the <b>top-left corner</b> of the viewport and the contents of the page <b>magnified</b> by the factor $zoom. An &quot;undef&quot; value for any of the parameters $left, $top, or $zoom specifies that the current value of that parameter is to be retained unchanged. So, if you are viewing a page at a certain location and zoom factor, your new page should be positioned at the same x,y and be at the same zoom (if all three are &quot;undef&quot;). Cf. 'fitr', but only one corner is given, along with the magnification.</dd>
</dl>
<p><i>Initial Page Options</i></p>
<dl> 
<dt>firstpage =&gt; [ $page, %options ]</dt> 
<dd>Specifying the page (either a page number or a page object) to be displayed, plus one of the location options listed above in &quot;Page Fit Options&quot;.</dd>
</dl>
<p><i>Example</i></p>

<pre>    $pdf-&gt;preferences(
        fullscreen =&gt; 1,
        onecolumn =&gt; 1,
        afterfullscreenoutlines =&gt; 1,
        firstpage =&gt; [$page, fit =&gt; 1],
    );
</pre> <h3>info Example</h3>
<pre>    %h = $pdf-&gt;info(
        'Author'       =&gt; &quot;Alfred Reibenschuh&quot;,
        'CreationDate' =&gt; &quot;D:20020911000000+01'00'&quot;,
        'ModDate'      =&gt; &quot;D:YYYYMMDDhhmmssOHH'mm'&quot;,
        'Creator'      =&gt; &quot;fredos-script.pl&quot;,
        'Producer'     =&gt; &quot;PDF::Builder&quot;,
        'Title'        =&gt; &quot;some Publication&quot;,
        'Subject'      =&gt; &quot;perl ?&quot;,
        'Keywords'     =&gt; &quot;all good things are pdf&quot;
    );
    print &quot;Author: $h{'Author'}\n&quot;;
</pre> <h3>XMP XML example</h3>
<pre>    $xml = $pdf-&gt;xmpMetadata();
    print &quot;PDFs Metadata reads: $xml\n&quot;;
    $xml=&lt;&lt;EOT;
    &lt;?xpacket begin='' id='W5M0MpCehiHzreSzNTczkc9d'?&gt;
    &lt;?adobe-xap-filters esc=&quot;CRLF&quot;?&gt;
    &lt;x:xmpmeta
      xmlns:x='adobe:ns:meta/'
      x:xmptk='XMP toolkit 2.9.1-14, framework 1.6'&gt;
        &lt;rdf:RDF
          xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#'
          xmlns:iX='http://ns.adobe.com/iX/1.0/'&gt;
            &lt;rdf:Description
              rdf:about='uuid:b8659d3a-369e-11d9-b951-000393c97fd8'
              xmlns:pdf='http://ns.adobe.com/pdf/1.3/'
              pdf:Producer='Acrobat Distiller 6.0.1 for Macintosh'&gt;&lt;/rdf:Description&gt;
            &lt;rdf:Description
              rdf:about='uuid:b8659d3a-369e-11d9-b951-000393c97fd8'
              xmlns:xap='http://ns.adobe.com/xap/1.0/'
              xap:CreateDate='2004-11-14T08:41:16Z'
              xap:ModifyDate='2004-11-14T16:38:50-08:00'
              xap:CreatorTool='FrameMaker 7.0'
              xap:MetadataDate='2004-11-14T16:38:50-08:00'&gt;&lt;/rdf:Description&gt;
            &lt;rdf:Description
              rdf:about='uuid:b8659d3a-369e-11d9-b951-000393c97fd8'
              xmlns:xapMM='http://ns.adobe.com/xap/1.0/mm/'
              xapMM:DocumentID='uuid:919b9378-369c-11d9-a2b5-000393c97fd8'/&gt;&lt;/rdf:Description&gt;
            &lt;rdf:Description
              rdf:about='uuid:b8659d3a-369e-11d9-b951-000393c97fd8'
              xmlns:dc='http://purl.org/dc/elements/1.1/'
              dc:format='application/pdf'&gt;
                &lt;dc:description&gt;
                  &lt;rdf:Alt&gt;
                    &lt;rdf:li xml:lang='x-default'&gt;Adobe Portable Document Format (PDF)&lt;/rdf:li&gt;
                  &lt;/rdf:Alt&gt;
                &lt;/dc:description&gt;
                &lt;dc:creator&gt;
                  &lt;rdf:Seq&gt;
                    &lt;rdf:li&gt;Adobe Systems Incorporated&lt;/rdf:li&gt;
                  &lt;/rdf:Seq&gt;
                &lt;/dc:creator&gt;
                &lt;dc:title&gt;
                  &lt;rdf:Alt&gt;
                    &lt;rdf:li xml:lang='x-default'&gt;PDF Reference, version 1.6&lt;/rdf:li&gt;
                  &lt;/rdf:Alt&gt;
                &lt;/dc:title&gt;
            &lt;/rdf:Description&gt;
        &lt;/rdf:RDF&gt;
    &lt;/x:xmpmeta&gt;
    &lt;?xpacket end='w'?&gt;
    EOT
    $xml = $pdf-&gt;xmpMetadata($xml);
    print &quot;PDF metadata now reads: $xml\n&quot;;
</pre> <h3>&quot;BOX&quot; METHODS</h3>
<p><b>A general note:</b> Use care if specifying a different Media Box (or other &quot;box&quot;) for a page, than the global &quot;box&quot; setting, to define the whole &quot;chain&quot; of boxes on the page, to avoid surprises. For example, to define a global Media Box (paper size) and a global Crop Box, and then define a new page-level Media Box <i>without</i> defining a new page-level Crop Box, may give odd results in the resultant cropping. Such combinations are not well defined.</p>
<p>All dimensions in boxes default to the default User Unit, which is points (1/72 inch). Note that the PDF specification limits sizes and coordinates to 14400 User Units (200 inches, for the default User Unit of one point), and Adobe products (so far) follow this limit for Acrobat and Distiller. It is worth noting that other PDF writers and readers may choose to ignore the 14400 unit limit, with or without the use of a specified User Unit. Therefore, PDF::Builder does not enforce any limits on coordinates -- it's <i>your</i> responsibility to consider what readers and other PDF tools may be used with a PDF you produce! Also note that earlier Acrobat readers had coordinate limits as small as 3240 User Units (45 inches), and <i>minimum</i> media size of 72 or 3 User Units.</p>
<p><i>User Units (userunit)</i></p>

<pre>    $pdf-&gt;userunit($number)
</pre>

<p>The default User Unit in the PDF coordinate system is one point (1/72 inch). You can think of it as a scale factor to enable larger (or even, smaller) documents. This method may be used (for PDF 1.6 and higher) to set the User Unit to some number of points. For example, userunit(72) will set the scale multiplier to 72.0 points per User Unit, or 1 inch to the User Unit. Any number greater than zero is acceptable, although some readers and tools may not handle User Units of less than 1.0 very well.</p><p>Not all readers respect the User Unit, if you give one, or handle it in exactly the same way. Adobe Distiller, for one, does not use it. How User Units are handled may vary from reader to reader. Adobe Acrobat, at this writing, respects User Unit in version 7.0 and up, but limits it to 75000 (giving a maximum document size of 15 million inches or 236.7 miles or 381 km). Other readers and PDF tools may allow a larger (or smaller) limit.</p>
<p><b>Your Mileage May Vary:</b> Some readers ignore a global User Unit setting and do <i>not</i> have pages inherit it (PDF::Builder duplicates it on each page to simulate inheritance). Some readers may give spurious warnings about truncated content when a Media Box is changed while User Units are being used. Some readers do strange things with Crop Boxes when a User Unit is in effect.</p>
<p>Depending on the reader used, the effect of a larger User Unit (greater than 1) may mean lower resolution (chunkier or coarser appearance) in the rendered document. If you're printing something the size of a highway billboard, this may not matter to you, but you should be aware of the possibility (even with fractional coordinates). Conversely, a User Unit of less than 1.0 (if permitted) reduces the allowable size of your document, but <i>may</i> result in greater resolution.</p>
<p>A global (PDF level) User Unit setting is inherited by each page (an action by PDF::Builder, not necessarily automatically done by the reader), or can be overridden by calling userunit in the page. Do not give more than one global userunit setting, as only the last one will be used. Setting a page's User Unit (if &quot;$page-&gt;&quot; instead) is permitted (overriding the global setting for this page). However, many sources recommend against doing this, as results may not be as expected (once again, depending on the quirks of the reader).</p>
<p>Remember to call &quot;userunit&quot; <i>before</i> calling anything having to do with page or box sizes, or coordinates. Especially when setting 'named' box sizes, the methods need to know the current User Unit so that named page sizes (in points) may be scaled down to the current User Unit.</p> <p><i>Media Box (mediabox)</i></p>

<pre>    $pdf-&gt;mediabox($name)
    $pdf-&gt;mediabox($name, orient =&gt; 'orientation' )
    $pdf-&gt;mediabox($w,$h)
    $pdf-&gt;mediabox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;mediabox()
</pre>

<p>Sets the global Media Box (or page's Media Box, if &quot;$page-&gt;&quot; instead). This defines the width and height (or by corner coordinates, or by standard name) of the output page itself, such as the physical paper size. This is normally the largest of the &quot;boxes&quot;. If any subsidiary box (within it) exceeds the media box, the portion of the material or boxes outside of the Media Box will be ignored. That is, the Media Box is the One Box to Rule Them All, and is the overall limit for other boxes (some documentation refers to the Media Box as &quot;clipping&quot; other boxes). In addition, the Media Box defines the overall <i>coordinate system</i> for text and graphics operations.</p><p>If no arguments are given, the current Media Box (global or page) coordinates are returned instead. The former &quot;get_mediabox&quot; (page only) function was <b>deprecated</b> and has been removed. In addition, when <i>setting</i> the Media Box, the resulting coordinates are returned. This permits you to specify the page size by a name (alias) and get the dimensions back, all in one call.</p>
<p>Note that many printers can <b>not</b> print all the way to the physical edge of the paper, so you should plan to leave some blank margin, even outside of any crop marks and bleeds. Printers and on-screen readers are free to discard any content found outside the Media Box, and printers may discard some material just inside the Media Box.</p>
<p>A <i>global</i> Media Box is <b>required</b> by the PDF spec; if not explicitly given, PDF::Builder will set the global Media Box to US Letter size (8.5in x 11in). This is the media size that will be used for all pages if you do not specify a &quot;mediabox&quot; call on a page. That is, a global (PDF level) mediabox setting is inherited by each page, or can be overridden by setting mediabox in the page. Do not give more than one global mediabox setting, as only the last one will be used.</p>
<p>If you give a single string name (e.g., 'A4'), you may optionally add an orientation to turn the page 90 degrees into Landscape mode: &quot;orient =&gt; 'L'&quot; or &quot;orient =&gt; 'l'&quot;. &quot;orient&quot; is the only option recognized, and a string beginning with an 'L' or 'l' (for Landscape) is the only value of interest (anything else is treated as Portrait mode). The <i>y</i> axis still runs from 0 at the bottom of the page to what used to be the page <i>width</i> (now, <i>height</i>) at the top, and likewise for the <i>x</i> axis: 0 at left to (former) <i>height</i> at the right. That is, the coordinate system is the same as before, except that the height and width are different.</p>
<p>The lower left corner does not <i>have</i> to be 0,0. It can be any values you want, including negative values (so long as the resulting media's sides are at least one point long). &quot;mediabox&quot; sets the coordinate system (including the origin) of the graphics and text that will be drawn, as well as for subsequent &quot;boxes&quot;. It's even possible to give any two opposite corners (such as upper left and lower right). The coordinate system will be rearranged (by the Reader) to still be the conventional minimum &quot;x&quot; and &quot;y&quot; in the lower left (i.e., you can't make &quot;y&quot; <i>increase</i> from top to bottom!).</p>
<p><b>Example:</b></p> 
<pre>    $pdf = PDF::Builder-&gt;new();
    $pdf-&gt;mediabox('A4'); # A4 size (595 Pt wide by 842 Pt high)
    ...
    $pdf-&gt;saveas('our/new.pdf');
    $pdf = PDF::Builder-&gt;new();
    $pdf-&gt;mediabox(595, 842); # A4 size, with implicit 0,0 LL corner
    ...
    $pdf-&gt;saveas('our/new.pdf');
    $pdf = PDF::Builder-&gt;new;
    $pdf-&gt;mediabox(0, 0, 595, 842); # A4 size, with explicit 0,0 LL corner
    ...
    $pdf-&gt;saveas('our/new.pdf');
</pre>

<p>See the PDF::Builder::Resource::PaperSizes source code for the full list of supported names (aliases) and their dimensions in points. You are free to add additional paper sizes to this file, if you wish. You might want to do this if you frequently use a standard page size in rotated (Landscape) mode. See also the &quot;getPaperSizes&quot; call in PDF::Builder::Util. These names (aliases) are also usable in other &quot;box&quot; calls, although useful only if the &quot;box&quot; is the same size as the full media (Media Box), and you don't mind their starting at 0,0.</p>
<p><i>Crop Box (cropbox)</i></p>

<pre>    $pdf-&gt;cropbox($name)
    $pdf-&gt;cropbox($name, orient =&gt; 'orientation')
    $pdf-&gt;cropbox($w,$h)
    $pdf-&gt;cropbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;cropbox()
</pre>

<p>Sets the global Crop Box (or page's Crop Box, if &quot;$page-&gt;&quot; instead). This will define the media size to which the output will later be <i>clipped</i>. Note that this does <b>not</b> itself output any crop marks to guide cutting of the paper! PDF Readers should consider this to be the <i>visible</i> portion of the page, and anything found outside it <i>may</i> be clipped (invisible). By default, it is equal to the Media Box, but may be defined to be smaller, in the coordinate system set by the Media Box. A global setting will be inherited by each page, but can be overridden on a per-page basis.</p><p>A Reader or Printer may choose to discard any clipped (invisible) part of the page, and show only the area <i>within</i> the Crop Box. For example, if your page Media Box is A4 (0,0 to 595,842 Points), and your Crop Box is (100,100 to 495,742), a reader such as Adobe Acrobat Reader may show you a page 395 by 642 Points in size (i.e., just the visible area of your page). Other Readers may show you the full media size (Media Box) and a 100 Point wide blank area (in this example) around the visible content.</p>
<p>If no arguments are given, the current Crop Box (global or page) coordinates are returned instead. The former &quot;get_cropbox&quot; (page only) function was <b>deprecated</b> and has been removed. If a Crop Box has not been defined, the Media Box coordinates (which always exist) will be returned instead. In addition, when <i>setting</i> the Crop Box, the resulting coordinates are returned. This permits you to specify the crop box by a name (alias) and get the dimensions back, all in one call.</p>
<p>Do not confuse the Crop Box with the &quot;Trim Box&quot;, which shows where printed paper is expected to actually be <i>cut</i>. Some PDF Readers may reduce the visible &quot;paper&quot; background to the size of the crop box; others may simply omit any content outside it. Either way, you would lose any trim or crop marks, printer instructions, color alignment dots, or other content outside the Crop Box. <i>A good use of the Crop Box</i> would be limit printing to the area where a printer <i>can</i> reliably put down ink, and leave white the edge areas where paper-handling mechanisms prevent ink or toner from being applied. This would keep you from accidentally putting valuable content in an area where a printer will refuse to print, yet permit you to include a bleed area and space for printer's marks and instructions. Needless to say, if your printer cannot print to the very edge of the paper, you will need to trim (cut) the printed sheets to get true bleeds.</p>
<p>A global (PDF level) cropbox setting is inherited by each page, or can be overridden by setting cropbox in the page. As with &quot;mediabox&quot;, only one crop box may be set at this (PDF) level. As with &quot;mediabox&quot;, a named media size may have an orientation (l or L) for Landscape mode. Note that the PDF level global Crop Box will be used <i>even if</i> the page gets its own Media Box. That is, the page's Crop Box inherits the global Crop Box, not the page Media Box, even if the page has its own media size! If you set the page's own Media Box, you should consider also explicitly setting the page Crop Box (and other boxes).</p> <p><i>Bleed Box (bleedbox)</i></p>

<pre>    $pdf-&gt;bleedbox($name)
    $pdf-&gt;bleedbox($name, orient =&gt; 'orientation')
    $pdf-&gt;bleedbox($w,$h)
    $pdf-&gt;bleedbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;bleedbox()
</pre>

<p>Sets the global Bleed Box (or page's Bleed Box, if &quot;$page-&gt;&quot; instead). This is typically used in printing on paper, where you want ink or color (such as thumb tabs) to be printed a bit beyond the final paper size, to ensure that the cut paper <i>bleeds</i> (the cut goes <i>through</i> the ink), rather than accidentally leaving some white paper visible outside. Allow enough &quot;bleed&quot; over the expected trim line to account for minor variations in paper handling, folding, and cutting; to avoid showing white paper at the edge. The Bleed Box is where <i>printing</i> could actually extend to; the Trim Box is normally within it, where the paper would actually be <i>cut</i>. The default value is equal to the Crop Box, but is often a bit smaller. The space between the Bleed Box and the Crop Box is available for printer instructions, color alignment dots, etc., while crop marks (trim guides) are at least partly within the bleed area (and should be printed after content is printed).</p><p>If no arguments are given, the current Bleed Box (global or page) coordinates are returned instead. The former &quot;get_bleedbox&quot; (page only) function was <b>deprecated</b> and has been removed. If a Bleed Box has not been defined, the Crop Box coordinates (if defined) will be returned, otherwise the Media Box coordinates (which always exist) will be returned. In addition, when <i>setting</i> the Bleed Box, the resulting coordinates are returned. This permits you to specify the bleed box by a name (alias) and get the dimensions back, all in one call.</p>
<p>A global (PDF level) bleedbox setting is inherited by each page, or can be overridden by setting bleedbox in the page. As with &quot;mediabox&quot;, only one bleed box may be set at this (PDF) level. As with &quot;mediabox&quot;, a named media size may have an orientation (l or L) for Landscape mode. Note that the PDF level global Bleed Box will be used <i>even if</i> the page gets its own Crop Box. That is, the page's Bleed Box inherits the global Bleed Box, not the page Crop Box, even if the page has its own media size! If you set the page's own Media Box or Crop Box, you should consider also explicitly setting the page Bleed Box (and other boxes).</p> <p><i>Trim Box (trimbox)</i></p>

<pre>    $pdf-&gt;trimbox($name)
    $pdf-&gt;trimbox($name, orient =&gt; 'orientation')
    $pdf-&gt;trimbox($w,$h)
    $pdf-&gt;trimbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;trimbox()
</pre>

<p>Sets the global Trim Box (or page's Trim Box, if &quot;$page-&gt;&quot; instead). This is supposed to be the actual dimensions of the finished page (after trimming of the paper). In some production environments, it is useful to have printer's instructions, cut marks, and so on outside of the trim box. The default value is equal to Crop Box, but is often a bit smaller than any Bleed Box, to allow the desired &quot;bleed&quot; effect.</p><p>If no arguments are given, the current Trim Box (global or page) coordinates are returned instead. The former &quot;get_trimbox&quot; (page only) function was <b>deprecated</b> and has been removed. If a Trim Box has not been defined, the Crop Box coordinates (if defined) will be returned, otherwise the Media Box coordinates (which always exist) will be returned. In addition, when <i>setting</i> the Trim Box, the resulting coordinates are returned. This permits you to specify the trim box by a name (alias) and get the dimensions back, all in one call.</p>
<p>A global (PDF level) trimbox setting is inherited by each page, or can be overridden by setting trimbox in the page. As with &quot;mediabox&quot;, only one trim box may be set at this (PDF) level. As with &quot;mediabox&quot;, a named media size may have an orientation (l or L) for Landscape mode. Note that the PDF level global Trim Box will be used <i>even if</i> the page gets its own Crop Box. That is, the page's Trim Box inherits the global Trim Box, not the page Crop Box, even if the page has its own media size! If you set the page's own Media Box or Crop Box, you should consider also explicitly setting the page Trim Box (and other boxes).</p> <p><i>Art Box (artbox)</i></p>

<pre>    $pdf-&gt;artbox($name)
    $pdf-&gt;artbox($name, orient =&gt; 'orientation')
    $pdf-&gt;artbox($w,$h)
    $pdf-&gt;artbox($llx,$lly, $urx,$ury)
    ($llx,$lly, $urx,$ury) = $pdf-&gt;artbox()
</pre>

<p>Sets the global Art Box (or page's Art Box, if &quot;$page-&gt;&quot; instead). This is supposed to define &quot;the extent of the page's <i>meaningful</i> content (including [margins])&quot;. It might exclude some content, such as Headlines or headings. Any binding or punched-holes margin would typically be outside of the Art Box, as would be page numbers and running headers and footers. The default value is equal to the Crop Box, although normally it would be no larger than any Trim Box. The Art Box may often be used for defining &quot;important&quot; content (e.g., <i>excluding</i> advertisements) that may or may not be brought over to another page (e.g., N-up printing).</p><p>If no arguments are given, the current Art Box (global or page) coordinates are returned instead. The former &quot;get_artbox&quot; (page only) function was <b>deprecated</b> and has been removed. If an Art Box has not been defined, the Crop Box coordinates (if defined) will be returned, otherwise the Media Box coordinates (which always exist) will be returned. In addition, when <i>setting</i> the Art Box, the resulting coordinates are returned. This permits you to specify the art box by a name (alias) and get the dimensions back, all in one call.</p>
<p>A global (PDF level) artbox setting is inherited by each page, or can be overridden by setting artbox in the page. As with &quot;mediabox&quot;, only one art box may be set at this (PDF) level. As with &quot;mediabox&quot;, a named media size may have an orientation (l or L) for Landscape mode. Note that the PDF level global Art Box will be used <i>even if</i> the page gets its own Crop Box. That is, the page's Art Box inherits the global Art Box, not the page Crop Box, even if the page has its own media size! If you set the page's own Media Box or Crop Box, you should consider also explicitly setting the page Art Box (and other boxes).</p> <p><i>Suggested Box Usage</i></p>
<p>See &quot;examples/Boxes.pl&quot; for an example of using boxes.</p>
<p>How you define your boxes (or let them default) is up to you, depending on whether you're duplex printing US Letter or A4 on your laser printer, to be spiral bound on the bind margin, or engaging a professional printer. In the latter case, discuss in advance with the print firm what capabilities (and limitations) they have and what information they need from a PDF file. For instance, they may not want a Crop Box defined, and may call for very specific box sizes. For large press runs, they may print multiple pages (N-up) duplexed on large web roll &quot;signatures&quot;, which are then intricately folded and guillotined (trimmed) and bound together into books or magazines. You would usually just supply a PDF with all the pages; they would take care of the signature layout (which includes offsets and 180 degree rotations).</p>
<p>(As an aside, don't count on a commercial printer having any particular font available, so be sure to ask. Usually they will want you to embed all fonts used, but ask first, and double-check before handing over the print job! TTF/OTF fonts (ttfont()) are embedded by default, but other fonts (core, ps, bdf, cjk) are not! A printer <i>may</i> have a core font collection, but they are free to substitute a &quot;workalike&quot; font for any given core font, and the results may not match what you saw on your PC!)</p>
<p>On the assumption that you're using a single sheet (US Letter or A4) laser or inkjet printer, are you planning to trim each sheet down to a smaller final size? If so, you can do true bleeds by defining a Trim Box and a slightly larger Bleed Box. You would print bleeds (all the way to the finished edge) out to the Bleed Box, but nothing is enforced about the Bleed Box. At the other end of the spectrum, you would define the Media Box to be the physical paper size being printed on. Most printers reserve a little space on the sides (and possibly top and bottom) for paper handling, so it is often good to define your Crop Box as the printable area. Remember that the Media Box sets the coordinate system used, so you still need to avoid going outside the Crop Box with content (most readers and printers will not show any ink outside of the Crop Box). Whether or not you define a Crop Box, you're going to almost always end up with white paper on at least the sides.</p>
<p>For small in-house jobs, you probably won't need color alignment dots and other such professional instructions and information between the Bleed Box and the Crop Box, but crop marks for trimming (if used) should go just outside the Trim Box (partly or wholly within the Bleed Box), and be drawn <i>after</i> all content. If you're <i>not</i> trimming the paper, don't try to do any bleed effects (including solid background color pages/covers), as you will usually have a white edge around the sheet anyway (printers leave a clean, dry route for the feed rollers). Don't count on a PDF document <i>never</i> being physically printed, and not just displayed (where you can do things like bleed all the way to the media edge). Finally, for single sheet printing, an Art Box is probably unnecessary, but if you're combining pages into N-up prints, or doing other manipulations, it may be useful.</p>
<p><i>Box Inheritance</i></p>
<p>What Media, Crop, Bleed, Trim, and Art Boxes a page gets can be a little complicated. Note that usually, only the Media and Crop Boxes will have a clear visual effect. The visual effect of the other boxes (if any) may be very subtle.</p>
<p>First, everything is set at the global (PDF) level. The Media Box is always defined, and defaults to US Letter (8.5 inches wide by 11 inches high). The global Crop Box inherits the Media Box, unless explicitly defined. The Bleed, Trim, and Art Boxes inherit the Crop Box, unless explicitly defined. A global box should only be defined once, as the last one defined is the one that will be written to the PDF!</p>
<p>Second, a page inherits the global boxes, for its initial settings. You may call any of the box set methods (&quot;cropbox&quot;, &quot;trimbox&quot;, etc.) to explicitly set (override) any box for <i>this</i> page. Note that setting a new Media Box for the page does <b>not</b> reset the page's Crop Box -- it still uses whatever it inherited from the global Crop Box. You would need to explicitly set the page's Crop Box if you want a different setting. Likewise, the page's Bleed, Trim, and Art Boxes will not be reset by a new page Crop Box -- they will still inherit from the global (PDF) settings.</p>
<p>Third, the page Media Box (the one actually used for output pages), clips or limits all the other boxes to extend no larger than its size. For example, if the Media Box is US Letter, and you set a Crop Box of A4 size, the smaller of the two heights (11 inches) would be effective, and the smaller of the two widths (8.26 inches, 595 Points) would be effective. The <i>given</i> dimensions of a box are returned on query (get), not the <i>effective</i> dimensions clipped by the Media Box.</p> <h3>Outlines (Bookmarks)</h3>
<p>It is possible to create <i>outlines</i> (a.k.a. <i>bookmarks</i>) in a PDF document. You are not limited to entire pages as targets, but can adjust the destination dest() to bring up a specific part of a page.</p>
<p><i>Simple Single-Level set of Outline</i></p>
<p>Inserts three outlines (at the same level) in a simple list of 12 pages (055_outlines example):</p>

<pre>    my $doc = PDF::Builder-&gt; open($infile);
    $doc-&gt; outlines
        -&gt; outline
            -&gt; dest( $doc-&gt; openpage( 1 ))
            -&gt; title( '1st page (i)' );
    $doc-&gt; outlines
        -&gt; outline
            -&gt; dest( $doc-&gt; openpage( 4 ))
            -&gt; title( '4th page (1)' );
    $doc-&gt; outlines
        -&gt; outline
            -&gt; dest( $doc-&gt; openpage( 11 ))
            -&gt; title( '11th page (7)' );
</pre>
<p>dest() by default is a link to an entire page (given as the ordinal page number, <i>not</i> the document's formatted page number). The title() is what you see in the Outline or Bookmark section of your PDF Reader.</p>
<p><i>A Multi-level example Outline</i></p>
<p>It is also possible to define nested (multiple level) outlines. For the same set of pages as above, we will add two pages nested under <b>page i</b> and three pages nested under <b>page 1</b>. Note that it is common practice to make the top level <i>sections</i> (e.g., <i>preface, body, end matter</i>) and put all the real pages under them, but you still need to have each section &quot;heading&quot; map to a real page. Thus <i>preface</i> might point to page <b>i</b>, and have outlines to <b>i, ii,</b> and <b>iii</b> nested below it.</p>

<pre>    my $doc = PDF::Builder-&gt; open($infile);
    my $root =  # Outlines object (root of whole thing)
        $doc-&gt; outlines();
    my $top0 =  # Outline object at top level, initially collapsed (closed)
    $root -&gt; outline($root)
            -&gt; is_open(0)        
            -&gt; dest( $doc-&gt; openpage( 1 ))
            -&gt; title( '1st page (i)' );
    my $top1 =  # Outline object at top level
    $root -&gt; outline($root)
            -&gt; dest( $doc-&gt; openpage( 4 ))
            -&gt; title( '4th page (1)' );
    my $top2 =  # Outline object at top level. no children
    $root -&gt; outline($root)
            -&gt; dest( $doc-&gt; openpage( 11 ))
            -&gt; title( '11th page (7)' );
    # add lower level bookmarks here. there's no reason that they couldn't be
    # mixed in with the higher levels above, provided that they come after
    # their parent is defined.
    # two pages under the first top-level page (i)
    $top0 -&gt; outline($top0)
              -&gt; dest( $doc-&gt; openpage( 2 ))
              -&gt; title( '2nd page (ii)' );
 
    $top0 -&gt; outline($top0)
              -&gt; dest( $doc-&gt; openpage( 3 ))
              -&gt; title( '3rd page (iii)' );
    # three pages under the second top-level page (1). the third is
    # inserted after the first and before the second.
    my $first =
    $top1 -&gt; outline($top1)
              -&gt; dest( $doc-&gt; openpage( 5 ))
              -&gt; title( '5th page (2)' );
 
    $top1 -&gt; outline($top1)
              -&gt; dest( $doc-&gt; openpage( 6 ))
              -&gt; title( '6th page (3)' );
 
    $first -&gt; insert_after()
              -&gt; dest( $doc-&gt; openpage( 7 ))
              -&gt; title( '7th page (4)' );
</pre>
<p>It is possible to define a single outline (link) as <b>closed</b>, in which case all the outlines nested under it will be hidden (with a &quot;closed&quot; twistor). Try to avoid going more than two levels deep (one level of nesting), as the Outlines/Bookmarks column is usually fairly narrow.</p> <h3>FONT METHODS</h3>
<p><i>Core Fonts</i></p>
<p>These are the &quot;built-in&quot; fonts, in the sense that any PDF Reader is guaranteed to supply and support them. The <i>metrics</i> for the supported fonts are shipped with PDF::Builder, but not the fonts themselves.</p>
<p>Core fonts are limited to <b>single byte encodings</b>. The default encoding for the core fonts is WinAnsiEncoding (roughly the CP-1252/Windows-1252 superset of ISO-8859-1/Latin-1). See the &quot;encode&quot; option below to change this encoding.</p>
<p>There are some 14 core fonts (regular, <i>italic</i>, <b>bold</b>, and <b><i>bold-italic</i></b><b></b> variants) for Times [serif], Helvetica [sans serif], Courier [fixed pitch]; plus two symbol fonts, Symbol and Zapf Dingbats) that are supposed to be available on any PDF Reader, <b>although other fonts with very similar metrics</b> <b>are often substituted.</b></p>
<p>Windows machines have an additional 14 &quot;core&quot; fonts (15 if you count Bank Gothic): Georgia [serif], Verdana [sans serif], and Trebuchet [sans serif] in 4 variants each, along with Webdings and Wingdings). These are <i>usually</i> available on a Windows platform (but not guaranteed!). They are usually not installed by default on Linux, Mac, and other non-Windows platforms, so use caution if specifying these fonts.</p>
<p>PDF::Builder <i>does</i> supply the <b>metrics</b> for the Windows core fonts (as well as the standard ones), so it should be possible to use PDF::Builder to generate documents (PDF files) containing these fonts, even if your platform may not be able to <i>display</i> them. For instance, Font Manager will load the Windows core fonts on all platforms. It is up to the user to take care in selecting fonts, if they plan to be able to view documents using those fonts! On the other hand, the 020_corefonts example will not attempt to create listings of Windows core fonts unless it is run on a Windows platform.</p>
<p>Examples</p>

<pre>    $font1 = $pdf-&gt;corefont('Times-Roman', encode =&gt; 'latin2');
    $font2 = $pdf-&gt;corefont('Times-Bold');
    $font3 = $pdf-&gt;corefont('Helvetica');
    $font4 = $pdf-&gt;corefont('ZapfDingbats');
</pre>
<p>Core fonts can also be requested via the font() method</p>

<pre>    $font5 = $pdf-&gt;font('Courier-Oblique');
</pre>
<p>as well as being built into FontManager</p>

<pre>    $font6 = $pdf-&gt;get_font('face'=&gt;'Times', 'italic'=&gt;1, 'bold'=&gt;0);
</pre>
<p>Notes and Limitations</p>
<ul> <li>You <b>cannot</b> use UTF-8 or other multibyte encodings with core fonts, <i>only</i> single byte encodings (256 characters maximum). A PDF Reader simply does not know what to do with a multibyte character, and likely will render it as a sequence of single characters (producing gibberish). Although most single-byte encodings, at least for European languages, are supported, it is possible that you might encounter an encoding that includes a character <i>not</i> found in a given font file, or vice-versa (the font includes characters that the encoding does not give you access to).</li> <li>Do not confuse Unicode character points (such as given with an HTML entity) with single byte values or multibyte characters. The only way to access a character defined for a given encoding is with a <i>single</i> byte value in the range 0 to 255. For example, if you can't directly type a &quot;Euro&quot; symbol, it is &quot;\x80&quot; in many encodings -- you would use that instead of the Unicode &quot;\x{20AC}&quot; code point or &quot;x\{E282AC}&quot; UTF-8 byte string. It's a matter of giving a single byte value that the PDF Reader can look up in its font definition to get the desired glyph. If the &quot;Euro&quot; symbol is not found in the encoding you're using, well, you're out of luck.</li> <li>Be aware of what a given platform (operating system) and editor is using for its code page when it creates a file with your text to be turned into a PDF! If you typed a &quot;Euro&quot; but it's, say, a UTF-8 byte string in the file, you probably won't get a &quot;Euro&quot; in your PDF.</li> <li>Note that core fonts use fixed lists of expected glyphs, along with metrics such as their widths. This may not exactly match up with whatever local font file is used by the PDF Reader. It's usually pretty close, but many cases have been found where the list of glyphs is different between the core fonts and various local font files, so be aware of this. There is no guarantee that all glyphs (code points) found in one single-byte encoding will be found in another, nor that font metrics are available for all glyphs covered by a given singe-byte encoding. If you are writing in English, or even in most Western European languages, this is usually not a problem with core fonts, but for other languages and alphabets, it might be.</li> <li>Also be aware that a PDF Reader is free to substitute another font which is similar (but not necessarily identical) to the requested core font. For example, Windows machines often substitute <i>Arial</i> for the requested <i>Helvetica</i>. The metrics (widths) are the same, but the glyphs are a little different.</li> <li>Core fonts are supposed to be available on all PDF Readers, so they are not embeddable in the PDF (as TTF fonts are). This is not believed to be a problem for archival (PDF/A) documents, but may become one at some point, so you should be aware.</li>
</ul>
<p>See &quot;font automap&quot; in PDF::Builder::Resource::Font method for information on accessing more than 256 glyphs in a font, using <b>planes</b>, <i>although there is</i> <i>no guarantee that future changes to font files will permit consistent results</i>.</p>
<p>Should you use TTF instead?</p>
<p>If you need to reliably access certain characters not found in common encodings, please consider using TrueType (TTF) or OpenType (OTF) fonts via the ttfont() method. Note that you will be responsible for specifying the exact path and full file name of the TTF file, and making sure the font file is available on the PDF Writer, and possibly on the Reader (if not embedded).</p>
<p>This would enable you to use UTF-8 text, with extended glyph usability, as well as permitting the font itself to be embedded in the PDF, ensuring that you get <i>exactly</i> the glyphs you want, without any substitutions. Kerning and ligature support (via HarfBuzz::Shaper) may be more available for TTF fonts. There are tools, such as <i>FontForge</i>, which can do a fairly good (though, not perfect) job of converting a Type1 font library (if that's what your core fonts are, internally) to OTF.</p>
<p>See also PDF::Builder::Resource::Font::CoreFont.</p>
<p><i>PS Fonts</i></p>
<p>PostScript fonts are also known as &quot;Type 1&quot; fonts. These are not &quot;built-in&quot; fonts, and both the PDF Writer and any PDF Reader would need to provide the desired font files. PostScript fonts used to be very commonly used, but have fallen out of favor.</p>
<p>PS (Type 1) fonts are <i>not</i> shipped with PDF::Builder, but are expected to be found on the machine with the PDF reader. Most PDF readers do <i>not</i> install PS fonts, and it is up to the user of the PDF reader to install the needed fonts. Unlike TrueType fonts, PS (T1) fonts are not embedded in the PDF, and must be supplied on the Reader end.</p>
<p>PS fonts are limited to <b>single byte encodings</b>. The default encoding for the PS fonts is WinAnsiEncoding (roughly the CP-1252/Windows-1252 superset of ISO-8859-1/Latin-1). See the &quot;encode&quot; option below to change this encoding.</p>
<p>One characteristic of PS font usage is that <i>two</i> files are used for each font: a glyph file (&quot;.pfa&quot; for ASCII format, &quot;.pfb&quot; for binary format, or &quot;.t1&quot; for an extended format), and a metrics file (&quot;.afm&quot; for an ASCII format, or &quot;.pfm&quot; for binary format). A binary glyph file may be used with an ASCII metrics file, and vice-versa, if desired or needed. The ASCII and binary files have the same content, just in different formats.</p>
<p><b>Caution:</b> the file name given for the glyph file (first argument to &quot;psfont&quot;) <i>must</i> have a file extension of .pfa, .pfb, or .t1; as the extension will be checked to see how to parse the file.</p>
<p>WARNING: End of Adobe Support</p>
<p><b>Adobe has announced an end to support for Type 1 (Postscript/T1) fonts in its</b> <b>products. The announcement wordings are a bit vague, sometimes referring to</b> <b>&quot;all products&quot; and other times just to &quot;authoring software&quot;. Presumably, Adobe</b> <b>PDF Readers (as well as Readers supplied by other parties) will continue to</b> <b>display PDFs with Type 1 fonts for quite some time, although this is by no</b> <b>means absolutely certain. Note that this does NOT mean that PDF::Builder or</b> <b>other Third Party authoring tools may not continue to support Type 1 fonts.</b> <b>This termination by Adobe of support of a now old and obsolete font format does</b> <b>not affect the use of PDF::Builder for authoring PDFs, nor is it binding on</b> <b>other non-Adobe readers and authoring tools. However, using Adobe products for</b> <b>editing of PDFs with Type 1 fonts, and possibly of displaying them, may no</b> <b>longer be possible. At any rate, users may want to consider starting to move</b> <b>away from Type 1 font usage and switch to TTF/OTF or even core fonts, although</b> <b>it is unknown how long Type 1 Reader support will continue.</b></p>
<p>Examples</p>

<pre>    $font1 = $pdf-&gt;psfont('Times-Book.pfa', afmfile =&gt; 'Times-Book.afm');
    $font2 = $pdf-&gt;psfont('/fonts/Synest-FB.pfb', pfmfile =&gt; '/fonts/Synest-FB.pfm');
</pre>
<p>PS fonts can also be requested via the font() method</p>

<pre>    $font3 = $pdf-&gt;font('/fonts/Times-Book.t1', afmfile =&gt; '/fonts/Times-Book.afm');
</pre>
<p>as well as being capable of being loaded into FontManager</p>

<pre>    $font4 = $pdf-&gt;get_font('face'=&gt;'Times-Book', 'italic'=&gt;0, 'bold'=&gt;0);
</pre>
<p>Notes and Limitations</p>
<ul> <li>You <b>cannot</b> use UTF-8 or other multibyte encodings with PS fonts, <i>only</i> single byte encodings (256 characters maximum). A PDF Reader (or Writer!) simply does not know what to do with a multibyte character, and likely will render it as a sequence of single characters (producing gibberish). Although most single-byte encodings, at least for European languages, are supported, it is possible that you might encounter an encoding that includes a character <i>not</i> found in a given font file, or vice-versa (the font includes characters that the encoding does not give you access to).</li> <li>Do not confuse Unicode character points (such as given with an HTML entity) with single byte values or multibyte characters. The only way to access a character defined for a given encoding is with a <i>single</i> byte value in the range 0 to 255. For example, if you can't directly type a &quot;Euro&quot; symbol, it is &quot;\x80&quot; in many encodings -- you would use that instead of the Unicode &quot;\x{20AC}&quot; code point or &quot;x\{E282AC}&quot; UTF-8 byte string. It's a matter of giving a single byte value that the PDF Reader can look up in its font definition to get the desired glyph. If the &quot;Euro&quot; symbol is not found in the encoding you're using, well, you're out of luck.</li> <li>Be aware of what a given platform (operating system) and editor is using for its code page when it creates a file with your text to be turned into a PDF! If you typed a &quot;Euro&quot; but it's, say, a UTF-8 byte string in the file, you probably won't get a &quot;Euro&quot; in your PDF.</li>
</ul>
<p>See &quot;font automap&quot; in PDF::Builder::Resource::Font method for information on accessing more than 256 glyphs in a font, using <b>planes</b>, <i>although there is</i> <i>no guarantee that future changes to font files will permit consistent results</i>.</p>
<p>Should you use TTF instead?</p>
<p>If you need to reliably access certain characters not found in common encodings, please consider using TrueType (TTF) or OpenType (OTF) fonts via the ttfont() method. Note that you will be responsible for specifying the exact path and full file name of the TTF file, and making sure the font file is available on the PDF Writer, and possibly on the Reader (if not embedded).</p>
<p>This would enable you to use UTF-8 text, with extended glyph usability, as well as permitting the font itself to be embedded in the PDF, ensuring that you get <i>exactly</i> the glyphs you want, without any substitutions or failures due to lack of the desired files on the Reader. Kerning and ligature support (via HarfBuzz::Shaper) may be more available for TTF fonts. There are tools, such as <i>FontForge</i>, which can do a fairly good (though, not perfect) job of converting a Type1 font library to OTF.</p>
<p>See also PDF::Builder::Resource::Font::Postscript.</p>
<p><i>TrueType Fonts</i></p>
<p>TrueType (TTF) fonts and their close cousins, OpenType (OTF) fonts, are widely used. These are often included with many operating systems, although they are not &quot;built-in&quot; to PDF, and both the PDF Writer and any PDF Reader (if the font is <b>not</b> embedded) would need to provide the desired font files.</p>
<p>TTF and OTF fonts are <i>not</i> shipped with PDF::Builder, but are expected to be found on the machine with the PDF Writer (and if needed, the Reader). Most PDF readers do <i>not</i> install TTF/OTF fonts, and it is up to the user of the PDF reader to install the needed fonts (if they were not embedded). Note that the default behavior <i>is</i> to embed the font subset (glyphs actually used) into the PDF file, so that there is no chance of not having the correct font available on the reader.</p>
<p>TTF and OTF fonts are <b>not</b> limited to single byte encodings, but can use multibyte encodings such as UTF-8. The default encoding for these fonts is WinAnsiEncoding (roughly the CP-1252/Windows-1252 superset of ISO-8859-1/Latin-1). See the &quot;encode&quot; option below to change this encoding.</p>
<p>Examples</p>

<pre>    $font1 = $pdf-&gt;ttfont('Times.ttf');
    $font2 = $pdf-&gt;ttfont('Georgia.otf');
</pre>
<p>TTF/OTF fonts can also be requested via the font() method</p>

<pre>    $font3 = $pdf-&gt;font('/fonts/Sanskrit.ttf');
</pre>
<p>as well as being capable of being loaded into FontManager</p>

<pre>    $font4 = $pdf-&gt;get_font('face'=&gt;'BrushScript', 'italic'=&gt;0, 'bold'=&gt;0);
</pre>
<p>Notes and Limitations</p>
<ul> <li><b>CAUTION:</b> There is a &quot;gotcha&quot; with TrueType fonts that you need to be aware of when using them. PDF::Builder outputs to the text stream a list of <i>glyph</i> <i>IDs</i> as four-digit hex codes, rather than the list of character byte codes used by other font types. The intent is to allow more than the standard Unicode points (alternate glyphs for ligatures and other uses). Don't count on it as encryption to hide your content (the PDF Reader will just display it anyway!), even though it <i>does</i> make it hard to find specific text in a PDF using a text editor.</li> <li>The <b>Tw</b> operator, if used (&quot;$text-&gt;wordspace(n)&quot;) to adjust inter-word spacing, <b>will be ignored</b> by most, if not all, PDF Readers (including Adobe products). This is because this operator is looking for actual ASCII spaces (x20 bytes) in the stream, to apply the width change to. Note that only ASCII spaces are affected (not other spaces), and not at all for TrueType and OpenType fonts (because they have 4-digit glyph IDs, not x20 bytes)! PDF::Builder has been updated to attempt to respect the <b>Tw</b> operator when using TTF/OTF fonts. If the &quot;Tw&quot; amount is non-zero, it will split up sentences on ASCII spaces (x20) and individually place words on the page. This necessarily bloats the PDF file size, but is the only way to adjust word spacing via the wordspace() method. Note that again, <i>only</i> ASCII spaces (x20) are affected (to match the behavior of the <b>Tw</b> operator for other font types), and other spaces (xA0 required/non-breaking space, thin space, etc.) are not handled.</li> <li><b>Warning:</b> BaseEncoding is <i>not</i> set by default for TrueType fonts, so <b>text in the PDF isn't searchable</b> (by the PDF reader) unless a ToUnicode CMap is included. A ToUnicode CMap <i>is</i> included by default (unicodemap set to 1) by PDF::Builder, but allows it to be disabled (for performance and file size reasons) by setting unicodemap to 0. This will produce non-searchable text, which, besides being annoying to users, may prevent screen readers and other aids to disabled users from working correctly!</li> <li>Do not confuse Unicode character points (such as given with an HTML entity) with single byte values or multibyte characters. The only way to access a character defined for a given encoding is with a <i>single</i> code value in the allowable range. For example, if you can't directly type a &quot;Euro&quot; symbol, it is &quot;\x80&quot; in many encodings -- you would use that for a single-byte encoding, or for UTF-8, the Unicode &quot;\x{20AC}&quot; code point. You would never give the UTF-8 byte string &quot;x\{E282AC}&quot;. It needs to be understandable in the context of the current encoding, so that the 4-digit glyph code can be output.</li> <li>Be aware of what a given platform (operating system) and editor is using for its code page when it creates a file with your text to be turned into a PDF! If you typed a &quot;Euro&quot; but it's, say, a UTF-8 byte string in the file, and you are using a single-byte encoding, you probably won't get a &quot;Euro&quot; in your PDF.</li>
</ul>
<p>Where is the font I just added?</p>
<p>Well, sometimes you get lucky and can specify the exact directory that the &quot;.ttf&quot; or &quot;.otf&quot; file will reside in, making it easy to specify the path to the font file (for uses such as ttfont(), font(), or Font Manager calls). Other times, the operating system will play hide and seek with you, leaving you to expend much time and energy to track down where the file is. Linux distributions tend to have their own favorite hiding places for font files, but at least they tend to be consistent! On the other hand, Windows often decides that it knows better than you, and will put files in an unexpected place, and under an unexpected name!</p>
<p>To find out where your TTF or OTF file ended up, if you don't see an obvious entry in /Windows/Fonts (even if you drag and dropped the font file there), you need to look in /Users/XXXX/AppData/Local/Microsoft/Windows/Fonts, depending on what user name you were signed on as when you installed the font. Even then, you may not be done, as the name may have been changed to something unrecognizable. You may need to look at Windows' mapping of font name to filename.</p>
<p>In the command shell (command line), or whatever equivalent you like to use, enter &quot;regedit&quot; to bring up the registry editor. For the top level, choose (click on) either &quot;HKEY_LOCAL_MACHINE&quot; (for global font settings, in /Windows/Fonts) or &quot;HKEY_CURRENT_USER&quot; (for fonts installed by whoever is currently signed on, in /Users/XXXX/AppData...). From there, both have the same path: &quot;SOFTWARE &gt; Microsoft &gt; Windows NT &gt; CurrentVersion &gt; Fonts&quot;. This should bring up a listing of all the installed fonts (full name, e.g. &quot;Papyrus Regular&quot;) and their actual filename (&quot;PAPYRUS.TTF&quot;). For instance, I just installed (drag and drop into /Windows/Fonts) a blackletter &quot;Gothic&quot; font named <i>English Towne Medium</i>. It ended up in my /Users/XXXX... directory as &quot;EnglishTowne.ttf&quot;.</p>
<p>You don't need to change anything in the registry, just look. You <i>do</i> have the capability to change things, including hiding/showing the font, if you care to get into those things.</p>
<p>See also PDF::Builder::Resource::CIDFont::TrueType</p>
<p><i>CJK Fonts</i></p>
<p><b>Examples:</b></p>

<pre>    $font = $pdf-&gt;cjkfont('korean');
    $font = $pdf-&gt;cjkfont('traditional');
</pre>
<p><b>Warning:</b> Unlike ttfont(), the font file is <i>not</i> embedded in the output PDF file. This is evidently behavior left over from the early days of CJK fonts, where the &quot;Cmap&quot; and &quot;Data&quot; were always external files, rather than internal tables. If you need a CJK-using PDF file to embed the font, for portability, you can create a PDF using &quot;cjkfont&quot;, and then use an external utility (e.g., &quot;pdfcairo&quot;) to embed the font in the PDF. It may also be possible to use ttfont() instead, to produce the PDF, provided you can deduce the correct font file name from examining the PDF file (e.g., on my Windows system, the &quot;Ming&quot; font would be &quot;$font = $pdf-&gt;ttfont(&quot;C:/Program Files/Adobe/Acrobat DC/Resource/CIDFont/AdobeMingStd-Light.otf&quot;)&quot;. Of course, the font file used would have to be &quot;.ttf&quot; or &quot;.otf&quot;. It may act a little differently than &quot;cjkfont&quot; (due a a different Cmap), but you <i>should</i> be able to embed the font file into the PDF.</p>
<p>See also PDF::Builder::Resource::CIDFont::CJKFont</p>
<p>Due to the lack of ongoing support for CJK fonts, and the apparent &quot;arrested development&quot; of PDF support for them at an early stage of life, we <i>strongly</i> recommend that you attempt to directly use TTF or OTF fonts for Far-Eastern (CJK) text support (via ttfont()) before resorting to cjkfont() usage! Also, CJK fonts appear to be unusable as input for synthetic fonts, and normally aren't embedded in the PDF file (requiring the font file to be installed on the Reader).</p>
<p><i>Synthetic Fonts</i></p>
<p><b>Warning:</b> BaseEncoding is <i>not</i> set by default for these fonts, so text in the PDF isn't searchable (by the PDF reader) unless a ToUnicode CMap is included. A ToUnicode CMap <i>is</i> included by default (unicodemap set to 1) by PDF::Builder, but allows it to be disabled (for performance and file size reasons) by setting unicodemap to 0. This will produce non-searchable text, which, besides being annoying to users, may prevent screen readers and other aids to disabled users from working correctly!</p>
<p><b>Examples:</b></p>

<pre>    $cf  = $pdf-&gt;corefont('Times-Roman', encode =&gt; 'latin1');
    $sf  = $pdf-&gt;synfont($cf, condense =&gt; 0.85);   # compressed 85%
    $sfb = $pdf-&gt;synfont($cf, bold =&gt; 1);          # embolden by 10em
    $sfi = $pdf-&gt;synfont($cf, oblique =&gt; -12);     # italic at -12 degrees
</pre>
<p>Note that <i>CJK</i> fonts (created with the &quot;cjkfont&quot; method) do <b>not</b> work properly with &quot;synfont&quot;. This is due to a different internal structure of the <i>CJK</i> fonts, as compared to <i>corefont</i>, <i>ttfont</i>, and <i>psfont</i> base fonts. If you require a synthesized (modified) CJK font, you might try finding the TTF or OTF original, use &quot;ttfont&quot; to create the base font, and running &quot;synfont&quot; against that, in the manner described for embedding &quot;CJK Fonts&quot;.</p>
<p>See also PDF::Builder::Resource::Font::SynFont</p> <h3>IMAGE METHODS</h3>
<p>This is additional information on enhanced libraries available for TIFF and PNG images. See specific information listings for GD, GIF, JPEG, and PNM image formats. In addition, see &quot;examples/Content.pl&quot; for an example of placing an image on a page, as well as using in a &quot;Form&quot;.</p>
<p><i>Why is my image flipped or rotated?</i></p>
<p>Something not uncommonly seen when using JPEG photos in a PDF is that the images will be rotated and/or mirrored (flipped). This may happen when using TIFF images too. What happens is that the camera stores an image just as it comes off the CCD sensor, regardless of the camera orientation, and does not rotate it to the correct orientation! It <i>does</i> store a separate &quot;orientation&quot; flag to suggest how the image might be corrected, but not all image processing obeys this flag (PDF::Builder does <b>not</b>.). For example, if you take a &quot;portrait&quot; (tall) photo of a tree (with the phone held vertically), and then use it in a PDF, the tree may appear to have been cut down! (appears in landscape mode)</p>
<p>I have found some code that should allow the &quot;image_jpeg&quot; or &quot;image&quot; routine to auto-rotate to (supposedly) the correct orientation, by looking for the Exif metadata &quot;Orientation&quot; tag in the file. However, three problems arise:</p>
<dl> 
<dt>1.</dt> 
<dd>If a photo has been edited, and rotated or flipped in the process, there is no guarantee that the Orientation tag has been corrected.</dd> 
<dt>2.</dt> 
<dd>More than one Orientation tag may exist (e.g., in the binary APP1/Exif header, <i>and</i> in XML data), and they may not agree with each other -- which should be used?</dd> 
<dt>3.</dt> 
<dd>The code would need to uncompress the raster data, swap and/or transpose rows and/or columns, and recompress the raster data for inclusion into the PDF. This is costly and error-prone. In any case, the user would need to be able to override any auto-rotate function.</dd>
</dl>
<p>For the time being, PDF::Builder will simply leave it up to the user of the library to take care of rotating and/or flipping an image which displays incorrectly. It is possible that we will consider adding some sort of query or warning that the image appears to <i>not</i> be &quot;normally&quot; oriented (Orientation value 1 or &quot;Top-left&quot;), according to the Orientation flag. You can consider either (re-)saving the photo in an editor such as PhotoShop or GIMP, or using PDF::Builder code similar to the following (for images rotated 180 degrees):</p>

<pre>    $pW = 612; $pH = 792;  # page dimensions (US Letter)
    my $img = $pdf-&gt;image_jpeg(&quot;AliceLake.jpeg&quot;);
    # raw size WxH 4032x3024, scaled down to 504x378
    $sW = 4032/8; $sH = 3024/8;
    # intent is to center on US Letter sized page (LL at 54,207)
    # Orientation flag on this image is 3 (rotated 180 degrees). 
    # if naively displayed (just $gfx-&gt;image call), it will be upside down
    $gfx-&gt;save();
    
    ## method 0: simple display, is rotated 180 degrees!
    #$gfx-&gt;image($img, ($pW-$sW)/2,($pH-$sH)/2, $sW,$sH);
    ## method 1: translate, then rotate
    #$gfx-&gt;translate($pW,$pH);             # to new origin (media UR corner)
    #$gfx-&gt;rotate(180);                    # rotate around new origin
    #$gfx-&gt;image($img, ($pW-$sW)/2,($pH-$sH)/2, $sW,$sH); 
                                           # image's UR corner, not LL
    # method 2: rotate, then translate
    $gfx-&gt;rotate(180);                     # rotate around current origin
    $gfx-&gt;translate(-$sW,-$sH);            # translate in rotated coordinates
    $gfx-&gt;image($img, -($pW-$sW)/2,-($pH-$sH)/2, $sW,$sH); 
                                           # image's UR corner, not LL
    ## method 3: flip (mirror) twice
    #$scale = 1;  # not rescaling here
    #$size_page = $pH/$scale;
    #$invScale = 1.0/$scale;
    #$gfx-&gt;add(&quot;-$invScale 0 0 -$invScale 0 $size_page cm&quot;);
    #$gfx-&gt;image($img, -($pW-$sW)/2-$sW,($pH-$sH)/2, $sW,$sH);
    $gfx-&gt;restore();
</pre>
<p>If your image is also mirrored (flipped about an axis), simple rotation will not suffice. You could do something with a reversal of the coordinate system, as in &quot;method 3&quot; above (see &quot;Advanced Methods&quot; in PDF::Builder::Content). To mirror only left/right, the second $invScale would be positive; to mirror only top/bottom, the first would be positive. If all else fails, you could save a mirrored copy in a photo editor. 90 or 270 degree rotations will require a &quot;rotate&quot; call, possibly with &quot;cm&quot; usage to reverse mirroring. Incidentally, do not confuse this issue with the coordinate flipping performed by some Chrome browsers when printing a page to PDF.</p>
<p>Note that TIFF images may have the same rotation/mirroring problems as JPEG, which is not surprising, as the Exif format was lifted from TIFF for use in JPEG. The cure will be similar to JPEG's.</p>
<p><i>TIFF Images</i></p>
<p>Note that the Graphics::TIFF support library does <b>not</b> currently permit a filehandle for $file.</p>
<p>PDF::Builder will use the Graphics::TIFF support library for TIFF functions, if it is available, unless explicitly told not to. Your code can test whether Graphics::TIFF is available by examining &quot;$tiff-&gt;usesLib()&quot; or &quot;$pdf-&gt;LA_GT()&quot;.</p>
<p>Note that the first query is only available once the $tiff object has been created. This may or may not be too late for your purposes.</p>
<dl> 
<dt>= -1</dt> 
<dd>Graphics::TIFF <i>is</i> installed, but your code has specified &quot;nouseGT&quot;, to <i>not</i> use it. The old, pure Perl, code (buggy!) will be used instead, as if Graphics::TIFF was not installed.</dd> 
<dt>= 0</dt> 
<dd>Graphics::TIFF is <i>not</i> installed. Not all systems are able to successfully install this package, as it requires libtiff.a.</dd> 
<dt>= 1</dt> 
<dd>Graphics::TIFF is installed and is being used.</dd>
</dl>
<p>Options:</p>
<dl> 
<dt>nouseGT =&gt; 1</dt> 
<dd>Do <b>not</b> use the Graphics::TIFF library, even if it's available. Normally you <i>would</i> want to use this library, but there may be cases where you don't, such as when you want to use a file <i>handle</i> instead of a <i>name</i>.</dd> 
<dt>silent =&gt; 1</dt> 
<dd>Do not give the message that Graphics::TIFF is not <b>installed</b>. This message will be given only once, but you may want to suppress it, such as during t-tests.</dd>
</dl>
<p><i>PNG Images</i></p>
<p>PDF::Builder will use the Image::PNG::Libpng support library for PNG functions, if it is available, unless explicitly told not to. Your code can test whether Image::PNG::Libpng is available by examining &quot;$png-&gt;usesLib()&quot; or &quot;$pdf-&gt;LA_IPL()&quot;.</p>
<p>Note that the first query is only available once the $png object has been created. This may or may not be too late for your purposes.</p>
<dl> 
<dt>= -1</dt> 
<dd>Image::PNG::Libpng <i>is</i> installed, but your code has specified &quot;nouseIPL&quot;, to <i>not</i> use it. The old, pure Perl, code (slower and less capable) will be used instead, as if Image::PNG::Libpng was not installed.</dd> 
<dt>= 0</dt> 
<dd>Image::PNG::Libpng is <i>not</i> installed. Not all systems are able to successfully install this package, as it requires libpng.a.</dd> 
<dt>= 1</dt> 
<dd>Image::PNG::Libpng is installed and is being used.</dd>
</dl>
<p>Options:</p>
<dl> 
<dt>nouseIPL =&gt; 1</dt> 
<dd>Do <b>not</b> use the Image::PNG::Libpng library, even if it's available. Normally you <i>would</i> want to use this library, when available, but there may be cases where you don't.</dd> 
<dt>silent =&gt; 1</dt> 
<dd>Do not give the message that Image::PNG::Libpng is not <b>installed</b>. This message will be given only once, but you may want to suppress it, such as during t-tests.</dd> 
<dt>notrans =&gt; 1</dt> 
<dd>No transparency -- ignore tRNS chunk if provided, ignore Alpha channel if provided.</dd>
</dl> <h3>USING SHAPER (HarfBuzz::Shaper library)</h3>
<pre>    # if HarfBuzz::Shaper is not installed, either bail out, or try to
    # use regular TTF calls instead
    my $rc;
    $rc = eval {
        require HarfBuzz::Shaper;
        1;
    };
    if (!defined $rc) { $rc = 0; }
    if ($rc == 0) {
        # bail out in some manner
    } else {
        # can use Shaper
    }
    my $fontfile = '/WINDOWS/Fonts/times.ttf'; # used by both Shaper and textHS
    my $fontsize = 15;                         # used by both Shaper and textHS
    my $font = $pdf-&gt;ttfont($fontfile);
    $text-&gt;font($font, $fontsize);
    
    my $hb = HarfBuzz::Shaper-&gt;new(); # only need to set up once
    my %settings; # for textHS(), not Shaper
    $settings{'dump'} = 1; # see the diagnostics
    $settings{'script'} = 'Latn';
    $settings('dir'} = 'L';  # LTR
    $settings{'features'} = ();  # required
    # -- set language (override automatic setting)
    #$settings{'language'} = 'en';
    #$hb-&gt;set_language( 'en_US' );
    # -- turn OFF ligatures
    #push @{ $settings{'features'} }, 'liga';
    #$hb-&gt;add_features( 'liga' );
    # -- turn OFF kerning
    #push @{ $settings{'features'} }, 'kern'; 
    #$hb-&gt;add_features( 'kern' );
    $hb-&gt;set_font($fontfile);
    $hb-&gt;set_size($fontsize);
    $hb-&gt;set_text(&quot;Let's eat waffles in the field for brunch.&quot;);
      # expect ffl and fi ligatures, and perhaps some kerning
    my $info = $hb-&gt;shaper();
    $text-&gt;textHS($info, \%settings); # strikethru, underline allowed
</pre>
<p>The package HarfBuzz::Shaper may be optionally installed in order to use the text-shaping capabilities of the HarfBuzz library. These include kerning and ligatures in Western scripts (such as the Latin alphabet). More complex scripts can be handled, such as Arabic family and Indic scripts, where multiple forms of a character may be automatically selected, characters may be reordered, and other modifications made. The examples/HarfBuzz.pl script gives some examples of what may be done.</p>
<p>Keep in mind that HarfBuzz works only with TrueType (.ttf) and OpenType (.otf) font files. It will not work with PostScript (Type1), core, bitmapped, or CJK fonts. Not all .ttf fonts have the instructions necessary to guide HarfBuzz, but most proper .otf fonts do. In other words, there are no guarantees that a particular font file will work with Shaper!</p>
<p>The basic idea is to break up text into &quot;chunks&quot; which are of the same script (alphabet), language, direction, font face, font size, and variant (italic, bold, etc.). These could range from a single character to paragraph-length strings of text. These are fed to HarfBuzz::Shaper, along with flags, the font file to be used, and other supporting information, to create an array of output glyphs. Each element is a hash describing the glyph to be output, including its name (if available), its glyph ID (number) in the selected font, its x and y displacement (usually 0), and its &quot;advance&quot; x and y values, all in points. For horizontal languages (LTR and RTL), the y advance is normally 0 and the x advance is the font's character width, less any kerning amount.</p>
<p>Shaper will attempt to figure out the script used and the text direction, based on the Unicode range; and a reasonable guess at the language used. The language can be overridden, but currently the script and text direction cannot be overridden.</p>
<p><b>An important note:</b> the number of glyphs (array elements) may not be equal to the number of Unicode points (characters) given in the chunk's text string! Sometimes a character will be decomposed into several pieces (multiple glyphs); sometimes multiple characters may be combined into a single ligature glyph; and characters may be reordered (especially in Indic and Southeast Asian languages). As well, for Right-to-Left (bidirectional) scripts such as Hebrew and Arabic families, the text is output in Left-to-Right order (reversed from the input).</p>
<p>With due care, a Shaper array can be manipulated in code. The elements are more or less independent of each other, so elements can be modified, rearranged, inserted, or deleted. You might adjust the position of a glyph with 'dx' and 'dy' hash elements. The 'ax' value should be left alone, so that the wrong kerning isn't calculated, but you might need to adjust the &quot;advance x&quot; value by means of one of the following:</p>
<dl> 
<dt><b>axs</b></dt> 
<dd>is a value to be <i>substituted</i> for 'ax' (points)</dd> 
<dt><b>axsp</b></dt> 
<dd>is a <i>substituted</i> value (<i>percentage</i>) of the original 'ax'</dd> 
<dt><b>axr</b></dt> 
<dd><i>reduces</i> 'ax' by the value (points). If negative, increase 'ax'</dd> 
<dt><b>axrp</b></dt> 
<dd><i>reduces</i> 'ax' by the given <i>percentage</i>. Again, negative increases 'ax'</dd>
</dl>
<p><b>Caution:</b> a given character's glyph ID is <i>not</i> necessarily going to be the same between any two fonts! For example, an ASCII space (U+0020) might be &quot;&lt;0001&gt;&quot; in one font, and &quot;&lt;0003&gt;&quot; in another font (even one closely related!). A U+00A0 required blank (non-breaking space) may be output as a regular ASCII space U+0020. Take care if you need to find a particular glyph in the array, especially if the number of elements don't match. Consider making a text string of &quot;marker&quot; characters (space, nbsp, hyphen, soft hyphen, etc.) and processing it through HarfBuzz::Shaper to get the corresponding glyph numbers. You may have to count spaces, say, to see where you could break a glyph array to fit a line.</p>
<p>The advancewidthHS() method uses the same inputs as does textHS(). Like advancewidth(), it returns the chunk length in points. Unlike advancewidth(), you cannot override the glyph array's font, font size, etc.</p>
<p>Once you have your (possibly modified) array of glyphs, you feed it to the textHS() method to render it to the page. Remember that this method handles only a single line of text; it does not do line splitting or fitting -- that <i>you</i> currently need to do manually. For Western scripts (e.g., Latin), that might not be too difficult, but for other scripts that involve extensive modification of the raw characters, it may be quite difficult to split <i>words</i>, but you still may be able to split at inter-word spaces.</p>
<p>A useful, but not exhaustive, set of functions are allowed by textHS() use. Support includes direction setting (top-to-bottom and bottom-to-top directions, e.g., for Far Eastern languages in traditional orientation), and explicit script names and language (depending on what support HarfBuzz itself gives). <b>Not yet</b> supported are features such as discretionary ligatures and manual selection of glyphs (e.g., swashes and alternate forms).</p>
<p>Currently, textHS() can only handle a single text string. We are looking at how fitting to a line length (splitting up an array) could be done, as well as how words might be split on hard and soft hyphens. At some point, full paragraph and page shaping could be possible.</p>
