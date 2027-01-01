---
title: "nbdkit-release-notes-1.14(1)"
name: "nbdkit-release-notes-1-14"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-14/"
description: "nbdkit-release-notes-1.14 – release notes for nbdkit 1.14"
---

<p>nbdkit-release-notes-1.14 – release notes for nbdkit 1.14</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.14. This describes the major changes since 1.12.</p>
<p>nbdkit 1.14.0 was released on 28th August 2019.</p> <h3>New features</h3>
<p>Server performance improvements: Nagle’s algorithm is disabled; instead &quot;MSG_MORE&quot; is used to control when outgoing packets are sent. Ramdisk plugins now support more efficient zeroing. (Eric Blake).</p>
<p>Plugins can now select their thread model at run time. Thread model selection is not finalized until after the config stage (Eric Blake).</p>
<p>The server supports &quot;NBD_CMD_CACHE&quot; for prefetching. Plugins and filters have been updated to implement this where it makes sense (Eric Blake).</p>
<p>Low level pthread lock failures now call <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3). This should never happen in real situations (Eric Blake).</p>
<p>The server will not advertise multi-conn support if the internal thread model is serialized, avoiding a possible deadlock in some clients (Eric Blake).</p>
<p>New server option <i>--no-sr</i> can be used to disable structured replies (Eric Blake).</p>
<p>The server will now refuse to start if stdin/stdout/stderr are closed, to avoid potential issues with file descriptor handling in plugins (Eric Blake).</p>
<p>$uri can be used to specify an NBD URI in <i>--run</i> parameters (Eric Blake).</p>
<p>New <b>nbdkit-stats-filter</b>(1) displays elapsed statistics about NBD operations, such as the number of bytes read and written.</p>
<p>New <b>nbdkit-nocache-filter</b>(1) which disables cache requests, used to determine how effective they are (Eric Blake).</p>
<p>New <b>nbdkit-noparallel-filter</b>(1) which can be used to override the plugin’s own choice of thread model. Used to determine how the thread model affects performance, or to serialize plugins if required (Eric Blake).</p>
<p>New nbdkit-cacheextents-filter to cache extents requests, especially useful with VDDK which has a slow implementation of extents (Martin Kletzander).</p>
<p>In <b>nbdkit-full-plugin</b>(1), <b>nbdkit-memory-plugin</b>(1), <b>nbdkit-null-plugin</b>(1), <b>nbdkit-pattern-plugin</b>(1) and <b>nbdkit-random-plugin</b>(1), the &quot;size=&quot; prefix can be omitted, ie: &quot;nbdkit memory 1G&quot; (instead of &quot;size=1G&quot;).</p>
<p><b>nbdkit-nbd-plugin</b>(1) has multiple enhancements (all added by Eric Blake):</p>
<ul> <li>It may be built using libnbd instead of constructing raw NBD packets.</li> <li>&quot;NBD_OPT_GO&quot; is supported.</li> <li>Add structured reads.</li> <li>Implement &quot;NBD_CMD_BLOCK_STATUS&quot;.</li> <li>Supports TCP sockets.</li> <li>Forwards &quot;NBD_CMD_CACHE&quot;.</li> <li>Retry connections.</li> <li>Shared connections.</li> <li>Magic &quot;uri&quot; parameter.</li> <li>TLS support.</li>
</ul>
<p><b>nbdkit-vddk-plugin</b>(1) now reports hole extents correctly when using the &quot;single-link&quot; flag (Martin Kletzander).</p>
<p><b>nbdkit-cache-filter</b>(1) and <b>nbdkit-cow-filter</b>(1) now avoid copying data through a bounce buffer when it is already sufficiently aligned (Eric Blake).</p>
<p>Filters (such as <b>nbdkit-delay-filter</b>(1) and <b>nbdkit-rate-filter</b>(1)) which sleep no longer cause long delays when the server is shut down (Eric Blake).</p>
<p>Multiple fixes to <b>nbdkit-rust-plugin</b>(1) (Martin Kletzander).</p>
<p>Multiple enhancements and clean ups to the test suite which should make tests better and more reliable.</p>
<p>OCaml plugins can now use &quot;parse_size&quot;, &quot;parse_bool&quot;, &quot;read_password&quot; calls, and there is also a new example plugin.</p>
<p>On platforms which lack atomic &quot;O_CLOEXEC&quot; support the most serialized thread model is always selected to avoid leaking file descriptors (Eric Blake).</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), https://www.redhat.com/archives/libguestfs/2019-August/msg00375.html.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
