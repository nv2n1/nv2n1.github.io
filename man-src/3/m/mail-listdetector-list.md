---
title: "Mail::ListDetector::List(3)"
name: "mail-listdetector-list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-list/"
description: "Mail::ListDetector::List – an object representing a mailing list"
---

<p>Mail::ListDetector::List – an object representing a mailing list</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::List;</code></pre><h2>DESCRIPTION</h2>
<p>This object provides a representation of the information extracted about a mailing list. It should not be instantiated directly by anything outside the Mail::ListDetector package.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new List object.</p> <h3>listname</h3>
<p>This method gets or sets the name of the mailing list. The name to set is an optional argument.</p> <h3>posting_address</h3>
<p>This method gets or sets the posting address of the mailing list. The posting address to set is an optional argument.</p> <h3>listsoftware</h3>
<p>This method gets or sets the mailing list software name. The name to set is an optional argument.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Michael Stevens - michael@etla.org.</p>
