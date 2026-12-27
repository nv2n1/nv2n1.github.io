---
title: "ASN1_generate_nconf(3)"
name: "asn1_generate_nconf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_generate_nconf/"
description: "ASN1_generate_nconf, ASN1_generate_v3 – ASN1 string generation functions"
---

<p>ASN1_generate_nconf, ASN1_generate_v3 – ASN1 string generation functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 ASN1_TYPE *ASN1_generate_nconf(const char *str, CONF *nconf);
 ASN1_TYPE *ASN1_generate_v3(const char *str, X509V3_CTX *cnf);</code></pre><h2>DESCRIPTION</h2>
<p>These functions generate the ASN1 encoding of a string in an <b>ASN1_TYPE</b> structure.</p>
<p><i>str</i> contains the string to encode. <i>nconf</i> or <i>cnf</i> contains the optional configuration information where additional strings will be read from. <i>nconf</i> will typically come from a config file whereas <i>cnf</i> is obtained from an <b>X509V3_CTX</b> structure, which will typically be used by X509 v3 certificate extension functions. <i>cnf</i> or <i>nconf</i> can be set to NULL if no additional configuration will be used.</p> <h2>GENERATION STRING FORMAT</h2>
<p>The actual data encoded is determined by the string <i>str</i> and the configuration information. The general format of the string is:</p>
<dl> 
<dt>[<i>modifier</i>,]<i>type</i>[:<i>value</i>]</dt> 

</dl>
<p>That is zero or more comma separated modifiers followed by a type followed by an optional colon and a value. The formats of <i>type</i>, <i>value</i> and <i>modifier</i> are explained below.</p> <h3>Supported Types</h3>
<p>The supported types are listed below. Case is not significant in the type names. Unless otherwise specified only the <b>ASCII</b> format is permissible.</p>
<dl> 
<dt><b>BOOLEAN</b>, <b>BOOL</b></dt> 
<dd>This encodes a boolean type. The <i>value</i> string is mandatory and should be <b>TRUE</b> or <b>FALSE</b>. Additionally <b>TRUE</b>, <b>true</b>, <b>Y</b>, <b>y</b>, <b>YES</b>, <b>yes</b>, <b>FALSE</b>, <b>false</b>, <b>N</b>, <b>n</b>, <b>NO</b> and <b>no</b> are acceptable.</dd> 
<dt><b>NULL</b></dt> 
<dd>Encode the <b>NULL</b> type, the <i>value</i> string must not be present.</dd> 
<dt><b>INTEGER</b>, <b>INT</b></dt> 
<dd>Encodes an ASN1 <b>INTEGER</b> type. The <i>value</i> string represents the value of the integer, it can be prefaced by a minus sign and is normally interpreted as a decimal value unless the prefix <b>0x</b> is included.</dd> 
<dt><b>ENUMERATED</b>, <b>ENUM</b></dt> 
<dd>Encodes the ASN1 <b>ENUMERATED</b> type, it is otherwise identical to <b>INTEGER</b>.</dd> 
<dt><b>OBJECT</b>, <b>OID</b></dt> 
<dd>Encodes an ASN1 <b>OBJECT IDENTIFIER</b>, the <i>value</i> string can be a short name, a long name or numerical format.</dd> 
<dt><b>UTCTIME</b>, <b>UTC</b></dt> 
<dd>Encodes an ASN1 <b>UTCTime</b> structure, the value should be in the format <b>YYMMDDHHMMSSZ</b>.</dd> 
<dt><b>GENERALIZEDTIME</b>, <b>GENTIME</b></dt> 
<dd>Encodes an ASN1 <b>GeneralizedTime</b> structure, the value should be in the format <b>YYYYMMDDHHMMSSZ</b>.</dd> 
<dt><b>OCTETSTRING</b>, <b>OCT</b></dt> 
<dd>Encodes an ASN1 <b>OCTET STRING</b>. <i>value</i> represents the contents of this structure, the format strings <b>ASCII</b> and <b>HEX</b> can be used to specify the format of <i>value</i>.</dd> 
<dt><b>BITSTRING</b>, <b>BITSTR</b></dt> 
<dd>Encodes an ASN1 <b>BIT STRING</b>. <i>value</i> represents the contents of this structure, the format strings <b>ASCII</b>, <b>HEX</b> and <b>BITLIST</b> can be used to specify the format of <i>value</i>. <p>If the format is anything other than <b>BITLIST</b> the number of unused bits is set to zero.</p> </dd> 
<dt><b>UNIVERSALSTRING</b>, <b>UNIV</b>, <b>IA5</b>, <b>IA5STRING</b>, <b>UTF8</b>, <b>UTF8String</b>, <b>BMP</b>, <b>BMPSTRING</b>, <b>VISIBLESTRING</b>, <b>VISIBLE</b>, <b>PRINTABLESTRING</b>, <b>PRINTABLE</b>, <b>T61</b>, <b>T61STRING</b>, <b>TELETEXSTRING</b>, <b>GeneralString</b>, <b>NUMERICSTRING</b>, <b>NUMERIC</b></dt> 
<dd>These encode the corresponding string types. <i>value</i> represents the contents of this structure. The format can be <b>ASCII</b> or <b>UTF8</b>.</dd> 
<dt><b>SEQUENCE</b>, <b>SEQ</b>, <b>SET</b></dt> 
<dd>Formats the result as an ASN1 <b>SEQUENCE</b> or <b>SET</b> type. <i>value</i> should be a section name which will contain the contents. The field names in the section are ignored and the values are in the generated string format. If <i>value</i> is absent then an empty SEQUENCE will be encoded.</dd>
</dl> <h3>Modifiers</h3>
<p>Modifiers affect the following structure, they can be used to add EXPLICIT or IMPLICIT tagging, add wrappers or to change the string format of the final type and value. The supported formats are documented below.</p>
<dl> 
<dt><b>EXPLICIT</b>, <b>EXP</b></dt> 
<dd>Add an explicit tag to the following structure. This string should be followed by a colon and the tag value to use as a decimal value. <p>By following the number with <b>U</b>, <b>A</b>, <b>P</b> or <b>C</b> UNIVERSAL, APPLICATION, PRIVATE or CONTEXT SPECIFIC tagging can be used, the default is CONTEXT SPECIFIC.</p> </dd> 
<dt><b>IMPLICIT</b>, <b>IMP</b></dt> 
<dd>This is the same as <b>EXPLICIT</b> except IMPLICIT tagging is used instead.</dd> 
<dt><b>OCTWRAP</b>, <b>SEQWRAP</b>, <b>SETWRAP</b>, <b>BITWRAP</b></dt> 
<dd>The following structure is surrounded by an OCTET STRING, a SEQUENCE, a SET or a BIT STRING respectively. For a BIT STRING the number of unused bits is set to zero.</dd> 
<dt><b>FORMAT</b></dt> 
<dd>This specifies the format of the ultimate value. It should be followed by a colon and one of the strings <b>ASCII</b>, <b>UTF8</b>, <b>HEX</b> or <b>BITLIST</b>. <p>If no format specifier is included then <b>ASCII</b> is used. If <b>UTF8</b> is specified then the value string must be a valid <b>UTF8</b> string. For <b>HEX</b> the output must be a set of hex digits. <b>BITLIST</b> (which is only valid for a BIT STRING) is a comma separated list of the indices of the set bits, all other bits are zero.</p> </dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>ASN1_generate_nconf()</b> and <b>ASN1_generate_v3()</b> return the encoded data as an <b>ASN1_TYPE</b> structure or NULL if an error occurred.</p>
<p>The error codes that can be obtained by <b>ERR_get_error</b>(3).</p> <h2>EXAMPLES</h2>
<p>A simple IA5String:</p>

<pre> IA5STRING:Hello World
</pre>
<p>An IA5String explicitly tagged:</p>

<pre> EXPLICIT:0,IA5STRING:Hello World
</pre>
<p>An IA5String explicitly tagged using APPLICATION tagging:</p>

<pre> EXPLICIT:0A,IA5STRING:Hello World
</pre>
<p>A BITSTRING with bits 1 and 5 set and all others zero:</p>

<pre> FORMAT:BITLIST,BITSTRING:1,5
</pre>
<p>A more complex example using a config file to produce a SEQUENCE consisting of a BOOL an OID and a UTF8String:</p>

<pre> asn1 = SEQUENCE:seq_section
 [seq_section]
 field1 = BOOLEAN:TRUE
 field2 = OID:commonName
 field3 = UTF8:Third field
</pre>
<p>This example produces an RSAPrivateKey structure, this is the key contained in the file client.pem in all OpenSSL distributions (note: the field names such as 'coeff' are ignored and are present just for clarity):</p>

<pre> asn1=SEQUENCE:private_key
 [private_key]
 version=INTEGER:0
 n=INTEGER:0xBB6FE79432CC6EA2D8F970675A5A87BFBE1AFF0BE63E879F2AFFB93644\
 D4D2C6D000430DEC66ABF47829E74B8C5108623A1C0EE8BE217B3AD8D36D5EB4FCA1D9
 e=INTEGER:0x010001
 d=INTEGER:0x6F05EAD2F27FFAEC84BEC360C4B928FD5F3A9865D0FCAAD291E2A52F4A\
 F810DC6373278C006A0ABBA27DC8C63BF97F7E666E27C5284D7D3B1FFFE16B7A87B51D
 p=INTEGER:0xF3929B9435608F8A22C208D86795271D54EBDFB09DDEF539AB083DA912\
 D4BD57
 q=INTEGER:0xC50016F89DFF2561347ED1186A46E150E28BF2D0F539A1594BBD7FE467\
 46EC4F
 exp1=INTEGER:0x9E7D4326C924AFC1DEA40B45650134966D6F9DFA3A7F9D698CD4ABEA\
 9C0A39B9
 exp2=INTEGER:0xBA84003BB95355AFB7C50DF140C60513D0BA51D637272E355E397779\
 E7B2458F
 coeff=INTEGER:0x30B9E4F2AFA5AC679F920FC83F1F2DF1BAF1779CF989447FABC2F5\
 628657053A
</pre>
<p>This example is the corresponding public key in a SubjectPublicKeyInfo structure:</p>

<pre> # Start with a SEQUENCE
 asn1=SEQUENCE:pubkeyinfo
 # pubkeyinfo contains an algorithm identifier and the public key wrapped
 # in a BIT STRING
 [pubkeyinfo]
 algorithm=SEQUENCE:rsa_alg
 pubkey=BITWRAP,SEQUENCE:rsapubkey
 # algorithm ID for RSA is just an OID and a NULL
 [rsa_alg]
 algorithm=OID:rsaEncryption
 parameter=NULL
 # Actual public key: modulus and exponent
 [rsapubkey]
 n=INTEGER:0xBB6FE79432CC6EA2D8F970675A5A87BFBE1AFF0BE63E879F2AFFB93644\
 D4D2C6D000430DEC66ABF47829E74B8C5108623A1C0EE8BE217B3AD8D36D5EB4FCA1D9
 e=INTEGER:0x010001
</pre> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
