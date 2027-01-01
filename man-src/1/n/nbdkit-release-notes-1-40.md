---
title: "nbdkit-release-notes-1.40(1)"
name: "nbdkit-release-notes-1-40"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-40/"
description: "nbdkit-release-notes-1.40 – release notes for nbdkit 1.40"
---

<p>nbdkit-release-notes-1.40 – release notes for nbdkit 1.40</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.40. This describes the major changes since 1.38.</p>
<p>nbdkit 1.40.0 was released on <b>22 July 2024</b>.</p> <h3>Security</h3>
<p>The server is now more careful about quoting user-provided filenames before printing them in error messages (thanks Mykola Ivanets).</p>
<p>Short plugin and filter names (&quot;file&quot; is the short name of <b>nbdkit-file-plugin</b>(1)) are now more restrictive. This change should not be visible to users, but tightens up corner cases with possible security implications. See: https://gitlab.com/nbdkit/nbdkit/-/commit/f4d5e7d39e3d37a498821a87234127d561caa0f5</p>
<p>Previous documentation in <b>nbdkit-tls</b>(1) incorrectly asserted that when using X.509 certificates, nbdkit checks the client's CN. This is not true. nbdkit only checks that the client presents a certificate issued by the Certificate Authority specified by the <i>--tls-certificates</i> directory. The documentation has been corrected. (Thanks Jon Szymaniak, Daniel P. Berrangé).</p>
<p><b>nbdkit-ip-filter</b>(1) incorrectly parsed &quot;security:&quot; rules, which might subtly change the semantics of access lists. This has been fixed in this release.</p>
<p><b>nbdkit-ip-filter</b>(1) previously allowed unknown [not IPv4/v6, Unix or vsock] socket families implicitly, so having a &quot;deny=all&quot; rule would not necessarily deny every connection. This has been changed in this release so all unknown socket families are denied.</p>
<p>All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p><b>nbdkit-file-plugin</b>(1) now exposes minimum and preferred I/O size and the rotational property of block devices.</p>
<p><b>nbdkit-curl-plugin</b>(1) prints the version of libcurl and other useful information in <i>--dump-plugin</i> output.</p>
<p><b>nbdkit-vddk-plugin</b>(1) has been tested with VMware VDDK 8.0.3.</p> <h3>Filters</h3>
<p>New <b>nbdkit-bzip2-filter</b>(1) supporting bzip2-compressed images (Georg Pfuetzenreuter).</p>
<p>New <b>nbdkit-rotational-filter</b>(1) which can be used to change the rotational property of a plugin (whether it advertises that it behaves like a spinning hard disk, or RAM / flash storage).</p>
<p>New <b>nbdkit-spinning-filter</b>(1) can be used to add seek delays to simulate a spinning hard disk.</p>
<p><b>nbdkit-ip-filter</b>(1) has new rule types for checking the client's X.509 Distinguished Name (DN) and Issuer's DN.</p> <h3>Language bindings</h3>
<p>Ruby language support has been removed. This did not work because of a fundamental problem in Ruby's garbage collection. See: https://gitlab.com/nbdkit/nbdkit/-/commit/7364cbaae809b5ffb6b4dd847cbdd0b368a20024</p> <h3>Server</h3>
<p>New <i>--print-uri</i> option which prints the URI of the server to help users find the NBD endpoint.</p>
<p>Add a common function to find the size of a file or block device which should work properly across Linux and all the BSDs, and use this in several places where we need to know the size of a file or block device (thanks Eric Blake).</p>
<p>When generating an NBD URI with TLS enabled, append &quot;?tls-certificates=DIR&quot; or &quot;?tls-psk-key=FILE&quot; parameter. For libnbd-based NBD clients this allows the client to find the corresponding TLS credentials.</p> <h3>API</h3>
<p>New <b>nbdkit_parse_delay</b>(3) function which can be used to parse short delays and sleeps, like &quot;100ms&quot; or &quot;1.2μs&quot;. It is used by <b>nbdkit-delay-filter</b>(1), <b>nbdkit-retry-filter</b>(1), <b>nbdkit-retry-request-filter</b>(1) and <b>nbdkit-spinning-filter</b>(1). There are also bindings in OCaml and Python.</p>
<p>New <b>nbdkit_peer_tls_dn</b>(3) and <b>nbdkit_peer_tls_issuer_dn</b>(3) to read the client's X.509 certificate Distinguished Name (DN) and Issuer's DN.</p> <h3>Documentation</h3>
<p>Each nbdkit API function now has a separate manual page, eg. <b>nbdkit_parse_size</b>(3) and <b>nbdkit_debug</b>(3).</p>
<p>Fix references to external <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1) and <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8) man pages (Vera Wu).</p>
<p>Revise the main <i>README.md</i> file in the sources.</p> <h3>Tests</h3>
<p>CI updates and fixes (Daniel Berrangé, Eric Blake).</p> <h3>Build</h3>
<p>The minimum version of gnutls is now ≥ 3.5.18.</p> <h3>Internals</h3>
<p>Make error checking of <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) calls consistent by always checking if the return value &quot;== -1&quot;.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.40:</p>
<dl> 
<dt>Daniel P. Berrangé</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Georg Pfuetzenreuter</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
