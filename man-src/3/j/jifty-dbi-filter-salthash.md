---
title: "Jifty::DBI::Filter::SaltHash(3)"
name: "jifty-dbi-filter-salthash"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-salthash/"
description: "Jifty::DBI::Filter::SaltHash – salts and hashes a value before storing it"
---

<p>Jifty::DBI::Filter::SaltHash – salts and hashes a value before storing it</p> <h2>DESCRIPTION</h2>
<p>This filter will generate a random 4-byte salt, and then MD5 the given value with the salt appended to the value. It will store the hash and the salt in the database, and return a data structure that contains both on decode. The salt and hash are stored in hexadecimal in the database, so that you can put them in a text field.</p>
<p>This filter is intended for storing passwords in a database.</p> <h3>encode</h3>
<p>Generate a random 4-byte salt, MD5 the value with the salt (encoded to hexadecimal) appended to it, and store both in the database.</p> <h3>generate_salt</h3>
<p>Return a random 4-byte salt value, encoded as an 8-character hex string.</p> <h3>decode</h3>
<p>Return an arrayref of (hash, salt), both as hex strings.</p>
<p>To test whether a provided value is the same one originally encoded, use</p>

<pre>    $hash eq md5_hex($value . $salt);
</pre> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter, Digest::MD5</p>
