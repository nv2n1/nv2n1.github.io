---
title: "named-rrchecker(1)"
name: "named-rrchecker"
section: "1"
letter: "n"
url: "/docs/linux/man/1-named-rrchecker/"
description: "named-rrchecker – syntax checker for individual DNS resource records"
---

<p>named-rrchecker – syntax checker for individual DNS resource records</p> <h2>SYNOPSIS</h2>
<pre><code>named-rrchecker [-h] [-o origin] [-p] [-u] [-C] [-T] [-P]</code></pre><h2>DESCRIPTION</h2>
<p><b>named-rrchecker</b> reads a single DNS resource record (RR) from standard input and checks whether it is syntactically correct.</p> <dl> 
<dt><b>The input format is a minimal subset of the DNS zone file format. The entire input must be:</b></dt> 
<dd>CLASS TYPE RDATA</dd>
</dl><ul> <li>Input must not start with an owner (domain) name</li> <li>The <i>CLASS</i> field is mandatory (typically <b>IN</b>).</li> <li>The <i>TTL</i> field <b>must not</b> be present.</li> <li>RDATA format is specific to each RRTYPE.</li> <li>Leading and trailing whitespace in each field is ignored.</li>
</ul><p>Format details can be found in <b>RFC 1035 Section 5.1</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html#section-5.1&gt; under <b>&lt;rr&gt;</b> specification. <b>RFC 3597</b> &lt;https://datatracker.ietf.org/doc/html/rfc3597.html&gt; format is also accepted in any of the input fields. See Examples.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-o origin</b></dt> 
<dd>This option specifies the origin to be used when interpreting names in the record: it defaults to root (<i>.</i>). The specified origin is always taken as an absolute name.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>This option prints out the resulting record in canonical form. If there is no canonical form defined, the record is printed in <b>RFC 3597</b> &lt;https://datatracker.ietf.org/doc/html/rfc3597.html&gt; unknown record format.</dd>
</dl><dl> 
<dt><b>-u</b></dt> 
<dd>This option prints out the resulting record in <b>RFC 3597</b> &lt;https://datatracker.ietf.org/doc/html/rfc3597.html&gt; unknown record format.</dd>
</dl><dl> 
<dt><b>-C, -T, -P</b></dt> 
<dd>These options do not read input. They print out known classes, standard types, and private type mnemonics. Each item is printed on a separate line. The resulting list of private types may be empty</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option prints out the help menu.</dd>
</dl><h2>EXAMPLES</h2>
<p>Pay close attention to the <b>echo</b> command line options <i>-e</i> and <i>-n</i>, as they affect whitespace in the input to <b>named-rrchecker</b>.</p> <dl> 
<dt><b>echo -n 'IN A 192.0.2.1' | named-rrchecker</b></dt> 

</dl> <ul> <li>Valid input is in <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt; format with no newline at the end of the input.</li> <li>Return code 0.</li>
</ul>
<dl> 
<dt><b>echo -e '\n \n IN\tA 192.0.2.1 \t \n\n ' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid input with leading and trailing whitespace.</li> <li>Output: <b>IN A 192.0.2.1</b></li> <li>Leading and trailing whitespace is not part of the output.</li>
</ul>
<h3>Relative names and origin</h3> <dl> 
<dt><b>echo 'IN CNAME target' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid input with a relative name as the CNAME target.</li> <li>Output: <b>IN CNAME target.</b></li> <li>Relative name <i>target</i> from the input is converted to an absolute name using the default origin <b>.</b> (root).</li>
</ul>
<dl> 
<dt><b>echo 'IN CNAME target' | named-rrchecker -p -o origin.test</b></dt> 

</dl> <ul> <li>Valid input with a relative name as the CNAME target.</li> <li>Output: <b>IN CNAME target.origin.test.</b></li> <li>Relative name <i>target</i> from the input is converted to an absolute name using the specified origin <b>origin.test</b></li>
</ul>
<dl> 
<dt><b>echo 'IN CNAME target.' | named-rrchecker -p -o origin.test</b></dt> 

</dl> <ul> <li>Valid input with an absolute name as the CNAME target.</li> <li>Output: <b>IN CNAME target.</b></li> <li>The specified origin has no influence if <i>target</i> from the input is already absolute.</li>
</ul>
<h3>Special characters</h3>
<p>Special characters allowed in zone files by <b>RFC 1035 Section 5.1</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html#section-5.1&gt; are accepted.</p> <dl> 
<dt><b>echo 'IN CNAME t\097r\get\.' | named-rrchecker -p -o origin.test</b></dt> 

</dl> <ul> <li>Valid input with backslash escapes.</li> <li>Output: <b>IN CNAME target\..origin.test.</b></li> <li><b>\097</b> denotes an ASCII value in decimal, which, in this example, is the character <b>a</b>.</li> <li><b>\g</b> is converted to a plain <b>g</b> because the <b>g</b> character does not have a special meaning and so the <b>\</b> prefix does nothing in this case.</li> <li><b>\.</b> denotes a literal ASCII dot (here as a part of the CNAME target name). Special meaning of <b>.</b> as the DNS label separator was disabled by the preceding <b>\</b> prefix.</li>
</ul>
<dl> 
<dt><b>echo 'IN CNAME @' | named-rrchecker -p -o origin.test</b></dt> 

</dl> <ul> <li>Valid input with <b>@</b> used as a reference to the specified origin.</li> <li>Output: <b>IN CNAME origin.test.</b></li>
</ul>
<dl> 
<dt><b>echo 'IN CNAME \@' | named-rrchecker -p -o origin.test</b></dt> 

</dl> <ul> <li>Valid input with a literal <b>@</b> character (escaped).</li> <li>Output: <b>IN CNAME \@.origin.test.</b></li>
</ul>
<dl> 
<dt><b>echo 'IN CNAME prefix.@' | named-rrchecker -p -o origin.test</b></dt> 

</dl> <ul> <li>Valid input with <b>@</b> used as a reference to the specifed origin.</li> <li>Output: <b>IN CNAME prefix.\@.origin.test.</b></li> <li><b>@</b> has special meaning only if it is free-standing.</li>
</ul>
<dl> 
<dt><b>echo 'IN A 192.0.2.1; comment' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid input with a trailing comment. Note the lack of whitespace before the start of the comment.</li> <li>Output: <b>IN A 192.0.2.1</b></li>
</ul>
<p>For multi-line examples see the next section.</p> <h3>Multi-token records</h3> <dl> 
<dt><b>echo -e 'IN TXT two words \n' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid TXT RR with two unquoted words and trailing whitespace.</li> <li>Output: <b>IN TXT &quot;two&quot; &quot;words&quot;</b></li> <li>Two unquoted words in the input are treated as two <i>&lt;character-string&gt;</i>s per <b>RFC 1035 Section 3.3.14</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html#section-3.3.14&gt;.</li> <li>Trailing whitespace is omitted from the last <i>&lt;character-string&gt;</i>.</li>
</ul>
<dl> 
<dt><b>echo -e 'IN TXT &quot;two words&quot; \n' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid TXT RR with one <i>character-string</i> and trailing whitespace.</li> <li>Output: <b>IN TXT &quot;two words&quot;</b></li>
</ul>
<dl> 
<dt><b>echo -e 'IN TXT &quot;problematic newline\n&quot;' | named-rrchecker -p</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Invalid input - the closing <b>&quot;</b> is not detected before the end of the line.</dd>
</dl>
<dl> 
<dt><b>echo 'IN TXT &quot;with newline\010&quot;' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid input with an escaped newline character inside <i>character-string</i>.</li> <li>Output: <b>IN TXT &quot;with newline\010&quot;</b></li>
</ul>
<dl> 
<dt><b>echo -e 'IN TXT ( two\nwords )' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid multi-line input with line continuation allowed inside optional parentheses in the RDATA field.</li> <li>Output: <b>IN TXT &quot;two&quot; &quot;words&quot;</b></li>
</ul>
<dl> 
<dt><b>echo -e 'IN TXT ( two\nwords ; misplaced comment )' | named-rrchecker -p</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Invalid input - comments, starting with &quot;;&quot;, are ignored by the parser, so the closing parenthesis should be before the semicolon.</dd>
</dl>
<dl> 
<dt><b>echo -e 'IN TXT ( two\nwords ; a working comment\n )' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid input - the comment is terminated with a newline.</li> <li>Output: <b>IN TXT &quot;two&quot; &quot;words&quot;</b></li>
</ul>
<dl> 
<dt><b>echo 'IN HTTPS 1 . alpn=&quot;h2,h3&quot;' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid HTTPS record</li> <li>Output: <b>IN HTTPS 1 . alpn=&quot;h2,h3&quot;</b></li>
</ul>
<dl> 
<dt><b>echo -e 'IN HTTPS ( 1 \n . \n alpn=&quot;dot&quot;)port=853' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid HTTPS record with individual sub-fields split across multiple lines using <b>RFC 1035 Section 5.1</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html#section-5.1&gt; parentheses syntax to group data that crosses a line boundary.</li> <li>Note the missing whitespace between the closing parenthesis and adjacent tokens.</li> <li>Output: <b>IN HTTPS 1 . alpn=&quot;dot&quot; port=853</b></li>
</ul>
<h3>Unknown type handling</h3> <dl> 
<dt><b>echo 'IN A 192.0.2.1' | named-rrchecker -u</b></dt> 

</dl> <ul> <li>Valid input in <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt; format.</li> <li>Output in <b>RFC 3957</b> &lt;https://datatracker.ietf.org/doc/html/rfc3957.html&gt; format: <b>CLASS1 TYPE1 \# 4 C0000201</b></li>
</ul>
<dl> 
<dt><b>echo 'CLASS1 TYPE1 \# 4 C0000201' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid input in <b>RFC 3597</b> &lt;https://datatracker.ietf.org/doc/html/rfc3597.html&gt; format.</li> <li>Output in <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt; format: <b>IN A 192.0.2.1</b></li>
</ul>
<dl> 
<dt><b>echo 'IN A \# 4 C0000201' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid input with class and type in <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt; format and rdata in <b>RFC 3597</b> &lt;https://datatracker.ietf.org/doc/html/rfc3597.html&gt; format.</li> <li>Output in <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt; format: <b>IN A 192.0.2.1</b></li>
</ul>
<dl> 
<dt><b>echo 'IN HTTPS 1 . key3=\001\000' | named-rrchecker -p</b></dt> 

</dl> <ul> <li>Valid input with <b>RFC 9460</b> &lt;https://datatracker.ietf.org/doc/html/rfc9460.html&gt; syntax for an unknown <i>key3</i> field. Syntax <b>\001\000</b> produces two octets with values 1 and 0, respectively.</li> <li>Output: <b>IN HTTPS 1 . port=256</b></li> <li><i>key3</i> matches the standardized key name <i>port</i>.</li> <li>Octets 1 and 0 were decoded as integer values in big-endian encoding.</li>
</ul>
<dl> 
<dt><b>echo 'IN HTTPS 1 . key3=\001' | named-rrchecker -p</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Invalid input - the length of the value for <i>key3</i> (i.e. port) does not match the known standard format for that parameter in the SVCB RRTYPE.</dd>
</dl>
<dl> 
<dt><b>echo 'IN HTTPS 1 . port=\001\000' | named-rrchecker -p</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Invalid input - the key <i>port</i>, when specified using its standard mnemonic name, <b>must</b> use standard key-specific syntax.</dd>
</dl>
<h3>Meta values</h3> <dl> 
<dt><b>echo 'IN AXFR' | named-rrchecker</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Invalid input - AXFR is a meta type, not a genuine RRTYPE.</dd>
</dl>
<dl> 
<dt><b>echo 'ANY A 192.0.2.1' | named-rrchecker</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Invalid input - ANY is meta class, not a true class.</dd>
</dl>
<dl> 
<dt><b>echo 'A 192.0.2.1' | named-rrchecker</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Invalid input - the class field is missing, so the parser would try and fail to interpret the RRTYPE A as the class.</dd>
</dl>
<h2>RETURN CODES</h2> <dl> 
<dt><b>0</b></dt> 
<dd>The whole input was parsed as one syntactically valid resource record.</dd> 
<dt><b>1</b></dt> 
<dd>The input is not a syntactically valid resource record, or the given type is not supported, or either/both class and type are meta-values, which should not appear in zone files.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>RFC 1034</b> &lt;https://datatracker.ietf.org/doc/html/rfc1034.html&gt;, <b>RFC 1035</b> &lt;https://datatracker.ietf.org/doc/html/rfc1035.html&gt;, <b>RFC 3957</b> &lt;https://datatracker.ietf.org/doc/html/rfc3957.html&gt;, <b><a href="/docs/linux/man/8-named/">named</a>(8)</b>.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
