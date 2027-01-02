---
title: "PDF::Builder::Resource::Font::BdFont(3)"
name: "pdf-builder-resource-font-bdfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-font-bdfont/"
description: "PDF::Builder::Resource::Font::BdFont – Module for using bitmapped Fonts"
---

<p>PDF::Builder::Resource::Font::BdFont – Module for using bitmapped Fonts</p>
<p>Inherits from PDF::Builder::Resource::Font</p> <h2>SYNOPSIS</h2>
<pre><code>    #
    use PDF::Builder;
    #
    $pdf = PDF::Builder-&gt;new();
    $sft = $pdf-&gt;bdfont($file);
    #</code></pre><p>This creates a bitmapped font from a .bdf (bitmap distribution font) file. The default is to use square elements, and the style can be changed to use filled dots (looking more like a dot-matrix printer). The font will be embedded in the PDF file.</p><p>Bitmapped fonts are quite rough, low resolution, and difficult to read, so unless you're a sadist who wants to force readers back to the good old days of dot-matrix printers and bitmapped X terminals, try to limit the use of such a font to decorative or novelty effects, such as chapter titles and major headings. Have mercy on your readers and use a real font (TrueType, etc.) for body text!</p><h2>METHODS</h2> <h3>new</h3>
<pre>    $font = PDF::Builder::Resource::Font::BdFont-&gt;new($pdf, $font, %opts)
</pre>

<p>Returns a BmpFont object.</p>
<p>Valid options (%opts) are:</p>
<dl> 
<dt><i>style</i></dt> 
<dd>A value of '<b>block</b>' (the default) assembles a character from contiguous square blocks. A value of '<b>dot</b>' assembles a character from overlapping filled circles, in the style of a dot matrix printer.</dd>
</dl> <h2>AUTHOR</h2>
<p>Alfred Reibenschuh, extensively rewritten by Phil Perry</p>
