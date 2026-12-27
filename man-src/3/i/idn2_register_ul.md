---
title: "idn2_register_ul(3)"
name: "idn2_register_ul"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idn2_register_ul/"
description: "idn2_register_ul – API function"
---

<p>idn2_register_ul – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;idn2.h&gt;
int idn2_register_ul(const char * ulabel, const char * alabel, char ** insertname, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * ulabel</dt> 
<dd>input zero-terminated locale encoded string, or NULL.</dd> 
<dt>const char * alabel</dt> 
<dd>input zero-terminated ACE encoded string (xn--), or NULL.</dd> 
<dt>char ** insertname</dt> 
<dd>newly allocated output variable with name to register in DNS.</dd> 
<dt>int flags</dt> 
<dd>optional <b>idn2_flags</b> to modify behaviour.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform IDNA2008 register string conversion on domain label <i>ulabel</i> and <i>alabel</i> , as described in section 4 of RFC 5891. Note that the input <i>ulabel</i> is assumed to be encoded in the locale's default coding system, and will be transcoded to UTF-8 and NFC normalized by this function.</p>
<p>It is recommended to supply both <i>ulabel</i> and <i>alabel</i> for better error checking, but supplying just one of them will work. Passing in only <i>alabel</i> is better than only <i>ulabel</i> . See RFC 5891 section 4 for more information.</p>
<p>After version 0.11: <i>insertname</i> may be NULL to test conversion of <i>src</i> without allocating memory.</p> <h2>RETURNS</h2>
<p>On successful conversion <b>IDN2_OK</b> is returned, when the given <i>ulabel</i> and <i>alabel</i> does not match each other <b>IDN2_UALABEL_MISMATCH</b> is returned, when either of the input labels are too long <b>IDN2_TOO_BIG_LABEL</b> is returned, when <i>alabel</i> does does not appear to be a proper A-label <b>IDN2_INVALID_ALABEL</b> is returned, when <i>ulabel</i> locale to UTF-8 conversion failed <b>IDN2_ICONV_FAIL</b> is returned, or another error code is returned.</p> <h2>REPORTING BUGS</h2>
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
