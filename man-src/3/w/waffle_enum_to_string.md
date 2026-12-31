---
title: "waffle_enum_to_string(3)"
name: "waffle_enum_to_string"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_enum_to_string/"
description: "waffle_enum, waffle_enum_to_string – Utilities for waffle enums"
---

<p>waffle_enum, waffle_enum_to_string – Utilities for waffle enums</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
enum waffle_enum {...};
      
const char* waffle_enum_to_string(int32_t e);</code></pre><h2>DESCRIPTION</h2>
<p><b>waffle_enum_to_string()</b></p>
<p>Convert an <b>waffle_enum</b> token to a string. For example, convert <b>WAFFLE_DONT_CARE</b> to &quot;WAFFLE_DONT_CARE&quot;. Return null if the token is not a valid <b>waffle_enum</b>.</p><p>This function always sets the error code to <b>WAFFLE_NO_ERROR</b>. It can be called before waffle has been successfully initialized with <b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3)</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
