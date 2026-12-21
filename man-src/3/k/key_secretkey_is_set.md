---

title: "key_secretkey_is_set(3)"
name: "key_secretkey_is_set"
section: "3"
letter: "k"
url: "/docs/linux/man/3-key_secretkey_is_set/"
description: "key_decryptsession, key_encryptsession, key_setsecret, key_gendes, key_secretkey_is_set – interfaces to rpc keyserver daemon"
---

<p>key_decryptsession, key_encryptsession, key_setsecret, key_gendes, key_secretkey_is_set – interfaces to rpc keyserver daemon</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
int key_decryptsession(char *remotename, des_block *deskey);
int key_encryptsession(char *remotename, des_block *deskey);
int key_gendes(des_block *deskey);
int key_setsecret(char *key);
int key_secretkey_is_set(void);</code></pre><h2>DESCRIPTION</h2>
<p>The functions here are used within the RPC's secure authentication mechanism (AUTH_DES). There should be no need for user programs to use this functions.</p>
<p>The function <b>key_decryptsession</b>() uses the (remote) server netname and takes the DES key for decrypting. It uses the public key of the server and the secret key associated with the effective UID of the calling process.</p>
<p>The function <b>key_encryptsession</b>() is the inverse of <b>key_decryptsession</b>(). It encrypts the DES keys with the public key of the server and the secret key associated with the effective UID of the calling process.</p>
<p>The function <b>key_gendes</b>() is used to ask the keyserver for a secure conversation key.</p>
<p>The function <b>key_setsecret</b>() is used to set the key for the effective UID of the calling process.</p>
<p>The function <b>key_secretkey_is_set</b>() can be used to determine whether a key has been set for the effective UID of the calling process.</p> <h2>RETURN VALUE</h2>
<p>These functions return 1 on success and 0 on failure.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>key_decryptsession (), key_encryptsession (), key_gendes (), key_setsecret (), key_secretkey_is_set ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>NOTES</h2>
<p>Note that we talk about two types of encryption here. One is asymmetric using a public and secret key. The other is symmetric, the 64-bit DES.</p>
<p>These routines were part of the Linux/Doors-project, abandoned by now.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3)</p>
