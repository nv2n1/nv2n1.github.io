---
title: "ripemd128(3)"
name: "ripemd128"
section: "3"
letter: "r"
url: "/docs/linux/man/3-ripemd128/"
description: "ripemd128 – RIPEMD-128 Message-Digest Algorithm"
---

<p>ripemd128 – RIPEMD-128 Message-Digest Algorithm</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require ripemd128 ?1.0.6?</p><p>::ripemd::ripemd128 ?-hex? [ -channel channel | -file filename | string ]</p><p>::ripemd::hmac128 ?-hex? -key key [ -channel channel | -file filename | string ]</p><p>::ripemd::RIPEMD128Init</p><p>::ripemd::RIPEMD128Update token data</p><p>::ripemd::RIPEMD128Final token</p><p>::ripemd::RIPEHMAC128Init key</p><p>::ripemd::RIPEHMAC128Update token data</p><p>::ripemd::RIPEHMAC128Final token</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package is an implementation in Tcl of the RIPEMD-128 message-digest algorithm (1). This algorithm takes an arbitrary quantity of data and generates a 128-bit message digest from the input. The RIPEMD-128 algorithm is based upon the MD4 algorithm (2, 4) but has been cryptographically strengthened against weaknesses that have been found in MD4 (4). RIPEMD-128 has been designed to be a drop-in replacement for MD4 and MD5 (5). If security is the major consideration, then RIPEMD-160 or SHA1 should be considered.</p>
<p>This package will use <b>Trf</b> to accelerate the digest computation if available. In the absence of an accelerator package the pure-Tcl implementation will be used.</p>
<p><i>BEWARE</i> The commands in this package expect binary data as their input. When a <b>-file</b> is provided then this is ensured by the commands themselves, as they open the referenced file in binary mode. When literal data, or a <b>-channel</b> are provided instead, then the command's <i>caller is responsible</i> for ensuring this fact. The necessary conversion command is <b>encoding convertto utf-8 $string</b>.</p>
<p><i>ATTENTION</i>, there is a <i>Tcl 9 COMPATIBILITY ISSUE</i> here.</p>
<p><i>Tcl 8.x silently mishandles</i> non-binary input by cutting it internally to size. I.e. by only using the low byte of a higher unicode point. No error is thrown, the <i>result is simply wrong</i>.</p>
<p><i>Tcl 9 throws an error</i> instead, i.e.</p> <pre>expected byte sequence but character &lt;location&gt; was ...</pre> <h2>COMMANDS</h2>
<dl> 
<dt><b>::ripemd::ripemd128</b> ?<i>-hex</i>? [ <i>-channel channel</i> | <i>-file filename</i> | <i>string</i> ]</dt> 
<dd>Calculate the RIPEMD-128 digest of the data given in string. This is returned as a binary string by default. Giving the <i>-hex</i> option will return a hexadecimal encoded version of the digest. <p>The data to be hashed can be specified either as a string argument to the ripemd128 command, or as a filename or a pre-opened channel. If the <i>-filename</i> argument is given then the file is opened, the data read and hashed and the file is closed. If the <i>-channel</i> argument is given then data is read from the channel until the end of file. The channel is not closed.</p> <p>Only one of <i>-file</i>, <i>-channel</i> or <i>string</i> should be given.</p> </dd> 
<dt><b>::ripemd::hmac128</b> ?<i>-hex</i>? <i>-key key</i> [ <i>-channel channel</i> | <i>-file filename</i> | <i>string</i> ]</dt> 
<dd>Calculate an Hashed Message Authentication digest (HMAC) using the RIPEMD-128 digest algorithm. HMACs are described in RFC 2104 (6) and provide a RIPEMD-128 digest that includes a key. All options other than <i>-key</i> are as for the <b>::ripemd::ripemd128</b> command.</dd>
</dl> <h2>PROGRAMMING INTERFACE</h2>
<p>For the programmer, hash functions can be viewed as a bucket into which one pours data. When you have finished, you extract a value that is uniquely derived from the data that was poured into the bucket. The programming interface to the hash operates on a token (equivalent to the bucket). You call <b>RIPEMD128Init</b> to obtain a token and then call <b>RIPEMD128Update</b> as many times as required to add data to the hash. To release any resources and obtain the hash value, you then call <b>RIPEMD128Final</b>. An equivalent set of functions gives you a keyed digest (HMAC).</p>
<p>If you have <b>critcl</b> and have built the <b>tcllibc</b> package then the implementation of the hashing function will be performed by compiled code. Alternatively if both the Trf and Memchan extensions are available then these will be used. Finally the package will revert to a pure-Tcl implementation. The programming interface remains the same, however.</p>
<dl> 
<dt><b>::ripemd::RIPEMD128Init</b></dt> 
<dd>Begins a new RIPEMD-128 hash. Returns a token ID that must be used for the remaining functions.</dd> 
<dt><b>::ripemd::RIPEMD128Update</b> <i>token</i> <i>data</i></dt> 
<dd>Add data to the hash identified by token. Calling <i>RIPEMD128Update $token &quot;abcd&quot;</i> is equivalent to calling <i>RIPEMD128Update $token &quot;ab&quot;</i> followed by <i>RIPEMD128Update $token &quot;cb&quot;</i>. See <b>EXAMPLES</b>.</dd> 
<dt><b>::ripemd::RIPEMD128Final</b> <i>token</i></dt> 
<dd>Returns the hash value and releases any resources held by this token. Once this command completes the token will be invalid. The result is a binary string of 16 bytes representing the 128 bit RIPEMD-128 digest value.</dd> 
<dt><b>::ripemd::RIPEHMAC128Init</b> <i>key</i></dt> 
<dd>This is equivalent to the <b>::ripemd::RIPEMD128Init</b> command except that it requires the key that will be included in the HMAC.</dd> 
<dt><b>::ripemd::RIPEHMAC128Update</b> <i>token</i> <i>data</i></dt> 
 
<dt><b>::ripemd::RIPEHMAC128Final</b> <i>token</i></dt> 
<dd>These commands are identical to the RIPEMD128 equivalent commands.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% ripemd::ripemd128 -hex &quot;Tcl does RIPEMD-128&quot;
3cab177bae65205d81e7978f63556c63
</pre> <pre>% ripemd::hmac128 -hex -key Sekret &quot;Tcl does RIPEMD-128&quot;
b359dc5971a05beea0be7b106b30e389
</pre> <pre>% set tok [ripemd::RIPEMD128Init]
::ripemd::1
% ripemd::RIPEMD128Update $tok &quot;Tcl &quot;
% ripemd::RIPEMD128Update $tok &quot;does &quot;
% ripemd::RIPEMD128Update $tok &quot;RIPEMD-128&quot;
% ripemd::Hex [ripemd::RIPEMD128Final $tok]
3cab177bae65205d81e7978f63556c63
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>H. Dobbertin, A. Bosselaers, B. Preneel, &quot;RIPEMD-160, a strengthened version of RIPEMD&quot; <i>http://www.esat.kuleuven.ac.be/~cosicart/pdf/AB-9601/AB-9601.pdf</i></dd> 
<dt>[2]</dt> 
<dd>Rivest, R., &quot;The MD4 Message Digest Algorithm&quot;, RFC 1320, MIT, April 1992. (<i>http://www.rfc-editor.org/rfc/rfc1320.txt</i>)</dd> 
<dt>[3]</dt> 
<dd>Rivest, R., &quot;The MD4 message digest algorithm&quot;, in A.J. Menezes and S.A. Vanstone, editors, Advances in Cryptology - CRYPTO '90 Proceedings, pages 303-311, Springer-Verlag, 1991.</dd> 
<dt>[4]</dt> 
<dd>Dobbertin, H., &quot;Cryptanalysis of MD4&quot;, Journal of Cryptology vol 11 (4), pp. 253-271 (1998)</dd> 
<dt>[5]</dt> 
<dd>Rivest, R., &quot;The MD5 Message-Digest Algorithm&quot;, RFC 1321, MIT and RSA Data Security, Inc, April 1992. (<i>http://www.rfc-editor.org/rfc/rfc1321.txt</i>)</dd> 
<dt>[6]</dt> 
<dd>Krawczyk, H., Bellare, M. and Canetti, R. &quot;HMAC: Keyed-Hashing for Message Authentication&quot;, RFC 2104, February 1997. (<i>http://www.rfc-editor.org/rfc/rfc2104.txt</i>)</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>ripemd</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>md4, md5, ripemd160, sha1</p> <h2>KEYWORDS</h2>
<p>RIPEMD, hashing, md4, message-digest, rfc 1320, rfc 1321, rfc 2104, security</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004, Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>
