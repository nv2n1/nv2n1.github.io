---
title: "bibtexconv(1)"
name: "bibtexconv"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibtexconv/"
description: "bibtexconv – BibTeX Converter"
---

<p><code>bibtexconv</code> – BibTeX Converter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bibtexconv</code></td> <td>BibTeX_file [...] [<code>-B</code> <var>bibtex_file_name</var> | <code>--export-to-bibtex</code> <var>bibtex_file_name</var>] [<code>-b</code> <var>bibtex_file_prefix|</var> <code>--export-to-separate-bibtexs</code> <var>bibtex_file_prefix</var>] [<code>-X</code> <var>xml_file_name</var> | <code>--export-to-xml</code> <var>xml_file_name</var>] [<code>-x</code> <var>xml_file_prefix</var> | <code>--export-to-separate-xmls</code> <var>xml_file_prefix</var>] [<code>-C</code> <var>custom_file_name</var> | <code>--export-to-custom</code> <var>custom_file_name</var>] [<code>-D</code> <var>directory</var> | <code>--store-downloads</code> <var>directory</var>] [<code>-m</code> <var>name:mapping_file:key_column:value_column</var> | <code>--mapping</code> <var>name:mapping_file:key_column:value_column</var>] [<code>-s</code> <var>string</var> | <code>--nbsp</code> <var>string</var>] [<code>-l</code> <var>string</var> | <code>--linebreak</code> <var>string</var>] [<code>-n</code> | <code>--non-interactive</code>] [<code>-U</code> | <code>--check-urls</code>] [<code>-u</code> | <code>--only-check-new-urls</code>] [<code>-w</code> | <code>--ignore-updates-for-html</code>] [<code>-a</code> | <code>--add-url-command</code>] [<code>-i</code> | <code>--skip-notes-with-isbn-and-issn</code>] [<code>-I</code> | <code>--add-notes-with-isbn-and-issn</code>] [<code>-q</code> | <code>--quiet</code>] [<code>-h</code> | <code>--help</code>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bibtexconv</code> is a BibTeX file converter which allows one to export BibTeX entries to other formats, including customly defined text output. Furthermore, it provides the possibility to check URLs (including MD5, size and MIME type computations) and to verify ISBN and ISSN numbers. <br/> bibtexconv provides an interactive mode (usually used in form of export scripts) which allows for fine-granular selection of entries, sorting and export template specification.</p> <h2>OPTIONS</h2>
<p>The following arguments may be provided:</p>
<dl> 
<dt>BibTeX_File [...]</dt> 
<dd>The BibTeX input file. Multiple files may be provided.</dd> 
<dt><code>-B</code> <var>bibtex_file_name</var> | <code>--export-to-bibtex</code> <var>bibtex_file_name</var></dt> 
<dd>Write the results as BibTeX into the given file.</dd> 
<dt><code>-b</code> <var>bibtex_file_prefix|</var> <code>--export-to-separate-bibtexs</code> <var>bibtex_file_prefix</var></dt> 
<dd>Write the results as BibTeX; for each entry, an own file will be created. The filename will be generated from given prefix (e.g. &quot;/tmp/MyBibTex-&quot;), the entry key and &quot;.bib&quot;.</dd> 
<dt><code>-X</code> <var>xml_file_name</var> | <code>--export-to-xml</code> <var>xml_file_name</var></dt> 
<dd>Write the results as XML (as used by IETF Internet Draft processing tools) into the given file.</dd> 
<dt><code>-x</code> <var>xml_file_prefix</var> | <code>--export-to-separate-xmls</code> <var>xml_file_prefix</var></dt> 
<dd>Write the results as XML; for each entry, an own file will be created. The filename will be generated from given prefix (e.g. &quot;/tmp/MyBibTex-&quot;), the entry key and &quot;.xml&quot;.</dd> 
<dt><code>-C</code> <var>custom_file_name</var> | <code>--export-to-custom</code> <var>custom_file_name</var></dt> 
<dd>Write the results as custom output into the given file.</dd> 
<dt><code>-D</code> <var>directory</var> | <code>--store-downloads</code> <var>directory</var></dt> 
<dd>Combined with --check-urls, all checked references are downloaded and stored in the given directory. Existing files will be overwritten.</dd> 
<dt><code>-m</code> <var>name:mapping_file:key_column:value_column</var> | <code>--mapping</code> <var>name:mapping_file:key_column:value_column</var></dt> 
<dd>Read key and value columns from a mapping file into a mapping with given name.</dd> 
<dt><code>-s</code> <var>string</var> | <code>--nbsp</code> <var>string</var></dt> 
<dd>Replace non-breakable space by given string (for example, &quot;&amp;nbsp;&quot; when writing HTML).</dd> 
<dt><code>-l</code> <var>string</var> | <code>--linebreak</code> <var>string</var></dt> 
<dd>Replace linebreak by given string (for example, &quot;&lt;br /&gt;&quot; when writing HTML).</dd> 
<dt><code>-n</code> | <code>--non-interactive</code></dt> 
<dd>Turns on non-interactive mode. Useful for just performing URL checks and ISBN/ISSN verification.</dd> 
<dt><code>-U</code> | <code>--check-urls</code></dt> 
<dd>Check URLs by downloading the content file and adding MD5, size and MIME type entries.</dd> 
<dt><code>-u</code> | <code>--only-check-new-urls</code></dt> 
<dd>Combined with --check-urls, checks are only performed for new entries where MD5, size and/or MIME type are still unknown.</dd> 
<dt><code>-w</code> | <code>--ignore-updates-for-html</code></dt> 
<dd>Ignore changes in HTML files when checking URLs. This is useful for dynamically-generated web pages, where each retrieval creates a new, different HTML file.</dd> 
<dt><code>-a</code> | <code>--add-url-command</code></dt> 
<dd>Add \url{} commands to url tags in BibTeX export.</dd> 
<dt><code>-i</code> | <code>--skip-notes-with-isbn-and-issn</code></dt> 
<dd>When reading the BibTeX file, ignore &quot;note&quot; items with ISBN and ISSN.</dd> 
<dt><code>-I</code> | <code>--add-notes-with-isbn-and-issn</code></dt> 
<dd>When writing a BibTeX file, create &quot;note&quot; items with ISBN and ISSN.</dd> 
<dt><code>-q</code> | <code>--quiet</code></dt> 
<dd>Reduces output verbosity.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Prints command-line parameters.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Prints program version.</dd>
</dl> <h2>COMMANDS</h2>
<p>After startup, bibtexconv accepts the following commands from standard input (not as command-line arguments!):</p>
<dl> 
<dt>cite key [custom1 ... custom9]</dt> 
<dd>Select specific entry in the input BibTeX file, given by key. Optionally, up to nine custom strings may be attached to the selected entry.</dd> 
<dt>citeAll</dt> 
<dd>Select all entries in the input BibTeX file.</dd> 
<dt>clear</dt> 
<dd>Remove all selected citations, i.e. no citation will be selected.</dd> 
<dt>sort key/[A|D] ...</dt> 
<dd>Sort the selected citations, according to key and ascending (A) or descending (D) ordering. The key corresponds to a key in the BibTeX file. Multiple keys may be defined, e.g. sort year/D month/D day/D title/A.</dd> 
<dt>echo string</dt> 
<dd>Write given string to standard output.</dd> 
<dt>export</dt> 
<dd>Export selected entries to standard output, according to configured printing template.</dd> 
<dt>include file</dt> 
<dd>Include another export script, given by file name.</dd> 
<dt>monthNames jan feb mar apr may jun jul aug sep oct nov dec</dt> 
<dd>Changes textual representation of month names. This is necessary when non-English names are required for export.</dd> 
<dt>nbsp</dt> 
<dd>Changes textual representation of the &quot;non-breakable space&quot;, for example &amp;nbsp; in HTML or ~ in BibTeX.</dd> 
<dt>templatenew</dt> 
<dd>Begin a new template definition. Initially, the template will be empty.</dd> 
<dt>template+ template_string</dt> 
<dd>Add the provided template string to the template. template+ allows one to define a complex template consisting of multiple template+ lines, to enhance readability. Within the template, the following placeholders can be used: <dl> 
<dt>%{abstract}</dt> 
<dd>Insert the BibTeX &quot;abstract&quot; content (i.e. the abstract of the publication).</dd> 
<dt>%{address}</dt> 
<dd>Insert the BibTeX &quot;address&quot; content (i.e. the address of the publication, usually the conference or publisher location).</dd> 
<dt>%{booktitle}</dt> 
<dd>Insert the BibTeX &quot;booktitle&quot; content (i.e. the book title of the publication).</dd> 
<dt>%{custom-1} | ... | %{custom-9}</dt> 
<dd>Insert the corresponding value provided as custom1 ... custom9 to the &quot;cite&quot; command. Some conversions may be applied when using &quot;xmlStyle&quot; (see below).</dd> 
<dt>%{custom-1-as-is} | ... | %{custom-9-as-is}</dt> 
<dd>Insert the corresponding value provided as custom1 ... custom9 to the &quot;cite&quot; command. No conversions are applied.</dd> 
<dt>%{day}</dt> 
<dd>Insert the BibTeX &quot;day&quot; content (i.e. the publication day of the publication).</dd> 
<dt>%{doi}</dt> 
<dd>Insert the BibTeX &quot;doi&quot; content (i.e. the DOI number of the publication).</dd> 
<dt>%{edition}</dt> 
<dd>Insert the BibTeX &quot;edition&quot; content (i.e. the edition of the publication).</dd> 
<dt>%{editor}</dt> 
<dd>Insert the BibTeX &quot;editor&quot; content (i.e. the editor of the publication).</dd> 
<dt>%{howpublished}</dt> 
<dd>Insert the BibTeX &quot;howpublished&quot; content (i.e. the publication type of the publication).</dd> 
<dt>%{institution}</dt> 
<dd>Insert the BibTeX &quot;institution&quot; content (i.e. the institution of the publication).</dd> 
<dt>%{isbn}</dt> 
<dd>Insert the BibTeX &quot;isbn&quot; content (i.e. the ISBN of the publication).</dd> 
<dt>%{issn}</dt> 
<dd>Insert the BibTeX &quot;issn&quot; content (i.e. the ISSN of the publication).</dd> 
<dt>%{issue}</dt> 
<dd>Insert the BibTeX &quot;issue&quot; content (i.e. the issue of the publication).</dd> 
<dt>%{journal}</dt> 
<dd>Insert the BibTeX &quot;journal&quot; content (i.e. the journal containing the publication).</dd> 
<dt>%{keywords}</dt> 
<dd>Insert the BibTeX &quot;keywords&quot; content (i.e. the keywords of the publication).</dd> 
<dt>%{language}</dt> 
<dd>Insert the BibTeX &quot;language&quot; content (i.e. the language of the publication).</dd> 
<dt>%{location}</dt> 
<dd>Insert the BibTeX &quot;location&quot; content (i.e. the location of the publication, usually the publisher location).</dd> 
<dt>%{month}</dt> 
<dd>Insert the BibTeX &quot;month&quot; content (i.e. the publication month of the publication).</dd> 
<dt>%{note}</dt> 
<dd>Insert the BibTeX &quot;note&quot; content (i.e. some additional information about the publication).</dd> 
<dt>%{number}</dt> 
<dd>Insert the BibTeX &quot;number&quot; content (i.e. the number of the publication).</dd> 
<dt>%{numpages}</dt> 
<dd>Insert the BibTeX &quot;numpages&quot; content (i.e. the number of pages of the publication).</dd> 
<dt>%{organization}</dt> 
<dd>Insert the BibTeX &quot;organization&quot; content (i.e. the organization of the publication).</dd> 
<dt>%{pages}</dt> 
<dd>Insert the BibTeX &quot;pages&quot; content (i.e. the pages range of the publication).</dd> 
<dt>%{publisher} | %{$}</dt> 
<dd>Insert the BibTeX &quot;publisher&quot; content (i.e. the publisher of the publication).</dd> 
<dt>%{school}</dt> 
<dd>Insert the BibTeX &quot;school&quot; content (i.e. the school of the publication).</dd> 
<dt>%{series}</dt> 
<dd>Insert the BibTeX &quot;series&quot; content (i.e. the series of the publication).</dd> 
<dt>%{title}</dt> 
<dd>Insert the BibTeX &quot;title&quot; content (i.e. the title of the publication).</dd> 
<dt>%{type}</dt> 
<dd>Insert the BibTeX &quot;type&quot; content (i.e. the type of the publication).</dd> 
<dt>%{url}</dt> 
<dd>Insert the BibTeX &quot;url&quot; content (i.e. the url of the publication).</dd> 
<dt>%{url.checked}</dt> 
<dd>Insert the BibTeX &quot;url.checked&quot; content. It contains the date of the last URL check. This field is a custom field used by BibTeXConv.</dd> 
<dt>%{url.keywords}</dt> 
<dd>Insert the BibTeX &quot;url.keywords&quot; content. This field contains the keywords of the download from &quot;url&quot; (e.g. PDF keywords in a PDF file). This field is a custom field used by BibTeXConv.</dd> 
<dt>%{url.md5}</dt> 
<dd>Insert the BibTeX &quot;url.md5&quot; content. It contains the MD5 sum of the download from &quot;url&quot;. This field is a custom field used by BibTeXConv.</dd> 
<dt>%{url.mime}</dt> 
<dd>Insert the BibTeX &quot;url.mime&quot; content. It contains the MIME type of the download from &quot;url&quot;, e.g. &quot;application/pdf&quot; for PDF. This field is a custom field used by BibTeXConv.</dd> 
<dt>%{url.pagesize}</dt> 
<dd>Insert the BibTeX &quot;url.pagesize&quot; content. It contains the paper format of the download from &quot;url&quot;, e.g. &quot;595.276 x 841.89 pts (A4)&quot; for DIN A4 or &quot;612 x 792 pts (letter)&quot; for US Letter. This field is a custom field used by BibTeXConv.</dd> 
<dt>%{url.size}</dt> 
<dd>Insert the BibTeX &quot;url.checked&quot; content. It contains the date of the last URL check. This field is a custom field used by BibTeXConv.</dd> 
<dt>%{content-language}</dt> 
<dd>Insert the BibTeX &quot;content-language&quot; content. It contains the language of the actual publication content. For instance, &quot;content-language&quot; could be &quot;chinese&quot;, while title and abstract (given by &quot;language&quot;) is &quot;english&quot;. This field is a custom field used by BibTeXConv.</dd> 
<dt>%{urn}</dt> 
<dd>Insert the BibTeX &quot;urn&quot; content. This field contains the Uniform Resource Name (URN) number, used by many national libraries. This field is a custom field used by BibTeXConv.</dd> 
<dt>%{volume}</dt> 
<dd>Insert the BibTeX &quot;volume&quot; content (i.e. the volume of the publication).</dd> 
<dt>%{year}</dt> 
<dd>Insert the BibTeX &quot;year&quot; content (i.e. the publication year of the publication).</dd> </dl> <p>The template allows the evaluation of blocks, with and without error containment:</p> <dl> 
<dt>[ ... ]: Blocks with error containment</dt> 
<dd>Blocks in square brackets are evaluated. If a referenced placeholder, e.g. %{url}, does not exist, the block will be emptied. This allows one to add content, e.g. the URL, if it exists in the BibTeX reference, but produce nothing if this information is unavailable.</dd> 
<dt>( ... ): Blocks without error containment</dt> 
<dd>Like [ ... ], but if the evaluation fails, the failure is propagated to the next upper level. That is, a construct like [ ... ( ... )] will produce no output if the inner block evaluation fails (and therefore the parentheses propagate the failure to the next upper block). In contrast, [ ... [ ... ]] would only result in an empty inner block. <br/> Note: Parentheses in the template need to be escaped, i.e. \( and \). Unescaped parentheses are interpreted as block definition!</dd> </dl> <p>Furthermore, by using blocks, some conditional evaluation is possible:</p> <dl> 
<dt>%{is?COMPARISON}</dt> 
<dd>Success, if the block until the placeholder is equal to COMPARISON.</dd> 
<dt>%{is-not?COMPARISON}</dt> 
<dd>Success, if the block until the placeholder is not equal to COMPARISON.</dd> 
<dt>%{is-less-than?COMPARISON}</dt> 
<dd>Success, if the block until the placeholder is less than COMPARISON.</dd> 
<dt>%{is-less-than-or-equal?COMPARISON}</dt> 
<dd>Success, if the block until the placeholder is less than or equal COMPARISON.</dd> 
<dt>%{is-greater-than?COMPARISON}</dt> 
<dd>Success, if the block until the placeholder is greater than COMPARISON.</dd> 
<dt>%{is-greater-than-or-equal?COMPARISON}</dt> 
<dd>Success, if the block until the placeholder is greater or equal COMPARISON.</dd> 
<dt>%{map:NAME}</dt> 
<dd>Success, if the mapping NAME contains a mapping from the block until the placeholder. The block is evaluated to this mapping.</dd> </dl> <p>Finally, for handling the authors list of a publication, some special placeholders can be used:</p> <dl> 
<dt>%{begin-author-loop}</dt> 
<dd>Begin loop over all authors. Within the loop, the following placeholders apply to the current author in the loop.</dd> 
<dt>%{author-family-name}</dt> 
<dd>Insert the current author's family name.</dd> 
<dt>%{author-give-name}</dt> 
<dd>Insert the current author's given name.</dd> 
<dt>%{is-first-author?}</dt> 
<dd>Success, if the current author is the first author.</dd> 
<dt>%{is-not-first-author?}</dt> 
<dd>Success, if the current author is not the first author.</dd> 
<dt>%{is-last-author?}</dt> 
<dd>Success, if the current author is the last author.</dd> 
<dt>%{is-not-last-author?}</dt> 
<dd>Success, if the current author is not the last author.</dd> 
<dt>%{end-author-loop}</dt> 
<dd>End the author loop started with %{begin-author-loop}.</dd> </dl> </dd> 
<dt>header header_string</dt> 
<dd>Add the provided header string before each exported publication entry.</dd> 
<dt>trailer trailer_string</dt> 
<dd>Add the provided trailer string after each exported publication entry.</dd> 
<dt>utf8Style</dt> 
<dd>Use UTF-8 style conventions, i.e. export characters without conversion.</dd> 
<dt>xmlStyle</dt> 
<dd>Use XML style conventions, i.e. export characters with some conversions to handle special characters not allowed in XML (e.g. &quot;&amp;amp;&quot; for &quot;&amp;&quot;, &quot;&amp;lt;&quot; for &lt;, etc.).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Have a look into /usr/share/doc/bibtexconv/examples/ (or corresponding path of your system) for example export scripts. The export scripts contain the commands which are read by bibtexconv from standard input.</p>
<dl> 
<dt>bibtexconv \</dt> 
<dd>/usr/share/doc/bibtexconv/examples/ExampleReferences.bib \ <br/> --export-to-bibtex=UpdatedReferences.bib \ <br/> --check-urls --only-check-new-urls --non-interactive <br/> Checks URLs of all entries in /usr/share/doc/bibtexconv/examples/ExampleReferences.bib, adds MD5, size and MIME type items and writes the results to UpdatedReferences.bib.</dd> 
<dt>bibtexconv \</dt> 
<dd>/usr/share/doc/bibtexconv/examples/ExampleReferences.bib \ <br/> &lt;/usr/share/doc/bibtexconv/examples/web-example1.export &gt;MyPublications.html <br/> Uses export script /usr/share/doc/bibtexconv/examples/web-example1.export to export references from /usr/share/doc/bibtexconv/examples/ExampleReferences.bib to MyPublications.html as XHTML 1.1.</dd> 
<dt>bibtexconv \</dt> 
<dd>/usr/share/doc/bibtexconv/examples/ExampleReferences.bib \ <br/> &lt;/usr/share/doc/bibtexconv/examples/text-example.export &gt;MyPublications.txt <br/> Uses export script /usr/share/doc/bibtexconv/examples/text-example.export to export references from /usr/share/doc/bibtexconv/examples/ExampleReferences.bib to MyPublications.txt as plain text.</dd> 
<dt>bibtexconv \</dt> 
<dd>/usr/share/doc/bibtexconv/examples/ExampleReferences.bib \ <br/> &lt;/usr/share/doc/bibtexconv/examples/yaml-example.export &gt;MyPublications.yaml <br/> Uses export script /usr/share/doc/bibtexconv/examples/yaml-example.export to export references from /usr/share/doc/bibtexconv/examples/ExampleReferences.bib to MyPublications.yaml as YAML file according to Debian Upstream MEtadata GAthered with YAml (UMEGAYA) format (see https://wiki.debian.org/UpstreamMetadata).</dd> 
<dt>bibtexconv \</dt> 
<dd>/usr/share/doc/bibtexconv/examples/ExampleReferences.bib \ <br/> --non-interactive --export-to-separate-xmls=reference. <br/> Convert all references to XML references to be includable in IETF Internet Drafts. For each reference, an own file is generated, named with the prefix &quot;reference.&quot;, for example reference.Globecom2010.xml for entry Globecom2010.</dd> 
<dt>bibtexconv \</dt> 
<dd>/usr/share/doc/bibtexconv/examples/ExampleReferences.bib \ <br/> --non-interactive --export-to-separate-bibtexs= <br/> Convert all references to BibTeX references. For each reference, an own file is generated, named with the prefix &quot;&quot;, for example Globecom2010.bib for entry Globecom2010.</dd>
</dl>
