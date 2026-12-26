---

title: "pcre2_set_newline(3)"
name: "pcre2_set_newline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_set_newline/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_set_newline(pcre2_compile_context *ccontext,
  uint32_t value);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets the newline convention within a compile context. This specifies which character(s) are recognized as newlines when compiling and matching patterns. The second argument must be one of:</p>
<p> <br/> PCRE2_NEWLINE_CR Carriage return only <br/> PCRE2_NEWLINE_LF Linefeed only <br/> PCRE2_NEWLINE_CRLF CR followed by LF only <br/> PCRE2_NEWLINE_ANYCRLF Any of the above <br/> PCRE2_NEWLINE_ANY Any Unicode newline sequence <br/> PCRE2_NEWLINE_NUL The NUL character (binary zero)</p>
<p>The result is zero for success or PCRE2_ERROR_BADDATA if the second argument is invalid.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
