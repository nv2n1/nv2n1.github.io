---
title: "PDF::API2::Resource::Font::BdFont(3)"
name: "pdf-api2-resource-font-bdfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-font-bdfont/"
description: "PDF::API2::Resource::Font::BdFont – Module for using bitmapped Fonts."
---

<p>PDF::API2::Resource::Font::BdFont – Module for using bitmapped Fonts.</p> <h2>SYNOPSIS</h2>
<pre><code>    #
    use PDF::API2;
    #
    $pdf = PDF::API2-&gt;new;
    $sft = $pdf-&gt;bdfont($file);
    #</code></pre><h2>METHODS</h2>
<dl> 
<dt>$font = PDF::API2::Resource::Font::BdFont-&gt;new $pdf, $font, %options</dt> 
<dd>Returns a BmpFont object. <p>Valid %options are:</p> <p><i>-encode</i> ... changes the encoding of the font from its default. See <i>perl's Encode</i> for the supported values.</p> <p><i>-pdfname</i> ... changes the reference-name of the font from its default. The reference-name is normally generated automatically and can be retrieved via $pdfname=$font-&gt;name.</p> </dd>
</dl>
