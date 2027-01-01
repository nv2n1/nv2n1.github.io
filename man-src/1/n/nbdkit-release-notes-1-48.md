---
title: "nbdkit-release-notes-1.48(1)"
name: "nbdkit-release-notes-1-48"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-48/"
description: "nbdkit-release-notes-1.48 – release notes for nbdkit 1.48"
---

<p>nbdkit-release-notes-1.48 – release notes for nbdkit 1.48</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.48. This describes the major changes since 1.46.</p>
<p>nbdkit 1.48.0 was released on <b>14 July 2026</b>.</p> <h3>Security</h3>
<p>Fix minor denial of service vulnerability in <b>nbdkit-blocksize-policy-filter</b>(1) (Eric Blake).</p>
<p>Fix a minor issue with concurrent connections in <b>nbdkit-golang-plugin</b>(3) (AISLE AI security scanner).</p>
<p>Fix two minor denial of service vulnerabilities in <b>nbdkit-split-plugin</b>(1) (AISLE AI security scanner).</p>
<p>Fix a memory leak and document a potential denial of service vulnerability (although working by design) in <b>nbdkit-cow-filter</b>(1) (AISLE AI security scanner).</p>
<p>Fix a memory leak in server option parsing (AISLE AI security scanner).</p> <h3>Plugins</h3>
<p>In <b>nbdkit-file-plugin</b>(1) we no longer advertize minimum_io_size larger than 64K even for backing storage like LVM that could support it. This is because the NBD protocol itself does not support larger sizes (thanks Nijin Ashok, Eric Blake, Mikulas Patocka).</p>
<p>In <b>nbdkit-sparse-random-plugin</b>(1) the block size is now configurable at run time.</p>
<p>In <b>nbdkit-vddk-plugin</b>(1) test against VDDK 9.0.1.0.</p> <h3>Filters</h3>
<p>New <b>nbdkit-xor-filter</b>(1) simply XORs a pattern or PRNG with the underlying data, providing simple obfuscation.</p>
<p><b>nbdkit-cow-filter</b>(1) now supports arbitrarily large overlays, even when the filesystem used to store the overlay has file size limitations (eg. 16T on ext4)</p>
<p><b>nbdkit-ip-filter</b>(1) now allows you to filter on loopback addresses.</p> <h3>Language bindings</h3>
<p>In <b>nbdkit-ocaml-plugin</b>(3) a new &quot;NBDKit.Error&quot; exception can be used to throw a precise errno with error message. Also &quot;Unix_error&quot; exception is now translated to errno and error, and there are other improvements to &quot;Failure&quot; and &quot;Invalid_argument&quot; exceptions.</p>
<p>In nbdkit-ocaml-plugin provide convenience functions for converting bytes and string types into &quot;NBDKit.buf&quot;</p> <h3>Server</h3>
<p>nbdkit <i>--port=0</i> can be used to let the kernel pick a free listening port.</p>
<p>&quot;LISTEN_FDNAMES&quot; is now parsed for socket activation, although we do nothing aside from printing socket names.</p> <h3>API</h3>
<p>New <b>nbdkit_debug_hexdiff</b>(3) function which shows the differences between two binary buffers.</p>
<p>New <b>nbdkit_name</b>(3) function which returns the nbdkit <i>--name</i> parameter to plugins and filters.</p>
<p>New <b>nbdkit_timestamp</b>(3) function which returns a timestamp suitable for log messages.</p>
<p>When parsing human sizes (eg. in <b>nbdkit_parse_size</b>(3)), allow hex and octal sizes, and allow &quot;_&quot; before the scaling factor. For example &quot;0x1_E&quot; is parsed as 1 exabyte.</p>
<p><b>nbdkit_read_password</b>(3) &quot;password=-&quot; now reads the password from <i>/dev/tty</i> on operating systems that support this.</p> <h3>Documentation</h3>
<p>Document how to disable shadow stack support for loading plugins that were not compiled with this feature.</p> <h3>Tests</h3>
<p>A new interoperability test with Digital Ocean's Go-NBD client library was added.</p>
<p>Fix CI (Daniel Berrangé).</p> <h3>Build</h3>
<p>Setting &quot;NBDKIT_VALGRIND_MASSIF=1&quot; will run nbdkit under valgrind massif (for memory profiling).</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.48:</p>
<dl> 
<dt>Daniel P. Berrangé</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Christopher Byrne</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Alan Somers</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
