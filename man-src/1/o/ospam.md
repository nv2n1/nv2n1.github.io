---

title: "ospam(1)"
name: "ospam"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ospam/"
description: "ospam – An SGML/XML markup stream editor"
---

<p>ospam – An SGML/XML markup stream editor</p> <h2>SYNOPSIS</h2>
<pre><code>ospam [-CeghilprRvx] [-alinktype] [-Aarchitecture] [-bbctf] [-ccatalog_file] [-Ddirectory] [-ffile] [-mmarkup_option] [-oentity_name] [-wwarning_type] [sysid...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ospam</b> (OpenSP Add Markup) is an SGML markup stream editor implemented using the OpenSP parser. <b>ospam</b> parses the SGML document contained in <i>sysid</i> and copies to the standard output the portion of the document entity containing the document instance, adding or changing markup as specified by the <b>-m</b> options. The <b>-p</b> option can be used to include the SGML declaration and prolog in the output. The <b>-o</b> option can be used to output other entities. The <b>-x</b> option can be used to expand entity references.</p>
<p>Part of an SGML System Conforming to International Standard ISO 8879 -- Standard Generalized Markup Language. An SGML Extended Facilities system conforming to Annex A of Internation Standard ISO/IEC 10744 -- Hypermedia/Time-based Structuring Language.</p>
<p>The following options are available:</p>
<p><b>-a</b><b></b><i>name</i>, <b>--activate=</b><b></b><i>name</i></p>
<p>Make doctype or linktype <i>name</i> active.</p>
<p><b>-A</b><b></b><i>architecture</i>, <b>--architecture=</b><b></b><i>architecture</i></p>
<p>Parse with respect to architecture <i>architecture</i>.</p>
<p><b>-b</b><b></b><i>bctf</i>, <b>--bctf=</b><b></b><i>bctf</i></p>
<p>Use bctf <i>bctf</i> for output.</p>
<p><b>-c</b><b></b><i>sysid</i>, <b>--catalog=</b><b></b><i>sysid</i></p>
<p>Use the catalog entry file <i>sysid</i>.</p>
<p><b>-C</b>, <b>--catalogs</b></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-D</b><b></b><i>directory</i>, <b>--directory=</b><b></b><i>directory</i></p>
<p>Search directory for files specified in system identifiers. This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-e</b>, <b>--open-entities</b></p>
<p>Describe open entities in error messages.</p>
<p><b>-E</b><b></b><i>max_errors</i>, <b>--max-errors=</b><b></b><i>max_errors</i></p>
<p>Exit after <i>max_errors</i> errors are encountered.</p>
<p><b>-f</b><b></b><i>file</i>, <b>--error-file=</b><b></b><i>file</i></p>
<p>Redirect errors to <i>file</i>. This is useful mainly with shells that do not support redirection of stderr.</p>
<p><b>-h</b>, <b>--hoist-omitted-tags</b></p>
<p>Hoist omitted tags out from the start of internal entities. If the text at the beginning of an internal entity causes a tag to be implied, the tag will usually be treated as being in that internal entity; this option will instead cause it to be treated as being in the entity that referenced the internal entity. This option makes a difference in conjunction with <b>-momittag</b> or <b>-x</b> <b>-x</b>.</p>
<p><b>--help</b></p>
<p>Display a help text and exit.</p>
<p><b>-i</b><b></b><i>name</i>, <b>--include=</b><b></b><i>name</i></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-l</b>, <b>--lowercase</b></p>
<p>Prefer lower-case. Added names that were subject to upper-case substitution will be converted to lower-case.</p>
<p><b>-m</b><b></b><i>markup_option</i>, <b>--markup-option=</b><b></b><i>markup_option</i></p>
<p>Change the markup in the output according to the value of <i>markup_option</i> as follows:</p><p><b>omittag</b> Add tags that were omitted using omitted tag minimization. End tags that were omitted because the element has a declared content of EMPTY or an explicit content reference will not be added.</p>
<p><b>shortref</b> Replace short references by named entity references.</p>
<p><b>net</b> Change null end-tags into unminimized end-tags, and change net-enabling start-tags into unminimized start-tags.</p>
<p><b>emptytag</b> Change empty tags into unminimized tags.</p>
<p><b>unclosed</b> Change unclosed tags into unminimized tags.</p>
<p><b>attname</b> Add omitted attribute names and vis.</p>
<p><b>attvalue</b> Add literal delimiters omitted from attribute values.</p>
<p><b>attspec</b> Add omitted attribute specifications.</p>
<p><b>current</b> Add omitted attribute specifications for current attributes. This option is implied by the attspec option.</p>
<p><b>shorttag</b> Equivalent to combination of net, emptytag, unclosed, attname, attvalue and attspec options.</p>
<p><b>rank</b> Add omitted rank suffixes.</p>
<p><b>reserved</b> Put reserved names in upper-case.</p>
<p><b>ms</b> Remove marked section declarations whose effective status is IGNORE, and replace each marked section declaration whose effective status is INCLUDE by its marked section. In the document instance, empty comments will be added before or after the marked section declaration to ensure that ignored record ends remain ignored.</p>
<p>Multiple -m options are allowed.</p> <p><b>-n</b>, <b>--error-numbers</b></p>
<p>Show error numbers in error messages.</p>
<p><b>-o</b><b></b><i>name</i>, <b>--output-entity=</b><b></b><i>name</i></p>
<p>Output the general entity name instead of the document entity. The output will correspond to the first time that the entity is referenced in content.</p>
<p><b>-p</b>, <b>--output-prolog</b></p>
<p>Output the part of the document entity containing the SGML declaration (if it was explicitly present in the document entity) and the prolog before anything else. If this option is specified two or more times, then all entity references occurring between declarations in the prolog will be expanded; this includes the implicit reference to the entity containing the external subset of the DTD, if there is one. Note that the SGML declaration will not be included if it was specified by an SGMLDECL entry in a catalog.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Don't perform any conversion on RSs and REs when outputting the entity. The entity would typically have the storage manager attribute records=asis.</p>
<p><b>-R</b>, <b>--restricted</b></p>
<p>This as the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b></p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print the version number.</p>
<p><b>-w</b><b></b><i>type</i>, <b>--warning=</b><b></b><i>type</i></p>
<p>Control warnings and errors according to type. This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-x</b>, <b>--expand-references</b></p>
<p>Expand references to entities that are changed. If this option is specified two or more times, then all references to entities that contain tags will be expanded.</p> <h2>BUGS</h2>
<p>Omitted tags are added at the point where they are implied by the SGML parser (except as modified by the <b>-h</b> option); this is often not quite where they are wanted.</p>
<p>The case of general delimiters is not preserved.</p>
<p>Incorrect results may be produced if a variant concrete syntax is used which is such that there are delimiters in markup to be added that have a prefix that is a proper suffix of some other delimiter.</p>
<p>If an entity reference in a default value uses the default entity and an entity with that name is subsequently defined and that default value is added to the document instance, then the resulting document may not be equivalent to the original document. <b>ospam</b> will give a warning when the first two conditions are met.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>, <b><a href="/docs/linux/man/1-ospent/">ospent</a>(1)</b>, <b><a href="/docs/linux/man/1-osgmlnorm/">osgmlnorm</a>(1)</b>, <b><a href="/docs/linux/man/1-osx/">osx</a>(1)</b></p> <h2>AUTHORS</h2>
<p><b>James Clark</b></p>
<p>Author.</p>
<p><b>Ian Castle</b> &lt;ian.castle@openjade.org&gt;</p>
<p>Author.</p>
