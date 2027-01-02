---
title: "dhex_searchlog(5)"
name: "dhex_searchlog"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dhex_searchlog/"
description: "dhex_searchlog – search log file for dhex"
---

<p><code>dhex_searchlog</code> – search log file for dhex</p> <h2>DESCRIPTION</h2>
<p>Searchlogs for dhex(1) are stored in searchlog files. This manpage describes the format of those files.</p> <h3>EXAMPLE</h3>
<p>A typical searchlog file looks like this: <br/> ‘<code>#DHEX SEARCHLOG</code>’ <br/> ‘<code>#VERSION 0</code>’ <br/> ‘<code>#Search was for d0 0f af fe</code>’ <br/> ‘<code>#lines are all in hex</code>’ <br/> ‘<code>0000000000002385</code>’ <br/> ‘<code>0000000000002e21</code>’ <br/> ‘<code>0000000000006acb</code>’ <br/> ‘<code>0000000000006b8b</code>’ <br/> ‘<code>000000000000cd27</code>’</p> <h2>OPTIONS</h2>
<p>In the example above, the file has two sections: A comment section, and an offset section.</p> <h3>Comments</h3>
<p>Comments are indicated with a '#' character. Everything afterwards in a line is being ignored when parsing the file</p> <h3>Offset section</h3>
<p>Offsets are 64 bit addresses presented as hexadecimal values. It is the offset where the searchstring occurred as result when the searchlog was written. And it is also where the next search is being conducted when reading the searchlog.</p> <h2>BUGS</h2>
<p>Report bugs to ⟨dettus@dettus.net⟩. Make sure to include DHEX somewhere in the subject.</p> <h2>AUTHOR</h2>
<p>Written by Thomas Dettbarn</p> <h2>SEE ALSO</h2>
<p>dhex(1), dhexrc(5), dhex_markers(5).</p>
