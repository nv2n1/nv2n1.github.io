---
title: "rahash2(1)"
name: "rahash2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rahash2/"
description: "rahash2 – Block-Based Hashing, Encoding, and Encryption Utility"
---

<p><code>rahash2</code> – Block-Based Hashing, Encoding, and Encryption Utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rahash2</code></td> <td>[<code>-BehjkLqRrvX</code>] [<code>-b</code> <var>S</var>] [<code>-a</code> <var>A</var>] [<code>-c</code> <var>H</var>] [<code>-E</code> <var>A</var>] [<code>-D</code> <var>A</var>] [<code>-s</code> <var>S</var>] [<code>-f</code> <var>O</var>] [<code>-t</code> <var>O</var>] [<code>-i</code> <var>num</var>] [<code>-I</code> <var>iv</var>] [<code>-S</code> <var>seed</var>] [<code>-x</code> <var>hexstr</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A utility for computing, verifying, and displaying hash values for each block of a file, with a default block size of 32768 bytes. Reads from standard input using '-' and supports comparison against known hashes via exit status codes.</p>
<p>Commonly used for forensic analysis, detecting file modifications, and efficient processing of large files.</p>
<p>Supports entropy calculation, targeted hashing of file segments or strings, and encoding, decoding, encryption, and decryption using various cryptographic algorithms.</p>
<dl> 
<dt><code>-a</code> <var>algo</var></dt> 
<dd>Comma separated list of algorithms (default is 'sha256')</dd> 
<dt><code>-b</code> <var>bsize</var></dt> 
<dd>Specify the size of the block (instead of full file)</dd> 
<dt><code>-B</code></dt> 
<dd>Show per-block hash</dd> 
<dt><code>-c</code> <var>hash</var></dt> 
<dd>Compare with this hash</dd> 
<dt><code>-e</code></dt> 
<dd>Swap endian (use little endian)</dd> 
<dt><code>-E</code> <var>algo</var></dt> 
<dd>Encrypt. Use -S to set key and -I to set IV</dd> 
<dt><code>-D</code> <var>algo</var></dt> 
<dd>Decrypt. Use -S to set key and -I to set IV</dd> 
<dt><code>-f</code> <var>from</var></dt> 
<dd>Start hashing at given address</dd> 
<dt><code>-i</code> <var>num</var></dt> 
<dd>Repeat hash N iterations (f.ex: 3DES)</dd> 
<dt><code>-I</code> <var>iv</var></dt> 
<dd>Use give initialization vector (IV) (hexa or s:string)</dd> 
<dt><code>-j</code></dt> 
<dd>Output in json</dd> 
<dt><code>-J</code></dt> 
<dd>New simplified json output (same as -jj)</dd> 
<dt><code>-S</code> <var>seed</var></dt> 
<dd>Use given seed (hexa or s:string) use ^ to prefix (key for -E) (- will slurp the key from stdin, the @ prefix points to a file</dd> 
<dt><code>-k</code></dt> 
<dd>Show hash using the openssh's randomkey algorithm</dd> 
<dt><code>-q</code></dt> 
<dd>Run in quiet mode (-qq to show only the hash)</dd> 
<dt><code>-L</code></dt> 
<dd>List muta plugins (combines with -q, used by -a, -E and -D)</dd> 
<dt><code>-r</code></dt> 
<dd>Output radare commands (comments), for example: <pre>$ rahash2 -a sha1 -r file | r2 -qni file</pre> </dd> 
<dt><code>-R</code></dt> 
<dd>Output radare2 sdb commands to store hashes under file.&lt;algo&gt; keys (works with any algorithm name), for example: <pre>$ rahash2 -a sha1 -R file | r2 -qni file</pre> <p><code>rahash2</code> <code>-R</code> is incompatible with <code>-B</code> (per-block hashing).</p> </dd> 
<dt><code>-s</code> <var>string</var></dt> 
<dd>Hash this string instead of files</dd> 
<dt><code>-t</code> <var>to</var></dt> 
<dd>Stop hashing at given address</dd> 
<dt><code>-x</code> <var>hexstr</var></dt> 
<dd>Hash this hexpair string instead of files</dd> 
<dt><code>-X</code></dt> 
<dd>Output in hexpairs instead of binary/plain</dd> 
<dt><code>-v</code></dt> 
<dd>Show version information</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Rahash2 does not use any environment variables.</p> <h2>EXAMPLES</h2>
<p>Calculate the MD5 hash of the 'ls' binary:</p>
<p> <br/> $ rahash2 -qqa md5 /bin/ls</p>
<p>Calculate the SHA256 hash of string from stdin:</p>
<p> <br/> $ echo -n &quot;Hello, World&quot; | rahash2 -a sha256 - <br/> $ rahash2 -a sha256 -s &quot;Hello, World&quot;</p>
<p>Compare CRC32 of the given file didnt changed:</p>
<p> <br/> $ rahash2 -qqa crc32 /bin/ls <br/> 63212007 <br/> $ rahash2 -a crc32 -c 63212007 /bin/ls <br/> INFO: Computed hash matches the expected one <br/> $ echo $? <br/> 0</p>
<p>List all muta (hash, crypto, encoder, charset) plugins:</p>
<p> <br/> $ rahash2 -L</p>
<p>Encode the string &quot;Hello World&quot; with base64:</p>
<p> <br/> $ rahash2 -E base64 -s &quot;Hello World&quot;</p>
<p>Calculate SHA256 hash of a specific part of a file:</p>
<p> <br/> $ rahash2 -qqa sha256 -f 0x1000 -t 0x2000 file_to_hash</p>
<p>Encrypt and decrypt the &quot;hello&quot; string using the ror and rol plugins:</p>
<p> <br/> $ rahash2 -S 12333 -E ror -s hello &amp;&amp; echo <br/> Cell{ <br/> $ rahash2 -S 12333 -E rol -s Cell{ &amp;&amp; echo <br/> hello</p>
<p>Encrypting and decrypting using AES-CBC:</p>
<p> <br/> $ export AES_KEY=&quot;11111111111111111111111111113211&quot; <br/> $ rahash2 -E aes-ecb -S &quot;$AES_KEY&quot; -s &quot;hello world you bastard&quot; &gt; .file <br/> $ cat .file | rahash2 -D aes-ecb -S &quot;$AES_KEY&quot; -s - &amp;&amp; echo</p>
<p>Encrypting a file using Blowfish and encode it into a json:</p>
<p> <br/> $ rahash2 -E blowfish -S &quot;11111111111111111111111111113211&quot; -j /bin/ls &gt; ls.json</p> <h2>DIAGNOSTICS</h2>
<p>The <code>rahash2</code> utility exits 0 on success, and &gt;0 if an error occurs.</p>
<p>When using the -c flag, an exit status of 0 indicates a match between the expected and computed hashes.</p> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
