---
title: "pdftk.pdftk-java(1)"
name: "pdftk-pdftk-java"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdftk-pdftk-java/"
description: "pdftk – A handy tool for manipulating PDF"
---

<p>pdftk – A handy tool for manipulating PDF</p> <h2>SYNOPSIS</h2>
<p>pdftk &lt;input PDF files | - | PROMPT&gt; [ input_pw &lt;input PDF owner passwords | PROMPT&gt; ] [ &lt;operation&gt; &lt;operation arguments&gt; ] [ output &lt;output filename | - | PROMPT&gt; ] [ encrypt_40bit | encrypt_128bit | encrypt_aes128 ] [ allow &lt;permissions&gt; ] [ owner_pw &lt;owner password | PROMPT&gt; ] [ user_pw &lt;user password | PROMPT&gt; ] [ flatten ] [ need_appearances ] [ compress | uncompress ] [ keep_first_id | keep_final_id ] [ drop_xfa ] [ drop_xmp ] [ replacement_font &lt;font name&gt; ] [ verbose ] [ dont_ask | do_ask ] Where: &lt;operation&gt; may be empty, or: [ cat | shuffle | burst | rotate | generate_fdf | fill_form | background | multibackground | stamp | multistamp | dump_data | dump_data_utf8 | dump_data_fields | dump_data_fields_utf8 | dump_data_annots | update_info | update_info_utf8 | attach_files | unpack_files ]</p><p>For Complete Help: pdftk --help</p><h2>DESCRIPTION</h2>
<p>If PDF is electronic paper, then pdftk is an electronic staple-remover, hole-punch, binder, secret-decoder-ring, and X-Ray-glasses. Pdftk is a simple tool for doing everyday things with PDF documents. Use it to:</p>
<p>* Merge PDF Documents or Collate PDF Page Scans <br/> * Split PDF Pages into a New Document <br/> * Rotate PDF Documents or Pages <br/> * Decrypt Input as Necessary (Password Required) <br/> * Encrypt Output as Desired <br/> * Fill PDF Forms with X/FDF Data and/or Flatten Forms <br/> * Generate FDF Data Stencils from PDF Forms <br/> * Apply a Background Watermark or a Foreground Stamp <br/> * Report PDF Metrics, Bookmarks and Metadata <br/> * Add/Update PDF Metrics, Bookmarks or Metadata <br/> * Attach Files to PDF Pages or the PDF Document <br/> * Unpack PDF Attachments <br/> * Burst a PDF Document into Single Pages <br/> * Uncompress and Re-Compress Page Streams <br/> * Repair Corrupted PDF (Where Possible)</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show this summary of options.</dd> 
<dt><b>&lt;input PDF files | - | PROMPT&gt;</b></dt> 
<dd>A list of the input PDF files. If you plan to combine these PDFs (without using handles) then list files in the order you want them combined. Use <b>-</b> to pass a single PDF into pdftk via stdin. Input files can be associated with handles, where a handle is one or more upper-case letters: <p><i>&lt;input PDF handle&gt;</i><b>=</b><i>&lt;input PDF filename&gt;</i></p> <p>Handles are often omitted. They are useful when specifying PDF passwords or page ranges, later.</p> <p>For example: A=input1.pdf QT=input2.pdf M=input3.pdf</p> </dd> 
<dt><b>[input_pw &lt;input PDF owner passwords | PROMPT&gt;]</b></dt> 
<dd>Input PDF owner passwords, if necessary, are associated with files by using their handles: <p><i>&lt;input PDF handle&gt;</i><b>=</b><i>&lt;input PDF file owner password&gt;</i></p> <p>If handles are not given, then passwords are associated with input files by order.</p> <p>Most pdftk features require that encrypted input PDF are accompanied by the ~owner~ password. If the input PDF has no owner password, then the user password must be given, instead. If the input PDF has no passwords, then no password should be given.</p> <p>When running in <b>do_ask</b> mode, pdftk will prompt you for a password if the supplied password is incorrect or none was given.</p> </dd> 
<dt><b>[&lt;operation&gt; &lt;operation arguments&gt;]</b></dt> 
<dd>Available operations are: <b>cat</b>, <b>shuffle</b>, <b>burst</b>, <b>rotate</b>, <b>generate_fdf</b>, <b>fill_form</b>, <b>background</b>, <b>multibackground</b>, <b>stamp</b>, <b>multistamp</b>, <b>dump_data</b>, <b>dump_data_utf8</b>, <b>dump_data_fields</b>, <b>dump_data_fields_utf8</b>, <b>dump_data_annots</b>, <b>update_info</b>, <b>update_info_utf8</b>, <b>attach_files</b>, <b>unpack_files</b>. Some operations takes additional arguments, described below. <p>If this optional argument is omitted, then pdftk runs in 'filter' mode. Filter mode takes only one PDF input and creates a new PDF after applying all of the output options, like encryption and compression.</p> </dd>
</dl> <dl> 
<dt><b>cat [&lt;page ranges&gt;]</b></dt> 
<dd>Assembles (catenates) pages from input PDFs to create a new PDF. Use <b>cat</b> to merge PDF pages or to split PDF pages from documents. You can also use it to rotate PDF pages. Page order in the new PDF is specified by the order of the given page ranges. Page ranges are described like this: <p><i>&lt;input PDF handle&gt;</i>[<i>&lt;begin page number&gt;</i>[<b>-</b><i>&lt;end page number&gt;</i>[<i>&lt;qualifier&gt;</i>]]][<i>&lt;page rotation&gt;</i>]</p> <p>Where the handle identifies one of the input PDF files, and the beginning and ending page numbers are one-based references to pages in the PDF file. The qualifier can be <b>even</b>, <b>odd</b>, or <b>~</b>, and the page rotation can be <b>north</b>, <b>south</b>, <b>east</b>, <b>west</b>, <b>left</b>, <b>right</b>, or <b>down</b>.</p> <p>If a PDF handle is given but no pages are specified, then the entire PDF is used. If no pages are specified for any of the input PDFs, then the input PDFs' bookmarks are also merged and included in the output.</p> <p>If the handle is omitted from the page range, then the pages are taken from the first input PDF.</p> <p>The <b>even</b> qualifier causes pdftk to use only the even-numbered PDF pages, so <b>1-6even</b> yields pages 2, 4 and 6 in that order. <b>6-1even</b> yields pages 6, 4 and 2 in that order.</p> <p>The <b>odd</b> qualifier works similarly to the <b>even</b>.</p> <p>Pages can be subtracted from a page range using the <b>~</b> qualifier followed by a page range. For instance, <b>1-20~5-6</b> and <b>1-20~5~6</b> are equivalent to <b>1-4 7-20</b>, and <b>~5</b> yields all pages except page 5. Depending on your shell, you may need to quote this argument because of the ~ at the beginning.</p> <p>The page rotation setting can cause pdftk to rotate pages and documents. Each option sets the page rotation as follows (in degrees): <b>north</b>: 0, <b>east</b>: 90, <b>south</b>: 180, <b>west</b>: 270, <b>left</b>: -90, <b>right</b>: +90, <b>down</b>: +180. <b>left</b>, <b>right</b>, and <b>down</b> make relative adjustments to a page's rotation.</p> <p>If no arguments are passed to cat, then pdftk combines all input PDFs in the order they were given to create the output.</p> <p><b>NOTES:</b> <br/> * <i>&lt;end page number&gt;</i> may be less than <i>&lt;begin page number&gt;</i>. <br/> * The keyword <b>end</b> may be used to reference the final page of a document instead of a page number. <br/> * Reference a single page by omitting the ending page number. <br/> * The handle may be used alone to represent the entire PDF document, e.g., B1-end is the same as B. <br/> * You can reference page numbers in reverse order by prefixing them with the letter <b>r</b>. For example, page r1 is the last page of the document, r2 is the next-to-last page of the document, and rend is the first page of the document. You can use this prefix in ranges, too, for example r3-r1 is the last three pages of a PDF.</p> <p><b>Page Range Examples without Handles:</b> <br/> <b>1\-endeast</b> – rotate entire document 90 degrees <br/> <b>5 11 20</b> – take single pages from input PDF <br/> <b>5-25oddwest</b> – take odd pages in range, rotate 90 degrees <br/> <b>6-1</b> – reverse pages in range from input PDF</p> <p><b>Page Range Examples Using Handles:</b> <br/> Say <b>A=in1.pdf B=in2.pdf</b>, then: <br/> <b>A1-21</b> – take range from in1.pdf <br/> <b>Bend-1odd</b> – take all odd pages from in2.pdf in reverse order <br/> <b>A72</b> – take a single page from in1.pdf <br/> <b>A1-21 Beven A72</b> – assemble pages from both in1.pdf and in2.pdf <br/> <b>Awest</b> – rotate entire in1.pdf document 90 degrees <br/> <b>B</b> – use all of in2.pdf <br/> <b>A2-30evenleft</b> – take the even pages from the range, remove 90 degrees from each page's rotation <br/> <b>A A</b> – catenate in1.pdf with in1.pdf <br/> <b>Aevenwest Aoddeast</b> – apply rotations to even pages, odd pages from in1.pdf <br/> <b>Awest Bwest Bdown</b> – catenate rotated documents</p> </dd> 
<dt><b>shuffle [&lt;page ranges&gt;]</b></dt> 
<dd>Collates pages from input PDFs to create a new PDF. Works like the <b>cat</b> operation except that it takes one page at a time from each page range to assemble the output PDF. If one range runs out of pages, it continues with the remaining ranges. Ranges can use all of the features described above for <b>cat</b>, like reverse page ranges, multiple ranges from a single PDF, and page rotation. This feature was designed to help collate PDF pages after scanning paper documents.</dd> 
<dt><b>burst</b></dt> 
<dd>Splits a single input PDF document into individual pages. Also creates a report named <b>doc_data.txt</b> which is the same as the output from <b>dump_data</b>. The <b>output</b> section can contain a printf-styled format string to name these pages. For example, if you want pages named page_01.pdf, page_02.pdf, etc., pass <b>output page_%02d.pdf</b> to pdftk. If the pattern is omitted, then a default pattern g_%04d.pdf is appended and produces pages named pg_0001.pdf, pg_0002.pdf, etc. Encryption can be applied to the output by appending output options such as <b>owner_pw</b>, e.g.: <p>pdftk in.pdf burst owner_pw foopass</p> </dd> 
<dt><b>rotate [&lt;page ranges&gt;]</b></dt> 
<dd>Takes a single input PDF and rotates just the specified pages. All other pages remain unchanged. The page order remains unchanged. Specify the pages to rotate using the same notation as you would with <b>cat</b>, except you omit the pages that you aren't rotating: <p>[<i>&lt;begin page number&gt;</i>[<b>-</b><i>&lt;end page number&gt;</i>[<i>&lt;qualifier&gt;</i>]]][<i>&lt;page rotation&gt;</i>]</p> <p>The qualifier can be <b>even</b> or <b>odd</b>, and the page rotation can be <b>north</b>, <b>south</b>, <b>east</b>, <b>west</b>, <b>left</b>, <b>right</b>, or <b>down</b>.</p> <p>Each option sets the page rotation as follows (in degrees): <b>north</b>: 0, <b>east</b>: 90, <b>south</b>: 180, <b>west</b>: 270, <b>left</b>: -90, <b>right</b>: +90, <b>down</b>: +180. <b>left</b>, <b>right</b>, and <b>down</b> make relative adjustments to a page's rotation.</p> <p>The given order of the pages doesn't change the page order in the output.</p> </dd> 
<dt><b>generate_fdf</b></dt> 
<dd>Reads a single input PDF file and generates an FDF file suitable for <b>fill_form</b> out of it to the given output filename or (if no output is given) to stdout. Does not create a new PDF.</dd> 
<dt><b>fill_form &lt;FDF data filename | XFDF data filename | - | PROMPT&gt;</b></dt> 
<dd>Fills the single input PDF's form fields with the data from an FDF file, XFDF file or stdin. Enter the data filename after <b>fill_form</b>, or use <b>-</b> to pass the data via stdin, like so: <p>pdftk form.pdf fill_form data.fdf output form.filled.pdf</p> <p>If the input FDF file includes Rich Text formatted data in addition to plain text, then the Rich Text data is packed into the form fields <i>as well as</i> the plain text. Pdftk also sets a flag that cues Reader/Acrobat to generate new field appearances based on the Rich Text data. So when the user opens the PDF, the viewer will create the Rich Text appearance on the spot. If the user's PDF viewer does not support Rich Text, then the user will see the plain text data instead. If you flatten this form before Acrobat has a chance to create (and save) new field appearances, then the plain text field data is what you'll see.</p> <p>Also see the <b>flatten</b>, <b>need_appearances</b>, and <b>replacement_font</b> options.</p> </dd> 
<dt><b>background &lt;background PDF filename | - | PROMPT&gt;</b></dt> 
<dd>Applies a PDF watermark to the background of a single input PDF. Pass the background PDF's filename after <b>background</b> like so: <p>pdftk in.pdf background back.pdf output out.pdf</p> <p>Pdftk uses only the first page from the background PDF and applies it to every page of the input PDF. This page is scaled and rotated as needed to fit the input page. You can use <b>-</b> to pass a background PDF into pdftk via stdin.</p> <p>If the input PDF does not have a transparent background (such as a PDF created from page scans) then the resulting background won't be visible – use the <b>stamp</b> operation instead.</p> </dd> 
<dt><b>multibackground &lt;background PDF filename | - | PROMPT&gt;</b></dt> 
<dd>Same as the <b>background</b> operation, but applies each page of the background PDF to the corresponding page of the input PDF. If the input PDF has more pages than the stamp PDF, then the final stamp page is repeated across these remaining pages in the input PDF.</dd> 
<dt><b>stamp &lt;stamp PDF filename | - | PROMPT&gt;</b></dt> 
<dd>This behaves just like the <b>background</b> operation except it overlays the stamp PDF page <i>on top</i> of the input PDF document's pages. This works best if the stamp PDF page has a transparent background.</dd> 
<dt><b>multistamp &lt;stamp PDF filename | - | PROMPT&gt;</b></dt> 
<dd>Same as the <b>stamp</b> operation, but applies each page of the background PDF to the corresponding page of the input PDF. If the input PDF has more pages than the stamp PDF, then the final stamp page is repeated across these remaining pages in the input PDF.</dd> 
<dt><b>dump_data</b></dt> 
<dd>Reads a single input PDF file and reports its metadata, bookmarks (a/k/a outlines), page metrics (media, rotation and labels), data embedded by STAMPtk (see STAMPtk's <b>embed</b> option) and other data to the given output filename or (if no output is given) to stdout. Non-ASCII characters are encoded as XML numerical entities. Does not create a new PDF.</dd> 
<dt><b>dump_data_utf8</b></dt> 
<dd>Same as <b>dump_data</b> except that the output is encoded as UTF-8.</dd> 
<dt><b>dump_data_fields</b></dt> 
<dd>Reads a single input PDF file and reports form field statistics to the given output filename or (if no output is given) to stdout. Non-ASCII characters are encoded as XML numerical entities. Does not create a new PDF.</dd> 
<dt><b>dump_data_fields_utf8</b></dt> 
<dd>Same as <b>dump_data_fields</b> except that the output is encoded as UTF-8.</dd> 
<dt><b>dump_data_annots</b></dt> 
<dd><b>This operation currently reports only link annotations.</b> Reads a single input PDF file and reports annotation information to the given output filename or (if no output is given) to stdout. Non-ASCII characters are encoded as XML numerical entities. Does not create a new PDF.</dd> 
<dt><b>update_info &lt;info data filename | - | PROMPT&gt;</b></dt> 
<dd>Changes the bookmarks, page labels, page sizes, page rotations, and metadata in a single PDF's Info dictionary to match the input data file. The input data file uses the same syntax as the output from <b>dump_data</b>. Non-ASCII characters should be encoded as XML numerical entities. <p>This operation does not change the metadata stored in the PDF's XMP stream, if it has one. (For this reason you should include a <b>ModDate</b> entry in your updated info with a current date/timestamp, format: <b>D:YYYYMMDDHHmmSS</b>, e.g. D:201307241346 – omitted data after YYYY revert to default values.)</p> <p>For example:</p> <p>pdftk in.pdf update_info in.info output out.pdf</p> </dd> 
<dt><b>update_info_utf8 &lt;info data filename | - | PROMPT&gt;</b></dt> 
<dd>Same as <b>update_info</b> except that the input is encoded as UTF-8.</dd> 
<dt><b>attach_files &lt;attachment filenames | PROMPT&gt; [to_page &lt;page number | PROMPT&gt; | relation &lt;relationship&gt;]</b></dt> 
<dd>Packs arbitrary files into a PDF using PDF's file attachment features. More than one attachment may be listed after <b>attach_files</b>. Attachments are added at the document level unless the optional <b>to_page</b> option is given, in which case the files are attached to the given page number (the first page is 1, the final page is <b>end</b>). Attachments at the document level may be tagged with a relationship among <b>Source</b>, <b>Data</b>, <b>Alternative</b>, <b>Supplement</b>, and <b>Unspecified</b> (default). <p>For example:</p> <p>pdftk in.pdf attach_files table1.html table2.html to_page 6 output out.pdf</p> <p>pdftk in.pdf attach_files in.tex relation Source output out.pdf</p> </dd> 
<dt><b>unpack_files</b></dt> 
<dd>Copies all of the attachments from the input PDF into the current folder or to an output directory given after <b>output</b>. For example: <p>pdftk report.pdf unpack_files output ~/atts/</p> <p>or, interactively:</p> <p>pdftk report.pdf unpack_files output PROMPT</p> </dd>
</dl> <dl> 
<dt><b>[output &lt;output filename | - | PROMPT&gt;]</b></dt> 
<dd>The output PDF filename may not be set to the name of an input filename. Use <b>-</b> to output to stdout. When using the <b>dump_data</b> operation, use <b>output</b> to set the name of the output data file. When using the <b>unpack_files</b> operation, use <b>output</b> to set the name of an output directory. When using the <b>burst</b> operation, you can use <b>output</b> to control the resulting PDF page filenames (described above).</dd> 
<dt><b>[encrypt_40bit | encrypt_128bit | encrypt_aes128]</b></dt> 
<dd>If an output PDF user or owner password is given, the output PDF encryption algorithm defaults to AES-128. The weaker RC4 40-bit and RC4 128-bit algorithms can be chosen by specifying encrypt_40bit or encrypt_128bit (discouraged).</dd> 
<dt><b>[allow &lt;permissions&gt;]</b></dt> 
<dd>Permissions are applied to the output PDF only if an encryption strength is specified or an owner or user password is given. If permissions are not specified, they default to 'none,' which means all of the following features are disabled. <p>The <b>permissions</b> section may include one or more of the following features:</p> </dd>
</dl> <dl> 
<dt><b>Printing</b></dt> 
<dd>Top Quality Printing</dd> 
<dt><b>DegradedPrinting</b></dt> 
<dd>Lower Quality Printing</dd> 
<dt><b>ModifyContents</b></dt> 
<dd>Also allows Assembly</dd> 
<dt><b>Assembly</b></dt> 
 
<dt><b>CopyContents</b></dt> 
<dd>Also allows ScreenReaders</dd> 
<dt><b>ScreenReaders</b></dt> 
 
<dt><b>ModifyAnnotations</b></dt> 
<dd>Also allows FillIn</dd> 
<dt><b>FillIn</b></dt> 
 
<dt><b>AllFeatures</b></dt> 
<dd>Allows the user to perform all of the above, and top quality printing.</dd>
</dl> <dl> 
<dt><b>[owner_pw &lt;owner password | PROMPT&gt;]</b></dt> 
 
<dt><b>[user_pw &lt;user password | PROMPT&gt;]</b></dt> 
<dd>If an encryption strength is given but no passwords are supplied, then the owner and user passwords remain empty, which means that the resulting PDF may be opened and its security parameters altered by anybody.</dd> 
<dt><b>[compress | uncompress]</b></dt> 
<dd>These are only useful when you want to edit PDF code in a text editor like vim or emacs. Remove PDF page stream compression by applying the <b>uncompress</b> filter. Use the <b>compress</b> filter to restore compression.</dd> 
<dt><b>[flatten]</b></dt> 
<dd>Use this option to merge an input PDF's interactive form fields (and their data) with the PDF's pages. Only one input PDF may be given. Sometimes used with the <b>fill_form</b> operation.</dd> 
<dt><b>[need_appearances]</b></dt> 
<dd>Sets a flag that cues Reader/Acrobat to generate new field appearances based on the form field values. Use this when filling a form with non-ASCII text to ensure the best presentation in Adobe Reader or Acrobat. It won't work when combined with the <b>flatten</b> option.</dd> 
<dt><b>[replacement_font &lt;font name&gt;]</b></dt> 
<dd>Use the specified font to display text in form fields. This option is useful when filling a form with non-ASCII text that is not supported by the fonts included in the input PDF. <b>font name</b> may be either the file name or the family name of a font, but using a file name is more reliable. Currently only TrueType fonts with Unicode text are supported.</dd> 
<dt><b>[keep_first_id | keep_final_id]</b></dt> 
<dd>When combining pages from multiple PDFs, use one of these options to copy the document ID from either the first or final input document into the new output PDF. Otherwise pdftk creates a new document ID for the output PDF. When no operation is given, pdftk always uses the ID from the (single) input PDF.</dd> 
<dt><b>[drop_xfa]</b></dt> 
<dd>If your input PDF is a form created using Acrobat 7 or Adobe Designer, then it probably has XFA data. Filling such a form using pdftk yields a PDF with data that fails to display in Acrobat 7 (and 6?). The workaround solution is to remove the form's XFA data, either before you fill the form using pdftk or at the time you fill the form. Using this option causes pdftk to omit the XFA data from the output PDF form. <p>This option is only useful when running pdftk on a single input PDF. When assembling a PDF from multiple inputs using pdftk, any XFA data in the input is automatically omitted.</p> </dd> 
<dt><b>[drop_xmp]</b></dt> 
<dd>Many PDFs store document metadata using both an Info dictionary (old school) and an XMP stream (new school). Pdftk's <b>update_info</b> operation can update the Info dictionary, but not the XMP stream. The proper remedy for this is to include a <b>ModDate</b> entry in your updated info with a current date/timestamp. The date/timestamp format is: <b>D:YYYYMMDDHHmmSS</b>, e.g. D:201307241346 – omitted data after YYYY revert to default values. This newer ModDate should cue PDF viewers that the Info metadata is more current than the XMP data. <p>Alternatively, you might prefer to remove the XMP stream from the PDF altogether – that's what this option does. Note that objects inside the PDF might have their own, separate XMP metadata streams, and that <b>drop_xmp</b> does not remove those. It only removes the PDF's document-level XMP stream.</p> </dd> 
<dt><b>[verbose]</b></dt> 
<dd>By default, pdftk runs quietly. Append <b>verbose</b> to the end and it will speak up.</dd> 
<dt><b>[dont_ask | do_ask]</b></dt> 
<dd>Depending on the compile-time settings (see ASK_ABOUT_WARNINGS), pdftk might prompt you for further input when it encounters a problem, such as a bad password. Override this default behavior by adding <b>dont_ask</b> (so pdftk won't ask you what to do) or <b>do_ask</b> (so pdftk will ask you what to do). <p>When running in <b>dont_ask</b> mode, pdftk will over-write files with its output without notice.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>Collate scanned pages</b></dt> 
<dd>pdftk A=even.pdf B=odd.pdf shuffle A B output collated.pdf <br/> or if odd.pdf is in reverse order: <br/> pdftk A=even.pdf B=odd.pdf shuffle A Bend-1 output collated.pdf</dd>
</dl>
<p>The following examples use actual passwords as command line parameters, which is discouraged (see the SECURITY CONSIDERATIONS section).</p>
<dl> 
<dt><b>Decrypt a PDF</b></dt> 
<dd>pdftk secured.pdf input_pw foopass output unsecured.pdf</dd> 
<dt><b>Encrypt a PDF using AES-128 (the default), withhold all permissions (the default)</b></dt> 
<dd>pdftk 1.pdf output 1.128.pdf owner_pw foopass</dd> 
<dt><b>Same as above, except password 'baz' must also be used to open output PDF</b></dt> 
<dd>pdftk 1.pdf output 1.128.pdf owner_pw foo user_pw baz</dd> 
<dt><b>Same as above, except printing is allowed (once the PDF is open)</b></dt> 
<dd>pdftk 1.pdf output 1.128.pdf owner_pw foo user_pw baz allow printing</dd> 
<dt><b>Apply RCA 40-bit encryption to output, revoking all permissions (the default). Set the owner PW to 'foopass'.</b></dt> 
<dd>pdftk 1.pdf 2.pdf cat output 3.pdf encrypt_40bit owner_pw foopass</dd> 
<dt><b>Join two files, one of which requires the password 'foopass'. The output is not encrypted.</b></dt> 
<dd>pdftk A=secured.pdf 2.pdf input_pw A=foopass cat output 3.pdf</dd> 
<dt><b>Join in1.pdf and in2.pdf into a new PDF, out1.pdf</b></dt> 
<dd>pdftk in1.pdf in2.pdf cat output out1.pdf <br/> or (using handles): <br/> pdftk A=in1.pdf B=in2.pdf cat A B output out1.pdf <br/> or (using wildcards): <br/> pdftk *.pdf cat output combined.pdf</dd> 
<dt><b>Remove page 13 from in1.pdf to create out1.pdf</b></dt> 
<dd>pdftk in.pdf cat 1-12 14-end output out1.pdf <br/> or: <br/> pdftk A=in1.pdf cat A1-12 A14-end output out1.pdf</dd> 
<dt><b>Uncompress PDF page streams for editing the PDF in a text editor (e.g., vim, emacs)</b></dt> 
<dd>pdftk doc.pdf output doc.unc.pdf uncompress</dd> 
<dt><b>Repair a PDF's corrupted XREF table and stream lengths, if possible</b></dt> 
<dd>pdftk broken.pdf output fixed.pdf</dd> 
<dt><b>Burst a single PDF document into pages and dump its data to doc_data.txt</b></dt> 
<dd>pdftk in.pdf burst</dd> 
<dt><b>Burst a single PDF document into encrypted pages. Allow low-quality printing</b></dt> 
<dd>pdftk in.pdf burst owner_pw foopass allow DegradedPrinting</dd> 
<dt><b>Write a report on PDF document metadata and bookmarks to report.txt</b></dt> 
<dd>pdftk in.pdf dump_data output report.txt</dd> 
<dt><b>Rotate the first PDF page to 90 degrees clockwise</b></dt> 
<dd>pdftk in.pdf cat 1east 2-end output out.pdf</dd> 
<dt><b>Rotate an entire PDF document to 180 degrees</b></dt> 
<dd>pdftk in.pdf cat 1-endsouth output out.pdf</dd>
</dl> <h2>NOTES</h2>
<p>This is a port of pdftk to java. See <br/> https://gitlab.com/pdftk-java/pdftk <br/> The original program can be found at www.pdftk.com</p> <h2>AUTHOR</h2>
<p>Original author of pdftk is Sid Steward (sid.steward at pdflabs dot com).</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>Passing a password as a command line parameter is insecure because it can get saved into the shell's history and be accessible by other users via /proc. Use the keyword <b>PROMPT</b> and input any passwords via standard input instead.</p>
