---
title: "mdatabase_load(3)"
name: "mdatabase_load"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdatabase_load/"
description: "mdatabase_load –"
---

<p>mdatabase_load –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* mdatabase_load (MDatabase * mdb)</code></pre><h2>DESCRIPTION</h2>
<p>Load a data from the database. The <b>mdatabase_load()</b> function loads a data specified in <b>mdb</b> and returns the contents. The type of contents depends on the type of the data.</p>
<p>If the data is of the <i>plist</i> <i>type</i>, this function returns a pointer to <i>plist</i>.</p>
<p>If the database is of the <i>chartable</i> <i>type</i>, it returns a chartable. The default value of the chartable is set according to the second tag of the data as below:</p>

<ul> <li>If the tag is <b>Msymbol</b>, the default value is <b>Mnil</b>.</li> <li>If the tag is <b>Minteger</b>, the default value is -1.</li> <li>Otherwise, the default value is NULL.</li>
</ul>
<p>If the data is of the <i>charset</i> <i>type</i>, it returns a plist of length 2 (keys are both <b>Mt</b>). The value of the first element is an array of integers that maps code points to the corresponding character codes. The value of the second element is a chartable of integers that does the reverse mapping. The charset must be defined in advance. <br/>
</p> <h2>SEE ALSO</h2>
<p><b>mdatabase_load()</b>, <b>mdatabase_define()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
