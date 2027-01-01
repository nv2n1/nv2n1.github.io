---
title: "asn(3)"
name: "asn"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn/"
description: "asn – ASN.1 BER encoder/decoder"
---

<p>asn – ASN.1 BER encoder/decoder</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require asn ?0.8.5?</p><p>::asn::asnSequence evalue...</p><p>::asn::asnSequenceFromList elist</p><p>::asn::asnSet evalue...</p><p>::asn::asnSetFromList elist</p><p>::asn::asnApplicationConstr appNumber evalue...</p><p>::asn::asnApplication appNumber data</p><p>::asn::asnChoice appNumber evalue...</p><p>::asn::asnChoiceConstr appNumber evalue...</p><p>::asn::asnInteger number</p><p>::asn::asnEnumeration number</p><p>::asn::asnBoolean bool</p><p>::asn::asnContext context data</p><p>::asn::asnContextConstr context evalue...</p><p>::asn::asnObjectIdentifier idlist</p><p>::asn::asnUTCTime utcstring</p><p>::asn::asnNull</p><p>::asn::asnBitString string</p><p>::asn::asnOctetString string</p><p>::asn::asnNumericString string</p><p>::asn::asnPrintableString string</p><p>::asn::asnIA5String string</p><p>::asn::asnBMPString string</p><p>::asn::asnUTF8String string</p><p>::asn::asnString string</p><p>::asn::defaultStringType ?type?</p><p>::asn::asnPeekByte data_var byte_var</p><p>::asn::asnGetLength data_var length_var</p><p>::asn::asnGetResponse chan data_var</p><p>::asn::asnGetInteger data_var int_var</p><p>::asn::asnGetEnumeration data_var enum_var</p><p>::asn::asnGetOctetString data_var string_var</p><p>::asn::asnGetString data_var string_var ?type_var?</p><p>::asn::asnGetNumericString data_var string_var</p><p>::asn::asnGetPrintableString data_var string_var</p><p>::asn::asnGetIA5String data_var string_var</p><p>::asn::asnGetBMPString data_var string_var</p><p>::asn::asnGetUTF8String data_var string_var</p><p>::asn::asnGetUTCTime data_var utc_var</p><p>::asn::asnGetBitString data_var bits_var</p><p>::asn::asnGetObjectIdentifier data_var oid_var</p><p>::asn::asnGetBoolean data_var bool_var</p><p>::asn::asnGetNull data_var</p><p>::asn::asnGetSequence data_var sequence_var</p><p>::asn::asnGetSet data_var set_var</p><p>::asn::asnGetApplication data_var appNumber_var ?content_var? ?encodingType_var?</p><p>::asn::asnGetContext data_var contextNumber_var ?content_var? ?encodingType_var?</p><p>::asn::asnPeekTag data_var tag_var tagtype_var constr_var</p><p>::asn::asnTag tagnumber ?class? ?tagstyle?</p><p>::asn::asnRetag data_var newTag</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>asn</b> package provides <i>partial</i> de- and encoder commands for BER encoded ASN.1 data. It can also be used for decoding DER, which is a restricted subset of BER.</p>
<p>ASN.1 is a standard <i>Abstract Syntax Notation</i>, and BER are its <i>Basic Encoding Rules</i>.</p>
<p>See <i>http://asn1.elibel.tm.fr/en/standards/index.htm</i> for more information about the standard.</p>
<p>Also see <i>http://luca.ntop.org/Teaching/Appunti/asn1.html</i> for <i>A Layman's Guide to a Subset of ASN.1, BER, and DER</i>, an RSA Laboratories Technical Note by Burton S. Kaliski Jr. (Revised November 1, 1993). A text version of this note is part of the module sources and should be read by any implementor.</p> <h2>PUBLIC API</h2> <h3>ENCODER</h3>
<dl> 
<dt><b>::asn::asnSequence</b> <i>evalue</i>...</dt> 
<dd>Takes zero or more encoded values, packs them into an ASN sequence and returns its encoded binary form.</dd> 
<dt><b>::asn::asnSequenceFromList</b> <i>elist</i></dt> 
<dd>Takes a list of encoded values, packs them into an ASN sequence and returns its encoded binary form.</dd> 
<dt><b>::asn::asnSet</b> <i>evalue</i>...</dt> 
<dd>Takes zero or more encoded values, packs them into an ASN set and returns its encoded binary form.</dd> 
<dt><b>::asn::asnSetFromList</b> <i>elist</i></dt> 
<dd>Takes a list of encoded values, packs them into an ASN set and returns its encoded binary form.</dd> 
<dt><b>::asn::asnApplicationConstr</b> <i>appNumber</i> <i>evalue</i>...</dt> 
<dd>Takes zero or more encoded values, packs them into an ASN application construct and returns its encoded binary form.</dd> 
<dt><b>::asn::asnApplication</b> <i>appNumber</i> <i>data</i></dt> 
<dd>Takes a single encoded value <i>data</i>, packs it into an ASN application construct and returns its encoded binary form.</dd> 
<dt><b>::asn::asnChoice</b> <i>appNumber</i> <i>evalue</i>...</dt> 
<dd>Takes zero or more encoded values, packs them into an ASN choice construct and returns its encoded binary form.</dd> 
<dt><b>::asn::asnChoiceConstr</b> <i>appNumber</i> <i>evalue</i>...</dt> 
<dd>Takes zero or more encoded values, packs them into an ASN choice construct and returns its encoded binary form.</dd> 
<dt><b>::asn::asnInteger</b> <i>number</i></dt> 
<dd>Returns the encoded form of the specified integer <i>number</i>.</dd> 
<dt><b>::asn::asnEnumeration</b> <i>number</i></dt> 
<dd>Returns the encoded form of the specified enumeration id <i>number</i>.</dd> 
<dt><b>::asn::asnBoolean</b> <i>bool</i></dt> 
<dd>Returns the encoded form of the specified boolean value <i>bool</i>.</dd> 
<dt><b>::asn::asnContext</b> <i>context</i> <i>data</i></dt> 
<dd>Takes an encoded value and packs it into a constructed value with application tag, the <i>context</i> number.</dd> 
<dt><b>::asn::asnContextConstr</b> <i>context</i> <i>evalue</i>...</dt> 
<dd>Takes zero or more encoded values and packs them into a constructed value with application tag, the <i>context</i> number.</dd> 
<dt><b>::asn::asnObjectIdentifier</b> <i>idlist</i></dt> 
<dd>Takes a list of at least 2 integers describing an object identifier (OID) value, and returns the encoded value.</dd> 
<dt><b>::asn::asnUTCTime</b> <i>utcstring</i></dt> 
<dd>Returns the encoded form of the specified UTC time string.</dd> 
<dt><b>::asn::asnNull</b></dt> 
<dd>Returns the NULL encoding.</dd> 
<dt><b>::asn::asnBitString</b> <i>string</i></dt> 
<dd>Returns the encoded form of the specified <i>string</i>.</dd> 
<dt><b>::asn::asnOctetString</b> <i>string</i></dt> 
<dd>Returns the encoded form of the specified <i>string</i>.</dd> 
<dt><b>::asn::asnNumericString</b> <i>string</i></dt> 
<dd>Returns the <i>string</i> encoded as ASN.1 NumericString. Raises an error if the <i>string</i> contains characters other than decimal numbers and space.</dd> 
<dt><b>::asn::asnPrintableString</b> <i>string</i></dt> 
<dd>Returns the <i>string</i> encoding as ASN.1 PrintableString. Raises an error if the <i>string</i> contains characters which are not allowed by the Printable String datatype. The allowed characters are A-Z, a-z, 0-9, space, apostrophe, colon, parentheses, plus, minus, comma, period, forward slash, question mark, and the equals sign.</dd> 
<dt><b>::asn::asnIA5String</b> <i>string</i></dt> 
<dd>Returns the <i>string</i> encoded as ASN.1 IA5String. Raises an error if the <i>string</i> contains any characters outside of the US-ASCII range.</dd> 
<dt><b>::asn::asnBMPString</b> <i>string</i></dt> 
<dd>Returns the <i>string</i> encoded as ASN.1 Basic Multilingual Plane string (Which is essentialy big-endian UCS2).</dd> 
<dt><b>::asn::asnUTF8String</b> <i>string</i></dt> 
<dd>Returns the <i>string</i> encoded as UTF8 String. Note that some legacy applications such as Windows CryptoAPI do not like UTF8 strings. Use BMPStrings if you are not sure.</dd> 
<dt><b>::asn::asnString</b> <i>string</i></dt> 
<dd>Returns an encoded form of <i>string</i>, choosing the most restricted ASN.1 string type possible. If the string contains non-ASCII characters, then there is more than one string type which can be used. See <b>::asn::defaultStringType</b>.</dd> 
<dt><b>::asn::defaultStringType</b> ?<i>type</i>?</dt> 
<dd>Selects the string type to use for the encoding of non-ASCII strings. Returns current default when called without argument. If the argument <i>type</i> is supplied, it should be either <b>UTF8</b> or <b>BMP</b> to choose UTF8String or BMPString respectively.</dd>
</dl> <h3>DECODER</h3>
<p>General notes:</p>
<dl> 
<dt>[1]</dt> 
<dd>Nearly all decoder commands take two arguments. These arguments are variable names, except for <b>::asn::asnGetResponse</b>. The first variable contains the encoded ASN value to decode at the beginning, and more, and the second variable is where the value is stored to. The remainder of the input after the decoded value is stored back into the datavariable.</dd> 
<dt>[2]</dt> 
<dd>After extraction the data variable is always modified first, before by writing the extracted value to its variable. This means that if both arguments refer to the same variable, it will always contain the extracted value after the call, and not the remainder of the input.</dd>
</dl>
<dl> 
<dt><b>::asn::asnPeekByte</b> <i>data_var</i> <i>byte_var</i></dt> 
<dd>Retrieve the first byte of the data, without modifing <i>data_var</i>. This can be used to check for implicit tags.</dd> 
<dt><b>::asn::asnGetLength</b> <i>data_var</i> <i>length_var</i></dt> 
<dd>Decode the length information for a block of BER data. The tag has already to be removed from the data.</dd> 
<dt><b>::asn::asnGetResponse</b> <i>chan</i> <i>data_var</i></dt> 
<dd>Reads an encoded ASN <i>sequence</i> from the channel <i>chan</i> and stores it into the variable named by <i>data_var</i>.</dd> 
<dt><b>::asn::asnGetInteger</b> <i>data_var</i> <i>int_var</i></dt> 
<dd>Assumes that an encoded integer value is at the front of the data stored in the variable named <i>data_var</i>, extracts and stores it into the variable named by <i>int_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetEnumeration</b> <i>data_var</i> <i>enum_var</i></dt> 
<dd>Assumes that an enumeration id is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>enum_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetOctetString</b> <i>data_var</i> <i>string_var</i></dt> 
<dd>Assumes that a string is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>string_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetString</b> <i>data_var</i> <i>string_var</i> ?<i>type_var</i>?</dt> 
<dd>Decodes a user-readable string. This is a convenience function which is able to automatically distinguish all supported ASN.1 string types and convert the input value appropriately. See <b>::asn::asnGetPrintableString</b>, <b>::asnGetIA5String</b>, etc. below for the type-specific conversion commands. <p>If the optional third argument <i>type_var</i> is supplied, then the type of the incoming string is stored in the variable named by it.</p> <p>The function throws the error &quot;Invalid command name asnGetSome<b>UnsupportedString</b>&quot; if the unsupported string type <b>Unsupported</b> is encountered. You can create the appropriate function &quot;asn::asnGetSome<b>UnsupportedString</b>&quot; in your application if neccessary.</p> </dd> 
<dt><b>::asn::asnGetNumericString</b> <i>data_var</i> <i>string_var</i></dt> 
<dd>Assumes that a numeric string value is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>string_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetPrintableString</b> <i>data_var</i> <i>string_var</i></dt> 
<dd>Assumes that a printable string value is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>string_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetIA5String</b> <i>data_var</i> <i>string_var</i></dt> 
<dd>Assumes that a IA5 (ASCII) string value is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>string_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetBMPString</b> <i>data_var</i> <i>string_var</i></dt> 
<dd>Assumes that a BMP (two-byte unicode) string value is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>string_var</i>, converting it into a proper Tcl string. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetUTF8String</b> <i>data_var</i> <i>string_var</i></dt> 
<dd>Assumes that a UTF8 string value is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>string_var</i>, converting it into a proper Tcl string. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetUTCTime</b> <i>data_var</i> <i>utc_var</i></dt> 
<dd>Assumes that a UTC time value is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>utc_var</i>. The UTC time value is stored as a string, which has to be decoded with the usual clock scan commands. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetBitString</b> <i>data_var</i> <i>bits_var</i></dt> 
<dd>Assumes that a bit string value is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>bits_var</i> as a string containing only 0 and 1. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetObjectIdentifier</b> <i>data_var</i> <i>oid_var</i></dt> 
<dd>Assumes that a object identifier (OID) value is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>oid_var</i> as a list of integers. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetBoolean</b> <i>data_var</i> <i>bool_var</i></dt> 
<dd>Assumes that a boolean value is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>bool_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands.</dd> 
<dt><b>::asn::asnGetNull</b> <i>data_var</i></dt> 
<dd>Assumes that a NULL value is at the front of the data stored in the variable named <i>data_var</i> and removes the bytes used to encode it from the data.</dd> 
<dt><b>::asn::asnGetSequence</b> <i>data_var</i> <i>sequence_var</i></dt> 
<dd>Assumes that an ASN sequence is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>sequence_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands. <p>The data in <i>sequence_var</i> is encoded binary and has to be further decoded according to the definition of the sequence, using the decoder commands here.</p> </dd> 
<dt><b>::asn::asnGetSet</b> <i>data_var</i> <i>set_var</i></dt> 
<dd>Assumes that an ASN set is at the front of the data stored in the variable named <i>data_var</i>, and stores it into the variable named by <i>set_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands. <p>The data in <i>set_var</i> is encoded binary and has to be further decoded according to the definition of the set, using the decoder commands here.</p> </dd> 
<dt><b>::asn::asnGetApplication</b> <i>data_var</i> <i>appNumber_var</i> ?<i>content_var</i>? ?<i>encodingType_var</i>?</dt> 
<dd>Assumes that an ASN application construct is at the front of the data stored in the variable named <i>data_var</i>, and stores its id into the variable named by <i>appNumber_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands. If a <i>content_var</i> is specified, then the command places all data associated with it into the named variable, in the binary form which can be processed using the decoder commands of this package. If a <i>encodingType_var</i> is specified, then that var is set to 1 if the encoding is constructed and 0 if it is primitive. <p>Otherwise it is the responsibility of the caller to decode the remainder of the application construct based on the id retrieved by this command, using the decoder commands of this package.</p> </dd> 
<dt><b>::asn::asnGetContext</b> <i>data_var</i> <i>contextNumber_var</i> ?<i>content_var</i>? ?<i>encodingType_var</i>?</dt> 
<dd>Assumes that an ASN context tag construct is at the front of the data stored in the variable named <i>data_var</i>, and stores its id into the variable named by <i>contextNumber_var</i>. Additionally removes all bytes associated with the value from the data for further processing by the following decoder commands. If a <i>content_var</i> is specified, then the command places all data associated with it into the named variable, in the binary form which can be processed using the decoder commands of this package. If a <i>encodingType_var</i> is specified, then that var is set to 1 if the encoding is constructed and 0 if it is primitive. <p>Otherwise it is the responsibility of the caller to decode the remainder of the construct based on the id retrieved by this command, using the decoder commands of this package.</p> </dd>
</dl> <h3>HANDLING TAGS</h3>
<p>Working with ASN.1 you often need to decode tagged values, which use a tag thats different from the universal tag for a type. In those cases you have to replace the tag with the universal tag used for the type, to decode the value. To decode a tagged value use the <b>::asn::asnRetag</b> to change the tag to the appropriate type to use one of the decoders for primitive values. To help with this the module contains three functions:</p>
<dl> 
<dt><b>::asn::asnPeekTag</b> <i>data_var</i> <i>tag_var</i> <i>tagtype_var</i> <i>constr_var</i></dt> 
<dd>The <b>::asn::asnPeekTag</b> command can be used to take a peek at the data and decode the tag value, without removing it from the data. The <i>tag_var</i> gets set to the tag number, while the <i>tagtype_var</i> gets set to the class of the tag. (Either UNIVERSAL, CONTEXT, APPLICATION or PRIVATE). The <i>constr_var</i> is set to 1 if the tag is for a constructed value, and to 0 for not constructed. It returns the length of the tag.</dd> 
<dt><b>::asn::asnTag</b> <i>tagnumber</i> ?<i>class</i>? ?<i>tagstyle</i>?</dt> 
<dd>The <b>::asn::asnTag</b> can be used to create a tag value. The <i>tagnumber</i> gives the number of the tag, while the <i>class</i> gives one of the classes (UNIVERSAL,CONTEXT,APPLICATION or PRIVATE). The class may be abbreviated to just the first letter (U,C,A,P), default is UNIVERSAL. The <i>tagstyle</i> is either C for Constructed encoding, or P for primitve encoding. It defaults to P. You can also use 1 instead of C and 0 instead of P for direct use of the values returned by <b>::asn::asnPeekTag</b>.</dd> 
<dt><b>::asn::asnRetag</b> <i>data_var</i> <i>newTag</i></dt> 
<dd>Replaces the tag in front of the data in <i>data_var</i> with <i>newTag</i>. The new Tag can be created using the <b>::asn::asnTag</b> command.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Examples for the usage of this package can be found in the implementation of package <b>ldap</b>.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>asn</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>asn, ber, cer, der, internet, protocol, x.208, x.209</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2004 Jochen Loewer &lt;loewerj@web.de&gt;
Copyright (c) 2004-2011 Michael Schlenker &lt;mic42@users.sourceforge.net&gt;
</pre>
