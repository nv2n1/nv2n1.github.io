---

title: "xmlstarlet(1)"
name: "xmlstarlet"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlstarlet/"
description: "xmlstarlet – command line XML/XSLT toolkit"
---

<p>xmlstarlet – command line XML/XSLT toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>xmlstarlet [options...] {command} [cmd-options...]</code></pre><h2>INTRODUCTION</h2>
<p>XMLStarlet is a set of command line utilities (tools) which can be used to transform, query, validate, and edit XML documents and files using simple set of shell commands in similar way it is done for plain text files using UNIX grep, sed, awk, diff, patch, join, etc commands. This set of command line utilities can be used by those who deal with many XML documents on UNIX shell command prompt as well as for automated XML processing with shell scripts.</p> <h2>OPTIONS</h2>
<p><b>--version</b></p>
<p>Display the version of xmlstarlet.</p>
<p><b>--help</b></p>
<p>Display help.</p> <h2>COMMANDS</h2>
<p><b>xmlstarlet</b> <i>command</i> <b>--help</b> for command specific help</p>
<p>Available commands include:</p>
<p><b>ed (or edit)</b></p>
<p>Edit/update XML document(s).</p>
<p><b>sel (or select)</b></p>
<p>Select data or query XML document(s) (XPATH, etc).</p>
<p><b>tr (or transform)</b></p>
<p>Transform XML documents(s) using XSLT.</p>
<p><b>val (or validate)</b></p>
<p>Validate XML document(s) (well-formed/DTD/XSD/RelaxNG).</p>
<p><b>fo (or format)</b></p>
<p>Format XML document(s).</p>
<p><b>el (or elements)</b></p>
<p>Display element structure of XML document.</p>
<p><b>c14n (or canonic)</b></p>
<p>XML canonicalization.</p>
<p><b>ls (or list)</b></p>
<p>List directory as XML.</p>
<p><b>esc (or escape)</b></p>
<p>Escape special XML characters.</p>
<p><b>unesc (or unescape)</b></p>
<p>Unescape special XML characters.</p>
<p><b>pyx (or xmln)</b></p>
<p>Convert XML into PYX format (based on ESIS - ISO 8879).</p>
<p><b>p2x (or depyx)</b></p>
<p>Convert PYX into XML.</p> <h2>REFERENCES</h2>
<p>XMLStarlet is a command line toolkit to query/edit/check/transform XML documents (for more information see http://xmlstar.sourceforge.net/).</p> <h2>BUGS</h2>
<p>Report bugs to the mailing list, &lt;xmlstar-devel@lists.sourceforge.net&gt; or the bug tracker: <b>http://sourceforge.net/tracker/?group_id=66612&amp;atid=515106</b>.</p> <h2>AUTHOR</h2>
<p><b>Mikhail Grushinskiy</b></p>
<p>XMLStarlet creator.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2012</p>
