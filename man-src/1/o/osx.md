---

title: "osx(1)"
name: "osx"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osx/"
description: "osx – An SGML to XML converter"
---

<p>osx – An SGML to XML converter</p> <h2>SYNOPSIS</h2>
<pre><code>osx [-CeghnRvx] [-aname] [-Aarchitecture] [-bencoding] [-ccatalog_file] [-ddirectory] [-Ddirectory] [-iname] [-ffile] [-ldtd_file] [-wwarning_type] [-xxml_output_option...] [sysid...]</code></pre><h2>DESCRIPTION</h2>
<p><b>osx</b> converts SGML to XML. <b>osx</b> parses and validates the SGML document contained in</p>
<p>and writes an equivalent XML document to the standard output. <b>osx</b> will warn about SGML constructs which have no XML equivalent.</p>
<p>Part of an SGML System Conforming to International Standard ISO 8879 -- Standard Generalized Markup Language. An SGML Extended Facilities system conforming to Annex A of International Standard ISO/IEC 10744 -- Hypermedia/Time-based Structuring Language.</p> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<p><b>-a</b><b></b><i>name</i>, <b>--activate=</b><b></b><i>name</i></p>
<p>Make doctype or linkname <i>name</i> active.</p>
<p><b>-A</b><b></b><i>name</i>, <b>--architecture=</b><b></b><i>name</i></p>
<p>Parse with respect to architecture <i>name</i>.</p>
<p><b>-b</b><b></b><i>encoding</i>, <b>--encoding=</b><b></b><i>encoding</i></p>
<p>Use the BCTF <i>encoding</i> for output. By default <b>osx</b> uses UTF-8.</p>
<p><b>-c</b><b></b><i>sysid</i>, <b>--catalog=</b><b></b><i>sysid</i></p>
<p>Map public identifiers and entity names to system identifiers using the catalog entry file whose system identifier is <i>sysid</i>.</p>
<p><b>-C</b>, <b>--catalogs</b></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-d</b><b></b><i>directory</i>, <b>--entity_output_location=</b><b></b><i>directory</i></p>
<p>Place output files in <i>directory</i>.</p>
<p><b>-D</b><b></b><i>directory</i>, <b>--directory=</b><b></b><i>directory</i></p>
<p>Search <i>directory</i> for files specified in system identifiers. This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-e</b>, <b>--open-entities</b></p>
<p>Describe open entities in error messages.</p>
<p><b>-E</b><b></b><i>max_errors</i>, <b>--max-errors=</b><b></b><i>max_errors</i></p>
<p>Give up after <i>max_errors</i> errors.</p>
<p><b>-f</b><b></b><i>file</i>, <b>--error-file=</b><b></b><i>file</i></p>
<p>Redirect errors to <i>file</i>. This is useful mainly with shells that do not support redirection of stderr.</p>
<p><b>-g</b>, <b>--open-elements</b></p>
<p>Describe open elements in error messages.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display a help text and exit.</p>
<p><b>-i</b><b></b><i>name</i>, <b>--include=</b><b></b><i>name</i></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-l</b><b></b><i>dtd-file</i>, <b>--dtd_location=</b><b></b><i>dtd-file</i></p>
<p>Specify that the resulting XML file should conform to the DTD in <i>dtd-file</i>.</p>
<p><b>-n</b>, <b>--error-numbers</b></p>
<p>Show error numbers in error messages.</p>
<p><b>--references</b></p>
<p>Show references in error messages.</p>
<p><b>-R</b>, <b>--restricted</b></p>
<p>This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print the version number and exit.</p>
<p><b>-w</b><b></b><i>type</i>, <b>--warning=</b><b></b><i>type</i></p>
<p>Control warnings and errors according to type. This has the same effect as in <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>.</p>
<p><b>-x</b><b></b><i>xml_output_option</i>, <b>--xml-output-option=</b><b></b><i>xml_output_option</i></p>
<p>Control the XML output according to the value of <i>xml_output_option</i> as follows:</p><p><b>no-nl-in-tag</b> Don't use newlines inside start-tags. Usually <b>osx</b> uses newlines inside start-tags so as to reduce the probability of excessively long lines.</p>
<p><b>id</b> Output attribute declarations for ID attributes.</p>
<p><b>notation</b> Output declarations for notations.</p>
<p><b>ndata</b> Output declarations for external data entities. XML requires these to be NDATA. <b>osx</b> will warn about CDATA and SDATA external data entities and output them as NDATA entities.</p>
<p><b>cdata</b> Use XML CDATA sections for CDATA marked sections and for elements with a declared content of CDATA.</p>
<p><b>comment</b> Output comment declarations. Comment declarations in the DTD will not be output.</p>
<p><b>lower</b> Prefer lower case. Names that were subjected to upper-case substitution by SGML will be folded to lower case. This does not include reserved names; XML requires these to be in upper-case.</p>
<p><b>pi-escape</b> Escape &amp;&lt;&gt; in the contents of processing instructions using the amp, lt and gt entities. This allows processing instructions to contain the string &gt;?, but requires that applications handle the escapes.</p>
<p><b>empty</b> Use the &lt;e/&gt; syntax for element types e declared as EMPTY.</p>
<p><b>attlist</b> Output an ATTLIST declaration for every element specifying the type of all attributes. The default will always be #IMPLIED.</p>
<p><b>report-input-sources</b> Output a processing instruction to report when an input source other than the main file is opened or closed in the instance. Do not report any input source changes in the DTD.</p>
<p><b>report-entities</b> Output a processing instruction to report when an external entity reference has been resolved in the instance. Do not report any entity resolutions in the DTD.</p>
<p><b>no-expand-external</b> Preserve external entities, write a declaration driver file named &quot;extEntities.dtf&quot;, and include that file in the instance's internal subset.</p>
<p><b>no-expand-internal</b> Preserve internal entities, write a declaration driver file named &quot;intEntities.dtf&quot;, and include that file in the instance's internal subset.</p>
<p><b>no-external-decl</b> Do not include the external entities declaration driver file in the instance's internal subset.</p>
<p><b>no-internal-decl</b> Do not include the internal entities declaration driver file in the instance's internal subset.</p>
<p><b>no-output-outside-outdir</b> When preserving external entities, do not write output files outside the specified output directory (&quot;.&quot; by default). In other words, if an external entity's system identifier includes enough instances of &quot;..&quot; to cause osx to write a file outside (above) the output directory, exit (by default osx will issue a warning but will write the file and continue.</p>
<p><b>no-overwrite</b> When preserving internal or external entities, multiple output files will be written. If this option is specified, do not overwrite existing files; instead, attempt to append a number to the end of the original filename to create a unique filename. Exit with an error if too many (100) such files already exist.</p>
<p><b>preserve-case</b> Preserve casing as specified in the DTD for element names; attribute names; attribute values which are token lists.</p>
<p><b>sdata-as-pis</b> When translating SDATA entities (whether expanding them or providing a definition for them in the output's internal subset), express them as processing instructions instead of as general internal entities.</p>
<p>Multiple <b>-x</b> options are allowed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a>(1)</b>, <b><a href="/docs/linux/man/1-ospam/">ospam</a>(1)</b>, <b><a href="/docs/linux/man/1-osgmlnorm/">osgmlnorm</a>(1)</b>, <b><a href="/docs/linux/man/1-ospent/">ospent</a>(1)</b></p> <h2>AUTHORS</h2>
<p><b>James Clark</b></p>
<p>Author.</p>
<p><b>Ian Castle</b> &lt;ian.castle@openjade.org&gt;</p>
<p>Author.</p>
