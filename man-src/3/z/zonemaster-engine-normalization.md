---
title: "Zonemaster::Engine::Normalization(3)"
name: "zonemaster-engine-normalization"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-normalization/"
description: "Zonemaster::Engine::Normalization – utility functions for names normalization"
---

<p>Zonemaster::Engine::Normalization – utility functions for names normalization</p> <h2>SYNOPSIS</h2>
<pre><code>    use Zonemaster::Engine::Normalization;
    my ($errors, $final_domain) = normalize_name($domain);</code></pre><h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt>normalize_label($label)</dt> 
<dd>Normalize a single label from a domain name. <p>If the label is ASCII only, it is down cased, else it is converted according to IDNA2008.</p> <p>Downcasing of upper case non-ASCII characters, normalization to the Unicode NFC format and conversion from U-label to A-label is performed by libidn2 using &quot;to_idn($name, ...)&quot; in Zonemaster::LDNS.</p> <p>Returns a tuple &quot;($errors: ArrayRef[Zonemaster::Engine::Normalization::Error], $alabel: String)&quot;.</p> <p>In case of errors, the returned label will be undefined. If the method succeeded an empty error array is returned.</p> </dd> 
<dt>trim_space($str)</dt> 
<dd>Trim leading and trailing whitespace. <p>Implements the space trimming part of normalization document &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/specifications/tests/RequirementsAndNormalizationOfDomainNames.md&gt;.</p> <p>Returns a string.</p> </dd> 
<dt>normalize_name($name)</dt> 
<dd>Normalize a domain name. <p>Implements the normalization process, except the space trimming part, described in normalization document &lt;https://github.com/zonemaster/zonemaster/blob/master/docs/specifications/tests/RequirementsAndNormalizationOfDomainNames.md&gt;.</p> <p>Returns a tuple &quot;($errors: ArrayRef[Zonemaster::Engine::Normalization::Error], $name: String)&quot;.</p> <p>In case of errors, the returned name will be undefined. If the method succeeded an empty error array is returned.</p> </dd>
</dl>
