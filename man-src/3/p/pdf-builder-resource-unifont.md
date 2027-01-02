---
title: "PDF::Builder::Resource::UniFont(3)"
name: "pdf-builder-resource-unifont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-unifont/"
description: "PDF::Builder::Resource::UniFont – Unicode Font Support"
---

<p>PDF::Builder::Resource::UniFont – Unicode Font Support</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $font = PDF::Builder::Resource::UniFont-&gt;new($pdf, @fontspecs, %opts)
</pre>

<p>Returns a uni-font object.</p><p><b>FONTSPECS:</b> fonts can be registered using the following hash-ref:</p>

<pre>    {
        font   =&gt; $fontobj,     # the font to be registered
        blocks =&gt; $blockspec,   # the unicode blocks the font is being registered for
        codes  =&gt; $codespec,    # the unicode codepoints, -&quot;-
    }
</pre>
<p><b>BLOCKSPECS:</b></p>

<pre>    [
         $block1, $block3,    # register font for block 1 + 3
        [$blockA, $blockZ],   # register font for blocks A .. Z
    ]
</pre>
<p><b>CODESPECS:</b></p>

<pre>    [
         $cp1, $cp3,          # register font for codepoint 1 + 3
        [$cpA, $cpZ],         # register font for codepoints A .. Z
    ]
</pre>
<p><b>NOTE:</b> if you want to register a font for the entire unicode space (ie. U+0000 .. U+FFFF), then simply specify a font-object without the hash-ref.</p> <p><i>Valid options (%opts)</i></p>
<dl> 
<dt>encode</dt> 
<dd>Changes the encoding of the font from its default. See &quot;perldoc Encode&quot; for a list of valid tags.</dd>
</dl> <h3>isvirtual</h3>
<pre>    $flag = $font-&gt;isvirtual()
</pre>

<p>(No Information)</p> <h3>fontlist</h3>
<pre>    $font-&gt;fontlist()
</pre>

<p>(No Information)</p> <h3>width</h3>
<pre>    $w = $font-&gt;width($string)
</pre>

<p>(No Information)</p> <h3>text</h3>
<pre>    $font-&gt;text($string, $size, $indent)
</pre>

<p>(No Information)</p>
