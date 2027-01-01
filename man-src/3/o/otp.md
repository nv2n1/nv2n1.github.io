---
title: "otp(3)"
name: "otp"
section: "3"
letter: "o"
url: "/docs/linux/man/3-otp/"
description: "otp – One-Time Passwords"
---

<p>otp – One-Time Passwords</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require otp ?1.1.0?</p><p>::otp::otp-md4 ?-hex? ?-words? -seed seed -count count data</p><p>::otp::otp-md5 ?-hex? ?-words? -seed seed -count count data</p><p>::otp::otp-sha1 ?-hex? ?-words? -seed seed -count count data</p><p>::otp::otp-rmd160 ?-hex? ?-words? -seed seed -count count data</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package is an implementation in Tcl of the One-Time Password system as described in RFC 2289 (1). This system uses message-digest algorithms to sequentially hash a passphrase to create single-use passwords. The resulting data is then provided to the user as either hexadecimal digits or encoded using a dictionary of 2048 words. This system is used by OpenBSD for secure login and can be used as a SASL mechanism for authenticating users.</p>
<p>In this implementation we provide support for four algorithms that are included in the tcllib distribution: MD5 (2), MD4 (3), RIPE-MD160 (4) and SHA-1 (5).</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::otp::otp-md4</b> ?<i>-hex</i>? ?<i>-words</i>? <i>-seed seed</i> <i>-count count</i> <i>data</i></dt> 
 
<dt><b>::otp::otp-md5</b> ?<i>-hex</i>? ?<i>-words</i>? <i>-seed seed</i> <i>-count count</i> <i>data</i></dt> 
 
<dt><b>::otp::otp-sha1</b> ?<i>-hex</i>? ?<i>-words</i>? <i>-seed seed</i> <i>-count count</i> <i>data</i></dt> 
 
<dt><b>::otp::otp-rmd160</b> ?<i>-hex</i>? ?<i>-words</i>? <i>-seed seed</i> <i>-count count</i> <i>data</i></dt> 

</dl> <h2>EXAMPLES</h2> <pre>% otp::otp-md5 -count 99 -seed host67821 &quot;My Secret Pass Phrase&quot;
(binary gibberish)
% otp::otp-md5 -words -count 99 -seed host67821 &quot;My Secret Pass Phrase&quot;
SOON ARAB BURG LIMB FILE WAD
% otp::otp-md5 -hex -count 99 -seed host67821 &quot;My Secret Pass Phrase&quot;
e249b58257c80087
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>Haller, N. et al., &quot;A One-Time Password System&quot;, RFC 2289, February 1998. <i>http://www.rfc-editor.org/rfc/rfc2289.txt</i></dd> 
<dt>[2]</dt> 
<dd>Rivest, R., &quot;The MD5 Message-Digest Algorithm&quot;, RFC 1321, MIT and RSA Data Security, Inc, April 1992. (<i>http://www.rfc-editor.org/rfc/rfc1321.txt</i>)</dd> 
<dt>[3]</dt> 
<dd>Rivest, R., &quot;The MD4 Message Digest Algorithm&quot;, RFC 1320, MIT, April 1992. (<i>http://www.rfc-editor.org/rfc/rfc1320.txt</i>)</dd> 
<dt>[4]</dt> 
<dd>H. Dobbertin, A. Bosselaers, B. Preneel, &quot;RIPEMD-160, a strengthened version of RIPEMD&quot; <i>http://www.esat.kuleuven.ac.be/~cosicart/pdf/AB-9601/AB-9601.pdf</i></dd> 
<dt>[5]</dt> 
<dd>&quot;Secure Hash Standard&quot;, National Institute of Standards and Technology, U.S. Department Of Commerce, April 1995. (<i>http://www.itl.nist.gov/fipspubs/fip180-1.htm</i>)</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>otp</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>SASL, md4, md5, ripemd160, sha1</p> <h2>KEYWORDS</h2>
<p>hashing, message-digest, password, rfc 2289, security</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006, Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>
