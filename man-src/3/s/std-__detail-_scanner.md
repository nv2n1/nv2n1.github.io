---
title: "std::__detail::_Scanner(3)"
name: "std-__detail-_scanner"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__detail-_scanner/"
description: "std::__detail::_Scanner< _CharT > – Scans an input range for regex tokens."
---

<p>std::__detail::_Scanner&lt; _CharT &gt; – Scans an input range for regex tokens.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex_scanner.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef const std::ctype&lt; _CharT &gt; _CtypeT
typedef regex_constants::syntax_option_type _FlagT
typedef std::basic_string&lt; _CharT &gt; _StringT
enum _TokenT : unsigned { _S_token_anychar, _S_token_ord_char, _S_token_oct_num, _S_token_hex_num, _S_token_backref, _S_token_subexpr_begin, _S_token_subexpr_no_group_begin, _S_token_subexpr_lookahead_begin, _S_token_subexpr_end, _S_token_bracket_begin, _S_token_bracket_neg_begin, _S_token_bracket_end, _S_token_interval_begin, _S_token_interval_end, _S_token_quoted_class, _S_token_char_class_name, _S_token_collsymbol, _S_token_equiv_class_name, _S_token_opt, _S_token_or, _S_token_closure0, _S_token_closure1, _S_token_line_begin, _S_token_line_end, _S_token_word_bound, _S_token_comma, _S_token_dup_count, _S_token_eof, _S_token_bracket_dash, _S_token_unknown }
Token types returned from the scanner.</code></pre><h3>Public Member Functions</h3><p>_Scanner (const _CharT *__begin, const _CharT *__end, _FlagT __flags, std::locale __loc) void _M_advance () _TokenT _M_get_token () const noexcept const _StringT &amp; _M_get_value () const noexcept</p><h3>Protected Types</h3><p>enum _StateT { _S_state_normal, _S_state_in_brace, _S_state_in_bracket }</p><h3>Protected Member Functions</h3><p>const char * _M_find_escape (char __c) bool _M_is_awk () const bool _M_is_basic () const bool _M_is_ecma () const bool _M_is_extended () const bool _M_is_grep () const</p><h3>Protected Attributes</h3><p>bool _M_at_bracket_start const std::pair&lt; char, char &gt; _M_awk_escape_tbl [11] const char * _M_basic_spec_char const std::pair&lt; char, char &gt; _M_ecma_escape_tbl [8] const char * _M_ecma_spec_char const std::pair&lt; char, char &gt; * _M_escape_tbl const char * _M_extended_spec_char _FlagT _M_flags const char * _M_spec_char _StateT _M_state _TokenT _M_token const std::pair&lt; char, _TokenT &gt; _M_token_tbl [9]</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT&gt;</h3>
<p>class std::__detail::_Scanner&lt; _CharT &gt;&quot;Scans an input range for regex tokens.</p>
<p>The _Scanner class interprets the regular expression pattern in the input range passed to its constructor as a sequence of parse tokens passed to the regular expression compiler. The sequence of tokens provided depends on the flag settings passed to the constructor: different regular expression grammars will interpret the same input pattern in syntactically different ways.</p> <h2>Member Enumeration Documentation</h2> <h3>enum std::__detail::_ScannerBase::_TokenT : unsigned [inherited]</h3>
<p>Token types returned from the scanner.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
