---
title: "pibcomp(1)"
name: "pibcomp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibcomp/"
description: "pibcomp – Qualcomm Atheros Parameter Block Compare Utility"
---

<p>pibcomp – Qualcomm Atheros Parameter Block Compare Utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>pibcomp [options] file file [&gt;stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Read and compare two Qualcomm Atheros powerline parameter block files and print only those objects that are different. It will detect and handle both old and new powerline parameter file formats. This program is similar to program <b>odc</b> but is designed specifically for Qualcomm Atheros powerline parameter files. Program <b>odc</b> is no longer supported and will be removed from future toolkit releases.</p>

<p>Object driven comparison requires an object definition file that lists the size and name of data data objects (ie; integers, arrays or structures) within the parameter file. Individual data members are presented as smaller, individual data dumps within a larger, overall data dump. See program pibdump for more information of object definition file format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>f</b><i> file</i></dt> 
<dd>The object definition file that lists the size, name and description of individual individual objects in order of occurance. If this option is omitted then object definitions are read from stdin. The object definition file is not modified by this program. See the <b>pibdump</b> man page for an example of an object definition file.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of a binary file. Two binary files are needed for comparison and both should conform to the object definition file for the comarison to be meaningful.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example compares file <b>abc.bin</b> and <b>def.bin</b> and prints objects that are different in hexdump format. Objects are defined in <b>objects.txt</b> and read using <b>-f</b>.</p>

<p> <br/> # pibcomp -f objects.txt abc.bin def.bin</p>
 <h2>SEE ALSO</h2>
<p><b>chkpib</b>(7), <b>chkpib2</b>(7), <b>getpib</b>(7<b>),</b> <b>modpib</b>(<b>1</b>), <b>pib2xml</b>(<b>1</b>), <b>pibdump</b>(<b>1</b>), <b>setpib</b>(<b>1</b>), <b>xml2pib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Nathaniel Houghton <br/> Charles Maier</p>
