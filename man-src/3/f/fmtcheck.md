---

title: "fmtcheck(3)"
name: "fmtcheck"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fmtcheck/"
description: "fmtcheck – sanitizes user-supplied printf(3)-style format string"
---

<p><code>fmtcheck</code> – sanitizes user-supplied <a href="/docs/linux/man/3-printf/">printf</a>(3)-style format string</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
    (See libbsd(7) for include usage.)
  
  const char *
  
  fmtcheck(const
    char *fmt_suspect, const
    char *fmt_default);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fmtcheck</code> function scans <var>fmt_suspect</var> and <var>fmt_default</var> to determine if <var>fmt_suspect</var> will consume the same argument types as <var>fmt_default</var> and to ensure that <var>fmt_suspect</var> is a valid format string.</p>
<p>The <a href="/docs/linux/man/3-printf/">printf</a>(3) family of functions can not verify the types of arguments that they are passed at run-time. In some cases, like <a href="/docs/linux/man/3-catgets/">catgets</a>(3), it is useful or necessary to use a user-supplied format string with no guarantee that the format string matches the specified parameters.</p>
<p>The <code>fmtcheck</code> function was designed to be used in these cases, as in:</p> <pre>printf(fmtcheck(user_format, standard_format), arg1, arg2);</pre> <p>In the check, field widths, fillers, precisions, etc. are ignored (unless the field width or precision is an asterisk ‘<code>*</code>’ instead of a digit string). Also, any text other than the format specifiers is completely ignored.</p>
<p>Note that the formats may be quite different as long as they accept the same parameters. For example, &quot;%ld %o %30s %#llx %-10.*e %n&quot; is compatible with &quot;This number %lu %d%% and string %s has %qd numbers and %.*g floats (%n).&quot; However, &quot;%o&quot; is not equivalent to &quot;%lx&quot; because the first requires an integer and the second requires a long, and &quot;%p&quot; is not equivalent to &quot;%lu&quot; because the first requires a pointer and the second requires a long.</p> <h2>RETURN VALUES</h2>
<p>If <var>fmt_suspect</var> is a valid format and consumes the same argument types as <var>fmt_default</var>, then the <code>fmtcheck</code> function will return <var>fmt_suspect</var>. Otherwise, it will return <var>fmt_default</var>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-printf/">printf</a>(3)</p>
