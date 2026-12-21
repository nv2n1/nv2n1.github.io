---

title: "encrypt_r(3)"
name: "encrypt_r"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encrypt_r/"
description: "encrypt, setkey, encrypt_r, setkey_r – encrypt 64-bit messages"
---

<p>encrypt, setkey, encrypt_r, setkey_r – encrypt 64-bit messages</p> <h2>LIBRARY</h2>
<p>Password hashing library (<i>libcrypt</i>, <i>-lcrypt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _XOPEN_SOURCE       /* See feature_test_macros(7) */
#include &lt;unistd.h&gt;
[[deprecated]] void encrypt(char block[64], int edflag);
#define _XOPEN_SOURCE       /* See feature_test_macros(7) */
#include &lt;stdlib.h&gt;
[[deprecated]] void setkey(const char *key);
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;crypt.h&gt;
[[deprecated]] void setkey_r(const char *key, struct crypt_data *data);
[[deprecated]] void encrypt_r(char *block, int edflag,
                              struct crypt_data *data);</code></pre><h2>DESCRIPTION</h2>
<p>These functions encrypt and decrypt 64-bit messages. The <b>setkey</b>() function sets the key used by <b>encrypt</b>(). The <i>key</i> argument used here is an array of 64 bytes, each of which has numerical value 1 or 0. The bytes key[n] where n=8*i-1 are ignored, so that the effective key length is 56 bits.</p>
<p>The <b>encrypt</b>() function modifies the passed buffer, encoding if <i>edflag</i> is 0, and decoding if 1 is being passed. Like the <i>key</i> argument, also <i>block</i> is a bit vector representation of the actual value that is encoded. The result is returned in that same vector.</p>
<p>These two functions are not reentrant, that is, the key data is kept in static storage. The functions <b>setkey_r</b>() and <b>encrypt_r</b>() are the reentrant versions. They use the following structure to hold the key data:</p>

<pre>struct crypt_data {
    char keysched[16 * 8];
    char sb0[32768];
    char sb1[32768];
    char sb2[32768];
    char sb3[32768];
    char crypt_3_buf[14];
    char current_salt[2];
    long current_saltbits;
    int  direction;
    int  initialized;
};
</pre><p>Before calling <b>setkey_r</b>() set <i>data-&gt;initialized</i> to zero.</p> <h2>RETURN VALUE</h2>
<p>These functions do not return any value.</p> <h2>ERRORS</h2>
<p>Set <i>errno</i> to zero before calling the above functions. On success, <i>errno</i> is unchanged.</p>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>The function is not provided. (For example because of former USA export restrictions.)</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>encrypt (), setkey ()</td> <td>Thread safety</td> <td>MT-Unsafe race:crypt</td> </tr> <tr> <td>encrypt_r (), setkey_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>encrypt</b>()</dt> 
 
<dt><b>setkey</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>encrypt_r</b>()</dt> 
 
<dt><b>setkey_r</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<p>Removed in glibc 2.28.</p>
<p>Because they employ the DES block cipher, which is no longer considered secure, these functions were removed from glibc. Applications should switch to a modern cryptography library, such as <b>libgcrypt</b>.</p>
<dl> 
<dt><b>encrypt</b>()</dt> 
 
<dt><b>setkey</b>()</dt> 
<dd>POSIX.1-2001, SUS, SVr4.</dd>
</dl> <h3>Availability in glibc</h3>
<p>See <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3).</p> <h3>Features in glibc</h3>
<p>In glibc 2.2, these functions use the DES algorithm.</p> <h2>EXAMPLES</h2>
<pre>#define _XOPEN_SOURCE
#include &lt;crypt.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
int
main(void)
{
    char key[64];
    char orig[9] = &quot;eggplant&quot;;
    char buf[64];
    char txt[9];
    for (size_t i = 0; i &lt; 64; i++) {
        key[i] = rand() &amp; 1;
    }
    for (size_t i = 0; i &lt; 8; i++) {
        for (size_t j = 0; j &lt; 8; j++) {
            buf[i * 8 + j] = orig[i] &gt;&gt; j &amp; 1;
        }
        setkey(key);
    }
    printf(&quot;Before encrypting: %s\n&quot;, orig);
    encrypt(buf, 0);
    for (size_t i = 0; i &lt; 8; i++) {
        for (size_t j = 0, txt[i] = '\0'; j &lt; 8; j++) {
            txt[i] |= buf[i * 8 + j] &lt;&lt; j;
        }
        txt[8] = '\0';
    }
    printf(&quot;After encrypting:  %s\n&quot;, txt);
    encrypt(buf, 1);
    for (size_t i = 0; i &lt; 8; i++) {
        for (size_t j = 0, txt[i] = '\0'; j &lt; 8; j++) {
            txt[i] |= buf[i * 8 + j] &lt;&lt; j;
        }
        txt[8] = '\0';
    }
    printf(&quot;After decrypting:  %s\n&quot;, txt);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cbc_crypt/">cbc_crypt</a></b>(3), <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), <b><a href="/docs/linux/man/3-ecb_crypt/">ecb_crypt</a></b>(3)</p>
