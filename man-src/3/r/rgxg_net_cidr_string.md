---
title: "rgxg_net_cidr_string(3)"
name: "rgxg_net_cidr_string"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rgxg_net_cidr_string/"
description: "rgxg_net_cidr_string, rgxg_net_cidr_ipv4, rgxg_net_cidr_ipv6 – create regex that matches all addresses of the given CIDR block"
---

<p>rgxg_net_cidr_string, rgxg_net_cidr_ipv4, rgxg_net_cidr_ipv6 – create regex that matches all addresses of the given CIDR block</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rgxg/net.h&gt;
int rgxg_net_cidr_string (const char *cidr, char **endptr, char *regex,
rgxg_options_t options);
int rgxg_net_cidr_ipv4 (const rgxg_ipv4_t *address, int prefix, char *regex,
rgxg_options_t options);
int rgxg_net_cidr_ipv6 (const rgxg_ipv6_t *address, int prefix, char *regex,
rgxg_options_t options);</code></pre><h2>DESCRIPTION</h2>
<p><b>rgxg_net_cidr_string</b>() generates the (extended) regular expression that matches all addresses of the CIDR block given as string in <i>cidr</i> (e.g. &quot;192.168.0.0/24&quot; or &quot;2001:db8:aaaa::/64&quot;). <i>cidr</i> must be valid and not NULL.</p>
<p>If <i>endptr</i> is not NULL, <b>rgxg_net_cidr_string</b>() stores on success the address of the first character which is not part of the CIDR block in <i>*endptr</i>. If there is no error and <i>**endptr</i> is '\0', then the entire string has been parsed. The <i>*endptr</i> values in case of an error are described in the <b>ERRORS</b> section below.</p>
<p><b>rgxg_net_cidr_ipv4</b>() and <b>rgxg_net_cidr_ipv6</b>() generate the (extended) regular expression that matches all addresses of the CIDR block specified by <i>address</i> and <i>prefix</i> (network identifier), which must be between 0 and 32 (<b>rgxg_net_cidr_ipv4</b>()) respectively 128 (<b>rgxg_net_cidr_ipv6</b>()) inclusive. <i>address</i> must be valid and not NULL.</p>
<p>The <i>rgxg_ipv4_t</i> and <i>rgxg_ipv6_t</i> structures which are the types of <i>address</i> are defined in <i>&lt;rgxg/net.h&gt;</i>.</p>

<pre>typedef struct {
    uint8_t octet[4];
} rgxg_ipv4_t;
typedef struct {
    uint16_t hextet[8];
} rgxg_ipv6_t;</pre><p>The <b>n</b>-th element of the <i>octet</i>/<i>hextet</i> array stores the <b>(n+1)</b>-th octet/hextet of the IPv4 respectively IPv6 address (i.e. for instance the first octet '<b>192</b>' in '<b>192.168.0.0</b>' is stored in <i>octet[0]</i>).</p>
<p>The generated regular expression is written to the character string <i>regex</i>, including the terminating null byte ('\0'), unless <b>RGXG_NONULLBYTE</b> is set. If <i>regex</i> is NULL the return value is the number of characters (excluding the terminating null byte) that would have been written in case <i>regex</i> has been initialized. Note that the functions assume an arbitrarily long <i>regex</i> string, callers must <b>ensure</b> that the given string is large enough to not overflow the actual space.</p>
<p><i>options</i> is either zero, or the bitwise-<b>or</b> of one or more of the following macros:</p>
<p>Options marked as '<b>IPv6</b> only' can be used with <b>rgxg_net_cidr_string</b>() (when parsing IPv6 CIDR blocks) and with <b>rgxg_net_cidr_ipv6</b>().</p>

<dl> 
<dt><b>RGXG_NOUPPERCASE</b> (<b>IPv6</b> only)</dt> 
<dd>The generated regular expression only matches IPv6 addresses with lower case letters. By default both lower and upper case letters are matched.</dd> 
<dt><b>RGXG_NOLOWERCASE</b> (<b>IPv6</b> only)</dt> 
<dd>The generated regular expression only matches IPv6 addresses with upper case letters. By default both lower and upper case letters are matched.</dd> 
<dt><b>RGXG_NOZEROCOMPRESSION</b> (<b>IPv6</b> only)</dt> 
<dd>The generated regular expression does not match IPv6 addresses with zero compression (second form of text representation of IPv6 addresses mentioned in section 2.2 of <b>RFC 4291</b>).</dd> 
<dt><b>RGXG_NOMIXEDNOTATION</b> (<b>IPv6</b> only)</dt> 
<dd>The generated regular expression does not match IPv6 addresses in mixed notation (third form of text representation of IPv6 addresses mentioned in section 2.2 of <b>RFC 4291</b>).</dd> 
<dt><b>RGXG_NOOUTERPARENS</b> (<b>IPv6</b> only)</dt> 
<dd>Omit the outer parenthesis, if any, of the regular expression.  </dd> 
<dt><b>RGXG_NONULLBYTE</b></dt> 
<dd>Do not add the terminating null byte ('\0') to the <i>regex</i> string.  </dd>
</dl>
<p>Note that <b>RGXG_NOUPPERCASE</b> and <b>RGXG_NOLOWERCASE</b> are mutual exclusive options.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful return, these functions return the number of characters (excluding the terminating null byte) written to <i>regex</i>.</p>
<p>If an error occurs, a (negative) error code is returned (see <b>ERRORS</b> section).</p>
 <h2>ERRORS</h2>
<p>The following errors can be returned:</p>
<dl> 
<dt><b>RGXG_ERROR_PREFIX</b></dt> 
<dd>Invalid network identifier (e.g. the prefix is lesser than 0 or greater than 32 (IPv4) respectively 128 (IPv6)). <p><b>rgxg_net_cidr_string</b>(): If <i>endptr</i> is not NULL, <i>*endptr</i> points to the first character of the invalid prefix.</p> </dd> 
<dt><b>RGXG_ERROR_ARG2BIG</b> (<b>rgxg_net_cidr_string</b>() only)</dt> 
<dd>At least one octet/hextet is too large. <p><b>rgxg_net_cidr_string</b>(): If <i>endptr</i> is not NULL, <i>*endptr</i> points to the first digit of the too large octet/hextet.</p> </dd> 
<dt><b>RGXG_ERROR_SYNTAX</b> (<b>rgxg_net_cidr_string</b>() only)</dt> 
<dd>Syntax error in <i>cidr</i> string. If <i>endptr</i> is not NULL, <i>*endptr</i> points to the character that causes the syntax error.  </dd> 
<dt><b>RGXG_ERROR_MUTEXOPTIONS</b> (<b>rgxg_net_cidr_string</b>()/<b>rgxg_net_cidr_ipv6</b>() only)</dt> 
<dd>Two mutual exclusive options were specified.  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are available since rgxg 0.1.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b>rgxg_number_greaterequal</b>(3), <b>rgxg_number_range</b>(3).</p>
 <h2>AUTHOR</h2>
<p>Hannes von Haugwitz &lt;hannes@vonhaugwitz.com&gt;</p>
