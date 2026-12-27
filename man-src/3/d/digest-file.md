---
title: "Digest::file(3)"
name: "digest-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-file/"
description: "Digest::file – Calculate digests of files"
---

<p>Digest::file – Calculate digests of files</p> <h2>SYNOPSIS</h2>
<pre><code>  # Poor mans "md5sum" command
  use Digest::file qw(digest_file_hex);
  for (@ARGV) {
      print digest_file_hex($_, "MD5"), "  $_\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provide 3 convenience functions to calculate the digest of files. The following functions are provided:</p>
<dl> 
<dt>digest_file( $file, $algorithm, [$arg,...] )</dt> 
<dd>This function will calculate and return the binary digest of the bytes of the given file. The function will croak if it fails to open or read the file. <p>The $algorithm is a string like &quot;MD2&quot;, &quot;MD5&quot;, &quot;SHA-1&quot;, &quot;SHA-512&quot;. Additional arguments are passed to the constructor for the implementation of the given algorithm.</p> </dd> 
<dt>digest_file_hex( $file, $algorithm, [$arg,...] )</dt> 
<dd>Same as <b>digest_file()</b>, but return the digest in hex form.</dd> 
<dt>digest_file_base64( $file, $algorithm, [$arg,...] )</dt> 
<dd>Same as <b>digest_file()</b>, but return the digest as a base64 encoded string.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Digest</p>
