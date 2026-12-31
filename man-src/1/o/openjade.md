---

title: "openjade(1)"
name: "openjade"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openjade/"
description: "openjade – apply a DSSSL stylesheet to an SGML or XML document"
---

<p>openjade – apply a DSSSL stylesheet to an SGML or XML document</p> <h2>SYNOPSIS</h2>
<pre><code>openjade [-vCegG2s] [-b encoding] [-f error_file] [-c catalog_sysid] [-D dir] [-a link_type] [-A arch] [-E max_errors] [-i entity] [-w warning_type] [-d dsssl_spec] [-V variable[=value]] [-t output_type] [-o output_file] [sysid...]</code></pre><h2>DESCRIPTION</h2><p> <b>openjade</b> is an implementation of the ISO/IEC 10179:1996 standard DSSSL language. The DSSSL engine receives as input an SGML or XML document and transforms it into formats like:</p>

<p>* XML representation of the flow object tree.</p>

<p>* RTF format that can be rendered and printed with Microsoft's free Word Viewer 97</p>

<p>* TeX format</p>

<p>* MIF format that can be rendered and printed with Framemaker</p>

<p>* SGML or XML format. This is used in conjunction with non-standard flow object classes to generate SGML, thus allowing <b>openjade</b> to be used for SGML/XML transformations.</p>

<p>The system identifier of the document to be processed is specified as an argument to <b>openjade</b>. If this is omitted, standard input will be read.</p>

<p><b>openjade</b> determines the system identifier for the DSSSL specification as follows:</p>

<p>1. If the -d option is specified, it will use the argument as the system identifier.</p>

<p>2. Otherwise, it will look for processing instructions in the prolog of the document. Two kinds of processing instruction are recognized:</p>

<p>&lt;?stylesheet href=&quot;sysid&quot; type=&quot;text/dsssl&quot;&gt;</p>

<p>The system data of the processing instruction is parsed like an SGML start-tag. It will be parsed using the reference concrete syntax whatever the actual concrete syntax of the document. The name that starts the processing instruction can be either stylesheet, xml-stylesheet or xml:stylesheet. The processing instruction will be ignored unless the value of the type attribute is one of text/dsssl, text/x-dsssl, application/dsssl, or application/x-dsssl. The value of href attribute is the system identifier of the DSSSL specification.</p>

<p>&lt;?dsssl sysid&gt;</p>

<p>The system identifier is the portion of the system data of the processing instruction following the initial name and any whitespace.</p>

<p>Although the processing instruction is only recognized in the prolog, it need not occur in the document entity. For example, it could occur in a DTD. The system identifier will be interpreted relative to where the the processing instruction occurs.</p>

<p>3. Otherwise, it will use the system identifier of the document with any extension changed to .dsl.</p>

<p>A DSSSL specification document can contain more than one style-specification. If the system identifier of the DSSSL specification is followed by #id, then <b>openjade</b> will use the style-specification whose unique identifier is id. This is allowed both with the <b>-d</b> option and with the processing instructions.</p>

<p>The DSSSL specification must be an SGML document conforming to the DSSSL architecture. For an example, see <i>dsssl/demo.dsl</i>.</p>

<p><b>openjade</b> supports the following options in addition to the normal OpenSP (see <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>) options (note that all options are case-sensitive, ie <b>-g</b> and <b>-G</b> are different options):</p>

<dl> 
<dt><b>-d </b><i>dsssl_spec</i></dt> 
<dd>This specifies that dsssl_spec is the system identifier of the DSSSL specification to be used.  </dd> 
<dt><b>-G</b></dt> 
<dd>Debug mode. When an error occurs in the evaluation of an expression, <b>openjade</b> will display a stack trace. Note that this disables tail-call optimization.  </dd> 
<dt><b>-c </b><i>filename</i></dt> 
<dd>The filename arguments specify catalog files rather than the document entity. The document entity is specified by the first DOCUMENT entry in the catalog files.  </dd> 
<dt><b>-s</b></dt> 
<dd>Strict compliance mode. Currently the only effect is that jade doesn't use any predefined character names, sdata-entity mappings or name-characters. This is useful for checking that your stylesheet is portable to other DSSSL implementations and that it is strictly compliant to the DSSSL specifications.  </dd> 
<dt><b>-t </b><i>output_type</i></dt> 
<dd><i>output_type</i> specifies the type of output as follows: <p><b>fot </b> An XML representation of the flow object tree</p> <p><b>rtf</b> <b>rtf-95 </b> RTF (used for SGML/XML to RTF transformations) Microsoft's Rich Text Format. rtf-95 produces output optimized for Word 95 rather than Word 97.</p> <p><b>tex</b> TeX (used for SGML/XML to TeX transformations)</p> <p><b>sgml</b> <b>sgml-raw</b> SGML (used for SGML/XML to SGML transformations). sgml-raw doesn't emit linebreaks in tags.</p> <p><b>xml</b> <b>xml-raw</b> XML (used for SGML/XML to XML transformations). xml-raw doesn't emit linebreaks in tags.</p> <p><b>html </b> HTML (used for SGML/XML to HTML transformations)</p> <p><b>mif</b> MIF (used for SGML/XML to MIF transformations)</p>  </dd> 
<dt><b>-o </b><i>output_file</i></dt> 
<dd>Write output to <i>output_file</i> instead of the default. The default filename is the name of the last input file with its extension replaced by the name of the type of output. If there is no input filename, then the extension is added onto jade-out.  </dd> 
<dt><b>-V </b><i>variable</i></dt> 
<dd>This is equivalent to doing (define variable #t) except that this definition will take priority over any definition of variable in a style-sheet.  </dd> 
<dt><b>-V </b><i>variable=value</i></dt> 
<dd>This is equivalent to doing (define <i>variable</i> &quot;<i>value</i>&quot;) except that this definition will take priority over any definition of variable in a style-sheet.  </dd> 
<dt><b>-V (define </b><i>variable</i> <i>value</i>)</dt> 
<dd>This is equivalent to doing (define variable value) except that this definition will take priority over any definition of variable in a style-sheet. Note that you will probably have to use some escaping mechanism for the spaces to get the entire scheme expression parsed as one cmdline argument.  </dd> 
<dt><b>-w</b><i>type</i></dt> 
<dd>Control warnings and errors. Multiple <b>-w</b> options are allowed. The following values of type enable warnings: <p><b>xml</b> Warn about constructs that are not allowed by XML.</p> <p><b>mixed</b> Warn about mixed content models that do not allow #pcdata anywhere.</p> <p><b>sgmldecl</b> Warn about various dubious constructions in the SGML declaration.</p> <p><b>should</b> Warn about various recommendations made in ISO 8879 that the document does not comply with. (Recommendations are expressed with ``should'', as distinct from requirements which are usually expressed with ``shall''.)</p> <p><b>default</b> Warn about defaulted references.</p> <p><b>duplicate</b> Warn about duplicate entity declarations.</p> <p><b>undefined</b> Warn about undefined elements: elements used in the DTD but not defined.</p> <p><b>unclosed</b> Warn about unclosed start and end-tags.</p> <p><b>empty</b> Warn about empty start and end-tags.</p> <p><b>net</b> Warn about net-enabling start-tags and null end-tags.</p> <p><b>min-tag</b> Warn about minimized start and end-tags. Equivalent to combination of unclosed, empty and net warnings.</p> <p><b>unused-map</b> Warn about unused short reference maps: maps that are declared with a short reference mapping declaration but never used in a short reference use declaration in the DTD.</p> <p><b>unused-param</b> Warn about parameter entities that are defined but not used in a DTD. Unused internal parameter entities whose text is INCLUDE or IGNORE won't get the warning.</p> <p><b>notation-sysid</b> Warn about notations for which no system identifier could be generated.</p> <p><b>all</b> Warn about conditions that should usually be avoided (in the opinion of the author). Equivalent to: mixed, should, default, undefined, sgmldecl, unused-map, unused-param, empty and unclosed.</p> <p>A warning can be disabled by using its name prefixed with no-. Thus <b>-wall</b> <b>-wno-duplicate</b> will enable all warnings except those about duplicate entity declarations.</p> <p>The following values for <i>warning_type</i> disable errors:</p> <p><b>no-idref</b> Do not give an error for an ID reference value which no element has as its ID. The effect will be as if each attribute declared as an ID reference value had been declared as a name.</p> <p><b>no-significant</b> Do not give an error when a character that is not a significant character in the reference concrete syntax occurs in a literal in the SGML declaration. This may be useful in conjunction with certain buggy test suites.</p> <p><b>no-valid</b> Do not require the document to be type-valid. This has the effect of changing the SGML declaration to specify VALIDITY NOASSERT and IMPLYDEF ATTLIST YES ELEMENT YES. An option of <b>-wvalid</b> has the effect of changing the SGML declaration to specify VALIDITY TYPE and IMPLYDEF ATTLIST NO ELEMENT NO. If neither <b>-wvalid</b> nor <b>-wno-valid</b> are specified, then the VALIDITY and IMPLYDEF specified in the SGML declaration will be used.</p>  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>OpenJade ignores the SP_CHARSET_FIXED and SP_SYSTEM_CHARSET environment variables and always uses Unicode as its internal character set, as if SP_CHARSET_FIXED was 1 and SP_SYSTEM_CHARSET was unset. Thus only the SP_ENCODING environment variable is relevant to OpenJade's handling of character sets.</p>
 <h2>OPENJADE EXTENSIONS</h2>
<p>The following external procedures are available. These external procedures are defined by a prototype in the same manner as in the standard. To use one of these external procedures, you must make use of the standard external-procedure procedure, using a public identifier of &quot;UNREGISTERED::James Clark//Procedure::name&quot; where name is the name given here, typically by including the following in the DSSSL specification:</p>

<p>(define name (external-procedure &quot;UNREGISTERED::James Clark//Procedure::name&quot;))</p>

<p>Note that external-procedure returns #f if it doesn't know about the specified public identifier. You can use this to enable your DSSSL specifications to work gracefully with other implementations which do not support these extensions.</p>

<p>For external procedures added by the OpenJade team, use a public identifier of the form &quot;UNREGISTERED::OpenJade//Procedure::name&quot;.</p>

<p>An easy way to get access to all external procedures is to use the style specification dsssl/extensions.dsl#procedures. The file dsssl/extensions.dsl also contains style specifications which make the nonstandard flow object classes and inherited characteristics supported by the backends available in a convenient way.</p>

<p><b>Debugging</b></p>

<p>(debug obj)</p>

<p>Generates a message including the value of obj and then returns obj.</p>

<p><b>Simple-page-sequence header/footer control</b></p>

<p>(if-first-page sosofo1 sosofo2)</p>

<p>This can be used only in the specification of the value of one of the header/footer characteristics of simple-page-sequence. It returns a sosofo that will display as sosofo1 if the page is the first page of the simple-page-sequence and as sosofo2 otherwise.</p>

<p>(if-front-page sosofo1 sosofo2)</p>

<p>This can be used only in the specification of the value of one of the header/footer characteristics of simple-page-sequence. It returns a sosofo that will display as sosofo1 if the page is a front (ie recto, odd-numbered) page and as sosofo2 if it is a back (ie verso, even-numbered) page.</p>

<p><b>Numbering</b></p>

<p>(all-element-number)</p>

<p>(all-element-number osnl)</p>

<p>This is the same as element-number except it counts elements with any generic identifier. If osnl is not an element returns #f, otherwise returns 1 plus the number of elements that started before osnl. This provides an efficient way of creating a unique identifier for any element in a document.</p>

<p><b>External entity access</b></p>

<p>(read-entity string)</p>

<p>This returns a string containing the contents of the external entity with system identifier string. This should be used only for textual entities (CDATA and SDATA), and not for binary entities (NDATA).</p>

<p><b>POSIX locale access</b></p>

<p>(language lang country)</p>

<p>This procedure returns an object of type language, if the system supports the specified language. lang is a string or symbol giving the two letter language code. country is a string or symbol giving the two letter country code.</p>

<p>This procedure uses POSIX locales. It is an OpenJade addition. It is not supported on all operating systems.</p>

<p><b>Extended standard procedures</b></p>

<p>(sgml-parse sysid #!key active: parent: architecture:)</p>

<p>This allows you to specify an SGML architecture with respect to which the document should be parsed. It is an OpenJade addition.</p>

<p>(expt q k)</p>

<p>This allows you to raise a quantity to an integral power. It is an OpenJade addition.</p>
 <h2>LIMITATIONS</h2>
<p>This section describes the limitations of the front-end (the general-purpose DSSSL engine); each backend also has its own limitations.</p>

<p><b>openjade</b> doesn't allow internal definitions at the beginning of bodies and the (test =&gt; recipient) variant of cond clauses.</p>

<p><b>openjade</b> supports only a single, fixed grove plan which comprises the following modules:</p>

<p>* baseabs</p>

<p>* prlgabs0</p>

<p>* prlgabs1</p>

<p>* instabs</p>

<p>* basesds0</p>

<p>* instsds0</p>

<p>* subdcabs</p>

<p>It doesn't implement the following parts of SDQL: HyTime support, auxiliary parsing, node regular expressions.</p>

<p>Query rules, sosofo synchronization, indirect sosofos, reference values, decoration areas and font properties are not supported.</p>

<p>Note that only inherited characteristics that are applicable to some supported flow object can be specified.</p>

<p><b>Character/glyph handling</b></p>

<p>It only supports a single pre-defined character repertoire. A character name of the form U-XXXX where XXXX are four upper-case hexadecimal digits, is recognized as referring to the Unicode character with that code. For many characters, it is also possible to use the ISO/IEC 10646 name in lower-case with words separated by hyphens.</p>

<p>Some common SDATA entity names from the ISO entity sets are recognized and mapped to characters. In addition an SDATA entity name of the form U-XXXX, where XXXX are four upper-case hexadecimal digits, is mapped to the Unicode character with that code.</p>

<p>OpenJade now supports the standard-chars, map-sdata-entity, add-name-chars, add-separator-chars and char-repertoire declaration element forms, allowing a style-sheet to define additional character names, sdata entity mappings, name characters (i.e. characters allowed in identifiers) and separator characters. Currently the only recognized character repertoire is the built-in repertoire. It has the public identifier &quot;UNREGISTERED::OpenJade//Character Repertoire::OpenJade&quot;.</p>

<p><b>Validation</b></p>

<p>Several things that it would be desirable to have checked aren't checked:</p>

<p>* When the allowed value of an inherited characteristic is a symbol, OpenJade checks only that the value is a symbol that is allowed as the value of some characteristic; #t and #f are treated as a special kind of symbol in this case.</p>

<p>* OpenJade doesn't check whether a flow object is occurring in a context where it is allowed.</p>

<p>* OpenJade does not prevent flow objects being attached to the principal port of a flow object when the flow object shouldn't have a principal port.</p>

<p>* Most type-checking is done at run-time not compile-time.</p>

<p>* OpenJade does not check for non-inherited characteristics that are required to be specified.</p>

<p>* It doesn't check that optional features that have been used were declared in the features form.</p>

<p><b>Other limitations</b></p>

<p>The following primitives are just stubs:</p>

<p><b>char-script-case</b> Always returns last argument.</p>

<p><b>address-visited?</b> Always returns #f.</p>
 <h2>EXAMPLES</h2>
<p>Given an SGML file <b>file.sgml</b>, use the stylesheet <b>file.dsl</b> and publish as an rtf file.</p>

<p>openjade -t rtf file.sgml</p>

<p>Using a different stylesheet:</p>

<p>openjade -t rtf -d docbook.dsl file.sgml</p>

<p>Using the <b>print</b> style specification contained within the stylesheet</p>

<p>openjade -t rtf -d docbook.dsl#print file.sgml</p>

<p>And use the html specification within the style sheet to convert to html</p>

<p>openjade -t sgml -i html -d docbook.dsl#html file.sgml</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b></p>
 <h2>AUTHORS</h2>
<p>James Clark, Ian Castle &lt;ian.castle@looksystems.co.uk&gt;.</p>
