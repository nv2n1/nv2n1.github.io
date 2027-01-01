---
title: "md5crypt(3)"
name: "md5crypt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-md5crypt/"
description: "md5crypt – MD5-based password encryption"
---

<p>md5crypt – MD5-based password encryption</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require md5 2.0</p><p>package require md5crypt ?1.2.0?</p><p>::md5crypt::md5crypt password salt</p><p>::md5crypt::aprcrypt password salt</p><p>::md5crypt::salt ?length?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides an implementation of the MD5-crypt password encryption algorithm as pioneered by FreeBSD and currently in use as a replacement for the unix <a href="/docs/linux/man/3-crypt/">crypt</a>(3) function in many modern systems. An implementation of the closely related Apache MD5-crypt is also available. The output of these commands are compatible with the BSD and OpenSSL implementation of md5crypt and the Apache 2 htpasswd program.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::md5crypt::md5crypt</b> <i>password</i> <i>salt</i></dt> 
<dd>Generate a BSD compatible md5-encoded password hash from the plaintext password and a random salt (see SALT).</dd> 
<dt><b>::md5crypt::aprcrypt</b> <i>password</i> <i>salt</i></dt> 
<dd>Generate an Apache compatible md5-encoded password hash from the plaintext password and a random salt (see SALT).</dd> 
<dt><b>::md5crypt::salt</b> ?<i>length</i>?</dt> 
<dd>Generate a random salt string suitable for use with the <b>md5crypt</b> and <b>aprcrypt</b> commands.</dd>
</dl> <h2>SALT</h2>
<p>The salt passed to either of the encryption schemes implemented here is checked to see if it begins with the encryption scheme magic string (either &quot;$1$&quot; for MD5-crypt or &quot;$apr1$&quot; for Apache crypt). If so, this is removed. The remaining characters up to the next $ and up to a maximum of 8 characters are then used as the salt. The salt text should probably be restricted to the set of ASCII alphanumeric characters plus &quot;./&quot; (dot and forward-slash) - this is to preserve maximum compatibility with the unix password file format.</p>
<p>If a password is being generated rather than checked from a password file then the <b>salt</b> command may be used to generate a random salt.</p> <h2>EXAMPLES</h2> <pre>% md5crypt::md5crypt password 01234567
$1$01234567$b5lh2mHyD2PdJjFfALlEz1
</pre> <pre>% md5crypt::aprcrypt password 01234567
$apr1$01234567$IXBaQywhAhc0d75ZbaSDp/
</pre> <pre>% md5crypt::md5crypt password [md5crypt::salt]
$1$dFmvyRmO$T.V3OmzqeEf3hqJp2WFcb.
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>md5crypt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>md5</p> <h2>KEYWORDS</h2>
<p>hashing, md5, md5crypt, message-digest, security</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2003, Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>
