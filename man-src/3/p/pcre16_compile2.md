---
title: "pcre16_compile2(3)"
name: "pcre16_compile2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre16_compile2/"
description: "PCRE – Perl-compatible regular expressions"
---

<p>PCRE &#8211; Perl-compatible regular expressions</p>
<h2>Synopsis</h2>
<pre><code>#include &lt;pcre.h&gt;</code></pre>
<pre><code>pcre *pcre_compile2(const char *</code><i>pattern</i>, int <i>options</i>,
<code> int *</code><i>errorcodeptr</i>,
<code> const char **</code><i>errptr</i>, int *<i>erroffset</i>,
<code> const unsigned char *</code><i>tableptr</i>);
<code>pcre16 *pcre16_compile2(PCRE_SPTR16 </code><i>pattern</i>, int <i>options</i>,
<code> int *</code><i>errorcodeptr</i>,
<code> const char **</code><i>errptr</i>, int *<i>erroffset</i>,
<code> const unsigned char *</code><i>tableptr</i>);
<code>pcre32 *pcre32_compile2(PCRE_SPTR32 </code><i>pattern</i>, int <i>options</i>,
<code> int *</code><i>errorcodeptr</i>,£
<code> const char **</code><i>errptr</i>, int *<i>erroffset</i>,
<code> const unsigned char *</code><i>tableptr</i>);</pre>
<h2>Description</h2>
<p>This function compiles a regular expression into an internal form. It is the same as <code>pcre[16|32]_compile()</code>, except for the addition of the <i>errorcodeptr</i> argument. The arguments are:<br/>
&nbsp;&nbsp;<i>pattern</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;A zero-terminated string containing the<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;regular expression to be compiled<br/>
&nbsp;&nbsp;<i>options</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Zero or more option bits<br/>
&nbsp;&nbsp;<i>errorcodeptr</i>&nbsp;&nbsp;Where to put an error code<br/>
&nbsp;&nbsp;<i>errptr</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Where to put an error message<br/>
&nbsp;&nbsp;<i>erroffset</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Offset in pattern where error was found<br/>
&nbsp;&nbsp;<i>tableptr</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pointer to character tables, or NULL to<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use the built-in default The option bits are:<br/>
&nbsp;&nbsp;PCRE_ANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Force pattern anchoring<br/>
&nbsp;&nbsp;PCRE_AUTO_CALLOUT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Compile automatic callouts<br/>
&nbsp;&nbsp;PCRE_BSR_ANYCRLF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\R matches only CR, LF, or CRLF<br/>
&nbsp;&nbsp;PCRE_BSR_UNICODE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\R matches all Unicode line endings<br/>
&nbsp;&nbsp;PCRE_CASELESS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do caseless matching<br/>
&nbsp;&nbsp;PCRE_DOLLAR_ENDONLY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;not to match newline at end<br/>
&nbsp;&nbsp;PCRE_DOTALL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;. matches anything including NL<br/>
&nbsp;&nbsp;PCRE_DUPNAMES&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Allow duplicate names for subpatterns<br/>
&nbsp;&nbsp;PCRE_EXTENDED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Ignore white space and&nbsp;#&nbsp;comments<br/>
&nbsp;&nbsp;PCRE_EXTRA&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE extra features<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(not much use currently)<br/>
&nbsp;&nbsp;PCRE_FIRSTLINE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Force matching to be before newline<br/>
&nbsp;&nbsp;PCRE_JAVASCRIPT_COMPAT&nbsp;&nbsp;JavaScript compatibility<br/>
&nbsp;&nbsp;PCRE_MULTILINE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;^&nbsp;and&nbsp;$&nbsp;match newlines within data<br/>
&nbsp;&nbsp;PCRE_NEVER_UTF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Lock out UTF, e.g. via&nbsp;(*UTF)<br/>
&nbsp;&nbsp;PCRE_NEWLINE_ANY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Recognize any Unicode newline sequence<br/>
&nbsp;&nbsp;PCRE_NEWLINE_ANYCRLF&nbsp;&nbsp;&nbsp;&nbsp;Recognize CR, LF, and CRLF as newline<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;sequences<br/>
&nbsp;&nbsp;PCRE_NEWLINE_CR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Set CR as the newline sequence<br/>
&nbsp;&nbsp;PCRE_NEWLINE_CRLF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Set CRLF as the newline sequence<br/>
&nbsp;&nbsp;PCRE_NEWLINE_LF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Set LF as the newline sequence<br/>
&nbsp;&nbsp;PCRE_NO_AUTO_CAPTURE&nbsp;&nbsp;&nbsp;&nbsp;Disable numbered capturing paren-<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;theses&nbsp;(named ones available)<br/>
&nbsp;&nbsp;PCRE_NO_AUTO_POSSESS&nbsp;&nbsp;&nbsp;&nbsp;Disable auto-possessification<br/>
&nbsp;&nbsp;PCRE_NO_START_OPTIMIZE&nbsp;&nbsp;Disable match-time start optimizations<br/>
&nbsp;&nbsp;PCRE_NO_UTF16_CHECK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not check the pattern for UTF-16<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;validity&nbsp;(only relevant if<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE_UTF16 is set)<br/>
&nbsp;&nbsp;PCRE_NO_UTF32_CHECK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not check the pattern for UTF-32<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;validity&nbsp;(only relevant if<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE_UTF32 is set)<br/>
&nbsp;&nbsp;PCRE_NO_UTF8_CHECK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not check the pattern for UTF-8<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;validity&nbsp;(only relevant if<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE_UTF8 is set)<br/>
&nbsp;&nbsp;PCRE_UCP&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use Unicode properties for&nbsp;\d,&nbsp;\w, etc.<br/>
&nbsp;&nbsp;PCRE_UNGREEDY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Invert greediness of quantifiers<br/>
&nbsp;&nbsp;PCRE_UTF16&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run&nbsp;<code>pcre16_compile()</code>&nbsp;in UTF-16 mode<br/>
&nbsp;&nbsp;PCRE_UTF32&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run&nbsp;<code>pcre32_compile()</code>&nbsp;in UTF-32 mode<br/>
&nbsp;&nbsp;PCRE_UTF8&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Run&nbsp;<code>pcre_compile()</code>&nbsp;in UTF-8 mode PCRE must be built with UTF support in order to use PCRE_UTF8/16/32 and PCRE_NO_UTF8/16/32_CHECK, and with UCP support if PCRE_UCP is used. The yield of the function is a pointer to a private data structure that contains the compiled pattern, or NULL if an error was detected. Note that compiling regular expressions with one version of PCRE for use with a different version is not guaranteed to work and may cause crashes. There is a complete description of the PCRE native API in the <code>pcreapi</code> page and a description of the POSIX API in the <code>pcreposix</code> page. </p>
