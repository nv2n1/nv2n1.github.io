---
title: "libwget-hash(3)"
name: "libwget-hash"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-hash/"
description: "libwget-hash – Hash convenience functions"
---

<p>libwget-hash – Hash convenience functions</p> <h2>SYNOPSIS</h2>
<h3>Files</h3><p>file hashfile.c Hashing functions.</p><h3>Typedefs</h3><pre><code>typedef struct wget_hash_hd_st wget_hash_hd
Type for hash / digest routines.</code></pre><h3>Enumerations</h3><p>enum wget_digest_algorithm { WGET_DIGTYPE_UNKNOWN = 0, WGET_DIGTYPE_MD5, WGET_DIGTYPE_SHA1, WGET_DIGTYPE_RMD160, WGET_DIGTYPE_MD2, WGET_DIGTYPE_SHA256, WGET_DIGTYPE_SHA384, WGET_DIGTYPE_SHA512, WGET_DIGTYPE_SHA224, WGET_DIGTYPE_MAX } Enumeration of different hash digest algorithms.</p><h3>Functions</h3><pre><code>void wget_hash_printf_hex (wget_digest_algorithm algorithm, char *out, size_t outsize, const char *fmt,...)</code></pre><h2>Detailed Description</h2>
<p>Provides Hash helper functions</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>wget_digest_algorithm</b></h3>
<p>Enumeration of different hash digest algorithms.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>WGET_DIGTYPE_UNKNOWN </i></b></dt> 
<dd>Indicates 'Unknown hash algorithm', returned by wget_hash_get_algorithm()</dd> 
<dt><b><i>WGET_DIGTYPE_MD5 </i></b></dt> 
<dd>Type 'MD5' digest</dd> 
<dt><b><i>WGET_DIGTYPE_SHA1 </i></b></dt> 
<dd>Type SHA1 digest</dd> 
<dt><b><i>WGET_DIGTYPE_RMD160 </i></b></dt> 
<dd>Type RMD160 digest</dd> 
<dt><b><i>WGET_DIGTYPE_MD2 </i></b></dt> 
<dd>Type 'MD2' digest</dd> 
<dt><b><i>WGET_DIGTYPE_SHA256 </i></b></dt> 
<dd>Type 'SHA256' digest</dd> 
<dt><b><i>WGET_DIGTYPE_SHA384 </i></b></dt> 
<dd>Type 'SHA384' digest</dd> 
<dt><b><i>WGET_DIGTYPE_SHA512 </i></b></dt> 
<dd>Type 'SHA512' digest</dd> 
<dt><b><i>WGET_DIGTYPE_SHA224 </i></b></dt> 
<dd>Type 'SHA224' digest</dd> 
<dt><b><i>WGET_DIGTYPE_MAX </i></b></dt> 
<dd>Number of digest types</dd>
</dl> <h2>Function Documentation</h2> <h3>void wget_hash_printf_hex (<b>wget_digest_algorithm</b> algorithm, char * out, size_t outsize, const char * fmt, ...)</h3>
<p><b>Parameters</b></p>
<p><i>algorithm</i> The hash algorithm to use
<br/>
<i>out</i> Output string buffer
<br/>
<i>outsize</i> Size of output string buffer
<br/>
<i>fmt</i> Printf-like format specifier
<br/>
<i>...</i> List of arguments</p>
<p>Calculate the hash from the string generated via the printf-style fmt and the following arguments and place it as hexadecimal string into out.</p>

<p>The ideal length of out would be wget_hash_get_len(type) * 2 + 1.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
