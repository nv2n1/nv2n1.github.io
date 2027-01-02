---
title: "Data::CompactReadonly::V0::Format(3)"
name: "data-compactreadonly-v0-format"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-compactreadonly-v0-format/"
description: "Data::CompactReadonly::V0::Format – a description of CompactReadonly data format, version 0."
---

<p>Data::CompactReadonly::V0::Format – a description of CompactReadonly data format, version 0.</p> <h2>NOTATION</h2>
<p>Bytes with values that are printable ASCII will be shown as a single ASCII character. Otherwise bytes will be shown either in hexadecimal - 0xAB - or binary - &quot;0b01010101&quot;.</p>
<p>When appropriate bit-fields will be shown in binary &quot;0b100&quot;.</p>
<p>Bytes will be separated by spaces, bit-fields within a byte by hyphens - &quot;0b11-0000-00&quot;.</p> <h2>ENDIANNESS</h2>
<p>All internal structures are big-endian.</p> <h2>FILE HEADER</h2>
<p>The file header is five bytes long. The first four serve to identify the file type:</p>

<pre>    C R O D
</pre>
<p>The fifth is a bit-field that encodes in the most significant five bits the file format version number, and in the least significant three bits encodes the pointer length that is used in the file. Values from 0 to 7 correspond to pointer lengths from 1 to 8 bytes.</p>
<p>The five byte header is immediately followed by the root node.</p>
<p>Version number 31 (0b11111-XXX) is reserved for future use.</p> <h2>NODES</h2>
<p>Data is encoded in <b>nodes</b>, which can be of several types. The types fall into two categories:</p>
<dl> 
<dt>Scalar types</dt> 
<dd>Scalars encode a simple value. That can be a number or the NULL value. The five integer numeric types are also available as NegativeByte, NegativeMedium and so on.</dd>
</dl> <dl> 
<dt>Byte - 8 bit integer</dt> 
 
<dt>Short - 16 bit integer</dt> 
 
<dt>Medium - 24 bit integer</dt> 
 
<dt>Long - 32 bit integer</dt> 
 
<dt>Huge - 64 bit integer</dt> 
 
<dt>Float64 - 64 bit IEEE754 double-precision</dt> 
 
<dt>Null</dt> 
 
<dt>True</dt> 
 
<dt>False</dt> 

</dl> 
<dl> 
<dt>Collection types</dt> 
<dd>Collections encode multiple values.</dd>
</dl> <dl> 
<dt>Text</dt> 
<dd>Encodes a list of characters - that is, a string.</dd> 
<dt>Array</dt> 
<dd>Encodes a list of nodes, which can themselves be of any type.</dd> 
<dt>Dictionary</dt> 
<dd>Encodes a list of key-value pairs, the keys being strings or numbers and the values being nodes of any type. The keys <b>must</b> be stored in ASCIIbetical order. Note that while the use of numeric types is *permitted* for keys it is not recommended, as you may run into problems finding floating point keys because of the usual floating point imprecision issues.</dd>
</dl> 
<p>Each node is encoded as a <i>type header</i> occupying from 1 to 9 bytes, followed by data if necessary</p> <h3>NODE TYPE HEADERS</h3>
<p>The type header consists of a <i>type specifier</i> followed by up to 8 bytes telling us how much data is in the node. The type specifier is a bit field. The first two bits will tell us whether the node is a collection or not.</p>

<pre>    0b00 - Text node
    0b01 - Array node
    
    0b10 - Dictionary node
    0b11 - it's not a collection, it's a scalar node
</pre>
<p>The next four bits tell us, for scalar nodes, the type, or for collection nodes some of them tell us what type is used to encode the collection's length. Only Byte, Short, Medium, and Long are valid for lengths.</p>

<pre>    0b0000 - Byte (valid as a length)        0b0001 - NegativeByte
    0b0010 - Short (valid as a length)       0b0011 - NegativeShort
    0b0100 - Medium (valid as a length)      0b0101 - NegativeMedium
    0b0110 - Long (valid as a length)        0b0111 - NegativeLong
    0b1000 - Huge                            0b1001 - NegativeHuge
    0b1010 - Null
    0b1011 - Float64
    0b1100 - True
    0b1101 - False
</pre>
<p>Any unspecified bits or combinations of bits are reserved for future use. Unspecified bits should be set to zero if you want your data to be compatible with future versions.</p> <h3>NODE DATA</h3>
<p><i>NUMERIC NODES</i></p>
<p>The header is followed by the appropriate number of bytes of data.</p>
<p><i>NULL, TRUE and FALSE NODES</i></p>
<p>These are just a header.</p>
<p><i>TEXT NODES</i></p>
<p>The header is followed by the appropriate number of bytes to encode the text's length, followed by that many bytes of text. Note that text lengths are stored in <b>bytes</b> but text is actually encoded in UTF-8. So the 3 character string &quot;北京市&quot; is stored as the 9 bytes:</p>

<pre>    北: 0xE5 0x8C 0x97    京: 0xE4 0xBA 0xAC    市: 0xE5 0xB8 0x82
</pre>
<p>and the entire node would be the 11 bytes:</p>

<pre>    0b00-0000-00:  this is a Text node, with the length stored in a Byte
    0x09:          the length of the text
    0xE5 ... 0x82: nine bytes of text
</pre>
<p><i>ARRAY NODES</i></p>
<p>The header is followed by the appropriate number of bytes to encode the number of elements in the array, &quot;N&quot;. Zero obviously means an empty array. That is immediately followed by &quot;N&quot; pointers of the size specified in the database header. Each pointer is the location in the file of another node, which can be of any type.</p>
<p><i>DICTIIONARY NODES</i></p>
<p>The hader is followed by the appropriate number of bytes to encode the number of elements in thedictionary, &quot;N&quot;. Zero means an empty dictionary. That is immediately followed by &quot;N&quot; pairs of pointers of the size specifed in the database header. The first pointer in each pair must point to a Text or numeric node which will be used as a key for looking up values. The second pointer in each pair points to the value, which can be any type of node. The pointers to keys must list them in ASCIIbetical order. If they are out of order some elements may not be able to be found.</p>
