---
title: "crypt(5)"
name: "crypt"
section: "5"
letter: "c"
url: "/docs/linux/man/5-crypt/"
description: "crypt – storage format for hashed passphrases and available hashing methods"
---

<p><code>crypt</code> – storage format for hashed passphrases and available hashing methods</p> <h2>DESCRIPTION</h2>
<p>The hashing methods implemented by <a href="/docs/linux/man/3-crypt/">crypt</a>(3) are designed only to process user passphrases for storage and authentication; they are not suitable for use as general-purpose cryptographic hashes.</p>
<p>Passphrase hashing is not a replacement for strong passphrases. It is always possible for an attacker with access to the hashed passphrases to guess and check possible cleartext passphrases. However, with a strong hashing method, guessing will be too slow for the attacker to discover a strong passphrase.</p>
<p>Most of the hashing methods use a “salt” to perturb the hash function, so that the same passphrase may produce many possible hashes. Newer methods accept longer salt strings. The salt should be chosen at random for each user. Salt defeats a number of attacks:</p>
<ol> <li>It is not possible to hash a passphrase once and then test it against each account's stored hash; the hash calculation must be repeated for each account.</li> <li>It is not possible to tell whether two accounts use the same passphrase without successfully guessing one of the phrases.</li> <li>Tables of precalculated hashes of commonly used passphrases must have an entry for each possible salt, which makes them impractically large.</li>
</ol>
<p>Most of the hashing methods are also deliberately engineered to be slow; they use many iterations of an underlying cryptographic primitive to increase the cost of each guess. The newer hashing methods allow the number of iterations to be adjusted, using the “processing cost” parameter to <a href="/docs/linux/man/3-crypt_gensalt/">crypt_gensalt</a>(3). For memory-hard hashing methods such as yescrypt, this parameter also adjusts the amount of memory needed to compute a hash. Having this configurable makes it possible to keep password guessing attacks against the hashes slow and costly as hardware improves.</p> <h2>FORMAT OF HASHED PASSPHRASES</h2>
<p>All of the hashing methods supported by <a href="/docs/linux/man/3-crypt/">crypt</a>(3) produce a hashed passphrase which consists of four components: <var>prefix</var>, <var>options</var>, <var>salt</var>, and <var>hash</var>. The prefix controls which hashing method is to be used, and is the appropriate string to pass to <a href="/docs/linux/man/3-crypt_gensalt/">crypt_gensalt</a>(3) to select that method. The contents of <var>options</var>, <var>salt</var>, and <var>hash</var> are up to the method. Depending on the method, the <var>prefix</var> and <var>options</var> components may be empty.</p>
<p>The <var>setting</var> argument to <a href="/docs/linux/man/3-crypt/">crypt</a>(3) must begin with the first three components of a valid hashed passphrase, but anything after that is ignored. This makes authentication simple: hash the input passphrase using the stored hashed passphrase as the setting, and then compare the result to the stored hashed passphrase.</p>
<p>Hashed passphrases are always entirely printable ASCII, and do not contain any whitespace or the characters ‘<code>:</code>’, ‘<code>;</code>’, ‘<code>*</code>’, ‘<code>!</code>’, or ‘<code>\</code>’. (These characters are used as delimiters and special markers in the <a href="/docs/linux/man/5-passwd/">passwd</a>(5) and <a href="/docs/linux/man/5-shadow/">shadow</a>(5) files.)</p>
<p>The syntax of each component of a hashed passphrase is up to the hashing method. ‘<code>$</code>’ characters usually delimit components, and the salt and hash are usually encoded as numerals in base 64. The details of this base-64 encoding vary among hashing methods. The common “base64” encoding specified by RFC 4648 is usually <i>not</i> used.</p> <h2>AVAILABLE HASHING METHODS</h2>
<p>This is a list of <i>all</i> the hashing methods supported by <a href="/docs/linux/man/3-crypt/">crypt</a>(3), roughly in decreasing order of strength. Many of the older methods are now considered too weak to use for new passphrases. The hashed passphrase format is expressed with extended regular expressions (see <a href="/docs/linux/man/7-regex/">regex</a>(7)) and does not show the division into prefix, options, salt, and hash.</p> <h3>yescrypt</h3>
<p>yescrypt is a scalable passphrase hashing scheme designed by Solar Designer, which is based on Colin Percival's scrypt. While yescrypt's strength against password guessing attacks comes from its algorithm design, its cryptographic security is guaranteed by its use of SHA-256 on the outer layer. The SHA-256 hash function has been published by NIST in FIPS PUB 180-2 (and its subsequent revisions such as FIPS PUB 180-4) and by the IETF as RFC 4634 (and subsequently RFC 6234). Recommended for new hashes.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$y$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$y\$[./A-Za-z0-9]+\$[./A-Za-z0-9]{,86}\$[./A-Za-z0-9]{43}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>256 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>up to 512 (128+ recommended) bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>1 to 11 (logarithmic, also affects memory usage)</dd>
</dl> <h3>gost-yescrypt</h3>
<p>gost-yescrypt uses the output from yescrypt as an input message to HMAC with the GOST R 34.11-2012 (Streebog) hash function with a 256-bit digest. Thus, yescrypt's cryptographic properties are superseded by those of the GOST hash function. This hashing method is useful in applications that need modern passphrase hashing, but have to rely on GOST algorithms. The GOST R 34.11-2012 (Streebog) hash function has been published by the IETF as RFC 6986. Acceptable for new hashes where required.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$gy$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$gy\$[./A-Za-z0-9]+\$[./A-Za-z0-9]{,86}\$[./A-Za-z0-9]{43}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>256 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>up to 512 (128+ recommended) bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>1 to 11 (logarithmic, also affects memory usage)</dd>
</dl> <h3>sm3-yescrypt</h3>
<p>sm3-yescrypt uses the output from yescrypt as an input message to HMAC with the ShangMi 3 hash function with a 256-bit digest. Thus, yescrypt's cryptographic properties are superseded by those of the ShangMi 3 hash function. This hashing method is useful in applications that need modern passphrase hashing, but have to rely on algorithms approved by the Chinese Office of State Commercial Cryptography Administration (OSCCA). The ShangMi 3 hash function has been published in Part 3: &quot;Dedicated hash-functions&quot; of the ISO/IEC 10118-3:2018. Acceptable for new hashes where required.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$sm3y$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$sm3y\$[./A-Za-z0-9]+\$[./A-Za-z0-9]{,86}\$[./A-Za-z0-9]{43}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>256 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>up to 512 (128+ recommended) bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>1 to 11 (logarithmic, also affects memory usage)</dd>
</dl> <h3>scrypt</h3>
<p>scrypt is a password-based key derivation function created by Colin Percival, originally for the Tarsnap online backup service. The algorithm was specifically designed to make it costly to perform large-scale custom hardware attacks by requiring large amounts of memory. In 2016, the scrypt algorithm was published by IETF as RFC 7914.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$7$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$7\$[./A-Za-z0-9]{11,97}\$[./A-Za-z0-9]{43}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>256 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>up to 512 (128+ recommended) bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>6 to 11 (logarithmic, also affects memory usage)</dd>
</dl> <h3>bcrypt</h3>
<p>A hash based on the Blowfish block cipher, modified to have an extra-expensive key schedule. Originally developed by Niels Provos and David Mazieres for OpenBSD and also supported on recent versions of FreeBSD and NetBSD, on Solaris 10 and newer, and on several GNU/*/Linux distributions.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$2b$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$2[abxy]\$[0-9]{2}\$[./A-Za-z0-9]{53}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>72 characters</dd> 
<dt><b>Hash size</b></dt> 
<dd>184 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>128 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>4 to 31 (logarithmic)</dd>
</dl>
<p>The alternative prefix &quot;$2y$&quot; is equivalent to &quot;$2b$&quot;. It exists for historical reasons only. The alternative prefixes &quot;$2a$&quot; and &quot;$2x$&quot; provide bug-compatibility with crypt_blowfish 1.0.4 and earlier, which incorrectly processed characters with the 8th bit set.</p> <h3>sha512crypt</h3>
<p>A hash based on SHA-2 with 512-bit output, originally developed by Ulrich Drepper for GNU libc. Supported on Linux but not common elsewhere. Acceptable for new hashes. The default processing cost parameter is 5000, which is too low for modern hardware.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$6$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$6\$(rounds=[1-9][0-9]+\$)?[^$:\n]{1,16}\$[./0-9A-Za-z]{86}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>512 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>6 to 96 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>1000 to 999,999,999</dd>
</dl> <h3>sha256crypt</h3>
<p>A hash based on SHA-2 with 256-bit output, originally developed by Ulrich Drepper for GNU libc. Supported on Linux but not common elsewhere. Acceptable for new hashes. The default processing cost parameter is 5000, which is too low for modern hardware.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$5$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$5\$(rounds=[1-9][0-9]+\$)?[^$:\n]{1,16}\$[./0-9A-Za-z]{43}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>256 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>6 to 96 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>1000 to 999,999,999</dd>
</dl> <h3>sm3crypt</h3>
<p>A hash based on the ShangMi 3 hash function with 256-bit output, that uses the same design as sha256crypt and/or sha512crypt. Supported on EulerOS, Kylin, openEuler, and openKylin, but not common elsewhere. Acceptable for new hashes where required. The default processing cost parameter is 5000, which is too low for modern hardware.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$sm3$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$sm3\$(rounds=[1-9][0-9]+\$)?[^$:\n]{1,16}\$[./0-9A-Za-z]{86}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>256 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>6 to 96 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>1000 to 999,999,999</dd>
</dl> <h3>sha1crypt</h3>
<p>A hash based on HMAC-SHA1. Originally developed by Simon Gerraty for NetBSD. Not as weak as the DES-based hashes below, but SHA-1 is so cheap on modern hardware that it should not be used for new hashes.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$sha1&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$sha1\$[1-9][0-9]+\$[./0-9A-Za-z]{1,64}\$[./0-9A-Za-z]{8,64}[./0-9A-Za-z]{32}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>160 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>6 to 384 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>4 to 4,294,967,295</dd>
</dl> <h3>SunMD5</h3>
<p>A hash based on the MD5 algorithm, originally developed by Alec David Muffett for Solaris. Not adopted elsewhere, to our knowledge. Not as weak as the DES-based hashes below, but MD5 is so cheap on modern hardware that it should not be used for new hashes.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$md5&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$md5(,rounds=[1-9][0-9]+)?\$[./0-9A-Za-z]{8}\${1,2}[./0-9A-Za-z]{22}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>128 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>48 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>4096 to 4,294,963,199</dd>
</dl> <h3>md5crypt</h3>
<p>A hash based on the MD5 algorithm, originally developed by Poul-Henning Kamp for FreeBSD. Supported on most free Unixes and newer versions of Solaris. Not as weak as the DES-based hashes below, but MD5 is so cheap on modern hardware that it should not be used for new hashes. Processing cost is not adjustable.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$1$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$1\$[^$:\n]{1,8}\$[./0-9A-Za-z]{22}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>128 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>6 to 48 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>1000</dd>
</dl> <h3>bsdicrypt (BSDI extended DES)</h3>
<p>An extension of traditional DES, which eliminates the length limit, increases the salt size, and makes the time cost tunable. It originates with BSDI BSD/OS and is also available on at least NetBSD, OpenBSD, and FreeBSD due to the use of David Burren's FreeSec library. It is much better than traditional DES and bigcrypt, but still should not be used for new hashes.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;_&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>_[./0-9A-Za-z]{19}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited (ignores 8th bit)</dd> 
<dt><b>Hash size</b></dt> 
<dd>64 bits</dd> 
<dt><b>Effective key size</b></dt> 
<dd>up to 56 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>24 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>1 to 16,777,215 (must be odd)</dd>
</dl> <h3>descrypt (Traditional DES)</h3>
<p>The original hashing method from Unix V7, based on the DES block cipher. Because DES is cheap on modern hardware, because there are only 4096 possible salts and 2**56 distinct passphrases, which it truncates to 8 characters, it is feasible to discover <i>any</i> passphrase hashed with this method. It should only be used if you absolutely have to generate hashes that will work on an old operating system that supports nothing else.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;&quot;</p> (empty string)</dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>[./0-9A-Za-z]{13}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>8 characters (ignores 8th bit)</dd> 
<dt><b>Hash size</b></dt> 
<dd>64 bits</dd> 
<dt><b>Effective key size</b></dt> 
<dd>up to 56 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>12 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>25</dd>
</dl> <h3>bigcrypt</h3>
<p>A weak extension of traditional DES, available on some commercial Unixes. All it does is raise the length limit from 8 to 128 characters, and it does this in a crude way that allows attackers to guess chunks of a long passphrase separately and in parallel, which may make guessing even easier than for traditional DES above. It should not be used for new hashes.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;&quot;</p> (empty string)</dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>[./0-9A-Za-z]{13,178}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>128 characters (ignores 8th bit)</dd> 
<dt><b>Hash size</b></dt> 
<dd>up to 1024 bits</dd> 
<dt><b>Effective key size</b></dt> 
<dd>up to 56 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>12 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>25</dd>
</dl> <h3>NT</h3>
<p>The hashing method used for network authentication in some versions of the SMB/CIFS protocol. Available, for cross-compatibility's sake, on FreeBSD. Based on MD4. Has no salt or tunable cost parameter. It is so weak that almost <i>any</i> human-chosen passphrase hashed with this method is guessable. It should only be used if you absolutely have to generate hashes that will work on an old operating system that supports nothing else.</p>
<dl> 
<dt><b>Prefix</b></dt> 
<dd> <p>&quot;$3$&quot;</p> </dd> 
<dt><b>Hashed passphrase format</b></dt> 
<dd> <p>\$3\$\$[0-9a-f]{32}</p> </dd> 
<dt><b>Maximum passphrase length</b></dt> 
<dd>unlimited</dd> 
<dt><b>Hash size</b></dt> 
<dd>256 bits</dd> 
<dt><b>Salt size</b></dt> 
<dd>0 bits</dd> 
<dt><b>Processing cost parameter</b></dt> 
<dd>1</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt/">crypt</a>(3), <a href="/docs/linux/man/3-crypt_gensalt/">crypt_gensalt</a>(3), <a href="/docs/linux/man/3-getpwent/">getpwent</a>(3), <a href="/docs/linux/man/5-passwd/">passwd</a>(5), <a href="/docs/linux/man/5-shadow/">shadow</a>(5), <a href="/docs/linux/man/8-pam/">pam</a>(8)</p>
<p><cite>Niels Provos and David Mazieres, A Future-Adaptable Password Scheme, <i>Proceedings of the 1999 USENIX Annual Technical Conference</i>, <a href="https://www.usenix.org/events/usenix99/provos.html">https://www.usenix.org/events/usenix99/provos.html</a>, June 1999.</cite></p>
<p><cite>Robert Morris and Ken Thompson, Password Security: A Case History, <i>Communications of the ACM</i>, 11, 22, <a href="http://wolfram.schneider.org/bsd/7thEdManVol2/password/password.pdf">http://wolfram.schneider.org/bsd/7thEdManVol2/password/password.pdf</a>, 1979.</cite></p>
