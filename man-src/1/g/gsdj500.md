---

title: "gsdj500(1)"
name: "gsdj500"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsdj500/"
description: "gslp – Format and print text using ghostscript gsbj – Format and print text for BubbleJet printer using ghostscript gsdj - Format and print text for DeskJet printer using ghostscript gsdj500 - Format and print text for DeskJet 500 BubbleJet using ghostscript gslj - Format and print text for LaserJet printer using ghostscript"
---

<p>gslp – Format and print text using ghostscript <br/> gsbj - Format and print text for BubbleJet printer using ghostscript <br/> gsdj - Format and print text for DeskJet printer using ghostscript <br/> gsdj500 - Format and print text for DeskJet 500 BubbleJet using ghostscript <br/> gslj - Format and print text for LaserJet printer using ghostscript</p> <h2>SYNOPSIS</h2>
<pre><code>gslp -12BclqRr -b&lt;header&gt; -f&lt;font&gt;
    -F&lt;hfont&gt; -L&lt;lines&gt; -p&lt;outfile&gt; -T&lt;n&gt;
    --add-to-space &lt;units&gt;
    --add-to-width &lt;units&gt; --columns &lt;n&gt;
    --detect --first-page &lt;n&gt;
    --kern &lt;file.afm&gt; --last-page &lt;n&gt;
    --(heading|footing)-(left|center|right) &lt;string&gt;
    --margin-(top|bottom|left|right) &lt;inches&gt;
    --no-eject-(file|formfeed) --spacing &lt;n&gt;
    [gs options] [files]
  
  gsbj [options] [files]
  
  gsdj [options] [files]
  
  gsdj500 [options] [files]
  
  gslj [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>This utility provides functionality approximately equivalent to the Unix <b><a href="/docs/linux/man/1-enscript/">enscript</a></b>(1) program. It prints plain text files using a single font. It currently handles tabs and formfeeds, but not backspaces. It will line-wrap when using fixed-pitch fonts. It will also do kerning and width adjustment.</p>
<p>The default device (-sDEVICE=) and resolution (-r) are as follows:</p>
<pre>      gslp      epson      180
      gsbj      bj10e      180
      gsdj      deskjet    300
      gsdj500   djet500    300
      gslj      laserjet   300</pre><p>By default the current date is formatted as the center header.</p><h2>OPTIONS</h2>
<dl> 
<dt>Standard switches implemented:</dt> 
<dd>-12BclqRr -b&lt;header&gt; -f&lt;font&gt; -F&lt;hfont&gt; -L&lt;lines&gt; -p&lt;outfile&gt;</dd> 
<dt>Sun switches implemented:</dt> 
<dd>-T&lt;n&gt;	set tab width</dd> 
<dt>Switches ignored:</dt> 
<dd>-GghKkmow -# -C -d -J -n -P -S -s -t -v</dd> 
<dt>Switches added:</dt> 

</dl> <dl> 
<dt>--add-to-space &lt;units&gt;</dt> 
<dd>add the given number of 1/72&quot; units to the width of each space (may be negative)</dd> 
<dt>--add-to-width &lt;units&gt;</dt> 
<dd>add the given number of 1/72&quot; units to the width of each character (may be negative)</dd> 
<dt>--columns &lt;n&gt;</dt> 
<dd>print in &lt;n&gt; columns</dd> 
<dt>--detect</dt> 
<dd>treat the file as PostScript if it starts with %!</dd> 
<dt>--first-page &lt;n&gt;</dt> 
<dd>start printing at page &lt;n&gt;</dd> 
<dt>--kern &lt;file.afm&gt;</dt> 
<dd>kern using information from the given .AFM file</dd> 
<dt>--last-page &lt;n&gt;</dt> 
<dd>stop printing after page &lt;n&gt;</dd> 
<dt>--(heading|footing)-(left|center|right) &lt;string&gt;</dt> 
<dd>set the heading/footing fields; use -B first to clear</dd> 
<dt>--margin-(top|bottom|left|right) &lt;inches&gt;</dt> 
<dd>set a margin</dd> 
<dt>--no-eject-(file|formfeed)</dt> 
<dd>end-of-file/FF only starts a new column, not a new sheet</dd> 
<dt>--spacing &lt;n&gt;</dt> 
<dd>use double (n=2), triple (n=3), etc. spacing</dd>
</dl> <p>Also, the string %# in a heading or footing is replaced with the page #.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gs/">gs</a></b>(1)</p> <h2>VERSION</h2>
<p>This document was last revised for Ghostscript version 10.04.0.</p> <h2>AUTHOR</h2>
<p>Artifex Software, Inc. are the primary maintainers of Ghostscript. This manpage by George Ferguson.</p>
