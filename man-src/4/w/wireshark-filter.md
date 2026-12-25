---
title: "wireshark-filter(4)"
name: "wireshark-filter"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wireshark-filter/"
description: "wireshark-filter – Wireshark display filter syntax and reference"
---

<p>wireshark-filter – Wireshark display filter syntax and reference</p> <h2>SYNOPSIS</h2>
<p>wireshark [other options] [ -Y "display filter expression" | --display-filter "display filter expression" ]</p><p>tshark [other options] [ -Y "display filter expression" | --display-filter "display filter expression" ]</p><h2>DESCRIPTION</h2>
<p><b>Wireshark</b> and <b>TShark</b> share a powerful filter engine that helps remove the noise from a packet trace and lets you see only the packets that interest you. If a packet meets the requirements expressed in your filter, then it is displayed in the list of packets. Display filters let you compare the fields within a protocol against a specific value, compare fields against fields, and check the existence of specified fields or protocols.</p>
<p>Filters are also used by other features such as statistics generation and packet list colorization (the latter is only available to <b>Wireshark</b>). This manual page describes their syntax. A comprehensive reference of filter fields can be found within Wireshark and in the display filter reference at <i></i> &lt;https://www.wireshark.org/docs/dfref/&gt;.</p> <h2>FILTER SYNTAX</h2> <h3>Check whether a field or protocol exists</h3>
<p>The simplest filter allows you to check for the existence of a protocol or field. If you want to see all packets which contain the IP protocol, the filter would be &quot;ip&quot; (without the quotation marks). To see all packets that contain a Token-Ring RIF field, use &quot;tr.rif&quot;.</p>
<p>Whenever a protocol or field appears as the argument of a function in a filter, an exists operator for that protocol or field implicitly appears.</p> <h3>Values and operators</h3>
<p>Each field has a value, and that value can be used in operations with comparable values (which may be literals, other fields, or function results). The value of a field is not necessarily what appears in the <b>Wireshark</b> display or <b>TShark</b> output. For example, a protocol is semantically equivalent to the sequence of bytes that it spans, not its displayed text in the protocol tree.</p> <h3>Comparison operators</h3>
<p>The comparison operators can be expressed either through English-like abbreviations or through C-like symbols:</p>
 <pre>eq, ==    Equal
ne, !=    Not Equal
gt, &gt;     Greater Than
lt,      Less Than
ge, =    Greater than or Equal to
le, &lt;=    Less than or Equal to</pre> <p>The ordering depends on the value type in the usual way (e.g., lexicographic for strings and arithmetic for integers.) A field may appear more than once in a given frame. In that case equality can be strict (all fields must match the condition) or not (any field must match the condition). The inequality is the logical negation of equality. The following table contains all equality operators, their aliases and meaning:</p>
 <pre>eq, any_eq, ==    Any field must be equal
ne, all_ne, !=    All fields must be not equal
    all_eq, ===   All fields must be equal
    any_ne, !==   Any fields must be not equal</pre> <p>The operators &quot;any&quot; or &quot;all&quot; can be used with any comparison operator to make the test match any or all fields:</p>
 <pre>all tcp.port &gt; 1024</pre>  <pre>any ip.addr != 1.1.1.1</pre> <p>The &quot;any&quot; and &quot;all&quot; modifiers take precedence over comparison operators such as &quot;===&quot; and &quot;any_eq&quot;.</p> <h3>Search and match operators</h3>
<p>Additional operators exist expressed only in English, not C-like syntax:</p>
 <pre>contains     Does the protocol, field or slice contain a value
matches, ~   Does the string match the given case-insensitive
             Perl-compatible regular expression</pre> <p>The &quot;contains&quot; operator allows a filter to search for a sequence of characters, expressed as a string, or bytes, expressed as a byte array. The type of the left hand side of the &quot;contains&quot; operator must be comparable to that of the right hand side after any implicit or explicit conversions.</p>
<p>For example, to search for a given HTTP URL in a capture, the following filter can be used:</p>
 <pre>http contains &quot;https://www.wireshark.org&quot;</pre> <p>The &quot;contains&quot; operator cannot be used on atomic fields, such as numbers or IP addresses.</p>
<p>The &quot;matches&quot; or &quot;~&quot; operator allows a filter to apply to a specified Perl-compatible regular expression (PCRE2). The regular expression must be a double quoted string. The left hand side of the &quot;matches&quot; operator must be a string, which can be a non-stringlike field implicitly or explicitly converted to a string. Matches are case-insensitive by default. For example, to search for a given WAP WSP User-Agent, you can write:</p>
 <pre>wsp.header.user_agent matches &quot;cldc&quot;</pre> <p>This would match &quot;cldc&quot;, &quot;CLDC&quot;, &quot;cLdC&quot; or any other combination of upper and lower case letters.</p>
<p>You can force case sensitivity using</p>
 <pre>wsp.header.user_agent matches &quot;(?-i)cldc&quot;</pre> <p>This is an example of PCRE2’s <b>(?</b>option<b>)</b> construct. <b>(?-i)</b> performs a case-sensitive pattern match but other options can be specified as well. More information can be found in the <a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a>(3)|https://www.pcre.org/current/doc/html/pcre2pattern.html man page.</p> <h3>Functions</h3>
<p>The filter language has the following functions:</p>
 <pre>upper(string-field) - converts a string field to uppercase
lower(string-field) - converts a string field to lowercase
len(field)          - returns the byte length of a string or bytes field
count(field)        - returns the number of field occurrences in a frame
string(field)       - converts a non-string field to string
vals(field)         - converts a field value to its value string
dec(field)          - converts an unsigned integer to a decimal string
hex(field)          - converts an unsigned integer to a hexadecimal string
float(field)        - converts a field to single precision floating point
double(field)       - converts a field to double precision floating point
max(f1,...,fn)      - return the maximum value
min(f1,...,fn)      - return the minimum value
abs(field)          - return the absolute value of numeric fields</pre> <p>upper() and lower() are useful for performing case-insensitive string comparisons. For example:</p>
 <pre>upper(ncp.nds_stream_name) contains &quot;MACRO&quot;
lower(mount.dump.hostname) == &quot;angel&quot;</pre> <p>string() converts a field value to a string, suitable for use with operators like &quot;matches&quot; or &quot;contains&quot;. Integer fields are converted to their decimal representation. It can be used with IP/Ethernet addresses (as well as others), but not with string or byte fields. For example:</p>
 <pre>string(frame.number) matches &quot;[13579]$&quot;</pre> <p>gives you all the odd packets. Note that the &quot;matches&quot; operator implicitly converts types of their value string representation; to match against the decimal representation of an integer field use string().</p>
<p>vals() converts an integer or boolean field value to a string using the field’s associated value string, if it has one. This produces strings similar to those seen in custom columns. The resultant string can also be used with other operators. E.g.:</p>
 <pre>vals(pfcp.msg_type) contains &quot;Request&quot;</pre> <p>would match all packets which have a PFCP request, even if that request is not matched with a response.</p>
<p>dec() and hex() convert unsigned integer fields to decimal or hexadecimal representation. Currently dec() and string() give same result for an unsigned integer, but it is possible that in the future string() will use the native base of the field.</p>
<p>max() and min() take any number of arguments and returns one value, respectively the largest/smallest. The arguments must all have the same type.</p>
<p>There is also a set of functions to test IP addresses:</p>
 <pre>ip_special_name(ip)       - Returns the IP special-purpose block name as a string
ip_special_mask(ip)       - Returns the IP special-purpose block flags as a mask. The bits are:
                                4 3 2 1 0
                                ---------
                                S D F G R
                            S = Source, D = Destination, F = Forwardable, G = Globally-reachable, R = Reserved-by-protocol</pre>  <pre>ip_linklocal(ip)          - true if the IPv4 or IPv6 address is link-local
ip_multicast(ip)          - true if the IPv4 or IPv6 address is multicast
ip_rfc1918(ipv4)          - true if the IPv4 address is private-use (from the allocation in RFC 1918)
ip_ula(ipv6)              - true if the IPv6 address is unique-local (ULA) as in RFC 4193</pre> <h3>Macros</h3>
<p>It is possible to define display filter macros. Macro are names that are replaced with the associated expression, possibly performing argument substitution. Macro expansions are purely textual replacements and performed recursively before compilation. They allow replacing long and often used expressions with easy to use names.</p>
<p>Macros are defined using the GUI or directly in the &quot;dmacros&quot; configuration file. For example the definition</p>
 <pre>&quot;addplusone&quot; {$1 + $2 + 1}</pre> <p>creates a macro called addplusone that takes two arguments and expands to the given expression. Arguments in the replacement expression are given using the dollar sign.</p>
<p>Macros are invoked like function but preceded with a dollar sign (sometimes also called a sigil):</p>
 <pre>$addplusone(udp.src_port,udp.dst_port)</pre> <p>results in the expression</p>
 <pre>{udp.src_port + udp.dst_port + 1}</pre> <p>after argument substitution. There is an older alternative notation to invoke macros:</p>
 <pre>${addplusone:udp.src_port;udp.dst_port}</pre> <p>or</p>
 <pre>${addplusone;udp.src_port;udp.dst_port}</pre> <p>Both forms are equivalent and can be used interchangibly as a matter of preference.</p> <h3>Protocol field types</h3>
<p>Each protocol field is typed. The types are:</p>
 <pre>ASN.1 object identifier, plain or relative
AX.25 address
Boolean
Byte sequence
Character string
Character, 1 byte
Date and time
Ethernet or other MAC address
EUI64 address
Fibre Channel WWN
Floating point, single or double precision
Frame number
Globally Unique Identifier
IEEE-11073 floating point, 16 or 32 bits
IPv4 address
IPv6 address
IPX network number
Label
OSI System-ID
Protocol
Signed integer, 1, 2, 3, 4, or 8 bytes
Time offset
Unsigned integer, 1, 2, 3, 4, or 8 bytes
VINES address</pre> <p>An integer may be expressed in decimal, octal, hexadecimal or binary notation, or as a C-style character constant. The following seven display filters are equivalent:</p>
 <pre>frame.len &gt; 10
frame.len &gt; 012
frame.len &gt; 0xa
frame.len &gt; 0b1010
frame.len &gt; '\n'
frame.len &gt; '\x0a'
frame.len &gt; '\012'</pre> <p>Boolean values are either true or false. In a display filter expression testing the value of a Boolean field, true is expressed as the word true (case-insensitive) or any non-zero number. False is expressed as false (case-insensitive) or the number zero. For example, a token-ring packet’s source route field is Boolean. To find any source-routed packets, a display filter would be any of the following:</p>
 <pre>tr.sr == 1
tr.sr == true
tr.sr == TRUE</pre> <p>Non source-routed packets can be found with:</p>
 <pre>tr.sr == 0
tr.sr == false
tr.sr == FALSE</pre> <p>Ethernet addresses and byte arrays are represented by hex digits. The hex digits may be separated by colons, periods, or hyphens:</p>
 <pre>eth.dst eq ff:ff:ff:ff:ff:ff
aim.data == 0.1.0.d
fddi.src == aa-aa-aa-aa-aa-aa
echo.data == 7a</pre> <p>IPv4 addresses can be represented in either dotted decimal notation or by using the hostname:</p>
 <pre>ip.src == 192.168.1.1
ip.dst eq www.mit.edu</pre> <p>IPv4 addresses can be compared with the same logical relations as numbers: eq, ne, gt, ge, lt, and le. The IPv4 address is stored in host order, so you do not have to worry about the endianness of an IPv4 address when using it in a display filter.</p>
<p>Classless Inter-Domain Routing (CIDR) notation can be used to test if an IPv4 address is in a certain subnet. For example, this display filter will find all packets in the 129.111 network:</p>
 <pre>ip.addr == 129.111.0.0/16</pre> <p>Remember, the number after the slash represents the number of bits used to represent the network. CIDR notation can also be used with hostnames, as in this example of finding IP addresses on the same network as 'sneezy' (requires that 'sneezy' resolve to an IP address for filter to be valid):</p>
 <pre>ip.addr eq sneezy/24</pre> <p>The CIDR notation can only be used on IP addresses or hostnames, not in variable names. So, a display filter like &quot;ip.src/24 == ip.dst/24&quot; is not valid (yet).</p>
<p>Transaction and other IDs are often represented by unsigned 16 or 32 bit integers and formatted as a hexadecimal string with &quot;0x&quot; prefix:</p>
 <pre>(dhcp.id == 0xfe089c15) || (ip.id == 0x0373)</pre> <p>Strings are enclosed in double quotes:</p>
 <pre>http.request.method == &quot;POST&quot;</pre> <p>Inside double quotes, you may use a backslash to embed a double quote or an arbitrary byte represented in either octal or hexadecimal.</p>
 <pre>browser.comment == &quot;An embedded \&quot; double-quote&quot;</pre> <p>Use of hexadecimal to look for &quot;HEAD&quot;:</p>
 <pre>http.request.method == &quot;\x48EAD&quot;</pre> <p>Use of octal to look for &quot;HEAD&quot;:</p>
 <pre>http.request.method == &quot;\110EAD&quot;</pre> <p>This means that you must escape backslashes with backslashes inside double quotes.</p>
 <pre>smb.path contains &quot;\\\\SERVER\\SHARE&quot;</pre> <p>looks for \\SERVER\SHARE in &quot;smb.path&quot;. This may be more conveniently written as</p>
 <pre>smb.path contains r&quot;\\SERVER\SHARE&quot;</pre> <p>String literals prefixed with 'r' are called &quot;raw strings&quot;. Such strings treat backslash as a literal character. Double quotes may still be escaped with backslash but note that backslashes are always preserved in the result.</p>
<p>The following table lists all escape sequences supported with strings and character constants:</p>
 <pre>\'          single quote
\&quot;          double quote
\\          backslash
\a          audible bell
\b          backspace
\f          form feed
\n          line feed
\r          carriage return
\t          horizontal tab
\v          vertical tab
\NNN        arbitrary octal value
\xNN        arbitrary hexadecimal value
\uNNNN      Unicode codepoint U+NNNN
\UNNNNNNNN  Unicode codepoint U+NNNNNNNN</pre> <p>Date and time values can be given in ISO 8601 format or using a legacy month-year-time format:</p>
 <pre>&quot;2020-07-04T12:34:56&quot;
&quot;Sep 26, 2004 23:18:04.954975&quot;</pre> <p>The 'T' separator in ISO 8601 can be omitted. The timezone can be given as &quot;Z&quot; or an offset from UTC.</p>
<p>When not using ISO 8601 the timezone can be given as the strings &quot;UTC&quot;, &quot;GMT&quot; or &quot;UT&quot; for UTC or also given as an offset from UTC, plus some North American and Nautical/Military designations (<i>see the specification for %z in <a href="/docs/linux/man/3-strptime/">strptime</a>(3)</i> &lt;https://man.netbsd.org/strptime.3&gt;). Note that arbitrary timezone names are not supported however.</p>
<p>If the timezone is omitted then date and time values are interpreted as local time.</p> <h3>The slice operator</h3>
<p>You can take a slice of a field if the field base type is a text string or a byte array (the base type of most network address fields is bytes). For example, you can filter on the vendor portion of an ethernet address (the first three bytes) like this:</p>
 <pre>eth.src[0:3] == 00:00:83</pre> <p>Another example is:</p>
 <pre>http.content_type[0:4] == &quot;text&quot;</pre> <p>You can use the slice operator on a protocol name, too. The &quot;frame&quot; protocol can be useful, encompassing all the data captured by <b>Wireshark</b> or <b>TShark</b>.</p>
 <pre>token[0:5] ne 0.0.0.1.1
llc[0] eq aa
frame[100-199] contains &quot;wireshark&quot;</pre> <p>The following syntax governs slices:</p>
 <pre>[i:j]    i = start_offset, j = length
[i-j]    i = start_offset, j = end_offset, inclusive.
[i]      i = start_offset, length = 1
[:j]     start_offset = 0, length = j
[i:]     start_offset = i, end_offset = end_of_field</pre> <p>Slice indexes are zero-based. Offsets can be negative, in which case they indicate the offset from the <b>end</b> of the field. The last byte of the field is at offset -1, the last but one byte is at offset -2, and so on. Here’s how to check the last four bytes of a frame:</p>
 <pre>frame[-4:4] == 0.1.2.3</pre> <p>or</p>
 <pre>frame[-4:] == 0.1.2.3</pre> <p>As mentioned above the slice operator can be used on string and byte fields and will respectively produce string or byte slices. String slices are indexed on UTF-8 codepoint boundaries (i.e: internationalized characters), so the following comparison is true:</p>
 <pre>&quot;touché&quot;[5] == &quot;é&quot;</pre> <p>The example above generates an error because the compiler rejects constant expressions but is otherwise syntactically correct and exemplifies the behaviour of string slices.</p>
<p>To obtain a byte slice of the same string the raw (@) operator can be used:</p>
 <pre>@&quot;touché&quot;[5-6] == c3:a9</pre> <p>A slice can always be compared against either a string or a byte sequence.</p>
<p>Slices can be combined. You can concatenate them using the comma operator:</p>
 <pre>ftp[1,3-5,9:] == 01:03:04:05:09:0a:0b</pre> <p>This concatenates offset 1, offsets 3-5, and offset 9 to the end of the ftp data.</p> <h3>The layer operator</h3>
<p>A field can be restricted to a certain layer in the protocol stack using the layer operator (#), followed by a decimal number:</p>
 <pre>ip.addr#2 == 192.168.30.40</pre> <p>matches only the inner (second) layer in the packet. Layers use simple stacking semantics and protocol layers are counted sequentially starting from 1. For example, in a packet that contains two IPv4 headers, the outer (first) source address can be matched with &quot;ip.src#1&quot; and the inner (second) source address can be matched with &quot;ip.src#2&quot;.</p>
<p>For more complicated ranges the same syntax used with slices is valid:</p>
 <pre>tcp.port#[2-4]</pre> <p>means layers number 2, 3 or 4 inclusive. The hash symbol is required to distinguish a layer range from a slice.</p> <h3>The at operator</h3>
<p>By prefixing the field name with an at sign (@) the comparison is done against the raw packet data for the field.</p>
<p>A character string must be decoded from a source encoding during dissection. If there are decoding errors the resulting string will usually contain replacement characters:</p>
 <pre>browser.comment == &quot;string is &amp;#xFFFD;&amp;#xFFFD;&amp;#xFFFD;&amp;#xFFFD;&quot;</pre> <p>The at operator allows testing the raw undecoded data:</p>
 <pre>@browser.comment == 73:74:72:69:6e:67:20:69:73:20:aa:aa:aa:aa</pre> <p>The syntactical rules for a bytes field type apply to the second example.</p> <h3>The membership operator</h3>
<p>A field may be checked for matches against a set of values simply with the membership operator. For instance, you may find traffic on common HTTP/HTTPS ports with the following filter:</p>
 <pre>tcp.port in {80,443,8080}</pre> <p>as opposed to the more verbose:</p>
 <pre>tcp.port == 80 or tcp.port == 443 or tcp.port == 8080</pre> <p>To find HTTP requests using the HEAD or GET methods:</p>
 <pre>http.request.method in {&quot;HEAD&quot;, &quot;GET&quot;}</pre> <p>The set of values can also contain ranges:</p>
 <pre>tcp.port in {443, 4430..4434}
ip.addr in {10.0.0.5 .. 10.0.0.9, 192.168.1.1..192.168.1.9}
frame.time_delta in {10 .. 10.5}</pre> <h3>Implicit type conversions</h3>
<p>When fields which are sequences of bytes, including protocols, are compared with (double quoted) literal strings and raw strings, the literals are converted to their byte representation using the UTF-8 encoding. (To be precise, the original byte sequence is used, not the canonical normalized forms, so the precomposed é (U+00E9) and decomposed é (U+0065 U+0301) can match differently.)</p>
<p>So, for instance, the following filters are equivalent:</p>
 <pre>tcp.payload contains &quot;GET&quot;
tcp.payload contains 47.45.54</pre> <p>As noted above, a slice can also be compared in either way:</p>
 <pre>frame[60:2] gt 50.51
frame[60:2] gt &quot;PQ&quot;</pre> <p>The inverse does not occur; stringlike fields are not implicitly converted to byte arrays. (Some operators allow stringlike fields to be compared with unquoted literals, which are then treated as strings; this is deprecated in general and specifically disallowed by the &quot;matches&quot; operator. Literal strings should be double quoted for clarity.)</p>
<p>A hex integer that is 0xff or less (which means it fits inside one byte) can be implicitly converted to a byte string. This is not allowed for hex integers greater than one byte, because then one would need to specify the endianness of the multi-byte integer. Also, this is not allowed for decimal or octal numbers, since they would be confused with the hex numbers that make up byte string literals. Nevertheless, single-byte hex integers can be convenient:</p>
 <pre>frame[4] == 0xff
frame[1:4] contains 0x02</pre> <p>An integer or boolean field that has a value string can be compared to to one of the strings that corresponds with a value. As with stringlike fields and comparisons, it is possible to perform the comparison with an unquoted literal, though this is deprecated and will not work if the literal contains a space (as with &quot;Modify Bearer Response&quot; above). Double quotes are recommended.</p>
<p>If there is a unique reverse mapping from the string literal into a numeric value, the string is converted into that number and the comparison function is applied using arithmetic rules. If the mapping is not unique, then equality and inequality can be tested, but not the ordered comparisons.</p>
<p>This is in contrast with the string() and vals() functions, which convert the field value to a string and applies string (lexicographic) comparisons, as well as work with all operators that take strings. Therefore the following two filters give the same result:</p>
 <pre>gtpv2.message_type &lt;= 35
gtpv2.message_type &lt;= &quot;Modify Bearer Response&quot;</pre> <p>whereas</p>
 <pre>vals(gtpv2.message_type) &lt;= &quot;Modify Bearer Response&quot;</pre> <p>matches all messages whose value string precedes &quot;Modify Bearer Response&quot; in lexicographical order, and</p>
 <pre>string(gtpv2.message_type) &lt;= &quot;35&quot;</pre> <p>matches all messages such that the message type comes before &quot;35&quot; in lexicographical order, i.e. would also match &quot;170&quot; (the message type for &quot;Release Access Bearers Request.&quot;)</p>
<p>For the &quot;contains&quot; and &quot;matches&quot; operators, which operate on strings (or byte arrays in the case of &quot;contains&quot;), fields on the left hand side are implicitly converted to their value strings for comparison. (To compare a field with a byte array, use the raw/at (@) operator.)</p> <h3>Bitwise operators</h3>
<p>It is also possible to define tests with bitwise operations. Currently the following bitwise operator is supported:</p>
 <pre>bitand, bitwise_and, &amp;        Bitwise AND</pre> <p>The bitwise AND operation allows masking bits and testing to see if one or more bits are set. Bitwise AND operates on integer protocol fields and slices.</p>
<p>When testing for TCP SYN packets, you can write:</p>
 <pre>tcp.flags &amp; 0x02</pre> <p>That expression will match all packets that contain a &quot;tcp.flags&quot; field with the 0x02 bit, i.e. the SYN bit, set.</p>
<p>To match locally administered unicast ethernet addresses you can use:</p>
 <pre>eth.addr[0] &amp; 0x0f == 2</pre> <p>When using slices, the bit mask must be specified as a byte string, and it must have the same number of bytes as the slice itself, as in:</p>
 <pre>ip[42:2] &amp; 40:ff</pre> <h3>Arithmetic operators</h3>
<p>Arithmetic expressions are supported with the usual operators:</p>
 <pre>+   Addition
-   Subtraction
*   Multiplication
/   Division
%   Modulo (integer remainder)</pre> <p>Arithmetic operations can be performed on numeric types. Numeric types are integers, floating point numbers and date and time values.</p>
<p>Date and time values can only be multiplied by integers or floating point numbers (i.e: scalars) and furthermore the scalar multiplier must appear on the right-hand side of the arithmetic operation.</p>
<p>For example it is possible to filter for UDP destination ports greater or equal by one to the source port with the expression:</p>
 <pre>udp.dstport &gt;= udp.srcport + 1</pre> <p>It is possible to group arithmetic expressions using curly brackets (parenthesis will not work for this):</p>
 <pre>tcp.dstport &gt;= 4 * {tcp.srcport + 3}</pre> <p>Do not confuse this usage of curly brackets with set membership.</p>
<p>An unfortunate quirk in the filter syntax is that the subtraction operator must be preceded by a space character, so &quot;A-B&quot; must be written as &quot;A -B&quot; or &quot;A - B&quot;.</p> <h3>Protocol field references</h3>
<p>A variable using a sigil with the form $some.proto.field or ${some.proto.field} is called a field reference. A field reference is a field value read from the currently selected frame in the GUI. This is useful to build dynamic filters such as, frames since the last five minutes to the selected frame:</p>
 <pre>frame.time_relative &gt;= ${frame.time_relative} - 300</pre> <p>or more simply</p>
 <pre>frame.time_relative &gt;= $frame.time_relative - 300</pre> <p>Field references share a similar notation to macros but are distinct syntactical elements in the filter language.</p> <h3>Logical expressions</h3>
<p>Tests can be combined using logical expressions. These too are expressible in C-like syntax or with English-like abbreviations. The following table lists the logical operators from highest to lowest precedence:</p>
 <pre>not, !    Logical NOT   (right-associative)
and, &amp;&amp;   Logical AND   (left-associative)
xor, ^^   Logical XOR   (left-associative)
or,  ||   Logical OR    (left-associative)</pre> <p>The evaluation is always performed left to right. Expressions can be grouped by parentheses as well. The expression &quot;A and B or not C or D and not E or F&quot; is read:</p>
 <pre>(A and B) or (not C) or (D and (not E)) or F</pre> <p>It’s usually better to be explicit about grouping using parenthesis. The following are all valid display filter expressions:</p>
 <pre>tcp.port == 80 and ip.src == 192.168.2.1
not llc
http and frame[100-199] contains &quot;wireshark&quot;
(ipx.src.net == 0xbad &amp;&amp; ipx.src.node == 0.0.0.0.0.1) || ip</pre> <p>Remember that whenever a protocol or field name occurs in an expression, the &quot;exists&quot; operator is implicitly called. The &quot;exists&quot; operator has the highest priority. This means that the first filter expression must be read as &quot;show me the packets for which tcp.port exists and equals 80, and ip.src exists and equals 192.168.2.1&quot;. The second filter expression means &quot;show me the packets where not exists llc&quot;, or in other words &quot;where llc does not exist&quot; and hence will match all packets that do not contain the llc protocol. The third filter expression includes the constraint that offset 199 in the frame exists, in other words the length of the frame is at least 200.</p>
<p>Because each comparison has an implicit exists test for field values care must be taken when using the display filter to remove noise from the packet trace. If, for example, you want to filter out all IP multicast packets to address 224.1.2.3, then using:</p>
 <pre>ip.dst ne 224.1.2.3</pre> <p>may be too restrictive. This is the same as writing:</p>
 <pre>ip.dst and ip.dst ne 224.1.2.3</pre> <p>The filter selects only frames that have the &quot;ip.dst&quot; field. Any other frames, including all non-IP packets, will not be displayed. To display the non-IP packets as well, you can use one of the following two expressions:</p>
 <pre>not ip.dst or ip.dst ne 224.1.2.3
not ip.dst eq 224.1.2.3</pre> <p>The first filter uses &quot;not ip.dst&quot; to include all non-IP packets and then lets &quot;ip.dst ne 224.1.2.3&quot; filter out the unwanted IP packets. The second filter also negates the implicit existence test and so is a shorter way to write the first.</p> <h2>FILTER FIELD REFERENCE</h2>
<p>The entire list of display filters is too large to list here. You can can find references and examples at the following locations:</p>

<p>•The online Display Filter Reference: <i></i> &lt;https://www.wireshark.org/docs/dfref/&gt;</p>

<p>•<i>View:Internals:Supported Protocols</i> in Wireshark</p>

<p>•tshark -G fields on the command line</p>

<p>•The Wireshark wiki: <i></i> &lt;https://wiki.wireshark.org/DisplayFilters&gt;</p> <h2>NOTES</h2>
<p>The <b><a href="/docs/linux/man/4-wireshark-filter/">wireshark-filter</a>(4)</b> manpage is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>Regular expressions in the &quot;matches&quot; operator are provided by the PCRE2 library. See <i></i> &lt;https://www.pcre.org/&gt; for more information.</p>
<p>This manpage does not describe the capture filter syntax, which is different. See the manual page of <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or, if that doesn’t exist, <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8), or, if that doesn’t exist, <i></i> &lt;https://wiki.wireshark.org/CaptureFilters&gt; for a description of capture filters.</p>
<p>Display Filters are also described in the <i>Wireshark User’s Guide</i> &lt;https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-editcap/">editcap</a>(1), pcap(3), <a href="/docs/linux/man/7-pcap-filter/">pcap-filter</a>(7) or <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) if it doesn’t exist.</p> <h2>AUTHORS</h2>
<p>See the list of authors in the <b>Wireshark</b> man page for a list of authors of that code.</p>
