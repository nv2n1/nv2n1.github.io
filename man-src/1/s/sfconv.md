---

title: "sfconv(1)"
name: "sfconv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfconv/"
description: "sfconv – A tool for converting the encoding of Standard Format (SF) files"
---

<p>sfconv – A tool for converting the encoding of Standard Format (SF) files</p> <h2>SYNOPSIS</h2>
<h3>8-bit to Unicode:</h3><dl> 
<dt>sfconv <b>-8u</b> [-utf8|-be|-le] [-bom] <b>-c</b> ControlFile [-d MappingDirectory] <b>-i</b> InFile <b>-o</b> OutFile</dt> 

</dl><h3>Unicode to 8-bit:</h3><dl> 
<dt>sfconv <b>-u8</b> [-utf8|-be|-le] <b>-c</b> ControlFile [-d MappingDirectory] <b>-i</b> InFile <b>-o</b> OutFile</dt> 

</dl><h2>DESCRIPTION</h2>
<p>A tool for converting Standard Format (SF) files is included in the current TECkit package. This is <b>sfconv</b> , a command-line tool that uses an XML “control file” to specify the mappings associated with the various markers in an SF file. Note that the current SFconv tool should be considered a prototype rather than a full solution to the issue of SF conversions. A more complete tool with an improved user interface would be desirable.</p> <h2>OPTIONS</h2>
<p>The SFconv utility uses command-line options to specify the conversion direction, control file, and input and output files. The required arguments are:</p>
<dl> 
<dt><b>-8u</b>|<b>-u8</b></dt> 
<dd>conversion direction: 8-bit to Unicode or vice versa</dd> 
<dt><b>-c</b>controlFile</dt> 
<dd>specifies XML control file</dd> 
<dt><b>-i</b>inFile</dt> 
<dd>specifies filename of input SF file</dd> 
<dt><b>-o</b>outFile</dt> 
<dd>specifies filename for converted output <p>In addition, the following optional arguments may be used if appropriate:</p> </dd> 
<dt><b>-d</b>mappingDir</dt> 
<dd>directory where mapping files ( .tec files) are to be found</dd> 
<dt><b>-utf8</b>|<b>-be</b>|<b>-le</b></dt> 
<dd>Unicode encoding form: UTF-8, UTF-16BE, or UTF16-LE (default is UTF8 for output, or detected from input file if BOM is present)</dd> 
<dt><b>-bom</b></dt> 
<dd>(only when mapping to Unicode) write initial BOM to the output file</dd> 
<dt><b>-nfc</b>|<b>-nfd</b></dt> 
<dd>(only when mapping to Unicode) normalize to NFC or NFD</dd>
</dl> <h2>Further Information</h2>
<p>For further information see the document TECkit_Tools.pdf. On a Debian system, this can be found in /usr/share/doc/teckit.</p>
