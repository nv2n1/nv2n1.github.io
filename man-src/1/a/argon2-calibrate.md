---
title: "argon2-calibrate(1)"
name: "argon2-calibrate"
section: "1"
letter: "a"
url: "/docs/linux/man/1-argon2-calibrate/"
description: "argon2-calibrate – a script to find the appropriate argon2 parameters"
---

<p>argon2-calibrate – a script to find the appropriate argon2 parameters</p> <h2>VERSION</h2>
<p>version 0.031</p> <h2>DESCRIPTION</h2>
<p>This program implements the following procedure, as recommended by the argon2 authors:</p>
<dl> 
<dt>1. Select the type &quot;y&quot;. If you do not know the difference between them, choose Argon2id.</dt> 
 
<dt>2. Figure out the maximum number of threads &quot;h&quot; that can be initiated by each call to Argon2. This is the &quot;parallelism&quot; argument.</dt> 
 
<dt>3. Figure out the maximum amount of memory &quot;m&quot; that each call can a afford.</dt> 
 
<dt>4. Figure out the maximum amount &quot;x&quot; of time (in seconds) that each call can a afford.</dt> 
 
<dt>5. Select the salt length. 16 bytes is suffient for all applications, but can be reduced to 8 bytes in the case of space constraints.</dt> 
 
<dt>6. Select the tag (output) size. 16 bytes is suffient for most applications, including key derivation.</dt> 
 
<dt>7. Run the scheme of type &quot;y&quot;, memory &quot;m&quot; and &quot;h&quot; lanes and threads, using different number of passes &quot;t&quot;. Figure out the maximum &quot;t&quot; such that the running time does not exceed &quot;x&quot;. If it exceeds &quot;x&quot; even for &quot;t = 1&quot;, reduce &quot;m&quot; accordingly. If using Argon2i, t must be at least 3.</dt> 
 
<dt>8. Hash all the passwords with the just determined values &quot;m&quot;, &quot;h&quot;, and &quot;t&quot;.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Daniel Dinu, Dmitry Khovratovich, Jean-Philippe Aumasson, Samuel Neves, Thomas Pornin and Leon Timmermans.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
