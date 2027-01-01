---
title: "nbdkit-release-notes-1.42(1)"
name: "nbdkit-release-notes-1-42"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-42/"
description: "nbdkit-release-notes-1.42 – release notes for nbdkit 1.42"
---

<p>nbdkit-release-notes-1.42 – release notes for nbdkit 1.42</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.42. This describes the major changes since 1.40.</p>
<p>nbdkit 1.42.0 was released on <b>11 February 2025</b>.</p> <h3>Security</h3>
<p><b>nbdkit-ip-filter</b>(1) has been fixed to close an information leak. In an unusual configuration of the filter, it could leak the list of exports to clients that are supposed to be blocked.</p>
<p>All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p><b>nbdkit-ondemand-plugin</b>(1) now allows more characters to appear in filenames. Colons are now allowed, so filenames containing MAC addresses can be used, which is useful when using NBD in pre-boot environments. Also add the &quot;share=true&quot; option to allow sharing. (Thanks Markus Hartung)</p>
<p><b>nbdkit-vddk-plugin</b>(1) now prints the default list of transports in <i>--dump-plugin</i> output. Also this plugin now handles partial chunks correctly when reading extents for disks with a non-aligned size (thanks Ming Xie).</p> <h3>Filters</h3>
<p>New <b>nbdkit-time-limit-filter</b>(1) can be used to specify the maximum time limit for a connection. (See also the new <i>--timeout</i> option below).</p>
<p>New <b>nbdkit-lzip-filter</b>(1) implements random access to lzip-compressed files (Jan Felix Langenbach).</p> <h3>Language bindings</h3>
<p>Multiple updates to <b>nbdkit-rust-plugin</b>(3) to keep up to date with latest changes in the Rust language (Alan Somers).</p>
<p>Fix crash that happened in <b>nbdkit-ocaml-plugin</b>(3) plugins with OCaml ≥ 5 (thanks Guillaume Munch-Maccagnoni, Gabriel Scherer). Also update the ocamldoc documentation. Fix more OCaml 5 deprecation warnings.</p>
<p>Add support for Tcl 9.0 to <b>nbdkit-tcl-plugin</b>(3).</p> <h3>Server</h3>
<p>nbdkit will now try to send the last plugin error message over the NBD protocol to the client, to provide additional information. This requires an NBD client which supports this, such as qemu ≥ 2.12 or libnbd ≥ 1.22.</p>
<p>New nbdkit <i>--timeout</i> flag can be used as a security measure to ensure that clients don't consume resources by opening lots of connections and then not negotiating (or negotiating slowly) the full NBD session.</p>
<p>New nbdkit <i>--keepalive</i> option which enables TCP-level keepalives. This is useful for detecting dead clients.</p>
<p>nbdkit <i>--dump-config</i> output now includes &quot;timeout_option=yes|no&quot; and &quot;vsock_option=yes|no&quot; reflecting whether the <i>--timeout</i> and <i>--vsock</i> options are available.</p> <h3>Bug fixes</h3>
<p>Detect and warn about certain conditions which can cause the closed-source VDDK library to crash the server (Matthew Arnold, Nijin Ashok, Eric Blake).</p> <h3>Tests</h3>
<p>Plugins from nbdkit 1.38 have been added to the <i>tests/old-plugins</i> directory.</p> <h3>Build</h3>
<p>nbdkit should be buildable again on macOS.</p>
<p>Add support for GCC 15.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.42:</p>
<dl> 
<dt>Alan Somers</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Jan Felix Langenbach</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
