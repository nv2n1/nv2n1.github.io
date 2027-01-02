---
title: "VistaIOPackData(3)"
name: "vistaiopackdata"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiopackdata/"
description: "VistaIOPackData, VistaIOUnpackData – pack or unpack a vector of values"
---

<p>VistaIOPackData, VistaIOUnpackData – pack or unpack a vector of values</p> <h2>SYNOPSIS</h2>
<pre><code>typedef enum { VistaIOLsbFirst, VistaIOMsbFirst } VistaIOPackOrder;
void VistaIOPackData (repn, nels, unpacked, order, plength, ppacked, palloced)
VistaIORepnKind repn;
size_t nels, *plength;
VistaIOPointer unpacked, *ppacked;
VistaIOPackOrder order;
VistaIOBoolean *palloced;
void VistaIOUnpackData (repn, nels, packed, order, plength, punpacked, palloced)
VistaIORepnKind repn;
size_t nels, *plength;
VistaIOPointer packed, *punpacked;
VistaIOPackOrder order;
VistaIOBoolean *palloced;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>repn</i></dt> 
<dd>Specifies the representation of the values to be packed or unpacked.</dd> 
<dt><i>nels</i></dt> 
<dd>Specifies the number of values to be packed or unpacked.</dd> 
<dt><i>unpacked</i></dt> 
<dd>Specifies the location of the values to be packed.</dd> 
<dt><i>packed</i></dt> 
<dd>Specifies the location of the values to be unpacked.</dd> 
<dt><i>order</i></dt> 
<dd>Specifies the order in which values smaller than a byte are packed into a single byte, or values larger than a byte are split among multiple bytes.</dd> 
<dt><i>plength</i></dt> 
<dd>Specifies and returns the length of the (un)packed data, in bytes. The length is rounded up to the next whole byte.</dd> 
<dt><i>ppacked</i></dt> 
<dd>Specifies or returns the location of the packed data.</dd> 
<dt><i>punpacked</i></dt> 
<dd>Specifies or returns the location of the unpacked data.</dd> 
<dt><i>palloced</i></dt> 
<dd>If <small><b>NULL</b></small>, specifies that a buffer is being supplied to contain the results of (un)packing. Otherwise, returns <small><b>TRUE</b></small> if memory was allocated by the routine to contain the results, and <small><b>FALSE</b></small> otherwise.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOPackData</b> packs a vector of values into a block of contiguous bytes. Typically, it is used when preparing to output a series of values to a Vista data file. <b>VistaIOUnpackData</b> performs the inverse, unpacking a vector of values from a block of contiguous bytes. It is used when decoding a series of values read from a Vista data file.</p>
<p>Unpacked values reside in memory in a form dependent upon machine architecture. Packed values, on the other hand, are represented in a machine-independent manner using the fewest bits possible. If the values are of type <b>VistaIOBit</b>, for example, they might occupy one byte each in unpacked form, but in packed form each occupies a single bit. The types of values that can be (un)packed, and their form when packed, is as follows:</p> <dl> 
<dt><b>VistaIOBit</b></dt> 
<dd>is packed as a single bit.</dd> 
<dt><b>VistaIOUByte</b></dt> 
<dd>is packed as an unsigned integer in a single 8-bit byte.</dd> 
<dt><b>VistaIOSByte</b></dt> 
<dd>is packed as a two's-complement integer in a single 8-bit byte.</dd> 
<dt><b>VistaIOShort</b></dt> 
<dd>is packed as a two's-complement integer in two 8-bit bytes.</dd> 
<dt><b>VistaIOLong</b></dt> 
<dd>is packed as a two's-complement integer in four 8-bit bytes.</dd> 
<dt><b>VistaIOFloat</b></dt> 
<dd>is packed as an IEEE-format floating-point number in four 8-bit bytes.</dd> 
<dt><b>VistaIODouble</b></dt> 
<dd>is packed as an IEEE-format floating-point number in eight 8-bit bytes.</dd> 
<dt><b>VistaIOBoolean</b></dt> 
<dd>is packed as a single bit.</dd>
</dl> <p>The values to be (un)packed must all have one of these types, as specified by the <i>repn</i> argument.</p>
<p>The <i>order</i> argument specifies the order with which bits are packed into a byte, or multi-byte, packed values are separated into bytes. If the packed values each require a single bit, <i>order</i> specifies whether successive values are to be packed into a byte from least-significant bit to most significant (<b>VistaIOLsbFirst</b>), or vice versa (<b>VistaIOMsbFirst</b>). If the packed values each require multiple bytes, <i>order</i> specifies whether those bytes are to be packed from least-significant byte to most significant (<b>VistaIOLsbFirst</b>), or vice versa (<b>VistaIOMsbFirst</b>). Data in Vista data files is packed with <i>order</i> = <b>VistaIOMsbFirst</b>.</p>
<p>For a call to <b>VistaIOPackData</b>, <i>nels</i> specifies the number of values to be packed and <i>unpacked</i> points to a vector containing them. You can specify where to place the packed values in either of two ways:</p> <ul> <li>You can supply your own buffer for the packed values by passing <small><b>NULL</b></small> in <i>palloced</i>, passing a pointer to the address of your buffer in <i>ppacked</i>, and passing a pointer to the length of your buffer in <i>plength</i>. On return, the actual length of the packed values will have been stored at *<i>plength</i>.</li> <li>You can let <b>VistaIOPackData</b> determine the location of the packed values by passing in <i>palloced</i> a pointer to a <b>VistaIOBoolean</b> variable. <b>VistaIOPackData</b> then returns, via <i>ppacked</i> and <i>plength</i>, the location and length of the packed data. Depending on the type of values to be packed, their arrangement in memory, and <i>order</i>, actual packing may or may not be needed. That is, the packed and unpacked forms of the value may actually be identical. In this case, the returned location and length refer to the unpacked data, and <i>palloced</i> returns <small><b>FALSE</b></small> to indicate that no separate buffer for the packed data was allocated. If, however, the packed form differs from the unpacked form, <b>VistaIOPackData</b> will allocate memory for the packed data. The location and length of this memory are returned instead, and <i>palloced</i> returns <small><b>TRUE</b></small> to indicate that this memory should be freed when the packed values are no longer needed.</li>
</ul> <p><b>VistaIOUnpackData</b> is called in an analogous manner. The <i>nels</i> argument specifies the number of values to be unpacked and <i>packed</i> points to a vector containing them. As for <b>VistaIOPackData</b>, you can specify where to place the unpacked values in either of two ways indicated by <i>palloced</i>.</p> <h2>RETURN VALUES</h2>
<p>Both routines return <small><b>TRUE</b></small> if successful, and <small><b>FALSE</b></small> otherwise. In addition, they may set *<i>plength</i>, *<i>ppacked</i>, *<i>punpacked</i>, and *<i>palloced</i> as described above.</p> <h2>EXAMPLES</h2>
<p>Here we pack a vector of bits, write the packed bits to a file, and free any storage used to represent the packed bits:</p>
 <pre><b>size_t nbits, length;</b>
<b>VistaIOBit *bits;</b>
<b>VistaIOPointer packed;</b>
<b>VistaIOBoolean alloced;</b>
<b>FILE *file;</b></pre>
<pre>...
<b>VistaIOPackData (VistaIOBitRepn, nbits, bits, VistaIOMsbFirst, &amp; length, &amp; packed, &amp; alloced);</b>
<b>fwrite ((char *) packed, 1, length, file);</b>
<b>if (alloced)</b></pre> <pre>VistaIOFree (packed);</pre>  <h2>NOTES</h2>
<p>Packing or unpacking can be done in place. For example, in a call to <b>VistaIOPackData</b>, <i>unpacked</i> and *<i>ppacked</i> can point to the same storage.</p> <h2>LIMITATIONS</h2>
<p>The present implementation cannot pack values of type <b>VistaIOUByte</b>, <b>VistaIOSByte</b>, <b>VistaIOShort</b>, <b>VistaIOLong</b>, <b>VistaIOFloat</b>, or <b>VistaIODouble</b> if their packed and unpacked sizes differ.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``Byte order not recognized.''</dt> 
<dd>The routines trie to automatically detect whether the present machine stores multi-byte values from most-to-least significant byte, or vice versa. If this message is issued it means that a port to a new machine architecture was unsuccessful, in which case some additional programming is needed to support the new architecture.</dd> 
<dt>``Insufficient space for (un)packed data.''</dt> 
<dd>A buffer was supplied for the results of (un)packing, but the buffer is too small.</dd> 
<dt>``(Un)packing <i>type</i> from <i>mbits</i> to <i>nbits</i> bits is not supported.''</dt> 
<dd>The present implementation cannot (un)pack values of type <b>VistaIOUByte</b>, <b>VistaIOSByte</b>, <b>VistaIOShort</b>, <b>VistaIOLong</b>, <b>VistaIOFloat</b>, or <b>VistaIODouble</b> if their packed and unpacked sizes differ. If asked to do so the routine will abort the program with this message.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
