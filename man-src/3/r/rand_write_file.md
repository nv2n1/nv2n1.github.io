---
title: "rand_write_file(3)"
name: "rand_write_file"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rand_write_file/"
description: "RAND_load_file, RAND_write_file, RAND_file_name – PRNG seed file"
---

<p>RAND_load_file, RAND_write_file, RAND_file_name – PRNG seed file</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rand.h&gt;
 int RAND_load_file(const char *filename, long max_bytes);
 int RAND_write_file(const char *filename);
 const char *RAND_file_name(char *buf, size_t num);</code></pre><h2>DESCRIPTION</h2>
<p><b>RAND_load_file()</b> reads a number of bytes from file <b>filename</b> and adds them to the PRNG. If <b>max_bytes</b> is nonnegative, up to <b>max_bytes</b> are read; if <b>max_bytes</b> is -1, the complete file is read (unless the file is not a regular file, in that case a fixed number of bytes, 256 in the current implementation, is attempted to be read). <b>RAND_load_file()</b> can read less than the complete file or the requested number of bytes if it doesn't fit in the return value type. Do not load the same file multiple times unless its contents have been updated by <b>RAND_write_file()</b> between reads. Also, note that <b>filename</b> should be adequately protected so that an attacker cannot replace or examine the contents. If <b>filename</b> is not a regular file, then user is considered to be responsible for any side effects, e.g. non-anticipated blocking or capture of controlling terminal.</p>
<p><b>RAND_write_file()</b> writes a number of random bytes (currently 128) to file <b>filename</b> which can be used to initialize the PRNG by calling <b>RAND_load_file()</b> in a later session.</p>
<p><b>RAND_file_name()</b> generates a default path for the random seed file. <b>buf</b> points to a buffer of size <b>num</b> in which to store the filename.</p>
<p>On all systems, if the environment variable <b>RANDFILE</b> is set, its value will be used as the seed filename. Otherwise, the file is called &quot;.rnd&quot;, found in platform dependent locations:</p>
<dl> 
<dt>On Windows (in order of preference)</dt> 
<dd> <pre> %HOME%, %USERPROFILE%, %SYSTEMROOT%, C:\
    </pre> </dd> 
<dt>On VMS</dt> 
<dd> <pre> SYS$LOGIN:
    </pre> </dd> 
<dt>On all other systems</dt> 
<dd> <pre> $HOME
    </pre> </dd>
</dl>
<p>If $HOME (on non-Windows and non-VMS system) is not set either, or <b>num</b> is too small for the pathname, an error occurs.</p> <h2>RETURN VALUES</h2>
<p><b>RAND_load_file()</b> returns the number of bytes read or -1 on error.</p>
<p><b>RAND_write_file()</b> returns the number of bytes written, or -1 if the bytes written were generated without appropriate seeding.</p>
<p><b>RAND_file_name()</b> returns a pointer to <b>buf</b> on success, and NULL on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rand_add/">RAND_add</a></b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>RAND</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
