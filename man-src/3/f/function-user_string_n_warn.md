---
title: "function::user_string_n_warn(3)"
name: "function-user_string_n_warn"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-user_string_n_warn/"
description: "function::user_string_n_warn – Retrieves string from user space"
---

<p>function::user_string_n_warn – Retrieves string from user space</p> <h2>SYNOPSIS</h2>
<pre><code>1) user_string_n_warn:string(addr:long,n:long)
2) user_string_n_warn:string(addr:long,n:long,warn_msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the user space address to retrieve the string from</p>
<p><i>n</i></p>
<p>the maximum length of the string (if not null terminated)</p>
<p><i>warn_msg</i></p>
<p>the warning message to return when data isn't available</p> <h2>DESCRIPTION</h2>
<p>1) Returns up to n characters of a C string from a given user space memory address. Reports“&lt;unknown&gt;” on the rare cases when userspace data is not accessible and warns (but does not abort) about the failure.</p>
<p>2) Returns up to n characters of a C string from a given user space memory address. Reports the given warning message on the rare cases when userspace data is not accessible and warns (but does not abort) about the failure.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::uconversions</i>(3stap)</p>
