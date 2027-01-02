---
title: "nxsummary(1)"
name: "nxsummary"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxsummary/"
description: "nxdiff – Generate summary of a NeXus file"
---

<p>nxdiff – Generate summary of a NeXus file</p> <h2>SYNOPSIS</h2>
<pre><code>nxsummary [--xml] [--value label] [--writeconfig config]
[--config config] [--verbose] [--] [--version] [-h]
[filename]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nxsummary</b> utility prints summary information about NeXus files. This program relies heavily on the configuration file that is located in &quot;<b>${HOME}/.nxsummary.conf</b>&quot; or &quot;<b>/etc/nxsummary.conf</b>&quot;. A sample configuration file can be obtained using the &quot;<b>--writeconfig</b>&quot; flag. Each <i>item</i> tag in the file describes a node to print from the NeXus file. The <i>path</i> attribute describes where in the NeXus file to get information from. The <i>label</i> attributes is what will be printed when showing the value of the specified field. The optional <i>operation</i> attribute provides for certain operations to be performed on the data before printing out the result. Valid operations are:</p>
<p> <br/> <b>COUNT</b> - The number of elements in the requested field.</p>
<p> <br/> <b>DIMS</b> - The dimensions of the requested field.</p>
<p> <br/> <b>SUM</b> - Add together all of the array elements and print the <br/> result.</p>
<p> <br/> <b>UNITS:</b><i>newunits</i> - Specify the units to print the result in.</p>
 <h2>OPTIONS</h2>
<p>The following options are supported</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Displays version information and exits.</dd> 
<dt><b>-h|--help</b></dt> 
<dd>Displays usage information and exits.</dd> 
<dt><b>--xml</b></dt> 
<dd>Print results as xml</dd> 
<dt><b>--value <i>label</i></b></dt> 
<dd>Get value of the item pointed to by the label</dd> 
<dt><b>--writeconfig <i>config</i></b></dt> 
<dd>Write the default configuration out to a file</dd> 
<dt><b>--config <i>config</i></b></dt> 
<dd>Specify configuration file</dd> 
<dt><b>--verbose</b></dt> 
<dd>Turn on verbose printing</dd> 
<dt><b>--|--ignore_rest</b></dt> 
<dd>Ignores the rest of the labeled arguments following this flag.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>nxconvert(1),</b> <b>nxdir</b>(1), <b>nxtranslate</b>(1), <b>http://www.nexusformat.org</b></p> <h2>AUTHOR</h2>
<p><b>nxsummary</b> was originally written by Peter Peterson &lt;petersonpf@ornl.gov&gt; and may be used by others.</p>
