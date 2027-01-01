---
title: "Net::IDN::Encode(3)"
name: "net-idn-encode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-idn-encode/"
description: "Net::IDN::Encode – Internationalizing Domain Names in Applications (IDNA)"
---

<p>Net::IDN::Encode – Internationalizing Domain Names in Applications (IDNA)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::IDN::Encode ':all';
  my $a = domain_to_ascii("müller.example.org");
  my $e = email_to_ascii("POSTMASTER@例。テスト");
  my $u = domain_to_unicode('EXAMPLE.XN--11B5BS3A9AJ6G');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an easy-to-use interface for encoding and decoding Internationalized Domain Names (IDNs).</p>
<p>IDNs use characters drawn from a large repertoire (Unicode), but IDNA allows the non-ASCII characters to be represented using only the ASCII characters already allowed in so-called host names today (letter-digit-hyphen, &quot;/[A-Z0-9-]/i&quot;).</p>
<p>Use this module if you just want to convert domain names (or email addresses), using whatever IDNA standard is the best choice at the moment.</p>
<p>You should be familiar with Unicode support in perl, as this module expects correctly encoded input. See perlunitut, perluniintro and perlunicode for details.</p> <h2>UNICODE VERSION</h2>
<p>To convert labels correctly between Unicode and ASCII, each character in the label must be present in the Unicode version supported by your perl. Consequently, this module will refuse to convert labels with new Unicode characters on older perl versions (see below).</p> <h2>FUNCTIONS</h2>
<p>By default, this module does not export any subroutines. You may use the &quot;:all&quot; tag to import everything. You can also use regular expressions such as &quot;/^to_/&quot; or &quot;/^email_/&quot; to select some of the functions, see Exporter for details.</p>
<p>The following functions are available:</p>
<dl> 
<dt>to_ascii( $label, %param )</dt> 
<dd>Converts a single label $label to ASCII. Will throw an exception on invalid input. If $label is already a valid ASCII domain label (including most NON-LDH labels such as those used for SRV records and fake A-labels), this function will never fail but return $label as-is if conversion would fail. <p>This function takes the following optional parameters (%param):</p> </dd>
</dl> <dl> 
<dt>AllowUnassigned</dt> 
<dd>(boolean) If set to a true value, code points that are unassigned in the Unicode version supported by your perl are allowed. This is an extension over UTS #46. <p>While this increases the number of labels that can be converted successfully (especially on older perls) and may thus maximizes the compatibility with domain names created under future versions of Unicode, it also introduces the risk of incorrect conversions. Characters added in later versions of Unicode might have properties that affect the conversion; if these properties are not known on your version of perl, you might therefore end up with an incorrect conversion.</p> <p>The default is false.</p> </dd> 
<dt>UseSTD3ASCIIRules</dt> 
<dd>(boolean) If set to a true value, checks the label for compliance with STD 3 (RFC 1123) syntax for host name parts. The exact checks done depend on the IDNA standard used. Usually, you will want to set this to true. <p>Please note that UseSTD3ASCIIRules only affects the conversion between ASCII labels (A-labels) and Unicode labels (U-labels). Labels that are in ASCII may still be passed-through as-is.</p> <p>For historical reasons, the default is false (unlike &quot;domain_to_ascii&quot;).</p> </dd> 
<dt>TransitionalProcessing</dt> 
<dd>(boolean) If set to true, the conversion will be compatible with IDNA2003. This only affects four characters: 'ß' (U+00DF), 'ς' (U+03C2), ZWJ (U+200D) and ZWNJ (U+200C). Usually, you will want to set this to false. <p>The default is false.</p> </dd>
</dl> <p>This function does not handle strings that consist of multiple labels (such as domain names). Use &quot;domain_to_ascii&quot; instead.</p> <dl> 
<dt>to_unicode( $label, %param )</dt> 
<dd>Converts a single label $label to Unicode. Will throw an exception on invalid input. If $label is an ASCII label (including most NON-LDH labels such as those used for SRV records), this function will not fail but return $label as-is if conversion would fail. <p>This function takes the same optional parameters as &quot;to_ascii&quot;, with the same defaults.</p> <p>If $label is already in ASCII, this function will never fail but return $label as is as a last resort (i.e. pass-through).</p> <p>This function takes the following optional parameters (%param):</p> </dd>
</dl> <dl> 
<dt>AllowUnassigned</dt> 
 
<dt>UseSTD3ASCIIRules</dt> 
<dd>See &quot;to_unicode&quot; above. Please note that there is no need for &quot;TransitionalProcessing&quot; for &quot;to_unicode&quot;.</dd>
</dl> <p>This function does not handle strings that consist of multiple labels (such as domain names). Use &quot;domain_to_unicode&quot; instead.</p> <dl> 
<dt>domain_to_ascii( $label, %param )</dt> 
<dd>Converts all labels of the hostname $domain (with labels separated by dots) to ASCII (using &quot;to_ascii&quot;). Will throw an exception on invalid input. <p>This function takes the following optional parameters (%param):</p> </dd>
</dl> <dl> 
<dt>AllowUnassigned</dt> 
 
<dt>TransitionalProcessing</dt> 
<dd>See &quot;to_unicode&quot; above.</dd> 
<dt>UseSTD3ASCIIRules</dt> 
<dd>(boolean) If set to a true value, checks the label for compliance with STD 3 (RFC 1123) syntax for host name parts. <p>The default is true (unlike &quot;to_ascii&quot;).</p> </dd>
</dl> <p>This function will convert all dots to ASCII, i.e. to U+002E (full stop). The following characters are recognized as dots: U+002E (full stop), U+3002 (ideographic full stop), U+FF0E (fullwidth full stop), U+FF61 (halfwidth ideographic full stop).</p> <dl> 
<dt>domain_to_unicode( $domain, %param )</dt> 
<dd>Converts all labels of the hostname $domain (with labels separated by dots) to Unicode. Will throw an exception on invalid input. <p>This function takes the same optional parameters as &quot;domain_to_ascii&quot;, with the same defaults.</p> <p>This function takes the following optional parameters (%param):</p> </dd>
</dl> <dl> 
<dt>AllowUnassigned</dt> 
 
<dt>UseSTD3ASCIIRules</dt> 
<dd>See &quot;domain_to_unicode&quot; above. Please note that there is no &quot;TransitionalProcessing&quot; for &quot;domain_to_unicode&quot;.</dd>
</dl> <p>This function will preserve the original version of dots. The following characters are recognized as dots: U+002E (full stop), U+3002 (ideographic full stop), U+FF0E (fullwidth full stop), U+FF61 (halfwidth ideographic full stop).</p> <dl> 
<dt>email_to_ascii( $email, %param )</dt> 
<dd>Converts the domain part (right hand side, separated by an at sign) of an RFC 2821/2822 email address to ASCII, using &quot;domain_to_ascii&quot;. May throw an exception on invalid input. <p>It takes the same parameters as &quot;domain_to_ascii&quot;.</p> <p>This function currently does not handle internationalization of the local-part (left hand side). Future versions of this module might implement an ASCII conversion for the local-part, should one be standardized.</p> <p>This function will convert the at sign to ASCII, i.e. to U+0040 (commercial at), as well as label separators. The following characters are recognized as at signs: U+0040 (commercial at), U+FE6B (small commercial at) and U+FF20 (fullwidth commercial at).</p> </dd> 
<dt>email_to_unicode( $email, %param )</dt> 
<dd>Converts the domain part (right hand side, separated by an at sign) of an RFC 2821/2822 email address to Unicode, using &quot;domain_to_unicode&quot;. May throw an exception on invalid input. <p>It takes the same parameters as &quot;domain_to_unicode&quot;.</p> <p>This function currently does not handle internationalization of the local-part (left hand side). Future versions of this module might implement a conversion from ASCII for the local-part, should one be standardized.</p> <p>This function will preserve the original version of at signs (and label separators). The following characters are recognized as at signs: U+0040 (commercial at), U+FE6B (small commercial at) and U+FF20 (fullwidth commercial at).</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2007-2014 Claus Färber.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Net::IDN::Punycode, Net::IDN::UTS46, Net::IDN::IDNA2003, Net::IDN::IDNA2008, UTS #46 (&lt;http://www.unicode.org/reports/tr46/&gt;), RFC 5890 (&lt;http://tools.ietf.org/html/rfc5890&gt;).</p>
