---
title: "nbdkit-release-notes-1.34(1)"
name: "nbdkit-release-notes-1-34"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-34/"
description: "nbdkit-release-notes-1.34 – release notes for nbdkit 1.34"
---

<p>nbdkit-release-notes-1.34 – release notes for nbdkit 1.34</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.34. This describes the major changes since 1.32.</p>
<p>nbdkit 1.34.0 was released on <b>14 April 2023</b>.</p> <h3>Security</h3>
<p>Various sanity checks were added to <b>nbdkit-luks-filter</b>(1) so it can handle untrusted disk images.</p>
<p>TLS support was hardened against a Man-in-the-Middle attacker injecting unknown NBD options before STARTTLS (Eric Blake).</p>
<p>Fix rare assertion failure (denial of service) which can be triggered by clients hanging up early (Eric Blake).</p>
<p>All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p>New <b>nbdkit-blkio-plugin</b>(1) allows you to easily consume and automate the libblkio high performance storage library. This allows you to (amongst other things) access local vhost-user and VFIO devices (thanks Alberto Faria and Stefan Hajnoczi).</p>
<p><b>nbdkit-file-plugin</b>(1) has new &quot;fd&quot; and &quot;dirfd&quot; parameters allowing a file or directory to be passed from a parent process through a file descriptor.</p>
<p>Several enhancements were made to <b>nbdkit-curl-plugin</b>(1), concentrating on improved performance and functionality:</p>
<ul> <li>Multi-conn is now enabled for read-only connections (thanks Eric Blake).</li> <li>Instead of using one libcurl handle per NBD client, we now use a common pool of handles, which improves performance.</li> <li>Fix the &quot;tls13-ciphers&quot; parameter (Michal Orzel).</li> <li>We now use the new <b><a href="/docs/linux/man/3-curlopt_protocols_str/">CURLOPT_PROTOCOLS_STR</a></b>(3) feature of libcurl (if available) instead of hard-coding the list of protocols into the plugin.</li> <li>Support was added for forcing &quot;ssl-version&quot;, http-version</li>
</ul>
<p><b>nbdkit-vddk-plugin</b>(1) now supports VDDK 8 (thanks Ming Xie, Alice Frosi).</p>
<p><b>nbdkit-torrent-plugin</b>(1) was ported to macOS (Eric Blake).</p> <h3>Filters</h3>
<p><b>nbdkit-blocksize-policy-filter</b>(1) has a new &quot;blocksize-write-disconnect&quot; to force a disconnection if a client attempts a write larger than a certain threshold (Eric Blake).</p>
<p><b>nbdkit-retry-filter</b>(1) can now retry plugin open (Eric Blake).</p> <h3>Language bindings</h3>
<p><b>nbdkit-python-plugin</b>(3) now rejects extra parameters to &quot;export_name&quot; and &quot;shutdown&quot; functions (Eric Blake).</p>
<p>Tracebacks from Python plugins should now include the full method name (Eric Blake).</p>
<p><b>nbdkit-sh-plugin</b>(3) status codes have changed in this release, although in a way that will normally be backwards compatible with older plugins. Two new status codes are reserved for shutdown server and disconnect client. Check the manual page for details. (Eric Blake)</p> <h3>Server</h3>
<p>&quot;nbdkit --dump-config&quot; now reports &quot;exit_with_parent=yes|no&quot; so you can tell if the optional exit with parent functionality is enabled on the platform.</p>
<p>Debug messages from filters and plugins are now picked out in bold, making them easier to read amongst other nbdkit debug messages.</p> <h3>API</h3>
<p>New &quot;nbdkit_disconnect&quot; API which allows a plugin or filter to drop the connection to the current client (Eric Blake).</p> <h3>Bug fixes</h3>
<p>Fix a deadlock in <b>nbdkit-exitwhen-filter</b>(1) (Piotr Dobrowolski).</p>
<p>Fix the error message in <b>nbdkit-ssh-plugin</b>(1) when the <i>known_hosts</i> file is not readable (thanks Jonathon Jongsma).</p> <h3>Documentation</h3>
<p>The <i>--help</i> output of plugins is now consistent with the manual pages, and extra tests were added to ensure it stays this way.</p> <h3>Tests</h3>
<p>Multiple CI improvements, particularly for Alpine Linux and macOS (Eric Blake).</p> <h3>Build</h3>
<p>Most &quot;./configure&quot;-time features can now be both enabled and disabled using <i>--with-</i>feature and <i>--without-</i>feature (Arsen Arsenović).</p>
<p>Multiple VPATH build problems fixed (Eric Blake).</p> <h3>Internals</h3>
<p>Use <i>Subject Alternative Name</i> instead of <i>commonName</i> in test certificates and suggest its use in documentation (thanks Daniel Berrangé).</p>
<p>Source files reformatted to use ≤ 80 columns (Laszlo Ersek).</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.34:</p>
<dl> 
<dt>Alan Somers</dt> 
 
<dt>Arsen Arsenović</dt> 
 
<dt>Daniel P. Berrangé</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Michal Orzel</dt> 
 
<dt>Nikolaus Rath</dt> 
 
<dt>Nir Soffer</dt> 
 
<dt>Piotr Dobrowolski</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Thomas Weißschuh</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
