---
title: "Net::IDN::UTS46(3)"
name: "net-idn-uts46"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-idn-uts46/"
description: "Net::IDN::UTS46 – Unicode IDNA Compatibility Processing (UTS #46)"
---

<p>Net::IDN::UTS46 – Unicode IDNA Compatibility Processing (UTS #46)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::IDN:: ':all';
  my $a = uts46_to_ascii("müller.example.org");
  my $b = Net::IDN::UTS46::to_unicode('EXAMPLE.XN--11B5BS3A9AJ6G');
  
  $domain =~ m/\P{Net::IDN::UTS46::IsDisallowed} and die 'oops';</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the Unicode Technical Standard #46 (Unicode IDNA Compatibility Processing). UTS #46 is one variant of Internationalized Domain Names (IDN), which aims to be compatible with domain names registered under either IDNA2003 or IDNA2008.</p>
<p>You should use this module if you want an exact implementation of the UTS #46 specification.</p>
<p>However, if you just want to convert domain names and don't care which standard is used internally, you should use Net::IDN::Encode instead.</p> <h2>FUNCTIONS</h2>
<p>By default, this module does not export any subroutines. You may use the &quot;:all&quot; tag to import everything.</p>
<p>You can omit the 'uts46_' prefix when accessing the functions with a full-qualified module name (e.g. you can access &quot;uts46_to_unicode&quot; as &quot;Net::IDN::UTS46::uts46_to_unicode&quot; or &quot;Net::IDN::UTS46::to_unicode&quot;.</p>
<p>The following functions are available:</p>
<dl> 
<dt>uts46_to_ascii( $domain, %param )</dt> 
<dd>Implements the &quot;ToASCII&quot; function from UTS #46, section 4.2. It converts a domain name to ASCII and throws an exception on invalid input. <p>This function takes the following optional parameters (%param):</p> </dd>
</dl> <dl> 
<dt>AllowUnassigned</dt> 
<dd>(boolean) If set to a true value, unassigned code points in the label are allowed. This is an extension over UTS #46. <p>The default is false.</p> </dd> 
<dt>UseSTD3ASCIIRules</dt> 
<dd>(boolean) If set to a true value, checks the label for compliance with STD 3 (RFC 1123) syntax for host name parts. <p>The default is true.</p> </dd> 
<dt>TransitionalProcessing</dt> 
<dd>(boolean) If set to true, the conversion will be compatible with IDNA2003. This only affects four characters: 'ß' (U+00DF), 'ς' (U+03C2), ZWJ (U+200D) and ZWNJ (U+200C). Usually, you will want to set this to false. <p>The default is false.</p> </dd>
</dl> 
<dl> 
<dt>uts46_to_unicode( $label, %param )</dt> 
<dd>Implements the &quot;ToUnicode&quot; function from UTS #46, section 4.3. It converts a domain name to Unicode and throws an exception on invalid input. <p>This function takes the following optional parameters (%param):</p> </dd>
</dl> <dl> 
<dt>AllowUnassigned</dt> 
<dd> <pre>  see above.
    </pre> </dd> 
<dt>UseSTD3ASCIIRules</dt> 
<dd> <pre>  see above.
    </pre> </dd> 
<dt>TransitionalProcessing</dt> 
<dd>(boolean) If given, this parameter must be false. The UTS #46 specification does not define transitional processing for ToUnicode.</dd>
</dl>  <h2>UNICODE CHARACTER PROPERTIES</h2>
<p>This module also defines the character properties listed below.</p>
<p>Each character has exactly one of the following properties:</p>
<dl> 
<dt>&quot;\p{Net::IDN::UTS46::IsValid}&quot;</dt> 
<dd>The code point is valid, and not modified (i.e. a deviation character) in UTS #46.</dd> 
<dt>&quot;\p{Net::IDN::UTS46::IsIgnored}&quot;</dt> 
<dd>The code point is removed (i.e. mapped to an empty string) in UTS #46.</dd> 
<dt>&quot;\p{Net::IDN::UTS46::IsMapped}&quot;</dt> 
<dd>The code point is replaced by another string in UTS #46.</dd> 
<dt>&quot;\p{Net::IDN::UTS46::IsDeviation}&quot;</dt> 
<dd>The code point is either mapped or valid, depending on whether the processing is transitional or not.</dd> 
<dt>&quot;\p{Net::IDN::UTS46::IsDisallowed}&quot;</dt> 
<dd>The code point is not allowed in UTS #46.</dd> 
<dt>&quot;\p{Net::IDN::UTS46::IsDisallowedSTD3Ignored}&quot;</dt> 
<dd>The code point is not allowed in UTS #46 if &quot;UseSTDASCIIRules&quot; are used but would be ignored otherwise.</dd> 
<dt>&quot;\p{Net::IDN::UTS46::IsDisallowedSTD3Mapped}&quot;</dt> 
<dd>The code point is not allowed in UTS #46 if &quot;UseSTDASCIIRules&quot; are used but would be mapped otherwise.</dd>
</dl> <h2>AUTHOR</h2>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2011-2018 Claus Färber.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Net::IDN::UTS46::Mapping, Net::IDN::Encode, UTS #46 (&lt;http://www.unicode.org/reports/tr46/&gt;)</p>
