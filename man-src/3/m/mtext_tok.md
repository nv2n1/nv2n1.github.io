---
title: "mtext_tok(3)"
name: "mtext_tok"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_tok/"
description: "mtext_tok –"
---

<p>mtext_tok –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_tok (MText * mt, MText * delim, int * pos)</code></pre><h2>DESCRIPTION</h2>
<p>Look for a token in an M-text. The <b>mtext_tok()</b> function searches a token that firstly occurs after position <b>pos</b> in M-text <b>mt</b>. Here, a token means a substring each of which does not appear in M-text <b>delim</b>. Note that the type of <b>pos</b> is not int but pointer to int.</p> <h2>RETURN VALUE</h2>
<p>If a token is found, <b>mtext_tok()</b> copies the corresponding part of <b>mt</b> and returns a pointer to the copy. In this case, <b>pos</b> is set to the end of the found token. If no token is found, it returns NULL without changing the external variable <b>merror_code</b>. If an error is detected, it returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
