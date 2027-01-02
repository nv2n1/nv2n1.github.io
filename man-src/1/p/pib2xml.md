---
title: "pib2xml(1)"
name: "pib2xml"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pib2xml/"
description: "pib2xml – print object driven xml editior intructions"
---

<p>pib2xml – print object driven xml editior intructions</p>
 <h2>SYNOPSIS</h2>
<pre><code>pib2xml [options] file [file] [...] [&gt;stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Write XML editor instructions on stdout. This requires an object definition file that contains the size and name of data regions and members within a binary object or file. Individual data members are presented as XML instructions that can be used by program <b>pxe</b> to edit PIB files.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>f</b><i> definitions</i></dt> 
<dd>The name of the object definition file that contains the size, name and description of objects within a binary file. The definition file is not modified. This option is required. There is no default file.  </dd> 
<dt>-<b>s</b><i> schema</i></dt> 
<dd>The url for the XML schema. The default schema is <b>piboffset.xsd</b> for the Qualcomm Atheros Powerline Toolkit verion of this program.  </dd> 
<dt>-<b>x</b></dt> 
<dd>Print an XML schema on stdout. This schema defines the elements and attributes used to define data objects and members read from input files. It can be used to validate XML files used with program <b>pxe</b>.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of a binary file. The file must have either Thunderbolt/Lightning or Panther/Lynx format or output will be incorrect. The file is not modified by this program. Only one such file is permitted on the command line.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following is an example object definition file that defines a standard ethernet frame and member fields within it. The comments and descriptions shown are optional. The field lengths and field names are not. Zero-length fields denote arbitrary field groups and are used by program <b>offset</b> to print headings.</p>

<p> <br/> # ======================================== <br/> # <br/> # ----------------------------------------</p>
<p> <br/> 0 header <br/> 6 ODA Own Destination Address <br/> 6 OSA Own Source Address <br/> 2 ET Ethertype or frame length</p>
<p> <br/> # ======================================== <br/> # <br/> # ----------------------------------------</p>
<p> <br/> 0 body <br/> 1500 Payload</p>
<p> <br/> # ======================================== <br/> # <br/> # ----------------------------------------</p>
<p> <br/> 0 trailer <br/> 4 CRC Cyclical Redundancy Check</p>

<p>The following command uses object definition file <b>ether.txt</b> to identify and display member fields within binary file <b>abc.bin</b> as a set of xml instructions that can be used by program <b>xde</b> to edit other files.</p>

<p> <br/> # pib2xml -f ether.txt abc.bin</p>

<p>The next command writes the xml schema that defines the elements and attributes used in the edit instructions to file <b>data.xsd</b>. This file can be used to validate xml edit instructions.</p>

<p> <br/> # pib2xml -x &gt; data.xsd</p>
 <h2>SEE ALSO</h2>
<p><b>chkpib</b>(7), <b>chkpib2</b>(7), <b>getpib</b>(7<b>),</b> <b>modpib</b>(<b>1</b>), <b>pibcomp</b>(<b>1</b>), <b>pibdump</b>(<b>1</b>), <b>setpib</b>(<b>1</b>), <b>xml2pib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
