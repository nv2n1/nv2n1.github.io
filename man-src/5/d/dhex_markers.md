---
title: "dhex_markers(5)"
name: "dhex_markers"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dhex_markers/"
description: "dhex_markers – marker file for dhex"
---

<p><code>dhex_markers</code> – marker file for dhex</p> <h2>DESCRIPTION</h2>
<p>Bookmarks for dhex(1) are stored in marker files. This manpage describes the format of those marker files.</p> <h3>EXAMPLE</h3>
<p>A typical marker file looks like this: <br/> ‘<code>#DHEX MARKERS</code>’ <br/> ‘<code>#VERSION 0</code>’ <br/> ‘<code>#lines are all in hex</code>’ <br/> ‘<code>#relative positions are =, +, -</code>’ <br/> ‘<code>=0000000000000000</code>’ <br/> ‘<code>=0000000000001000</code>’ <br/> ‘<code>=0000000000002000</code>’ <br/> ‘<code>+0000000000001000</code>’ <br/> ‘<code>+0000000000002000</code>’ <br/> ‘<code>-0000000000001000</code>’ <br/> ‘<code>-0000000000002000</code>’ <br/> ‘<code>=00000005334ffeba</code>’ <br/> ‘<code>=00000000DEADBEEF</code>’ <br/> ‘<code>+000000000000BABE</code>’</p> <h2>OPTIONS</h2>
<p>In the example above, the file has two sections: A comment section, and a bookmark section.</p> <h3>Comments</h3>
<p>Comments are indicated with a '#' character. Everything afterwards in a line is being ignored when parsing the file</p> <h3>Bookmark section</h3>
<p>Bookmarks can be either absolute or relative. Lines with absolute bookmarks are starting with '=', the relative ones with '+' or '-'. The value is a 64 bit hexadecimal one.</p>
<p>There should always be 10 bookmarks per file.</p> <h2>BUGS</h2>
<p>Report bugs to ⟨dettus@dettus.net⟩. Make sure to include DHEX somewhere in the subject.</p> <h2>AUTHOR</h2>
<p>Written by Thomas Dettbarn</p> <h2>SEE ALSO</h2>
<p>dhex(1), dhexrc(5), dhex_searchlog(5).</p>
