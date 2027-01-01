---
title: "Crypt::PBKDF2::Hash(3)"
name: "crypt-pbkdf2-hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pbkdf2-hash/"
description: "Crypt::PBKDF2::Hash – Abstract role for PBKDF2 hashing algorithms."
---

<p>Crypt::PBKDF2::Hash – Abstract role for PBKDF2 hashing algorithms.</p> <h2>VERSION</h2>
<p>version 0.261630</p> <h2>METHODS</h2> <h3><b>hash_len()</b></h3>
<p>Returns the length (in bytes) of the hashes this algorithm generates.</p> <h3>generate($data, $key)</h3>
<p>Generate strong pseudorandom bits based on the $data and $key</p> <h3><b>to_algo_string()</b></h3>
<p>Return a string representing any optional arguments this object was created with, for use by Crypt::PBKDF2's &quot;generate&quot; and &quot;encode_string&quot; methods. May return undef if no arguments are required, in which case none will be serialized and &quot;from_algo_string&quot; won't be called on reading the hash.</p> <h3>from_algo_string($str)</h3>
<p>Given a string as produced by &quot;from_algo_string&quot;, return an instance of this class with options corresponding to those in $str. If no options are expected, it's permissible for this method to throw an exception.</p> <h2>AUTHOR</h2>
<p>Andrew Rodland &lt;andrew@cleverdomain.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Andrew Rodland.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
