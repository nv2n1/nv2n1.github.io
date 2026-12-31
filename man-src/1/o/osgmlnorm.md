---

title: "osgmlnorm(1)"
name: "osgmlnorm"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osgmlnorm/"
description: "osgmlnorm – An SGML/XML document normalizer"
---

<p>osgmlnorm – An SGML/XML document normalizer</p> <h2>SYNOPSIS</h2>
<pre><code>osgmlnorm [-CdeghmnrRvx] [-alinktype] [-Aarchitecture] [-bbctf] [-ccatalog] [-Ddirectory...] [-Emax_errors...] [-iname...] [-fname...] [-wwarning...] [sysid...]</code></pre><h2>DESCRIPTION</h2>
<p><b>osgmlnorm</b> prints on the standard output a normalized document instance for the SGML document contained in the concatenation of the entities with system identifiers</p>
<p>When the normalized instance is prefixed with the original SGML declaration and prolog, it will have the same ESIS as the original SGML document, with the following exceptions:</p>
<p>* The output of osgmlnorm does not protect against the recognition of short reference delimiters, so any USEMAP declarations must be removed from the DTD.</p>
<p>* The normalized instance will use the reference delimiters, even if the original instance did not.</p>
<p>* If marked sections are included in the output using the -m option, the reference reserved names will be used for the status keywords even if the original instance did not.</p>
<p>* Any ESIS information relating to the SGML LINK feature will be lost.</p>
<p>The normalized instance will not use any markup minimization features except that:</p>
<p>* Any attributes that were not specified in the original instance will not be included in the normalized instance. (Current attributes will be included.)</p>
<p>* If the declared value of an attribute was a name token group, and a value was specified that was the same as the name of the attribute, then the attribute name and value indicator will be omitted. For example, with HTML osgmlnorm would output &lt;DL COMPACT&gt; rather than &lt;DL COMPACT=&quot;COMPACT&quot;&gt;</p>
<p>Part of an SGML System Conforming to International Standard ISO 8879 -- Standard Generalized Markup Language. An SGML Extended Facilities system conforming to Annex A of International Standard ISO/IEC 10744 -- Hypermedia/Time-based Structuring Language.</p>
<p>The following options are available:</p>
<p><b>-a</b><b></b><i>name</i>, <b>--activate=</b><b></b><i>name</i></p>
<p>Make doctype or linktype <i>name</i> active.</p>
<p><b>-A</b><b></b><i>architecture</i>, <b>--architecture=</b><b></b><i>architecture</i></p>
<p>Parse with respect to architecture <i>architecture</i>.</p>
<p><b>-b</b><b></b><i>bctf</i>, <b>--bctf=</b><b></b><i>bctf</i></p>
<p>Use the BCTF with name <i>bctf</i> for output.</p>
<p><b>-c</b><b></b><i>sysid</i>, <b>--catalog=</b><b></b><i>sysid</i></p>
<p>Map public identifiers and entity names to system identifiers using the catalog entry file whose system identifier is <i>sysid</i>.</p>
<p><b>-C</b>, <b>--catalogs</b></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-d</b>, <b>--dtd</b></p>
<p>Output a document type declaration with the same external identifier as the input document, and with no internal declaration subset. No check is performed that the document instance is valid with respect to this DTD.</p>
<p><b>-D</b><b></b><i>directory</i>, <b>--directory=</b><b></b><i>directory</i></p>
<p>Search <i>directory</i> for files specified in system identifiers.</p><p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p> <p><b>-e</b>, <b>--open-entities</b></p>
<p>Describe open entities in error messages.</p>
<p><b>--error-numbers</b></p>
<p>Show error numbers in error messages.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display a help text and exit.</p>
<p><b>-i</b><b></b><i>name</i>, <b>--include=</b><b></b><i>name</i></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-m</b>, <b>--marked-sections</b></p>
<p>Output any marked sections that were in the input document instance.</p>
<p><b>-n</b>, <b>--comments</b></p>
<p>Output any comments that were in the input document instance.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Raw output. Don't perform any conversion on RSs and REs when printing the entity. The entity would typically have the storage manager attribute records=asis.</p>
<p><b>-R</b>, <b>--restricted</b></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print the version number.</p>
<p><b>-w</b><b></b><i>type</i></p>
<p>Control warnings and errors according to type. This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>, <b><a href="/docs/linux/man/1-ospam/">ospam</a>(1)</b>, <b><a href="/docs/linux/man/1-ospent/">ospent</a>(1)</b>, <b><a href="/docs/linux/man/1-osx/">osx</a>(1)</b></p> <h2>AUTHORS</h2>
<p><b>James Clark</b></p>
<p>Author.</p>
<p><b>Ian Castle</b> &lt;ian.castle@openjade.org&gt;</p>
<p>Author.</p>
