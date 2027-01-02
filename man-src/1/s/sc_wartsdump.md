---
title: "sc_wartsdump(1)"
name: "sc_wartsdump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_wartsdump/"
description: "sc_wartsdump – verbose dump of information contained in a warts file."
---

<p><code>sc_wartsdump</code> – verbose dump of information contained in a warts file.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_wartsdump</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_wartsdump</code> provides a verbose dump of information contained in a sequence of warts files. While the output is structured and suitable for initial analyses of results, the format of the output is not suitable for automated parsing and analysis as the output of <code>sc_wartsdump</code> will change overtime with no regard to backwards compatibility. Analyses of the contents of a warts file should be made using specialised programs which link against the scamper file API.</p> <h2>EXAMPLES</h2>
<p>The command:</p>
<p>sc_wartsdump file1.warts file2.warts</p>
<p>will decode and print the contents of file1.warts, followed by the contents of file2.warts.</p>
<p>The command:</p>
<p>gzcat file1.warts.gz | sc_wartsdump</p>
<p>will print the contents of the uncompressed file supplied on stdin.</p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_warts2text(1)</p> <h2>AUTHORS</h2>
<p><code>sc_wartsdump</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
