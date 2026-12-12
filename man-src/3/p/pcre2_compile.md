---
title: "pcre2_compile(3)"
name: "pcre2_compile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_compile/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 &#8211; Perl-compatible regular expressions (revised API)</p>
<h2>Synopsis</h2>
<pre><code>#include &lt;pcre2.h&gt;</code></pre>
<pre><code>pcre2_code *pcre2_compile(PCRE2_SPTR </code><i>pattern</i>, PCRE2_SIZE <i>length</i>,
<code> uint32_t </code><i>options</i>, int *<i>errorcode</i>, PCRE2_SIZE *<i>erroroffset,</i>
<code> pcre2_compile_context *</code><i>ccontext</i>);</pre>
<h2>Description</h2>
<p>This function compiles a regular expression pattern into an internal form. Its arguments are:<br/>
&nbsp;&nbsp;<i>pattern</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;A string containing expression to be compiled<br/>
&nbsp;&nbsp;<i>length</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The length of the string or PCRE2_ZERO_TERMINATED<br/>
&nbsp;&nbsp;<i>options</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Option bits<br/>
&nbsp;&nbsp;<i>errorcode</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Where to put an error code<br/>
&nbsp;&nbsp;<i>erroffset</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Where to put an error offset<br/>
&nbsp;&nbsp;<i>ccontext</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pointer to a compile context or NULL The length of the pattern and any error offset that is returned are in code units, not characters. A compile context is needed only if you want to provide custom memory allocation functions, or to provide an external function for system stack size checking, or to change one or more of these parameters:<br/>
&nbsp;&nbsp;What&nbsp;\R matches&nbsp;(Unicode newlines, or CR, LF, CRLF only);<br/>
&nbsp;&nbsp;PCRE2&#8217;s character tables;<br/>
&nbsp;&nbsp;The newline character sequence;<br/>
&nbsp;&nbsp;The compile time nested parentheses limit;<br/>
&nbsp;&nbsp;The maximum pattern length&nbsp;(in code units)&nbsp;that is allowed.<br/>
&nbsp;&nbsp;The additional options bits&nbsp;(see pcre2_set_compile_extra_options()) The option bits are:<br/>
&nbsp;&nbsp;PCRE2_ANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Force pattern anchoring<br/>
&nbsp;&nbsp;PCRE2_ALLOW_EMPTY_CLASS&nbsp;&nbsp;Allow empty classes<br/>
&nbsp;&nbsp;PCRE2_ALT_BSUX&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Alternative handling of&nbsp;&nbsp;\u,&nbsp;\U, and&nbsp;\x <br/>
&nbsp;&nbsp;PCRE2_ALT_CIRCUMFLEX&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Alternative handling of&nbsp;^&nbsp;in multiline mode <br/>
&nbsp;&nbsp;PCRE2_ALT_VERBNAMES&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Process backslashes in verb names <br/>
&nbsp;&nbsp;PCRE2_AUTO_CALLOUT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Compile automatic callouts <br/>
&nbsp;&nbsp;PCRE2_CASELESS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do caseless matching <br/>
&nbsp;&nbsp;PCRE2_DOLLAR_ENDONLY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;not to match newline at end <br/>
&nbsp;&nbsp;PCRE2_DOTALL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;. matches anything including NL <br/>
&nbsp;&nbsp;PCRE2_DUPNAMES&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Allow duplicate names for subpatterns <br/>
&nbsp;&nbsp;PCRE2_ENDANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pattern can match only at end of subject <br/>
&nbsp;&nbsp;PCRE2_EXTENDED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Ignore white space and&nbsp;#&nbsp;comments <br/>
&nbsp;&nbsp;PCRE2_FIRSTLINE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Force matching to be before newline <br/>
&nbsp;&nbsp;PCRE2_LITERAL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pattern characters are all literal <br/>
&nbsp;&nbsp;PCRE2_MATCH_INVALID_UTF&nbsp;&nbsp;Enable support for matching invalid UTF <br/>
&nbsp;&nbsp;PCRE2_MATCH_UNSET_BACKREF&nbsp;&nbsp;Match unset backreferences <br/>
&nbsp;&nbsp;PCRE2_MULTILINE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;^&nbsp;and&nbsp;$&nbsp;match newlines within data <br/>
&nbsp;&nbsp;PCRE2_NEVER_BACKSLASH_C&nbsp;&nbsp;Lock out the use of&nbsp;\C in patterns <br/>
&nbsp;&nbsp;PCRE2_NEVER_UCP&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Lock out PCRE2_UCP, e.g. via&nbsp;(*UCP) <br/>
&nbsp;&nbsp;PCRE2_NEVER_UTF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Lock out PCRE2_UTF, e.g. via&nbsp;(*UTF) <br/>
&nbsp;&nbsp;PCRE2_NO_AUTO_CAPTURE&nbsp;&nbsp;&nbsp;&nbsp;Disable numbered capturing paren- <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;theses&nbsp;(named ones available) <br/>
&nbsp;&nbsp;PCRE2_NO_AUTO_POSSESS&nbsp;&nbsp;&nbsp;&nbsp;Disable auto-possessification <br/>
&nbsp;&nbsp;PCRE2_NO_DOTSTAR_ANCHOR&nbsp;&nbsp;Disable automatic anchoring for .* <br/>
&nbsp;&nbsp;PCRE2_NO_START_OPTIMIZE&nbsp;&nbsp;Disable match-time start optimizations <br/>
&nbsp;&nbsp;PCRE2_NO_UTF_CHECK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not check the pattern for UTF validity <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(only relevant if PCRE2_UTF is set) <br/>
&nbsp;&nbsp;PCRE2_UCP&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use Unicode properties for&nbsp;\d,&nbsp;\w, etc. <br/>
&nbsp;&nbsp;PCRE2_UNGREEDY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Invert greediness of quantifiers <br/>
&nbsp;&nbsp;PCRE2_USE_OFFSET_LIMIT&nbsp;&nbsp;&nbsp;Enable offset limit for unanchored matching <br/>
&nbsp;&nbsp;PCRE2_UTF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Treat pattern and subjects as UTF strings </p>
<p> PCRE2 must be built with Unicode support (the default) in order to use PCRE2_UTF, PCRE2_UCP and related options. </p>
<p> Additional options may be set in the compile context via the <code>pcre2_set_compile_extra_options</code> function. </p>
<p> The yield of this function is a pointer to a private data structure that contains the compiled pattern, or NULL if an error was detected. </p>
<p> There is a complete description of the PCRE2 native API, with more detail on each option, in the <code>pcre2api</code> page, and a description of the POSIX API in the <code>pcre2posix</code> page. </p>
