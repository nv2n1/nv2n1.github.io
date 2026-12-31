---

title: "onsgmls(1)"
name: "onsgmls"
section: "1"
letter: "o"
url: "/docs/linux/man/1-onsgmls/"
description: "onsgmls – An SGML/XML parser and validator"
---

<p>onsgmls – An SGML/XML parser and validator</p> <h2>SYNOPSIS</h2>
<pre><code>onsgmls [-BCdeghlnpRrsuvx] [-alinktype] [-Aarchitecture] [-bbctf] [-csysid...] [-Ddirectory] [-Emax_errors] [-ffile] [-iname] [-ooutput_option...] [-tfile] [-wwarning_type...] [sysid...]</code></pre><h2>DESCRIPTION</h2>
<p><b>onsgmls</b> parses and validates the SGML document whose document entity is specified by the system identifiers [<i>sysid</i>...] and prints on the standard output a simple text representation of its Element Structure Information Set. (This is the information set which a structure-controlled conforming SGML application should act upon.) If more than one system identifier is specified, then the corresponding entities will be concatenated to form the document entity. Thus the document entity may be spread among several files; for example, the SGML declaration, prolog and document instance set could each be in a separate file. If no system identifiers are specified, then onsgmls will read the document entity from the standard input. A command line system identifier of - can be used to refer to the standard input. (Normally in a system identifier, &lt;OSFD&gt;0 is used to refer to standard input.)</p>
<p>Part of an SGML System Conforming to International Standard ISO 8879 -- Standard Generalized Markup Language. An SGML Extended Facilities system conforming to Annex A of Internal Standard ISO/IEC 10744 -- Hypermedia/Time-based Structuring Language</p>
<p>The following options are available:</p>
<p><b>-a</b><b></b><i>linktype</i>, <b>--activate=</b><b></b><i>linktype</i></p>
<p>Make link type <i>linktype</i> active. Not all ESIS information is output in this case: the active LPDs are not explicitly reported, although each link attribute is qualified with its link type name; there is no information about result elements; when there are multiple link rules applicable to the current element, onsgmls always chooses the first.</p>
<p><b>-A</b><b></b><i>architecture</i>, <b>--architecture=</b><b></b><i>architecture</i></p>
<p>Parse with respect to architecture <i>architecture</i>.</p>
<p><b>-b</b><b></b><i>bctf</i>, <b>--bctf=</b><b></b><i>bctf</i>, <b>-b</b><b></b><i>encoding</i>, <b>--encoding=</b><b></b><i>encoding</i></p>
<p>This determines the encoding used for output. If in fixed character set mode it specifies the name of an encoding; if not, it specifies the name of a BCTF.</p>
<p><b>-B</b>, <b>--batch_mode</b></p>
<p>Batch mode. Parse each</p><p>specified on the command line separately, rather than concatenating them. This is useful mainly with <b>-s</b>.</p>
<p>If <b>-t</b><b></b><i>filename</i> is also specified, then the specified filename will be prefixed to the <i>sysid</i> to make the filename for the RAST result for each <i>sysid</i>.</p> <p><b>-c</b><b></b><i>sysid</i>, <b>--catalog=</b><b></b><i>sysid</i></p>
<p>Map public identifiers and entity names to system identifiers using the catalog entry file whose system identifier is sysid. Multiple <b>-c</b> options are allowed. If there is a catalog entry file called catalog in the same place as the document entity, it will be searched for immediately after those specified by <b>-c</b>.</p>
<p><b>-C</b>, <b>--catalogs</b></p>
<p>The</p><p>arguments specify catalog files rather than the document entity. The document entity is specified by the first DOCUMENT entry in the catalog files.</p> <p><b>-D</b><b></b><i>directory</i>, <b>--directory=</b><b></b><i>directory</i></p>
<p>Search <i>directory</i> for files specified in system identifiers. Multiple <b>-D</b> options are allowed. See the description of the osfile storage manager for more information about file searching.</p>
<p><b>-e</b>, <b>--open-entities</b></p>
<p>Describe open entities in error messages. Error messages always include the position of the most recently opened external entity.</p>
<p><b>-E</b><b></b><i>max_errors</i>, <b>--max-errors=</b><b></b><i>max_errors</i></p>
<p>onsgmls will exit after <i>max_errors</i> errors. If <i>max_errors</i> is 0, there is no limit on the number of errors. The default is 200.</p>
<p><b>-f</b><b></b><i>file</i>, <b>--error-file=</b><b></b><i>file</i></p>
<p>Redirect errors to <i>file</i>. This is useful mainly with shells that do not support redirection of stderr.</p>
<p><b>-g</b>, <b>--open-elements</b></p>
<p>Show the generic identifiers of open elements in error messages.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show a help message and exit.</p>
<p><b>-i</b><b></b><i>name</i>, <b>--include=</b><b></b><i>name</i></p>
<p>Pretend that</p><p>&lt;!ENTITY % <i>name</i> &quot;INCLUDE&quot;&gt;</p>
<p>occurs at the start of the document type declaration subset in the SGML document entity. Since repeated definitions of an entity are ignored, this definition will take precedence over any other definitions of this entity in the document type declaration. Multiple -i options are allowed. If the SGML declaration replaces the reserved name INCLUDE then the new reserved name will be the replacement text of the entity. Typically the document type declaration will contain</p>
<p>&lt;!ENTITY % <i>name</i> &quot;IGNORE&quot;&gt;</p>
<p>and will use %<i>name</i>; in the status keyword specification of a marked section declaration. In this case the effect of the option will be to cause the marked section not to be ignored.</p> <p><b>-n</b>, <b>--error-numbers</b></p>
<p>Show message numbers in error messages.</p>
<p><b>-o</b><b></b><i>output_option</i>, <b>--option=</b><b></b><i>output_option</i></p>
<p>Output additional information according to <i>output_option</i>:</p><p><b>entity</b> Output definitions of all general entities not just for data or subdoc entities that are referenced or named in an ENTITY or ENTITIES attribute.</p>
<p><b>id</b> Distinguish attributes whose declared value is ID.</p>
<p><b>line</b> Output L commands giving the current line number and filename.</p>
<p><b>included</b> Output an i command for included sub-elements.</p>
<p><b>empty</b> Output an e command for elements which are not allowed to have an end-tag, that is those with a declared content of empty or with a content reference attribute.</p>
<p><b>notation-sysid</b> Output an f command before an N command, if a system identifier could be generated for that notation.</p>
<p><b>nonsgml</b> In fixed character set mode, output \% escape sequences for non-SGML data characters. Non-SGML data characters can result from numeric character references.</p>
<p><b>data-attribute</b> Output the notation name and attributes for DATA attributes. Otherwise, DATA attributes are treated like CDATA attributes. For more details see clause 4.4.3 of Annex K of ISO 8879.</p>
<p><b>comment</b> Output an _ command with the contents of a comment. Multiple comments in a single comment declaration will result in multiple distinct _ commands, just as if the comments were each in a separate comment declaration.</p>
<p><b>omitted</b> Output an o command before a command which was implied by the input document, but omitted from the actual markup. This currently affects (,), and A commands.</p>
<p><b>tagomit</b> As <b>omitted</b>, but only for ( and ) commands.</p>
<p><b>attromit</b> As <b>omitted</b>, but only for A commands.</p>
<p>Multiple <b>-o</b> options are allowed.</p> <p><b>-p</b>, <b>--only-prolog</b></p>
<p>Parse only the prolog. <b>onsgmls</b> will exit after parsing the document type declaration. Implies <b>-s</b>.</p>
<p><b>-R</b>, <b>--restricted</b></p>
<p>Restrict file reading. This option is intended for use with onsgmls-based Web tools (e.g. CGI scripts) to prevent reading of arbitrary files on the Web server. With this option enabled, <b>onsgmls</b> will not read any local files unless they are located in a directory (or subdirectory) specified by the <b>-D</b> option or included in the SGML_SEARCH_PATH environment variable. As a further security precaution, this option limits filesnames to the characters A-Z, a-z, 0-9, '?', '.', '_', '-' and does not allow filenames containing &quot;..&quot;. On systems with MS-DOS file names ':' and '\' are also allowed.</p>
<p><b>-s</b>, <b>--no-output</b></p>
<p>Suppress output. Error messages will still be printed.</p>
<p><b>-t</b><b></b><i>file</i>, <b>--rast-file=</b><b></b><i>file</i></p>
<p>Output to <i>file</i> the RAST result as defined by ISO/IEC 13673:1995 (actually this isn't quite an IS yet; this implements the Intermediate Editor's Draft of 1994/08/29, with changes to implement ISO/IEC JTC1/SC18/WG8 N1777). The normal output is not produced.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print the version number.</p>
<p><b>-w</b><b></b><i>type</i>, <b>--warning=</b><b></b><i>type</i></p>
<p>Control warnings and errors. Multiple <b>-w</b> options are allowed. The following values of type enable warnings:</p><p><b>xml</b> Warn about constructs that are not allowed by XML.</p>
<p><b>mixed</b> Warn about mixed content models that do not allow #PCDATA anywhere.</p>
<p><b>sgmldecl</b> Warn about various dubious constructions in the SGML declaration.</p>
<p><b>should</b> Warn about various recommendations made in ISO 8879 that the document does not comply with. (Recommendations are expressed with &quot;should&quot;, as distinct from requirements which are usually expressed with &quot;shall&quot;.)</p>
<p><b>default</b> Warn about defaulted references.</p>
<p><b>duplicate</b> Warn about duplicate entity declarations.</p>
<p><b>undefined</b> Warn about undefined elements: elements used in the DTD but not defined.</p>
<p><b>unclosed</b> Warn about unclosed start and end-tags.</p>
<p><b>empty</b> Warn about empty start and end-tags.</p>
<p><b>net</b> Warn about net-enabling start-tags and null end-tags.</p>
<p><b>min-tag</b> Warn about minimized start and end-tags. Equivalent to combination of unclosed, empty and net warnings.</p>
<p><b>unused-map</b> Warn about unused short reference maps: maps that are declared with a short reference mapping declaration but never used in a short reference use declaration in the DTD.</p>
<p><b>unused-param</b> Warn about parameter entities that are defined but not used in a DTD. Unused internal parameter entities whose text is INCLUDE or IGNORE won't get the warning.</p>
<p><b>notation-sysid</b> Warn about notations for which no system identifier could be generated.</p>
<p><b>all</b> Warn about conditions that should usually be avoided (in the opinion of the author). Equivalent to: mixed, should, default, undefined, sgmldecl, unused-map, unused-param, empty and unclosed.</p>
<p><b>immediate-recursion</b> Warn about immediately recursive elements. For more detais see clause 2.2.5 of Annex K of ISO 8879.</p>
<p><b>fully-declared</b> Warn if the document instance fails to be fully declared. This has the effect of changing the SGML declaration to specify IMPLYDEF ATTLIST NO ELEMENT NO ENTITY NO NOTATION NO. For more details see clause 2.2.1 of Annex K of ISO 8879.</p>
<p><b>fully-tagged</b> Warn if the document instance fails to be fully-tagged. This has the effect of changing the SGML declaration to specify DATATAG NO, RANK NO, OMITTAG NO, SHORTTAG STARTTAG EMPTY NO and SHORTTAG ATTRIB OMITNAME NO. For more details see clause 2.2.2 of Annex K of ISO 8879.</p>
<p><b>amply-tagged, amply-tagged-recursive</b> Warn if the doucment instance fails to be amply-tagged. Implicitly defined elements may be immediately recurisve if <b>amply-tagged-recursive</b> is specified. This has the effect of changing the SGML declaration to specify DATATAG NO, RANK NO, OMITTAG NO, SHORTTAG ATTRIB OMITNAME NO and either IMPLYDEF ELEMENT ANYOTHER or IMPLYDEF ELEMENT YES. For more details see clause 2.2.4 of Annex K of ISO 8879.</p>
<p><b>type-valid</b> Warn if the document instance fails to be type-valid. This has the effect of changing the SGML declaration to specify VALIDITY YES. For more details see clause 2.2.3 of Annex K of ISO 8879.</p>
<p><b>entity-ref</b> Warn about references to non-predefined entities. This has the effect of changing the SGML declaration to specify ENTITIES REF NONE. For more details see clause 2.3.2 of Annex K of ISO 8879.</p>
<p><b>external-entity-ref</b> Warn about references to external entities. This includes references to an external DTD subset. This has the effect of changing the SGML declaration to specify ENTITIES REF INTERNAL. For more details see clause 2.3.3 of Annex K of ISO 8879.</p>
<p><b>integral</b> Warn if the document instance is not integrally stored. This has the effect of changing the SGML declaration to specify ENTITIES INTEGRAL YES. For more details see clause 2.3.1 of Annex K of ISO 8879.</p>
<p>A warning can be disabled by using its name prefixed with no-. Thus <b>-wall</b> <b>-wno-duplicate</b> will enable all warnings except those about duplicate entity declarations.</p>
<p>The following values for <i>warning_type</i> disable errors:</p>
<p><b>no-idref</b> Do not give an error for an ID reference value which no element has as its ID. The effect will be as if each attribute declared as an ID reference value had been declared as a name.</p>
<p><b>no-significant</b> Do not give an error when a character that is not a significant character in the reference concrete syntax occurs in a literal in the SGML declaration. This may be useful in conjunction with certain buggy test suites.</p>
<p><b>no-valid</b> Do not require the document to be type-valid. This has the effect of changing the SGML declaration to specify VALIDITY NOASSERT and IMPLYDEF ATTLIST YES ELEMENT YES. An option of <b>-wvalid</b> has the effect of changing the SGML declaration to specify VALIDITY TYPE and IMPLYDEF ATTLIST NO ELEMENT NO. If neither <b>-wvalid</b> nor <b>-wno-valid</b> are specified, then the VALIDITY and IMPLYDEF specified in the SGML declaration will be used.</p>
<p><b>no-afdr</b> Do not give errors when AFDR meta-DTD notation features are used in the DTD. These errors are normally produced when parsing the DTD, but suppressed when parsing meta-DTDs.</p> <p><b>-x</b>, <b>--references</b></p>
<p>Show information about relevant clauses (from ISO 8879:1986) in error messages.</p>
<p>The following options are also supported for backward compatibility with sgmls:</p>
<p><b>-d</b></p>
<p>Same as <b>-wduplicate</b>.</p>
<p><b>-l</b></p>
<p>Same as <b>-oline</b>.</p>
<p><b>-m</b><b></b><i>sysid</i></p>
<p>Same as <b>-c</b>.</p>
<p><b>-r</b></p>
<p>Same as <b>-wdefault</b>.</p>
<p><b>-u</b></p>
<p>Same as <b>-wundef</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ospent/">ospent</a>(1)</b>, <b><a href="/docs/linux/man/1-ospam/">ospam</a>(1)</b>, <b><a href="/docs/linux/man/1-osgmlnorm/">osgmlnorm</a>(1)</b>, <b><a href="/docs/linux/man/1-osx/">osx</a>(1)</b></p> <h2>AUTHORS</h2>
<p><b>James Clark</b></p>
<p>Author.</p>
<p><b>Ian Castle</b> &lt;ian.castle@openjade.org&gt;</p>
<p>Author.</p>
