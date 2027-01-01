---
title: "Net::IDN::Overview(3)"
name: "net-idn-overview"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-idn-overview/"
description: "Net::IDN::Overwiew – Internationalized Domain Names for Applications (IDNA)"
---

<p>Net::IDN::Overwiew – Internationalized Domain Names for Applications (IDNA)</p> <h2>DESCRIPTION</h2>
<p>The &quot;Net::IDN::*&quot; modules provide a framework for the handling of Internationalized Domain Names for Applications (IDNA) in perl programmes.</p>
<p>This document provides an overview of the available modules in order to allow you to choose the best module for the task at hand.</p> <h3>AVAILABLE MODULES</h3>
<p><i>HIGH-LEVEL (USE THIS)</i></p>
<dl> 
<dt>Net::IDN::Encode</dt> 
<dd>provides a high-level interface for converting domain names (and for convenience, email addresses). <p>Use this module if you just want to convert domain names and don't care about how this is done internally.</p> <p>Currently, this module uses Net::IDN::UTS46. However, this might change in the future if another specification (e.g. a revision of IDNA2008) becomes more appropriate.</p> <p>The author aims for Net::IDN::Encode to always use the specification that will provide the &quot;least surprising&quot; results.</p> </dd>
</dl>
<p><i>STANDARD-SPECIFIC</i></p>
<p>These modules implement different versions of the the IDNA specifications. Use one of these modules only if you require compatibility with a specific incarnation of IDNA.</p>
<dl> 
<dt>Net::IDN::IDNA2003</dt> 
<dd>implements the original IDNA specification, released in 2003 (IDNA2003), which is now obsolete. <p>IDNA2003 is defined in RFC 3490 &lt;http://tools.ietf.org/rfc/3490&gt; and related documents.</p> </dd> 
<dt>Net::IDN::UTS46</dt> 
<dd>implements Unicode Technical Standard #46 (UTS #46 &lt;http://unicode.org/reports/tr46/&gt;), Unicode IDNA Compatibility Processing. This specification supports all domain names allowed under either IDNA2003 or IDNA2008.</dd>
</dl>
<p><i>ENCODING</i></p>
<dl> 
<dt>Net::IDN::Punycode</dt> 
<dd>performs the actual conversion between the ASCII and Unicode form of strings. Punycode is defined in RFC 3492 &lt;http://tools.ietf.org/rfc/3492&gt; and related documents. <p>Usually, it is not a good idea to use this module directly. If you convert domain labels (or other strings) without proper preparation, you may end up with an ASCII encoding that is not interoperable or poses security issues due to spoofing.</p> <p>Even if you think that your domain names are valid and in already-mapped format, you might be fooled by different Unicode normalization forms (for example, some environments might automatically convert your data to NFD, which breaks IDNA).</p> </dd>
</dl>
<p><i>DEPRECATED/COMPATIBILITY</i></p>
<p>These modules are only maintained in order to not break applications that might rely on them</p>
<dl> 
<dt>Encode::Punycode</dt> 
<dd>provides an Encode plugin for Punycode. As Punycode is not a general-purpose encoding, there are limited applications.</dd> 
<dt>IDNA::Punycode</dt> 
<dd>has an API depending on global variables. Don't use this module.</dd>
</dl> <h3>DISTRIBUTIONS</h3>
<dl> 
<dt>Net-IDN-Encode</dt> 
<dd>is the main distribution covering the most common cases for converting domain names between ASCII and Unicode. <p>The author tries to keep the dependency chain as small as possible; currently this distribution only depends on perl 5.8.5 (including the core module Unicode::Normalize ).</p> </dd> 
<dt>Net-IDN-IDNA2003</dt> 
<dd>provides the Net::IDN::IDNA2003 module. This is separate because it has an dependency on Unicode::Stringprep (through Net::IDN::Nameprep).</dd> 
<dt>Encode-Punycode</dt> 
 
<dt>IDNA-Punycode</dt> 
<dd>are separate because they are of limited use to the average user/perl programmer.</dd>
</dl> <h2>AUTHOR</h2>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt;</p>
