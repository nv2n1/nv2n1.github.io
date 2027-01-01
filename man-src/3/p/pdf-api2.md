---
title: "PDF::API2(3)"
name: "pdf-api2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2/"
description: "PDF::API2 – Create, modify, and examine PDF files"
---

<p>PDF::API2 – Create, modify, and examine PDF files</p> <h2>SYNOPSIS</h2>
<pre><code>    use PDF::API2;
    # Create a blank PDF file
    $pdf = PDF::API2-&gt;new();
    # Open an existing PDF file
    $pdf = PDF::API2-&gt;open('some.pdf');
    # Add a blank page
    $page = $pdf-&gt;page();
    # Retrieve an existing page
    $page = $pdf-&gt;open_page($page_number);
    # Set the page size
    $page-&gt;size('Letter');
    # Add a built-in font to the PDF
    $font = $pdf-&gt;font('Helvetica-Bold');
    # Add an external TrueType font to the PDF
    $font = $pdf-&gt;font('/path/to/font.ttf');
    # Add some text to the page
    $text = $page-&gt;text();
    $text-&gt;font($font, 20);
    $text-&gt;position(200, 700);
    $text-&gt;text('Hello World!');
    # Save the PDF
    $pdf-&gt;save('/path/to/new.pdf');</code></pre><h2>INPUT/OUTPUT METHODS</h2> <h3>new</h3>
<pre>    my $pdf = PDF::API2-&gt;new(%options);
</pre>
<p>Create a new PDF.</p>
<p>The following options are available:</p>
<ul> <li>file <p>If you will be saving the PDF to disk and already know the filename, you can include it here to open the file for writing immediately. &quot;file&quot; may also be a filehandle.</p> </li> <li>compress <p>By default, most of the PDF will be compressed to save space. To turn this off (generally only useful for testing or debugging), set &quot;compress&quot; to 0.</p> </li>
</ul> <h3>open</h3>
<pre>    my $pdf = PDF::API2-&gt;open('/path/to/file.pdf', %options);
</pre>
<p>Open an existing PDF file.</p>
<p>The following option is available:</p>
<dl> 
<dt>•</dt> 
<dd>compress <p>By default, most of the PDF will be compressed to save space. To turn this off (generally only useful for testing or debugging), set &quot;compress&quot; to 0.</p> </dd>
</dl> <h3>save</h3>
<pre>    $pdf-&gt;save('/path/to/file.pdf');
</pre>
<p>Write the PDF to disk and close the file. A filename is optional if one was specified while opening or creating the PDF.</p>
<p>As a side effect, the document structure is removed from memory when the file is saved, so it will no longer be usable.</p> <h3>close</h3>
<pre>    $pdf-&gt;close();
</pre>
<p>Close an open file (if relevant) and remove the object structure from memory.</p>
<p>PDF::API2 contains circular references, so this call is necessary in long-running processes to keep from running out of memory.</p>
<p>This will be called automatically when you save or stringify a PDF. You should only need to call it explicitly if you are reading PDF files and not writing them.</p> <h3>from_string</h3>
<pre>    my $pdf = PDF::API2-&gt;from_string($pdf_string, %options);
</pre>
<p>Read a PDF document contained in a string.</p>
<p>The following option is available:</p>
<dl> 
<dt>•</dt> 
<dd>compress <p>By default, most of the PDF will be compressed to save space. To turn this off (generally only useful for testing or debugging), set &quot;compress&quot; to 0.</p> </dd>
</dl> <h3>to_string</h3>
<pre>    my $string = $pdf-&gt;to_string();
</pre>
<p>Return the PDF document as a string.</p>
<p>As a side effect, the document structure is removed from memory when the string is created, so it will no longer be usable.</p> <h2>METADATA METHODS</h2> <h3>title</h3>
<pre>    $title = $pdf-&gt;title();
    $pdf = $pdf-&gt;title($title);
</pre>
<p>Get/set/clear the document's title.</p> <h3>author</h3>
<pre>    $author = $pdf-&gt;author();
    $pdf = $pdf-&gt;author($author);
</pre>
<p>Get/set/clear the name of the person who created the document.</p> <h3>subject</h3>
<pre>    $subject = $pdf-&gt;subject();
    $pdf = $pdf-&gt;subject($subject);
</pre>
<p>Get/set/clear the subject of the document.</p> <h3>keywords</h3>
<pre>    $keywords = $pdf-&gt;keywords();
    $pdf = $pdf-&gt;keywords($keywords);
</pre>
<p>Get/set/clear a space-separated string of keywords associated with the document.</p> <h3>creator</h3>
<pre>    $creator = $pdf-&gt;creator();
    $pdf = $pdf-&gt;creator($creator);
</pre>
<p>Get/set/clear the name of the product that created the document prior to its conversion to PDF.</p> <h3>producer</h3>
<pre>    $producer = $pdf-&gt;producer();
    $pdf = $pdf-&gt;producer($producer);
</pre>
<p>Get/set/clear the name of the product that converted the original document to PDF.</p>
<p>PDF::API2 fills in this field when creating a PDF.</p> <h3>created</h3>
<pre>    $date = $pdf-&gt;created();
    $pdf = $pdf-&gt;created($date);
</pre>
<p>Get/set/clear the document's creation date.</p>
<p>The date format is &quot;D:YYYYMMDDHHmmSSOHH'mm&quot;, where &quot;D:&quot; is a static prefix identifying the string as a PDF date. The date may be truncated at any point after the year. &quot;O&quot; is one of &quot;+&quot;, &quot;-&quot;, or &quot;Z&quot;, with the following &quot;HH'mm&quot; representing an offset from UTC.</p>
<p>When setting the date, &quot;D:&quot; will be prepended automatically if omitted.</p> <h3>modified</h3>
<pre>    $date = $pdf-&gt;modified();
    $pdf = $pdf-&gt;modified($date);
</pre>
<p>Get/set/clear the document's modification date. The date format is as described in &quot;created&quot; above.</p> <h3>info_metadata</h3>
<pre>    # Get all keys and values
    %info = $pdf-&gt;info_metadata();
    # Get the value of one key
    $value = $pdf-&gt;info_metadata($key);
    # Set the value of one key
    $pdf = $pdf-&gt;info_metadata($key, $value);
</pre>
<p>Get/set/clear a key in the document's information dictionary. The standard keys (title, author, etc.) have their own accessors, so this is primarily intended for interacting with custom metadata.</p>
<p>Pass &quot;undef&quot; as the value in order to remove the key from the dictionary.</p> <h3>xml_metadata</h3>
<pre>    $xml = $pdf-&gt;xml_metadata();
    $pdf = $pdf-&gt;xml_metadata($xml);
</pre>
<p>Get/set the document's XML metadata stream.</p> <h3>version</h3>
<pre>    $version = $pdf-&gt;version($new_version);
</pre>
<p>Get/set the PDF version (e.g. 1.4).</p> <h3>is_encrypted</h3>
<pre>    $boolean = $pdf-&gt;is_encrypted();
</pre>
<p>Returns true if the opened PDF is encrypted.</p> <h2>INTERACTIVE FEATURE METHODS</h2> <h3>outline</h3>
<pre>    $outline = $pdf-&gt;outline();
</pre>
<p>Creates (if needed) and returns the document's outline tree, which is also known as its bookmarks or the table of contents, depending on the PDF reader.</p>
<p>To examine or modify the outline tree, see PDF::API2::Outline.</p> <h3>open_action</h3>
<pre>    $pdf = $pdf-&gt;open_action($page, $location, @args);
</pre>
<p>Set the destination in the PDF that should be displayed when the document is opened.</p>
<p>$page may be either a page number or a page object. The other parameters are as described in PDF::API2::NamedDestination.</p> <h3>page_layout</h3>
<pre>    $layout = $pdf-&gt;page_layout();
    $pdf = $pdf-&gt;page_layout($layout);
</pre>
<p>Get/set the page layout that should be used when the PDF is opened.</p>
<p>$layout is one of the following:</p>
<ul> <li>single_page (or undef) <p>Display one page at a time.</p> </li> <li>one_column <p>Display the pages in one column (a.k.a. continuous).</p> </li> <li>two_column_left <p>Display the pages in two columns, with odd-numbered pages on the left.</p> </li> <li>two_column_right <p>Display the pages in two columns, with odd-numbered pages on the right.</p> </li> <li>two_page_left <p>Display two pages at a time, with odd-numbered pages on the left.</p> </li> <li>two_page_right <p>Display two pages at a time, with odd-numbered pages on the right.</p> </li>
</ul> <h3>page_mode</h3>
<pre>    # Get
    $mode = $pdf-&gt;page_mode();
    # Set
    $pdf = $pdf-&gt;page_mode($mode);
</pre>
<p>Get/set the page mode, which describes how the PDF should be displayed when opened.</p>
<p>$mode is one of the following:</p>
<ul> <li>none (or undef) <p>Neither outlines nor thumbnails should be displayed.</p> </li> <li>outlines <p>Show the document outline.</p> </li> <li>thumbnails <p>Show the page thumbnails.</p> </li> <li>full_screen <p>Open in full-screen mode, with no menu bar, window controls, or any other window visible.</p> </li> <li>optional_content <p>Show the optional content group panel.</p> </li> <li>attachments <p>Show the attachments panel.</p> </li>
</ul> <h3>viewer_preferences</h3>
<pre>    # Get
    %preferences = $pdf-&gt;viewer_preferences();
    # Set
    $pdf = $pdf-&gt;viewer_preferences(%preferences);
</pre>
<p>Get or set PDF viewer preferences, as described in PDF::API2::ViewerPreferences.</p> <h2>PAGE METHODS</h2> <h3>page</h3>
<pre>     # Add a page to the end of the document
     $page = $pdf-&gt;page();
     # Insert a page before the specified page number
     $page = $pdf-&gt;page($page_number);
</pre>
<p>Returns a new page object. By default, the page is added to the end of the document. If you include an existing page number, the new page will be inserted in that position, pushing existing pages back.</p>
<p>If $page_number is -1, the new page is inserted as the second-last page; if $page_number is 0, the new page is inserted as the last page.</p> <h3>open_page</h3>
<pre>    $page = $pdf-&gt;open_page($page_number);
</pre>
<p>Returns the PDF::API2::Page object of page $page_number, if it exists.</p>
<p>If $page_number is 0 or -1, it will return the last page in the document.</p> <h3>import_page</h3>
<pre>    $page = $pdf-&gt;import_page($source_pdf, $source_page_num, $target_page_num);
</pre>
<p>Imports a page from $source_pdf and adds it to the specified position in $pdf.</p>
<p>If $source_page_num or $target_page_num is 0, -1, or unspecified, the last page in the document is used.</p>
<p><b>Note:</b> If you pass a page object instead of a page number for $target_page_num, the contents of the page will be merged into the existing page.</p>
<p><b>Example:</b></p>

<pre>    my $pdf = PDF::API2-&gt;new();
    my $source = PDF::API2-&gt;open('source.pdf');
    # Add page 2 from the source PDF as page 1 of the new PDF
    my $page = $pdf-&gt;import_page($source, 2);
    $pdf-&gt;save('sample.pdf');
</pre>
<p><b>Note:</b> You can only import a page from an existing PDF file.</p> <h3>embed_page</h3>
<pre>    $xobject = $pdf-&gt;embed_page($source_pdf, $source_page_number);
</pre>
<p>Returns a Form XObject created by extracting the specified page from a $source_pdf.</p>
<p>This is useful if you want to transpose the imported page somewhat differently onto a page (e.g. two-up, four-up, etc.).</p>
<p>If $source_page_number is 0 or -1, it will return the last page in the document.</p>
<p><b>Example:</b></p>

<pre>    my $pdf = PDF::API2-&gt;new();
    my $source = PDF::API2-&gt;open('source.pdf');
    my $page = $pdf-&gt;page();
    # Import Page 2 from the source PDF
    my $object = $pdf-&gt;embed_page($source, 2);
    # Add it to the new PDF's first page at 1/2 scale
    my ($x, $y) = (0, 0);
    $page-&gt;object($object, $x, $y, 0.5);
    $pdf-&gt;save('sample.pdf');
</pre>
<p><b>Note:</b> You can only import a page from an existing PDF file.</p> <h3>page_count</h3>
<pre>    $integer = $pdf-&gt;page_count();
</pre>
<p>Return the number of pages in the document.</p> <h3>page_labels</h3>
<pre>    $pdf = $pdf-&gt;page_labels($page_number, %options);
</pre>
<p>Describes how pages should be numbered beginning at the specified page number.</p>

<pre>    # Generate a 30-page PDF
    my $pdf = PDF::API2-&gt;new();
    $pdf-&gt;page() for 1..30;
    # Number pages i to v, 1 to 20, and A-1 to A-5, respectively
    $pdf-&gt;page_labels(1, style =&gt; 'roman');
    $pdf-&gt;page_labels(6, style =&gt; 'decimal');
    $pdf-&gt;page_labels(26, style =&gt; 'decimal', prefix =&gt; 'A-');
    $pdf-&gt;save('sample.pdf');
</pre>
<p>The following options are available:</p>
<ul> <li>style <p>One of &quot;decimal&quot; (standard decimal arabic numerals), &quot;Roman&quot; (uppercase roman numerals), &quot;roman&quot; (lowercase roman numerals), &quot;Alpha&quot; (uppercase letters), or &quot;alpha&quot; (lowercase letters).</p> <p>There is no default numbering style. If omitted, the page label will be just the prefix (if set) or an empty string.</p> </li> <li>prefix <p>The label prefix for pages in this range.</p> </li> <li>start <p>An integer (default: 1) representing the first value to be used in this page range.</p> </li>
</ul> <h3>default_page_size</h3>
<pre>    # Set
    $pdf-&gt;default_page_size($size);
    # Get
    @rectangle = $pdf-&gt;default_page_size()
</pre>
<p>Set the default physical size for pages in the PDF. If called without arguments, return the coordinates of the rectangle describing the default physical page size.</p>
<p>See &quot;Page Sizes&quot; in PDF::API2::Page for possible values.</p> <h3>default_page_boundaries</h3>
<pre>    # Set
    $pdf-&gt;default_page_boundaries(%boundaries);
    # Get
    %boundaries = $pdf-&gt;default_page_boundaries();
</pre>
<p>Set default prepress page boundaries for pages in the PDF. If called without arguments, returns the coordinates of the rectangles describing each of the supported page boundaries.</p>
<p>See the equivalent &quot;page_boundaries&quot; method in PDF::API2::Page for details.</p> <h2>FONT METHODS</h2> <h3>font</h3>
<pre>    my $font = $pdf-&gt;font($name, %options)
</pre>
<p>Add a font to the PDF. Returns the font object, to be used by PDF::API2::Content.</p>
<p>The font $name is either the name of one of the standard 14 fonts (e.g. Helvetica), a &quot;Font::TTF::Font&quot; object, or the path to a font file.</p>

<pre>    my $pdf = PDF::API2-&gt;new();
    my $font1 = $pdf-&gt;font('Helvetica-Bold');
    my $font2 = $pdf-&gt;font('/path/to/ComicSans.ttf');
    my $page = $pdf-&gt;page();
    my $content = $page-&gt;text();
    $content-&gt;position(1 * 72, 9 * 72);
    $content-&gt;font($font1, 24);
    $content-&gt;text('Hello, World!');
    $content-&gt;position(0, -36);
    $content-&gt;font($font2, 12);
    $content-&gt;text('This is some sample text.');
    $pdf-&gt;save('sample.pdf');
</pre>
<p>The path can be omitted if the font file is in the current directory or one of the directories returned by &quot;font_path&quot;.</p>
<p>TrueType (ttf/otf), Adobe PostScript Type 1 (pfa/pfb), and Adobe Glyph Bitmap Distribution Format (bdf) fonts are supported.</p>
<p>The following %options are available:</p>
<ul> <li>format <p>The font format is normally detected automatically based on the file's extension. If you're using a font with an atypical extension, you can set &quot;format&quot; to one of &quot;truetype&quot; (TrueType or OpenType), &quot;type1&quot; (PostScript Type 1), or &quot;bitmap&quot; (Adobe Bitmap).</p> </li> <li>kerning <p>Kerning (automatic adjustment of space between pairs of characters) is enabled by default if the font includes this information. Set this option to false to disable.</p> </li> <li>afm_file (PostScript Type 1 fonts only) <p>Specifies the location of the font metrics file.</p> </li> <li>pfm_file (PostScript Type 1 fonts only) <p>Specifies the location of the printer font metrics file. This option overrides the -encode option.</p> </li> <li>embed (TrueType fonts only) <p>Fonts are embedded in the PDF by default, which is required to ensure that they can be viewed properly on a device that doesn't have the font installed. Set this option to false to prevent the font from being embedded.</p> </li>
</ul> <h3>synthetic_font</h3>
<pre>    $font = $pdf-&gt;synthetic_font($base_font, %options)
</pre>
<p>Creates and returns a new synthetic font object. See PDF::API2::Resource::Font::SynFont for details.</p> <h3>standard_fonts</h3>
<pre>    @names = $pdf-&gt;standard_fonts()
</pre>
<p>Returns the names of the 14 standard (built-in) fonts. See PDF::API2::Resource::Font::CoreFont for details.</p> <h3>is_standard_font</h3>
<pre>    $boolean = PDF::API2-&gt;is_standard_font($name);
</pre>
<p>Returns true if $name is an exact, case-sensitive match for one of the standard font names.</p> <h3>font_path</h3>
<pre>    @directories = PDF::API2-&gt;font_path()
</pre>
<p>Return the list of directories that will be searched (in order) in addition to the current directory when you add a font to a PDF without including the full path to the font file.</p> <h3>add_to_font_path</h3>
<pre>    @directories = PDF::API2-&gt;add_to_font_path('/my/fonts', '/path/to/fonts');
</pre>
<p>Add one or more directories to the list of paths to be searched for font files.</p>
<p>Returns the font search path.</p> <h3>set_font_path</h3>
<pre>    @directories = PDF::API2-&gt;set_font_path('/my/fonts', '/path/to/fonts');
</pre>
<p>Replace the existing font search path. This should only be necessary if you need to remove a directory from the path for some reason, or if you need to reorder the list.</p>
<p>Returns the font search path.</p> <h2>GRAPHICS METHODS</h2> <h3>image</h3>
<pre>    $object = $pdf-&gt;image($file, %options);
</pre>
<p>Import a supported image type and return an object that can be placed as part of a page's content:</p>

<pre>    my $pdf = PDF::API2-&gt;new();
    my $page = $pdf-&gt;page();
    my $image = $pdf-&gt;image('/path/to/image.jpg');
    $page-&gt;object($image, 100, 100);
    $pdf-&gt;save('sample.pdf');
</pre>
<p>$file may be either a file name, a filehandle, or a GD::Image object.</p>
<p>See &quot;object&quot; in PDF::API2::Content for details about placing images on a page once they're imported.</p>
<p>The image format is normally detected automatically based on the file's extension. If passed a filehandle, image formats GIF, JPEG, and PNG will be detected based on the file's header.</p>
<p>If the file has an atypical extension or the filehandle is for a different kind of image, you can set the &quot;format&quot; option to one of the supported types: &quot;gif&quot;, &quot;jpeg&quot;, &quot;png&quot;, &quot;pnm&quot;, or &quot;tiff&quot;.</p>
<p>Note: PNG images that include an alpha (transparency) channel go through a relatively slow process of splitting the image into separate RGB and alpha components as is required by images in PDFs. If you're having performance issues, install PDF::API2::XS or Image::PNG::Libpng to speed this process up by an order of magnitude; either module will be used automatically if available.</p> <h3>barcode</h3>
<pre>    $object = $pdf-&gt;barcode($format, $code, %options);
</pre>
<p>Generate and return a barcode that can be placed as part of a page's content:</p>

<pre>    my $pdf = PDF::API2-&gt;new();
    my $page = $pdf-&gt;page();
    my $barcode = $pdf-&gt;barcode('ean13', '0123456789012');
    $page-&gt;object($barcode, 100, 100);
    my $qr_code = $pdf-&gt;barcode('qr', 'http://www.example.com');
    $page-&gt;object($qr_code, 100, 300, 144 / $qr_code-&gt;width())
    $pdf-&gt;save('sample.pdf');
</pre>
<p>$format can be one of &quot;codabar&quot;, &quot;code128&quot;, &quot;code39&quot; (a.k.a. 3 of 9), &quot;ean128&quot;, &quot;ean13&quot;, &quot;itf&quot; (a.k.a. interleaved 2 of 5), or &quot;qr&quot;.</p>
<p>$code is the value to be encoded. Start and stop characters are only required when they're not static (e.g. for Codabar).</p>
<p>The following options are available:</p>
<ul> <li>bar_width <p>The width of the smallest bar or space in points (72 points = 1 inch).</p> <p>If you're following a specification that gives bar width in mils (thousandths of an inch), use this conversion: &quot;$points = $mils / 1000 * 72&quot;.</p> </li> <li>bar_height <p>The base height of the barcode in points.</p> </li> <li>bar_extend <p>If present and applicable, bars for non-printing characters (e.g. start and stop characters) will be extended downward by this many points, and printing characters will be shown below their respective bars.</p> <p>This is enabled by default for EAN-13 barcodes.</p> </li> <li>caption <p>If present, this value will be printed, centered, beneath the barcode, and should be a human-readable representation of the barcode. This option is ignored for QR codes.</p> </li> <li>font <p>A font object (created by &quot;font&quot;) that will be used to print the caption, or the printable characters when &quot;bar_extend&quot; is set.</p> <p>Helvetica will be used by default.</p> </li> <li>font_size <p>The size of the font used for printing the caption or printable characters.</p> <p>The default will be calculated based on the barcode size, if &quot;bar_extend&quot; is set, or 10 otherwise.</p> </li> <li>quiet_zone <p>A margin, in points, that will be place before the left and bottom edges of the barcode (including the caption, if present). This is used to help barcode scanners tell where the barcode begins and ends.</p> <p>The default is the width of one encoded character, or four squares for QR codes.</p> </li> <li>bar_overflow <p>Shrinks the horizontal width of bars by this amount in points to account for ink spread when printing. This option is ignored for QR codes.</p> <p>The default is 0.01 points.</p> </li> <li>color <p>Draw bars using this color, which may be any value accepted by &quot;fillcolor&quot; in PDF::API2::Content.</p> <p>The default is black.</p> </li>
</ul>
<p>QR codes have additional options for customizing the error correction level and other niche settings.</p> <h3>colorspace</h3>
<pre>    $colorspace = $pdf-&gt;colorspace($type, @arguments);
</pre>
<p>Colorspaces can be added to a PDF to either specifically control the output color on a particular device (spot colors, device colors) or to save space by limiting the available colors to a defined color palette (web-safe palette, ACT file).</p>
<p>Once added to the PDF, they can be used in place of regular hex codes or named colors:</p>

<pre>    my $pdf = PDF::API2-&gt;new();
    my $page = $pdf-&gt;page();
    my $content = $page-&gt;graphics();
    # Add colorspaces for a spot color and the web-safe color palette
    my $spot = $pdf-&gt;colorspace('spot', 'PANTONE Red 032 C', '#EF3340');
    my $web = $pdf-&gt;colorspace('web');
    # Fill using the spot color with 100% coverage
    $content-&gt;fill_color($spot, 1.0);
    # Stroke using the first color of the web-safe palette
    $content-&gt;stroke_color($web, 0);
    # Add a rectangle to the page
    $content-&gt;rectangle(100, 100, 200, 200);
    $content-&gt;paint();
    $pdf-&gt;save('sample.pdf');
</pre>
<p>The following types of colorspaces are supported</p>
<ul> <li>spot  <pre>    my $spot = $pdf-&gt;colorspace('spot', $tint, $alt_color);
    </pre> <p>Spot colors are used to instruct a device (usually a printer) to use or emulate a particular ink color ($tint) for parts of the document. An $alt_color is provided for devices (e.g. PDF viewers) that don't know how to produce the named color. It can either be an approximation of the color in RGB, CMYK, or HSV formats, or a wildly different color (e.g. 100% magenta, %0F00) to make it clear if the spot color isn't being used as expected.</p> </li> <li>web  <pre>    my $web = $pdf-&gt;colorspace('web');
    </pre> <p>The web-safe color palette is a historical collection of colors that was used when many display devices only supported 256 colors.</p> </li> <li>act  <pre>    my $act = $pdf-&gt;colorspace('act', $filename);
    </pre> <p>An Adobe Color Table (ACT) file provides a custom palette of colors that can be referenced by PDF graphics and text drawing commands.</p> </li> <li>device  <pre>    my $devicen = $pdf-&gt;colorspace('device', @colorspaces);
    </pre> <p>A device-specific colorspace allows for precise color output on a given device (typically a printing press), bypassing the normal color interpretation performed by raster image processors (RIPs).</p> <p>Device colorspaces are also needed if you want to blend spot colors:</p>  <pre>    my $pdf = PDF::API2-&gt;new();
    my $page = $pdf-&gt;page();
    my $content = $page-&gt;graphics();
    # Create a two-color device colorspace
    my $yellow = $pdf-&gt;colorspace('spot', 'Yellow', '%00F0');
    my $spot = $pdf-&gt;colorspace('spot', 'PANTONE Red 032 C', '#EF3340');
    my $device = $pdf-&gt;colorspace('device', $yellow, $spot);
    # Fill using a blend of 25% yellow and 75% spot color
    $content-&gt;fill_color($device, 0.25, 0.75);
    # Stroke using 100% spot color
    $content-&gt;stroke_color($device, 0, 1);
    # Add a rectangle to the page
    $content-&gt;rectangle(100, 100, 200, 200);
    $content-&gt;paint();
    $pdf-&gt;save('sample.pdf');
    </pre> </li>
</ul> <h3>egstate</h3>
<pre>    $resource = $pdf-&gt;egstate();
</pre>
<p>Creates and returns a new extended graphics state object, described in PDF::API2::Resource::ExtGState.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>Code written using PDF::API2 should continue to work unchanged for the life of most long-term-stable (LTS) server distributions. Specifically, it should continue working for versions of Perl that were released within the past five years (the typical support window for LTS releases) plus six months (allowing plenty of time for package freezes prior to release).</p>
<p>In PDF::API2, method names, options, and functionality change over time. Functionality that's documented (not just in source code comments) should continue working for the same time period of five years and six months, though deprecation warnings may be added. There may be exceptions if your code happens to rely on bugs that get fixed, including when a method in PDF::API2 is changed to more closely follow the PDF specification.</p>
<p>Occasional breaking changes may be unavoidable or deemed small enough in scope to be worth the benefit of making the change instead of keeping the old behavior. These will be noted in the Changes file as items beginning with the phrase &quot;Breaking Change&quot;.</p>
<p>Undocumented features, unreleased code, features marked as experimental, and underlying data structures may change at any time. An exception is for features that were previously released and documented, which should continue to work for the above time period after the documentation is removed.</p>
<p>Before migrating to a new LTS server version, it's recommended that you upgrade to the latest version of PDF::API2, &quot;use warnings&quot;, and check your server logs for deprecation messages after exercising your code. Once these are resolved, it should be safe to use future PDF::API2 releases during that LTS support window.</p>
<p>If your code uses a PDF::API2 method that isn't documented here, it has probably been deprecated. Search for it in the Migration section below to find its replacement.</p> <h2>MIGRATION</h2>
<p>Use this section to bring your existing code up to date with current method names and options. If you're not getting a deprecation warning, this is optional, but still recommended.</p>
<p>For example, in cases where a method was simply renamed, the old name will be set up as an alias for the new one, which can be maintained indefinitely. The main benefit of switching to the new name is to make it easier to find the appropriate documentation when you need it.</p>
<dl> 
<dt>new(-compress =&gt; 0)</dt> 
 
<dt>new(-file =&gt; $filename)</dt> 
<dd>Remove the hyphen from the option names.</dd> 
<dt><b>new()</b> with any options other than &quot;compress&quot; or &quot;file&quot;</dt> 
<dd>Replace with calls to &quot;INTERACTIVE FEATURE METHODS&quot;. See the deprecated &quot;preferences&quot; method for particular option names.</dd> 
<dt>finishobjects</dt> 
 
<dt>saveas</dt> 
 
<dt>update</dt> 
<dd>Replace with &quot;save&quot;.</dd> 
<dt>end</dt> 
 
<dt>release</dt> 
<dd>Replace with &quot;close&quot;.</dd> 
<dt>open_scalar</dt> 
 
<dt>openScalar</dt> 
<dd>Replace with &quot;from_string&quot;.</dd> 
<dt>stringify</dt> 
<dd>Replace with &quot;to_string&quot;.</dd> 
<dt>info</dt> 
<dd>Each of the hash keys now has its own accessor. See &quot;METADATA METHODS&quot;. <p>For custom keys or if you prefer to give the key names as variables (e.g. as part of a loop), use &quot;info_metadata&quot;.</p> </dd> 
<dt>infoMetaAttributes</dt> 
<dd>Use &quot;info_metadata&quot; without arguments to get a list of currently-set keys in the Info dictionary (including any custom keys). This is slightly different behavior from calling &quot;infoMetaAttributes&quot; without arguments, which always returns the standard key names and any defined custom key names, whether or not they're present in the PDF. <p>Calling &quot;infoMetaAttributes&quot; with arguments defines the list of Info keys that are supported by the deprecated &quot;info&quot; method. You can now just call &quot;info_metadata&quot; with a standard or custom key and value.</p> </dd> 
<dt>xmpMetadata</dt> 
<dd>Replace with &quot;xml_metadata&quot;. Note that, when called with an argument, &quot;xml_metadata&quot; returns the PDF object rather than the value, to line up with most other PDF::API2 accessors.</dd> 
<dt>isEncrypted</dt> 
<dd>Replace with &quot;is_encrypted&quot;.</dd> 
<dt>outlines</dt> 
<dd>Replace with &quot;outline&quot;.</dd> 
<dt>preferences</dt> 
<dd>This functionality has been split into a few methods, aligning more closely with the underlying PDF structure. See the documentation for each of the methods for revised option names.</dd>
</dl> <ul> <li>-fullscreen, -thumbs, -outlines <p>Call &quot;page_mode&quot;.</p> </li> <li>-singlepage, -onecolumn, -twocolumnleft, -twocolumnright <p>Call &quot;page_layout&quot;.</p> </li> <li>-hidetoolbar, -hidemenubar, -hidewindowui, -fitwindow, -centerwindow, -displaytitle, -righttoleft, -afterfullscreenthumbs, -afterfullscreenoutlines, -printscalingnone, -simplex, -duplexfliplongedge, -duplexflipshortedge <p>Call &quot;viewer_preferences&quot;.</p> </li> <li>-firstpage <p>Call &quot;open_action&quot;.</p> </li>
</ul> 
<dl> 
<dt>openpage</dt> 
<dd>Replace with &quot;open_page&quot;.</dd> 
<dt>importpage</dt> 
<dd>Replace with &quot;import_page&quot;.</dd> 
<dt>importPageIntoForm</dt> 
<dd>Replace with &quot;embed_page&quot;.</dd> 
<dt>pages</dt> 
<dd>Replace with &quot;page_count&quot;.</dd> 
<dt>pageLabel</dt> 
<dd>Replace with &quot;page_labels&quot;. Remove hyphens from the argument names. Add &quot;style =&gt; 'decimal'&quot; if there wasn't a &quot;-style&quot; argument.</dd> 
<dt>mediabox</dt> 
 
<dt>cropbox</dt> 
 
<dt>bleedbox</dt> 
 
<dt>trimbox</dt> 
 
<dt>artbox</dt> 
<dd>Replace with &quot;default_page_boundaries&quot;. If using page size aliases (e.g. &quot;letter&quot; or &quot;A4&quot;), check to ensure that the alias is still supported (you'll get an error if it isn't).</dd> 
<dt>synfont</dt> 
<dd>Replace with &quot;synthetic_font&quot;.</dd> 
<dt>addFontDirs</dt> 
<dd>Replace with &quot;add_to_font_path&quot;.</dd> 
<dt>corefont</dt> 
<dd>Replace with &quot;font&quot;. Note that &quot;font&quot; requires that the font name be an exact, case-sensitive match. The full list can be found in &quot;STANDARD FONTS&quot; in PDF::API2::Resource::Font::CoreFont.</dd> 
<dt>ttfont</dt> 
<dd>Replace with &quot;font&quot;. Replace &quot;-noembed =&gt; 1&quot; with &quot;embed =&gt; 0&quot;.</dd> 
<dt>bdfont</dt> 
<dd>Replace with &quot;font&quot;.</dd> 
<dt>psfont</dt> 
<dd>Replace with &quot;font&quot;. Rename options &quot;-afmfile&quot; and &quot;-pfmfile&quot; to &quot;afm_file&quot; and &quot;pfm_file&quot;. <p>Note that Adobe has announced that their products no longer support Postscript Type 1 fonts, effective early 2023. They recommend using TrueType or OpenType fonts instead.</p> </dd> 
<dt>cjkfont</dt> 
 
<dt>unifont</dt> 
<dd>These are old methods from back when Unicode was still new and poorly supported. Replace them with calls to &quot;font&quot; using a TrueType or OpenType font that has the characters you need. <p>If you're successfully using one of these two methods and feel they shouldn't be deprecated, please contact me with your use case.</p> </dd> 
<dt>image_gd</dt> 
 
<dt>image_gif</dt> 
 
<dt>image_jpeg</dt> 
 
<dt>image_png</dt> 
 
<dt>image_pnm</dt> 
 
<dt>image_tiff</dt> 
<dd>Replace with &quot;image&quot;.</dd> 
<dt>xo_code128</dt> 
 
<dt>xo_codabar</dt> 
 
<dt>xo_2of5int</dt> 
 
<dt>xo_3of9</dt> 
 
<dt>xo_ean13</dt> 
<dd>Replace with &quot;barcode&quot;. Replace arguments as follows:</dd>
</dl> <ul> <li>&quot;-color&quot;: &quot;color&quot;</li> <li>&quot;-fnsz&quot;: &quot;font_size&quot;</li> <li>&quot;-font&quot;: &quot;font&quot;</li> <li>&quot;-lmzn&quot;: &quot;bar_extend&quot;</li> <li>&quot;-ofwt&quot;: &quot;bar_overflow&quot;</li> <li>&quot;-quzn&quot;: &quot;quiet_zone&quot;</li> <li>&quot;-zone&quot;: &quot;bar_height&quot; <p>These options are simple renames.</p> </li> <li>&quot;-mils&quot;: &quot;bar_width&quot; <p>This requires a conversion from mils to points. The &quot;bar_width&quot; documentation has sample code to do the conversion.</p> </li> <li>&quot;-ean&quot; <p>Specify &quot;ean128&quot; as the barcode format instead of &quot;code128&quot;.</p> </li>
</ul> 
<dl> 
<dt>colorspace_act</dt> 
 
<dt>colorspace_web</dt> 
 
<dt>colorspace_separation</dt> 
 
<dt>colorspace_devicen</dt> 
<dd>Replace with &quot;colorspace&quot;.</dd> 
<dt>colorspace_hue</dt> 
<dd>This is deprecated because I wasn't able to find a corresponding standard. Please contact me if you're using it, to avoid having it be removed in a future release.</dd> 
<dt>default</dt> 
<dd>The optional changes in default behavior have all been deprecated. <p>Replace &quot;pageencaps&quot; with calls to &quot;save&quot; and &quot;restore&quot; when embedding or superimposing a page onto another, if needed.</p> <p>&quot;nounrotate&quot; and &quot;copyannots&quot; will continue to work until better options are available, but should not be used in new code.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>PDF::API2 is developed and maintained by Steve Simms, with patches from numerous contributors who are credited in the Changes file.</p>
<p>It was originally written by Alfred Reibenschuh, extending code written by Martin Hosken.</p> <h2>LICENSE</h2>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 2.1 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
