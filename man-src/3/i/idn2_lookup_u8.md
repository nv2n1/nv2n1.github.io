---
title: "idn2_lookup_u8(3)"
name: "idn2_lookup_u8"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idn2_lookup_u8/"
description: "idn2_lookup_u8 – API function"
---

<p>idn2_lookup_u8 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idn2.h&gt;
int idn2_lookup_u8(const uint8_t * src, uint8_t ** lookupname, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const uint8_t * src</dt> 
<dd>input zero-terminated UTF-8 string in Unicode NFC normalized form.</dd> 
<dt>uint8_t ** lookupname</dt> 
<dd>newly allocated output variable with name to lookup in DNS.</dd> 
<dt>int flags</dt> 
<dd>optional <b>idn2_flags</b> to modify behaviour.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform IDNA2008 lookup string conversion on domain name <i>src</i> , as described in section 5 of RFC 5891. Note that the input string must be encoded in UTF-8 and be in Unicode NFC form.</p>
<p>Pass <b>IDN2_NFC_INPUT</b> in <i>flags</i> to convert input to NFC form before further processing. <b>IDN2_TRANSITIONAL</b> and <b>IDN2_NONTRANSITIONAL</b> do already imply <b>IDN2_NFC_INPUT</b>.</p>
<p>Pass <b>IDN2_ALABEL_ROUNDTRIP</b> in <i>flags</i> to convert any input A-labels to U-labels and perform additional testing. This is default since version 2.2. To switch this behavior off, pass IDN2_NO_ALABEL_ROUNDTRIP</p>
<p>Pass <b>IDN2_TRANSITIONAL</b> to enable Unicode TR46 transitional processing, and <b>IDN2_NONTRANSITIONAL</b> to enable Unicode TR46 non-transitional processing.</p>
<p>Multiple flags may be specified by binary or:ing them together.</p>
<p>After version 2.0.3: <b>IDN2_USE_STD3_ASCII_RULES</b> disabled by default. Previously we were eliminating non-STD3 characters from domain strings such as _443._tcp.example.com, or IPs 1.2.3.4/24 provided to libidn2 functions. That was an unexpected regression for applications switching from libidn and thus it is no longer applied by default. Use <b>IDN2_USE_STD3_ASCII_RULES</b> to enable that behavior again.</p>
<p>After version 0.11: <i>lookupname</i> may be NULL to test lookup of <i>src</i> without allocating memory.</p> <h2>RETURNS</h2>
<p>On successful conversion <b>IDN2_OK</b> is returned, if the output domain or any label would have been too long <b>IDN2_TOO_BIG_DOMAIN</b> or <b>IDN2_TOO_BIG_LABEL</b> is returned, or another error code is returned.</p> <h2>SINCE</h2>
<p>0.1</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;help-libidn@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> Libidn2 home page: https://www.gnu.org/software/libidn2/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2025 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libidn2</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libidn2</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libidn2</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/libidn2/manual/</b></dd>
</dl>
