---
title: "munge_enum_int_to_str(3)"
name: "munge_enum_int_to_str"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munge_enum_int_to_str/"
description: "munge_enum_is_valid, munge_enum_int_to_str, munge_enum_str_to_int – MUNGE enumeration functions"
---

<p>munge_enum_is_valid, munge_enum_int_to_str, munge_enum_str_to_int – MUNGE enumeration functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;munge.h&gt;
int munge_enum_is_valid (munge_enum_t type, int val);
const char * munge_enum_int_to_str (munge_enum_t type, int val);
int munge_enum_str_to_int (munge_enum_t type, const char *str);
cc `pkg-config --cflags --libs munge` -o foo foo.c</code></pre><h2>DESCRIPTION</h2>
<p>The <b>munge_enum_is_valid</b>() function checks if the given value <i>val</i> is a valid MUNGE enumeration of the specified type <i>type</i> in the software configuration as currently compiled. Some enumerations correspond to options that can only be enabled at compile-time.</p>
<p>The <b>munge_enum_int_to_str</b>() function converts the MUNGE enumeration <i>val</i> of the specified type <i>type</i> into a text string.</p>
<p>The <b>munge_enum_str_to_int</b>() function converts the NUL-terminated case-insensitive string <i>str</i> into the corresponding MUNGE enumeration of the specified type <i>type</i>.</p>
 <h2>RETURN VALUE</h2>
<p>The <b>munge_enum_is_valid</b>() function returns non-zero if the given value <i>val</i> is a valid enumeration.</p>
<p>The <b>munge_enum_int_to_str</b>() function returns a NUL-terminated constant text string, or NULL on error; this string should not be freed or modified by the caller.</p>
<p>The <b>munge_enum_str_to_int</b>() function returns a MUNGE enumeration on success (i.e., &gt;= 0), or -1 on error.</p>
 <h2>ENUM TYPES</h2>
<p>The following enumeration types can be specified.</p>
<dl> 
<dt><b>MUNGE_ENUM_CIPHER</b></dt> 
<dd>Specify enumerations for the available cipher types.</dd> 
<dt><b>MUNGE_ENUM_MAC</b></dt> 
<dd>Specify enumerations for the available MAC types.</dd> 
<dt><b>MUNGE_ENUM_ZIP</b></dt> 
<dd>Specify enumerations for the available compression types.  </dd>
</dl> <h2>ERRORS</h2>
<p>Refer to <b><a href="/docs/linux/man/3-munge/">munge</a></b>(3) for a complete list of errors.</p>
 <h2>EXAMPLE</h2>
<p>The following example program illustrates how a list of available cipher types can be queried.</p>

<pre>#include &lt;stdio.h&gt;                      /* for printf() */
#include &lt;stdlib.h&gt;                     /* for exit() */
#include &lt;munge.h&gt;

int
main (int argc, char *argv[])
{
    int           i;
    const char   *p;
    munge_enum_t  t = MUNGE_ENUM_CIPHER;

    for (i = 0; (p = munge_enum_int_to_str (t, i)) != NULL; i++) {
        if (munge_enum_is_valid (t, i)) {
            printf (&quot;%2d = %s\n&quot;, i, p);
        }
    }
    exit (0);
}</pre>
 <h2>AUTHOR</h2>
<p>Chris Dunlap &lt;cdunlap@llnl.gov&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2024 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2002-2007 The Regents of the University of California.</p>
<p>MUNGE is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Additionally for the MUNGE library (libmunge), you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-munge/">munge</a></b>(1), <b><a href="/docs/linux/man/1-remunge/">remunge</a></b>(1), <b><a href="/docs/linux/man/1-unmunge/">unmunge</a></b>(1), <b><a href="/docs/linux/man/3-munge/">munge</a></b>(3), <b><a href="/docs/linux/man/3-munge_ctx/">munge_ctx</a></b>(3), <b><a href="/docs/linux/man/7-munge/">munge</a></b>(7), <b><a href="/docs/linux/man/8-munged/">munged</a></b>(8), <b>mungekey</b>(8).</p>
<p><b>https://github.com/dun/munge</b></p>
