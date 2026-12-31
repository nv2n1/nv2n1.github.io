---
title: "waffle_feature_test_macros(7)"
name: "waffle_feature_test_macros"
section: "7"
letter: "w"
url: "/docs/linux/man/7-waffle_feature_test_macros/"
description: "waffle_feature_test_macros – Macros to control definitions exposed by Waffle's headers"
---

<p>waffle_feature_test_macros – Macros to control definitions exposed by Waffle's headers</p> <h2>SYNOPSIS</h2>
<pre><code>WAFFLE_API_VERSION
WAFFLE_API_EXPERIMENTAL
    </code></pre><h2>DESCRIPTION</h2>
<p>Waffle's feature test macros allow the programmer to control the definitions that are exposed by Waffle's headers when a program is compiled. Conversely, the macros allow the programmer to control which Waffle features a program's source relies on.</p>
<p>In order to be effective, a feature test macro must be defined before including any header files. This can be done either in the compilation command (cc -DMACRO=value) or by defining the macro within the source code before including any headers.</p> <h3>Specification of feature test macro requirements in manual pages</h3>
<p>When a function requires that a feature test macro be defined, the manual page docments it in the SYNOPSIS. When an enum or macro requires that a feature test macro be defined, the manual page documents it either in the SYNOPSIS or where the enum or macro first appears in the page.</p> <h3>List of feature test macros</h3>
<p><b>WAFFLE_API_VERSION</b> (since waffle 1.3)</p>
<p>This macro controls the API version exposed by Waffle's headers. The value ((<i>major</i> &lt;&lt; 8) | <i>minor</i>) exposes the API of Waffle <i>major</i>.<i>minor</i>. For example, the value 0x0103 exposes the API of Waffle 1.3. If this macro is undefined, then the headers expose the API of Waffle 1.2.</p>
<p><b>WAFFLE_API_EXPERIMENTAL</b></p>
<p>This macro exposes experimental features in Waffle's headers. Experimental features may be altered or removed without notice and do not belong to Waffle's stable API.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p>
<p><b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
