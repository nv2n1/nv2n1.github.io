---

title: "pcre2_set_newline(3)"
name: "pcre2_set_newline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_set_newline/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 &#8211; Perl-compatible regular expressions (revised API) </p>

<p> <code>#include &lt;pcre2.h&gt;</code> </p>
<pre><code>
 int pcre2_set_newline(pcre2_compile_context *  ccontext ,
   uint32_t  value );
</code></pre>
<h2>DESCRIPTION</h2>
<p>This function sets the newline convention within a compile context. This specifies which character(s) are recognized as newlines when compiling and matching patterns. The second argument must be one of: </p>
<p> <br/>
&nbsp;&nbsp;PCRE2_NEWLINE_CR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Carriage return only <br/>
&nbsp;&nbsp;PCRE2_NEWLINE_LF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Linefeed only <br/>
&nbsp;&nbsp;PCRE2_NEWLINE_CRLF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;CR followed by LF only <br/>
&nbsp;&nbsp;PCRE2_NEWLINE_ANYCRLF&nbsp;&nbsp;&nbsp;Any of the above <br/>
&nbsp;&nbsp;PCRE2_NEWLINE_ANY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Any Unicode newline sequence <br/>
&nbsp;&nbsp;PCRE2_NEWLINE_NUL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The NUL character&nbsp;(binary zero) </p>
<p>The result is zero for success or PCRE2_ERROR_BADDATA if the second argument is invalid. </p>
<p>There is a complete description of the PCRE2 native API in the <code>pcre2api</code> page and a description of the POSIX API in the <code>pcre2posix</code> page. </p>
