---
title: "pskc_set_key_policy_numberoftransactions(3)"
name: "pskc_set_key_policy_numberoftransactions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_set_key_policy_numberoftransactions/"
description: "pskc_set_key_policy_numberoftransactions – API function"
---

<p>pskc_set_key_policy_numberoftransactions – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
void pskc_set_key_policy_numberoftransactions(pskc_key_t * key, uint64_t uses);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_key_t * key</dt> 
<dd>a <b>pskc_key_t</b> handle, from <b>pskc_get_keypackage()</b>.</dd> 
<dt>uint64_t uses</dt> 
<dd>the number of transactions to set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the PSKC KeyPackage Key Policy NumberOfTransactions value. The value in this element indicates the maximum number of times a key carried within the PSKC document can be used by an application after having received it. When this element is omitted, there is no restriction regarding the number of times a key can be used.</p>
<p>Note that while the PSKC specification uses the XML data type &quot;nonNegativeInteger&quot; for this variable, this implementation restricts the size of the value to 64-bit integers.</p> <h2>SINCE</h2>
<p>2.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
