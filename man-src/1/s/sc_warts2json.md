---
title: "sc_warts2json(1)"
name: "sc_warts2json"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_warts2json/"
description: "sc_warts2json – JSON dump of information contained in a warts file."
---

<p><code>sc_warts2json</code> – JSON dump of information contained in a warts file.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_warts2json</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_warts2json</code> utility provides a JSON dump of information contained in a sequence of warts files. The output is the same as that which would have been provided by scamper if the JSON output option had been chosen instead of the warts output option when the data was collected.</p> <h2>EXAMPLES</h2>
<p>The command:</p>
<p>sc_warts2json file1.warts file2.warts</p>
<p>will decode and print the contents of file1.warts, followed by the contents of file2.warts.</p>
<p>The command:</p>
<p>gzcat file1.warts.gz | sc_warts2json</p>
<p>will print the contents of the uncompressed file supplied on stdin.</p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_wartsdump(1), sc_warts2text(1)</p> <h2>AUTHORS</h2>
<p><code>sc_warts2json</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;. The JSON output format for traceroute and ping was built on an initial prototype provided by Brian Hammond of Internap Network Services Corporation. The JSON output format for tbit and dealias was implemented by Matthew Luckie.</p>
