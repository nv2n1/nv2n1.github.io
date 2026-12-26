---

title: "pcre2_set_compile_extra_options(3)"
name: "pcre2_set_compile_extra_options"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_set_compile_extra_options/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_set_compile_extra_options(pcre2_compile_context *ccontext,
  uint32_t extra_options);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets additional option bits for <b>pcre2_compile()</b> that are housed in a compile context. It completely replaces all the bits. The extra options are:</p>
<p> <br/> PCRE2_EXTRA_ALLOW_LOOKAROUND_BSK Allow \K in lookarounds <br/> PCRE2_EXTRA_ALLOW_SURROGATE_ESCAPES Allow \x{d800} to \x{dfff} <br/> in UTF-8 and UTF-32 modes <br/> PCRE2_EXTRA_ALT_BSUX Extended alternate \u, \U, and <br/> \x handling <br/> PCRE2_EXTRA_ASCII_BSD \d remains ASCII in UCP mode <br/> PCRE2_EXTRA_ASCII_BSS \s remains ASCII in UCP mode <br/> PCRE2_EXTRA_ASCII_BSW \w remains ASCII in UCP mode <br/> PCRE2_EXTRA_ASCII_DIGIT [:digit:] and [:xdigit:] POSIX classes <br/> remain ASCII in UCP mode <br/> PCRE2_EXTRA_ASCII_POSIX POSIX classes remain ASCII in <br/> UCP mode <br/> PCRE2_EXTRA_BAD_ESCAPE_IS_LITERAL Treat all invalid escapes as <br/> a literal following character <br/> PCRE2_EXTRA_CASELESS_RESTRICT Disable mixed ASCII/non-ASCII <br/> case folding <br/> PCRE2_EXTRA_ESCAPED_CR_IS_LF Interpret \r as \n <br/> PCRE2_EXTRA_MATCH_LINE Pattern matches whole lines <br/> PCRE2_EXTRA_MATCH_WORD Pattern matches &quot;words&quot; <br/> PCRE2_EXTRA_NEVER_CALLOUT Disallow callouts in pattern <br/> PCRE2_EXTRA_NO_BS0 Disallow \0 (but not \00 or \000) <br/> PCRE2_EXTRA_PYTHON_OCTAL Use Python rules for octal <br/> PCRE2_EXTRA_TURKISH_CASING Use Turkish I case folding</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
