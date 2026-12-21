---

title: "des_setparity(3)"
name: "des_setparity"
section: "3"
letter: "d"
url: "/docs/linux/man/3-des_setparity/"
description: "des_crypt, ecb_crypt, cbc_crypt, des_setparity, DES_FAILED – fast DES encryption"
---

<p>des_crypt, ecb_crypt, cbc_crypt, des_setparity, DES_FAILED – fast DES encryption</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/des_crypt.h&gt;
[[deprecated]] int ecb_crypt(unsigned int datalen;
                             char *key, char data[datalen],
                             unsigned int datalen, unsigned int mode);
[[deprecated]] int cbc_crypt(unsigned int datalen;
                             char *key, char data[datalen],
                             unsigned int datalen, unsigned int mode,
                             char *ivec);
[[deprecated]] void des_setparity(char *key);
[[deprecated]] int DES_FAILED(int status);</code></pre><h2>DESCRIPTION</h2>
<p><b>ecb_crypt</b>() and <b>cbc_crypt</b>() implement the NBS DES (Data Encryption Standard). These routines are faster and more general purpose than <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3). They also are able to utilize DES hardware if it is available. <b>ecb_crypt</b>() encrypts in ECB (Electronic Code Book) mode, which encrypts blocks of data independently. <b>cbc_crypt</b>() encrypts in CBC (Cipher Block Chaining) mode, which chains together successive blocks. CBC mode protects against insertions, deletions, and substitutions of blocks. Also, regularities in the clear text will not appear in the cipher text.</p>
<p>Here is how to use these routines. The first argument, <i>key</i>, is the 8-byte encryption key with parity. To set the key's parity, which for DES is in the low bit of each byte, use <b>des_setparity</b>(). The second argument, <i>data</i>, contains the data to be encrypted or decrypted. The third argument, <i>datalen</i>, is the length in bytes of <i>data</i>, which must be a multiple of 8. The fourth argument, <i>mode</i>, is formed by ORing together some things. For the encryption direction OR in either <b>DES_ENCRYPT</b> or <b>DES_DECRYPT</b>. For software versus hardware encryption, OR in either <b>DES_HW</b> or <b>DES_SW</b>. If <b>DES_HW</b> is specified, and there is no hardware, then the encryption is performed in software and the routine returns <b>DESERR_NOHWDEVICE</b>. For <b>cbc_crypt</b>(), the argument <i>ivec</i> is the 8-byte initialization vector for the chaining. It is updated to the next initialization vector upon return.</p> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>DESERR_NONE</b></dt> 
<dd>No error.</dd> 
<dt><b>DESERR_NOHWDEVICE</b></dt> 
<dd>Encryption succeeded, but done in software instead of the requested hardware.</dd> 
<dt><b>DESERR_HWERROR</b></dt> 
<dd>An error occurred in the hardware or driver.</dd> 
<dt><b>DESERR_BADPARAM</b></dt> 
<dd>Bad argument to routine.</dd>
</dl>
<p>Given a result status <i>stat</i>, the macro <b>DES_FAILED(</b><i>stat</i><b>)</b> is false only for the first two statuses.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ecb_crypt (), cbc_crypt (), des_setparity ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD. glibc 2.1. Removed in glibc 2.28.</p>
<p>Because they employ the DES block cipher, which is no longer considered secure, these functions were removed. Applications should switch to a modern cryptography library, such as <b>libgcrypt</b>.</p> <h2>SEE ALSO</h2>
<p><b>des</b>(1), <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), <b><a href="/docs/linux/man/3-xcrypt/">xcrypt</a></b>(3)</p>
