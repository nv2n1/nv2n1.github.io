---
title: "waffle_teardown(3)"
name: "waffle_teardown"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_teardown/"
description: "waffle_teardown – Teardown waffle's per-process global state"
---

<p>waffle_teardown – Teardown waffle's per-process global state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
bool waffle_teardown(void);</code></pre><h2>DESCRIPTION</h2>
<p>Feature test macro: WAFFLE_API_VERSION &gt;= 0x0106. (See <b><a href="/docs/linux/man/7-waffle_feature_test_macros/">waffle_feature_test_macros</a></b>(7)).</p>
<p><b>waffle_teardown()</b> tears down the per-process global state of the waffle library.</p>
<p>А call to <b>waffle_teardown()</b> can fail. In the case it does the caller is advised to use <b>waffle_error_get_info</b>, <b>waffle_error_get_code</b> and/or <b>waffle_error_to_string</b> to retrieve the error. In case of an error that differs from <b>WAFFLE_ERROR_NOT_INITIALIZED</b> the caller should not use the Waffle API as the global state is likely to be in an undetermined/corrupt. In the case of <b>WAFFLE_ERROR_NOT_INITIALIZED</b> one should call <b>waffle_init()</b> prior to reusing Waffle.</p> <h2>RETURN VALUE</h2>
<p>Functions whose return type is <b>bool</b> return true on success and false on failure. Functions whose return type is a pointer return <b>NULL</b> on failure. Use <b><a href="/docs/linux/man/3-waffle_error_get_info/">waffle_error_get_info</a></b>(3) to get information about any errors.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3) for the complete list of waffle's error codes.</p>
<p><b>WAFFLE_ERROR_NOT_INITIALIZED</b></p>
<p>Waffle has not been initialized with a successful call to <b>waffle_init()</b> since the last call to <b>waffle_teardown()</b> or the start of the program.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3),</p>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7).</p> <h2>AUTHOR</h2>
<p><b>Emil Velikov</b> &lt;emil.l.velikov@gmail.com&gt;</p>
<p>Maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
