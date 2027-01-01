---
title: "m17nConv(3)"
name: "m17nconv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nconv/"
description: "m17nConv_-_Code_Conver – – Coding system objects and API for them."
---

<p>m17nConv_-_Code_Conver – - Coding system objects and API for them.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct MConverter Structure to be used in code conversion. struct MCodingInfoISO2022 Structure for a coding system of type MCODING_TYPE_ISO_2022. struct MCodingInfoUTF Structure for extra information about a coding system of type MCODING_TYPE_UTF.</p><h3>Enumerations</h3><p>enum MConversionResult { MCONVERSION_RESULT_SUCCESS, MCONVERSION_RESULT_INVALID_BYTE, MCONVERSION_RESULT_INVALID_CHAR, MCONVERSION_RESULT_INSUFFICIENT_SRC, MCONVERSION_RESULT_INSUFFICIENT_DST, MCONVERSION_RESULT_IO_ERROR } Codes that represent the result of code conversion. enum MCodingType { MCODING_TYPE_CHARSET, MCODING_TYPE_UTF, MCODING_TYPE_ISO_2022, MCODING_TYPE_MISC } Types of coding system. " enum MCodingFlagISO2022 { MCODING_ISO_RESET_AT_EOL = 0x1, MCODING_ISO_RESET_AT_CNTL = 0x2, MCODING_ISO_EIGHT_BIT = 0x4, MCODING_ISO_LONG_FORM = 0x8, MCODING_ISO_DESIGNATION_G0 = 0x10, MCODING_ISO_DESIGNATION_G1 = 0x20, MCODING_ISO_DESIGNATION_CTEXT = 0x40, MCODING_ISO_DESIGNATION_CTEXT_EXT = 0x80, MCODING_ISO_LOCKING_SHIFT = 0x100, MCODING_ISO_SINGLE_SHIFT = 0x200, MCODING_ISO_SINGLE_SHIFT_7 = 0x400, MCODING_ISO_EUC_TW_SHIFT = 0x800, MCODING_ISO_ISO6429 = 0x1000, MCODING_ISO_REVISION_NUMBER = 0x2000, MCODING_ISO_FULL_SUPPORT = 0x3000, MCODING_ISO_FLAG_MAX } Bit-masks to specify the detail of coding system whose type is MCODING_TYPE_ISO_2022. "</p><h3>Functions</h3><p>MSymbol mconv_define_coding (const char *name, MPlist *plist, int(*resetter)(MConverter *), int(*decoder)(const unsigned char *, int, MText *, MConverter *), int(*encoder)(MText *, int, int, unsigned char *, int, MConverter *), void *extra_info) MSymbol mconv_resolve_coding (MSymbol symbol) Resolve coding system name. int mconv_list_codings (MSymbol **symbols) List symbols representing coding systems. MConverter * mconv_buffer_converter (MSymbol name, const unsigned char *buf, int n) Create a code converter bound to a buffer. MConverter * mconv_stream_converter (MSymbol name, FILE *fp) Create a code converter bound to a stream. int mconv_reset_converter (MConverter *converter) Reset a code converter. void mconv_free_converter (MConverter *converter) Free a code converter. MConverter * mconv_rebind_buffer (MConverter *converter, const unsigned char *buf, int n) Bind a buffer to a code converter. MConverter * mconv_rebind_stream (MConverter *converter, FILE *fp) Bind a stream to a code converter. MText * mconv_decode (MConverter *converter, MText *mt) Decode a byte sequence into an M-text. MText * mconv_decode_buffer (MSymbol name, const unsigned char *buf, int n) Decode a buffer area based on a coding system. MText * mconv_decode_stream (MSymbol name, FILE *fp) Decode a stream input based on a coding system. int mconv_encode (MConverter *converter, MText *mt) Encode an M-text into a byte sequence. int mconv_encode_range (MConverter *converter, MText *mt, int from, int to) Encode a part of an M-text. int mconv_encode_buffer (MSymbol name, MText *mt, unsigned char *buf, int n) Encode an M-text into a buffer area. int mconv_encode_stream (MSymbol name, MText *mt, FILE *fp) Encode an M-text to write to a stream. int mconv_getc (MConverter *converter) Read a character via a code converter. int mconv_ungetc (MConverter *converter, int c) Push a character back to a code converter. int mconv_putc (MConverter *converter, int c) Write a character via a code converter. MText * mconv_gets (MConverter *converter, MText *mt) Read a line using a code converter.</p><h3>Variables: Symbols representing coding systems</h3><p>MSymbol Mcoding_us_ascii Symbol for the coding system US-ASCII. MSymbol Mcoding_iso_8859_1 Symbol for the coding system ISO-8859-1. MSymbol Mcoding_utf_8 Symbol for the coding system UTF-8. MSymbol Mcoding_utf_8_full Symbol for the coding system UTF-8-FULL. MSymbol Mcoding_utf_16 Symbol for the coding system UTF-16. MSymbol Mcoding_utf_16be Symbol for the coding system UTF-16BE. MSymbol Mcoding_utf_16le Symbol for the coding system UTF-16LE. MSymbol Mcoding_utf_32 Symbol for the coding system UTF-32. MSymbol Mcoding_utf_32be Symbol for the coding system UTF-32BE. MSymbol Mcoding_utf_32le Symbol for the coding system UTF-32LE. MSymbol Mcoding_sjis Symbol for the coding system SJIS.</p><h3>Variables: Parameter keys for mconv_define_coding(). &lt;br&gt;</h3><p>MSymbol Mtype MSymbol Mcharsets MSymbol Mflags MSymbol Mdesignation MSymbol Minvocation MSymbol Mcode_unit MSymbol Mbom MSymbol Mlittle_endian</p><h3>Variables: Symbols representing coding system types. &lt;br&gt;</h3><p>MSymbol Mutf MSymbol Miso_2022</p><h3>Variables: Symbols appearing in the value of Mflags parameter. &lt;br&gt;</h3><p>Symbols that can be a value of the Mflags parameter of a coding system used in an argument to the mconv_define_coding() function (which see).</p><p>MSymbol Mreset_at_eol MSymbol Mreset_at_cntl MSymbol Meight_bit MSymbol Mlong_form MSymbol Mdesignation_g0 MSymbol Mdesignation_g1 MSymbol Mdesignation_ctext MSymbol Mdesignation_ctext_ext MSymbol Mlocking_shift MSymbol Msingle_shift MSymbol Msingle_shift_7 MSymbol Meuc_tw_shift MSymbol Miso_6429 MSymbol Mrevision_number MSymbol Mfull_support</p><h3>Variables: Others</h3><p>Remaining variables.</p><p>MSymbol Mmaybe Symbol whose name is 'maybe'. MSymbol Mcoding The symbol Mcoding.</p><h2>Detailed Description</h2>
<p>Coding system objects and API for them.</p>
<p>The m17n library represents a character encoding scheme (CES) of coded character sets (CCS) as an object called <i>coding</i> <i>system</i>. Application programs can add original coding systems.</p>
<p>To <i>encode</i> means converting code-points to character codes and to <i>decode</i> means converting character codes back to code-points.</p>
<p>Application programs can decode a byte sequence with a specified coding system into an M-text, and inversely, can encode an M-text into a byte sequence. <br/>
</p>

 <h2>Data Structure Documentation</h2> <h3>MConverter</h3>
<p>Structure to be used in code conversion.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int MConverter::lenient</b> Set the value to nonzero if the conversion should be lenient. By default, the conversion is strict (i.e. not lenient).</p>
<p>If the conversion is strict, the converter stops at the first invalid byte (on decoding) or at the first character not supported by the coding system (on encoding). If this happens, MConverter-&gt;result<b> is set to MCONVERSION_RESULT_INVALID_BYTE</b> or MCONVERSION_RESULT_INVALID_CHAR<b> accordingly.</b></p>
<p>If the conversion is lenient, on decoding, an invalid byte is kept per se, and on encoding, an invalid character is replaced with '&lt;U+XXXX&gt;' (if the character is a Unicode character) or with '&lt;M+XXXXXX&gt;' (otherwise).</p>

<p><b>int MConverter::last_block</b> Set the value to nonzero before decoding or encoding the last block of the byte sequence or the character sequence respectively. The value influences the conversion as below.</p>
<p>On decoding, in the case that the last few bytes are too short to form a valid byte sequence:</p>
<p>If the value is nonzero, the conversion terminates by error (MCONVERSION_RESULT_INVALID_BYTE) at the first byte of the sequence.</p>
<p>If the value is zero, the conversion terminates successfully. Those bytes are stored in the converter as carryover and are prepended to the byte sequence of the further conversion.</p>
<p>On encoding, in the case that the coding system is context dependent:</p>
<p>If the value is nonzero, the conversion may produce a byte sequence at the end to reset the context to the initial state even if the source characters are zero.</p>
<p>If the value is zero, the conversion never produce such a byte sequence at the end.</p>

<p><b>unsigned MConverter::at_most</b> If the value is nonzero, it specifies at most how many characters to convert.</p>

<p><b>int MConverter::nchars</b> The following three members are to report the result of the conversion. <br/>
</p>
<p>Number of characters most recently decoded or encoded.</p>

<p><b>int MConverter::nbytes</b> Number of bytes recently decoded or encoded.</p>

<p><b>enum </b><b>MConversionResult</b><b> MConverter::result</b><b></b> <b>Result code of the conversion.</b></p>

<p><b>void* MConverter::ptr</b></p>

<p><b>double MConverter::dbl</b></p>

<p><b>char MConverter::c[256]</b></p>

<p><b>union { ... } MConverter::status</b> Various information about the status of code conversion. The contents depend on the type of coding system. It is assured that status<b> is aligned so that any type of casting is safe and at least 256 bytes of memory space can be used.</b></p>

<p><b>void* MConverter::internal_info</b> This member is for internally use only. An application program should never touch it.</p>

 <h3>MCodingInfoISO2022</h3>
<p>Structure for a coding system of type <b>MCODING_TYPE_ISO_2022</b>.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int MCodingInfoISO2022::initial_invocation[2]</b> Table of numbers of an ISO2022 code extension element invoked to each graphic plane (Graphic Left and Graphic Right). -1 means no code extension element is invoked to that plane.</p>

<p><b>char MCodingInfoISO2022::designations[32]</b> Table of code extension elements. The Nth element corresponds to the Nth charset in <b>charset_names</b>, which is an argument given to the <b>mconv_define_coding()</b> function.</p>
<p>If an element value is 0..3, it specifies a graphic register number to designate the corresponds charset. In addition, the charset is initially designated to that graphic register.</p>
<p>If the value is -4..-1, it specifies a graphic register number 0..3 respectively to designate the corresponds charset. Initially, the charset is not designated to any graphic register.</p>

<p><b>unsigned MCodingInfoISO2022::flags</b> Bitwise OR of enum<b> MCodingFlagISO2022</b> .</p>

 <h3>MCodingInfoUTF</h3>
<p>Structure for extra information about a coding system of type <b>MCODING_TYPE_UTF</b>.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int MCodingInfoUTF::code_unit_bits</b> Specify bits of a code unit. The value must be 8, 16, or 32.</p>

<p><b>int MCodingInfoUTF::bom</b> Specify how to handle the heading BOM (byte order mark). The value must be 0, 1, or 2. The meanings are as follows:</p>
<p>0: On decoding, check the first two byte. If they are BOM, decide endian by them. If not, decide endian by the member endian<b>. On encoding, produce byte sequence according to endian</b> with heading BOM.</p>
<p>1: On decoding, do not handle the first two bytes as BOM, and decide endian by endian<b>. On encoding, produce byte sequence according to endian</b> without BOM.</p>
<p>2: On decoding, handle the first two bytes as BOM and decide ending by them. On encoding, produce byte sequence according to endian<b> with heading BOM.</b></p>
<p>If &lt;code_unit_bits&gt; is 8, the value has no meaning.</p>

<p><b>int MCodingInfoUTF::endian</b> Specify the endian type. The value must be 0 or 1. 0 means little endian, and 1 means big endian.</p>
<p>If &lt;code_unit_bits&gt; is 8, the value has no meaning.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>MConversionResult</b></h3>
<p>Codes that represent the result of code conversion. One of these values is set in MConverter-&gt;result<b>.</b></p>

<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>MCONVERSION_RESULT_SUCCESS </i><b></b><i></i></dt> 
<dd>Code conversion is successful.</dd> 
<dt><b></b><i>MCONVERSION_RESULT_INVALID_BYTE </i><b></b><i></i></dt> 
<dd>On decoding, the source contains an invalid byte.</dd> 
<dt><b></b><i>MCONVERSION_RESULT_INVALID_CHAR </i><b></b><i></i></dt> 
<dd>On encoding, the source contains a character that cannot be encoded by the specified coding system.  </dd> 
<dt><b></b><i>MCONVERSION_RESULT_INSUFFICIENT_SRC </i><b></b><i></i></dt> 
<dd>On decoding, the source ends with an incomplete byte sequence.</dd> 
<dt><b></b><i>MCONVERSION_RESULT_INSUFFICIENT_DST </i><b></b><i></i></dt> 
<dd>On encoding, the destination is too short to store the result.</dd> 
<dt><b></b><i>MCONVERSION_RESULT_IO_ERROR </i><b></b><i></i></dt> 
<dd>An I/O error occurred in the conversion.</dd>
</dl> <h3>enum <b>MCodingType</b></h3>
<p>Types of coding system.</p>

<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>MCODING_TYPE_CHARSET </i><b></b><i></i></dt> 
<dd>A coding system of this type supports charsets directly. The dimension of each charset defines the length of bytes to represent a single character of the charset, and a byte sequence directly represents the code-point of a character. The m17n library provides the default decoding and encoding routines of this type.  </dd> 
<dt><b></b><i>MCODING_TYPE_UTF </i><b></b><i></i></dt> 
<dd>A coding system of this type supports byte sequences of a UTF (UTF-8, UTF-16, UTF-32) like structure. The m17n library provides the default decoding and encoding routines of this type.  </dd> 
<dt><b></b><i>MCODING_TYPE_ISO_2022 </i><b></b><i></i></dt> 
<dd>A coding system of this type supports byte sequences of an ISO-2022 like structure. The details of each structure are specified by <b>MCodingInfoISO2022</b> . The m17n library provides decoding and encoding routines of this type.  </dd> 
<dt><b></b><i>MCODING_TYPE_MISC </i><b></b><i></i></dt> 
<dd>A coding system of this type is for byte sequences of miscellaneous structures. The m17n library does not provide decoding and encoding routines of this type. They must be provided by the application program.  </dd>
</dl> <h3>enum <b>MCodingFlagISO2022</b></h3>
<p>Bit-masks to specify the detail of coding system whose type is MCODING_TYPE_ISO_2022.</p>

<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>MCODING_ISO_RESET_AT_EOL </i><b></b><i></i></dt> 
<dd>On encoding, reset the invocation and designation status to initial at end of line.  </dd> 
<dt><b></b><i>MCODING_ISO_RESET_AT_CNTL </i><b></b><i></i></dt> 
<dd>On encoding, reset the invocation and designation status to initial before any control codes.  </dd> 
<dt><b></b><i>MCODING_ISO_EIGHT_BIT </i><b></b><i></i></dt> 
<dd>Use the right graphic plane.  </dd> 
<dt><b></b><i>MCODING_ISO_LONG_FORM </i><b></b><i></i></dt> 
<dd>Use the non-standard 4 bytes format for designation sequence for charsets JISX0208-1978, GB2312, and JISX0208-1983.  </dd> 
<dt><b></b><i>MCODING_ISO_DESIGNATION_G0 </i><b></b><i></i></dt> 
<dd>On encoding, unless explicitly specified, designate charsets to G0.  </dd> 
<dt><b></b><i>MCODING_ISO_DESIGNATION_G1 </i><b></b><i></i></dt> 
<dd>On encoding, unless explicitly specified, designate charsets except for ASCII to G1.  </dd> 
<dt><b></b><i>MCODING_ISO_DESIGNATION_CTEXT </i><b></b><i></i></dt> 
<dd>On encoding, unless explicitly specified, designate 94-chars charsets to G0, 96-chars charsets to G1.  </dd> 
<dt><b></b><i>MCODING_ISO_DESIGNATION_CTEXT_EXT </i><b></b><i></i></dt> 
<dd>On encoding, encode such charsets not conforming to ISO-2022 by ESC % / ..., and encode non-supported Unicode characters by ESC % G ... ESC % @ . On decoding, handle those escape sequences.  </dd> 
<dt><b></b><i>MCODING_ISO_LOCKING_SHIFT </i><b></b><i></i></dt> 
<dd>Use locking shift.  </dd> 
<dt><b></b><i>MCODING_ISO_SINGLE_SHIFT </i><b></b><i></i></dt> 
<dd>Use single shift (SS2 (0x8E or ESC N), SS3 (0x8F or ESC O)).  </dd> 
<dt><b></b><i>MCODING_ISO_SINGLE_SHIFT_7 </i><b></b><i></i></dt> 
<dd>Use 7-bit single shift 2 (SS2 (0x19)).  </dd> 
<dt><b></b><i>MCODING_ISO_EUC_TW_SHIFT </i><b></b><i></i></dt> 
<dd>Use EUC-TW like special shifting.  </dd> 
<dt><b></b><i>MCODING_ISO_ISO6429 </i><b></b><i></i></dt> 
<dd>Use ISO-6429 escape sequences to indicate direction. Not yet implemented.  </dd> 
<dt><b></b><i>MCODING_ISO_REVISION_NUMBER </i><b></b><i></i></dt> 
<dd>On encoding, if a charset has revision number, produce escape sequences to specify the number.  </dd> 
<dt><b></b><i>MCODING_ISO_FULL_SUPPORT </i><b></b><i></i></dt> 
<dd>Support all ISO-2022 charsets.  </dd> 
<dt><b></b><i>MCODING_ISO_FLAG_MAX </i><b></b><i></i></dt> 

</dl> <h2>Variable Documentation</h2> <h3>MSymbol Mcoding_us_ascii</h3>
<p>Symbol for the coding system US-ASCII. The symbol <b>Mcoding_us_ascii</b> has name 'us-ascii'<b> and represents a coding system for the CES US-ASCII.</b></p>
 <h3>MSymbol Mcoding_iso_8859_1</h3>
<p>Symbol for the coding system ISO-8859-1. The symbol <b>Mcoding_iso_8859_1</b> has name 'iso-8859-1'<b> and represents a coding system for the CES ISO-8859-1.</b></p>
 <h3>MSymbol Mcoding_utf_8</h3>
<p>Symbol for the coding system UTF-8. The symbol <b>Mcoding_utf_8</b> has name 'utf-8'<b> and represents a coding system for the CES UTF-8.</b></p>
 <h3>MSymbol Mcoding_utf_8_full</h3>
<p>Symbol for the coding system UTF-8-FULL. The symbol <b>Mcoding_utf_8_full</b> has name 'utf-8-full'<b> and represents a coding system that is a extension of UTF-8. This coding system uses the same encoding algorithm as UTF-8 but is not limited to the Unicode characters. It can encode all characters supported by the m17n library.</b></p>
 <h3>MSymbol Mcoding_utf_16</h3>
<p>Symbol for the coding system UTF-16. The symbol <b>Mcoding_utf_16</b> has name 'utf-16'<b> and represents a coding system for the CES UTF-16 (RFC 2279).</b></p>
 <h3>MSymbol Mcoding_utf_16be</h3>
<p>Symbol for the coding system UTF-16BE. The symbol <b>Mcoding_utf_16be</b> has name 'utf-16be'<b> and represents a coding system for the CES UTF-16BE (RFC 2279).</b></p>
 <h3>MSymbol Mcoding_utf_16le</h3>
<p>Symbol for the coding system UTF-16LE. The symbol <b>Mcoding_utf_16le</b> has name 'utf-16le'<b> and represents a coding system for the CES UTF-16LE (RFC 2279).</b></p>
 <h3>MSymbol Mcoding_utf_32</h3>
<p>Symbol for the coding system UTF-32. The symbol <b>Mcoding_utf_32</b> has name 'utf-32'<b> and represents a coding system for the CES UTF-32 (RFC 2279).</b></p>
 <h3>MSymbol Mcoding_utf_32be</h3>
<p>Symbol for the coding system UTF-32BE. The symbol <b>Mcoding_utf_32be</b> has name 'utf-32be'<b> and represents a coding system for the CES UTF-32BE (RFC 2279).</b></p>
 <h3>MSymbol Mcoding_utf_32le</h3>
<p>Symbol for the coding system UTF-32LE. The symbol <b>Mcoding_utf_32le</b> has name 'utf-32le'<b> and represents a coding system for the CES UTF-32LE (RFC 2279).</b></p>
 <h3>MSymbol Mcoding_sjis</h3>
<p>Symbol for the coding system SJIS. The symbol <b>Mcoding_sjis</b> has name 'sjis'<b> and represents a coding system for the CES Shift-JIS.</b></p>
 <h3>MSymbol Mtype</h3>
<p>Parameter key for <b>mconv_define_coding()</b> (which see).</p>
 <h3>MSymbol Mcharsets</h3> <h3>MSymbol Mflags</h3> <h3>MSymbol Mdesignation</h3> <h3>MSymbol Minvocation</h3> <h3>MSymbol Mcode_unit</h3> <h3>MSymbol Mbom</h3> <h3>MSymbol Mlittle_endian</h3> <h3>MSymbol Mutf</h3>
<p>Symbol that can be a value of the <b>Mtype</b> parameter of a coding system used in an argument to the <b>mconv_define_coding()</b> function (which see).</p>
 <h3>MSymbol Miso_2022</h3> <h3>MSymbol Mreset_at_eol</h3> <h3>MSymbol Mreset_at_cntl</h3> <h3>MSymbol Meight_bit</h3> <h3>MSymbol Mlong_form</h3> <h3>MSymbol Mdesignation_g0</h3> <h3>MSymbol Mdesignation_g1</h3> <h3>MSymbol Mdesignation_ctext</h3> <h3>MSymbol Mdesignation_ctext_ext</h3> <h3>MSymbol Mlocking_shift</h3> <h3>MSymbol Msingle_shift</h3> <h3>MSymbol Msingle_shift_7</h3> <h3>MSymbol Meuc_tw_shift</h3> <h3>MSymbol Miso_6429</h3> <h3>MSymbol Mrevision_number</h3> <h3>MSymbol Mfull_support</h3> <h3>MSymbol Mmaybe</h3>
<p>Symbol whose name is 'maybe'. The variable <b>Mmaybe</b> is a symbol of name 'maybe'<b>. It is used a value of </b><b>Mbom</b><b> parameter of the function </b><b>mconv_define_coding()</b><b> (which see).</b></p>
 <h3>MSymbol Mcoding</h3>
<p>The symbol Mcoding<b>. Any decoded M-text has a text property whose key is the predefined symbol Mcoding</b>. The name of Mcoding<b> is 'coding'</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
