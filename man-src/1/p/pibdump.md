---
title: "pibdump(1)"
name: "pibdump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibdump/"
description: "pibdump – Qualcomm Atheros Parameter Information Block Dump Utility"
---

<p>pibdump – Qualcomm Atheros Parameter Information Block Dump Utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>pibdump [options] file [&gt;stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Read a Qualcomm Atheros powerline parameter information block (PIB) file and print an object driven dump on stdout. This program replaces program <b>odd</b> because it distinguishes between legacy and current PIB file formats.</p>

<p>An object driven dump requires an object definition file that lists the size and name of data objects (ie; integers, arrays or structures) within the parameter file. Individual data members are presented as smaller, individual data dumps within a larger, overall data dump.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>f</b><i> file</i></dt> 
<dd>The object definition file that lists the size, name and description of individual individual objects in order of occurance. If this option is omitted then object definitions are read from stdin. The object definition file is not modified by this program.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of a binary file. The file must have either Thunderbolt/Lightning or Panther/Lynx format or output will be incorrect. The file is not modified by this program. Only one such file is permitted on the command line.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following is an example object definition file for an Ethernet frame. Frame fields, like <b>ODA</b>, <b>OSA</b> and <b>ETHTYPE</b>, are defined by <i>length</i> in order of their appears in the frame. Array subscripts following object names are optional but, if present, become part of the object name. Fields having no <i>length</i> are headers and will be ignored. Comments and blank lines are also ignored.</p>

<p> <br/> # ======================================== <br/> # <br/> # ----------------------------------------</p>
<p> <br/> 0 header</p>
<p> <br/> 6 ODA[6] Own Destination Address <br/> 6 OSA[6] Own Source Address <br/> 2 ETHTYPE Ethertype or frame length</p>
<p> <br/> # ======================================== <br/> # <br/> # ----------------------------------------</p>
<p> <br/> 0 body</p>
<p> <br/> 1500 Payload[1500]</p>
<p> <br/> # ======================================== <br/> # <br/> # ----------------------------------------</p>
<p> <br/> 0 trailer</p>
<p> <br/> 4 CRC Cyclical Redundancy Check</p>

<p>The following command uses object definition file <b>ether.txt</b> to identify and display member fields within binary file <b>abc.bin</b> in hexadecimal dump format.</p>

<p> <br/> # pibdump -f ether.txt abc.bin</p>
 <h2>SEE ALSO</h2>
<p><b>chkpib</b>(7), <b>chkpib2</b>(7), <b>getpib</b>(7<b>),</b> <b>modpib</b>(<b>1</b>), <b>pib2xml</b>(<b>1</b>), <b>pibcomp</b>(<b>1</b>), <b>setpib</b>(<b>1</b>), <b>xml2pib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
