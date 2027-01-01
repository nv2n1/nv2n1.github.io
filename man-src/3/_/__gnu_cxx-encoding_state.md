---
title: "__gnu_cxx::encoding_state(3)"
name: "__gnu_cxx-encoding_state"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-encoding_state/"
description: "__gnu_cxx::encoding_state – Extension to use iconv for dealing with character encodings."
---

<p>__gnu_cxx::encoding_state – Extension to use iconv for dealing with character encodings.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;codecvt_specializations.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef iconv_t descriptor_type</code></pre><h3>Public Member Functions</h3><p>encoding_state (const char *__int, const char *__ext, int __ibom=0, int __ebom=0, int __bytes=1) encoding_state (const encoding_state &amp;__obj) int character_ratio () const int external_bom () const const std::string external_encoding () const bool good () const throw () const descriptor_type &amp; in_descriptor () const int internal_bom () const const std::string internal_encoding () const encoding_state &amp; operator= (const encoding_state &amp;__obj) const descriptor_type &amp; out_descriptor () const</p><h3>Protected Member Functions</h3><pre><code>void construct (const encoding_state &amp;__obj)
void destroy () throw ()
void init ()</code></pre><h3>Protected Attributes</h3><p>int _M_bytes int _M_ext_bom std::string _M_ext_enc descriptor_type _M_in_desc int _M_int_bom std::string _M_int_enc descriptor_type _M_out_desc</p><h2>Detailed Description</h2>
<p>Extension to use iconv for dealing with character encodings.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
