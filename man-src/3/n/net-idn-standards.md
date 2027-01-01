---
title: "Net::IDN::Standards(3)"
name: "net-idn-standards"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-idn-standards/"
description: "Net::IDN::Standards – Internationalized Domain Names for Applications (IDNA)"
---

<p>Net::IDN::Standards -- Internationalized Domain Names for Applications (IDNA)</p> <h2>INTRODUCTION</h2>
<p>Historically, domain names and host names were restricted to a limited repertoire of ASCII characters, i.e. letters, digits and the hyphen (i.e. &quot;/[A-Z0-9-]/i&quot;). Words and names from languages that require additional characters (such as diacritics or special characters) or other scripts could not be used.</p>
<p>Internationalized Domain Names (IDNs) extend the character repertoire for domain names from ASCII to Unicode while maintaining backwards compatibility with software that only expects and handles ASCII characters.</p>
<p>In order to do so, Unicode domain names are converted to ASCII using an ASCII-compatible encoding (ACE) called Punycode. On the wire, converted domain names start with &quot;xn--&quot;, followed by the ASCII encoding of the Unicode string. The Unicode version is typically only shown in applications presenting the domain to the user (hence Internationalized Domain Names for Applications, IDNA). Internationalized Resource Identifiers (IRIs), the Unicode version of URLs, may also include domain names in their Unicode form.</p>
<p>The IDNA specifications, however, do not only cover the actual Punycode conversion but also include extensive rules for preparation (mapping and/or validation) of input strings. They typically define two functions, &quot;ToASCII&quot; and &quot;ToUnicode&quot;, which prepare and convert a domain name to the ACE version or the Unicode version.</p> <h2>DIFFERENT STANDARDS</h2>
<pre>  &quot;The nice thing about standards is that you have so many to
  choose from.&quot;
                                       -- Andrew S. Tanenbaum
</pre>
<p>While the actual Punycode conversion is stable, there are different specifications regarding mapping and/or validation (preparation):</p> <h3>IDNA2003</h3>
<p>IDNA2003, which is defined in RFC 3490 (&lt;http://tools.ietf.org/html/rfc3490&gt;) and related documents, was the original specification for the internationalization of domain names.</p>
<p>However, some issues were subsequently identified with IDNA2003: The specification was tied to Unicode 3.2 and therefore did not allow characters added in newer versions of Unicode (without updating the specifications).</p>
<p>Furthermore, a few characters were mapped to other characters or deleted although they would carry meaning in some languages (i.e. 'ß' and 'ς' were mapped to 'ss' and 'σ'; ZWJ and ZWNJ were always mapped to nothing, although some scripts like Arabic require them for correct display).</p> <h3>IDNA2008</h3>
<p>IDNA2008, which is defined in RFC 5890 (&lt;http://tools.ietf.org/html/rfc5890&gt;) and related documents, resolves the issues found in IDNA2003.</p>
<p>This was done by allowing some characters that would either be mapped to other characters, mapped to zero and/or cause the preparation to fail. The new domain names would not be accessible by IDNA2003 implementations, of course.</p>
<p>However, IDNA2008 also disallowed a large number of characters that had been allowed in IDNA2003 (mostly symbols). An implementation of IDNA2008 would therefore no longer be able to access domain names such as &quot;√.com&quot;, which had been registered under IDNA2003.</p> <h3>UTS #46</h3>
<p>Unicode Technical Standard #46 (UTS #46, &lt;http://unicode.org/reports/tr46/&gt;) solves this problem by allowing domain names that are valid in either IDNA2003 or IDNA2008.</p>
<p>This makes UTS #46 the perfect fit for domain lookup (be liberal in what you accept) but unsuitable for validating domain names prior to registration (be conservative in what you send).</p> <h2>AUTHOR</h2>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt;</p>
