---

title: "qpdf(1)"
name: "qpdf"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qpdf/"
description: "qpdf – PDF transformation software"
---

<p>qpdf – PDF transformation software</p> <h2>SYNOPSIS</h2>
<pre><code>qpdf [ options ] infilename [
    outfilename ]</code></pre><h2>DESCRIPTION</h2>
<p>The qpdf program is used to convert one PDF file to another equivalent PDF file. It is capable of performing a variety of transformations such as linearization (also known as web optimization or fast web viewing), encryption, and decryption of PDF files. It also has many options for inspecting or checking PDF files, some of which are useful primarily to PDF developers.</p>
<p>For a summary of qpdf's options, please run <b>qpdf --help</b>. A complete manual can be found at https://qpdf.readthedocs.io.</p>
<p>In some distributions, you can find offline versions of the qpdf manual in /usr/share/doc/qpdf. This may require installing an additional package, such as <b>qpdf-doc</b> in Debian-based Linux distributions. You can also download offline documentation from https://qpdf.readthedocs.io. For more information, see README-doc.txt in the source distribution.</p> <h2>USAGE (basic invocation)</h2>
<p>Read a PDF file, apply transformations or modifications, and write a new PDF file.</p>
<p>Usage: qpdf [infile] [options] [outfile] <br/> OR qpdf --help[={topic|--option}]</p>

<dl> 
<dt>•</dt> 
<dd>infile, options, and outfile may be in any order as long as infile precedes outfile.</dd> 
<dt>•</dt> 
<dd>Use --empty in place of an input file for a zero-page, empty input</dd> 
<dt>•</dt> 
<dd>Use --replace-input in place of an output file to overwrite the input file with the output</dd> 
<dt>•</dt> 
<dd>outfile may be - to write to stdout; reading from stdin is not supported</dd> 
<dt>•</dt> 
<dd>@filename is an argument file; each line is treated as a separate command-line argument</dd> 
<dt>•</dt> 
<dd>@- may be used to read arguments from stdin</dd> 
<dt>•</dt> 
<dd>Later options may override earlier options if contradictory</dd>
</dl>
<p>Related Options:</p>
<dl> 
<dt><b>--empty -- use empty file as input</b></dt> 
<dd>Use in place of infile for an empty input. Especially useful with --pages.</dd> 
<dt><b>--replace-input -- overwrite input with output</b></dt> 
<dd>Use in place of outfile to overwrite the input file with the output.</dd> 
<dt><b>--job-json-file -- job JSON file</b></dt> 
<dd>--job-json-file=file <p>Specify the name of a file whose contents are expected to contain a QPDFJob JSON file. Run qpdf --job-json-help for a description of the JSON input file format.</p> </dd>
</dl> <h2>EXIT-STATUS (meanings of qpdf's exit codes)</h2>
<p>Meaning of exit codes:</p>

<dl> 
<dt>•</dt> 
<dd>0: no errors or warnings</dd> 
<dt>•</dt> 
<dd>1: not used by qpdf but may be used by the shell if unable to invoke qpdf</dd> 
<dt>•</dt> 
<dd>2: errors detected</dd> 
<dt>•</dt> 
<dd>3: warnings detected, unless --warning-exit-0 is given</dd>
</dl>
<p>Related Options:</p>
<dl> 
<dt><b>--warning-exit-0 -- exit 0 even with warnings</b></dt> 
<dd>Use exit status 0 instead of 3 when warnings are present. When combined with --no-warn, warnings are completely ignored.</dd>
</dl> <h2>COMPLETION (shell completion)</h2>
<p>Shell completion is supported with bash and zsh. Use eval &quot;$(qpdf --completion-bash)&quot; or eval &quot;$(qpdf --completion-zsh)&quot; to enable. The QPDF_EXECUTABLE environment variable overrides the path to qpdf that these commands output.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--completion-bash -- enable bash completion</b></dt> 
<dd>Output a command that enables bash completion</dd> 
<dt><b>--completion-zsh -- enable zsh completion</b></dt> 
<dd>Output a command that enables zsh completion</dd>
</dl> <h2>HELP (information about qpdf)</h2>
<p>Help options provide some information about qpdf itself. Help options are only valid as the first and only command-line argument.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--help -- provide help</b></dt> 
<dd>--help[=--option|topic] <p>--help: provide general information and a list of topics --help=--option: provide help on a specific option --help=topic: provide help on a topic</p> </dd> 
<dt><b>--version -- show qpdf version</b></dt> 
<dd>Display the version of qpdf.</dd> 
<dt><b>--copyright -- show copyright information</b></dt> 
<dd>Display copyright and license information.</dd> 
<dt><b>--show-crypto -- show available crypto providers</b></dt> 
<dd>Show a list of available crypto providers, one per line. The default provider is shown first.</dd> 
<dt><b>--job-json-help -- show format of job JSON</b></dt> 
<dd>Describe the format of the QPDFJob JSON input used by --job-json-file.</dd> 
<dt><b>--zopfli -- indicate whether zopfli is enabled and active</b></dt> 
<dd>If zopfli support is compiled in, indicate whether it is active, and exit normally. Otherwise, indicate that it is not compiled in, and exit with an error code. If zopfli is compiled in, activate it by setting the ``QPDF_ZOPFLI`` environment variable.</dd>
</dl> <h2>GENERAL (general options)</h2>
<p>General options control qpdf's behavior in ways that are not directly related to the operation it is performing.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--password -- password for encrypted file</b></dt> 
<dd>--password=password <p>Specify a password for an encrypted, password-protected file. Not needed for encrypted files without a password.</p> </dd> 
<dt><b>--password-file -- read password from a file</b></dt> 
<dd>--password-file=filename <p>The first line of the specified file is used as the password. This is used in place of the --password option.</p> </dd> 
<dt><b>--verbose -- print additional information</b></dt> 
<dd>Output additional information about various things qpdf is doing, including information about files created and operations performed.</dd> 
<dt><b>--progress -- show progress when writing</b></dt> 
<dd>Indicate progress when writing files.</dd> 
<dt><b>--no-warn -- suppress printing of warning messages</b></dt> 
<dd>Suppress printing of warning messages. If warnings were encountered, qpdf still exits with exit status 3. Use --warning-exit-0 with --no-warn to completely ignore warnings.</dd> 
<dt><b>--deterministic-id -- generate ID deterministically</b></dt> 
<dd>Generate a secure, random document ID only using static information, such as the page contents. Does not use the file's name or attributes or the current time.</dd> 
<dt><b>--allow-weak-crypto -- allow insecure cryptographic algorithms</b></dt> 
<dd>Allow creation of files with weak cryptographic algorithms. This option is necessary to create 40-bit files or 128-bit files that use RC4 encryption.</dd> 
<dt><b>--keep-files-open -- manage keeping multiple files open</b></dt> 
<dd>--keep-files-open=[y|n] <p>When qpdf needs to work with many files, as when merging large numbers of files, explicitly indicate whether files should be kept open. The default behavior is to determine this based on the number of files.</p> </dd> 
<dt><b>--keep-files-open-threshold -- set threshold for --keep-files-open</b></dt> 
<dd>--keep-files-open-threshold=count <p>Set the threshold used by --keep-files-open, overriding the default value of 200.</p> </dd>
</dl> <h2>ADVANCED-CONTROL (tweak qpdf's behavior)</h2>
<p>Advanced control options control qpdf's behavior in ways that would normally never be needed by a user but that may be useful to developers or people investigating problems with specific files.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--password-is-hex-key -- provide hex-encoded encryption key</b></dt> 
<dd>Provide the underlying file encryption key as a hex-encoded string rather than supplying a password. This is an expert option.</dd> 
<dt><b>--suppress-password-recovery -- don't try different password encodings</b></dt> 
<dd>Suppress qpdf's usual behavior of attempting different encodings of a password that contains non-ASCII Unicode characters if the first attempt doesn't succeed.</dd> 
<dt><b>--password-mode -- tweak how qpdf encodes passwords</b></dt> 
<dd>--password-mode=mode <p>Fine-tune how qpdf controls encoding of Unicode passwords. Valid options are auto, bytes, hex-bytes, and unicode.</p> </dd> 
<dt><b>--suppress-recovery -- suppress error recovery</b></dt> 
<dd>Avoid attempting to recover when errors are found in a file's cross reference table or stream lengths.</dd> 
<dt><b>--ignore-xref-streams -- use xref tables rather than streams</b></dt> 
<dd>Ignore any cross-reference streams in the file, falling back to cross-reference tables or triggering document recovery.</dd>
</dl> <h2>TRANSFORMATION (make structural PDF changes)</h2>
<p>The options below tell qpdf to apply transformations that change the structure without changing the content.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--linearize -- linearize (web-optimize) output</b></dt> 
<dd>Create linearized (web-optimized) output files.</dd> 
<dt><b>--encrypt -- start encryption options</b></dt> 
<dd>--encrypt [options] -- <p>Run qpdf --help=encryption for details.</p> </dd> 
<dt><b>--decrypt -- remove encryption from input file</b></dt> 
<dd>Create an unencrypted output file even if the input file was encrypted. Normally qpdf preserves whatever encryption was present on the input file. This option overrides that behavior.</dd> 
<dt><b>--remove-restrictions -- remove security restrictions from input file</b></dt> 
<dd>Remove restrictions associated with digitally signed PDF files. This may be combined with --decrypt to allow free editing of previously signed/encrypted files. This option invalidates and disables any digital signatures but leaves their visual appearances intact.</dd> 
<dt><b>--copy-encryption -- copy another file's encryption details</b></dt> 
<dd>--copy-encryption=file <p>Copy encryption details from the specified file instead of preserving the input file's encryption. Use --encryption-file-password to specify the encryption file's password.</p> </dd> 
<dt><b>--encryption-file-password -- supply password for --copy-encryption</b></dt> 
<dd>--encryption-file-password=password <p>If the file named in --copy-encryption requires a password, use this option to supply the password.</p> </dd> 
<dt><b>--qdf -- enable viewing PDF code in a text editor</b></dt> 
<dd>Create a PDF file suitable for viewing in a text editor and even editing. This is for editing the PDF code, not the page contents. All streams that can be uncompressed are uncompressed, and content streams are normalized, among other changes. The companion tool &quot;fix-qdf&quot; can be used to repair hand-edited QDF files. QDF is a feature specific to the qpdf tool. Please see the &quot;QDF Mode&quot; chapter in the manual.</dd> 
<dt><b>--no-original-object-ids -- omit original object IDs in qdf</b></dt> 
<dd>Omit comments in a QDF file indicating the object ID an object had in the original file.</dd> 
<dt><b>--compress-streams -- compress uncompressed streams</b></dt> 
<dd>--compress-streams=[y|n] <p>Setting --compress-streams=n prevents qpdf from compressing uncompressed streams. This can be useful if you are leaving some streams uncompressed intentionally.</p> </dd> 
<dt><b>--decode-level -- control which streams to uncompress</b></dt> 
<dd>--decode-level=parameter <p>When uncompressing streams, control which types of compression schemes should be uncompressed:</p> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>none: don't uncompress anything. This is the default with --json-output.</dd> 
<dt>•</dt> 
<dd>generalized: uncompress streams compressed with a general-purpose compression algorithm. This is the default except when --json-output is given.</dd> 
<dt>•</dt> 
<dd>specialized: in addition to generalized, also uncompress streams compressed with a special-purpose but non-lossy compression scheme</dd> 
<dt>•</dt> 
<dd>all: in addition to specialized, uncompress streams compressed with lossy compression schemes like JPEG (DCT) qpdf does not know how to uncompress all compression schemes.</dd>
</dl>
<dl> 
<dt><b>--stream-data -- control stream compression</b></dt> 
<dd>--stream-data=parameter <p>This option controls how streams are compressed in the output. It is less granular than the newer options, --compress-streams and --decode-level.</p> <p>Parameters:</p> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>compress: same as --compress-streams=y --decode-level=generalized</dd> 
<dt>•</dt> 
<dd>preserve: same as --compress-streams=n --decode-level=none</dd> 
<dt>•</dt> 
<dd>uncompress: same as --compress-streams=n --decode-level=generalized</dd>
</dl>
<dl> 
<dt><b>--recompress-flate -- uncompress and recompress flate</b></dt> 
<dd>The default generalized compression scheme used by PDF is flate, which is the same as used by zip and gzip. Usually qpdf just leaves these alone. This option tells qpdf to uncompress and recompress streams compressed with flate. This can be useful when combined with --compression-level.</dd> 
<dt><b>--compression-level -- set compression level for flate</b></dt> 
<dd>--compression-level=level <p>Set a compression level from 1 (least, fastest) to 9 (most, slowest) when compressing files with flate (used in zip and gzip), which is the default compression for most PDF files. You need --recompress-flate with this option if you want to change already compressed streams.</p> </dd> 
<dt><b>--jpeg-quality -- set jpeg quality level for jpeg</b></dt> 
<dd>--jpeg-quality=level <p>When rewriting images with --optimize-images, set a quality level from 0 (lowest) to 100 (highest) for writing new images. Higher quality results in larger images, and lower quality results in smaller images. This option is only effective when combined with --optimize-images.</p> </dd> 
<dt><b>--normalize-content -- fix newlines in content streams</b></dt> 
<dd>--normalize-content=[y|n] <p>Normalize newlines to UNIX-style newlines in PDF content streams, which is useful for viewing them in a programmer's text editor across multiple platforms. This is also turned on by --qdf.</p> </dd> 
<dt><b>--object-streams -- control use of object streams</b></dt> 
<dd>--object-streams=mode <p>Control what qpdf does regarding object streams. Options:</p> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>preserve: preserve original object streams, if any (the default)</dd> 
<dt>•</dt> 
<dd>disable: create output files with no object streams</dd> 
<dt>•</dt> 
<dd>generate: create object streams, and compress objects when possible</dd>
</dl>
<dl> 
<dt><b>--preserve-unreferenced -- preserve unreferenced objects</b></dt> 
<dd>Preserve all objects from the input even if not referenced.</dd> 
<dt><b>--remove-unreferenced-resources -- remove unreferenced page resources</b></dt> 
<dd>--remove-unreferenced-resources=parameter <p>Remove from a page's resource dictionary any resources that are not referenced in the page's contents. Parameters: &quot;auto&quot; (default), &quot;yes&quot;, &quot;no&quot;.</p> </dd> 
<dt><b>--preserve-unreferenced-resources -- use --remove-unreferenced-resources=no</b></dt> 
<dd>Synonym for --remove-unreferenced-resources=no. Use that instead.</dd> 
<dt><b>--newline-before-endstream -- force a newline before endstream</b></dt> 
<dd>For an extra newline before endstream. Using this option enables qpdf to preserve PDF/A when rewriting such files.</dd> 
<dt><b>--coalesce-contents -- combine content streams</b></dt> 
<dd>If a page has an array of content streams, concatenate them into a single content stream.</dd> 
<dt><b>--externalize-inline-images -- convert inline to regular images</b></dt> 
<dd>Convert inline images to regular images.</dd> 
<dt><b>--ii-min-bytes -- set minimum size for --externalize-inline-images</b></dt> 
<dd>--ii-min-bytes=size-in-bytes <p>Don't externalize inline images smaller than this size. The default is 1,024. Use 0 for no minimum.</p> </dd> 
<dt><b>--min-version -- set minimum PDF version</b></dt> 
<dd>--min-version=version <p>Force the PDF version of the output to be at least the specified version. The version number format is &quot;major.minor[.extension-level]&quot;, which sets the version header to &quot;major.minor&quot; and the extension level, if specified, to &quot;extension-level&quot;.</p> </dd> 
<dt><b>--force-version -- set output PDF version</b></dt> 
<dd>--force-version=version <p>Force the output PDF file's PDF version header to be the specified value, even if the file uses features that may not be available in that version.</p> </dd>
</dl> <h2>PAGE-RANGES (page range syntax)</h2>
<p>A full description of the page range syntax, with examples, can be found in the manual. In summary, a range is a comma-separated list of groups. A group is a number or a range of numbers separated by a dash. A group may be prepended by x to exclude its members from the previous group. A number may be one of</p>

<dl> 
<dt>•</dt> 
<dd>&lt;n&gt; where &lt;n&gt; represents a number is the &lt;n&gt;th page</dd> 
<dt>•</dt> 
<dd>r&lt;n&gt; is the &lt;n&gt;th page from the end</dd> 
<dt>•</dt> 
<dd>z the last page, same as r1  </dd> 
<dt>•</dt> 
<dd>a,b,c pages a, b, and c</dd> 
<dt>•</dt> 
<dd>a-b pages a through b inclusive; if a &gt; b, this counts down</dd> 
<dt>•</dt> 
<dd>a-b,xc pages a through b except page c</dd> 
<dt>•</dt> 
<dd>a-b,xc-d pages a through b except pages c through d <p>You can append :even or :odd to select every other page from the resulting set of pages, where :odd starts with the first page and :even starts with the second page. These are odd and even pages from the resulting set, not based on the original page numbers.</p> </dd>
</dl> <h2>MODIFICATION (change parts of the PDF)</h2>
<p>Modification options make systematic changes to certain parts of the PDF, causing the PDF to render differently from the original.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--pages -- begin page selection</b></dt> 
<dd>--pages [--file=]file [options] [...] -- <p>Run qpdf --help=page-selection for details.</p> </dd> 
<dt><b>--file -- source for pages</b></dt> 
<dd>--file=file <p>Specify the file for the current page operation. This is used with --pages, --overlay, and --underlay and appears between the option and the terminating --. Run qpdf --help=page-selection for details.</p> </dd> 
<dt><b>--range -- page range</b></dt> 
<dd>--range=numeric-range <p>Specify the page range for the current page operation with --pages. If omitted, all pages are selected. This is used with --pages and appears between --pages and --. Run qpdf --help=page-selection for details.</p> </dd> 
<dt><b>--collate -- collate with --pages</b></dt> 
<dd>--collate[=n[,m,...]] <p>Collate rather than concatenate pages specified with --pages. With a numeric parameter, collate in groups of n. The default is 1. With comma-separated numeric parameters, take n from the first file, m from the second, etc. Run qpdf --help=page-selection for additional details.</p> </dd> 
<dt><b>--split-pages -- write pages to separate files</b></dt> 
<dd>--split-pages[=n] <p>This option causes qpdf to create separate output files for each page or group of pages rather than a single output file.</p> <p>File names are generated from the specified output file as follows:</p>  </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>If the string %d appears in the output file name, it is replaced with a zero-padded page range starting from 1</dd> 
<dt>•</dt> 
<dd>Otherwise, if the output file name ends in .pdf (case insensitive), a zero-padded page range, preceded by a dash, is inserted before the file extension</dd> 
<dt>•</dt> 
<dd>Otherwise, the file name is appended with a zero-padded page range preceded by a dash. <p>Page ranges are single page numbers for single-page groups or first-last for multi-page groups.</p> </dd>
</dl>
<dl> 
<dt><b>--overlay -- begin overlay options</b></dt> 
<dd>--overlay file [options] -- <p>Overlay pages from another PDF file on the output. Run qpdf --help=overlay-underlay for details.</p> </dd> 
<dt><b>--underlay -- begin underlay options</b></dt> 
<dd>--underlay file [options] -- <p>Underlay pages from another PDF file on the output. Run qpdf --help=overlay-underlay for details.</p> </dd> 
<dt><b>--flatten-rotation -- remove rotation from page dictionary</b></dt> 
<dd>For each page that is rotated using the /Rotate key in the page's dictionary, remove the /Rotate key and implement the identical rotation semantics by modifying the page's contents. This can be useful if a broken PDF viewer fails to properly consider page rotation metadata.</dd> 
<dt><b>--flatten-annotations -- push annotations into content</b></dt> 
<dd>--flatten-annotations=parameter <p>Push page annotations into the content streams. This may be necessary in some case when printing or splitting files. Parameters: &quot;all&quot;, &quot;print&quot;, &quot;screen&quot;.</p> </dd> 
<dt><b>--rotate -- rotate pages</b></dt> 
<dd>--rotate=[+|-]angle[:page-range] <p>Rotate specified pages by multiples of 90 degrees specifying either absolute or relative angles. &quot;angle&quot; may be 0, 90, 180, or 270. You almost always want to use +angle or -angle rather than just angle, as discussed in the manual. Run qpdf --help=page-ranges for help with page ranges.</p> </dd> 
<dt><b>--generate-appearances -- generate appearances for form fields</b></dt> 
<dd>PDF form fields consist of values and appearances, which may be inconsistent with each other if a form field value has been modified without updating its appearance. This option tells qpdf to generate new appearance streams. There are some limitations, which are discussed in the manual.</dd> 
<dt><b>--optimize-images -- use efficient compression for images</b></dt> 
<dd>Attempt to use DCT (JPEG) compression for images that fall within certain constraints as long as doing so decreases the size in bytes of the image. See also help for the following options: <br/> --oi-min-width <br/> --oi-min-height <br/> --oi-min-area <br/> --keep-inline-images</dd> 
<dt><b>--oi-min-width -- minimum width for --optimize-images</b></dt> 
<dd>--oi-min-width=width <p>Don't optimize images whose width is below the specified value.</p> </dd> 
<dt><b>--oi-min-height -- minimum height for --optimize-images</b></dt> 
<dd>--oi-min-height=height <p>Don't optimize images whose height is below the specified value.</p> </dd> 
<dt><b>--oi-min-area -- minimum area for --optimize-images</b></dt> 
<dd>--oi-min-area=area-in-pixels <p>Don't optimize images whose area in pixels is below the specified value.</p> </dd> 
<dt><b>--keep-inline-images -- exclude inline images from optimization</b></dt> 
<dd>Prevent inline images from being considered by --optimize-images.</dd> 
<dt><b>--remove-acroform -- remove the interactive form dictionary</b></dt> 
<dd>Exclude the interactive form dictionary from the output file. This option only removes the interactive form dictionary from the document catalog. It does not remove form field dictionaries or widget annotations. See the manual for more detail.</dd> 
<dt><b>--remove-info -- remove file information</b></dt> 
<dd>Exclude file information (except modification date) from the output file.</dd> 
<dt><b>--remove-metadata -- remove metadata</b></dt> 
<dd>Exclude metadata from the output file.</dd> 
<dt><b>--remove-page-labels -- remove explicit page numbers</b></dt> 
<dd>Exclude page labels (explicit page numbers) from the output file.</dd> 
<dt><b>--remove-structure -- remove metadata</b></dt> 
<dd>Exclude the structure tree from the output file.</dd> 
<dt><b>--set-page-labels -- number pages for the entire document</b></dt> 
<dd>--set-page-labels label-spec ... -- <p>Set page labels (explicit page numbers) for the entire file. Each label-spec has the form</p> <p>first-page:[type][/start[/prefix]]</p> <p>where</p>  </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>&quot;first-page&quot; represents a sequential page number using the same format as page ranges: a number, a number preceded by &quot;r&quot; to indicate counting from the end, or &quot;z&quot; indicating the last page</dd> 
<dt>•</dt> 
<dd>&quot;type&quot; is one of - D: Arabic numerals (digits) - A: Upper-case alphabetic characters - a: Lower-case alphabetic characters - R: Upper-case Roman numerals - r: Lower-case Roman numerals - omitted: the page number does not appear, though the prefix, <br/> if specified will still appear</dd> 
<dt>•</dt> 
<dd>&quot;start&quot; must be a number &gt;= 1</dd> 
<dt>•</dt> 
<dd>&quot;prefix&quot;` may be any string and is prepended to each page label <p>The first label spec must have a first-page value of 1, indicating the first page of the document. If multiple page label specs are specified, they must be given in increasing order.</p> <p>If multiple page label specs are specified, they must be given in increasing order.</p> <p>A given page label spec causes pages to be numbered according to that scheme starting with first-page and continuing until the next label spec or the end of the document. If you want to omit numbering starting at a certain page, you can use first-page: as the spec.</p> <p>Example: &quot;1:r 5:D&quot; would number the first four pages i through iv, then the remaining pages with Arabic numerals starting with 1 and continuing sequentially until the end of the document. For additional examples, please consult the manual.</p> </dd>
</dl> <h2>ENCRYPTION (create encrypted files)</h2>
<p>Create encrypted files. Usage:</p>
<p>--encrypt [--user-password=user-password] [--owner-password=owner-password] --bits=key-length [options] --</p>
<p>OR</p>
<p>--encrypt user-password owner-password key-length [options] --</p>
<p>The first form, with flags for the passwords and bit length, was introduced in qpdf 11.7.0. Only the --bits option is mandatory. This form allows you to use any text as the password. If passwords are specified, they must be given before the --bits option.</p>
<p>The second form has been in qpdf since the beginning and will continue to be supported. Either or both of user-password and owner-password may be empty strings.</p>
<p>The key-length parameter must be either 40, 128, or 256. The user and/or owner password may be omitted. Omitting either password enables the PDF file to be opened without a password. Specifying the same value for the user and owner password and specifying an empty owner password are both considered insecure.</p>
<p>Encryption options are terminated by &quot;--&quot; by itself.</p>
<p>40-bit encryption is insecure, as is 128-bit encryption without AES. Use 256-bit encryption unless you have a specific reason to use an insecure format, such as testing or compatibility with very old viewers. You must use the --allow-weak-crypto flag to create encrypted files that use insecure cryptographic algorithms. The --allow-weak-crypto flag appears outside of --encrypt ... -- (before --encrypt or after --).</p>
<p>Available options vary by key length. Not all readers respect all restrictions. Different PDF readers respond differently to various combinations of options. Sometimes a PDF viewer may show you restrictions that differ from what you selected. This is probably not a bug in qpdf.</p>
<p>Options for 40-bit only: <br/> --annotate=[y|n] restrict comments, filling forms, and signing <br/> --extract=[y|n] restrict text/graphic extraction <br/> --modify=[y|n] restrict document modification <br/> --print=[y|n] restrict printing</p>
<p>Options for 128-bit or 256-bit: <br/> --accessibility=[y|n] restrict accessibility (usually ignored) <br/> --annotate=[y|n] restrict commenting/filling form fields <br/> --assemble=[y|n] restrict document assembly <br/> --extract=[y|n] restrict text/graphic extraction <br/> --form=[y|n] restrict filling form fields <br/> --modify-other=[y|n] restrict other modifications <br/> --modify=modify-opt control modify access by level <br/> --print=print-opt control printing access <br/> --cleartext-metadata prevent encryption of metadata</p>
<p>For 128-bit only: <br/> --use-aes=[y|n] indicates whether to use AES encryption <br/> --force-V4 forces use of V=4 encryption handler</p>
<p>For 256-bit only: <br/> --force-R5 forces use of deprecated R=5 encryption <br/> --allow-insecure allow user password with empty owner password</p>
<p>Values for print-opt: <br/> none disallow printing <br/> low allow only low-resolution printing <br/> full allow full printing</p>
<p>Values for modify-opt: <br/> none allow no modifications <br/> assembly allow document assembly only <br/> form assembly + filling in form fields and signing <br/> annotate form + commenting and modifying forms <br/> all allow full document modification</p>
<p>Related Options:</p>
<dl> 
<dt><b>--user-password -- specify user password</b></dt> 
<dd>--user-password=user-password <p>Set the user password of the encrypted file.</p> </dd> 
<dt><b>--owner-password -- specify owner password</b></dt> 
<dd>--owner-password=owner-password <p>Set the owner password of the encrypted file.</p> </dd> 
<dt><b>--bits -- specify encryption key length</b></dt> 
<dd>--bits={48|128|256} <p>Specify the encryption key length. For best security, always use a key length of 256.</p> </dd> 
<dt><b>--accessibility -- restrict document accessibility</b></dt> 
<dd>--accessibility=[y|n] <p>This option is ignored except with very old encryption formats. The current PDF specification does not allow restriction of document accessibility. This option is not available with 40-bit encryption.</p> </dd> 
<dt><b>--annotate -- restrict document annotation</b></dt> 
<dd>--annotate=[y|n] <p>Enable/disable modifying annotations including making comments and filling in form fields. For 128-bit and 256-bit encryption, this also enables editing, creating, and deleting form fields unless --modify-other=n or --modify=none is also specified.</p> </dd> 
<dt><b>--assemble -- restrict document assembly</b></dt> 
<dd>--assemble=[y|n] <p>Enable/disable document assembly (rotation and reordering of pages). This option is not available with 40-bit encryption.</p> </dd> 
<dt><b>--extract -- restrict text/graphic extraction</b></dt> 
<dd>--extract=[y|n] <p>Enable/disable text/graphic extraction for purposes other than accessibility.</p> </dd> 
<dt><b>--form -- restrict form filling</b></dt> 
<dd>--form=[y|n] <p>Enable/disable whether filling form fields is allowed even if modification of annotations is disabled. This option is not available with 40-bit encryption.</p> </dd> 
<dt><b>--modify-other -- restrict other modifications</b></dt> 
<dd>--modify-other=[y|n] <p>Enable/disable modifications not controlled by --assemble, --annotate, or --form. --modify-other=n is implied by any of the other --modify options. This option is not available with 40-bit encryption.</p> </dd> 
<dt><b>--modify -- restrict document modification</b></dt> 
<dd>--modify=modify-opt <p>For 40-bit files, modify-opt may only be y or n and controls all aspects of document modification.</p> <p>For 128-bit and 256-bit encryption, modify-opt values allow enabling and disabling levels of restriction in a manner similar to how some PDF creation tools do it. modify-opt values map to other combinations of options as follows:</p> <p>all: allow full modification (the default) annotate: --modify-other=n form: --modify-other=n --annotate=n assembly: --modify-other=n --annotate=n --form=n none: --modify-other=n --annotate=n --form=n --assemble=n</p> </dd> 
<dt><b>--print -- restrict printing</b></dt> 
<dd>--print=print-opt <p>Control what kind of printing is allowed. For 40-bit encryption, print-opt may only be y or n and enables or disables all printing. For 128-bit and 256-bit encryption, print-opt may have the following values:</p> <p>none: disallow printing low: allow low-resolution printing only full: allow full printing (the default)</p> </dd> 
<dt><b>--cleartext-metadata -- don't encrypt metadata</b></dt> 
<dd>If specified, don't encrypt document metadata even when encrypting the rest of the document. This option is not available with 40-bit encryption.</dd> 
<dt><b>--use-aes -- use AES with 128-bit encryption</b></dt> 
<dd>--use-aes=[y|n] <p>Enables/disables use of the more secure AES encryption with 128-bit encryption. Specifying --use-aes=y forces the PDF version to be at least 1.6. This option is only available with 128-bit encryption. The default is &quot;n&quot; for compatibility reasons. Use 256-bit encryption instead.</p> </dd> 
<dt><b>--allow-insecure -- allow empty owner passwords</b></dt> 
<dd>Allow creation of PDF files with empty owner passwords and non-empty user passwords when using 256-bit encryption.</dd> 
<dt><b>--force-V4 -- force V=4 in encryption dictionary</b></dt> 
<dd>This option is for testing and is never needed in practice since qpdf does this automatically when needed.</dd> 
<dt><b>--force-R5 -- use unsupported R=5 encryption</b></dt> 
<dd>Use an undocumented, unsupported, deprecated encryption algorithm that existed only in Acrobat version IX. This option should not be used except for compatibility testing.</dd>
</dl> <h2>PAGE-SELECTION (select pages from one or more files)</h2>
<p>Use the --pages option to select pages from multiple files. Usage:</p>
<p>qpdf in.pdf --pages --file=input-file [--range=page-range] [--password=password] [...] -- out.pdf</p>
<p>OR</p>
<p>qpdf in.pdf --pages input-file [--password=password] [page-range] [...] -- out.pdf</p>
<p>Between --pages and the -- that terminates pages option, repeat the following:</p>
<p>--file=filename [--range=page-range] [--password=password] [options]</p>
<p>For compatibility, the file and range can be specified positionally. qpdf versions prior to 11.9.0 require --password=password to immediately follow the filename. In the older syntax, repeat the following:</p>
<p>filename [--password=password] [page-range]</p>
<p>Document-level information, such as outlines, tags, etc., is taken from in.pdf and is preserved in out.pdf. You can use --empty in place of an input file to start from an empty file and just copy pages equally from all files. You can use &quot;.&quot; as a shorthand for the primary input file (if not --empty). In the above example, &quot;.&quot; would refer to in.pdf.</p>
<p>Use --password=password to specify the password for a password-protected input file. If the same input file is used more than once, you only need to supply the password the first time. If the page range is omitted, all pages are selected.</p>
<p>Run qpdf --help=page-ranges for help with page ranges.</p>
<p>Use --collate=n to cause pages to be collated in groups of n pages (default 1) instead of concatenating the input. Use --collate=i,j,k,... to take i from the first, then j from the second, then k from the third, then i from the first, etc.</p>
<p>Examples:</p>

<dl> 
<dt>•</dt> 
<dd>Start with in.pdf and append all pages from a.pdf and the even pages from b.pdf, and write the output to out.pdf. Document-level information from in.pdf is retained. Note the use of &quot;.&quot; to refer to in.pdf. <p> <br/> qpdf in.pdf --pages . a.pdf b.pdf 1-z:even -- out.pdf</p>  </dd> 
<dt>•</dt> 
<dd>Take all the pages from a.pdf, all the pages from b.pdf in reverse, and only pages 3 and 6 from c.pdf and write the result to out.pdf. Use password &quot;x&quot; to open b.pdf: <p> <br/> qpdf --empty --pages a.pdf b.pdf --password=x z-1 c.pdf 3,6</p> <p>More examples are in the manual.</p> </dd>
</dl> <h2>OVERLAY-UNDERLAY (overlay/underlay pages from other PDF files)</h2>
<p>These options allow pages from another PDF file to be overlaid or underlaid on the primary output. Overlaid pages are drawn on top of the destination page and may obscure the page. Underlaid pages are drawn below the destination page. Usage:</p>
<p>{--overlay|--underlay} [--file=]file <br/> [--password=password] <br/> [--to=page-range] <br/> [--from=[page-range]] <br/> [--repeat=page-range] <br/> --</p>
<p>Note the use of &quot;--&quot; by itself to terminate overlay/underlay options.</p>
<p>For overlay and underlay, a file and optional password are specified, along with a series of optional page ranges. The default behavior is that each page of the overlay or underlay file is imposed on the corresponding page of the primary output until it runs out of pages, and any extra pages are ignored. You can also give a page range with --repeat to cause those pages to be repeated after the original pages are exhausted.</p>
<p>This options are repeatable. Pages will be stacked in order of appearance: first underlays, then the original page, then overlays.</p>
<p>Run qpdf --help=page-ranges for help with page ranges.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--to -- destination pages for underlay/overlay</b></dt> 
<dd>--to=page-range <p>Specify the range of pages in the primary output to apply overlay/underlay to. See qpdf --help=page-ranges for help with the page range syntax.</p> </dd> 
<dt><b>--from -- source pages for underlay/overlay</b></dt> 
<dd>--from=[page-range] <p>Specify pages from the overlay/underlay file that are applied to the destination pages. See qpdf --help=page-ranges for help with the page range syntax. The page range may be omitted if --repeat is used.</p> </dd> 
<dt><b>--repeat -- overlay/underlay pages to repeat</b></dt> 
<dd>--repeat=page-range <p>Specify pages from the overlay/underlay that are repeated after &quot;from&quot; pages have been exhausted. See qpdf --help=page-ranges for help with the page range syntax.</p> </dd>
</dl> <h2>ATTACHMENTS (work with embedded files)</h2>
<p>It is possible to list, add, or delete embedded files (also known as attachments) and to copy attachments from other files. See help on individual options for details. Run qpdf --help=add-attachment for additional details about adding attachments. See also --help=--list-attachments and --help=--show-attachment.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--add-attachment -- start add attachment options</b></dt> 
<dd>--add-attachment file [options] -- <p>The --add-attachment flag and its options may be repeated to add multiple attachments. Run qpdf --help=add-attachment for details.</p> </dd> 
<dt><b>--copy-attachments-from -- start copy attachment options</b></dt> 
<dd>--copy-attachments-from file [options] -- <p>The --copy-attachments-from flag and its options may be repeated to copy attachments from multiple files. Run qpdf --help=copy-attachments for details.</p> </dd> 
<dt><b>--remove-attachment -- remove an embedded file</b></dt> 
<dd>--remove-attachment=key <p>Remove an embedded file using its key. Get the key with --list-attachments.</p> </dd>
</dl> <h2>PDF-DATES (PDF date format)</h2>
<p>When a date is required, the date should conform to the PDF date format specification, which is &quot;D:yyyymmddhhmmssz&quot; where &quot;z&quot; is either literally upper case &quot;Z&quot; for UTC or a timezone offset in the form &quot;-hh'mm'&quot; or &quot;+hh'mm'&quot;. Negative timezone offsets indicate time before UTC. Positive offsets indicate how far after. For example, US Eastern Standard Time (America/New_York) is &quot;-05'00'&quot;, and Indian Standard Time (Asia/Calcutta) is &quot;+05'30'&quot;.</p>
<p>Examples:</p>
<dl> 
<dt>•</dt> 
<dd>D:20210207161528-05'00' February 7, 2021 at 4:15:28 p.m.</dd> 
<dt>•</dt> 
<dd>D:20210207211528Z February 7, 2021 at 21:15:28 UTC</dd>
</dl> <h2>ADD-ATTACHMENT (attach (embed) files)</h2>
<p>The options listed below appear between --add-attachment and its terminating &quot;--&quot;.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--key -- specify attachment key</b></dt> 
<dd>--key=key <p>Specify the key to use for the attachment in the embedded files table. It defaults to the last element (basename) of the attached file's filename.</p> </dd> 
<dt><b>--filename -- set attachment's displayed filename</b></dt> 
<dd>--filename=name <p>Specify the filename to be used for the attachment. This is what is usually displayed to the user and is the name most graphical PDF viewers will use when saving a file. It defaults to the last element (basename) of the attached file's filename.</p> </dd> 
<dt><b>--creationdate -- set attachment's creation date</b></dt> 
<dd>--creationdate=date <p>Specify the attachment's creation date in PDF format; defaults to the current time. Run qpdf --help=pdf-dates for information about the date format.</p> </dd> 
<dt><b>--moddate -- set attachment's modification date</b></dt> 
<dd>--moddate=date <p>Specify the attachment's modification date in PDF format; defaults to the current time. Run qpdf --help=pdf-dates for information about the date format.</p> </dd> 
<dt><b>--mimetype -- attachment mime type, e.g. application/pdf</b></dt> 
<dd>--mimetype=type/subtype <p>Specify the mime type for the attachment, such as text/plain, application/pdf, image/png, etc.</p> </dd> 
<dt><b>--description -- set attachment's description</b></dt> 
<dd>--description=&quot;text&quot; <p>Supply descriptive text for the attachment, displayed by some PDF viewers.</p> </dd> 
<dt><b>--replace -- replace attachment with same key</b></dt> 
<dd>Indicate that any existing attachment with the same key should be replaced by the new attachment. Otherwise, qpdf gives an error if an attachment with that key is already present.</dd>
</dl> <h2>COPY-ATTACHMENTS (copy attachments from another file)</h2>
<p>The options listed below appear between --copy-attachments-from and its terminating &quot;--&quot;.</p>
<p>To copy attachments from a password-protected file, use the --password option after the file name.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--prefix -- key prefix for copying attachments</b></dt> 
<dd>--prefix=prefix <p>Prepend a prefix to each key; may be needed if there are duplicate attachment keys. This affects the key only, not the file name.</p> </dd>
</dl> <h2>INSPECTION (inspect PDF files)</h2>
<p>These options provide tools for inspecting PDF files. When any of the options in this section are specified, no output file may be given.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--is-encrypted -- silently test whether a file is encrypted</b></dt> 
<dd>Silently exit with a code indicating the file's encryption status: <p>0: the file is encrypted 1: not used 2: the file is not encrypted</p> <p>This can be used with password-protected files even if you don't know the password.</p> </dd> 
<dt><b>--requires-password -- silently test a file's password</b></dt> 
<dd>Silently exit with a code indicating the file's password status: <p>0: a password, other than as supplied, is required 1: not used 2: the file is not encrypted 3: the file is encrypted, and correct password (if any) has been supplied</p> </dd> 
<dt><b>--check -- partially check whether PDF is valid</b></dt> 
<dd>Check the structure of the PDF file as well as a number of other aspects of the file, and write information about the file to standard output. Note that qpdf does not perform any validation of the actual PDF page content or semantic correctness of the PDF file. It merely checks that the PDF file is syntactically valid. See also qpdf --help=exit-status.</dd> 
<dt><b>--show-encryption -- information about encrypted files</b></dt> 
<dd>Show document encryption parameters. Also show the document's user password if the owner password is given and the file was encrypted using older encryption formats that allow user password recovery.</dd> 
<dt><b>--show-encryption-key -- show key with --show-encryption</b></dt> 
<dd>When used with --show-encryption or --check, causes the underlying encryption key to be displayed.</dd> 
<dt><b>--check-linearization -- check linearization tables</b></dt> 
<dd>Check to see whether a file is linearized and, if so, whether the linearization hint tables are correct.</dd> 
<dt><b>--show-linearization -- show linearization hint tables</b></dt> 
<dd>Check and display all data in the linearization hint tables.</dd> 
<dt><b>--show-xref -- show cross reference data</b></dt> 
<dd>Show the contents of the cross-reference table or stream (object locations in the file) in a human-readable form. This is especially useful for files with cross-reference streams, which are stored in a binary format.</dd> 
<dt><b>--show-object -- show contents of an object</b></dt> 
<dd>--show-object={trailer|obj[,gen]} <p>Show the contents of the given object. This is especially useful for inspecting objects that are inside of object streams (also known as &quot;compressed objects&quot;).</p> </dd> 
<dt><b>--raw-stream-data -- show raw stream data</b></dt> 
<dd>When used with --show-object, if the object is a stream, write the raw (compressed) binary stream data to standard output instead of the object's contents. See also --filtered-stream-data.</dd> 
<dt><b>--filtered-stream-data -- show filtered stream data</b></dt> 
<dd>When used with --show-object, if the object is a stream, write the filtered (uncompressed, potentially binary) stream data to standard output instead of the object's contents. See also --raw-stream-data.</dd> 
<dt><b>--show-npages -- show number of pages</b></dt> 
<dd>Print the number of pages in the input file on a line by itself. Useful for scripts.</dd> 
<dt><b>--show-pages -- display page dictionary information</b></dt> 
<dd>Show the object and generation number for each page dictionary object and for each content stream associated with the page.</dd> 
<dt><b>--with-images -- include image details with --show-pages</b></dt> 
<dd>When used with --show-pages, also shows the object and generation numbers for the image objects on each page.</dd> 
<dt><b>--list-attachments -- list embedded files</b></dt> 
<dd>Show the key and stream number for each embedded file. Combine with --verbose for more detailed information.</dd> 
<dt><b>--show-attachment -- export an embedded file</b></dt> 
<dd>--show-attachment=key <p>Write the contents of the specified attachment to standard output as binary data. Get the key with --list-attachments.</p> </dd>
</dl> <h2>JSON (JSON output for PDF information)</h2>
<p>Show information about the PDF file in JSON format. Please see the JSON chapter in the qpdf manual for details.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--json -- show file in JSON format</b></dt> 
<dd>--json[=version] <p>Generate a JSON representation of the file. This is described in depth in the JSON section of the manual. &quot;version&quot; may be a specific version or &quot;latest&quot; (the default). Run qpdf --json-help for a description of the generated JSON object.</p> </dd> 
<dt><b>--json-help -- show format of JSON output</b></dt> 
<dd>--json-help[=version] <p>Describe the format of the JSON output by writing to standard output a JSON object with the same keys and with values containing descriptive text.</p> </dd> 
<dt><b>--json-key -- limit which keys are in JSON output</b></dt> 
<dd>--json-key=key <p>This option is repeatable. If given, only the specified top-level keys will be included in the JSON output. Otherwise, all keys will be included. With --json-output, when not given, only the &quot;qpdf&quot; key will appear in the output.</p> </dd> 
<dt><b>--json-object -- limit which objects are in JSON</b></dt> 
<dd>--json-object={trailer|obj[,gen]} <p>This option is repeatable. If given, only specified objects will be shown in the &quot;objects&quot; key of the JSON output. Otherwise, all objects will be shown.</p> </dd> 
<dt><b>--json-stream-data -- how to handle streams in json output</b></dt> 
<dd>--json-stream-data={none|inline|file} <p>When used with --json, this option controls whether streams in json output should be omitted, written inline (base64-encoded) or written to a file. If &quot;file&quot; is chosen, the file will be the name of the output file appended with -nnn where nnn is the object number. The prefix can be overridden with --json-stream-prefix. The default is &quot;none&quot;, except when --json-output is specified, in which case the default is &quot;inline&quot;.</p> </dd> 
<dt><b>--json-stream-prefix -- prefix for json stream data files</b></dt> 
<dd>--json-stream-prefix=file-prefix <p>When used with --json-stream-data=file, --json-stream-data=file-prefix sets the prefix for stream data files, overriding the default, which is to use the output file name. Whatever is given here will be appended with -nnn to create the name of the file that will contain the data for the stream stream in object nnn.</p> </dd> 
<dt><b>--json-output -- apply defaults for JSON serialization</b></dt> 
<dd>--json-output[=version] <p>Implies --json=version. Changes default values for certain options so that the JSON output written is the most faithful representation of the original PDF and contains no additional JSON keys. See also --json-stream-data, --json-stream-prefix, and --decode-level.</p> </dd> 
<dt><b>--json-input -- input file is qpdf JSON</b></dt> 
<dd>Treat the input file as a JSON file in qpdf JSON format. See the &quot;qpdf JSON Format&quot; section of the manual for information about how to use this option.</dd> 
<dt><b>--update-from-json -- update a PDF from qpdf JSON</b></dt> 
<dd>--update-from-json=qpdf-json-file <p>Update a PDF file from a JSON file. Please see the &quot;qpdf JSON&quot; chapter of the manual for information about how to use this option.</p> </dd>
</dl> <h2>GLOBAL (options for changing the behaviour of qpdf)</h2>
<p>The options below modify the overall behaviour of qpdf. This includes modifying implementation limits and changing modes of operation.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--global -- begin setting global options and limits</b></dt> 
<dd>--global [options] -- <p>Begin setting global options and limits.</p> </dd> 
<dt><b>--no-default-limits -- disable optional default limits</b></dt> 
<dd>Disables all optional default limits. Explicitly set limits are unaffected. Some limits, especially limits designed to prevent stack overflow, cannot be removed with this option but can be modified. Where this is the case it is mentioned in the entry for the relevant option.</dd> 
<dt><b>--parser-max-nesting -- set the maximum nesting level while parsing objects</b></dt> 
<dd>--parser-max-nesting=n <p>Set the maximum nesting level while parsing objects. The maximum nesting level is not disabled by --no-default-limits. Defaults to 499.</p> </dd> 
<dt><b>--parser-max-errors -- set the maximum number of errors while parsing</b></dt> 
<dd>--parser-max-errors=n <p>Set the maximum number of errors allowed while parsing an indirect object. A value of 0 means that no maximum is imposed. Defaults to 15.</p> </dd> 
<dt><b>--parser-max-container-size -- set the maximum container size while parsing</b></dt> 
<dd>--parser-max-container-size=n <p>Set the maximum number of top-level objects allowed in a container while parsing. The limit applies when the PDF document's xref table is undamaged and the object itself can be parsed without errors. The default limit is 4,294,967,295. See also --parser-max-container-size-damaged.</p> </dd> 
<dt><b>--parser-max-container-size-damaged -- set the maximum container size while parsing damaged files</b></dt> 
<dd>--parser-max-container-size-damaged=n <p>Set the maximum number of top-level objects allowed in a container while parsing. The limit applies when the PDF document's xref table is damaged or the object itself is damaged. The limit also applies when parsing xref streams. The default limit is 5,000. See also --parser-max-container-size.</p> </dd> 
<dt><b>--max-stream-filters -- set the maximum number of filters allowed when filtering streams</b></dt> 
<dd>--max-stream-filters=n <p>An excessive number of stream filters is usually a sign that a file is damaged or specially constructed. If the maximum is exceeded for a stream the stream is treated as unfilterable. The default limit is 25.</p> </dd>
</dl> <h2>TESTING (options for testing or debugging)</h2>
<p>The options below are useful when writing automated test code that includes files created by qpdf or when testing qpdf itself.</p>
<p>Related Options:</p>
<dl> 
<dt><b>--static-id -- use a fixed document ID</b></dt> 
<dd>Use a fixed value for the document ID. This is intended for testing only. Never use it for production files. See also qpdf --help=--deterministic-id.</dd> 
<dt><b>--static-aes-iv -- use a fixed AES vector</b></dt> 
<dd>Use a static initialization vector for AES-CBC. This is intended for testing only so that output files can be reproducible. Never use it for production files. This option is not secure since it significantly weakens the encryption.</dd> 
<dt><b>--linearize-pass1 -- save pass 1 of linearization</b></dt> 
<dd>--linearize-pass1=file <p>Write the first pass of linearization to the named file. The resulting file is not a valid PDF file. This option is useful only for debugging qpdf.</p> </dd> 
<dt><b>--test-json-schema -- test generated json against schema</b></dt> 
<dd>This is used by qpdf's test suite to check consistency between the output of qpdf --json and the output of qpdf --json-help.</dd> 
<dt><b>--report-memory-usage -- best effort report of memory usage</b></dt> 
<dd>This is used by qpdf's performance test suite to report the maximum amount of memory used in supported environments.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For a summary of qpdf's options, please run <b>qpdf --help</b>. A complete manual can be found at https://qpdf.readthedocs.io.</p>
