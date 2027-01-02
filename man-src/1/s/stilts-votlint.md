---
title: "stilts-votlint(1)"
name: "stilts-votlint"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-votlint/"
description: "stilts-votlint – Validates VOTable documents"
---

<p>stilts-votlint – Validates VOTable documents</p> <h2>SYNOPSIS</h2>
<pre><code>stilts votlint [votable=&lt;location&gt;] [ucd=true|false] [unit=true|false|null] [maxrepeat=&lt;int-value&gt;] [validate=true|false] [version=1.0|1.1|1.2|1.3|1.4|1.5] [out=&lt;location&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The VOTable standard, while not hugely complicated, has a number of subtleties and it's not difficult to produce VOTable documents which violate it in various ways. In some cases the errors are small and a parser is likely to process the document without noticing the trouble. In other cases, the errors are so serious that it's hard for any software to make sense of it. In many cases in between, different software will react in different ways, in the worst case appearing to parse a VOTable but in fact understanding the wrong data.</p>

<p><i>votlint</i> is a program which can check a VOTable document and spot places where it does not conform to the VOTable standard, or places which look like they may not mean what the author intended. It is meant for use in two main scenarios:</p>
<ul> <li>For authors of VOTables and VOTable-producing software, to check that the documents they produce are legal and problem-free.</li> <li>For users of VOTables (including authors of VOTable-processing software) who are having problems with one and want to know whether it is the data or the software at fault.  </li>
</ul>
<p>Validating a VOTable document against the VOTable schema or DTD of course goes a long way towards checking a VOTable document for errors, but it by no means does the whole job, simply because the schema/DTD specification languages don't have the facilities to understand the data structure of a VOTable document. For instance the VOTable schema will allow any plain text content in a <i>TD</i> element, but whether this makes sense in a VOTable depends on the <i>datatype</i> attribute of the corresponding <i>FIELD</i> element. There are many other examples. <i>votlint</i> tackles this by parsing the VOTable document in a way which understands its structure and assessing the content as critically as it can. For any incorrect or questionable content it finds, it will output a short message describing the problem and giving its location in the document. What you do with this information is then up to you.</p>

<p>Using <i>votlint</i> is very straightforward. The <i>votable</i> argument gives the location (filename or URL) of a VOTable document. Otherwise, the document will be read from standard input. Error and warning messages will be written on standard output. Each message is prefixed with the location at which the error was found (if possible the line and column are shown, though this is dependent on your JVM's default XML parser). If multiple instances of the same problem are found, by default only a few repeats of the message are reported; this can be controlled with the <i>maxrepeat</i> parameter. The processing is SAX-based, so arbitrarily long tables can be processed without heavy memory use.</p>

<p><i>votlint</i> can't guarantee to pick up every possible error in a VOTable document, but it ought to pick up many of the most serious errors that are commonly made in authoring VOTables.</p>

<p><b>Note:</b> <i>votlint</i>'s handling of XML namespaces seems to be somewhat dependent on the XML parser in use. As far as I can see, Crimson (the default in many JREs) works for any namespace arrangements, but Xerces seems to have problems when validating documents which use namespace prefixes. Not sure about other parsers. This probably won't cause you trouble, but if it does you may need to set <i>validate=false</i> to work around it. Contact the author if this seems to be a serious issue for you.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>votable=</b><i>&lt;location&gt;</i></dt> 

</dl>
<p>Location of the VOTable to be checked. This may be a filename, URL or &quot;-&quot; (the default), to indicate standard input. The input may be compressed using one of the known compression formats (Unix compress, gzip or bzip2).</p> <dl> 
<dt><b>ucd=</b><i>true|false</i></dt> 

</dl>
<p>If true, the <i>ucd</i> attributes on FIELD and PARAM elements etc are checked for conformance against the UCD1+ standard or a list of known UCD1 terms.</p> <dl> 
<dt><b>unit=</b><i>true|false|null</i></dt> 

</dl>
<p>If true, the <i>unit</i> attributes on FIELD and PARAM elements are checked for conformance against the VOUnits standard; if false, no such checks are made.</p><p>The VOTable standard version 1.4 and later recommends use of VOUnits (there are some inconsistencies in the text on this topic in VOTable 1.4, but these are cleared up in V1.5). Earlier VOTable versions refer to a different (CDS) unit syntax, which is not checked by <i>votlint</i>. So by default unit syntax is checked when the VOTable is 1.4 or greater, and not for earlier versions, but that can be overridden by giving a <i>true</i> or <i>false</i> value for this parameter.</p>
<p>The wording of the VOTable and VOUnit standards do not strictly require use of VOUnit syntax even at VOTable 1.4, so failed checks result in Warning rather than Error reports.</p>
 <dl> 
<dt><b>maxrepeat=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>Puts a limit on the number of times that the same issue will be reported. With this set to a relatively small number, the output is not cluttered with many repetitions of the same problem.</p> <dl> 
<dt><b>validate=</b><i>true|false</i></dt> 

</dl>
<p>Whether to validate the input document aganist the VOTable DTD. If true (the default), then as well as <i>votlint</i>'s own checks, it is validated against an appropriate version of the VOTable DTD which picks up such things as the presence of unknown elements and attributes, elements in the wrong place, and so on. Sometimes however, particularly when XML namespaces are involved, the validator can get confused and may produce a lot of spurious errors. Setting this flag false prevents this validation step so that only <i>votlint</i>'s own checks are performed. In this case many violations of the VOTable standard concerning document structure will go unnoticed.</p> <dl> 
<dt><b>version=</b><i>1.0|1.1|1.2|1.3|1.4|1.5</i></dt> 

</dl>
<p>Selects the version of the VOTable standard which the input table is supposed to exemplify. The version may also be specified within the document using the &quot;version&quot; attribute of the document's VOTABLE element; if it is and it conflicts with the value specified by this flag, a warning is issued.</p><p>If no value is provided for this parameter (the default), the version will be determined from the VOTable itself.</p>
 <dl> 
<dt><b>out=</b><i>&lt;location&gt;</i></dt> 

</dl>
<p>Destination file for output messages. May be a filename or &quot;-&quot; to indicate standard output.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
