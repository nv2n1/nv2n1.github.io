---

title: "inet_net_ntop(3)"
name: "inet_net_ntop"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inet_net_ntop/"
description: "inet_net_pton, inet_net_ntop – Internet network number conversion"
---

<p>inet_net_pton, inet_net_ntop – Internet network number conversion</p> <h2>LIBRARY</h2>
<p>Resolver library (<i>libresolv</i>, <i>-lresolv</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;arpa/inet.h&gt;
int inet_net_pton(size_t nsize;
                  int af, const char *pres,
                  void netp[nsize], size_t nsize);
char *inet_net_ntop(int bits, size_t psize;
                  int af,
                  const void netp[(bits - CHAR_BIT + 1) / CHAR_BIT],
                  int bits,
                  char pres[psize], size_t psize);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>inet_net_pton(), inet_net_ntop():</p><pre><code>    Since glibc 2.20:
        _DEFAULT_SOURCE
    Before glibc 2.20:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions convert network numbers between presentation (i.e., printable) format and network (i.e., binary) format.</p>
<p>For both functions, <i>af</i> specifies the address family for the conversion; the only supported value is <b>AF_INET</b>.</p> <h3>inet_net_pton()</h3>
<p>The <b>inet_net_pton</b>() function converts <i>pres</i>, a null-terminated string containing an Internet network number in presentation format to network format. The result of the conversion, which is in network byte order, is placed in the buffer pointed to by <i>netp</i>. (The <i>netp</i> argument typically points to an <i>in_addr</i> structure.) The <i>nsize</i> argument specifies the number of bytes available in <i>netp</i>.</p>
<p>On success, <b>inet_net_pton</b>() returns the number of bits in the network number field of the result placed in <i>netp</i>. For a discussion of the input presentation format and the return value, see NOTES.</p>
<p><i>Note</i>: the buffer pointed to by <i>netp</i> should be zeroed out before calling <b>inet_net_pton</b>(), since the call writes only as many bytes as are required for the network number (or as are explicitly specified by <i>pres</i>), which may be less than the number of bytes in a complete network address.</p> <h3>inet_net_ntop()</h3>
<p>The <b>inet_net_ntop</b>() function converts the network number in the buffer pointed to by <i>netp</i> to presentation format; <i>*netp</i> is interpreted as a value in network byte order. The <i>bits</i> argument specifies the number of bits in the network number in <i>*netp</i>.</p>
<p>The null-terminated presentation-format string is placed in the buffer pointed to by <i>pres</i>. The <i>psize</i> argument specifies the number of bytes available in <i>pres</i>. The presentation string is in CIDR format: a dotted-decimal number representing the network address, followed by a slash, and the size of the network number in bits.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>inet_net_pton</b>() returns the number of bits in the network number. On error, it returns -1, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>inet_net_ntop</b>() returns <i>pres</i>. On error, it returns NULL, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd><i>af</i> specified a value other than <b>AF_INET</b>.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>The size of the output buffer was insufficient.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>(<b>inet_net_pton</b>()) <i>pres</i> was not in correct presentation format.</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>NOTES</h2> <h3>Input presentation format for inet_net_pton()</h3>
<p>The network number may be specified either as a hexadecimal value or in dotted-decimal notation.</p>
<p>Hexadecimal values are indicated by an initial &quot;0x&quot; or &quot;0X&quot;. The hexadecimal digits populate the nibbles (half octets) of the network number from left to right in network byte order.</p>
<p>In dotted-decimal notation, up to four octets are specified, as decimal numbers separated by dots. Thus, any of the following forms are accepted:</p>

<pre>a.b.c.d
a.b.c
a.b
a
</pre><p>Each part is a number in the range 0 to 255 that populates one byte of the resulting network number, going from left to right, in network-byte (big endian) order. Where a part is omitted, the resulting byte in the network number is zero.</p>
<p>For either hexadecimal or dotted-decimal format, the network number can optionally be followed by a slash and a number in the range 0 to 32, which specifies the size of the network number in bits.</p> <h3>Return value of inet_net_pton()</h3>
<p>The return value of <b>inet_net_pton</b>() is the number of bits in the network number field. If the input presentation string terminates with a slash and an explicit size value, then that size becomes the return value of <b>inet_net_pton</b>(). Otherwise, the return value, <i>bits</i>, is inferred as follows:</p>
<dl> 
<dt>•</dt> 
<dd>If the most significant byte of the network number is greater than or equal to 240, then <i>bits</i> is 32.</dd> 
<dt>•</dt> 
<dd>Otherwise, if the most significant byte of the network number is greater than or equal to 224, then <i>bits</i> is 4.</dd> 
<dt>•</dt> 
<dd>Otherwise, if the most significant byte of the network number is greater than or equal to 192, then <i>bits</i> is 24.</dd> 
<dt>•</dt> 
<dd>Otherwise, if the most significant byte of the network number is greater than or equal to 128, then <i>bits</i> is 16.</dd> 
<dt>•</dt> 
<dd>Otherwise, <i>bits</i> is 8.</dd>
</dl>
<p>If the resulting <i>bits</i> value from the above steps is greater than or equal to 8, but the number of octets specified in the network number exceed <i>bits/8</i>, then <i>bits</i> is set to 8 times the number of octets actually specified.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>inet_net_pton</b>() and <b>inet_net_ntop</b>(). It uses <b>inet_net_pton</b>() to convert the presentation format network address provided in its first command-line argument to binary form, displays the return value from <b>inet_net_pton</b>(). It then uses <b>inet_net_ntop</b>() to convert the binary form back to presentation format, and displays the resulting string.</p>
<p>In order to demonstrate that <b>inet_net_pton</b>() may not write to all bytes of its <i>netp</i> argument, the program allows an optional second command-line argument, a number used to initialize the buffer before <b>inet_net_pton</b>() is called. As its final line of output, the program displays all of the bytes of the buffer returned by <b>inet_net_pton</b>() allowing the user to see which bytes have not been touched by <b>inet_net_pton</b>().</p>
<p>An example run, showing that <b>inet_net_pton</b>() infers the number of bits in the network number:</p>

<pre>$<b> ./a.out 193.168</b>;
inet_net_pton() returned: 24
inet_net_ntop() yielded:  193.168.0/24
Raw address:              c1a80000
</pre><p>Demonstrate that <b>inet_net_pton</b>() does not zero out unused bytes in its result buffer:</p>

<pre>$<b> ./a.out 193.168 0xffffffff</b>;
inet_net_pton() returned: 24
inet_net_ntop() yielded:  193.168.0/24
Raw address:              c1a800ff
</pre><p>Demonstrate that <b>inet_net_pton</b>() will widen the inferred size of the network number, if the supplied number of bytes in the presentation string exceeds the inferred value:</p>

<pre>$<b> ./a.out 193.168.1.128</b>;
inet_net_pton() returned: 32
inet_net_ntop() yielded:  193.168.1.128/32
Raw address:              c1a80180
</pre><p>Explicitly specifying the size of the network number overrides any inference about its size (but any extra bytes that are explicitly specified will still be used by <b>inet_net_pton</b>(): to populate the result buffer):</p>

<pre>$<b> ./a.out 193.168.1.128/24</b>;
inet_net_pton() returned: 24
inet_net_ntop() yielded:  193.168.1/24
Raw address:              c1a80180
</pre><h3>Program source</h3>
<pre>/* Link with &quot;-lresolv&quot; */
#include &lt;arpa/inet.h&gt;
#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    char buf[100];
    struct in_addr addr;
    int bits;
    if (argc &lt; 2) {
        fprintf(stderr,
                &quot;Usage: %s presentation-form [addr-init-value]\n&quot;,
                argv[0]);
        exit(EXIT_FAILURE);
    }
    /* If argv[2] is supplied (a numeric value), use it to initialize
       the output buffer given to inet_net_pton(), so that we can see
       that inet_net_pton() initializes only those bytes needed for
       the network number.  If argv[2] is not supplied, then initialize
       the buffer to zero (as is recommended practice).  */
    addr.s_addr = (argc &gt; 2) ? strtod(argv[2], NULL) : 0;
    /* Convert presentation network number in argv[1] to binary.  */
    bits = inet_net_pton(AF_INET, argv[1], &amp;addr, sizeof(addr));
    if (bits == -1)
        err(EXIT_FAILURE, &quot;inet_net_ntop&quot;);
    printf(&quot;inet_net_pton() returned: %d\n&quot;, bits);
    /* Convert binary format back to presentation, using 'bits'
       returned by inet_net_pton().  */
    if (inet_net_ntop(AF_INET, &amp;addr, bits, buf, sizeof(buf)) == NULL)
        err(EXIT_FAILURE, &quot;inet_net_ntop&quot;);
    printf(&quot;inet_net_ntop() yielded:  %s\n&quot;, buf);
    /* Display 'addr' in raw form (in network byte order), so we can
       see bytes not displayed by inet_net_ntop(); some of those bytes
       may not have been touched by inet_net_ntop(), and so will still
       have any initial value that was specified in argv[2].  */
    printf(&quot;Raw address:              %x\n&quot;, htonl(addr.s_addr));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-inet/">inet</a></b>(3), <b><a href="/docs/linux/man/5-networks/">networks</a></b>(5)</p>
