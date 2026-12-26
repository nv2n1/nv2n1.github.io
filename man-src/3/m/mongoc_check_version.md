---
title: "mongoc_check_version(3)"
name: "mongoc_check_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_check_version/"
description: "mongoc_check_version – True if libmongoc's version is greater than or equal to the required version."
---

<pre><code>bool
mongoc_check_version (int required_major,
                      int required_minor,
                      int required_micro);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>required_major</b>: The minimum major version required.</li> <li><b>required_minor</b>: The minimum minor version required.</li> <li><b>required_micro</b>: The minimum micro version required.</li>
</ul><h2>RETURNS</h2>
<p>True if libmongoc's version is greater than or equal to the required version.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
