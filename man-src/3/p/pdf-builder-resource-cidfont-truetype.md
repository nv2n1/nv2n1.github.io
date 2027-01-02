---
title: "PDF::Builder::Resource::CIDFont::TrueType(3)"
name: "pdf-builder-resource-cidfont-truetype"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-cidfont-truetype/"
description: "PDF::Builder::Resource::CIDFont::TrueType – TrueType (ttfont) font support"
---

<p>PDF::Builder::Resource::CIDFont::TrueType – TrueType (ttfont) font support</p>
<p>Inherits from PDF::Builder::Resource::CIDFont</p>
<p>Generally also usable for OTF (Open Type) fonts</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $font = PDF::Builder::Resource::CIDFont::TrueType-&gt;new($pdf, $file, %opts)
</pre>

<p>Returns a font object for TrueType and OpenType fonts (from ttfont() call).</p>
<p>Valid Options (%opts) are:</p>
<dl> 
<dt>encode</dt> 
<dd>Changes the encoding of the font from its default (WinAnsiEncoding). <p>Note that for a single byte encoding (e.g., 'latin1'), you are limited to 256 characters defined for that encoding. 'automap' does not work with TrueType. If you want more characters than that, use 'utf8' encoding with a UTF-8 encoded text string.</p> </dd> 
<dt>isocmap</dt> 
<dd>Use the ISO Unicode Map instead of the default MS Unicode Map.</dd> 
<dt>unicodemap</dt> 
<dd>If 1 (default), output ToUnicode CMap to permit text searches and screen readers. Set to 0 to save space by <i>not</i> including the ToUnicode CMap, but text searching and screen reading will not be possible.</dd> 
<dt>dokern</dt> 
<dd>Enables kerning if data is available. <p>&quot;kerning&quot; is still accepted as an (older) <b>alternative</b> to &quot;dokern&quot;.</p> </dd> 
<dt>embed</dt> 
<dd>If set (non-zero), which is the default, the font (entire or subsetted) will be embedded in the PDF file. See the comments in &quot;noembed&quot; about the possible hazards of <i>not</i> embedding the font, and limitations on embedding. <p>&quot;true&quot; (non-zero) and &quot;false&quot; (zero) are the values of &quot;embed&quot;. It is possible that in the future, some non-zero values may get special meaning (such as permission flags), so it is best to use only 0 and 1 for a value.</p> </dd> 
<dt>noembed</dt> 
<dd><b>noembed</b> is <i>ignored</i> if <b>embed</b> <i>is</i> given. &quot;noembed&quot; is deprecated, while &quot;embed&quot; (default true) is preferred. <p>Disables embedding of the font file. <b>Note that this is potentially hazardous,</b> <b>as the glyphs provided on the PDF reader machine may not match what was used on</b> <b>the PDF writer machine (the one running PDF::Builder)!</b> If you know <i>for sure</i> that all PDF readers will be using the same TTF or OTF file you're using with PDF::Builder; not embedding the font may be acceptable, in return for a smaller PDF file size. Note that the Reader needs to know where to find the font file -- it can't be in any random place, but typically needs to be listed in a path that the Reader follows. Otherwise, it will be unable to render the text!</p> <p>Some additional comments on embedding font file(s) into the PDF: besides substantially increasing the size of the PDF (even if the font is subsetted, by default), PDF::Builder does not check the font file for any flags indicating font licensing issues and limitations on use. A font foundry may not permit embedding at all, may permit a subset of the font to be embedded, may permit a full font to be embedded, and may specify what can be done with an embedded font (e.g., may or may not be extracted for further use beyond displaying this one PDF). When you choose to use (and embed) a font, you should be aware of any such licensing issues.</p> </dd> 
<dt>nosubset</dt> 
<dd>Disables subsetting of a TTF/OTF font, when embedded. By default, only the glyphs used by a document are included in the file, and <i>not</i> the entire font. This can result in a tremendous savings in PDF file size. If you intend to allow the PDF to be edited by users, not having the entire font glyph set available may cause problems, so be aware of that (and consider using &quot;nosubset =&gt; 1&quot;. Setting this flag to any value results in the entire font glyph set being embedded in the file. It might be a good idea to use only the value <b>1</b>, in case other values are assigned roles in the future.</dd> 
<dt>debug</dt> 
<dd>If set to 1 (default is 0), diagnostic information is output about the CMap processing.</dd> 
<dt>usecmf</dt> 
<dd>If set to 1 (default is 0), the first priority is to make use of one of the four &quot;.cmap&quot; files for CJK fonts. This is the <i>old</i> way of processing TTF files. If, after all is said and done, a working <i>internal</i> CMap hasn't been found (for usecmf=&gt;0), ttfont() will fall back to using a &quot;.cmap&quot; file if possible.</dd> 
<dt>cmaps</dt> 
<dd>This flag may be set to a string listing the Platform/Encoding pairs to look for of any internal CMaps in the font file, in the desired order (highest priority first). If one list (comma and/or space-separated pairs) is given, it is used for both Windows and non-Windows platforms (on which PDF::Builder is running, <i>not</i> the PDF reader's). Two lists, separated by a semicolon ; may be given, with the first being used for a Windows platform and the second for non-Windows. The default list is &quot;0/6 3/10 0/4 3/1 0/3; 0/6 0/4 3/10 0/3 3/1&quot;. Finally, instead of a P/E list, a string &quot;find_ms&quot; may be given to tell it to simply call the Font::TTF find_ms() method to find a (preferably Windows) internal CMap. &quot;cmaps&quot; set to 'find_ms' would emulate the <i>old</i> way of looking for CMaps. Symbol fonts (3/0) always use <b>find_ms()</b>, and the new default lookup is (if &quot;.cmap&quot; isn't used, see &quot;usecmf&quot;) to try to get a match with the default list for the appropriate OS. If none can be found, <b>find_ms()</b> is tried, and as last resort use the &quot;.cmap&quot; (if available), even if &quot;usecmf&quot; is not 1.</dd>
</dl> <h3>fontfile</h3>
<pre>    $font-&gt;fontfile()
</pre>

<p>Returns font file object (' ff' element), so its methods may be invoked.</p> <h3>fontobj</h3>
<pre>    $font-&gt;fontobj()
</pre>

<p>Returns font object, so its methods and properties may be used.</p> <h3>wxByCId</h3>
<pre>    $font-&gt;wxByCId($gID)
</pre>

<p>Returns unscaled glyph width, given its glyph ID (CID).</p> <h3>haveKernPairs</h3>
<pre>    $flag = $font-&gt;haveKernPairs()
</pre>

<p>Does the font include kerning data? Invokes fontfile's <b>haveKernPairs()</b>. Not clear what additional optional arguments are.</p> <h3>kernPairCid</h3>
<pre>    $flag = $font-&gt;kernPairCid($gID, $n)
</pre>

<p>Returns kerning information for? Not clear what additional arguments are. Invokes fontfile's <b>kernPairCid()</b> method.</p> <h3>subsetByCId</h3>
<pre>    $font-&gt;subsetByCId($gID)
</pre>

<p>Invokes <b>subsetByCId()</b> method from <b>fontfile()</b> to put the glyph into the embedded font cache in the PDF.</p> <h3>subvec</h3>
<pre>    $font-&gt;subvec($gID)
</pre>

<p>(No Information) invokes fontfile's <b>subvec()</b> method.</p> <h3>glyphNum</h3>
<pre>    $count = $font-&gt;glyphNum()
</pre>

<p>Number of glyphs in the font.</p> <h3>outobjdeep</h3>
<pre>    $font-&gt;outobjdeep()
</pre>

<p>(No Information) output to PDF</p>
