---
title: "EBook::Tools(3)"
name: "ebook-tools"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ebook-tools/"
description: "EBook::Tools – Object class for manipulating and generating E-books"
---

<p>EBook::Tools – Object class for manipulating and generating E-books</p> <h2>DESCRIPTION</h2>
<p>This module provides an object interface and a number of related procedures intended to create or modify documents centered around the International Digital Publishing Forum (IDPF) standards, currently both OEBPS v1.2 and OPS/OPF v2.0.</p> <h2>SYNOPSIS</h2>
<pre><code> use EBook::Tools qw(split_metadata system_tidy_xml);
 $EBook::Tools::tidysafety = 2;
 my $opffile = split_metadata('ebook.html');
 my $otheropffile = 'alternate.opf';
 my $retval = system_tidy_xml($opffile,'tidy-backup.xml');
 my $ebook = EBook::Tools-&gt;new($opffile);
 $ebook-&gt;fix_opf20;
 $ebook-&gt;fix_misc;
 $ebook-&gt;print;
 $ebook-&gt;save;
 $ebook-&gt;init($otheropffile);
 $ebook-&gt;fix_oeb12;
 $ebook-&gt;gen_epub;</code></pre><h2>DEPENDENCIES</h2> <h3>Perl Modules</h3>
<dl> 
<dt>Archive::Zip</dt> 
 
<dt>Data::UUID (or OSSP::UUID)</dt> 
 
<dt>Date::Manip</dt> 
<dd>Note that Date::Manip will die on MS Windows system unless the TZ environment variable is set in a specific manner. See: <p>http://search.cpan.org/perldoc?Date::Manip#TIME_ZONES</p> </dd> 
<dt>File::MimeInfo</dt> 
 
<dt>HTML::Parser</dt> 
 
<dt>Lingua::EN::NameParse</dt> 
 
<dt>Tie::IxHash</dt> 
 
<dt>Time::Local</dt> 
 
<dt>URI::Escape</dt> 
 
<dt>XML::Twig</dt> 

</dl> <h3>Other Programs</h3>
<dl> 
<dt>Tidy</dt> 
<dd>The command &quot;tidy&quot; needs to be available, and ideally on the path. If it isn't on the path, package variable &quot;$tidycmd&quot; can be set to its absolute path. If tidy cannot be found, &quot;<b>system_tidy_xml()</b>&quot; and &quot;<b>system_tidy_xhtml()</b>&quot; will be nonfunctional.</dd>
</dl> <h2>CONFIGURABLE PACKAGE VARIABLES</h2>
<dl> 
<dt>%bisacsubjects</dt> 
<dd>A mapping of lowercase BISAC codes and text descriptions to standard capitalized text descriptions. As BISG claims copyright on this and does not allow the lists to be redistributed, this list must be downloaded and cached locally via &quot;ebook dlbisac&quot; before it is available. <p>Running the unit tests will cause this to happen automatically.</p> </dd> 
<dt>%bisactolc</dt> 
<dd>An extremely incomplete mapping of lowercase BISAC codes and text descriptions to Library of Congress standard subjects.</dd> 
<dt>%booktypes</dt> 
<dd>A hash mapping all-lowercase terms to a standard vocabulary to be used in &lt;dc:type&gt; elements.</dd> 
<dt>%dcelements12</dt> 
<dd>A tied IxHash mapping an all-lowercase list of Dublin Core metadata element names to the capitalization dictated by the OEB 1.2 specification, used by the <b>fix_oeb12()</b> and <b>fix_oeb12_dcmeta()</b> methods. Changing the tags in this list will change the tags recognized and placed inside the &lt;dc-metadata&gt; element. <p>Order is preserved and significant -- fix_oeb12 will output DC metadata elements in the same order as in this hash, though order for tags of the same name is preserved from the input file.</p> </dd> 
<dt>%dcelements20</dt> 
<dd>A tied IxHash mapping an all-lowercase list of Dublin Core metadata element names to the all-lowercase form dictated by the OPF 2.0 specification (which means it maps the all-lowercase tags to themselves). It is used by the <b>fix_opf20()</b> and <b>fix_opf20_dcmeta()</b> methods. Changing the tags in this list will change the tags recognized and placed directly under the &lt;metadata&gt; element. <p>Order is preserved and significant -- fix_opf20 will output DC metadata elements in the same order as in this hash, though order for tags of the same name is preserved from the input file.</p> </dd> 
<dt>%lcsubjects</dt> 
<dd>An extremely incomplete mapping of lowercase terms to Library of Congress subject classifications. This is used for automatic normalization of subject elements. Every value in the hash has a lowercase representation of itself as a key in addition to any aliases. <p>This MUST NOT contain mappings from BISAC codes or descriptors to Library of Congress subjects. Use %bisactolc for that.</p> </dd> 
<dt>%nonxmlentity2char</dt> 
<dd>This is the %entity2char conversion map from HTML::Entities with the 5 pre-defined XML entities (amp, gt, lt, quot, apos) removed. This is used during by &quot;<b>init()</b>&quot; to sanitize the OPF file data before parsing. This hash can be modified to allow and convert other non-standard entities to unicode characters. See HTML::Entities for details.</dd> 
<dt>%publishermap</dt> 
<dd>A hash mapping known variants of publisher names to a canonical form, used by &quot;<b>fix_publisher()</b>&quot;, and thus also indirectly by &quot;<b>fix_misc()</b>&quot;. <p>Keys should be entered in lowercase. The hash can also be set empty to prevent <b>fix_publisher()</b> from taking any action at all.</p> </dd> 
<dt>%referencetypes</dt> 
<dd>A hash mapping valid OPF 2.0 reference types to themselves, along with common variants to standard types.</dd> 
<dt>%relatorcodes</dt> 
<dd>A hash mapping the MARC Relator Codes (see: http://www.loc.gov/marc/relators/relacode.html) to their descriptive names.</dd> 
<dt>%sexcodes</dt> 
<dd>A hash normalizing subject tags for erotic fiction, as used by StoriesOnline, ASSTR, and Literotica, among others. <p>Unlike the other mappings, this one is *not* lowercased, and the keys are case-sensitive. The hash maps only to the canonical base code, but subject normalization will also add a prefix, defaulting to the BISAC format of 'FICTION / Erotica / '.</p> </dd> 
<dt>%strangenames</dt> 
 
<dt>%strangefileas</dt> 
<dd>Hashes mapping mapping known incorrect outputs of name normalization to correct format. The first handles the main name display, the second the file-as output.</dd> 
<dt>$tidycmd</dt> 
<dd>The tidy executable name. This has to be a fully qualified pathname if tidy isn't on the path. Defaults to 'tidy'.</dd> 
<dt>$tidyxhtmlerrors</dt> 
<dd>The name of the error output file from <b>system_tidy_xhtml()</b>. Defaults to 'tidyxhtml-errors.txt'</dd> 
<dt>$tidyxmlerrors</dt> 
<dd>The name of the error output file from <b>system_tidy_xml()</b>. Defaults to 'tidyxml-errors.txt'</dd> 
<dt>$tidysafety</dt> 
<dd>The safety level to use when running tidy (default is 1). Potential values are:</dd>
</dl> <dl> 
<dt>&quot;$tidysafety &lt; 1&quot;:</dt> 
<dd>No checks performed, no error files kept, works like a clean tidy -m <p>This setting is DANGEROUS!</p> </dd> 
<dt>&quot;$tidysafety == 1&quot;:</dt> 
<dd>Overwrites original file if there were no errors, but even if there were warnings. Keeps a log of errors, but not warnings.</dd> 
<dt>&quot;$tidysafety == 2&quot;:</dt> 
<dd>Overwrites original file if there were no errors, but even if there were warnings. Keeps a log of both errors and warnings.</dd> 
<dt>&quot;$tidysafety == 3&quot;:</dt> 
<dd>Overwrites original file only if there were no errors or warnings. Keeps a log of both errors and warnings.</dd> 
<dt>$tidysafety = 4&gt;:</dt> 
<dd>Never overwrites original file. Keeps a log of both errors and warnings.</dd>
</dl> 
<dl> 
<dt>%validspecs</dt> 
<dd>A hash mapping valid specification strings to themselves, primarily used to undefine unrecognized values. Default valid values are 'OEB12' and 'OPF20'.</dd>
</dl> <h2>CONSTRUCTORS AND INITIALIZATION</h2> <h3>new($filename)</h3>
<p>Instantiates a new EBook::Tools object. If $filename is specified, it will also immediately initialize itself via the &quot;init&quot; method.</p> <h3>init($filename)</h3>
<p>Initializes the object from an existing OPF file. If $filename is specified and exists, the OEB object will be set to read and write to that file before attempting to initialize. Otherwise, if the object currently points to an OPF file it will use that name. If there is no OPF filename data, and $filename was not specified, it will make a last-ditch attempt to find an OPF file first by looking in META-INF/container.xml, and if nothing is found there, by looking in the current directory for a single OPF file.</p>
<p>If no such files or found (or more than one is found), the initialization croaks.</p> <h3>init_blank(%args)</h3>
<p>Initializes an object containing nothing more than the basic OPF framework, suitable for adding new documents when creating an e-book from scratch.</p>
<p><i>Arguments</i></p>
<p>&quot;init_blank&quot; takes up to three optional named arguments:</p>
<dl> 
<dt>&quot;opffile&quot;</dt> 
<dd>This specifies the OPF filename to use. If not specified, defaults to 'content.opf'</dd> 
<dt>&quot;author&quot;</dt> 
<dd>This specifies the content of the initial dc:creator element. If not specified, defaults to &quot;Unknown Author&quot;.</dd> 
<dt>&quot;title&quot;</dt> 
<dd>This specifies the content of the initial dc:title element. If not specified, defaults to &quot;Unknown Title&quot;.</dd>
</dl>
<p><i>Example</i></p>

<pre> init_blank('opffile' =&gt; 'newfile.opf',
            'title' =&gt; 'The Great Unknown');
</pre> <h2>ACCESSOR METHODS</h2>
<p>The following methods return data deeper in the structure than the auto-accessors, but still do not modify any object data or files.</p> <h3>adult()</h3>
<p>Returns the text of the Mobipocket-specific &lt;Adult&gt; element, if it exists. Expected values are 'yes' and undef.</p> <h3>contributor_list()</h3>
<p>Returns a list containing the text of all dc:contributor elements (case-insensitive) or undef if none are found.</p>
<p>In scalar context, returns the first contributor, not the last.</p> <h3>coverimage()</h3>
<p>Returns the href to the cover image, or undef if none is found.</p>
<p>Checks the following in order:</p>
<dl> 
<dt>&lt;reference type=&quot;other.ms-coverimage-standard&quot;&gt;</dt> 
 
<dt>&lt;EmbeddedCover&gt;</dt> 
 
<dt>&lt;meta name=&quot;cover&quot;&gt; (as href)</dt> 
 
<dt>&lt;meta name=&quot;cover&quot;&gt; (as item id)</dt> 

</dl> <h3>date_list(%args)</h3>
<p>Returns the text of all dc:date elements (case-insensitive) matching the specified attributes.</p>
<p>In scalar context, returns the first match, not the last.</p>
<p>Returns undef if no matches are found.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;id&quot; - 'id' attribute that must be matched exactly for the result to be added to the list</li> <li>&quot;event&quot; 'opf:event' or 'event' attribute that must be matched exactly for the result to be added to the list</li>
</ul>
<p>If both arguments are specified a value is added to the list if it matches either one (i.e. the logic is OR).</p> <h3>description()</h3>
<p>Returns the description of the e-book, if set, or undef otherwise.</p> <h3>element_list(%args)</h3>
<p>Returns a list containing the text values of all elements matching the specified criteria.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;cond&quot; <p>The XML::Twig search condition used to find the elements. Typically this is just the GI (tag) of the element you wish to find, but it can also be a &quot;qr//&quot; expression, coderef, or anything else that XML::Twig can work with. See the XML::Twig documentation for details.</p> <p>If this is not specified, an error is added and the method returns undef.</p> </li> <li>&quot;id&quot; (optional) <p>'id' attribute that must be matched exactly for the result to be added to the list</p> </li> <li>&quot;scheme&quot; (optional) <p>'opf:scheme' or 'scheme' attribute that must be matched exactly for the result to be added to the list</p> </li> <li>&quot;event&quot; (optional) <p>'opf:event' or 'event' attribute that must be matched exactly for the result to be added to the list</p> </li>
</ul>
<p>If more than one of the arguments &quot;id&quot;, &quot;scheme&quot;, or &quot;event&quot; are specified a value is added to the list if it matches any one (i.e. the logic is OR).</p> <h3>errors()</h3>
<p>Returns an arrayref containing any generated error messages.</p> <h3>identifier()</h3>
<p>Returns the text of the dc:identifier element pointed to by the 'unique-identifier' attribute of the root 'package' element, or undef if it could not be located.</p> <h3>isbn_list(%args)</h3>
<p>Returns a list of all ISBNs matching the specified attributes. See &quot;<b>twigelt_is_isbn()</b>&quot; for a detailed description of how the ISBN elements are found.</p>
<p>Returns undef if no matches are found.</p>
<p>In scalar context returns the first match, not the last.</p>
<p>See also &quot;isbns(%args)&quot;.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;id&quot; (optional) <p>'id' attribute that must be matched exactly for the result to be added to the list</p> </li> <li>&quot;scheme&quot; (optional) <p>'opf:scheme' or 'scheme' attribute that must be matched exactly for the result to be added to the list</p> </li>
</ul>
<p>If both arguments are specified a value is added to the list if it matches either one (i.e. the logic is OR).</p> <h3>isbns(%args)</h3>
<p>Returns all of the ISBN identifiers matching the specificied attributes as a list of hashrefs, with one hash per ISBN identifier presented in the order that the identifiers are found. The hash keys are 'id' (containing the value of the 'id' attribute), 'scheme' (containing the value of either the 'opf:scheme' or 'scheme' attribute, whichever is found first), and 'isbn' (containing the text of the element).</p>
<p>If no entries are found, returns undef.</p>
<p>In scalar context returns the first match, not the last.</p>
<p>See also &quot;isbn_list(%args)&quot;.</p>
<p><i>Arguments</i></p>
<p>isbns() takes two optional named arguments:</p>
<ul> <li>&quot;id&quot; - 'id' attribute that must be matched exactly for the result to be added to the list</li> <li>&quot;scheme&quot; - 'opf:scheme' or 'scheme' attribute that must be matched exactly for the result to be added to the list</li>
</ul>
<p>If both arguments are specified a value is added to the list if it matches either one (i.e. the logic is OR).</p> <h3>languages()</h3>
<p>Returns a list containing the text of all dc:language (case-insensitive) entries, or undef if none are found.</p>
<p>In scalar context returns the first match, not the last.</p> <h3>manifest(%args)</h3>
<p>Returns all of the items in the manifest as a list of hashrefs, with one hash per manifest item in the order that they appear, where the hash keys are 'id', 'href', and 'media-type', each returning the appropriate attribute, if any.</p>
<p>In scalar context, returns the first match, not the last.</p>
<p><i>Arguments</i></p>
<p>manifest() takes four optional named arguments:</p>
<ul> <li>&quot;id&quot; - 'id' attribute to match</li> <li>&quot;href&quot; - 'href' attribute to match</li> <li>&quot;mtype&quot; - 'media-type' attribute to match</li> <li>&quot;logic&quot; - logic to use (valid values are 'and' or 'or', default: 'and')</li>
</ul>
<p>If any of the named arguments are specified, manifest() will return only items matching the specified criteria. This is an exact case-sensitive match, but it can (especially in the case of mtype) still return multiple elements.</p>
<p><i>Return values</i></p>
<p>Returns undef if there is no &lt;manifest&gt; element directly underneath &lt;package&gt;, or if &lt;manifest&gt; contains no items.</p>
<p><i>See also</i></p>
<p>&quot;<b>manifest_hrefs()</b>&quot;, &quot;<b>spine()</b>&quot;</p>
<p><i>Example</i></p>

<pre> @manifest = $ebook-&gt;manifest(id =&gt; 'ncx',
                              mtype =&gt; 'text/xml',
                              logic =&gt; 'or');
</pre> <h3>manifest_hrefs()</h3>
<p>Returns a list of all of the hrefs in the current OPF manifest, or the empty list if none are found.</p>
<p>In scalar context returns the first href, not the last.</p>
<p>See also: manifest(), spine_idrefs()</p> <h3>opf_namespace()</h3>
<p>Some OPF generators explicity assign 'opf:' in the gi as a prefix on OPF elements. This makes later parsing more complex and is unnecessary, so this is stripped before any parsing takes place.</p> <h3>opfdir()</h3>
<p>Returns the full filesystem path to the directory where the OPF metadata file will be stored, or undef if either the top-level directory or the OPF subdirectory is not found.</p> <h3>opffile()</h3>
<p>Returns the name of the file where the OPF metadata will be stored or undef if no value is found..</p> <h3>opfpath()</h3>
<p>Returns the full filesystem path to the file where the OPF metadata will be stored or undef if either the top level directory or the OPF filename is not found.</p> <h3>primary_author()</h3>
<p>Finds the primary author of the book, defined as the first 'dc:creator' entry (case-insensitive) where either the attribute opf:role=&quot;aut&quot; or role=&quot;aut&quot;, or the first 'dc:creator' entry if no entries with either attribute can be found. Entries must actually have text to be considered.</p>
<p>In list context, returns a two-item list, the first of which is the text of the entry (the author name), and the second element of which is the value of the 'opf:file-as' or 'file-as' attribute (where 'opf:file-as' is given precedence if both are present).</p>
<p>In scalar context, returns the text of the entry (the author name).</p>
<p>If no entries are found, returns undef.</p>
<p>Uses &quot;<b>twigelt_is_author()</b>&quot; in the first half of the search.</p>
<p><i>Example</i></p>

<pre> my ($fileas, $author) = $ebook-&gt;primary_author;
 my $author = $ebook-&gt;primary_author;
</pre> <h3>print_errors()</h3>
<p>Prints the current list of errors to STDERR.</p> <h3>print_warnings()</h3>
<p>Prints the current list of warnings to STDERR.</p> <h3>print_opf()</h3>
<p>Prints the OPF file to the default filehandle</p> <h3>publishers()</h3>
<p>Returns a list containing the text of all dc:publisher (case-insensitive) entries, or undef if none are found.</p>
<p>In scalar context returns the first match, not the last.</p> <h3>retailprice()</h3>
<p>Returns a two-scalar list, the first scalar being the text of the Mobipocket-specific &lt;SRP&gt; element, if it exists, and the second being the 'Currency' attribute of that element, if it exists.</p>
<p>In scalar context, returns just the text (price).</p>
<p>Returns undef if the SRP element is not found.</p> <h3>review()</h3>
<p>Returns the text of the Mobipocket-specific &lt;Review&gt; element, if it exists. Returns undef if one is not found.</p> <h3>&quot;rights('id' =&gt; 'identifier')&quot;</h3>
<p>Returns a list containing the text of all of dc:rights or dc:copyrights (case-insensitive) entries in the e-book, or undef if none are found.</p>
<p>In scalar context returns the first match, not the last.</p>
<p>If the optional named argument 'id' is specified, it will only return entries where the id attribute matches the specified identifier. Although this still returns a list, if more than one entry is found, a warning is logged.</p>
<p>Note that dc:copyrights is not a valid Dublin Core element -- it is included only because some broken Mobipocket books use it.</p> <h3>search_knownuids()</h3>
<p>Searches the OPF twig for the first dc:identifier (case-insensitive) element with an ID matching known UID IDs.</p>
<p>Returns the ID if a match is found, undef otherwise</p> <h3>search_knownuidschemes()</h3>
<p>Searches descendants of the OPF twig element for the first &lt;dc:identifier&gt; or &lt;dc:Identifier&gt; subelement with the attribute 'scheme' or 'opf:scheme' matching a known list of schemes for unique IDs</p>
<p>NOTE: this is NOT a case-insensitive search! If you have to deal with really bizarre input, make sure that you run &quot;<b>fix_oeb12()</b>&quot; or &quot;<b>fix_opf20()</b>&quot; before calling &quot;<b>fix_packageid()</b>&quot; or &quot;<b>fix_misc()</b>&quot;.</p>
<p>Returns the ID if a match is found, undef otherwise.</p> <h3>spec()</h3>
<p>Returns the version of the OEB specification currently in use. Valid values are &quot;OEB12&quot; and &quot;OPF20&quot;. This value will default to undef until &quot;fix_oeb12&quot; or &quot;fix_opf20&quot; is called, as there is no way for the object to know what specification is being conformed to (if any) until it attempts to enforce it.</p> <h3>spine()</h3>
<p>Returns all of the manifest items referenced in the spine as a list of hashrefs, with one hash per manifest item in the order that they appear, where the hash keys are 'id', 'href', and 'media-type', each returning the appropriate attribute, if any.</p>
<p>In scalar context, returns the first item, not the last.</p>
<p>Returns undef if there is no &lt;spine&gt; element directly underneath &lt;package&gt;, or if &lt;spine&gt; contains no itemrefs. If &lt;spine&gt; exists, but &lt;manifest&gt; does not, or a spine itemref exists but points an ID not found in the manifest, <b>spine()</b> logs an error and returns undef.</p>
<p>See also: &quot;<b>spine_idrefs()</b>&quot;, &quot;<b>manifest()</b>&quot;</p> <h3>spine_idrefs()</h3>
<p>Returns a list of all of the idrefs in the current OPF spine, or the empty list if none are found.</p>
<p>In scalar context, returns the first idref, not the last.</p>
<p>See also: &quot;<b>spine()</b>&quot;, &quot;<b>manifest_hrefs()</b>&quot;</p> <h3>subject_list()</h3>
<p>Returns a list containing the text of all dc:subject elements or undef if none are found.</p>
<p>In scalar context, returns the first subject, not the last.</p> <h3>title()</h3>
<p>Returns the title of the e-book, or undef if no dc:title element (case-insensitive) exists. If a dc:title element exists, but contains no text, returns an empty string.</p> <h3>twig()</h3>
<p>Returns the raw XML::Twig object used to store the OPF metadata.</p>
<p>Although this twig can be manipulated via the standard XML::Twig methods, doing so requires caution and is not recommended. In particular, changing the root element from here will cause the EBook::Tools internal twig and twigroot attributes to become unlinked and the result of any subsequent action is not defined.</p> <h3>twigcheck()</h3>
<p>Croaks showing the calling location unless $self has both a twig and a twigroot, and the twigroot is &lt;package&gt;. Used as a sanity check for methods that use twig or twigroot.</p> <h3>twigroot()</h3>
<p>Returns the raw XML::Twig root element used to store the OPF metadata.</p>
<p>This twig element can be manipulated via the standard XML::Twig::Elt methods, but care should be taken not to attempt to cut this element from its twig as doing so will cause the EBook::Tools internal twig and twigroot attributes to become unlinked and the result of any subsequent action is not defined.</p> <h3>warnings()</h3>
<p>Returns an arrayref containing any generated warning messages.</p> <h2>MODIFIER METHODS</h2>
<p>Unless otherwise specified, all modifier methods return undef if an error was added to the error list, and true otherwise (even if a warning was added to the warning list).</p> <h3>&quot;add_document($href,$id,$mediatype)&quot;</h3>
<p>Adds a document to the OPF manifest and spine, creating &lt;manifest&gt; and &lt;spine&gt; if necessary. To add an item only to the OPF manifest, see <b>add_item()</b>.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$href</dt> 
<dd>The href to the document in question. Usually, this is just a filename (or relative path and filename) of a file in the current working directory. If you are planning to eventually generate a .epub book, all hrefs MUST be in or below the current working directory. <p>The method returns undef if $href is not defined or empty.</p> </dd> 
<dt>$id</dt> 
<dd>The XML ID to use. If not specified, defaults to the href with invalid characters removed. <p>This must be unique not only to the manifest list, but to every element in the OPF file. If a duplicate ID exists, the method sets an error and returns undef.</p> </dd> 
<dt>$mediatype (optional)</dt> 
<dd>The mime type of the document. If not specified, will attempt to autodetect the mime type, and if that fails, will default to 'application/xhtml+xml'.</dd>
</dl> <h3>add_error(@errors)</h3>
<p>Adds @errors to the list of object errors. Each member of @errors should be a string containing the entire text of the error, with no ending newline.</p>
<p>SEE ALSO: &quot;<b>add_warning()</b>&quot;, &quot;<b>clear_errors()</b>&quot;, &quot;<b>clear_warnerr()</b>&quot;</p> <h3>add_identifier(%args)</h3>
<p>Creates a new dc:identifier element containing the specified text, id, and scheme.</p>
<p>If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the identifier element will be created underneath the &lt;dc-metadata&gt; in OEB 1.2 format, otherwise the title element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns the twig element containing the new identifier.</p>
<p><i>Arguments</i></p>
<p>add_identifier() takes three named arguments, one mandatory, two optional.</p>
<ul> <li>&quot;text&quot; - the text of the identifier. This is mandatory, and the method croaks if it is not present.</li> <li>&quot;scheme&quot; - 'opf:scheme' or 'scheme' attribute to be added (optional)</li> <li>&quot;id&quot; - 'id' attribute to be added. If this is specified, and the id is already in use, a warning will be added but the method will continue, removing the id attribute from the element that previously contained it.</li>
</ul> <h3>&quot;add_item($href,$id,$mediatype)&quot;</h3>
<p>Adds a document to the OPF manifest (but not spine), creating &lt;manifest&gt; if necessary. To add an item only to both the OPF manifest and spine, see <b>add_document()</b>.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$href</dt> 
<dd>The href to the document in question. Usually, this is just a filename (or relative path and filename) of a file in the current working directory. If you are planning to eventually generate a .epub book, all hrefs MUST be in or below the current working directory.</dd> 
<dt>$id</dt> 
<dd>The XML ID to use. If not specified, defaults to the href with all nonword characters removed. <p>This must be unique not only to the manifest list, but to every element in the OPF file. If a duplicate ID exists, the method sets an error and returns undef.</p> </dd> 
<dt>$mediatype (optional)</dt> 
<dd>The mime type of the document. If not specified, will attempt to autodetect the mime type, and if that fails, will set an error and return undef.</dd>
</dl> <h3>add_metadata(%args)</h3>
<p>Creates a metadata element with the specified text, attributes, and parent.</p>
<p>If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the language element will be created underneath the &lt;dc-metadata&gt; and any standard attributes will be created in OEB 1.2 format, otherwise the element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns 1 on success, returns undef if no gi or if no text was specified.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>&quot;gi&quot;</dt> 
<dd>The generic identifier (tag) of the metadata element to alter or create. If not specified, the method sets an error and returns undef.</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>The generic identifier (tag) of the parent to use for any newly created element. If not specified, defaults to 'dc-metadata' if 'dc-metadata' exists underneath 'metadata', and 'metadata' otherwise. <p>A newly created element will be created under the first element found with this gi. A modified element will be moved under the first element found with this gi.</p> <p>Newly created elements will use OPF 2.0 attribute names if the parent is 'metadata' and OEB 1.2 attribute names otherwise.</p> </dd> 
<dt>&quot;text&quot;</dt> 
<dd>This specifies the element text to set. If not specified, the method sets an error and returns undef.</dd> 
<dt>&quot;id&quot; (optional)</dt> 
<dd>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged and the ID is removed from the other location and assigned to the element.</dd> 
<dt>&quot;fileas&quot; (optional)</dt> 
<dd>This specifies the file-as attribute to set on the element.</dd> 
<dt>&quot;role&quot; (optional)</dt> 
<dd>This specifies the role attribute to set on the element.</dd> 
<dt>&quot;scheme&quot; (optional)</dt> 
<dd>This specifies the scheme attribute to set on the element.</dd>
</dl>
<p><i>Example</i></p>

<pre> $retval = $ebook-&gt;add_metadata(gi =&gt; 'AuthorNonstandard',
                                text =&gt; 'Element Text',
                                id =&gt; 'customid',
                                fileas =&gt; 'Text, Element',
                                role =&gt; 'xxx',
                                scheme =&gt; 'code');
</pre> <h3>add_subject(%args)</h3>
<p>Creates a new dc:subject element containing the specified text, code, and id.</p>
<p>If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the subject element will be created underneath the &lt;dc-metadata&gt; in OEB 1.2 format, otherwise the title element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns the twig element containing the new subject.</p>
<p><i>Arguments</i></p>
<p>add_subject() takes four named arguments, one mandatory, three optional.</p>
<ul> <li>&quot;text&quot; - the text of the subject. This is mandatory, and the method croaks if it is not present.</li> <li>&quot;scheme&quot; (optional) - 'opf:scheme' or 'scheme' attribute to be added. Be warned that neither the OEB 1.2 nor the OPF 2.0 specifications allow a scheme to be added to this element, so if this is specified, the resulting OPF file will fail to validate against either standard.</li> <li>&quot;basiccode&quot; (optional) - 'BASICCode' attribute to be added. Be warned that this is a Mobipocket-specific attribute that does not exist in either the OEB 1.2 nor the OPF 2.0 specifications, so if this is specified, the resulting OPF file will fail to validate against either standard.</li> <li>&quot;id&quot; (optional) - 'id' attribute to be added. If this is specified, and the id is already in use, a warning will be added but the method will continue, removing the id attribute from the element that previously contained it.</li>
</ul> <h3>add_warning(@newwarning)</h3>
<p>Joins @newwarning to a single string and adds it to the list of object warnings. The warning should not end with a newline newline.</p>
<p>SEE ALSO: &quot;<b>add_error()</b>&quot;, &quot;<b>clear_warnings()</b>&quot;, &quot;<b>clear_warnerr()</b>&quot;</p> <h3>clear_errors()</h3>
<p>Clear the current list of errors</p> <h3>clear_warnerr()</h3>
<p>Clear both the error and warning lists</p> <h3>clear_warnings()</h3>
<p>Clear the current list of warnings</p> <h3>delete_meta_filepos()</h3>
<p>Deletes metadata elements with the attribute 'filepos' underneath the given parent element</p>
<p>These are secondary metadata elements included in the output from mobi2html may that are not used.</p> <h3>delete_subject(%args)</h3>
<p>Deletes dc:subject and dc:Subject elements based on text content or the id, scheme, or basiccode attributes. Matches are case-sensitive.</p>
<p>Specifying multiple arguments will delete subject matching any of them.</p>
<p>This has the same potential arguments as add_subject.</p>
<p>Returns the count of elements deleted.</p> <h3>fix_creators()</h3>
<p>Normalizes creator and contributor names and file-as attributes</p>
<p>Names are normalized to 'First Last' format, while file-as attributes are normalized to 'Last, First' format.</p>
<p>This can damage some unusual names that do not match standard capitalization formats, so it is not made part of &quot;<b>fix_misc()</b>&quot;.</p> <h3>fix_dates()</h3>
<p>Standardizes all &lt;dc:date&gt; elements via <b>fix_datestring()</b>. Adds a warning to the object for each date that could not be fixed.</p>
<p>Called from &quot;<b>fix_misc()</b>&quot;.</p> <h3>fix_guide()</h3>
<p>Fixes problems related to the OPF guide elements, specifically:</p>
<ul> <li>Ensures the guide element exists</li> <li>Moves all reference elements directly underneath the guide element</li> <li>Finds nonstandard reference types and either converts them to standard or prefaces them with 'other.'</li> <li>Finds reference elements with a href with only an anchor portion and assigns them to the first spine href. This only works if the spine is in working condition, so it may be wise to run &quot;<b>fix_spine()</b>&quot; before fix_guide() if the input is expected to be very badly broken.</li>
</ul>
<p>Logs a warning if a reference href is found that does not appear in the manifest.</p> <h3>fix_languages(%args)</h3>
<p>Checks through the &lt;dc:language&gt; elements (case-insensitive) and removes any duplicates. If no &lt;dc:language&gt; elements are found, one is created.</p>
<p>TODO: Also convert language names to IANA language and region codes.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;default&quot; <p>The default language string to use when creating a new language element. If not specified, defaults to 'en'.</p> </dd>
</dl> <h3>fix_links()</h3>
<p>Checks through the links in the manifest and checks them for anything they might link to, adding anything missing to the manifest.</p>
<p>A warning is added for every manifest item missing a href.</p>
<p>If no &lt;manifest&gt; element exists directly underneath the &lt;package&gt; root, or &lt;manifest&gt; contains no items, the method logs a warning and returns undef. Otherwise, it returns 1.</p> <h3>fix_manifest()</h3>
<p>Finds all &lt;item&gt; elements and moves them underneath &lt;manifest&gt;, creating &lt;manifest&gt; if necessary.</p>
<p>Logs a warning but continues if it finds an &lt;item&gt; with a missing id or href attribute. If both id and href attributes are missing, logs a warning, skips moving the item entirely (unless it was already underneath &lt;manifest&gt;, in which case it is moved to preserve its sort order along all other items under &lt;manifest&gt;), but otherwise continues.</p> <h3>fix_metastructure_basic()</h3>
<p>Verifies that &lt;metadata&gt; exists (creating it if necessary), and moves it to be the first child of &lt;package&gt;. If additional &lt;metadata&gt; elements exist, their children are moved into the first one found and then the extras are deleted.</p>
<p>Used in &quot;<b>fix_metastructure_oeb12()</b>&quot;, &quot;<b>fix_packageid()</b>&quot;, and &quot;set_primary_author(%args)&quot;.</p> <h3>fix_metastructure_oeb12()</h3>
<p>Verifies the existence of &lt;metadata&gt;, &lt;dc-metadata&gt;, and &lt;x-metadata&gt;, creating them as needed, and making sure that &lt;metadata&gt; is a child of &lt;package&gt;, while &lt;dc-metadata&gt; and &lt;x-metadata&gt; are children of &lt;metadata&gt;.</p>
<p>Used in &quot;<b>fix_oeb12()</b>&quot; and &quot;<b>fix_mobi()</b>&quot;.</p> <h3>fix_misc()</h3>
<p>Fixes miscellaneous potential problems in OPF data. Specifically, this is a shortcut to calling &quot;<b>delete_meta_filepos()</b>&quot;, &quot;<b>fix_packageid()</b>&quot;, &quot;<b>fix_dates()</b>&quot;, &quot;<b>fix_languages()</b>&quot;, &quot;<b>fix_publisher()</b>&quot;, &quot;<b>fix_manifest()</b>&quot;, &quot;<b>fix_spine()</b>&quot;, &quot;<b>fix_subjects()</b>&quot;, &quot;<b>fix_type()</b>&quot;, &quot;<b>fix_guide()</b>&quot;, and &quot;<b>fix_links()</b>&quot;.</p>
<p>&quot;<b>fix_creators()</b>&quot; is not run from this, as it carries a risk of taking a correct name and making it incorrect.</p>
<p>The objective here is that you can run either fix_misc() and either &quot;<b>fix_oeb12()</b>&quot; or &quot;<b>fix_opf20()</b>&quot; and a perfectly valid OPF file will result from only two calls.</p> <h3>fix_mobi()</h3>
<p>Manipulates the twig to fix Mobipocket-specific issues</p>
<ul> <li>Force the OEB 1.2 structure (although not the namespace, DTD, or capitalization), so that &lt;dc-metadata&gt; and &lt;x-metadata&gt; are guaranteed to exist.</li> <li>Find and move all Mobi-specific elements to &lt;x-metadata&gt;</li> <li>If no &lt;output&gt; element exists, creates one for a utf-8 ebook</li>
</ul>
<p>Note that the forced creation of &lt;output&gt; will cause the OPF file to become noncompliant with IDPF specifications.</p> <h3>fix_oeb12()</h3>
<p>Modifies the OPF data to conform to the OEB 1.2 standard</p>
<p>Specifically, this involves:</p>
<ul> <li>adding the OEB 1.2 doctype</li> <li>removing OPF 2.0 version and namespace attributes</li> <li>setting the OEB 1.2 namespace on &lt;package&gt;</li> <li>moving all of the dc-metadata elements underneath an element with tag &lt;dc-metadata&gt;, which itself is forced to be underneath &lt;metadata&gt;, which is created if it doesn't exist.</li> <li>moving any remaining tags underneath &lt;x-metadata&gt;, again forced to be under &lt;metadata&gt;</li> <li>making the dc-metadata tags conform to the OEB v1.2 capitalization</li>
</ul> <h3>fix_oeb12_dcmetatags()</h3>
<p>Makes a case-insensitive search for tags matching a known list of DC metadata elements and corrects the capitalization to the OEB 1.2 standard. Also corrects 'dc:Copyrights' to 'dc:Rights'. See global variable $dcelements12.</p>
<p>The &quot;<b>fix_oeb12()</b>&quot; method does this also, but <b>fix_oeb12_dcmetatags()</b> is usable separately for the case where you want DC metadata elements with consistent tag names, but don't want them moved from wherever they are.</p> <h3>fix_opf20()</h3>
<p>Modifies the OPF data to conform to the OPF 2.0 standard</p>
<p>Specifically, this involves:</p>
<ul> <li>moving all of the dc-metadata and x-metadata elements directly underneath &lt;metadata&gt;</li> <li>removing the &lt;dc-metadata&gt; and &lt;x-metadata&gt; elements themselves</li> <li>lowercasing the dc-metadata tags (and fixing dc:copyrights to dc:rights)</li> <li>setting namespaces on dc-metata OPF attributes</li> <li>setting version and xmlns attributes on &lt;package&gt;</li> <li>setting xmlns:dc and xmlns:opf on &lt;metadata&gt;</li>
</ul> <h3>fix_opf20_dcmetatags()</h3>
<p>Makes a case-insensitive search for tags matching a known list of DC metadata elements and corrects the capitalization to the OPF 2.0 standard. Also corrects 'dc:copyrights' to 'dc:rights'. See package variable %dcelements20.</p>
<p>The &quot;<b>fix_opf20()</b>&quot; method does this also, but fix_opf20_dcmetatags() is usable separately for the case where you want DC metadata elements with consistent tag names, but don't want them moved from wherever they are.</p> <h3>fix_packageid()</h3>
<p>Checks the &lt;package&gt; element for the attribute 'unique-identifier', makes sure that it is mapped to a valid dc:identifier subelement, and if not, searches those subelements for an identifier to assign, or creates one if nothing can be found.</p>
<p>Requires that &lt;metadata&gt; exist. Croaks if it doesn't. Run &quot;<b>fix_oeb12()</b>&quot; or &quot;<b>fix_opf20()</b>&quot; before calling this if the input might be very broken.</p> <h3>fix_publisher()</h3>
<p>Standardizes publisher names in all dc:publisher entities, mapping known variants of a publisher's name to a canonical form via package variable %publishermap.</p>
<p>Publisher entries with no text are deleted.</p> <h3>fix_spine()</h3>
<p>Fixes problems with the OPF spine, specifically:</p>
<dl> 
<dt>Moves all &lt;itemref&gt; elements underneath &lt;spine&gt;, creating &lt;spine&gt; if necessary.</dt> 

</dl> <h3>fix_subjects()</h3>
<p>Deletes empty and duplicate subject elements and normalizes existing subject text against the known Library of Congress mappings.</p>
<p>If $self-&gt;{erotic} is true, then the book will be treated as a work of erotic fiction and the subjects will go through preprocessing against the %sexcodes package variable, normalizing matches and prepending 'FICTION / Erotica / ' (with a trailing space).</p>
<p>This method is called as a component of fix_misc().</p> <h3>fix_type()</h3>
<p>Normalizes &lt;dc:type&gt; elements against a limited list based on book types listed in Wikipedia.</p> <h3>gen_epub(%args)</h3>
<p>Creates a .epub format e-book. This will create (or overwrite) the files 'mimetype' and 'META-INF/container.xml' in the current directory, creating the subdirectory META-INF as needed.</p>
<p>A NCX file will also be created if missing.</p>
<p><i>Arguments</i></p>
<p>This method can take two optional named arguments.</p>
<dl> 
<dt>&quot;filename&quot;</dt> 
<dd>The filename of the .epub output file. If not specified, takes the base name of the opf file and adds a .epub extension.</dd> 
<dt>&quot;dir&quot;</dt> 
<dd>The directory to output the .epub file. If not specified, uses the current working directory. If a specified directory does not exist, it will be created, or the method will croak.</dd>
</dl>
<p><i>Example</i></p>

<pre> gen_epub(filename =&gt; 'mybook.epub',
          dir =&gt; '../epub_books');
</pre> <h3>gen_epub_files()</h3>
<p>Generates the &quot;mimetype&quot; and &quot;META-INF/container.xml&quot; files expected by a .epub container, but does not actually generate the .epub file itself. This will be called automatically by &quot;gen_epub&quot;.</p>
<p>The OPF will be normalized to the OPF 2.0 format.</p>
<p>If no NCX element exists, it will also be created.</p> <h3>gen_ncx($filename)</h3>
<p>Creates a NCX-format table of contents from the package unique-identifier, the dc:title, dc:creator, and spine elements, and then add the NCX entry to the manifest if it is not already referenced.</p>
<p>Adds an error and fails if any of those cannot be found. The first available dc:title is taken, but will prioritize dc:creator elements with opf:role=&quot;aut&quot; over those with no role attribute (see <b>twigelt_is_author()</b> for details).</p>
<p>WARNING: This method REQUIRES that the e-book be in OPF 2.0 format to function correctly. Call <b>fix_opf20()</b> before calling <b>gen_ncx()</b>. <b>gen_ncx()</b> will log an error and fail if $self{spec} is not set to OPF20.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$filename : The filename to save to. If not specified, will use 'toc.ncx'.</dt> 

</dl>
<p>This method will overwrite any existing file.</p>
<p>Returns a twig containing the NCX XML, or undef on failure.</p> <h3>save()</h3>
<p>Saves the OPF file to disk. Existing files are backed up to filename.backup.</p> <h3>set_adult($bool)</h3>
<p>Sets the Mobipocket-specific &lt;Adult&gt; element, creating or deleting it as necessary. If $bool is true, the text is set to 'yes'. If it is defined but false, any existing elements are deleted. If it is undefined, the method immediately returns.</p>
<p>If a new element has to be created, &quot;fix_metastructure_oeb12&quot; is called to ensure that &lt;x-metadata&gt; exists and the element is created under &lt;x-metadata&gt;, as Mobipocket elements are not recognized by Mobipocket's software when placed directly under &lt;metadata&gt;</p> <h3>set_cover(%args)</h3>
<p>Sets a cover image</p>
<p>In OPF 2.0, this is done by setting both a &lt;meta name=&quot;cover&quot;&gt; element and a guide &lt;reference type=&quot;other.ms-coverimage-standard&quot;&gt; element (though some readers will also extract the first image found in the HTML of the &lt;reference type=&quot;cover&quot;&gt; element, which this method will not handle).</p>
<p>In OEB 1.2, this is done by setting the &lt;EmbeddedCover&gt; tag.</p>
<p>If the filename is not currently listed as an item in the manifest, it is added.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>&quot;href&quot;</dt> 
<dd>The filename of the image file to use. This is mandatory.</dd> 
<dt>&quot;id&quot;</dt> 
<dd>The id attribute to assign to its item element</dd> 
<dt>&quot;spec&quot;</dt> 
<dd>The specification to use, either OEB12 or OPF20. If this is left undefined, the current spec state will be checked, and if that is undefined, it will default to OPF20.</dd>
</dl> <h3>set_date(%args)</h3>
<p>Sets the date metadata for a given event. If more than one dc:date or dc:Date element is present with the specified event attribute, sets the first. If no dc:date element is present with the specified event attribute, a new element is created.</p>
<p>If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the date element will be created underneath the &lt;dc-metadata&gt; in OEB 1.2 format, otherwise the title element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns 1 on success, logs an error and returns undef if no text or event was specified.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>&quot;text&quot;</dt> 
<dd>This specifies the description to use as the text of the element. If not specified, the method sets an error and returns undef.</dd> 
<dt>&quot;event&quot;</dt> 
<dd>This optionally specifies the event attribute for the date. This attribute is not valid in OPF 3.0 (which only allows publication date in this element) and should no longer be used.</dd> 
<dt>&quot;id&quot; (optional)</dt> 
<dd>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged and the ID is removed from the other location and assigned to the element.</dd>
</dl> <h3>set_description(%args)</h3>
<p>Sets the text and optionally ID of the first dc:description element found (case-insensitive). Creates the element if one did not exist. If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the description element will be created underneath the &lt;dc-metadata&gt; in OEB 1.2 format, otherwise the title element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns 1 on success, returns undef if no publisher was specified.</p>
<p><i>Arguments</i></p>
<p>set_description() takes one required and one optional named argument</p>
<dl> 
<dt>&quot;text&quot;</dt> 
<dd>This specifies the description to use as the text of the element. If not specified, the method returns undef.</dd> 
<dt>&quot;id&quot; (optional)</dt> 
<dd>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged and the ID is removed from the other location and assigned to the element.</dd>
</dl>
<p><i>Example</i></p>

<pre> $retval = $ebook-&gt;set_description('text' =&gt; 'A really good book',
                                   'id' =&gt; 'mydescid');
</pre> <h3>set_erotic($bool)</h3>
<p>If $bool is true, &quot;$self-&quot;{erotic}&gt; is set to 1, otherwise this is set to 0.</p>
<p>This will enable or disable special handling for erotic books, most notably in subject normalization.</p>
<p>This is not related in any way to &quot;set_adult&quot; which is a Mobipocket-specific flag.</p>
<p>Returns 1 if no argument is given, 0 otherwise.</p> <h3>set_language(%args)</h3>
<p>Sets the text and optionally the ID of the first dc:language element found (case-insensitive). Creates the element if one did not exist. If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the language element will be created underneath the &lt;dc-metadata&gt; in OEB 1.2 format, otherwise the title element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns 1 on success, returns undef if no text was specified.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>&quot;text&quot;</dt> 
<dd>This specifies the language set as the text of the element. If not specified, the method sets an error and returns undef. This should be an IANA language code, and it will be lowercased before it is set.</dd> 
<dt>&quot;id&quot; (optional)</dt> 
<dd>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged and the ID is removed from the other location and assigned to the element.</dd>
</dl>
<p><i>Example</i></p>

<pre> $retval = $ebook-&gt;set_language('text' =&gt; 'en-us',
                                'id' =&gt; 'langid');
</pre> <h3>set_meta(%args)</h3>
<p>Sets a &lt;meta&gt; element in the &lt;metadata&gt; element area.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>&quot;name&quot;</dt> 
<dd>The name attribute to use when finding or creating OPF 2.0 &lt;meta&gt; elements. Either this or the property attribute (below) must be specified, but specifying both is an error.</dd> 
<dt>&quot;content&quot;</dt> 
<dd>The value of the content attribute to set on OPF 2.0 elements. If this value is empty or undefined, but &quot;name&quot; is provided and matches an existing element, that element will be deleted.</dd> 
<dt>&quot;property&quot;</dt> 
<dd>The property attribute to use when finding or creating OPF 3.0 &lt;meta&gt; elements. Either this or &quot;name&quot; (above) must be specified, but specifying both is an error.</dd> 
<dt>&quot;refines&quot;</dt> 
<dd>The refines attribute to use when finding or creating OPF 3.0 &lt;meta&gt; elements.</dd> 
<dt>&quot;scheme&quot;</dt> 
<dd>The scheme attribute to use when creating or updating OPF 3.0 &lt;meta&gt; elements.</dd> 
<dt>&quot;text&quot;</dt> 
<dd>The text set on OPF 3.0 &lt;meta&gt; elements. If this value is empty or undefined, but &quot;property&quot; is provided and the combination of &quot;property&quot; and &quot;refines&quot; matches an existing element, that element will be deleted.</dd> 
<dt>&quot;lang&quot;</dt> 
<dd>The xml:lang attribute to set. This is valid on both OPF 2 and OPF 3 &lt;meta&gt; elements.</dd>
</dl> <h3>set_metadata(%args)</h3>
<p>Sets the text and optionally the ID of the first specified element type found (case-insensitive). Creates the element if one did not exist (with the exact capitalization specified).</p>
<p>If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the language element will be created underneath the &lt;dc-metadata&gt; and any standard attributes will be created in OEB 1.2 format, otherwise the element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns 1 on success, returns undef if no gi or if no text was specified.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>&quot;gi&quot;</dt> 
<dd>The generic identifier (tag) of the metadata element to alter or create. If not specified, the method sets an error and returns undef.</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>The generic identifier (tag) of the parent to use for any newly created element. If not specified, defaults to 'dc-metadata' if 'dc-metadata' exists underneath 'metadata', and 'metadata' otherwise. <p>A newly created element will be created under the first element found with this gi. A modified element will be moved under the first element found with this gi.</p> <p>Newly created elements will use OPF 2.0 attribute names if the parent is 'metadata' and OEB 1.2 attribute names otherwise.</p> </dd> 
<dt>&quot;text&quot;</dt> 
<dd>This specifies the element text to set. If not specified, the method sets an error and returns undef.</dd> 
<dt>&quot;id&quot; (optional)</dt> 
<dd>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged and the ID is removed from the other location and assigned to the element.</dd> 
<dt>&quot;fileas&quot; (optional)</dt> 
<dd>This specifies the file-as attribute to set on the element.</dd> 
<dt>&quot;role&quot; (optional)</dt> 
<dd>This specifies the role attribute to set on the element.</dd> 
<dt>&quot;scheme&quot; (optional)</dt> 
<dd>This specifies the scheme attribute to set on the element.</dd>
</dl>
<p><i>Example</i></p>

<pre> $retval = $ebook-&gt;set_metadata(gi =&gt; 'AuthorNonstandard',
                                text =&gt; 'Element Text',
                                id =&gt; 'customid',
                                fileas =&gt; 'Text, Element',
                                role =&gt; 'xxx',
                                scheme =&gt; 'code');
</pre> <h3>set_opffile($filename)</h3>
<p>Sets the filename used to store the OPF metadata.</p>
<p>Returns 1 on success; sets an error message and returns undef if no filename was specified.</p> <h3>set_retailprice(%args)</h3>
<p>Sets the Mobipocket-specific &lt;SRP&gt; element (Suggested Retail Price), creating or deleting it as necessary.</p>
<p>If a new element has to be created, &quot;fix_metastructure_oeb12&quot; is called to ensure that &lt;x-metadata&gt; exists and the element is created under &lt;x-metadata&gt;, as Mobipocket elements are not recognized by Mobipocket's software when placed directly under &lt;metadata&gt;</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;text&quot; <p>The price to set as the text of the element. If this is undefined, the method sets an error and returns undef. If it is set but false, any existing &lt;SRP&gt; element is deleted.</p> </li> <li>&quot;currency&quot; (optional) <p>The value to set on the 'Currency' attribute. If not provided, defaults to 'USD' (US Dollars)</p> </li>
</ul> <h3>set_primary_author(%args)</h3>
<p>Sets the text, id, file-as, and role attributes of the primary author element (see &quot;<b>primary_author()</b>&quot; for details on how this is found), or if no primary author exists, creates a new element containing the information.</p>
<p>This method calls &quot;<b>fix_metastructure_basic()</b>&quot; to enforce the presence of the &lt;metadata&gt; element. When creating a new element, the method will use the OEB 1.2 element name and create the element underneath &lt;dc-metadata&gt; if an existing &lt;dc-metadata&gt; element is found underneath &lt;metadata&gt;. If no existing &lt;dc-metadata&gt; element is found, the new element will be created with the OPF 2.0 element name directly underneath &lt;metadata&gt;. Regardless, it is probably a good idea to call &quot;<b>fix_oeb12()</b>&quot; or &quot;<b>fix_opf20()</b>&quot; after calling this method to ensure a consistent scheme.</p>
<p><i>Arguments</i></p>
<p>Three optional named arguments can be passed:</p>
<ul> <li>&quot;text&quot; <p>Specifies the author text to set. If omitted and a primary author element exists, the text will be left as is; if omitted and a primary author element cannot be found, an error message will be generated and the method will return undef.</p> </li> <li>&quot;fileas&quot; <p>Specifies the 'file-as' attribute to set. If omitted and a primary author element exists, any existing attribute will be left untouched; if omitted and a primary author element cannot be found, the newly created element will not have this attribute.</p> </li> <li>&quot;id&quot; <p>Specifies the 'id' attribute to set. If this is specified, and the id is already in use, a warning will be added but the method will continue, removing the id attribute from the element that previously contained it.</p> <p>If this is omitted and a primary author element exists, any existing id will be left untouched; if omitted and a primary author element cannot be found, the newly created element will not have an id set.</p> </li>
</ul>
<p>If called with no arguments, the only effect this method has is to enforce that either an 'opf:role' or 'role' attribute is set to 'aut' on the primary author element.</p>
<p><i>Return values</i></p>
<p>Returns 1 if successful, returns undef and sets an error message if the author argument is missing and no primary author element was found.</p> <h3>set_publisher(%args)</h3>
<p>Sets the text and optionally the ID of the first dc:publisher element found (case-insensitive). Creates the element if one did not exist. If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the publisher element will be created underneath the &lt;dc-metadata&gt; in OEB 1.2 format, otherwise the title element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns 1 on success, returns undef if no publisher was specified.</p>
<p><i>Arguments</i></p>
<p>set_publisher() takes one required and one optional named argument</p>
<dl> 
<dt>&quot;text&quot;</dt> 
<dd>This specifies the publisher name to set as the text of the element. If not specified, the method returns undef.</dd> 
<dt>&quot;id&quot; (optional)</dt> 
<dd>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged and the ID is removed from the other location and assigned to the element.</dd>
</dl>
<p><i>Example</i></p>

<pre> $retval = $ebook-&gt;set_publisher('text' =&gt; 'My Publishing House',
                                 'id' =&gt; 'mypubid');
</pre> <h3>set_review(%args)</h3>
<p>Sets the text and optionally ID of the first &lt;Review&gt; element found (case-insensitive), creating the element if one did not exist.</p>
<p>This is a Mobipocket-specific element and if it needs to be created it will always be created under &lt;x-metadata&gt; with &quot;<b>fix_metastructure_oeb12()</b>&quot; called to ensure that &lt;x-metadata&gt; exists.</p>
<p>Returns 1 on success, returns undef if no review text was specified</p>
<p><i>Arguments</i></p>
<dl> 
<dt>&quot;text&quot;</dt> 
<dd>This specifies the description to use as the text of the element. If not specified, the method returns undef.</dd> 
<dt>&quot;id&quot; (optional)</dt> 
<dd>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged and the ID is removed from the other location and assigned to the element.</dd>
</dl>
<p><i>Example</i></p>

<pre> $retval = $ebook-&gt;set_review('text' =&gt; 'This book is perfect!',
                              'id' =&gt; 'revid');
</pre> <h3>set_rights(%args)</h3>
<p>Sets the text of the first dc:rights or dc:copyrights element found (case-insensitive). If the element found has the gi of dc:copyrights, it will be changed to dc:rights. This is to correct certain noncompliant Mobipocket files.</p>
<p>Creates the element if one did not exist. If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the title element will be created underneath the &lt;dc-metadata&gt; in OEB 1.2 format, otherwise the title element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns 1 on success, returns undef if no rights string was specified.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;text&quot; <p>This specifies the text of the element. If not specified, the method returns undef.</p> </li> <li>&quot;id&quot; (optional) <p>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged but the method continues anyway.</p> </li>
</ul> <h3>set_spec($spec)</h3>
<p>Sets the OEB specification to match when modifying OPF data. Allowable values are 'OEB12', 'OPF20', and 'MOBI12'.</p>
<p>Returns 1 if successful; returns undef and sets an error message if an unknown specification was set.</p> <h3>set_timestamp()</h3>
<p>Sets the &lt;meta property=&quot;dcterms:modified&quot;&gt; element to the current timestamp and removes duplicate or nonstandard timestamps.</p> <h3>set_title(%args)</h3>
<p>Sets the text or id of the first dc:title element found (case-insensitive). Creates the element if one did not exist. If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the title element will be created underneath the &lt;dc-metadata&gt; in OEB 1.2 format, otherwise the title element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p><i>Arguments</i></p>
<p><b>set_title()</b> takes two optional named arguments. If neither is specified, the method will do nothing.</p>
<ul> <li>&quot;text&quot; <p>This specifies the text of the element. If not specified, and no title element is found, an error will be set and the method will return undef -- <b>set_title()</b> will refuse to create a dc:title element with no text.</p> </li> <li>&quot;id&quot; <p>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged but the method continues anyway.</p> </li>
</ul> <h3>set_type(%args)</h3>
<p>Sets the text and optionally the ID of the first dc:type element found (case-insensitive). Creates the element if one did not exist. If a &lt;dc-metadata&gt; element exists underneath &lt;metadata&gt;, the publisher element will be created underneath the &lt;dc-metadata&gt; in OEB 1.2 format, otherwise the title element is created underneath &lt;metadata&gt; in OPF 2.0 format.</p>
<p>Returns 1 on success, returns undef if no publisher was specified.</p>
<p><i>Arguments</i></p>
<p>set_type() takes one required and one optional named argument</p>
<dl> 
<dt>&quot;text&quot;</dt> 
<dd>This specifies the publisher name to set as the text of the element. If not specified, the method returns undef.</dd> 
<dt>&quot;id&quot; (optional)</dt> 
<dd>This specifies the ID to set on the element. If set and the ID is already in use, a warning is logged and the ID is removed from the other location and assigned to the element.</dd>
</dl>
<p><i>Example</i></p>

<pre> $retval = $ebook-&gt;set_type('text' =&gt; 'Short Story',
                            'id' =&gt; 'mytypeid');
</pre> <h2>PROCEDURES</h2>
<p>All procedures are exportable, but none are exported by default. All procedures can be exported by using the &quot;:all&quot; tag.</p> <h3>&quot;_lc&quot;</h3>
<p>Wrapper for CORE::lc to get around the fact that builtins can't be used in dispatch tables prior to Perl 5.16.</p>
<p>WARNING: this procedure may disappear once Perl 5.16 is standard on all systems in common use! For that reason, this is not exportable.</p> <h3>&quot;_uc&quot;</h3>
<p>Wrapper for CORE::uc to get around the fact that builtins can't be used in dispatch tables prior to Perl 5.16.</p>
<p>WARNING: this procedure may disappear once Perl 5.16 is standard on all systems in common use! For that reason, this is not exportable.</p> <h3>capitalize($string)</h3>
<p>Capitalizes the first letter of each word in $string.</p>
<p>Returns the corrected string.</p> <h3>clean_filename($string)</h3>
<p>Takes an input string and cleans out any characters that would not be valid in a filename.</p>
<p>Returns the cleaned string.</p> <h3>create_epub_container($opffile)</h3>
<p>Creates the XML file META-INF/container.xml pointing to the specified OPF file.</p>
<p>Creates the META-INF directory if necessary. Will destroy any non-directory file named 'META-INF' in the current directory. If META-INF/container.xml already exists, it will rename that file to META-INF/container.xml.backup.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$opffile</dt> 
<dd>The OPF filename (and path, if necessary) to use in the container. If not specified, looks for a sole OPF file in the current working directory. Fails if more than one is found.</dd>
</dl>
<p><i>Return values</i></p>
<dl> 
<dt>Returns a twig representing the container data if successful, undef otherwise</dt> 

</dl> <h3>create_epub_mimetype()</h3>
<p>Creates a file named 'mimetype' in the current working directory containing 'application/epub+zip' (no trailing newline)</p>
<p>Destroys and overwrites that file if it exists.</p>
<p>Returns the mimetype string if successful, undef otherwise.</p> <h3>&quot;debug($level,@message)&quot;</h3>
<p>Prints a debugging message to &quot;STDERR&quot; if package variable $debug is greater than or equal to $level. A trailing newline is appended, and should not be part of @message.</p>
<p>Returns true or dies.</p> <h3>excerpt_line($text)</h3>
<p>Takes as an argument a list of text pieces that will be joined. If the joined length is less than 70, all of the joined text is returned.</p>
<p>If the joined length is greater than 70, the return string is the first 30 characters followed by ' [...] ' followed by the last 30 characters.</p> <h3>&quot;find_in_path($pattern,@extradirs)&quot;</h3>
<p>Searches through $ENV{PATH} (and optionally any additional directories specified in @extradirs) for the first regular file matching $pattern. $pattern itself can take two forms: if passed a &quot;qr//&quot; regular expression, that expression is used directly. If passed any other string, that string will be used for a case-insensitive exact match where the extension '.bat', '.com', or '.exe' is optional (i.e. the final pattern will be &quot;qr/^ $pattern (\.bat|\.com|\.exe)? $/ix&quot;).</p>
<p>Returns the first match found, or undef if there were no matches or if no pattern was specified.</p> <h3>find_links($filename)</h3>
<p>Searches through a file for href and src attributes, and returns a list of unique links with any named anchors removed (e.g. 'myfile.html#part7' returns as just 'myfile.html'). If no links are found, or the file does not exist, returns undef.</p>
<p>Does not check to see if the links are local. Requires that links be surrounded by double quotes, not single or left bare. Assumes that any link will not be broken across multiple lines, so it will (for example) fail to find:</p>

<pre> &lt;img src=
 &quot;myfile.jpg&quot;&gt;
</pre>
<p>though it can find:</p>

<pre> &lt;img
  src=&quot;myfile.jpg&quot;&gt;
</pre>
<p>This also does not distinguish between local files and remote links.</p> <h3>find_opffile()</h3>
<p>Attempts to locate an OPF file, first by calling &quot;<b>get_container_rootfile()</b>&quot; to check the contents of &quot;META-INF/container.xml&quot;, and then by looking for a single file with the extension &quot;.opf&quot; in the current working directory.</p>
<p>Returns the filename of the OPF file, or undef if nothing was found.</p> <h3>fix_datestring($datestring)</h3>
<p>Takes a date string and attempts to convert it to the limited subset of ISO8601 allowed by the OPF standard (YYYY, YYYY-MM, or YYYY-MM-DD).</p>
<p>In the special case of finding MM/DD/YYYY, it assumes that it was a Mobipocket-mangled date, and not only converts it, but will strip the day information if the day is '01', and both the month and day information if both month and day are '01'. This is because Mobipocket Creator enforces a complete MM/DD/YYYY even if the month and day aren't known, and it is common practice to use 01 for an unknown value.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$datestring</dt> 
<dd>A date string in a format recognizable by Date::Manip</dd>
</dl>
<p><i>Returns </i><i>$fixeddate</i></p>
<dl> 
<dt>$fixeddate : the corrected string, or undef on failure</dt> 

</dl> <h3>get_container_rootfile($container)</h3>
<p>Opens and parses an OPS/epub container, extracting the 'full-path' attribute of element 'rootfile'</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$container</dt> 
<dd>The OPS container to parse. Defaults to 'META-INF/container.xml'</dd>
</dl>
<p><i>Return values</i></p>
<dl> 
<dt>Returns a string containing the rootfile on success, undef on failure.</dt> 

</dl> <h3>&quot;hashvalue_key_self(\%hash, $modifier)&quot;</h3>
<p>Takes as an argument a hash reference and an optional modifier and inserts a new key for every value in that hash if no such key already exists.</p>
<p>If the modifer is set to 'lc' or 'uc', the value is either lowercased or uppercased respectively before it is used as a key.</p>
<p>Croaks if the first argument is not a hashref, or if an invalid modifier string is used.</p> <h3>hexstring($bindata)</h3>
<p>Takes as an argument a scalar containing a sequence of binary bytes. Returns a string converting each octet of the data to its two-digit hexadecimal equivalent. There is no leading &quot;0x&quot; on the string.</p> <h3>print_memory($label)</h3>
<p>Checks /proc/$PID/statm and prints out a line to STDERR showing the current memory usage. This is a debugging tool that will likely fail to do anything useful on a system without a /proc system compatible with Linux.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$label</dt> 
<dd>If defined, will be output along with the memory usage.</dd>
</dl>
<p>Returns 1 on success, undef otherwise.</p> <h3>&quot;split_metadata($metahtmlfile, $metafile)&quot;</h3>
<p>Takes a psuedo-HTML containing one or more &lt;metadata&gt;...&lt;/metadata&gt; blocks and splits out the metadata blocks into an XML file ready to be used as an OPF document. The input HTML file is rewritten without the metadata.</p>
<p>If $metafile (or the temporary HTML-only file created during the split) already exists, it will be moved to filename.backup.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$metahtmlfile</dt> 
<dd>The filename of the pseudo-HTML file</dd> 
<dt>$metafile (optional)</dt> 
<dd>The filename to write out any extracted metadata. If not specified, will default to the basename of $metahtmlfile with '.opf' appended.</dd>
</dl>
<p>Returns the filename the metadata was written to, or undef if no metadata was found.</p> <h3>&quot;split_pre($htmlfile,$outfilebase)&quot;</h3>
<p>Splits &lt;pre&gt;...&lt;/pre&gt; blocks out of a source HTML file into their own separate HTML files including required headers. Each block will be written to its own file following the naming format &quot;$outfilebase-###.html&quot;, where ### is a three-digit number beginning at 001 and incrementing for each block found. If $outfilebase is not specified, it defaults to the basename of $htmlfile with &quot;-pre-###.html&quot; appended. The</p>
<p>Returns a list containing all filenames created.</p> <h3>strip_script(%args)</h3>
<p>Strips any &lt;script&gt;...&lt;/script&gt; blocks out of a HTML file.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>&quot;infile&quot;</dt> 
<dd>Specifies the input file. If not specified, the sub croaks.</dd> 
<dt>&quot;outfile&quot;</dt> 
<dd>Specifies the output file. If not specified, it defaults to &quot;infile&quot; (i.e. the input file is overwritten).</dd> 
<dt>&quot;noscript&quot;</dt> 
<dd>If set to true, the sub will strip &lt;noscript&gt;...&lt;/noscript&gt; blocks as well.</dd>
</dl> <h3>&quot;system_result($caller,$retval,@syscmd)&quot;</h3>
<p>Checks the result of a system call and croak on failure with an appropriate message. For this to work, it MUST be used as the line immediately following the system command.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$caller</dt> 
<dd>The calling function (used in output message)</dd> 
<dt>$retval</dt> 
<dd>The return value of the system command</dd> 
<dt>@syscmd</dt> 
<dd>The array passed to the system call</dd>
</dl>
<p><i>Return Values</i></p>
<p>Returns 0 on success</p>
<p>Croaks on failure.</p> <h3>&quot;system_tidy_xhtml($infile,$outfile)&quot;</h3>
<p>Runs tidy on a XHTML file semi-safely (using a secondary file)</p>
<p>Converts HTML to XHTML if necessary</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$infile</dt> 
<dd>The filename to tidy</dd> 
<dt>$outfile</dt> 
<dd>The filename to use for tidy output if the safety condition to overwrite the input file isn't met. <p>Defaults to &quot;infile-tidy.ext&quot; if not specified.</p> </dd>
</dl>
<p><i>Global variables used</i></p>
<dl> 
<dt>$tidycmd</dt> 
<dd>the location of the tidy executable</dd> 
<dt>$tidyxhtmlerrors</dt> 
<dd>the filename to use to output errors</dd> 
<dt>$tidysafety</dt> 
<dd>the safety factor to use (see CONFIGURABLE GLOBAL VARIABLES, above)</dd>
</dl>
<p><i>Return Values</i></p>
<p>Returns the return value from tidy</p>
<dl> 
<dt>0 - no errors</dt> 
 
<dt>1 - warnings only</dt> 
 
<dt>2 - errors</dt> 
 
<dt>Dies horribly if the return value is unexpected</dt> 

</dl> <h3>&quot;system_tidy_xml($infile,$outfile)&quot;</h3>
<p>Runs tidy on an XML file semi-safely (using a secondary file)</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$infile</dt> 
<dd>The filename to tidy</dd> 
<dt>$outfile (optional)</dt> 
<dd>The filename to use for tidy output if the safety condition to overwrite the input file isn't met. <p>Defaults to &quot;infile-tidy.ext&quot; if not specified.</p> </dd>
</dl>
<p><i>Global variables used</i></p>
<dl> 
<dt>$tidycmd</dt> 
<dd>the name of the tidy executable</dd> 
<dt>$tidyxmlerrors</dt> 
<dd>the filename to use to output errors</dd> 
<dt>$tidysafety</dt> 
<dd>the safety factor to use (see CONFIGURABLE GLOBAL VARIABLES, above)</dd>
</dl>
<p><i>Return values</i></p>
<p>Returns the return value from tidy</p>
<dl> 
<dt>0 - no errors</dt> 
 
<dt>1 - warnings only</dt> 
 
<dt>2 - errors</dt> 
 
<dt>Dies horribly if the return value is unexpected</dt> 

</dl> <h3>&quot;trim&quot;</h3>
<p>Removes any whitespace characters from the beginning or end of every string in @list (also works on scalars).</p>

<pre> trim;               # trims $_ inplace
 $new = trim;        # trims (and returns) a copy of $_
 trim $str;          # trims $str inplace
 $new = trim $str;   # trims (and returns) a copy of $str
 trim @list;         # trims @list inplace
 @new = trim @list;  # trims (and returns) a copy of @list
</pre>
<p>This was shamelessly copied from japhy's example at perlmonks.org:</p>
<p>http://www.perlmonks.org/?node_id=36684</p>
<p>If needed for large lists, it would probably be better to use String::Strip.</p> <h3>twigelt_create_uuid($gi)</h3>
<p>Creates an unlinked element with the specified gi (tag), and then assigns it the id and scheme attributes 'UUID'.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>$gi : The gi (tag) to use for the element</dt> 
<dd>Default: 'dc:identifier'</dd>
</dl>
<p>Returns the element.</p> <h3>&quot;twigelt_detect_duplicate($element1, $element2)&quot;</h3>
<p>Takes two twig elements and returns 1 if they have the same GI (tag), text, and attributes, but are not actually the same element. The GI comparison is case-insensitive. The others are case-sensitive.</p>
<p>Returns 0 otherwise.</p>
<p>Croaks if passed anything but twig elements.</p> <h3>twigelt_fix_oeb12_atts($element)</h3>
<p>Checks the attributes in a twig element to see if they match OPF names with an opf: namespace, and if so, removes the namespace. Used by the <b>fix_oeb12()</b> method.</p>
<p>Takes as a sole argument a twig element.</p>
<p>Returns that element with the modified attributes, or undef if the element didn't exist. Returns an unmodified element if both att and opf:att exist.</p> <h3>twigelt_fix_opf20_atts($element)</h3>
<p>Checks the attributes in a twig element to see if they match OPF names, and if so, prepends the OPF namespace. Used by the <b>fix_opf20()</b> method.</p>
<p>Takes as a sole argument a twig element.</p>
<p>Returns that element with the modified attributes, or undef if the element didn't exist.</p> <h3>twigelt_is_author($element)</h3>
<p>Takes as an argument a twig element. Returns true if the element is a dc:creator (case-insensitive) with either a opf:role=&quot;aut&quot; or role=&quot;aut&quot; attribute defined. Returns undef otherwise, and also if the element has no text.</p>
<p>Croaks if fed no argument, or fed an argument that isn't a twig element.</p>
<p>Intended to be used as a twig search condition.</p>
<p><i>Example</i></p>

<pre> my @elements = $ebook-&gt;twigroot-&gt;descendants(\&amp;twigelt_is_author);
</pre> <h3>twigelt_is_isbn($element)</h3>
<p>Takes as an argument a twig element. Returns true if the element is a dc:identifier (case-insensitive) where any of the id, opf:scheme, or scheme attributes start with 'isbn', '-isbn', 'eisbn', or 'e-isbn' (again case-insensitive).</p>
<p>Returns undef otherwise, and also if the element has no text.</p>
<p>Croaks if fed no argument, or fed an argument that isn't a twig element.</p>
<p>Intended to be used as a twig search condition.</p>
<p><i>Example</i></p>

<pre> my @elements = $ebook-&gt;twigroot-&gt;descendants(\&amp;twigelt_is_isbn);
</pre> <h3>twigelt_is_knownuid($element)</h3>
<p>Takes as an argument a twig element. Returns true if the element is a dc:identifier (case-insensitive) element with an &quot;id&quot; attribute matching the known IDs of proper unique identifiers suitable for a package-id (also case-insensitive). Returns undef otherwise.</p>
<p>Croaks if fed no argument, or fed an argument that isn't a twig element.</p>
<p>Intended to be used as a twig search condition.</p>
<p><i>Example</i></p>

<pre> my @elements = $ebook-&gt;twigroot-&gt;descendants(\&amp;twigelt_is_knownuid);
</pre> <h3>usedir($dir)</h3>
<p>Changes the current working directory to the one specified, creating it if necessary.</p>
<p>Returns the current working directory before the change. If no directory is specified, returns the current working directory without changing anything.</p>
<p>Croaks on any failure.</p> <h3>userconfigdir()</h3>
<p>Returns the directory in which user configuration files and helper programs are expected to be found, creating that directory if it does not exist. Typically, this directory is &quot;$ENV{HOME}/.ebooktools&quot;, but on MSWin32 systems if that directory does not already exist, &quot;$ENV{USERPROFILE}/ApplicationData/EBook-Tools&quot; is returned (and potentially created) instead.</p>
<p>If $ENV{HOME} (and $ENV{USERPROFILE} on MSWin32) are either not set or do not point to a directory, the sub returns undef.</p> <h3>&quot;ymd_validate($year,$month,$day)&quot;</h3>
<p>Make sure month and day have valid values. Return the passed values if they are, return 3 undefs if not. Testing of month or day can be skipped by passing undef in that spot.</p> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li><b>fix_links()</b> could be improved to download remote URIs instead of ignoring them.</li> <li><b>fix_links()</b> needs to check the &lt;reference&gt; links under &lt;guide&gt;</li> <li><b>fix_links()</b> needs to be redone with HTML::TreeBuilder or Mojo::DOM to avoid the weakness with newlines between attribute names and values</li> <li>Need to implement <b>fix_tours()</b> that should collect the related elements and delete the parent if none are found. Empty &lt;tours&gt; elements aren't allowed.</li> <li><b>fix_languages()</b> needs to convert language names into IANA language codes.</li> <li><b>set_language()</b> should add a warning if the text isn't a valid IANA language code.</li> <li>NCX generation only generates from the spine. It should be possible to use a TOC html file for generation instead. In the long term, it should be possible to generate one from the headers and anchors in arbitrary HTML files.</li> <li>It might be better to use sysread / index / substr / syswrite in &amp;split_metadata to handle the split in 10k chunks, to avoid massive memory usage on large files. <p>This may not be worth the effort, since the average size for most books is less than 500k, and the largest books are rarely over 10M.</p> </li> <li>The only generator is currently for .epub books. PDF, PalmDoc, Mobipocket, Plucker, and iSiloX are eventually planned.</li> <li>Although I like keeping warnings associated with the ebook object, it may be better to throw exceptions on errors and catch them later. This probably won't be implemented until it bites someone who complains, though.</li> <li>Unit tests are incomplete</li>
</ul> <h2>AUTHOR</h2>
<p>Zed Pobre &lt;zed@debian.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008-2013 Zed Pobre</p>
<p>Licensed to the public under the terms of the GNU GPL, version 2</p>
