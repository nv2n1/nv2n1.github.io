---
title: "passwd2des(3)"
name: "passwd2des"
section: "3"
letter: "p"
url: "/docs/linux/man/3-passwd2des/"
description: "xencrypt, xdecrypt, passwd2des – RFS password encryption"
---

<p>xencrypt, xdecrypt, passwd2des – RFS password encryption</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/des_crypt.h&gt;
void passwd2des(char *passwd, char *key);
int xencrypt(char *secret, char *passwd);
int xdecrypt(char *secret, char *passwd);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Do not use these functions in new code. They do not achieve any type of acceptable cryptographic security guarantees.</p>
<p>The function <b>passwd2des</b>() takes a character string <i>passwd</i> of arbitrary length and fills a character array <i>key</i> of length 8. The array <i>key</i> is suitable for use as DES key. It has odd parity set in bit 0 of each byte. Both other functions described here use this function to turn their argument <i>passwd</i> into a DES key.</p>
<p>The <b>xencrypt</b>() function takes the ASCII character string <i>secret</i> given in hex, which must have a length that is a multiple of 16, encrypts it using the DES key derived from <i>passwd</i> by <b>passwd2des</b>(), and outputs the result again in <i>secret</i> as a hex string of the same length.</p>
<p>The <b>xdecrypt</b>() function performs the converse operation.</p> <h2>RETURN VALUE</h2>
<p>The functions <b>xencrypt</b>() and <b>xdecrypt</b>() return 1 on success and 0 on error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>passwd2des (), xencrypt (), xdecrypt ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>These functions are available since glibc 2.1.</p> <h2>BUGS</h2>
<p>The prototypes are missing from the abovementioned include file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cbc_crypt/">cbc_crypt</a></b>(3)</p>
