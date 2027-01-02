---
title: "xml2pib(1)"
name: "xml2pib"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2pib/"
description: "xml2pib – Qualcomm Atheros XML driven PIB editor"
---

<p>xml2pib – Qualcomm Atheros XML driven PIB editor</p>
 <h2>SYNOPSIS</h2>
<pre><code>xml2pib [options] pib-file [pib-file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>The Atheros PIB XML Editor modifies an Atheros PIB file based on XML instructions defined in one or more instruction files. Instruction files must be valid XML and conform to schema file <b>piboffset.xsd</b> or errors will occur. Always validate XML files against this schema with a validating parser before submitting them to this program. Firefox or Internet Explorer are suitable for validation purposes purpose.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>f </b><i>filename</i></dt> 
<dd>The XML instruction file. XML instruction files must conform to the Qualcomm Atheros scheme designed for this purpose. If more that one <b>.xml</b> file is specified then edits are applied in order of filename such that later edit instructions can over-write eariler instructions. Instruction files usually have a <b>.xml</b> extension but this program makes no assumption based on filename and does not enforce any filename conventions.  </dd> 
<dt>-<b>o</b></dt> 
<dd>Print the appropriate XML schema on stdout. This schema should be used to validate XML instructions using a validating parser such as Firefox or Microsoft Internet Explorer.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses printing of progress messages. This option has no effect at this time.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information. This option has no effect at this time.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>pib-file</b></dt> 
<dd>An Atheros parameter filename. Only one parameter file can be edited at a time and so care must be taken to avoid the use of wildcard filenames. Parameter files usually have a <b>.pib</b> extension but this program makes no assumption based on filename and does not enforce any filename conventions.  </dd>
</dl> <h2>SCHEMA</h2>
<p>The official Atheros XML PIB Edit schema follows. It defines general instruction file structure and the elements used to edit PIB files. This file should be a controlled document and instruction files should always be validated against it before using them to edit a PIB file. An explanation of this file appears below.</p>

<p> <br/> &lt;?xml version='1.0' encoding='iso-8859-1'?&gt; <br/> &lt;xs:schema xmlns:xs='http://www.w3.org/2001/XMLSchema' elementFormDefault='qualified'&gt; <br/> &lt;xs:element name='pib'&gt; <br/> &lt;xs:complexType&gt; <br/> &lt;xs:sequence&gt; <br/> &lt;xs:element maxOccurs='unbounded' ref='object'/&gt; <br/> &lt;/xs:sequence&gt; <br/> &lt;/xs:complexType&gt; <br/> &lt;/xs:element&gt; <br/> &lt;xs:element name='object'&gt; <br/> &lt;xs:complexType&gt; <br/> &lt;xs:attribute name='name' use='required' type='xs:NCName'/&gt; <br/> &lt;xs:sequence&gt; <br/> &lt;xs:sequence&gt; <br/> &lt;xs:element ref='offset'/&gt; <br/> &lt;xs:element ref='length'/&gt; <br/> &lt;/xs:sequence&gt; <br/> &lt;xs:choice&gt; <br/> &lt;xs:element ref='array'/&gt; <br/> &lt;xs:element ref='dataString'/&gt; <br/> &lt;xs:element ref='dataHuge'/&gt; <br/> &lt;xs:element ref='dataLong'/&gt; <br/> &lt;xs:element ref='dataWord'/&gt; <br/> &lt;xs:element ref='dataByte'/&gt; <br/> &lt;/xs:choice&gt; <br/> &lt;/xs:sequence&gt; <br/> &lt;/xs:complexType&gt; <br/> &lt;/xs:element&gt; <br/> &lt;xs:element name='length' type='xs:positiveInteger'/&gt; <br/> &lt;xs:element name='offset' type='xs:hexBinary'/&gt; <br/> &lt;xs:element name='array'&gt; <br/> &lt;xs:complexType&gt; <br/> &lt;xs:choice maxOccurs='unbounded'&gt; <br/> &lt;xs:element ref='dataByte'/&gt; <br/> &lt;xs:element ref='dataHex'/&gt; <br/> &lt;/xs:choice&gt; <br/> &lt;/xs:complexType&gt; <br/> &lt;/xs:element&gt; <br/> &lt;xs:element name='dataString' type='xs:string'/&gt; <br/> &lt;xs:element name='dataHuge' type='xs:unsignedLong'/&gt; <br/> &lt;xs:element name='dataLong' type='xs:unsignedInt'/&gt; <br/> &lt;xs:element name='dataWord' type='xs:unsignedShort'/&gt; <br/> &lt;xs:element name='dataByte' type='xs:unsignedByte'/&gt; <br/> &lt;xs:element name='dataHex' type='xs:hexBinary'/&gt; <br/> &lt;/xs:schema&gt;</p>
 <h2>ELEMENTS</h2>
<dl> 
<dt>&lt;<b>pib</b>&gt;</dt> 
<dd>The Parameter Information Block subject to edit. There is exactly one <b>pib</b> defined in an instruction file.  </dd> 
<dt>&lt;<b>object</b>&gt;</dt> 
<dd>A data region withn a <b>pib</b>. There must be at least one <b>object</b> defined inside a <b>pib</b>. Each <b>object</b> has an <b>offset</b>, a <b>length</b> and <b>data</b> where data is expressed as one <b>dataString</b>, a <b>dataByte</b>, a <b>dataHex</b> or an <b>array</b> as described below. The name attribute optional but may be used for clarity or for reporting purposes.  </dd> 
<dt>&lt;<b>offset</b>&gt;</dt> 
<dd>The relative position of the object<b> in bytes expressed in hexadecimal.</b> <b>The </b><b>offset</b> plus the <b>length</b> of an <b>object</b> cannot exceed PIB length or an error will occur. The <b>offset</b> and <b>length</b> element can appear in either order but both must appear before the data element. The <b>offset</b> element is required.  </dd> 
<dt>&lt;<b>length</b>&gt;</dt> 
<dd>The extent of the <b>object</b> expressed in decimal bytes. The <b>offset</b> plus <b>length</b> of an <b>object</b> cannot exceed PIB length. The the <b>offset</b> and <b>length</b> elements can occur in either order but both must precede the data element. The <b>length</b><b> element is required for elements </b><b>array</b> and <b>dataString</b> but may be omitted for elements <b>dataHuge</b>, <b>dataLong</b>, <b>dataWord</b> and <b>dataByte</b>.  </dd> 
<dt>&lt;<b>array</b>&gt;</dt> 
<dd>A sequence of <b>dataByte</b> and/or <b>dataHex</b> elements. The implied length is determined by array members but must equal the object <b>length</b> attribute or an error will occur. A <b>dataString</b> is illegal inside an <b>array</b>.  </dd> 
<dt>&lt;<b>dataString</b>&gt;</dt> 
<dd>Any sequence of printable characters. The implied length is 1 byte longer than the number of characters. The string will be truncated or padded with NUL bytes to match the object <b>length</b> attribute. An object <b>length</b> attribute of <b>0</b> stores one NUL byte. A <b>dataString</b> element is illegal within an <b>array</b> block.  </dd> 
<dt>&lt;<b>dataHuge</b>&gt;</dt> 
<dd>A unsigned decimal integer string that represents any 64 bit binary value. The implied length is 8 bytes. The object <b>length</b> attribute is ignored and may be omitted.  </dd> 
<dt>&lt;<b>dataLong</b>&gt;</dt> 
<dd>A unsigned decimal integer string that represents any 32 bit binary value. The implied length is 4 bytes. The object <b>length</b> attribute is ignored and may be omitted.  </dd> 
<dt>&lt;<b>dataWord</b>&gt;</dt> 
<dd>A unsigned decimal integer string that represents any 16 bit binary value. The implied length is 2 bytes. The object <b>length</b> attribute is ignored and may be omitted.  </dd> 
<dt>&lt;<b>dataByte</b>&gt;</dt> 
<dd>An unsigned decimal digit string that represents any 8 bit binary value. The implied length is 1 byte. The object <i>length</i> attribute is ignored and may be omitted.  </dd> 
<dt>&lt;<b>dataHex</b>&gt;</dt> 
<dd>A hexadecimal digit string that represents one byte for each digit pair (octet) present. There must be an even number of digits or an error will occur. The resulting length must equal the object <i>length</i> unless the value appears inside an <b>array</b>. Inside an <b>array</b>, the resulting length must not exceed the remaining <b>array</b> length.  </dd>
</dl> <h2>PROCESS</h2>
<p>The program reads one PIB file and replaces selected values with new ones, computes the new checksum and re-writes the file. New values are defined by offset, length, format and value. The object name is actually irrelevant. Critical values are the offset, length and data type/value. Obviously, care must be taken when specifying offsets and lengths to avoid editing objects incorrectly.</p>
 <h2>INSTRUCTIONS</h2>
<p>An example instruction file follows. It references the Qualcomm Atheros XML PIB Edit schema file, <b>piboffset.xsd</b>, that is shown above so that a validating parser can find the schema and perform document checks. The remainder of the file describes a series of object names, offsets, lengths and values that describe the edits to be performed.</p>

<p> <br/> &lt;pib xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot; <br/> xsi:noNamespaceSchemaLocation=&quot;piboffset.xsd&quot;&gt; <br/> &lt;object name=&quot;HFID_Manufacturer&quot;&gt; <br/> &lt;offset&gt;0024&lt;/offset&gt; <br/> &lt;length&gt;64&lt;/length&gt; <br/> &lt;dataString&gt;Atheros HomePlug AV Device&lt;/dataString&gt; <br/> &lt;/object&gt; <br/> &lt;object name=&quot;HFID_User&quot;&gt; <br/> &lt;length&gt;64&lt;/length&gt; <br/> &lt;offset&gt;0074&lt;/offset&gt; <br/> &lt;dataString&gt;Atheros&lt;/dataString&gt; <br/> &lt;/object&gt; <br/> &lt;object name=&quot;MDURole&quot;&gt; <br/> &lt;offset&gt;0101&lt;/offset&gt; <br/> &lt;dataByte&gt;0&lt;/dataByte&gt; <br/> &lt;/object&gt; <br/> &lt;object name=&quot;PriorityTTl&quot;&gt; <br/> &lt;offset&gt;0210&lt;/offset&gt; <br/> &lt;length&gt;16&lt;/length&gt; <br/> &lt;array&gt; <br/> &lt;dataHex&gt;80841E008084&lt;/dataHex&gt; <br/> &lt;dataHex&gt;1e&lt;/dataHex&gt; <br/> &lt;dataByte&gt;0&lt;/dataByte&gt; <br/> &lt;dataHex&gt;&lt;/dataHex&gt; <br/> &lt;dataHex&gt;&lt;/dataHex&gt; <br/> &lt;dataHex&gt;&lt;/dataHex&gt; <br/> &lt;dataHex&gt;&lt;/dataHex&gt; <br/> &lt;dataHex&gt;C0&lt;/dataHex&gt; <br/> &lt;dataByte&gt;198&lt;/dataByte&gt; <br/> &lt;dataHex&gt;2d&lt;/dataHex&gt; <br/> &lt;dataHex&gt;00&lt;/dataHex&gt; <br/> &lt;/array&gt; <br/> &lt;/object&gt; <br/> &lt;object name=&quot;VLANPrioTOSPrecMatrix&quot;&gt; <br/> &lt;length&gt;4&lt;/length&gt; <br/> &lt;offset&gt;0224&lt;/offset&gt; <br/> &lt;array&gt; <br/> &lt;dataByte&gt;65&lt;/dataByte&gt; <br/> &lt;dataByte&gt;250&lt;/dataByte&gt; <br/> &lt;dataHex&gt;&lt;/dataHex&gt; <br/> &lt;dataHex&gt;Fa&lt;/dataHex&gt; <br/> &lt;/array&gt; <br/> &lt;/object&gt; <br/> &lt;object name=&quot;EnableLEDThroughputIndicate&quot;&gt; <br/> &lt;length&gt;1&lt;/length&gt; <br/> &lt;offset&gt;1E94&lt;/offset&gt; <br/> &lt;dataByte&gt;0&lt;/dataByte&gt; <br/> &lt;/object&gt; <br/> &lt;object name=&quot;HFID_AVLN&quot;&gt; <br/> &lt;length&gt;64&lt;/length&gt; <br/> &lt;offset&gt;00B4&lt;/offset&gt; <br/> &lt;dataString&gt;Atheros-Net&lt;/dataString&gt; <br/> &lt;/object&gt; <br/> &lt;/pib&gt;</p>
 <h2>EXAMPLES</h2>
<p>The following example reads PIB file <b>abc.pib</b> and edits it according to instructions found in XML file <b>local.xml</b>. The PIB file is always specified first, followed by one or more XML instruction files.</p>

<p> <br/> # xml2pib abc.pib local.xml</p>

<p>The following example reads PIB file <b>abc.pib</b> and edits it according to three XML instruction files, in the order specified. Order can be critical since later edits could over-write earlier edits.</p>

<p> <br/> # xml2pib abc.pib standard.xml custom.xml errata.xml</p>

<p>The following example does nothing because no instruction files are specified.</p>

<p> <br/> # xml2pib abc.pib</p>
 <h2>SEE ALSO</h2>
<p><b>chkpib</b>(7), <b>chkpib2</b>(7), <b>getpib</b>(7<b>),</b> <b>modpib</b>(<b>1</b>), <b>pib2xml</b>(<b>1</b>), <b>pibcomp</b>(<b>1</b>), <b>pibdump</b>(<b>1</b>), <b>setpib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
