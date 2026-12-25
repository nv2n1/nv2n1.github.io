---

title: "asn1_read_value_type(3)"
name: "asn1_read_value_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_read_value_type/"
description: "asn1_read_value_type – API function"
---

<p>asn1_read_value_type – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_read_value_type(asn1_node_const root,
    const char * name, void * ivalue, int *
    len, unsigned int * etype);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node_const root</dt> 
<dd>pointer to a structure.</dd> 
<dt>const char * name</dt> 
<dd>the name of the element inside a structure that you want to read.</dd> 
<dt>void * ivalue</dt> 
<dd>vector that will contain the element's content, must be a pointer to memory cells already allocated (may be <b>NULL</b>).</dd> 
<dt>int * len</dt> 
<dd>number of bytes of *value: value[0]..value[len-1]. Initially holds the sizeof value.</dd> 
<dt>unsigned int * etype</dt> 
<dd>The type of the value read (ASN1_ETYPE)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the type and value of one element inside a structure. If an element is OPTIONAL and this returns <b>ASN1_ELEMENT_NOT_FOUND</b>, it means that this element wasn't present in the der encoding that created the structure. The first element of a SEQUENCE_OF or SET_OF is named &quot;?1&quot;. The second one &quot;?2&quot; and so on. If the <i>root</i> provided is a node to specific sequence element, then the keyword &quot;?CURRENT&quot; is also acceptable and indicates the current sequence element of this node.</p>
<p>Note that there can be valid values with length zero. In these case this function will succeed and <i>len</i> will be zero.</p> <h2>INTEGER</h2>
<p>VALUE will contain a two's complement form integer.</p>
<p>integer=-1 -&gt; value[0]=0xFF , len=1. integer=1 -&gt; value[0]=0x01 , len=1.</p> <h2>ENUMERATED</h2>
<p>As INTEGER (but only with not negative numbers).</p> <h2>BOOLEAN</h2>
<p>VALUE will be the null terminated string &quot;TRUE&quot; or &quot;FALSE&quot; and LEN=5 or LEN=6.</p>
<p>OBJECT IDENTIFIER: VALUE will be a null terminated string with each number separated by a dot (i.e. &quot;1.2.3.543.1&quot;).</p>
<p>LEN = strlen(VALUE)+1</p> <h2>UTCTIME</h2>
<p>VALUE will be a null terminated string in one of these formats: &quot;YYMMDDhhmmss+hh'mm'&quot; or &quot;YYMMDDhhmmss-hh'mm'&quot;. LEN=strlen(VALUE)+1.</p> <h2>GENERALIZEDTIME</h2>
<p>VALUE will be a null terminated string in the same format used to set the value.</p>
<p>OCTET STRING: VALUE will contain the octet string and LEN will be the number of octets.</p> <h2>GENERALSTRING</h2>
<p>VALUE will contain the generalstring and LEN will be the number of octets.</p>
<p>BIT STRING: VALUE will contain the bit string organized by bytes and LEN will be the number of bits.</p> <h2>CHOICE</h2>
<p>If NAME indicates a choice type, VALUE will specify the alternative selected.</p> <h2>ANY</h2>
<p>If NAME indicates an any type, VALUE will indicate the DER encoding of the structure actually used.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if value is returned, <b>ASN1_ELEMENT_NOT_FOUND</b> if <i>name</i> is not a valid element, <b>ASN1_VALUE_NOT_FOUND</b> if there isn't any value for the element selected, and <b>ASN1_MEM_ERROR</b> if The value vector isn't big enough to store the result, and in this case <i>len</i> will contain the number of bytes needed. On the occasion that the stored data are of zero-length this function may return <b>ASN1_SUCCESS</b> even if the provided <i>len</i> is zero.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
