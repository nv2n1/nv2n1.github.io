---
title: "unibi_format(3)"
name: "unibi_format"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_format/"
description: "unibi_format, unibi_run – interpret a terminfo format string"
---

<p>unibi_format, unibi_run – interpret a terminfo format string</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;unibilium.h&gt;
  
  void unibi_format(
      unibi_var_t var_dyn[26],
      unibi_var_t var_static[26],
      const char *fmt,
      unibi_var_t param[9],
      void (*out)(void *, const char *, size_t),
      void *ctx1,
      void (*pad)(void *, size_t, int, int),
      void *ctx2
  );
  
  size_t unibi_run(const char *fmt, unibi_var_t param[9], char *p, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;unibi_format&quot; takes a format string <i>fmt</i> and executes it. All output is done by (possibly repeated) calls to <i>out</i>. In the calls to <i>out</i> the first argument is always <i>ctx1</i>, the second argument is a pointer to a chunk of data, and the third argument is a count specifying the size of the chunk in bytes.</p>
<p><i>pad</i> is used when the format string contains &quot;$&lt;...&gt;&quot; padding instructions. In the calls to <i>pad</i> the first argument is always <i>ctx2</i>, the second argument is the delay in tenths of milliseconds, the third argument is a boolean flag indicating whether &quot;*&quot; (proportional delay) was specified in the format string, and the fourth argument is a boolean flag indicating whether &quot;/&quot; (forced padding) was specified in the format string. Thus a format string of &quot;$&lt;5/&gt;&quot; would translate into &quot;pad(ctx2, 50, 0, 1)&quot;. You may pass a null pointer for <i>pad</i>; in that case padding instructions are silently skipped.</p>
<p>The values of <i>param</i> are used for the format codes %p1 .. %p9; the values of <i>var_dyn</i> and <i>var_static</i> are used for the so-called dynamic/static variables %Pa .. %Pz and %PA .. %PZ, respectively.</p>
<p>&quot;unibi_run&quot; is a wrapper around &quot;unibi_format&quot;. It passes two arrays (each initialized to 26 zeroes) as <i>var_dyn</i> and <i>var_static</i>. <i>fmt</i> and <i>param</i> are passed on unchanged. It ignores padding and places all normal output in the buffer pointed to by <i>p</i>. <i>n</i> is the size of the buffer; at most <i>n</i> bytes will be written to <i>p</i>.</p> <h2>RETURN VALUE</h2>
<p>&quot;unibi_run&quot; returns the number of bytes that would have been written if the buffer was big enough. Thus the number of valid bytes in <i>p</i> after a call to &quot;unibi_run&quot; is the minimum of <i>n</i> and the return value of &quot;unibi_run&quot;.</p> <h2>SEE ALSO</h2>
<p><b>unibi_var_from_num</b>(3), <b>unibi_var_from_str</b>(3), <b>unibilium.h</b>(3)</p>
