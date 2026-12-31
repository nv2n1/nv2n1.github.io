---

title: "mhash(3)"
name: "mhash"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mhash/"
description: "mhash – Hash Library"
---

<p>mhash – Hash Library</p> <h2>VERSION</h2>
<p>mhash @MHASH_VERSION@</p> <h2>SYNOPSIS</h2>
<pre><code> #include "mhash.h"</code></pre><p>Informative Functions</p><pre><code> size_t   mhash_count(void);
 size_t   mhash_get_block_size(hashid type);
 char    *mhash_get_hash_name(hashid type);
 size_t   mhash_get_hash_pblock(hashid type);
 hashid   mhash_get_mhash_algo( MHASH);</code></pre><p>Key Generation Functions</p><pre><code> int      mhash_keygen_ext(keygenid algorithm, KEYGEN algorithm_data, 
                void* keyword, int keysize,
                unsigned char* password, int passwordlen);</code></pre><p>Initializing Functions</p><pre><code> MHASH    mhash_init(hashid type);
 MHASH    mhash_hmac_init(const hashid type, void *key, int keysize, int block);
 MHASH    mhash_cp( MHASH);</code></pre><p>Update Functions</p><pre><code> int      mhash(MHASH thread, const void *plaintext, size_t size);</code></pre><p>Save/Restore Functions</p><pre><code> int      mhash_save_state_mem(MHASH thread, void *mem, int* mem_size );
 MHASH    mhash_restore_state_mem(void* mem);</code></pre><p>Finalizing Functions</p><pre><code> void    mhash_deinit(MHASH thread, void *result);
 void    *mhash_end(MHASH thread);
 void    *mhash_end_m(MHASH thread, void* (*hash_malloc)(size_t));
 void    *mhash_hmac_end(MHASH thread);
 void    *mhash_hmac_end_m(MHASH thread, void* (*hash_malloc)(size_t));
 int     mhash_hmac_deinit(MHASH thread, void *result);</code></pre><p>Available Hashes</p><p>CRC32: The crc32 algorithm is used to compute checksums. The two variants used in mhash are: MHASH_CRC32 (like the one used in ethernet) and MHASH_CRC32B (like the one used in ZIP programs).</p><p>ADLER32: The adler32 algorithm is used to compute checksums. It is faster than CRC32 and it is considered to be as reliable as CRC32. This algorithm is defined as MHASH_ADLER32.</p><p>MD5: The MD5 algorithm by Ron Rivest and RSA. In mhash this algorithm is defined as MHASH_MD5.</p><p>MD4: The MD4 algorithm by Ron Rivest and RSA. This algorithm is considered broken, so don't use it. In mhash this algorithm is defined as MHASH_MD4.</p><p>SHA1/SHA256: The SHA algorithm by US. NIST/NSA. This algorithm is specified for use in the NIST's Digital Signature Standard. In mhash these algorithm are defined as MHASH_SHA1 and MHASH_SHA256.</p><p>HAVAL: HAVAL is a one-way hashing algorithm with variable length of output. HAVAL is a modification of MD5. Defined in mhash as: MHASH_HAVAL256, MHASH_HAVAL192, MHASH_HAVAL160, MHASH_HAVAL128.</p><p>RIPEMD160: RIPEMD-160 is a 160-bit cryptographic hash function, designed by Hans Dobbertin, Antoon Bosselaers, and Bart Preneel. It is intended to be used as a secure replacement for the 128-bit hash functions MD4, MD5, and RIPEMD. MD4 and MD5 were developed by Ron Rivest for RSA Data Security, while RIPEMD was developed in the framework of the EU project RIPE (RACE Integrity Primitives Evaluation, 1988-1992). In mhash this algorithm is defined as MHASH_RIPEMD160.</p><p>TIGER: Tiger is a fast hash function, by Eli Biham and Ross Anderson. Tiger was designed to be very fast on modern computers, and in particular on the state-of-the-art 64-bit computers, while it is still not slower than other suggested hash functions on 32-bit machines. In mhash this algorithm is defined as: MHASH_TIGER, MHASH_TIGER160, MHASH_TIGER128.</p><p>GOST: GOST algorithm is a russian standard and it uses the GOST encryption algorithm to produce a 256 bit hash value. This algorithm is specified for use in the Russian Digital Signature Standard. In mhash this algorithm is defined as MHASH_GOST.</p><p>Available Key Generation algorithms</p><p>KEYGEN_MCRYPT: The key generator used in mcrypt.</p><p>KEYGEN_ASIS: Just returns the password as binary key.</p><p>KEYGEN_HEX: Just converts a hex key into a binary one.</p><p>KEYGEN_PKDES: The transformation used in Phil Karn's DES encryption program.</p><p>KEYGEN_S2K_SIMPLE: The OpenPGP (rfc2440) Simple S2K.</p><p>KEYGEN_S2K_SALTED: The OpenPGP Salted S2K.</p><p>KEYGEN_S2K_ISALTED: The OpenPGP Iterated Salted S2K.</p><h2>DESCRIPTION</h2>
<p>The <b>mhash</b> library provides an easy to use C interface for several <i>hash</i> <i>algorithms</i> (also known as &quot;one-way&quot; algorithms). These can be used to create checksums, message digests and more. Currently, MD5, SHA1, GOST, TIGER, RIPE-MD160, HAVAL and several other algorithms are supported. <b>mhash</b> support <i>HMAC generation</i> (a mechanism for message authentication using cryptographic hash functions, and is described in rfc2104). HMAC can be used to create message digests using a secret key, so that these message digests cannot be regenerated (or replaced) by someone else. A key generation mechanism was added to <b>mhash</b> since <i>key generation</i> algorithms usually involve hash algorithms.</p> <h2>API FUNCTIONS</h2>
<p>We will describe the API of <b>mhash</b> in detail now. The order follows the one in the SYNOPSIS directly.</p>
<dl> 
<dt>size_t <b>mhash_count</b>(void);</dt> 
<dd>This returns the &quot;hashid&quot; of the last available hash. Hashes are numbered from 0 to mhash_count().</dd> 
<dt>size_t <b>mhash_get_block_size</b>(hashid <i>type</i>);</dt> 
<dd>If <i>type</i> exists, this returns the used blocksize of the hash <i>type</i> in bytes. Otherwise, it returns 0.</dd> 
<dt>char *<b>mhash_get_hash_name</b>(hashid <i>type</i>);</dt> 
<dd>If <i>type</i> exists, this returns the name of the hash <i>type</i>. Otherwise, a &quot;NULL&quot; pointer is returned. The string is allocated with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) separately, so do not forget to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) it.</dd> 
<dt>const char *<b>mhash_get_hash_name_static</b>(hashid <i>type</i>);</dt> 
<dd>If <i>type</i> exists, this returns the name of the hash <i>type</i>. Otherwise, a &quot;NULL&quot; pointer is returned.</dd> 
<dt>size_t <b>mhash_get_hash_pblock</b>(hashid <i>type</i>);</dt> 
<dd>It returns the block size that the algorithm operates. This is used in mhash_hmac_init. If the return value is 0 you shouldn't use that algorithm in HMAC.</dd> 
<dt>hashid <b>mhash_get_mhash_algo</b>(MHASH <i>src</i>);</dt> 
<dd>Returns the algorithm used in the state of <i>src</i>.</dd> 
<dt>MHASH <b>mhash_init</b>(hashid <i>type</i>);</dt> 
<dd>This setups a context to begin hashing using the algorithm <i>type</i>. It returns a descriptor to that context which will result in leaking memory, if you do not call <b>mhash_deinit</b>(3) later. Returns &quot;MHASH_FAILED&quot; on failure.</dd> 
<dt>MHASH <b>mhash_hmac_init</b>(const hashid <i>type</i>, void *<i>key</i>, int <i>keysize</i>, int <i>block</i>);</dt> 
<dd>This setups a context to begin hashing using the algorithm type in HMAC mode. <i>key</i> should be a pointer to the key and <i>keysize</i> its len. The <i>block</i> is the block size (in bytes) that the algorithm operates. It should be obtained by <b>mhash_get_hash_pblock()</b>. If its 0 it defaults to 64. After calling it you should use <b>mhash()</b> to update the context. It returns a descriptor to that context which will result in leaking memory, if you do not call <b>mhash_hmac_deinit</b>(3) later. Returns &quot;MHASH_FAILED&quot; on failure.</dd> 
<dt>MHASH <b>mhash_cp</b>(MHASH <i>src</i>);</dt> 
<dd>This setups a new context using the state of <i>src</i>.</dd> 
<dt>int <b>mhash</b>(MHASH <i>thread</i>, const void *<i>plaintext</i>, size_t <i>size</i>);</dt> 
<dd>This updates the context described by <i>thread</i> with <i>plaintext</i>. <i>size</i> is the length of <i>plaintext</i> which may be binary data.</dd> 
<dt>int <b>mhash_save_state_mem</b>( MHASH <i>thread</i>, void *<i>mem</i>, int* <i>mem_size</i>);</dt> 
<dd>Saves the state of a hashing algorithm such that it can be restored at some later point in time using <b>mhash_restore_state_mem</b>(). <i>mem_size</i> should contain the size of the given <i>mem</i> pointer. If it is not enough to hold the buffer the required value will be copied there.</dd> 
<dt>MHASH <b>mhash_restore_state_mem</b>(void* <i>mem</i>);</dt> 
<dd>Restores the state of a hashing algorithm that was saved using <b>mhash_save_state_mem</b>(). Use like <b>mhash_init</b>().</dd> 
<dt>void *<b>mhash_end</b>(MHASH <i>thread</i>);</dt> 
<dd>This frees all resources associated with <i>thread</i> and returns the result of the whole hashing operation (the ``<i>digest</i>'').</dd> 
<dt>void <b>mhash_deinit</b>(MHASH <i>thread</i>, void* digest);</dt> 
<dd>This frees all resources associated with <i>thread</i> and stores the result of the whole hashing operation in memory pointed by <i>digest</i>. <i>digest</i> may be null.</dd> 
<dt>void *<b>mhash_hmac_end</b>(MHASH <i>thread</i>);</dt> 
<dd>This frees all resources associated with thread and returns the result of the whole hashing operation (the ``<i>mac</i>'').</dd> 
<dt>int <b>mhash_hmac_deinit</b>(MHASH <i>thread</i>, void* digest);</dt> 
<dd>This frees all resources associated with <i>thread</i> and stores the result of the whole hashing operation in memory pointed by digest. Digest may be null. Returns non-zero in case of an error.</dd> 
<dt>void *<b>mhash_end_m</b>(MHASH <i>thread</i>, void* (*hash_malloc)(size_t));</dt> 
<dd>This frees all resources associated with <i>thread</i> and returns the result of the whole hashing operation (the ``<i>digest</i>''). The result will be allocated by using the <b>hash_malloc()</b> function provided.</dd> 
<dt>void *<b>mhash_hmac_end</b>(MHASH <i>thread</i>, void* (*hash_malloc)(size_t));</dt> 
<dd>This frees all resources associated with thread and returns the result of the whole hashing operation (the ``<i>mac</i>''). The result will be allocated by using the <b>hash_malloc()</b> function provided.</dd>
</dl> <h2>KEYGEN API FUNCTIONS</h2>
<p>We will now describe the Key Generation API of <b>mhash</b> in detail.</p>
<dl> 
<dt>int <b>mhash_keygen_ext</b>(keygenid <i>algorithm</i>, KEYGEN <i>algorithm_data</i>, void* <i>keyword</i>, int <i>keysize</i>, unsigned char* <i>password</i>, int <i>passwordlen</i>);</dt> 
<dd>This function, generates a key from a password. The password is read from <i>password</i> and it's len should be in <i>passwordlen</i>. The key generation algorithm is specified in <i>algorithm</i>, and that algorithm may (internally) use the KEYGEN structure. The KEYGEN structure consists of: <br/> typedef struct keygen { <br/> hashid hash_algorithm[2]; <br/> unsigned int count; <br/> void* salt; <br/> int salt_size; <br/> } KEYGEN; <p>The algorithm(s) specified in <i>algorithm_data.hash_algorithm</i>, should be hash algorithms and may be used by the key generation algorithm. Some key generation algorithms may use more than one hash algorithms (view also <b>mhash_keygen_uses_hash_algorithm()</b>). If it is desirable (and supported by the algorithm, eg. KEYGEN_S2K_SALTED) a salt may be specified in <i>algorithm_data.salt</i> of size <i>algorithm_data.salt_size</i> or may be NULL.</p> <p>The algorithm may use the <i>algorithm_data.count</i> internally (eg. KEYGEN_S2K_ISALTED). The generated keyword is stored in <i>keyword</i>, which should be (at least) <i>keysize</i> bytes long. The generated keyword is a binary one. Returns a negative number on failure.</p> </dd> 
<dt>int <b>mhash_keygen_uses_salt</b>( keygenid <i>algorithm</i>);</dt> 
<dd>This function returns 1 if the specified key generation algorithm needs a salt to be specified.</dd> 
<dt>int <b>mhash_keygen_uses_count</b>( keygenid <i>algorithm</i>);</dt> 
<dd>This function returns 1 if the specified key generation algorithm needs the algorithm_data.count field in <b>mhash_keygen_ext()</b>. The count field tells the algorithm to hash repeatedly the password and to stop when <b>count</b> bytes have been processed.</dd> 
<dt>int <b>mhash_get_keygen_salt_size</b>( keygenid <i>algorithm</i>);</dt> 
<dd>This function returns the size of the salt size, that the specific <i>algorithm</i> will use. If it returns 0, then there is no limitation in the size.</dd> 
<dt>int <b>mhash_get_keygen_max_key_size</b>( keygenid <i>algorithm</i>);</dt> 
<dd>This function returns the maximum size of the key, that the key generation algorithm may produce. If it returns 0, then there is no limitation in the size.</dd> 
<dt>int <b>mhash_keygen_uses_hash_algorithm</b>( keygenid <i>algorithm</i>);</dt> 
<dd>This function returns the number of the hash algorithms the key generation algorithm will use. If it is 0 then no hash algorithm is used by the key generation algorithm. This is for the <i>algorithm_data.hash_algorithm</i> field in <b>mhash_keygen_ext()</b>. If</dd> 
<dt>size_t <b>mhash_keygen_count</b>(void);</dt> 
<dd>This returns the &quot;keygenid&quot; of the last available key generation algorithm. Algorithms are numbered from 0 to mhash_keygen_count().</dd> 
<dt>char *<b>mhash_get_keygen_name</b>(keygenid <i>type</i>);</dt> 
<dd>If <i>type</i> exists, this returns the name of the keygen <i>type</i>. Otherwise, a &quot;NULL&quot; pointer is returned. The string is allocated with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) separately, so do not forget to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) it.</dd> 
<dt>const char *<b>mhash_get_keygen_name_static</b>(keygenid <i>type</i>);</dt> 
<dd>If <i>type</i> exists, this returns the name of the keygen <i>type</i>. Otherwise, a &quot;NULL&quot; pointer is returned.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Hashing STDIN until EOF.</p>

<pre> #include &lt;mhash.h&gt;
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 int main(void) 
 {
        int i;
        MHASH td;
        unsigned char buffer;
        unsigned char hash[16]; /* enough size for MD5 */
        td = mhash_init(MHASH_MD5);
        if (td == MHASH_FAILED) exit(1);
        while (fread(&amp;buffer, 1, 1, stdin) == 1) {
                mhash(td, &amp;buffer, 1);
        }
        mhash_deinit(td, hash);
        printf(&quot;Hash:&quot;);
        for (i = 0; i &lt; mhash_get_block_size(MHASH_MD5); i++) {
                printf(&quot;%.2x&quot;, hash[i]);
        }
        printf(&quot;\n&quot;);
        exit(0);
 }
</pre> <h2>EXAMPLE</h2>
<p>An example program using HMAC:</p>

<pre> #include &lt;mhash.h&gt;
 #include &lt;stdio.h&gt;
 int main()
 {
        char password[] = &quot;Jefe&quot;;
        int keylen = 4;
        char data[] = &quot;what do ya want for nothing?&quot;;
        int datalen = 28;
        MHASH td;
        unsigned char mac[16];
        int j;
 
        td = mhash_hmac_init(MHASH_MD5, password, keylen,
                            mhash_get_hash_pblock(MHASH_MD5));
        mhash(td, data, datalen);
        mhash_hmac_deinit(td, mac);
 /* 
  * The output should be 0x750c783e6ab0b503eaa86e310a5db738
  * according to RFC 2104.
  */
        printf(&quot;0x&quot;);
        for (j = 0; j &lt; mhash_get_block_size(MHASH_MD5); j++) {
                printf(&quot;%.2x&quot;, mac[j]);
        }
        printf(&quot;\n&quot;);
        
        exit(0);
 }
</pre> <h2>HISTORY</h2>
<p>This library was originally written by <i>Nikos Mavroyanopoulos</i> &lt;nmav@hellug.gr&gt; who passed the project over to <i>Sascha Schumann</i> &lt;sascha@schumann.cx&gt; in May 1999. Sascha maintained it until March 2000. The library is now maintained by <i>Nikos Mavroyanopoulos</i>.</p> <h2>BUGS</h2>
<p>If you find any, please send a bug report (preferably together with a patch) to the maintainer with a detailed description on how to reproduce the bug.</p> <h2>AUTHORS</h2>
<p>Sascha Schumann &lt;sascha@schumann.cx&gt; Nikos Mavroyanopoulos &lt;nmav@hellug.gr&gt;</p>
