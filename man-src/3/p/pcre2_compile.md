---
title: "pcre2_compile(3)"
name: "pcre2_compile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_compile/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
pcre2_code *pcre2_compile(PCRE2_SPTR pattern, PCRE2_SIZE length,
  uint32_t options, int *errorcode, PCRE2_SIZE *erroroffset,
  pcre2_compile_context *ccontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function compiles a regular expression pattern into an internal form. Its arguments are:</p>
<p> <br/> <i>pattern</i> A string containing expression to be compiled <br/> <i>length</i> The length of the string or PCRE2_ZERO_TERMINATED <br/> <i>options</i> Primary option bits <br/> <i>errorcode</i> Where to put an error code <br/> <i>erroffset</i> Where to put an error offset <br/> <i>ccontext</i> Pointer to a compile context or NULL</p>
<p>The length of the pattern and any error offset that is returned are in code units, not characters. A NULL pattern with zero length is treated as an empty string. A compile context is needed only if you want to provide custom memory allocation functions, or to provide an external function for system stack size checking (see <b>pcre2_set_compile_recursion_guard()</b>), or to change one or more of these parameters:</p>
<p> <br/> What \R matches (Unicode newlines, or CR, LF, CRLF only); <br/> PCRE2's character tables; <br/> The newline character sequence; <br/> The compile time nested parentheses limit; <br/> The maximum pattern length (in code units) that is allowed; <br/> The additional options bits.</p>
<p>The primary option bits are:</p>
<p> <br/> PCRE2_ANCHORED Force pattern anchoring <br/> PCRE2_ALLOW_EMPTY_CLASS Allow empty classes <br/> PCRE2_ALT_BSUX Alternative handling of \u, \U, and \x <br/> PCRE2_ALT_CIRCUMFLEX Alternative handling of ^ in multiline mode <br/> PCRE2_ALT_EXTENDED_CLASS Alternative extended character class syntax <br/> PCRE2_ALT_VERBNAMES Process backslashes in verb names <br/> PCRE2_AUTO_CALLOUT Compile automatic callouts <br/> PCRE2_CASELESS Do caseless matching <br/> PCRE2_DOLLAR_ENDONLY $ not to match newline at end <br/> PCRE2_DOTALL . matches anything including NL <br/> PCRE2_DUPNAMES Allow duplicate names for subpatterns <br/> PCRE2_ENDANCHORED Pattern can match only at end of subject <br/> PCRE2_EXTENDED Ignore white space and # comments <br/> PCRE2_FIRSTLINE Force matching to be before newline <br/> PCRE2_LITERAL Pattern characters are all literal <br/> PCRE2_MATCH_INVALID_UTF Enable support for matching invalid UTF <br/> PCRE2_MATCH_UNSET_BACKREF Match unset backreferences <br/> PCRE2_MULTILINE ^ and $ match newlines within data <br/> PCRE2_NEVER_BACKSLASH_C Lock out the use of \C in patterns <br/> PCRE2_NEVER_UCP Lock out PCRE2_UCP, e.g. via (*UCP) <br/> PCRE2_NEVER_UTF Lock out PCRE2_UTF, e.g. via (*UTF) <br/> PCRE2_NO_AUTO_CAPTURE Disable numbered capturing paren- <br/> theses (named ones available) <br/> PCRE2_NO_AUTO_POSSESS Disable auto-possessification <br/> PCRE2_NO_DOTSTAR_ANCHOR Disable automatic anchoring for .* <br/> PCRE2_NO_START_OPTIMIZE Disable match-time start optimizations <br/> PCRE2_NO_UTF_CHECK Do not check the pattern for UTF validity <br/> (only relevant if PCRE2_UTF is set) <br/> PCRE2_UCP Use Unicode properties for \d, \w, etc. <br/> PCRE2_UNGREEDY Invert greediness of quantifiers <br/> PCRE2_USE_OFFSET_LIMIT Enable offset limit for unanchored matching <br/> PCRE2_UTF Treat pattern and subjects as UTF strings</p>
<p>PCRE2 must be built with Unicode support (the default) in order to use PCRE2_UTF, PCRE2_UCP and related options.</p>
<p>Additional options may be set in the compile context via the <b>pcre2_set_compile_extra_options</b> function.</p>
<p>If either of <i>errorcode</i> or <i>erroroffset</i> is NULL, the function returns NULL immediately. Otherwise, the yield of this function is a pointer to a private data structure that contains the compiled pattern, or NULL if an error was detected. In the error case, a text error message can be obtained by passing the value returned via the <i>errorcode</i> argument to the <b>pcre2_get_error_message()</b> function. The offset (in code units) where the error was encountered is returned via the <i>erroroffset</i> argument.</p>
<p>If there is no error, the value passed via <i>errorcode</i> returns the message &quot;no error&quot; if passed to <b>pcre2_get_error_message()</b>, and the value passed via <i>erroroffset</i> is zero.</p>
<p>There is a complete description of the PCRE2 native API, with more detail on each option, in the <b>pcre2api</b> page, and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
