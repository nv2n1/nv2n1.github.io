---
title: "ipfixcol2-anonymization-inter(7)"
name: "ipfixcol2-anonymization-inter"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-anonymization-inter/"
description: "ipfixcol2-anonymization-inter – Anonymization (intermediate plugin)"
---

<p>ipfixcol2-anonymization-inter - Anonymization (intermediate plugin)</p> <h2>Description</h2>
<p>The plugin performs IPv4/IPv6 address anonymization of all flow records. There are two available methods that could be applied on IP addresses, CryptoPAN and address truncation.</p>
<p>To identify IPFIX fields of a record to modify, the plugin uses a type of an Information Element linked to each field. Thus, any record field with known corresponding Information Element and type is always automatically anonymized. Enterprise-specific Information Elements are supported too.</p> <h2>Example configuration</h2> 
<pre>&lt;intermediate&gt;
    &lt;name&gt;Flow anonymization&lt;/name&gt;
    &lt;plugin&gt;anonymization&lt;/plugin&gt;
    &lt;params&gt;
        &lt;type&gt;CryptoPAn&lt;/type&gt;
        &lt;key&gt;0123456789abcdefghijklmnopqrstuv&lt;/key&gt;
    &lt;/params&gt;
&lt;/intermediate&gt;
</pre>
<h2>Parameters</h2> <dl> 
<dt><b><b>type</b></b></dt> 
<dd>Type of anonymization method. The string is case insensitive.</dd>
</dl> <dl> 
<dt><b><i>CryptoPAn</i></b></dt> 
<dd>Cryptography-based sanitization and prefix-preserving method. The mapping from original IP addresses to anonymized IP addresses is one-to-one and if two original IP addresses share a k-bit prefix, their anonymized mappings will also share a k-bit prefix. Be aware that this cryptography method is very demanding and can limit throughput of the collector.</dd> 
<dt><b><i>Truncation</i></b></dt> 
<dd>This method keeps the top part and erases the bottom part of an IP address. Compared to the CryptoPAn method, it is considerably faster, however, mapping from the original to anonymized IP address is many-to-one. For example the IPv4 address &quot;1.2.3.4&quot; is mapped to the address &quot;1.2.0.0&quot;.</dd>
</dl>
<dl> 
<dt><b><b>key</b></b></dt> 
<dd>Optional cryptography key for CryptoPAn anonymization. The length of the string must be exactly 32 bytes. If the key is not specified, a random one is generated during the initialization.</dd>
</dl><h2>Notes</h2>
<p>Usually all common IP addresses are automatically anonymized. However, if an IPFIX field is not, make sure that the particular Information Element is defined among other definitions provided by libfds &lt;https://github.com/CESNET/libfds/&gt; library. Mainly in case of Enterprise-Specific Information Elements, there is a chance that the definitions are missing. See the documentation of the library, for help to easily add extra definitions in few steps.</p> <h2>Author</h2>
<p>Lukáš Huták (lukas.hutak@cesnet.cz), Petr Velan (petr.velan@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2018 CESNET, z.s.p.o.</p>
