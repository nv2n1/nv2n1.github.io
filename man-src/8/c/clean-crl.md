---
title: "clean-crl(8)"
name: "clean-crl"
section: "8"
letter: "c"
url: "/docs/linux/man/8-clean-crl/"
description: "clean-crl – remove orphaned CRL like files from a certificate directory"
---

<p>clean-crl – remove orphaned CRL like files from a certificate directory</p> <h2>SYNOPSIS</h2>
<pre><code>clean-crl [-l crlpath] [-v] [-V] [-n] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>clean-crl</i> utility will remove CRL like files named <i>hash</i>.r<i>n</i> from the directory specified with the <b>-l</b> option if there is no corresponding .<i>n</i> file in the same. In effect, if the directory is solely used to hold CA certificates in the common OpenSSL format, it will thus remove CRL files for which the corresponding CA does not or no longer exists in the directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>Show help text.</dd> 
<dt><b>-l --cadir metadata-directory</b></dt> 
<dd>The script will search this directory for files with the suffix .r<i>i</i>. There is no default - a common choice is /etc/pki/tls/certs, /etc/openldap/cacerts, or /etc/grid-security/certificates.  </dd> 
<dt><b>-V --version</b></dt> 
<dd>Display version number (same as corresponding fetch-crl)  </dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Verbose mode  </dd> 
<dt><b>-n --dryrun</b></dt> 
<dd>Do not actually remove any files (useful primarily with -v)  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>None.</p>
 <h2>NOTES</h2>
<p>This tool does not check the contents of the files removed, and will blindly unlink any file which even remotely looks like an OpenSSL CRL file. Use with extreme caution.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-fetch-crl/">fetch-crl</a>(8), openssl(1), http://wiki.nikhef.nl/grid/FetchCRL3</p>
 <h2>DIAGNOSTICS</h2>
<p>Exit status is normally 0; if an error occurs, exit status is 1 and diagnostics will be written to standard error.</p>
 <h2>LICENSE</h2>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;);</p>
<p><b>http://www.apache.org/licenses/LICENSE-2.0</b></p>
 <h2>BUGS</h2>
<p>Does not check the contents of the files removed.</p>
