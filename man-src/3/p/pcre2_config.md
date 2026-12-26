---

title: "pcre2_config(3)"
name: "pcre2_config"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_config/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_config(uint32_t what, void
    *where);</code></pre><h2>DESCRIPTION</h2>
<p>This function makes it possible for a client program to find out which optional features are available in the version of the PCRE2 library it is using. The arguments are as follows:</p>
<p> <br/> <i>what</i> A code specifying what information is required <br/> <i>where</i> Points to where to put the information</p>
<p>If <i>where</i> is NULL, the function returns the amount of memory needed for the requested information. When the information is a string, the value is in code units; for other types of data it is in bytes.</p>
<p>If <b>where</b> is not NULL, for PCRE2_CONFIG_JITTARGET, PCRE2_CONFIG_UNICODE_VERSION, and PCRE2_CONFIG_VERSION it must point to a buffer that is large enough to hold the string. For all other codes it must point to a uint32_t integer variable. The available codes are:</p>
<p> <br/> PCRE2_CONFIG_BSR Indicates what \R matches by default: <br/> PCRE2_BSR_UNICODE <br/> PCRE2_BSR_ANYCRLF <br/> PCRE2_CONFIG_COMPILED_WIDTHS Which of 8/16/32 support was compiled <br/> PCRE2_CONFIG_DEPTHLIMIT Default backtracking depth limit <br/> PCRE2_CONFIG_HEAPLIMIT Default heap memory limit <br/> PCRE2_CONFIG_JIT Availability of just-in-time compiler <br/> support (1=yes 0=no) <br/> PCRE2_CONFIG_JITTARGET Information (a string) about the target <br/> architecture for the JIT compiler <br/> PCRE2_CONFIG_LINKSIZE Configured internal link size (2, 3, 4) <br/> PCRE2_CONFIG_MATCHLIMIT Default internal resource limit <br/> PCRE2_CONFIG_NEVER_BACKSLASH_C Whether or not \C is disabled <br/> PCRE2_CONFIG_NEWLINE Code for the default newline sequence: <br/> PCRE2_NEWLINE_CR <br/> PCRE2_NEWLINE_LF <br/> PCRE2_NEWLINE_CRLF <br/> PCRE2_NEWLINE_ANY <br/> PCRE2_NEWLINE_ANYCRLF <br/> PCRE2_NEWLINE_NUL <br/> PCRE2_CONFIG_PARENSLIMIT Default parentheses nesting limit <br/> PCRE2_CONFIG_RECURSIONLIMIT Obsolete: use PCRE2_CONFIG_DEPTHLIMIT <br/> PCRE2_CONFIG_STACKRECURSE Obsolete: always returns 0 <br/> PCRE2_CONFIG_UNICODE Availability of Unicode support (1=yes <br/> 0=no) <br/> PCRE2_CONFIG_UNICODE_VERSION The Unicode version (a string) <br/> PCRE2_CONFIG_VERSION The PCRE2 version (a string)</p>
<p>The function yields a non-negative value on success or the negative value PCRE2_ERROR_BADOPTION otherwise. This is also the result for the PCRE2_CONFIG_JITTARGET code if JIT support is not available. When a string is requested, the function returns the number of code units used, including the terminating zero.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
