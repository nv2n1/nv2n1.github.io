---

title: "pdf2djvu(1)"
name: "pdf2djvu"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdf2djvu/"
description: "pdf2djvu – creates DjVu files from PDF files"
---

<p>pdf2djvu – creates DjVu files from PDF files</p> <h2>SYNOPSIS</h2>
<p>pdf2djvu [{-o | --output} output-djvu-file] [option...] pdf-file...</p><p>pdf2djvu {-i | --indirect} index-djvu-file [option...] pdf-file...</p><p>pdf2djvu {--version | --help | -h}</p><h2>DESCRIPTION</h2>
<p>This program creates a DjVu file from one or more Portable Document Format files.</p> <h2>OPTIONS</h2>
<p><b>pdf2djvu</b> accepts the following options:</p> <h3>Document type, file names</h3>
<p><b>-o</b>, <b>--output=</b><b></b><i>output-djvu-file</i></p>
<p>Generate a bundled multi-page document. Write the file into <i>output-djvu-file</i> instead of standard output.</p>
<p><b>-i</b>, <b>--indirect=</b><b></b><i>index-djvu-file</i></p>
<p>Generate an indirect multi-page document. Use <i>index-djvu-file</i> as the index file name; put the component files into the same directory. The directory must exist and be writable.</p>
<p><b>--page-id-template=</b><b></b><i>template</i></p>
<p>Specifies the naming scheme for page identifiers. Consult the “TEMPLATE LANGUAGE” section for the template language description.</p><p>The default template is “p{page:04*}.djvu”.</p>
<p>For portability reasons, page identifiers:</p>

<p>•must consist only of lowercase ASCII letters, digits, _, +, - and dot,</p>

<p>•cannot start with a +, - or a dot,</p>

<p>•cannot contain two consecutive dots,</p>

<p>•must end with the .djvu or the .djv extension.</p>
 <p><b>--page-id-prefix=</b><b></b><i>prefix</i></p>
<p>Equivalent to “--page-id-template=<i>prefix</i>{page:04*}.djvu”.</p>
<p><b>--page-title-template=</b><b></b><i>template</i></p>
<p>Specifies the template for page titles. Consult the “TEMPLATE LANGUAGE” section for the template language description.</p><p>The default template is “{label}”.</p> <p><b>--no-page-titles</b></p>
<p>Don't set page titles.</p> <h3>Resolution, page size</h3>
<p><b>-d</b>, <b>--dpi=</b><b></b><i>resolution</i></p>
<p>Specifies the desired resolution to <i>resolution</i> dots per inch. The default is 300 dpi. The allowed range is: 72 ≤ <i>resolution</i> ≤ 6000.</p>
<p><b>--media-box</b></p>
<p>Use MediaBox to determine page size. CropBox is used by default.</p>
<p><b>--page-size=</b><b></b><i>width</i><b>x</b><b></b><i>height</i></p>
<p>Specifies the preferred page size to <i>width</i> pixels × <i>height</i> pixels. The actual page size may be altered in order to respect aspect ratio and DjVu limitations on resolution. (This option takes precedence over <b>-d</b>/<b>--dpi</b>.)</p>
<p><b>--guess-dpi</b></p>
<p>Try to guess native resolution by inspecting embedded images. Use with care.</p> <h3>Image quality</h3>
<p><b>--bg-slices=</b><b></b><i>n</i><b>+</b><b></b><i>...</i><b>+</b><b></b><i>n</i>, <b>--bg-slices=</b><b></b><i>n</i><b>,</b><b></b><i>...</i><b>,</b><b></b><i>n</i></p>
<p>Specifies the encoding quality of the IW44 background layer. This option is similar to the <b>-slice</b> option of <b>c44</b>. Consult the <b><a href="/docs/linux/man/1-c44/">c44</a></b>(1) manual page for details. The default is 72+11+10+10.</p>
<p><b>--bg-subsample=</b><b></b><i>n</i></p>
<p>Specifies the background subsampling ratio. The default is 3. Valid values are integers between 1 and 12, inclusive.</p>
<p><b>--fg-colors=default</b></p>
<p>Try to preserve all the foreground layer colors. This is the default.</p>
<p><b>--fg-colors=web</b></p>
<p>Reduce foreground layer colors to the web palette (216 colors). This option is not recommended.</p>
<p><b>--fg-colors=</b><b></b><i>n</i></p>
<p>Use GraphicsMagick to reduce number of distinct colors in the foreground layer to <i>n</i>. Valid values are integers between 1 and 4080. This option is not recommended.</p>
<p><b>--fg-colors=black</b></p>
<p>Discard any color information from the foreground layer.</p>
<p><b>--monochrome</b></p>
<p>Render pages as monochrome bitmaps. With this option, <b>--bg-</b><b></b><i>...</i> and <b>--fg-</b><b></b><i>...</i> options are not respected.</p>
<p><b>--loss-level=</b><b></b><i>n</i></p>
<p>Specifies the aggressiveness of the lossy compression. The default is 0 (lossless). Valid values are integers between 0 and 200, inclusive. This option is similar to the <b>-losslevel</b> option of <b>cjb2</b>; consult the <b><a href="/docs/linux/man/1-cjb2/">cjb2</a></b>(1) manual page for details. This option can be used only if the <b>--monochrome</b> option is also enabled.</p>
<p><b>--lossy</b></p>
<p>Synonym for <b>--loss-level=100</b>.</p>
<p><b>--anti-alias</b></p>
<p>Enable font and vector anti-aliasing. This option is not recommended.</p> <h3>Extraction</h3>
<p><b>--no-metadata</b></p>
<p>Don't extract the metadata.</p><p>By default:</p>

<p>•The following entries of the document information dictionary are extracted: Title, Author, Subject, Creator, Producer, CreationDate, ModDate. Timestamps are formatted according to <b>RFC 3999</b>[1], with date and time components separated by a single space.</p>

<p>•The XMP metadata is extracted (or created) and updated accordingly.</p>

<p><br/>
<b>Note</b>
<br/>
If multiple input documents are specified, only metadata of the first one is taken into account.</p> <p><b>--verbatim-metadata</b></p>
<p>Keep the original metadata intact.</p>
<p><b>--no-outline</b></p>
<p>Don't extract the document outline.</p>
<p><b>--hyperlinks=border-avis</b></p>
<p>Make hyperlink borders always visible.</p><p>By default, a hyperlink border is visible only when the mouse is over the hyperlink.</p> <p><b>--hyperlinks=#</b><b></b><i>RRGGBB</i></p>
<p>Force the specified border color for hyperlinks.</p>
<p><b>--no-hyperlinks</b>, <b>--hyperlinks=none</b></p>
<p>Don't extract hyperlinks.</p>
<p><b>--no-text</b></p>
<p>Don't extract the text.</p>
<p><b>--words</b></p>
<p>Extract the text. Record the location of every word. This is the default.</p>
<p><b>--lines</b></p>
<p>Extract the text. Record the location of every line, rather that every word.</p>
<p><b>--crop-text</b></p>
<p>Extract no text outside the page boundary.</p>
<p><b>--no-nfkc</b></p>
<p>Do not apply <b>NFKC</b>[2] normalization on the text, except for characters from the <b>Alphabetic Presentation Forms block</b>[3] (U+FB00–U+FB4F), which are normalized unconditionally.</p><p>The default is to apply NFKC normalization on all characters.</p> <p><b>--filter-text=</b><b></b><i>command-line</i></p>
<p>Filter the text through the <i>command-line</i>. The provided filter must preserve whitespace, control characters and decimal digits.</p><p>This option implies <b>--no-nfkc</b>.</p> <p><b>-p</b>, <b>--pages=</b><b></b><i>page-range</i></p>
<p>Specifies pages to convert. <i>page-range</i> is a comma-separated list of sub-ranges. Each sub-range is either a single page (e.g. 17) or a contiguous range of pages (e.g. 37-42). Duplicate page numbers are not allowed. Pages are numbered from 1.</p><p>The default is to convert all pages.</p> <h3>Performance</h3>
<p><b>-j</b>, <b>--jobs=</b><b></b><i>n</i></p>
<p>Use <i>n</i> threads to perform conversion. The default is to use one thread.</p>
<p><b>-j0</b>, <b>--jobs=0</b></p>
<p>Determine automatically how many threads to use to perform conversion.</p> <h3>Verbosity, help</h3>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Display more informational messages while converting the file.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Don't display informational messages while converting the file.</p>
<p><b>--version</b></p>
<p>Output version information and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help and exit.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affects <b>pdf2djvu</b> on Unix systems:</p>
<p><i>OMP_</i><i></i><i>*</i></p>
<p>Details of runtime behavior with respect to parallelism can be controlled by several environment variables. Please refer to the <b>OpenMP API specification</b>[4] for details.</p>
<p><i>TMPDIR</i></p>
<p><b>pdf2djvu</b> makes heavy use of temporary files. It will store them in a directory specified by this variable. The default is /tmp.</p> <h2>TEMPLATE LANGUAGE</h2> <h3>Template syntax</h3>
<p>The template language is roughly modeled on the <b>Python string formatting syntax</b>[5].</p>
<p>A template is a piece of text which contains fields, surrounded by curly braces {}. Fields are replaced with appropriately formatted values when the template is evaluated. Moreover, {{ is replaced with a single { and }} is replaced with a single }.</p> <h3>Field syntax</h3>
<p>Each field consists of a variable name, optionally followed by a shift, optionally followed by a format specification.</p>
<p>The shift is a signed (i.e. starting with a + or - character) integer.</p>
<p>The format specification consists of a colon, followed by a width specification.</p>
<p>The width specification is a decimal integer defining the minimum field width. If not specified, then the field width will be determined by the content. Preceding the width specification with a zero (0) character enables zero-padding.</p>
<p>The width specification is optionally followed by an asterisk (*) character, which increases the minimum field width to the width of the longest possible content of the variable.</p> <h3>Available variables</h3>
<p><i>dpage</i></p>
<p>Page number in the DjVu document.</p>
<p><i>page</i>, <i>spage</i></p>
<p>Page number in the PDF document.</p>
<p><i>label</i></p>
<p>Page label (logical page number) in the PDF document.</p><p>This variable is available only for page titles.</p> <h2>IMPLEMENTATION DETAILS</h2> <h3>Layer separation algorithm</h3>
<p>Unless the <b>--monochrome</b> option is on, pdf2djvu uses the following naive layer separation algorithm:</p>

<p>1.For each page, do the following:</p>
<p>1.Rasterize the page into a pixmap, in the usual manner.</p>

<p>2.Rasterize the page into another pixmap, omitting the following page elements:</p>
<p>•text,</p>

<p>•1 bit-per-pixel raster images,</p>

<p>•vector elements (except fills of large areas).</p>
 
<p>3.Compare both pixmaps, pixel by pixel:</p>
<p>1.If their colors match, classify the pixel as a part of the background layer.</p>

<p>2.Otherwise, classify the pixel as a part of the foreground layer.</p>
   <h2>BUG REPORTS</h2>
<p>If you find a bug in pdf2djvu, please report it at <b>the issue tracker</b>[6] or to <b>the mailing list</b>[7].</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-djvudigital/">djvudigital</a></b>(1), <b><a href="/docs/linux/man/1-csepdjvu/">csepdjvu</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 3999</dd>
</dl>
<p>https://www.ietf.org/rfc/rfc3339</p>
<dl> 
<dt> 2.</dt> 
<dd>NFKC</dd>
</dl>
<p>https://unicode.org/reports/tr15/</p>
<dl> 
<dt> 3.</dt> 
<dd>Alphabetic Presentation Forms block</dd>
</dl>
<p>https://unicode.org/charts/PDF/UFB00.pdf</p>
<dl> 
<dt> 4.</dt> 
<dd>OpenMP API specification</dd>
</dl>
<p>https://www.openmp.org/specifications/</p>
<dl> 
<dt> 5.</dt> 
<dd>Python string formatting syntax</dd>
</dl>
<p>https://docs.python.org/2/library/string.html#format-string-syntax</p>
<dl> 
<dt> 6.</dt> 
<dd>the issue tracker</dd>
</dl>
<p>https://github.com/jwilk/pdf2djvu/issues</p>
<dl> 
<dt> 7.</dt> 
<dd>the mailing list</dd>
</dl>
<p>https://groups.io/g/pdf2djvu</p>
