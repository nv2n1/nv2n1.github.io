---
title: "ipfixcol2-filter-inter(7)"
name: "ipfixcol2-filter-inter"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-filter-inter/"
description: "ipfixcol2-filter-inter – Filter (intermediate plugin)"
---

<p>ipfixcol2-filter-inter - Filter (intermediate plugin)</p> <h2>Description</h2>
<p>The plugin performs filtering of flow records based on an filter expression. Flow records not matching the specified filtering criteria are discarded.</p> <h2>Supported operations</h2> <ul> <li>Comparison operators <i>==</i>, <i>&lt;</i>, <i>&gt;</i>, <i>&lt;=</i>, <i>&gt;=</i>, <i>!=</i>. If the comparison operator is ommited, the default comparison is <i>==</i>.</li> <li>The <i>contains</i> operator for substring comparison, e.g. <i>DNSName contains &quot;example&quot;</i>.</li> <li>Arithmetic operations <i>+</i>, <i>-</i>, <i>*</i>, <i>/</i>, <i>%</i>.</li> <li>Bitwise operations not <i>~</i>, or <i>|</i>, and <i>&amp;</i>, xor <i>^</i>.</li> <li>The <i>in</i> operator for list comparison, e.g. <i>port in [80, 443]</i>.</li> <li>The logical <i>and</i>, <i>or</i>, <i>not</i> operators.</li>
</ul>
<h2>Value types</h2> <ul> <li>Numbers can be integer or floating point. Integer numbers can also be written in their hexadecimal or binary form using the <i>0x</i> or <i>0b</i> prefix. Floating point numbers also support the exponential notation such as <i>1.2345e+2</i>. A number can be explicitly unsigned using the <i>u</i> suffix. Numbers also support size suffixes <i>B</i>, <i>k</i>, <i>M</i>, <i>G</i>, <i>T</i>, and time suffixes <i>ns</i>, <i>us</i>, <i>ms</i>, <i>s</i>, <i>m</i>, <i>d</i>.</li> <li>Strings are values enclosed in a pair of double quotes <i>&quot;</i>. Supported escape sequences are <i>n</i>, <i>r</i>, <i>t</i> and <i>&quot;</i>. The escape sequences to write characters using their octal or hexadecimal value are also supported, e.g. <i>ux22</i> or <i>042</i>.</li> <li>IP addresses are written in their usual format, e.g. <i>127.0.0.1</i> or <i>1234:5678:9abc:def1:2345:6789:abcd:ef12</i>. The shortened IPv6 version is also supported, e.g. <i>::ff</i>. IP addresses can also contain a suffix specifying their prefix length, e.g. <i>10.0.0.0/16</i>.</li> <li>MAC addresses are written in their usual format, e.g. <i>12:34:56:78:9a:bc</i>.</li> <li>Timestamps use the ISO timestamp format, e.g. <i>2020-04-05T24:00Z</i>.</li>
</ul>
<h2>IPFIX field identificators</h2>
<p>IPFIX fields can be identified using their name specified in the IPFIX information elements table or their alias defined in the <i>aliases.xml</i> file. If the IPFIX name is used and the default iana table is being referred, the <i>iana:</i> prefix can be ommited. Note that one alias can point to multiple IPFIX information elements. The default location of the aliases file is <i>/etc/libfds/system/aliases.xml</i>.</p> <h2>Value mappings</h2>
<p>Commonly used values can be mapped to a name using the <i>mappings.xml</i> file, for example the name <i>http</i> when used in an expression <i>port http</i> can refer to the value 80. These names can have different meanings depending on the IPFIX field they're being compared with. The default location of the mappings file is <i>/etc/libfds/system/mappings.xml</i>.</p> <h2>Example configuration</h2> 
<pre>&lt;intermediate&gt;
    &lt;name&gt;Filter&lt;/name&gt;
    &lt;plugin&gt;filter&lt;/plugin&gt;
    &lt;params&gt;
        &lt;expr&gt;ip 10.0.0.0/16 and port in [80, 8080]&lt;/expr&gt;
    &lt;/params&gt;
&lt;/intermediate&gt;
</pre>
<p>The most common use case would be filtering based on a list of allowed IP address ranges. In such case, it is recommended to use the following construct for optimal performance:</p> 
<pre>&lt;intermediate&gt;
    &lt;name&gt;Filter&lt;/name&gt;
    &lt;plugin&gt;filter&lt;/plugin&gt;
    &lt;params&gt;
        &lt;expr&gt;srcip in [1.0.0.0/8, 2.2.0.0/16, 3.3.3.0/24] or dstip in [4.4.4.0/24]&lt;/expr&gt;
    &lt;/params&gt;
&lt;/intermediate&gt;
</pre>
<h2>Parameters</h2> <dl> 
<dt><b><b>expr</b></b></dt> 
<dd>The filter expression.</dd>
</dl><h2>Author</h2>
<p>Michal Sedlák (xsedla0v@stud.fit.vutbr.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2020 CESNET, z.s.p.o.</p>
