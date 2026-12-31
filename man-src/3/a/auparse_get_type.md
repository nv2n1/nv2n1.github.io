---

title: "auparse_get_type(3)"
name: "auparse_get_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_get_type/"
description: "auparse_get_type – get record's type"
---

<p>auparse_get_type – get record's type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>int auparse_get_type(const auparse_state_t *au);"</p><h2>DESCRIPTION</h2>
<p>auparse_get_type will return the integer value for the current record of the current event.</p>
 <h2>RETURN VALUE</h2>
<p>auparse_get_type returns 0 if an error occurs; otherwise, the record's type.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_get_type_name/">auparse_get_type_name</a></b>(3),<b><a href="/docs/linux/man/3-auparse_next_record/">auparse_next_record</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
