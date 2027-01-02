---
title: "PostScript::File(3)"
name: "postscript-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-postscript-file/"
description: "PostScript::File – Class for creating Adobe PostScript files"
---

<p>PostScript::File – Class for creating Adobe PostScript files</p> <h2>VERSION</h2>
<p>This document describes version 2.23 of PostScript::File, released October 10, 2015 as part of PostScript-File version 2.23.</p>
<p>Attributes and methods added since version 2.00 are marked with the version they were added in (e.g. &quot;(v2.10)&quot;). Because there were significant API changes in 2.00, I recommend that any code using PostScript::File specify a minimum version of at least 2.</p> <h2>SYNOPSIS</h2>
<h3>Simplest</h3><p>A 'hello world' program:</p><pre><code>    use PostScript::File 2;
    my $ps = PostScript::File-&gt;new(reencode =&gt; 'cp1252');
    $ps-&gt;add_to_page( &lt;&lt;END_PAGE );
        /Helvetica findfont
        12 scalefont
        setfont
        72 300 moveto
        (hello world) show
    END_PAGE
    $ps-&gt;output( "test" );</code></pre><h3>All options</h3><pre><code>    my $ps = PostScript::File-&gt;new(
        paper =&gt; 'Letter',
        height =&gt; 500,
        width =&gt; 400,
        bottom =&gt; 30,
        top =&gt; 30,
        left =&gt; 30,
        right =&gt; 30,
        clip_command =&gt; 'stroke',
        clipping =&gt; 1,
        eps =&gt; 1,
        dir =&gt; '~/foo',
        file =&gt; "bar",
        landscape =&gt; 0,
        headings =&gt; 1,
        reencode =&gt; 'cp1252',
        font_suffix =&gt; '-iso',
        need_fonts  =&gt; [qw(Helvetica Helvetica-Bold)],
        errors =&gt; 1,
        errmsg =&gt; 'Failed:',
        errfont =&gt; 'Helvetica',
        errsize =&gt; 12,
        errx =&gt; 72,
        erry =&gt; 300,
        debug =&gt; 2,
        db_active =&gt; 1,
        db_xgap =&gt; 120,
        db_xtab =&gt; 8,
        db_base =&gt; 300,
        db_ytop =&gt; 500,
        db_color =&gt; '1 0 0 setrgbcolor',
        db_font =&gt; 'Times-Roman',
        db_fontsize =&gt; 11,
        db_bufsize =&gt; 256,
    );</code></pre><h2>DESCRIPTION</h2>
<p>PostScript::File is a class that writes PostScript files following Adobe's Document Structuring Conventions (DSC). You should be familiar with the DSC if you're using this class directly; consult the <i>PostScript Language Document Structuring Conventions Specification</i> linked to in &quot;SEE ALSO&quot;.</p>
<p>There are also a number of modules that build upon PostScript::File to produce various kinds of documents without requiring knowledge of PostScript. These are listed in &quot;SEE ALSO&quot;.</p>
<p>It is possible to construct and output files in either normal PostScript (*.ps files) or as Encapsulated PostScript (*.epsf or *.epsi files). By default a minimal file is output, but support for font encoding, PostScript error reporting and debugging can be built in if required.</p>
<p>Documents can typically be built using only these functions:</p>

<pre>    new           The constructor, with many options
    add_procset   Add PostScript functions to the prolog
    add_to_page   Add PostScript to construct each page
    newpage       Begins a new page in the document
    output        Construct the file and saves it
</pre>
<p>The rest of the module involves fine-tuning this. Some settings only really make sense when given once, while others can control each page independently. See &quot;new&quot; for the functions that duplicate option settings, they all have &quot;get_&quot; counterparts. The following provide additional support.</p>

<pre>    get/set_bounding_box
    get/set_page_bounding_box
    get/set_page_clipping
    get/set_page_landscape
    set_page_margins
    get_pagecount
    draw_bounding_box
    clip_bounding_box
</pre>
<p>The functions which insert entries into each of the DSC sections all begin with 'add_'. They also have &quot;get_&quot; counterparts.</p>

<pre>    add_comment
    add_preview
    add_default
    add_resource
    add_procset
    add_setup
    add_page_setup
    add_to_page
    add_page_trailer
    add_trailer
</pre>
<p>Finally, there are a few stand-alone functions. These are not methods and are available for export if requested.</p>

<pre>    check_tilde
    check_file
    incpage_label
    incpage_roman
</pre> <h3>Hyphens and Minus Signs</h3>
<p>In ASCII, the character &quot;\x2D&quot; (&quot;\055&quot;) is used as both a hyphen and a minus sign. Unicode calls this character HYPHEN-MINUS (U+002D). PostScript has two characters, which it calls &quot;/hyphen&quot; and &quot;/minus&quot;. The difference is that &quot;/minus&quot; is usually wider than &quot;/hyphen&quot; (except in Courier, of course).</p>
<p>In PostScript's StandardEncoding (what you get if you don't use &quot;reencode&quot;), character &quot;\x2D&quot; is &quot;/hyphen&quot;, and &quot;/minus&quot; is not available. In the Latin1-based encodings created by &quot;reencode&quot;, character &quot;\x2D&quot; is &quot;/minus&quot;, and character &quot;\xAD&quot; is &quot;/hyphen&quot;. (&quot;\xAD&quot; is supposed to be a &quot;soft hyphen&quot; (U+00AD) that appears only if the line is broken at that point, but it doesn't work that way in PostScript.)</p>
<p>Unicode has additional non-ambiguous characters: HYPHEN (U+2010), NON-BREAKING HYPHEN (U+2011), and MINUS SIGN (U+2212). The first two always indicate &quot;/hyphen&quot;, and the last is always &quot;/minus&quot;. When you set &quot;reencode&quot; to &quot;cp1252&quot; or &quot;iso-8859-1&quot;, those characters will be handled automatically.</p>
<p>To make it easier to handle strings containing HYPHEN-MINUS, PostScript::File provides the &quot;auto_hyphen&quot; attribute. When this is true (the default when using &quot;cp1252&quot; or &quot;iso-8859-1&quot;), the &quot;pstr&quot; method will automatically translate HYPHEN-MINUS to either HYPHEN or MINUS SIGN. (This happens only when &quot;pstr&quot; is called as an object method.)</p>
<p>The rule is that if a HYPHEN-MINUS is surrounded by whitespace, or surrounded by digits, or it's preceded by whitespace or punctuation and followed by a digit, or it's followed by a currency symbol, it's translated to MINUS SIGN. Otherwise, it's translated to HYPHEN.</p> <h2>ATTRIBUTES</h2>
<p>Unlike many classes that use the same method for reading and writing an attribute's value, PostScript::File has separate methods for reading and writing. The read accessor is prefixed with &quot;get_&quot;, and the write accessor is prefixed with &quot;set_&quot;. If no write accessor is mentioned, then the attribute is read-only.</p>
<p><i>auto_hyphen</i></p>

<pre>  $ps = PostScript::File-&gt;new( auto_hyphen =&gt; $translate )
  $translate = $ps-&gt;get_auto_hyphen
  $ps-&gt;set_auto_hyphen( $translate )
</pre>
<p>If $translate is a true value, then &quot;pstr&quot; will do automatic hyphen-minus translation when called as an object method (but only if the document uses character set translation). (Default: true) See &quot;Hyphens and Minus Signs&quot;.</p>
<p><i>clipping</i></p>

<pre>  $ps = PostScript::File-&gt;new( clipping =&gt; $clipping )
  $clipping = $ps-&gt;get_clipping
  $ps-&gt;set_clipping( $clipping )
</pre>
<p>If $clipping is true, printing will be clipped to each page's bounding box. This is the document's default value. Each page has its own &quot;page_clipping&quot; attribute, which is initialized to this default value when the page is created. (Default: false)</p>
<p><i>eps</i></p>

<pre>  $ps = PostScript::File-&gt;new( eps =&gt; $eps )
  $eps = $ps-&gt;get_eps
</pre>
<p>$eps is true if this is an Encapsulated PostScript document. False indicates an ordinary PostScript document.</p>
<p><i>extensions</i></p>

<pre>  $ps = PostScript::File-&gt;new( extensions =&gt; $extensions )
  $extensions = $ps-&gt;get_extensions
</pre>
<p>The PostScript extensions required by this document, for use in the %%Extensions DSC comment. (Default: &quot;undef&quot;, meaning omit the %%Extensions comment)</p>
<p><i>file_ext</i></p>

<pre>  $ps = PostScript::File-&gt;new( file_ext =&gt; $file_ext )
  $file_ext = $ps-&gt;get_file_ext
  $ps-&gt;set_file_ext( $file_ext )
</pre>
<p>If $file_ext is undef (the default), then the extension is set automatically based on the output type. &quot;.ps&quot; will be added for ordinary PostScript files. EPS files have an extension of &quot;.epsf&quot; without or &quot;.epsi&quot; with a preview image.</p>
<p>If $file_ext is the empty string, then no extension will be added to the filename. Otherwise, it should be a string like '.ps' or '.eps'. (But setting this has no effect on the actual type of the output file, only its name.)</p>
<p><i>filename</i></p>

<pre>  $ps = PostScript::File-&gt;new( file =&gt; $file, [dir =&gt; $dir] )
  $filename = $ps-&gt;get_filename
  $ps-&gt;set_filename( $file, [$dir] )
</pre>
<dl> 
<dt>$file</dt> 
<dd>An optional fully qualified path-and-file, a simple file name, the empty string (which stands for the special file &quot;File::Spec-&gt;devnull&quot;), or &quot;undef&quot; (which indicates the document has no associated filename).</dd> 
<dt>$dir</dt> 
<dd>An optional directory name. If present (and $file is not already an absolute path), it is prepended to $file. If no $file was specified, $dir is ignored.</dd>
</dl>
<p>The base filename for the output file(s). When the filename is set, if that filename includes a directory component, the directories are created immediately (if they don't already exist).</p>
<p>See &quot;file_ext&quot; for details on how the filename extension is handled.</p>
<p>If &quot;eps&quot; has been set, multiple pages will have the page label appended to the file name.</p>
<p>Example:</p>

<pre>    $ps = PostScript::File-&gt;new( eps =&gt; 1 );
    $ps-&gt;set_filename( &quot;pics&quot;, &quot;~/book&quot; );
    $ps-&gt;newpage(&quot;vi&quot;);
        ... draw page
    $ps-&gt;newpage(&quot;7&quot;);
        ... draw page
    $ps-&gt;newpage();
        ... draw page
    $ps-&gt;output();
</pre>
<p>The three pages for user 'chris' on a Unix system would be:</p>

<pre>    /home/chris/book/pics-vi.epsf
    /home/chris/book/pics-7.epsf
    /home/chris/book/pics-8.epsf
</pre>
<p>It would be wise to use &quot;set_page_bounding_box&quot; explicitly for each page if using multiple pages in EPS files.</p>
<p><i>incpage_handler</i></p>

<pre>  $ps = PostScript::File-&gt;new( incpage_handler =&gt; \&amp;handler )
  $handler = $ps-&gt;get_incpage_handler
  $ps-&gt;set_incpage_handler( [\&amp;handler] )
</pre>
<p>The function used to increment the page label when creating a new page. &quot;\&amp;handler&quot; is a reference to a subroutine that takes the current page label as its only argument and returns the new label.</p>
<p>This module provides the &quot;incpage_label&quot; (which uses Perl's autoincrement operator) and &quot;incpage_roman&quot; (which handles lowercase Roman numerals from i to xxxix, 1-39) functions for use as &quot;incpage_handler&quot;. (Default: &quot;\&amp;incpage_label&quot;)</p>
<p><i>langlevel</i></p>

<pre>  $ps = PostScript::File-&gt;new( langlevel =&gt; $langlevel )
  $langlevel = $ps-&gt;get_langlevel
  $ps-&gt;set_min_langlevel( $langlevel ) # added in v2.20
</pre>
<p>The level of the PostScript language used in this document, for use in the %%LanguageLevel DSC comment. The &quot;set_min_langlevel&quot; method can be used to raise the language level, but it cannot be decreased. (Default: &quot;undef&quot;, meaning omit the %%LanguageLevel comment)</p>
<p><i>order</i></p>

<pre>  $ps = PostScript::File-&gt;new( order =&gt; $order )
  $order = $ps-&gt;get_order
</pre>
<p>The order the pages are defined in the document, for use in the %%PageOrder DSC comment. It must be one of &quot;Ascend&quot;, &quot;Descend&quot; or &quot;Special&quot; (meaning a document manager must not reorder the pages). The default is &quot;undef&quot;, meaning omit the %%PageOrder comment.</p>
<p><i>strip (attribute)</i></p>

<pre>  $ps = PostScript::File-&gt;new( strip =&gt; $strip )
  $strip = $ps-&gt;get_strip
  $ps-&gt;set_strip( $strip )
</pre>
<p>Determine whether the PostScript code is filtered. $strip must be one of the following values: &quot;space&quot; strips leading spaces so the user can indent freely without increasing the file size. &quot;comments&quot; removes lines beginning with '%' as well. &quot;all_comments&quot; (v2.20) also removes comments that aren't at the beginning of a line. See also the strip method, which actually does the filtering described here.</p>
<p>Passing &quot;undef&quot; or omitting $strip sets it to the default value, &quot;space&quot;.</p>
<p><i>title</i></p>

<pre>  $ps = PostScript::File-&gt;new( title =&gt; $title )
  $title = $ps-&gt;get_title
</pre>
<p>The document's title for use in the %%Title DSC comment. The default (&quot;undef&quot;) means to use the document's filename as the title. If no filename is available when the document is output, the %%Title comment will be omitted.</p>
<p><i>version</i></p>

<pre>  $ps = PostScript::File-&gt;new( version =&gt; $version )
  $version = $ps-&gt;get_version
</pre>
<p>The document's version for use in the %%Version DSC comment. The $version should be a string in the form &quot;VERNUM REV&quot;, where &quot;VERNUM&quot; is a floating point number and &quot;REV&quot; is an unsigned integer. (Default: &quot;undef&quot;, meaning omit the %%Version comment)</p> <h3>Paper Size and Margins</h3>
<p>These attributes are interrelated, and changing one may change the others.</p>
<p><i>bounding_box</i></p>

<pre>  ( $llx, $lly, $urx, $ury ) = $ps-&gt;get_bounding_box
  $ps-&gt;set_bounding_box( $llx, $lly, $urx, $ury )
</pre>
<p>The bounding box for the whole document. The lower left corner is &quot;($llx, $lly)&quot;, and the upper right corner is &quot;($urx, $ury)&quot;.</p>
<p>Setting the bounding box automatically enables clipping. Call &quot;$ps-&gt;set_clipping(0)&quot; afterwards to undo that.</p>
<p>The default &quot;bounding_box&quot; is calculated from the paper size (taken from the &quot;paper&quot;, &quot;height&quot;, and &quot;width&quot; attributes) and the &quot;left&quot;, &quot;right&quot;, &quot;top&quot;, and &quot;bottom&quot; margins.</p>
<p>Each page also has an individual &quot;page_bounding_box&quot;, which is initialized from the document's &quot;bounding_box&quot; when the page is created.</p>
<p><i>height</i></p>

<pre>  $ps = PostScript::File-&gt;new( height =&gt; $height )
  $height = $ps-&gt;get_height
  $ps-&gt;set_height( $height )
</pre>
<p>The page height in points. This is normally the longer dimension of the paper. Note that in landscape mode this is actually the width of the bounding box.</p>
<p>Setting this sets &quot;paper&quot; to &quot;Custom&quot; and the &quot;bounding_box&quot; is expanded to the full height.</p>
<p><i>landscape</i></p>

<pre>  $ps = PostScript::File-&gt;new( landscape =&gt; $landscape )
  $landscape = $ps-&gt;get_landscape
  $ps-&gt;set_landscape( $landscape )
</pre>
<p>If $landscape is true, the page is rotated 90 degrees counter-clockwise, swapping the meaning of height &amp; width. (Default: false)</p>
<p>In landscape mode the coordinates are rotated 90 degrees and the origin moved to the bottom left corner. Thus the coordinate system appears the same to the user, with the origin at the bottom left.</p>
<p><i>paper</i></p>

<pre>  $ps = PostScript::File-&gt;new( paper =&gt; $paper_size )
  $paper_size = $ps-&gt;get_paper
  $ps-&gt;set_paper( $paper_size )
</pre>
<p>Set the paper size of each page. A document can be created using a standard paper size without having to remember the size of paper using PostScript points. Valid choices are currently A0, A1, A2, A3, A4, A5, A6, A7, A8, A9, B0, B1, B2, B3, B4, B5, B6, B7, B8, B9, B10, Executive, Folio, Half-Letter, Letter, US-Letter, Legal, US-Legal, Tabloid, SuperB, Ledger, 'Comm #10 Envelope', Envelope-Monarch, Envelope-DL, Envelope-C5, and EuroPostcard. (Default: &quot;A4&quot;)</p>
<p>You can also give a string in the form 'WIDTHxHEIGHT', where WIDTH and HEIGHT are numbers (in points). This sets the paper size to &quot;Custom&quot;.</p>
<p>Setting this also sets &quot;bounding_box&quot;, &quot;height&quot;, and &quot;width&quot; to the full height and width of the paper.</p>
<p><i>width</i></p>

<pre>  $ps = PostScript::File-&gt;new( width =&gt; $width )
  $width = $ps-&gt;get_width
  $ps-&gt;set_width( $width )
</pre>
<p>The page width in points. This is normally the shorter dimension of the paper. Note that in landscape mode this is actually the height of the bounding box.</p>
<p>Setting this sets &quot;paper&quot; to &quot;Custom&quot; and the &quot;bounding_box&quot; is expanded to the full width.</p> <h3>Page Attributes</h3>
<p>The following attributes can have a different value for every page. You can't set them directly in the constructor, but they all have a document-wide default value that each page inherits when it is created. When accessing or setting them, $page is the page label. If $page is omitted, it defaults to the current page.</p>
<p><i>page_bounding_box</i></p>

<pre>  ( $llx, $lly, $urx, $ury ) = $ps-&gt;get_page_bounding_box( [$page] )
  $ps-&gt;set_page_bounding_box( [$page,] $llx, $lly, $urx, $ury )
</pre>
<p>The bounding box for this page. The lower left corner is &quot;($llx, $lly)&quot;, and the upper right corner is &quot;($urx, $ury)&quot;.</p>
<p>Note that calling &quot;set_page_bounding_box&quot; automatically enables clipping for that page. If this isn't what you want, call &quot;$ps-&gt;set_page_clipping(0)&quot; afterwards.</p>
<p>When a page is created, &quot;page_bounding_box&quot; is initialized from the document's &quot;bounding_box&quot; attribute.</p>
<p><i>page_clipping</i></p>

<pre>  $clipping = $ps-&gt;get_page_clipping( [$page] )
  $ps-&gt;set_page_clipping( [[$page,] $clipping] )
</pre>
<p>If $clipping is true, printing will be clipped to this page's bounding box. (Default: false)</p>
<p>When a page is created, &quot;page_clipping&quot; is initialized from the document's &quot;clipping&quot; attribute.</p>
<p><i>page_label</i></p>

<pre>  $ps = PostScript::File-&gt;new( page =&gt; $page )
  $page = $ps-&gt;get_page_label
  $ps-&gt;set_page_label( [$page] )
</pre>
<p>The label for the current page (used in the %%Page comment). (Default: &quot;1&quot;)</p>
<p>Unlike the other page attributes, you can only access the &quot;page_label&quot; of the current page. (Since pages are specified by label, it makes no sense to ask for the label of a different page.)</p>
<p>When a page is created, &quot;page_label&quot; is initialized by passing the previous page's label to the &quot;incpage_handler&quot;. For the first page, it's initialized from the &quot;page&quot; given to the constructor.</p>
<p><i>page_landscape</i></p>

<pre>  $landscape = $ps-&gt;get_page_landscape( [$page] )
  $ps-&gt;set_page_landscape( [[$page,] $landscape] )
</pre>
<p>If $landscape is true, this page is using landscape mode. (Default: false)</p>
<p>When a page is created, &quot;page_landscape&quot; is initialized from the document's &quot;landscape&quot; attribute.</p> <h2>METHODS</h2>
<p>Note: In the following descriptions, &quot;[]&quot; are used to denote optional parameters, <i>not</i> array references.</p> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  $ps = PostScript::File-&gt;new(options)
</pre>
<p>Create a new PostScript::File object, either a set of pages or an Encapsulated PostScript (EPS) file. Options are hash keys and values. All values should be in the native PostScript units of 1/72 inch.</p>
<p>Example</p>

<pre>    $ps = PostScript::File-&gt;new(
            eps       =&gt; 1,
            landscape =&gt; 1,
            width     =&gt; 216,
            height    =&gt; 288,
            left      =&gt; 36,
            right     =&gt; 44,
            clipping  =&gt; 1,
          );
</pre>
<p>This creates an Encapsulated PostScript document, 4 by 3 inch pages printing landscape with left and right margins of around half an inch. The width is always the shortest side, even in landscape mode. 3*72=216 and 4*72=288. Being in landscape mode, these would be swapped. The bounding box used for clipping would then be from (50,0) to (244,216).</p>
<p>&quot;options&quot; may be a single hash reference instead of an options list, but the hash must have the same structure. This is more convenient when used as a base class.</p>
<p>The following keys are recognized options:</p>
<p><i>Attributes</i></p>
<p>The following attributes can be set through the constructor: &quot;auto_hyphen&quot;, &quot;clipping&quot;, &quot;eps&quot;, &quot;extensions&quot;, &quot;file_ext&quot;, &quot;filename&quot;, &quot;height&quot;, &quot;incpage_handler&quot;, &quot;landscape&quot;, &quot;langlevel&quot;, &quot;order&quot;, &quot;page_label&quot;, &quot;paper&quot;, strip, &quot;title&quot;, &quot;version&quot;, and &quot;width&quot;.</p>
<p><i>File size keys</i></p>
<p>There are four options which control how much gets put into the resulting file.</p>
<p>debug</p>
<dl> 
<dt>&quot;undef&quot;</dt> 
<dd>No debug code is added to the file. Of course there must be no calls to debug functions in the PostScript code. This is the default.</dd> 
<dt>0</dt> 
<dd><b>db_</b> functions are replaced by dummy functions which do nothing.</dd> 
<dt>1</dt> 
<dd>A range of functions are added to the file to support debugging PostScript. This switch is similar to the 'C' &quot;NDEBUG&quot; macro in that debugging statements may be left in the PostScript code but their effect is removed. <p>Of course, being an interpreted language, it is not quite the same as the calls still takes up space - they just do nothing. See &quot;POSTSCRIPT DEBUGGING SUPPORT&quot; for details of the functions.</p> </dd> 
<dt>2</dt> 
<dd>Loads the debug functions and gives some reassuring output at the start and a stack dump at the end of each page. <p>A mark is placed on the stack at the beginning of each page and 'cleartomark' is given at the end, avoiding potential &quot;invalidrestore&quot; errors. Note, however, that if the page does not end with a clean stack, it will fail when debugging is turned off.</p> </dd>
</dl>
<p>errors</p>
<p>PostScript has a nasty habit of failing silently. If &quot;errors&quot; is true, code that prints fatal error messages on the bottom left of the paper is added to the file. For user functions, a PostScript function <b>report_error</b> is defined. This expects a message string on the stack, which it prints before stopping. (Default: true)</p>
<p>headings</p>
<p>If true, add PostScript DSC comments recording the date of creation and user's name. (Default: false)</p>
<p>The comments inserted when &quot;headings&quot; is true are:</p>

<pre>  %%For: USER@HOSTNAME
  %%Creator: Perl module PostScript::File v2.23
  %%CreationDate: Sun Jan  1 00:00:00 2012
  %%DocumentMedia: US-Letter 612 792 80 ( ) ( )
</pre>
<p>USER comes from &quot;getlogin() || getpwuid($&lt;)&quot;, and HOSTNAME comes from Sys::Hostname. The DocumentMedia values come from the paper size attributes. The DocumentMedia comment is omitted from EPS files.</p>
<p>If you want different values, leave &quot;headings&quot; false and use &quot;add_comment&quot; to add whatever you want.</p>
<p>reencode</p>
<p>Requests that a font re-encode function be added and that the fonts used by this document get re-encoded in the specified encoding. The only allowed values are &quot;cp1252&quot;, &quot;iso-8859-1&quot;, and &quot;ISOLatin1Encoding&quot;. You should almost always set this to &quot;cp1252&quot;, even if you are not using Windows.</p>
<p>The list of fonts to re-encode comes from the &quot;need_fonts&quot; parameter, the &quot;need_resource&quot; method, and all fonts added using &quot;embed_font&quot; or &quot;add_resource&quot;. The Symbol font is never re-encoded, because it uses a non-standard character set.</p>
<p>Setting this to &quot;cp1252&quot; or &quot;iso-8859-1&quot; also causes the document to be encoded in that character set. Any strings you add to the document that have the UTF-8 flag set will be re-encoded automatically. Strings that do not have the UTF-8 flag are expected to be in the correct character set already. This means that you should be able to set this to &quot;cp1252&quot;, use Unicode characters in your code and the &quot;-iso&quot; versions of the fonts, and just have it do the right thing.</p>
<p>Windows code page 1252 (a.k.a. WinLatin1) is a superset of the printable characters in ISO-8859-1 (a.k.a. Latin1). It adds a number of characters that are not in Latin1, especially common punctuation marks like the curly quotation marks, en &amp; em dashes, Euro sign, and ellipsis. These characters exist in the standard PostScript fonts, but there's no easy way to access them when using the standard or ISOLatin1 encodings. &lt;http://en.wikipedia.org/wiki/Windows-1252&gt;</p>
<p>For backwards compatibility with versions of PostScript::File older than 1.05, setting this to &quot;ISOLatin1Encoding&quot; re-encodes the fonts, but does not do any character set translation in the document.</p>
<p><i>Initialization keys</i></p>
<p>There are a few initialization settings that are only relevant when the file object is constructed.</p>
<p>bottom</p>
<p>The margin in from the paper's bottom edge, specifying the non-printable area. Remember to specify &quot;clipping&quot; if that is what is wanted. (Default: 28)</p>
<p>clip_command</p>
<p>The bounding box is used for clipping if this is set to &quot;clip&quot; or is drawn with &quot;stroke&quot;. This also makes the whole page area available for debugging output. (Default: &quot;clip&quot;).</p>
<p>font_suffix</p>
<p>This string is appended to each font name as it is re-encoded. (Default: &quot;-iso&quot;)</p>
<p>The string value is appended to these to make the new names.</p>
<p>Example:</p>

<pre>    $ps = PostScript::File-&gt;new(
            font_suffix =&gt; &quot;-iso&quot;,
            reencode =&gt; &quot;cp1252&quot;
          );
</pre>
<p>&quot;Courier&quot; still has the standard mapping while &quot;Courier-iso&quot; includes the additional European characters.</p>
<p>left</p>
<p>The margin in from the paper's left edge, specifying the non-printable area. Remember to specify &quot;clipping&quot; if that is what is wanted. (Default: 28)</p>
<p>need_fonts</p>
<p>An arrayref of font names required by this document. This is equivalent to calling &quot;$ps-&gt;need_resource(font =&gt; @$arrayref)&quot;. See &quot;need_resource&quot; for details.</p>
<p>newpage</p>
<p>(v2.10) Normally, an initial page is created automatically (using the label specified by &quot;page&quot;). But starting with PostScript::File 2.10, you can pass &quot;newpage =&gt; 0&quot; to override this. This makes for more natural loops:</p>

<pre>    use PostScript::File 2.10;
    my $ps = PostScript::File-&gt;new(newpage =&gt; 0);
    for (@pages) {
      $ps-&gt;newpage;  # don't need &quot;unless first page&quot;
      ...
    }
</pre>
<p>It's important to require PostScript::File 2.10 if you do this, because older versions would produce an initial blank page.</p>
<p>If you don't pass a page label to the first call to &quot;newpage&quot;, it will be taken from the &quot;page&quot; option. After the first page, the page label will increment as specified by &quot;incpage_handler&quot;.</p>
<p>right</p>
<p>The margin in from the paper's right edge. It is a positive offset, so &quot;right=36&quot; will leave a half inch no-go margin on the right hand side of the page. Remember to specify &quot;clipping&quot; if that is what is wanted. (Default: 28)</p>
<p>top</p>
<p>The margin in from the paper's top edge. It is a positive offset, so &quot;top=36&quot; will leave a half inch no-go margin at the top of the page. Remember to specify &quot;clipping&quot; if that is what is wanted. (Default: 28)</p>
<p><i>Debugging support keys</i></p>
<p>This makes most sense in the PostScript code rather than Perl. However, it is convenient to be able to set defaults for the output position and so on. See &quot;POSTSCRIPT DEBUGGING SUPPORT&quot; for further details.</p>
<p>db_active</p>
<p>Set to 0 to temporarily suppress the debug output. (Default: 1)</p>
<p>db_base</p>
<p>Debug printing will not occur below this point. (Default: 6)</p>
<p>db_bufsize</p>
<p>The size of string buffers used. Output must be no longer than this. (Default: 256)</p>
<p>db_color</p>
<p>This is the whole PostScript command (with any parameters) to specify the colour of the text printed by the debug routines. (Default: &quot;0 setgray&quot;)</p>
<p>db_font</p>
<p>The name of the font to use. (Default: &quot;Courier&quot;)</p>

<pre>    Courier
    Courier-Bold
    Courier-BoldOblique
    Courier-Oblique
    Helvetica
    Helvetica-Bold
    Helvetica-BoldOblique
    Helvetica-Oblique
    Times-Roman
    Times-Bold
    Times-BoldItalic
    Times-Italic
    Symbol
</pre>
<p>db_fontsize</p>
<p>The size of the font. PostScript uses its own units, but they are almost points. (Default: 10)</p>
<p>db_xgap</p>
<p>Typically, the output comprises single values such as a column showing the stack contents. &quot;db_xgap&quot; specifies the width of each column. By default, this is calculated to allow 4 columns across the page.</p>
<p>db_xpos</p>
<p>The left edge, where debug output starts. (Default: 6)</p>
<p>db_xtab</p>
<p>The amount indented by &quot;db_indent&quot;. (Default: 10)</p>
<p>db_ytop</p>
<p>The top line of debugging output. Defaults to 6 below the top of the page.</p>
<p><i>Error handling keys</i></p>
<p>If &quot;errors&quot; is set, the position of any fatal error message can be controlled with the following options. Each value is placed into a PostScript variable of the same name, so they can be overridden from within the code if necessary.</p>
<p>errfont</p>
<p>The name of the font used to show the error message. (Default: &quot;Courier-Bold&quot;)</p>
<p>errmsg</p>
<p>The error message comprises two lines. The second is the name of the PostScript error. This sets the first line. (Default: &quot;ERROR:&quot;)</p>
<p>errsize</p>
<p>Size of the error message font. (Default: 12)</p>
<p>errx</p>
<p>X position of the error message on the page. (Default: (72))</p>
<p>erry</p>
<p>Y position of the error message on the page. (Default: (72))</p> <h3>Main Methods</h3>
<p><i>newpage</i></p>

<pre>  $ps-&gt;newpage( [$page] )
</pre>
<p>Generate a new PostScript page, unless in a EPS file when it is ignored.</p>
<p>If $page is not specified the previous page's label is incremented using the &quot;incpage_handler&quot;.</p>
<p><i>output</i></p>

<pre>  $ps-&gt;output( [$file, [$dir]] )
</pre>
<p>If $file is an open filehandle, write the PostScript document to that filehandle and return nothing.</p>
<p>If a filename has been given either here, to &quot;new&quot;, or to &quot;set_filename&quot;, write the PostScript document to that file and return its pathname. ($file and $dir have the same meaning here as they do in set_filename.)</p>
<p>If no filename has been given, or $file is undef, return the PostScript document as a string.</p>
<p>In &quot;eps&quot; mode, each page of the document becomes a separate EPS file. In list context, returns a list of these files (either the pathname or the PostScript code as explained above). In scalar context, only the first page is returned (but all pages will still be processed). If you pass a filehandle when you have multiple pages, all the documents are written to that filehandle, which is probably not what you want.</p>
<p>Use this option whenever output is required to disk. The current PostScript document in memory is not cleared, and can still be extended or output again.</p>
<p><i>as_string</i></p>

<pre>  $postscript_code = $ps-&gt;as_string
</pre>
<p>This returns the PostScript document as a string. It is equivalent to &quot;$ps-&gt;output(undef)&quot;.</p>
<p><i>testable_output</i></p>

<pre>  $postscript_code = $ps-&gt;testable_output( [$verbatim] )
</pre>
<p>This returns the PostScript document as a string, but with the PostScript::File generated code removed (unless $verbatim is true). This is intended for use in test scripts, so they won't see changes in the output caused by different versions of PostScript::File. The PostScript code returned by this method will probably not work in a PostScript interpreter.</p>
<p>If $verbatim is true, this is equivalent to &quot;$ps-&gt;output(undef)&quot;.</p> <h3>Access Methods</h3>
<p>Use these &quot;get_&quot; and &quot;set_&quot; methods to access a PostScript::File object's data.</p>
<p><i>get_metrics</i></p>

<pre>  $metrics = $ps-&gt;get_metrics( $font, [$size, [$encoding]] )
</pre>
<p>Construct a PostScript::File::Metrics object for $font. The $encoding is normally determined automatically from the font name and the document's encoding. The default $size is 1000.</p>
<p>If this document uses &quot;reencode&quot;, and the font ends with &quot;font_suffix&quot;, then the Metrics object will use that encoding. Otherwise, the encoding is &quot;std&quot; (except for the Symbol font, which always uses &quot;sym&quot;).</p>
<p>No matter what encoding the font uses, the Metrics object will always use the same Unicode translation setting as this document. It also inherits the current value of the &quot;auto_hyphen&quot; attribute.</p>
<p><i>set_min_langlevel</i></p>

<pre>  $new_langlevel = $ps-&gt;set_min_langlevel( $langlevel )
</pre>
<p>(v2.20) Set the &quot;langlevel&quot; attribute of this document to $langlevel, but only if the current level is less than $langlevel. It returns the value of &quot;langlevel&quot;, which will be greater than or equal to $langlevel.</p>
<p><i>set_page_margins</i></p>

<pre>  $ps-&gt;set_page_margins( [$page,] $left, $bottom, $right, $top )
</pre>
<p>This sets the &quot;page_bounding_box&quot; based on the paper size and the specified margins. It also automatically enables clipping for the page. If this isn't what you want, call &quot;$ps-&gt;set_page_clipping(0)&quot; afterwards.</p>
<p><i>get_page_printable_height</i></p>

<pre>  $height = $ps-&gt;get_page_printable_height( [$page] )
</pre>
<p>(v2.10) Returns the height of the page's bounding box (&quot;ury - lly&quot;).</p>
<p><i>get_page_printable_width</i></p>

<pre>  $width = $ps-&gt;get_page_printable_width( [$page] )
</pre>
<p>(v2.10) Returns the width of the page's bounding box (&quot;urx - llx&quot;.</p>
<p><i>get_page_variable</i></p>

<pre>  $value = $ps-&gt;get_page_variable( $key )
</pre>
<p>Retrieve a user defined value previously assigned by &quot;set_page_variable&quot;.</p>
<p><i>set_page_variable</i></p>

<pre>  $ps-&gt;set_page_variable( $key, $value )
</pre>
<p>Assign a user defined hash key and value only valid on the current page. Provided to keep track of states within the PostScript code, such as which styles are currently active. PostScript::File does not use this (except to clear it at the start of each page). It is recommended that $key is the module name to avoid clashes. The $value could then be a hash holding any number of user variables.</p>
<p><i>get_pagecount</i></p>

<pre>  $pages = $ps-&gt;get_pagecount
</pre>
<p>Returns the number of pages currently in the document.</p>
<p><i>get_printable_height</i></p>

<pre>  $height = $ps-&gt;get_printable_height
</pre>
<p>(v2.10) Returns the height of the document's bounding box (&quot;ury - lly&quot;).</p>
<p><i>get_printable_width</i></p>

<pre>  $width = $ps-&gt;get_printable_width
</pre>
<p>(v2.10) Returns the width of the document's bounding box (&quot;urx - llx&quot;).</p>
<p><i>get_variable</i></p>

<pre>  $value = $ps-&gt;get_variable( $key )
</pre>
<p>Retrieve a user defined value previously assigned by &quot;set_variable&quot;.</p>
<p><i>set_variable</i></p>

<pre>  $ps-&gt;set_variable( $key, $value )
</pre>
<p>Assign a user defined hash key and value. Provided to keep track of states within the PostScript code, such as which dictionaries are currently open. PostScript::File does not use this - it is provided for client programs. It is recommended that $key is the module name to avoid clashes. The $value could then be a hash holding any number of user variables.</p> <h3>Content Methods</h3>
<p><i>add_comment</i></p>

<pre>  $ps-&gt;add_comment( $comment )
</pre>
<p>Append a comment to the document's DSC comments section. Most of the required and recommended comments are set directly from the document's attributes, so this method should rarely be needed. It is provided for completeness so that comments not otherwise supported can be added. $comment should contain the bare PostScript DSC name and value, with additional lines merely prefixed by &quot;+&quot;. It should NOT end with a newline.</p>
<p>Programs written for older versions of PostScript::File might use this to add a &quot;DocumentNeededResources&quot; comment. That is now deprecated; you should use &quot;need_resource&quot; instead.</p>
<p>Examples:</p>

<pre>    $ps-&gt;add_comment(&quot;ProofMode: NotifyMe&quot;);
    $ps-&gt;add_comment(&quot;Requirements: manualfeed&quot;);
</pre>
<p><i>get_comments</i></p>

<pre>  $comments = $ps-&gt;get_comments
</pre>
<p>Retrieve any extra DSC comments added by &quot;add_comment&quot;.</p>
<p><i>add_default</i></p>

<pre>  $ps-&gt;add_default( $default )
</pre>
<p>Use this to append a PostScript DSC comment to the Defaults section. These would be typically values like &quot;PageCustomColors:&quot; or &quot;PageRequirements:&quot;. The format is the same as for &quot;add_comment&quot;.</p>
<p><i>get_defaults</i></p>

<pre>  $comments = $ps-&gt;get_defaults
</pre>
<p>Returns the contents of the DSC Defaults section, if any.</p>
<p><i>embed_document</i></p>

<pre>  $code = $ps-&gt;embed_document( $filename )
</pre>
<p>This reads the contents of $filename, which should be a PostScript file. It returns a string with the contents of the file surrounded by %%BeginDocument and %%EndDocument comments, and adds $filename to the list of document supplied resources.</p>
<p>You must pass the returned string to add_to_page or some other method that will actually include it in the document.</p>
<p><i>embed_font</i></p>

<pre>  $font_name = $ps-&gt;embed_font( $filename, [$type] )
</pre>
<p>This reads the contents of $filename, which must contain a PostScript font. It calls &quot;add_resource&quot; to add the font to the document, and returns the name of the font (without a leading slash).</p>
<p>If $type is omitted, the $filename's extension is used as the type. Type names are not case sensitive. The currently supported types are:</p>
<dl> 
<dt>PFA</dt> 
<dd>A PostScript font in ASCII format</dd> 
<dt>PFB</dt> 
<dd>A PostScript font in binary format. This requires the t1ascii program from &lt;http://www.lcdf.org/type/#t1utils&gt;. (You can set $PostScript::File::t1ascii to the name of the program to use. It defaults to <i>t1ascii</i>.)</dd> 
<dt>TTF</dt> 
<dd>A TrueType font. This requires the ttftotype42 program from &lt;http://www.lcdf.org/type/#typetools&gt;. (You can set $PostScript::File::ttftotype42 to the name of the program to use. It defaults to <i>ttftotype42</i>.) <p>Since TrueType (a.k.a. Type42) font support was introduced in PostScript level 2, embedding a TTF font automatically sets &quot;langlevel&quot; to 2 (unless it was already set to a higher level). Be aware that not all printers can handle Type42 fonts. (Even PostScript level 2 printers need not support them.) Ghostscript does support Type42 fonts (when compiled with the &quot;ttfont&quot; option).</p> </dd>
</dl>
<p><i>need_resource</i></p>

<pre>  $ps-&gt;need_resource( $type, @resources )
</pre>
<p>This adds resources to the DocumentNeededResources comment. $type is one of &quot;encoding&quot;, &quot;file&quot;, &quot;font&quot;, &quot;form&quot;, &quot;pattern&quot;, or &quot;procset&quot; (case sensitive).</p>
<p>Any number of resources (of a single type) may be added in one call. For most types, $resource[N] is just the resource name. But for &quot;procset&quot;, each element of @resources should be an arrayref of 3 elements: &quot;[$name, $version, $revision]&quot;. Names that contain special characters such as spaces will be quoted automatically.</p>
<p>If &quot;need_resource&quot; is never called for the &quot;font&quot; type (and &quot;need_fonts&quot; is not used), it assumes the document requires all 13 of the standard PostScript fonts: Courier, Courier-Bold, Courier-BoldOblique, Courier-Oblique, Helvetica, Helvetica-Bold, Helvetica-BoldOblique, Helvetica-Oblique, Times-Roman, Times-Bold, Times-BoldItalic, Times-Italic, and Symbol. But this behaviour is deprecated; a document should explicitly list the fonts it requires. If you don't use any of the standard fonts, pass &quot;need_fonts =&gt; []&quot; to the constructor (or call &quot;$ps-&gt;need_resource('font')&quot;) to indicate that.</p>
<p><i>add_to_page</i></p>

<pre>  $ps-&gt;add_to_page( [$page,] $code )
</pre>
<p>This appends $code to the specified $page, which can be any page label. (Default: the current page)</p>
<p>If the specified $page does not exist, a new page is added with that label. Note that this is added on the end, not in the order you might expect. So adding &quot;vi&quot; to page set &quot;iii, iv, v, 6, 7, 8&quot; would create a new page after &quot;8&quot; not after &quot;v&quot;.</p>
<p>Examples</p>

<pre>    $ps-&gt;add_to_page( &lt;&lt;END_PAGE );
        ...PostScript building this page
    END_PAGE
    $ps-&gt;add_to_page( &quot;3&quot;, &lt;&lt;END_PAGE );
        ...PostScript building page 3
    END_PAGE
</pre>
<p>The first example adds code onto the end of the current page. The second one either adds additional code to page 3 if it exists, or starts a new one.</p>
<p><i>get_page</i></p>

<pre>  $code = $ps-&gt;get_page( [$page] )
</pre>
<p>Returns the PostScript code from the body of the page.</p>
<p><i>add_page_setup</i></p>

<pre>  $ps-&gt;add_page_setup( $code )
</pre>
<p>Appends $code to the DSC PageSetup section. Note that this is a document-global value, although the code will be repeated on each page.</p>
<p>Also note that any settings defined here will be active for each page separately. Use &quot;add_setup&quot; if you want to carry settings from one page to another.</p>
<p><i>get_page_setup</i></p>

<pre>  $setup = $ps-&gt;get_page_setup
</pre>
<p>Returns the contents of the DSC PageSetup section, if any. Note that this is a document-global value, although the code will be repeated on each page.</p>
<p><i>add_page_trailer</i></p>

<pre>  $ps-&gt;add_page_trailer( $code )
</pre>
<p>Appends $code to the DSC PageTrailer section. Note that this is a document-global value, although the code will be repeated on each page.</p>
<p>Code added here is output after each page. It may refer to settings made during &quot;add_page_setup&quot; or &quot;add_to_page&quot;.</p>
<p><i>get_page_trailer</i></p>

<pre>  $code = $ps-&gt;get_page_trailer
</pre>
<p>Returns the contents of the DSC PageTrailer section, if any. Note that this is a document-global value, although the code will be repeated on each page.</p>
<p><i>add_preview</i></p>

<pre>  $ps-&gt;add_preview( $width, $height, $depth, $lines, $preview )
</pre>
<p>Sets the EPSI format preview for this document - an ASCII representation of a bitmap. Only EPS files should have a preview, but that is not enforced. If an EPS file has a preview it becomes an EPSI file rather than EPSF.</p>
<p><i>get_preview</i></p>

<pre>  $preview = $ps-&gt;get_preview
</pre>
<p>Returns the EPSI preview of the document, if any, including the %%BeginPreview and %%EndPreview comments.</p>
<p><i>add_procset</i></p>

<pre>  $ps-&gt;add_procset( $name, $code, [$version, [$revision]] )
</pre>
<p>(v2.20) Add a ProcSet containing user defined functions to the PostScript prolog. $name is an arbitrary identifier of this resource. $code is a block of PostScript code, usually from a 'here' document. If the document already contains ProcSet $name (as reported by &quot;has_procset&quot;, then &quot;add_procset&quot; does nothing.</p>
<p>$version is a real number, and $revision is an unsigned integer. They both default to 0. PostScript::File does not make any use of these, but a PostScript document manager may assume that a procset with a higher revision number may be substituted for a procset with the same name and version but a lower revision.</p>
<p>Returns true if the ProcSet was added, or false if it already existed.</p>
<p>Example</p>

<pre>    $ps-&gt;add_procset( &quot;My_Functions&quot;, &lt;&lt;END_FUNCTIONS );
        % PostScript code can be freely indented
        % as leading spaces and blank lines
        % (and comments, if desired) are stripped
        % foo does this...
        /foo {
            ... definition of foo
        } bind def
        % bar does that...
        /bar {
            ... definition of bar
        } bind def
    END_FUNCTIONS
</pre>
<p>Note that &quot;get_procsets&quot; (in common with the others) will return <i>all</i> user defined functions possibly including those added by other classes.</p>
<p><i>has_procset</i></p>

<pre>  $exists = $ps-&gt;has_procset( $name )
</pre>
<p>(v2.20) This returns true if $name has already been included in the file. The name should be identical to that given to &quot;add_procset&quot;.</p>
<p><i>get_procsets</i></p>

<pre>  $code = $ps-&gt;get_procsets
</pre>
<p>(v2.20) Return all the procsets defined in this document.</p>
<p><i>add_resource</i></p>

<pre>  $ps-&gt;add_resource( $type, $name, $params, $resource )
</pre>
<dl> 
<dt>$type</dt> 
<dd>A string indicating the DSC type of the resource. It should be one of &quot;Document&quot;, &quot;Feature&quot;, &quot;encoding&quot;, &quot;file&quot;, &quot;font&quot;, &quot;form&quot;, or &quot;pattern&quot; (case sensitive).</dd> 
<dt>$name</dt> 
<dd>An arbitrary identifier of this resource. (For a Font, it must be the PostScript name of the font, without a leading slash.)</dd> 
<dt>$params</dt> 
<dd>Some resource types require parameters. See the Adobe documentation for details.</dd> 
<dt>$resource</dt> 
<dd>A string containing the PostScript code. Probably best provided a 'here' document.</dd>
</dl>
<p>Use this to add fonts or images (although you may prefer &quot;embed_font&quot; or &quot;embed_document&quot;). &quot;add_procset&quot; is provided for functions.</p>
<p>Example</p>

<pre>    $ps-&gt;add_resource( &quot;File&quot;, &quot;My_File1&quot;,
                       &quot;&quot;, &lt;&lt;END_FILE1 );
        ...PostScript resource definition
    END_FILE1
</pre>
<p><i>get_resources</i></p>

<pre>  $resources = $ps-&gt;get_resources
</pre>
<p>Returns all resources provided by this document. This does not include procsets.</p>
<p><i>add_setup</i></p>

<pre> $ps-&gt;add_setup( $code )
</pre>
<p>This appends $code to the DSC Setup section. Use this for &quot;setpagedevice&quot;, &quot;statusdict&quot; or other settings that initialize the device or document.</p>
<p><i>get_setup</i></p>

<pre>  $setup = $ps-&gt;get_setup
</pre>
<p>Returns the contents of the DSC Setup section, if any.</p>
<p><i>add_trailer</i></p>

<pre>  $ps-&gt;add_trailer( $code )
</pre>
<p>Appends $code to the document's DSC Trailer section. Use this for any tidying up after all the pages are output.</p>
<p><i>get_trailer</i></p>

<pre>  $code = $ps-&gt;get_trailer
</pre>
<p>Returns the contents of the document's DSC Trailer section, if any.</p>
<p><i>use_functions</i></p>

<pre>  $ps-&gt;use_functions( @function_names )
</pre>
<p>This requests that the PostScript functions listed in @function_names be included in this document. See PostScript::File::Functions for a list of available functions.</p> <h3>Text Processing Methods</h3>
<p><i>convert_hyphens</i></p>

<pre>  $converted_text = $ps-&gt;convert_hyphens( $text )
</pre>
<p>Converts any HYPHEN-MINUS (U+002D) characters in $text to either HYPHEN (U+2010) or MINUS SIGN (U+2212) according to the rules described in &quot;Hyphens and Minus Signs&quot;. This has the side-effect of setting the UTF-8 flag on $converted_text.</p>
<p>If $text does not have the UTF-8 flag set, it is assumed to be in the document's character encoding.</p>
<p>If $text does not contain any HYPHEN-MINUS characters, it is returned as-is.</p>
<p><i>decode_text</i></p>

<pre>  $text = $ps-&gt;decode_text( $encoded_text, [$preserve_minus] )
</pre>
<p>This is the inverse of &quot;encode_text&quot;. It converts $encoded_text from the document's character encoding into Unicode. If $encoded_text already has the UTF-8 flag set, or the document is not using character translation, then it returns $encoded_text as-is.</p>
<p>If the optional argument $preserve_minus is true (and $encoded_text is not being returned as-is), then any HYPHEN-MINUS (U+002D) characters in $encoded_text are decoded as MINUS SIGN (U+2212). This ensures that &quot;encode_text&quot; will treat them as minus signs instead of hyphens.</p>
<p><i>encode_text</i></p>

<pre>  $encoded_text = $ps-&gt;encode_text( $text )
</pre>
<p>This returns $text converted to the document's character encoding. If $text does not have the UTF-8 flag set, or the document is not using character translation, then it returns $text as-is.</p>
<p><i>pstr</i></p>

<pre>  $code = $ps-&gt;pstr( $string, [$nowrap] )
  $code = PostScript::File-&gt;pstr( $string, [$nowrap] )
  $code = pstr( $string )
</pre>
<p>Converts the string to a PostScript string literal. If the result is more than 240 characters, it will be broken into multiple lines. (A PostScript file should not contain lines with more than 255 characters.)</p>
<p>When called as a class or object method, you can pass a second parameter $nowrap. If this optional parameter is true, then the string will not be wrapped, no matter how long it is.</p>
<p>When called as an object method, &quot;pstr&quot; will do automatic hyphen-minus translation if &quot;auto_hyphen&quot; is true. This has the side-effect of setting the UTF-8 flag on the returned string. (If the UTF-8 flag was not set on the input string, it will be decoded using the document's character set.) See &quot;Hyphens and Minus Signs&quot;. For this reason, &quot;pstr&quot; should normally be called as an object method.</p>
<p><i>strip (method)</i></p>

<pre>  $ps-&gt;strip( $code )
  $ps-&gt;strip( $strip =&gt; @code )
</pre>
<p>The &quot;strip&quot; method filters PostScript code according to the value of $strip, which can be any valid value for the strip attribute. The code is modified in-place; there is no return value. If $code is &quot;undef&quot;, it is left unchanged.</p>
<p>When called with a single argument, strips $code according to the current value of the &quot;strip&quot; attribute.</p> <h2>SUBROUTINES</h2> <h3>array_as_string</h3>
<pre>  $code = array_as_string( @array )
</pre>
<p>Converts a Perl array to a PostScript array literal. The array elements are used as-is. If you want an array of strings, you should do something like:</p>

<pre>  $code = array_as_string( map { $ps-&gt;pstr($_) } @array )
</pre> <h3>check_file</h3>
<pre>  $pathname = check_file( $file, [$dir, [$create]] )
</pre>
<dl> 
<dt>$file</dt> 
<dd>An optional fully qualified path-and-file or a simple file name. If omitted or the empty string, the special file &quot;File::Spec-&gt;devnull&quot; is returned.</dd> 
<dt>$dir</dt> 
<dd>An optional directory path. If defined (and $file is not already an absolute path), it is prepended to $file.</dd> 
<dt>$create</dt> 
<dd>If true, create the file if it doesn't exist already. (Default: false)</dd>
</dl>
<p>This converts a filename and optional directory to an absolute path, and then creates any directories that don't already exist. Any leading &quot;~&quot; is expanded to the user's home directory using &quot;check_tilde&quot;.</p>
<p>If $create is true, and $pathname does not exist, it is created as an empty file.</p>
<p>File::Spec is used throughout so file access should be portable.</p> <h3>check_tilde</h3>
<pre>  $expanded_path = check_tilde( $path )
</pre>
<p>Expands a leading &quot;~&quot; or &quot;~user&quot; in $path to the home directory.</p> <h3>incpage_label</h3>
<pre>  $next_label = incpage_label( $label )
</pre>
<p>This function applies Perl's autoincrement operator to $label and returns the result. (This means that the magic string autoincrement applies to values that match &quot;/^[a-zA-Z]*[0-9]*\z/&quot;.)</p>
<p>This function is the default value of the &quot;incpage_handler&quot; attribute.</p> <h3>incpage_roman</h3>
<pre>  $next_label = incpage_roman( $label )
</pre>
<p>This function increments lower case Roman numerals. $label must be a value between &quot;i&quot; and &quot;xxxviii&quot; (1 to 38), and $next_label will be &quot;ii&quot; to &quot;xxxix&quot; (2 to 39). That should be quite enough for numbering the odd preface.</p>
<p>This function is normally used as the value of the &quot;incpage_handler&quot; attribute:</p>

<pre>  $ps-&gt;set_incpage_handler( \&amp;PostScript::File::incpage_roman )
</pre> <h3>quote_text</h3>
<pre>  $quoted = quote_text( $string )
  $quoted = PostScript::File-&gt;quote_text( $string )
  $quoted = $ps-&gt;quote_text( $string )
</pre>
<p>Quotes the string if it contains special characters, making it suitable for a DSC comment. Strings without special characters are returned unchanged.</p>
<p>This may also be called as a class or object method, but it does not do hyphen-minus translation, even if &quot;auto_hyphen&quot; is true.</p> <h3>str</h3>
<pre>  $code = str( $value )
</pre>
<p>If $value is an arrayref, returns &quot;array_as_string(@$value)&quot;. Otherwise, returns $value as-is. This function was designed to simplify passing colors to the PostScript function &quot;setColor&quot; in PostScript::File::Functions, which expects either an RGB array or a greyscale decimal.</p> <h2>POSTSCRIPT DEBUGGING SUPPORT</h2>
<p>This section documents the PostScript functions which provide debugging output. Please note that any clipping or bounding boxes will also hide the debugging output which by default starts at the top left of the page. Typical &quot;new&quot; options required for debugging would include the following.</p>

<pre>    $ps = PostScript::File-&gt;new (
            errors =&gt; &quot;page&quot;,
            debug =&gt; 2,
            clipcmd =&gt; &quot;stroke&quot; );
</pre>
<p>The debugging output is printed on the page being drawn. In practice this works fine, especially as it is possible to move the output around. Where the text appears is controlled by a number of PostScript variables, most of which may also be given as options to &quot;new&quot;.</p>
<p>The main controller is &quot;db_active&quot; which needs to be non-zero for any output to be seen. It might be useful to set this to 0 in &quot;new&quot;, then at some point in your code enable it. Remember that the &quot;debugdict&quot; dictionary needs to be selected in order for any of its variables to be changed. This is better done with &quot;db_on&quot; but it illustrates the point.</p>

<pre>    /debugdict begin
        /db_active 1 def
    end
    (this will now show) db_show
</pre>
<p>At any time, the next output will appear at &quot;db_xpos&quot; and &quot;db_ypos&quot;. These can of course be set directly. However, after most prints, the equivalent of a 'newline' is executed. It moves down &quot;db_fontsize&quot; and left to &quot;db_xpos&quot;. If, however, that would take it below &quot;db_ybase&quot;, &quot;db_ypos&quot; is reset to &quot;db_ytop&quot; and the x coordinate will have &quot;db_xgap&quot; added to it, starting a new column.</p>
<p>The positioning of the debug output is changed by setting &quot;db_xpos&quot; and &quot;db_ytop&quot; to the top left starting position, with &quot;db_ybase&quot; guarding the bottom. Extending to the right is controlled by not printing too much! Judicious use of &quot;db_active&quot; can help there.</p> <h3>PostScript functions</h3>
<p><i>x0 y0 x1 y1 </i><b><i>cliptobox</i></b><i></i></p>
<p>This function is only available if 'clipping' is set. By calling the Perl method &quot;draw_bounding_box&quot; (and resetting with &quot;clip_bounding_box&quot;) it is possible to use this to identify areas on the page.</p>

<pre>    $ps-&gt;draw_bounding_box();
    $ps-&gt;add_to_page( &lt;&lt;END_CODE );
        ...
        my_l my_b my_r my_t cliptobox
        ...
    END_CODE
    $ps-&gt;clip_bounding_box();
</pre>
<p><i>msg </i><b><i>report_error</i></b><i></i></p>
<p>If 'errors' is enabled, this call allows you to report a fatal error from within your PostScript code. It expects a string on the stack and it does not return.</p>
<p>All the &quot;db_&quot; variables (including function names) are defined within their own dictionary (&quot;debugdict&quot;). But this can be ignored by all calls originating from within code passed to &quot;add_to_page&quot; (usually including &quot;add_procset&quot; code) as the dictionary is automatically put on the stack before each page and taken off as each finishes.</p>
<p><i>any </i><b><i>db_show</i></b><i></i></p>
<p>The workhorse of the system. This takes the item off the top of the stack and outputs a string representation of it. So you can call it on numbers or strings and it will show them. Arrays are printed using &quot;db_array&quot; and marks are shown as '--mark--'.</p>
<p><i>n msg </i><b><i>db_nshow</i></b><i></i></p>
<p>This shows top &quot;n&quot; items on the stack. It requires a number and a string on the stack, which it removes. It prints out &quot;msg&quot; then the top &quot;n&quot; items on the stack, assuming there are that many. It can be used to do a labelled stack dump. Note that if &quot;new&quot; was given the option &quot;debug =&quot; 2&gt;, There will always be a '--mark--' entry at the base of the stack. See &quot;debug&quot;.</p>

<pre>    count (at this point) db_nshow
</pre>
<p><i></i><b><i>db_stack</i></b><i></i></p>
<p>Prints out the contents of the stack. No stack requirements.</p>
<p>The stack contents is printed top first, the last item printed is the lowest one inspected.</p>
<p><i>array </i><b><i>db_print</i></b><i></i></p>
<p>The closest this module has to a print statement. It takes an array of strings and/or numbers off the top of the stack and prints them with a space in between each item.</p>

<pre>    [ (myvar1=) myvar1 (str2=) str2 ] db_print
</pre>
<p>will print something like the following.</p>

<pre>    myvar= 23.4 str2= abc
</pre>
<p>When printing something from the stack you need to take into account the array-building items, too. In the next example, at the point '2 index' fetches 111, the stack holds '222 111 [ (top=)' but 'index' requires 5 to get at 222 because the stack now holds '222 111 [ (top=) 111 (next=)'.</p>

<pre>    222 111
    [ (top=) 2 index (next=) 5 index ] db_print
</pre>
<p>will output this.</p>

<pre>    top= 111 next= 222
</pre>
<p>It is important that the output does not exceed the string buffer size. The default is 256, but it can be changed by giving &quot;new&quot; the option &quot;bufsize&quot;.</p>
<p><i>x y msg </i><b><i>db_point</i></b><i></i></p>
<p>It is common to have coordinates as the top two items on the stack. This call inspects them. It pops the message off the stack, leaving x and y in place, then prints all three.</p>

<pre>    450 666
    (starting point=) db_print
    moveto
</pre>
<p>would produce:</p>

<pre>    starting point= ( 450 , 666 )
</pre>
<p><i>array </i><b><i>db_array</i></b><i></i></p>
<p>Like &quot;db_print&quot; but the array is printed enclosed within square brackets.</p>
<p><i>var </i><b><i>db_where</i></b><i></i></p>
<p>A 'where' search is made to find the dictionary containing &quot;var&quot;. The messages 'found' or 'not found' are output accordingly. Of course, &quot;var&quot; should be quoted with '/' to put the name on the stack, otherwise it will either be executed or force an error.</p>
<p><i></i><b><i>db_newcol</i></b><i></i></p>
<p>Starts the next debugging column. No stack requirements.</p>
<p><i></i><b><i>db_on</i></b><i></i></p>
<p>Enable debug output</p>
<p><i></i><b><i>db_off</i></b><i></i></p>
<p>Disable debug output</p>
<p><i></i><b><i>db_down</i></b><i></i></p>
<p>Does a 'carriage-return, line-feed'. No stack requirements.</p>
<p><i></i><b><i>db_indent</i></b><i></i></p>
<p>Moves output right by &quot;db_xtab&quot;. No stack requirements. Useful for indenting output within loops.</p>
<p><i></i><b><i>db_unindent</i></b><i></i></p>
<p>Moves output left by &quot;db_xtab&quot;. No stack requirements.</p> <h2>EXPORTS</h2>
<p>No functions are exported by default. All the functions listed in &quot;SUBROUTINES&quot; may be exported by request.</p>
<p>In addition, the &quot;pstr&quot; method may be exported as a subroutine, but this usage is deprecated.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>When making EPS files, the landscape transformation throws the coordinates off. To work around this, avoid the landscape flag and set width and height differently.</p>
<p>Most of these functions have only had a couple of tests, so please feel free to report all you find.</p> <h2>AUTHOR</h2>
<p>Chris Willmot &quot;&lt;chris AT willmot.co.uk&gt;&quot;</p>
<p>Thanks to Johan Vromans for the ISOLatin1Encoding.</p>
<p>As of September 2009, PostScript::File is now being maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;.</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-PostScript-File AT rt.cpan.org&gt;&quot;, or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=PostScript-File&gt;</p>
<p>You can follow or contribute to PostScript::File's development at &lt;https://github.com/madsen/postscript-file&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002, 2003 Christopher P Willmot. All rights reserved.</p>
<p>Copyright 2015 Christopher J. Madsen. All rights reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>SEE ALSO</h2>
<p><i>PostScript Language Document Structuring Conventions Specification</i> <i>Version 3.0</i> and <i>Encapsulated PostScript File Format Specification</i> <i>Version 3.0</i> published by Adobe, 1992. &lt;http://partners.adobe.com/asn/developer/technotes/postscript.html&gt;</p>
<p>PostScript::Convert, for PDF or PNG output.</p>
<p>PostScript::Calendar, for creating monthly calendars.</p>
<p>PostScript::Report, for creating tabular reports.</p>
<p>PostScript::ScheduleGrid, for printing schedules in a grid format.</p>
<p>PostScript::ScheduleGrid::XMLTV, for printing TV listings in a grid format.</p>
<p>PostScript::Graph::Paper, PostScript::Graph::Style, PostScript::Graph::Key, PostScript::Graph::XY, PostScript::Graph::Bar, PostScript::Graph::Stock.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
