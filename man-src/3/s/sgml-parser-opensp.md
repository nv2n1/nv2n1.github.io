---
title: "SGML::Parser::OpenSP(3)"
name: "sgml-parser-opensp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sgml-parser-opensp/"
description: "SGML::Parser::OpenSP – Parse SGML documents using OpenSP"
---

<p>SGML::Parser::OpenSP – Parse SGML documents using OpenSP</p> <h2>SYNOPSIS</h2>
<pre><code>  use SGML::Parser::OpenSP;
  my $p = SGML::Parser::OpenSP-&gt;new;
  my $h = ExampleHandler-&gt;new;
  $p-&gt;catalogs(qw(xhtml.soc));
  $p-&gt;warnings(qw(xml valid));
  $p-&gt;handler($h);
  $p-&gt;parse("example.xhtml");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface to the OpenSP SGML parser. OpenSP and this module are event based. As the parser recognizes parts of the document (say the start or end of an element), then any handlers registered for that type of an event are called with suitable parameters.</p> <h2>COMMON METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Returns a new SGML::Parser::OpenSP object. Takes no arguments.</dd> 
<dt>parse($file)</dt> 
<dd>Parses the file passed as an argument. Note that this must be a filename and not a filehandle. See &quot;PROCESSING FILES&quot; below for details.</dd> 
<dt>parse_string($data)</dt> 
<dd>Parses the data passed as an argument. See &quot;PROCESSING FILES&quot; below for details.</dd> 
<dt><b>halt()</b></dt> 
<dd>Halts processing before parsing the entire document. Takes no arguments.</dd> 
<dt><b>split_message()</b></dt> 
<dd>Splits OpenSP's error messages into their component parts. See &quot;POST-PROCESSING ERROR MESSAGES&quot; below for details.</dd> 
<dt><b>get_location()</b></dt> 
<dd>See &quot;POSITIONING INFORMATION&quot; below for details.</dd>
</dl> <h2>CONFIGURATION</h2> <h3>BOOLEAN OPTIONS</h3>
<dl> 
<dt>$p-&gt;handler([$handler])</dt> 
<dd>Report events to the blessed reference $handler.</dd>
</dl> <h3>ERROR MESSAGE FORMAT</h3>
<dl> 
<dt>$p-&gt;show_open_entities([$bool])</dt> 
<dd>Describe open entities in error messages. Error messages always include the position of the most recently opened external entity. The default is false.</dd> 
<dt>$p-&gt;show_open_elements([$bool])</dt> 
<dd>Show the generic identifiers of open elements in error messages. The default is false.</dd> 
<dt>$p-&gt;show_error_numbers([$bool])</dt> 
<dd>Show message numbers in error messages.</dd>
</dl> <h3>GENERATED EVENTS</h3>
<dl> 
<dt>$p-&gt;output_comment_decls([$bool])</dt> 
<dd>Generate &quot;comment_decl&quot; events. The default is false.</dd> 
<dt>$p-&gt;output_marked_sections([$bool])</dt> 
<dd>Generate marked section events (&quot;marked_section_start&quot;, &quot;marked_section_end&quot;, &quot;ignored_chars&quot;). The default is false.</dd> 
<dt>$p-&gt;output_general_entities([$bool])</dt> 
<dd>Generate &quot;general_entity&quot; events. The default is false.</dd>
</dl> <h3>IO SETTINGS</h3>
<dl> 
<dt>$p-&gt;map_catalog_document([$bool])</dt> 
<dd>&quot;parse&quot; arguments specify catalog files rather than the document entity. The document entity is specified by the first DOCUMENT entry in the catalog files. The default is false.</dd> 
<dt>$p-&gt;restrict_file_reading([$bool])</dt> 
<dd>Restrict file reading to the specified directories (see the &quot;search_dirs&quot; method and the &quot;SGML_SEARCH_PATH&quot; environment variable). You should turn this option on and configure the search paths accordingly if you intend to process untrusted resources. The default is false.</dd> 
<dt>$p-&gt;catalogs([@catalogs])</dt> 
<dd>Map public identifiers and entity names to system identifiers using the specified catalog entry files. Multiple catalogs are allowed. If there is a catalog entry file called &quot;catalog&quot; in the same place as the document entity, it will be searched for immediately after those specified.</dd> 
<dt>$p-&gt;search_dirs([@search_dirs])</dt> 
<dd>Search the specified directories for files specified in system identifiers. Multiple values options are allowed. See the description of the osfile storage manager in the OpenSP documentation for more information about file searching.</dd> 
<dt>$p-&gt;pass_file_descriptor([$bool])</dt> 
<dd>Instruct &quot;parse_string&quot; to pass the input data down to the guts of OpenSP using the &quot;OSFD&quot; storage manager (if true) or the &quot;OSFILE&quot; storage manager (if false). This amounts to the difference between passing a file descriptor and a (temporary) file name. <p>The default is true except on platforms, such as Win32, which are known to not support passing file descriptors around in this manner. On platforms which support it you can call this method with a false parameter to force use of temporary file names instead.</p> <p>In general, this will do the right thing on its own so it's best to consider this an internal method. If your platform is such that you have to force use of the OSFILE storage manager, please report it as a bug and include the values of $^O, $Config{archname}, and a description of the platform (e.g. &quot;Windows Vista Service Pack 42&quot;).</p> </dd>
</dl> <h3>PROCESSING OPTIONS</h3>
<dl> 
<dt>$p-&gt;include_params([@include_params])</dt> 
<dd>For each name in @include_params pretend that  <pre>  &lt;!ENTITY % name &quot;INCLUDE&quot;&gt;
    </pre> <p>occurs at the start of the document type declaration subset in the SGML document entity. Since repeated definitions of an entity are ignored, this definition will take precedence over any other definitions of this entity in the document type declaration. Multiple names are allowed. If the SGML declaration replaces the reserved name INCLUDE then the new reserved name will be the replacement text of the entity. Typically the document type declaration will contain</p>  <pre>  &lt;!ENTITY % name &quot;IGNORE&quot;&gt;
    </pre> <p>and will use %name; in the status keyword specification of a marked section declaration. In this case the effect of the option will be to cause the marked section not to be ignored.</p> </dd> 
<dt>$p-&gt;active_links([@active_links])</dt> 
<dd>???</dd>
</dl> <h3>ENABLING WARNINGS</h3>
<p>Additional warnings can be enabled using</p>

<pre>  $p-&gt;warnings([@warnings])
</pre>
<p>The following values can be used to enable warnings:</p>
<dl> 
<dt>xml</dt> 
<dd>Warn about constructs that are not allowed by XML.</dd> 
<dt>mixed</dt> 
<dd>Warn about mixed content models that do not allow #pcdata anywhere.</dd> 
<dt>sgmldecl</dt> 
<dd>Warn about various dubious constructions in the SGML declaration.</dd> 
<dt>should</dt> 
<dd>Warn about various recommendations made in ISO 8879 that the document does not comply with. (Recommendations are expressed with ``should'', as distinct from requirements which are usually expressed with ``shall''.)</dd> 
<dt>default</dt> 
<dd>Warn about defaulted references.</dd> 
<dt>duplicate</dt> 
<dd>Warn about duplicate entity declarations.</dd> 
<dt>undefined</dt> 
<dd>Warn about undefined elements: elements used in the DTD but not defined.</dd> 
<dt>unclosed</dt> 
<dd>Warn about unclosed start and end-tags.</dd> 
<dt>empty</dt> 
<dd>Warn about empty start and end-tags.</dd> 
<dt>net</dt> 
<dd>Warn about net-enabling start-tags and null end-tags.</dd> 
<dt>min-tag</dt> 
<dd>Warn about minimized start and end-tags. Equivalent to combination of unclosed, empty and net warnings.</dd> 
<dt>unused-map</dt> 
<dd>Warn about unused short reference maps: maps that are declared with a short reference mapping declaration but never used in a short reference use declaration in the DTD.</dd> 
<dt>unused-param</dt> 
<dd>Warn about parameter entities that are defined but not used in a DTD. Unused internal parameter entities whose text is &quot;INCLUDE&quot; or &quot;IGNORE&quot; won't get the warning.</dd> 
<dt>notation-sysid</dt> 
<dd>Warn about notations for which no system identifier could be generated.</dd> 
<dt>all</dt> 
<dd>Warn about conditions that should usually be avoided (in the opinion of the author). Equivalent to: &quot;mixed&quot;, &quot;should&quot;, &quot;default&quot;, &quot;undefined&quot;, &quot;sgmldecl&quot;, &quot;unused-map&quot;, &quot;unused-param&quot;, &quot;empty&quot; and &quot;unclosed&quot;.</dd>
</dl> <h3>DISABLING WARNINGS</h3>
<p>A warning can be disabled by using its name prefixed with &quot;no-&quot;. Thus calling warnings(qw(all no-duplicate)) will enable all warnings except those about duplicate entity declarations.</p>
<p>The following values for warnings() disable errors:</p>
<dl> 
<dt>no-idref</dt> 
<dd>Do not give an error for an ID reference value which no element has as its ID. The effect will be as if each attribute declared as an ID reference value had been declared as a name.</dd> 
<dt>no-significant</dt> 
<dd>Do not give an error when a character that is not a significant character in the reference concrete syntax occurs in a literal in the SGML declaration. This may be useful in conjunction with certain buggy test suites.</dd> 
<dt>no-valid</dt> 
<dd>Do not require the document to be type-valid. This has the effect of changing the SGML declaration to specify &quot;VALIDITY NOASSERT&quot; and &quot;IMPLYDEF ATTLIST YES ELEMENT YES&quot;. An option of &quot;valid&quot; has the effect of changing the SGML declaration to specify &quot;VALIDITY TYPE&quot; and &quot;IMPLYDEF ATTLIST NO ELEMENT NO&quot;. If neither &quot;valid&quot; nor &quot;no-valid&quot; are specified, then the &quot;VALIDITY&quot; and &quot;IMPLYDEF&quot; specified in the SGML declaration will be used.</dd>
</dl> <h3>XML WARNINGS</h3>
<p>The following warnings are turned on for the &quot;xml&quot; warning described above:</p>
<dl> 
<dt>inclusion</dt> 
<dd>Warn about inclusions in element type declarations.</dd> 
<dt>exclusion</dt> 
<dd>Warn about exclusions in element type declarations.</dd> 
<dt>rcdata-content</dt> 
<dd>Warn about RCDATA declared content in element type declarations.</dd> 
<dt>cdata-content</dt> 
<dd>Warn about CDATA declared content in element type declarations.</dd> 
<dt>ps-comment</dt> 
<dd>Warn about comments in parameter separators.</dd> 
<dt>attlist-group-decl</dt> 
<dd>Warn about name groups in attribute declarations.</dd> 
<dt>element-group-decl</dt> 
<dd>Warn about name groups in element type declarations.</dd> 
<dt>pi-entity</dt> 
<dd>Warn about PI entities.</dd> 
<dt>internal-sdata-entity</dt> 
<dd>Warn about internal SDATA entities.</dd> 
<dt>internal-cdata-entity</dt> 
<dd>Warn about internal CDATA entities.</dd> 
<dt>external-sdata-entity</dt> 
<dd>Warn about external SDATA entities.</dd> 
<dt>external-cdata-entity</dt> 
<dd>Warn about external CDATA entities.</dd> 
<dt>bracket-entity</dt> 
<dd>Warn about bracketed text entities.</dd> 
<dt>data-atts</dt> 
<dd>Warn about attribute definition list declarations for notations.</dd> 
<dt>missing-system-id</dt> 
<dd>Warn about external identifiers without system identifiers.</dd> 
<dt>conref</dt> 
<dd>Warn about content reference attributes.</dd> 
<dt>current</dt> 
<dd>Warn about current attributes.</dd> 
<dt>nutoken-decl-value</dt> 
<dd>Warn about attributes with a declared value of NUTOKEN or NUTOKENS.</dd> 
<dt>number-decl-value</dt> 
<dd>Warn about attributes with a declared value of NUMBER or NUMBERS.</dd> 
<dt>name-decl-value</dt> 
<dd>Warn about attributes with a declared value of NAME or NAMES.</dd> 
<dt>named-char-ref</dt> 
<dd>Warn about named character references.</dd> 
<dt>refc</dt> 
<dd>Warn about omitted refc delimiters.</dd> 
<dt>temp-ms</dt> 
<dd>Warn about TEMP marked sections.</dd> 
<dt>rcdata-ms</dt> 
<dd>Warn about RCDATA marked sections.</dd> 
<dt>instance-include-ms</dt> 
<dd>Warn about INCLUDE marked sections in the document instance.</dd> 
<dt>instance-ignore-ms</dt> 
<dd>Warn about IGNORE marked sections in the document instance.</dd> 
<dt>and-group</dt> 
<dd>Warn about AND connectors in model groups.</dd> 
<dt>rank</dt> 
<dd>Warn about ranked elements.</dd> 
<dt>empty-comment-decl</dt> 
<dd>Warn about empty comment declarations.</dd> 
<dt>att-value-not-literal</dt> 
<dd>Warn about attribute values which are not literals.</dd> 
<dt>missing-att-name</dt> 
<dd>Warn about omitted attribute names in start tags.</dd> 
<dt>comment-decl-s</dt> 
<dd>Warn about spaces before the MDC in comment declarations.</dd> 
<dt>comment-decl-multiple</dt> 
<dd>Warn about comment declarations containing multiple comments.</dd> 
<dt>missing-status-keyword</dt> 
<dd>Warn about marked sections without a status keyword.</dd> 
<dt>multiple-status-keyword</dt> 
<dd>Warn about marked sections with multiple status keywords.</dd> 
<dt>instance-param-entity</dt> 
<dd>Warn about parameter entities in the document instance.</dd> 
<dt>min-param</dt> 
<dd>Warn about minimization parameters in element type declarations.</dd> 
<dt>mixed-content-xml</dt> 
<dd>Warn about cases of mixed content which are not allowed in XML.</dd> 
<dt>name-group-not-or</dt> 
<dd>Warn about name groups with a connector different from OR.</dd> 
<dt>pi-missing-name</dt> 
<dd>Warn about processing instructions which don't start with a name.</dd> 
<dt>instance-status-keyword-s</dt> 
<dd>Warn about spaces between DSO and status keyword in marked sections.</dd> 
<dt>external-data-entity-ref</dt> 
<dd>Warn about references to external data entities in the content.</dd> 
<dt>att-value-external-entity-ref</dt> 
<dd>Warn about references to external data entities in attribute values.</dd> 
<dt>data-delim</dt> 
<dd>Warn about occurances of `&lt;' and `&amp;' as data.</dd> 
<dt>explicit-sgml-decl</dt> 
<dd>Warn about an explicit SGML declaration.</dd> 
<dt>internal-subset-ms</dt> 
<dd>Warn about marked sections in the internal subset.</dd> 
<dt>default-entity</dt> 
<dd>Warn about a default entity declaration.</dd> 
<dt>non-sgml-char-ref</dt> 
<dd>Warn about numeric character references to non-SGML characters.</dd> 
<dt>internal-subset-ps-param-entity</dt> 
<dd>Warn about parameter entity references in parameter separators in the internal subset.</dd> 
<dt>internal-subset-ts-param-entity</dt> 
<dd>Warn about parameter entity references in token separators in the internal subset.</dd> 
<dt>internal-subset-literal-param-entity</dt> 
<dd>Warn about parameter entity references in parameter literals in the internal subset.</dd>
</dl> <h2>PROCESSING FILES</h2>
<p>In order to start processing of a document and receive events, the &quot;parse&quot; method must be called. It takes one argument specifying the path to a file (not a file handle). You must set an event handler using the &quot;handler&quot; method prior to using this method. The return value of &quot;parse&quot; is currently undefined.</p> <h2>EVENT HANDLERS</h2>
<p>In order to receive data from the parser you need to write an event handler. For example,</p>

<pre>  package ExampleHandler;
  sub new { bless {}, shift }
  sub start_element
  {
      my ($self, $elem) = @_;
      printf &quot;  * %s\n&quot;, $elem-&gt;{Name};
  }
</pre>
<p>This handler would print all the element names as they are found in the document, for a typical XHTML document this might result in something like</p>

<pre>  * html
  * head
  * title
  * body
  * p
  * ...
</pre>
<p>The events closely match those in the generic interface to OpenSP, see &lt;http://openjade.sf.net/doc/generic.htm&gt; for more information.</p>
<p>The event names have been changed to lowercase and underscores to separate words and properties are capitalized. Arrays are represented as Perl array references. &quot;Position&quot; information is not passed to the handler but made available through the &quot;get_location&quot; method which can be called from event handlers. Some redundant information has also been stripped and the generic identifier of an element is stored in the &quot;Name&quot; hash entry.</p>
<p>For example, for an EndElementEvent the &quot;end_element&quot; handler gets called with a hash reference</p>

<pre>  {
    Name =&gt; 'gi'
  }
</pre>
<p>The following events are defined:</p>

<pre>  * appinfo
  * processing_instruction
  * start_element
  * end_element
  * data
  * sdata
  * external_data_entity_ref
  * subdoc_entity_ref
  * start_dtd
  * end_dtd
  * end_prolog
  * general_entity       # set $p-&gt;output_general_entities(1)
  * comment_decl         # set $p-&gt;output_comment_decls(1)
  * marked_section_start # set $p-&gt;output_marked_sections(1)
  * marked_section_end   # set $p-&gt;output_marked_sections(1)
  * ignored_chars        # set $p-&gt;output_marked_sections(1)
  * error
  * open_entity_change
</pre>
<p>If the documentation of the generic interface to OpenSP states that certain data is not valid, it will not be available through this interface (i.e., the respective key does not exist in the hash ref).</p> <h2>POSITIONING INFORMATION</h2>
<p>Event handlers can call the &quot;get_location&quot; method on the parser object to retrieve positioning information, the get_location method will return a hash reference with the following properties:</p>

<pre>  LineNumber   =&gt; ..., # line number
  ColumnNumber =&gt; ..., # column number
  ByteOffset   =&gt; ..., # number of preceding bytes
  EntityOffset =&gt; ..., # number of preceding bit combinations
  EntityName   =&gt; ..., # name of the external entity
  FileName     =&gt; ..., # name of the file
</pre>
<p>These can be &quot;undef&quot; or an empty string.</p> <h2>POST-PROCESSING ERROR MESSAGES</h2>
<p>OpenSP returns error messages in form of a string rather than individual components of the message like line numbers or message text. The &quot;split_message&quot; method on the parser object can be used to post-process these error message strings as reliable as possible. It can be used e.g. from an error event handler if the parser object is accessible like</p>

<pre>  sub error
  {
    my $self = shift;
    my $erro = shift;
    my $mess = $self-&gt;{parser}-&gt;split_message($erro);
  }
</pre>
<p>See the documentation of &quot;split_message&quot; in the SGML::Parser::OpenSP::Tools documentation.</p> <h2>UNICODE SUPPORT</h2>
<p>All strings returned from event handlers and helper routines are UTF-8 encoded with the UTF-8 flag turned on, helper functions like &quot;split_message&quot; expect (but don't check) that string arguments are UTF-8 encoded and have the UTF-8 flag turned on. Behavior of helper functions is undefined when you pass unexpected input and should be avoided.</p>
<p>&quot;parse&quot; has limited support for binary input, but the binary input must be compatible with OpenSP's generic interface requirements and you must specify the encoding through means available to OpenSP to enable it to properly decode the binary input. Any encoding meta data about such binary input specific to Perl (such as encoding disciplines for file handles when you pass a file descriptor) will be ignored. For more specific information refer to the OpenSP manual.</p>
<ul> <li>&lt;http://openjade.sourceforge.net/doc/sysid.htm&gt;</li> <li>&lt;http://openjade.sourceforge.net/doc/charset.htm&gt;</li>
</ul> <h2>ENVIRONMENT VARIABLES</h2>
<p>OpenSP supports a number of environment variables to control specific processing aspects such as &quot;SGML_SEARCH_PATH&quot; or &quot;SP_CHARSET_FIXED&quot;. Portable applications need to ensure that these are set prior to loading the OpenSP library into memory which happens when the XS code is loaded. This means you need to wrap the code into a &quot;BEGIN&quot; block:</p>

<pre>  BEGIN { $ENV{SP_CHARSET_FIXED} = 1; }
  use SGML::Parser::OpenSP;
  # ...
</pre>
<p>Otherwise changes to the environment might not propagate to OpenSP. This applies specifically to Win32 systems.</p>
<dl> 
<dt>SGML_SEARCH_PATH</dt> 
<dd>See &lt;http://openjade.sourceforge.net/doc/sysid.htm&gt;.</dd> 
<dt>SP_HTTP_USER_AGENT</dt> 
<dd>The &quot;User-Agent&quot; header for HTTP requests.</dd> 
<dt>SP_HTTP_ACCEPT</dt> 
<dd>The &quot;Accept&quot; header for HTTP requests.</dd> 
<dt>SP_MESSAGE_FORMAT</dt> 
<dd>Enable run time selection of message format, Value is one of &quot;XML&quot;, &quot;NONE&quot;, &quot;TRADITIONAL&quot;. Whether this will have an effect depends on a compile time setting which might not be enabled in your OpenSP build. This module assumes that no such support was compiled in.</dd> 
<dt>SGML_CATALOG_FILES</dt> 
 
<dt>SP_USE_DOCUMENT_CATALOG</dt> 
<dd>See &lt;http://openjade.sourceforge.net/doc/catalog.htm&gt;.</dd> 
<dt>SP_SYSTEM_CHARSET</dt> 
 
<dt>SP_CHARSET_FIXED</dt> 
 
<dt>SP_BCTF</dt> 
 
<dt>SP_ENCODING</dt> 
<dd>See &lt;http://openjade.sourceforge.net/doc/charset.htm&gt;.</dd>
</dl>
<p>Note that you can use the &quot;search_dirs&quot; method instead of using &quot;SGML_SEARCH_PATH&quot; and the &quot;catalogs&quot; method instead of using &quot;SGML_CATALOG_FILES&quot; and attributes on storage object specifications for &quot;SP_BCTF&quot; and &quot;SP_ENCODING&quot; respectively. For example, if &quot;SP_CHARSET_FIXED&quot; is set to 1 you can use</p>

<pre>  $p-&gt;parse(&quot;&lt;OSFILE encoding='UTF-8'&gt;example.xhtml&quot;);
</pre>
<p>to process &quot;example.xhtml&quot; using the &quot;UTF-8&quot; character encoding.</p> <h2>KNOWN ISSUES</h2>
<p>OpenSP must be compiled with &quot;SP_MULTI_BYTE&quot; <i>defined</i> and with &quot;SP_WIDE_SYSTEM&quot; <i>undefined</i>, this module will otherwise break at runtime or not compile.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs in this module via &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=SGML-Parser-OpenSP&gt;</p>
<p>Please report bugs in OpenSP via &lt;http://sf.net/tracker/?group_id=2115&amp;atid=102115&gt;</p>
<p>Please send comments and questions to the spo-devel mailing list, see &lt;http://lists.sf.net/lists/listinfo/spo-devel&gt; for details.</p> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://openjade.sf.net/doc/generic.htm&gt;</li> <li>&lt;http://openjade.sf.net/&gt;</li> <li>&lt;http://sf.net/projects/spo/&gt;</li>
</ul> <h2>AUTHORS</h2>
<pre>  Terje Bless &lt;link@cpan.org&gt; wrote version 0.01.
  Bjoern Hoehrmann &lt;bjoern@hoehrmann.de&gt; wrote version 0.02+.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (c) 2006-2008 Bjoern Hoehrmann &lt;bjoern@hoehrmann.de&gt;.
  This module is licensed under the same terms as Perl itself.
</pre>
