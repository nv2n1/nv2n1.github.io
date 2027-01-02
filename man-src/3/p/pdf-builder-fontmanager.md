---
title: "PDF::Builder::FontManager(3)"
name: "pdf-builder-fontmanager"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-fontmanager/"
description: "PDF::Builder::FontManager – Managing the font library for PDF::Builder"
---

<p>PDF::Builder::FontManager – Managing the font library for PDF::Builder</p> <h2>SYNOPSIS</h2>
<p>These routines are called from the PDF::Builder class (see get_font(), add_font() methods).</p><pre><code>    # core fonts come preloaded
    # Add new a new font face and variants
    my $rc = $pdf-&gt;add_font(
        'face' =&gt; $unique_face_name,  # font family, e.g., Times
        'type' =&gt; 'core',             # note that core fonts preloaded
        'style' =&gt; 'serif',           # also sans-serif, script (cursive),
                                      #  and symbol
        'width' =&gt; 'proportional',    # also constant
        'settings' =&gt; { 'encode' =&gt; $encoding },
        # note that these are actual core font names rather than file paths
        'file' =&gt; { 'roman'       =&gt; 'Times-Roman',      
                    'italic'      =&gt; 'Times-Italic',
                    'bold'        =&gt; 'Times-Bold',
                    'bold-italic' =&gt; 'Times-BoldItalic' },
                # for non-core these would be the actual file paths
                # prefixed with font search paths 
    );
    $rc = $pdf-&gt;add_font(
        'face' =&gt; 'DejaVuSans',       # Deja Vu  sans serif family
        'type' =&gt; 'ttf',              # otf uses 'ttf'
        'style' =&gt; 'sans-serif',
        'width' =&gt; 'proportional',
        'settings' =&gt; { 'encode' =&gt; 'utf8' },
        # the defined font paths will be prepended to find the actual path
        'file' =&gt; { 'roman'       =&gt; 'DejaVuSans.ttf',
                    'italic'      =&gt; 'DejaVuSans-Oblique.ttf',
                    'bold'        =&gt; 'DejaVuSans-Bold.ttf',
                    'bold-italic' =&gt; 'DejaVuSans-BoldOblique.ttf' }
    );</code></pre><p>Some of the global data, which can be reset via the font_settings() method:</p><pre><code>    * default-face:  initialized to Times-Roman (core), used if you start
      formatting text without explicitly setting a face, or inheriting one
    * default-serif: initialized to Times-Roman (core), used if you want
      a "generic" serif typeface
    * default-sansserif: initialized to Helvetica (core), used if you want
      a "generic" sans-serif typeface
    * default-constant: initialized to Courier (core), used if you want
      a "generic" constant-width typeface
    * default-script: NOT initialized (no default), used if you want
      a "generic" script (cursive) typeface
    * default-symbol initialized to Symbol (core), used if you want
      a "generic" symbol typeface
    * font-paths: C:/Windows/Fonts for Windows systems for TTF, other types
      are in non-standard paths, and for non-Windows, anything goes</code></pre><p>Usage of get_font() is to specify the face and variants, and then each time, specify italic and bold to be on or off. If the desired file is not yet opened, it will be, and the $font returned. If the font was already created earlier, the saved $font will be returned.</p><pre><code>    my $font = $pdf-&gt;get_font(
         'face' =&gt; 'Times',
         'italic' =&gt; 0,     # desire Roman (upright)
         'bold' =&gt; 0,       # desire medium weight
    );
    # if $font is undef, we have a problem...
    $text-&gt;font($font, $font_size);
    $text-&gt;...  # use this font (medium weight Times-Roman core font)
    $font = $pdf-&gt;get_font('italic' =&gt; 1);
    $text-&gt;...  # switched to italic
    $font = $pdf-&gt;get_font('italic' =&gt; 0);
    $text-&gt;...  # back to Roman (upright) text</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre>    PDF::Builder::FontManager-&gt;new(%opts)
</pre>

<p>This is called from Builder.pm's new(). Currently there are no options selectable. It will set up the font manager system and preload it with the core fonts. Various defaults will be set for the face (core Times-Roman), serif face (core Times-Roman), sans-serif face (core Helvetica), constant width (fixed pitch) face (core Courier), and a symbol font (core Symbol). There is no default for a script (cursive) font unless you set one using the font_settings() method.</p> <h3>font_settings</h3>
<pre>    @list = $pdf-&gt;font_settings()  # Get
    $pdf-&gt;font_settings(%info)  # Set
</pre>

<p>Get or set some information about fonts, particularly the fonts to be used for &quot;generic&quot; purposes.</p><p>&quot;Get&quot; returns a list (array) of the default font face name, the default generic serif face, the default generic sans-serif face, the default generic constant width face, the default generic symbol face, and the default generic script (cursive) face. It is possible for an element to be undefined (e.g., the generic script face is &quot;undef&quot;).</p>
<p>&quot;Set&quot; changes one or more default settings:</p>

<pre>    'font' =&gt; face to use for the default font face (initialized to Times)
    'serif' =&gt; face to use for the generic serif face (initialized to Times)
    'sans-serif' =&gt; face to use for the generic sans serif face 
                    (initialized to Helvetica)
    'constant' =&gt; face to use for the generic constant width face 
                  (initialized to Courier)
    'script' =&gt; face to use for the generic script face (uninitialized)
    'symbol' =&gt; face to use for the generic symbol face 
                (initialized to Symbol)
</pre> <h3>add_font_path</h3>
<pre>    $rc = $pdf-&gt;add_font_path(&quot;a directory path&quot;, %opts)
</pre>

<p>This method adds one search path to the list of paths to search. In the get_font() method, each defined search path will be prepended to the &quot;file&quot; entry (except for core fonts) in turn, until the font file is found. However, if the &quot;file&quot; entry starts with / or ./ or ../, it will be used alone. A &quot;file&quot; entry starting with .../ is a special case, which is turned into ../ before the search path is prepended. This permits you to give a search path that you expect to move up one or more directories.</p><p>The font path search list always includes the current directory (.), and is initialized in &quot;Builder.pm&quot; as @font_path. For the Windows operating system, &quot;/Windows/Fonts&quot; usually contains a number of TTF fonts that come standard with Windows, so it is added by default. Anything else, including all Linux (and other non-Windows operating systems), will have to be added depending on your particular system. Some common places are:</p>
<p>Windows (<b>NOTE:</b> use / and not \\ in Windows paths!). Linux systems may or may not handle spaces in directory names gracefully!</p>

<pre>    /Windows/Fonts
    /WinNT/Fonts
    /Program Files/MikTex 2.9/fonts/type1/urw/bookman (URW Bookman for MikTex)
    /Program Files (x86)/MikTex 2.9/fonts/type1/urw/bookman (older versions)
    /Program Files/Adobe/Acrobat DC/Resource/CIDFont (Adobe Reader fonts)
    GhostScript may have its own directories
</pre>
<p>Note that directory names with spaces (e.g., &quot;/Program Files&quot;) may not play nice with some Linux systems, so they are not included by default.</p>
<p>Linux, etc.</p>

<pre>    /usr/share/fonts (common base)
    /usr/local/share/fonts (common base)
    /usr/share/fonts/dejavu-sans-fonts  (Deja Vu Sans TTF specifically)
    /usr/share/fonts/truetype/ttf-dejavu
    /usr/share/fonts/truetype/dejavu
    /usr/lib/defoma/gs.d/devs/fonts   (GhostScript?)
    /usr/share/fonts/type1/gsfonts    (GhostScript PS)
    /usr/share/X11/fonts/urw-fonts    (URW PS)
</pre>
<p>Third-party application installations, such as Adobe's Acrobat Reader, may be a source of installed fonts, too.</p>
<p>A return code of 0 means the path was successfully added, while 1 means there was a problem encountered (and a message was issued).</p>
<p>No options are currently defined.</p> <h3>add_font</h3>
<pre>    $rc = add_font(%info)
</pre>

<p>Add a new font entry (by face and variants) to the Font Manager's list of known fonts.</p><p>%info items to be defined:</p>
<dl> 
<dt>face =&gt; 'face name'</dt> 
<dd>This should be a unique string to identify just one entry in the Font Manager fonts table. I.e., you should not have two &quot;Times&quot; (one a core font and the other a TTF font). Give them different names (face names are case <i>sensitive</i>, so 'Times' is different from 'times'). The &quot;face&quot; name is used to retrieve the desired font. <p>The default core font face names (<i>Times, Helvetica, Courier, Symbol, ZapfDingbats,</i> <i>Georgia, Verdana, Trebuchet, Wingdings, Webdings</i>), as well as class names <i>current, default, serif, sans-serif, constant, script, symbol, -external-</i> are <b>reserved</b> and should not be used for user-added faces. They <i>may</i> be redefined at your discretion. The MS Windows core extension <i>BankGothic</i> is currently <b>not</b> added to the core fonts automatically. <i>-external-</i> may or may not be defined, and should not be used by user code.</p> <p><b>Note</b> that use of Windows extension &quot;core&quot; fonts (Georgia, Verdana, Trebuchet, Wingdings, and Webdings) expect those fonts to be installed on platforms if they are used, and a (hopefully) close substitution will be attempted if not. These fonts are normally available on Windows platforms, but may not be available on non-Windows platforms. Use (create PDFs specifying them) at your own risk.</p> </dd> 
<dt>type =&gt; 'type string'</dt> 
<dd>This tells which Builder font routine to use to load the font. The allowed entries are:</dd>
</dl> <dl> 
<dt><b>core</b></dt> 
<dd>This is a core font, and is loaded via the CoreFont() routine. Note that the core fonts are automatically preloaded (including additional ones on Windows systems), so you should not need to explicitly load any core fonts (at least, the 14 basic ones). All PDF installation are supposed to include these 14 basic core fonts, but the precise actual file type may vary among installations, and substitutions may be made (so long as the metrics match). Currently, core fonts are limited to single byte encodings. <p>On Windows systems, there are an additional 14 core fonts which are normally loaded. These are Georgia, Verdana, Trebuchet, Wingdings, and Webdings faces. Use caution if making use of these additional core fonts, as non-Windows systems may not include them without explicit manual installation of these fonts. These fonts may be safe to use if you know that all your PDF readers will be running on Windows systems. Finally, PDF::Builder includes metrics for Bank Gothic, but this is not automatically loaded into the core set, as it is not clear whether all Windows systems actually include this font.</p> </dd> 
<dt><b>ttf</b></dt> 
<dd>This is a TrueType (.ttf) or OpenType (.otf) font, loaded with ttfont(). Currently this is the only type which can be used with multibyte (e.g., <i>utf8</i>) encodings, as well as with single byte encodings such as <i>Latin-1</i>. It is also the only font type that can be used with HarfBuzz::Shaper. Many systems include a number of TTF fonts, but unlike core fonts, none are automatically loaded by the PDF::Builder Font Manager, and must be explicitly loaded via add_font().</dd> 
<dt><b>type1</b></dt> 
<dd>This is a PostScript (Type1) font, loaded with psfont(), which used to be quite commonly used, but is fairly rarely used today, having mostly been supplanted by the more capable TTF format. Some systems may include some Type1 fonts, but Windows, for example, does not normally come with any. No Type1 fonts are automatically loaded by the PDF::Builder Font Manager, and must be explicitly loaded via add_font(). <p>It is assumed that the font metrics file (.afm or .pfm) has the same base file name as the glyph file (.pfa or .pfb), is found in the same directory, <i>and</i> either can work with either. If you have need for a different directory, a different base name, or a specific metrics file to go with a specific glyph file, let us know, so we can add such functionality. Otherwise, you will need to directly use the psfont() method in order to specify such different paths.</p> </dd> 
<dt><b>cjk</b></dt> 
<dd>This is an East Asian (Chinese-Japanese-Korean) type font, loaded with the cjkfont() method. Note that CJK fonts have never been well supported by PDF::Builder, and depend on some fairly old (obsolete) features and external files (.cmap and .data). We suggest that, rather than going directly to CJK files, you first try directly using the (usually) TTF files, in the TTF format. Few systems come with CJK fonts installed. No CJK fonts are automatically loaded by the PDF::Builder Font Manager, and must be explicitly loaded via add_font().</dd> 
<dt><b>bdf</b></dt> 
<dd>This is an Adobe Bitmap Distribution Format font, loaded with the bdfont() method, a very old bitmapped format dating back to the early days of the X11 system. Unlike the filled smooth outlines used in most modern fonts, BDF's are a coarse grid of on/off pixels. Please be kind to your readers and use this format sparingly, such as only for chapter titles or headings! Few systems come with BDF fonts installed any more. No BDF fonts are automatically loaded by the PDF::Builder Font Manager, and must be explicitly loaded via add_font().</dd>
</dl> 
<dl> 
<dt>settings =&gt; { 'encode' =&gt; string, ... }</dt> 
<dd>This is a collection of any other settings, flags, etc. accepted by this particular font type. See the POD for &quot;corefont&quot;, &quot;ttfont&quot;, etc. (per <i>type</i> for the allowable entries. An important one will be the encoding, which you will need to specify, if you use any characters beyond basic ASCII. <p>Currently, all fonts may use any single byte encoding you desire (the default is <i>CP-1252</i>). Only TTF type fonts (which includes OTF and CJK fonts) may currently specify a multibyte encoding such as <i>utf8</i>. Needless to say, the text data that you pass to text routines must conform to the given encoding. You are <i>not</i> forced to use the same encoding for all defined fonts, but if you wish to mix-and-match encodings, it is up to you to define your text that uses the encoding specified for the particular font used!</p> <p>Note in particular when you use <i>entities</i> that (if numeric) they are given in the Unicode number. When out of the single byte range (x00-xFF), results are unpredictable if you give an entity that does not fall within the encoding's range! Also check results for Unicode points within the range x80-xFF if you are using <i>utf8</i> encoding.</p> </dd> 
<dt>style =&gt; 'styling'</dt> 
<dd>This specifies the styling of the font: <b>serif</b>, <b>sans-serif</b>, <b>constant</b> (constant width, or fixed pitch), <b>script</b> (cursive), or <b>symbol</b> (non-alphabetic). It has no effect on how a font is loaded or used, but may be useful to you for defining a generic style font.</dd> 
<dt>width =&gt; 'relative widths'</dt> 
<dd>Currently, <b>proportional</b> (variable width) and <b>constant</b> (constant width) may be specified. It has no effect on how a font is loaded or used, but may be useful to you for defining a generic style font.</dd> 
<dt>file =&gt; {anonymous hash of source files}</dt> 
<dd>This tells the Font Manager where to find the actual font file. <p>Various font paths are tried from the &quot;font_path&quot; list to find an actual file. TrueType and OpenType fonts ('type'=&gt;'ttf') may instead be given as a &quot;Font::TTF::Font&quot; <i>object</i>, such as one extracted from a TTC (TrueType Collection) file, one per &quot;file&quot; ('roman', 'italic', etc.). In a dump of the FontManager tables (dump_font_tables()), these will show up as a file &quot;name&quot; of &quot;Font::TTF::Font=HASH(....)&quot;. <b>Other ways of specifying TTC fonts are</b> <b>expected to be added in the future.</b></p> <p>For core fonts, it is the standard <i>name</i>, rather than a <i>file</i> (and remember, they are preloaded). For all other types, it lists from one to four of the following variants:</p> </dd>
</dl> <dl> 
<dt><b>roman</b> =&gt; 'path to Roman'</dt> 
<dd>This specifies the &quot;Roman&quot; or &quot;regular&quot; posture variant of the font. Almost all available fonts include a Roman (normal, upright posture) variant at normal (medium) weight.</dd> 
<dt><b>italic</b> =&gt; 'path to Italic'</dt> 
<dd>This specifies the &quot;Italic&quot;, &quot;slanted&quot;, or &quot;oblique&quot; posture variant of the font. Most available fonts include an italic variant at normal (medium) weight.</dd> 
<dt><b>bold</b> =&gt; 'path to Bold'</dt> 
<dd>This specifies the &quot;Bold&quot; or &quot;heavy&quot; variant of the font. Most available fonts include a bold (heavy weight) variant with normal (Roman) posture.</dd> 
<dt><b>bold-italic</b> =&gt; 'path to BoldItalic'</dt> 
<dd>This specifies the &quot;Bold&quot; <i>and</i> &quot;Italic&quot; variant of the font. Many available fonts include a bold (heavy weight) variant with italic posture.</dd> 
<dt><b>symbol</b> =&gt; 'path to Symbol'</dt> 
<dd>For symbol type fonts (non-alphabetic), rather than risk confusion by reusing the &quot;roman&quot; term, the &quot;symbol&quot; term is used to specify what is usually the only variant of a symbol font. It is possible that there are bold, italic, and even bold-italic variants of a symbol file, but if so, they are not currently supported.</dd>
</dl> <p>You <i>can</i> give the entire path of the font's source file, in an absolute path, if you wish. However, it's usually less typing to use add_font_path() to specify a list of font directories to search, and only give the name (and perhaps a subdirectory) for the path here in add_font().</p>  <h3>get_font</h3>
<pre>    @current = $pdf-&gt;get_font()  # Get
    $font = $pdf-&gt;get_font(%info)  # Set
</pre>

<p>If no parameters are given (&quot;@current = $pdf-&gt;get_font()&quot;), a list (array) is returned giving the <i>current</i> font setting: <i>face</i> name, <i>italic</i> flag 0/1, <i>bold</i> flag 0/1, <i>type</i> ('core', 'ttf', etc.), a hash reference of <i>settings</i>, such as the <i>encoding</i> ('utf8', etc.), <i>style</i> value, <i>width</i> value, and an array reference (list) of variants (roman, bold, etc.). If no font has yet been explicitly set, the current font will be the default font.</p><p>If at least one parameter is given (%info hash), the font manager will attempt to discover the appropriate font (from within the font list), load it if not already done, and return the $font value. If <i>undef</i> is returned, there was an error.</p>
<p>%info fields:</p>
<dl> 
<dt>face =&gt; face name string</dt> 
<dd>This is the font family (face) name loaded up with the core fonts (e.g., Times), or by &quot;$pdf-&gt;add_font()&quot; calls. In addition, the <i>current</i> font face or the <i>default</i> face can be requested, the <i>serif</i> generic serif face, the <i>sans-serif</i> generic sans-serif face, the <i>constant</i> generic constant width face, or the <i>script</i> generic script (cursive) face (<b>if defined</b>) may be requested. <p>If you give the &quot;face&quot; entry, the other settings (&quot;italic&quot;, &quot;bold&quot;, etc.) are <i>not</i> reset, unless it is impossible to use the existing setting. If you do <i>not</i> give the &quot;face&quot; entry, the <i>current</i> entry will be updated (bold, italic switched on/off, etc.). You may always explicitly give <i>current</i> to make it clear in your code that you <i>don't</i> want to change the face.</p> </dd> 
<dt>italic =&gt; flag</dt> 
<dd>This requests use of the italic (slanted, oblique) variant of the font, in either the current face (&quot;face&quot; not given in this call) or the new face. The value is 0 or 1 for &quot;off&quot; (Roman/upright posture) and &quot;on&quot; (italic posture).</dd> 
<dt>bold =&gt; flag</dt> 
<dd>This requests use of the bold (heavy weight) variant of the font, in either the current face (&quot;face&quot; not given in this call) or the new face. The value is 0 or 1 for &quot;off&quot; (medium weight) and &quot;on&quot; (heavy weight).</dd>
</dl>  <h3>get_external_font</h3>
<pre>    $rc = $pdf-&gt;get_external_font($text)
</pre>

<p>If the user has already defined a font outside of &quot;FontManager&quot;, in the $text text context, this call permits it to be retrieved as the <i>current font</i>, named <b>-external-</b>. If no font has been defined already, nothing is changed and the return code is 1.</p><p>If &quot;$text-&gt;{' font'}&quot; has been defined, that font is stored in the internal cache (as an &quot;already read&quot; font) in a new &quot;-external-&quot; font, and it is made the current font. The return code is 0.</p>
<p>If there is no existing preloaded font, nothing is done and the return code is 1.</p>
<p>This is a way for those using &quot;markdown&quot; formatting to define the font used, as an alternative to using &quot;'style'=&gt;'body { font-family: ... '}&quot; to define the body font.</p> <h3>dump_font_tables</h3>
<pre>    $pdf-&gt;dump_font_tables()
</pre>

<p>Print (to STDOUT) all the Font Manager font information on hand.</p>
