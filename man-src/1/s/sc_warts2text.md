---
title: "sc_warts2text(1)"
name: "sc_warts2text"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_warts2text/"
description: "sc_warts2text – simple dump of information contained in a warts file."
---

<p><code>sc_warts2text</code> – simple dump of information contained in a warts file.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_warts2text</code></td> <td>[<code>-d</code> <var>ip2descr-file</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_warts2text</code> utility provides a simple dump of information contained in a sequence of warts files. The output is the same as that which would have been provided by scamper if the text output option had been chosen instead of the warts output option when the data was collected. The options are as follows:</p>
<dl> 
<dt><code>-d</code> <var>ip2descr-file</var></dt> 
<dd>specifies the name of a file with IP-address, description mappings, one mapping per line. See the examples section for further information.</dd>
</dl>
<p>While the output of <code>sc_warts2text</code> is structured and suitable for initial analyses of results, the format of the output is not suitable for automated parsing and analysis as the output of <code>sc_warts2text</code> will change overtime with no regard to backwards compatibility. Analyses of the contents of a warts file should be made using specialised programs which link against the scamper file API.</p> <h2>EXAMPLES</h2>
<p>The command:</p>
<p>sc_warts2text file1.warts file2.warts</p>
<p>will decode and print the contents of file1.warts, followed by the contents of file2.warts.</p>
<p>The command:</p>
<p>gzcat file1.warts.gz | sc_warts2text</p>
<p>will print the contents of the uncompressed file supplied on stdin.</p>
<p>Given a set of IP-address, description pairs in a file name mappings.txt:</p>

<pre>192.0.2.1 &quot;foo&quot;
192.0.2.2 &quot;bar&quot;</pre>
<p>then the command gzcat file1.warts.gz | sc_warts2text -d mappings.txt will print the description associated with a given destination address before each result is presented.</p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_wartsdump(1), sc_warts2json(1)</p> <h2>AUTHORS</h2>
<p><code>sc_warts2text</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
