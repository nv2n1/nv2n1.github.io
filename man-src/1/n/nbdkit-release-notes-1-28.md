---
title: "nbdkit-release-notes-1.28(1)"
name: "nbdkit-release-notes-1-28"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-28/"
description: "nbdkit-release-notes-1.28 – release notes for nbdkit 1.28"
---

<p>nbdkit-release-notes-1.28 – release notes for nbdkit 1.28</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.28. This describes the major changes since 1.26.</p>
<p>nbdkit 1.28.0 was released on <b>23 September 2021</b>.</p> <h3>Security</h3>
<p><i>CVE-2021-3716 reset structured replies on starttls</i></p>
<p>nbdkit was vulnerable to injected plaintext when upgrading to a secure connection. For the full announcement see https://www.redhat.com/archives/libguestfs/2021-August/msg00083.html (Eric Blake).</p>
<p>All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p><b>nbdkit-data-plugin</b>(1) has new &quot;le&lt;NN&gt;:&quot; and &quot;be&lt;NN&gt;:&quot; prefixes for little and big endian words. Also the plugin tries much harder to optimize expressions. The test suite has been greatly expanded to catch potential regressions.</p>
<p><b>nbdkit-floppy-plugin</b>(1) now allows you to reserve free space (Nolan Leake).</p>
<p><b>nbdkit-ssh-plugin</b>(1) no longer references SHA1 host keys as part of the effort to remove insecure algorithms (Daniel Berrangé).</p>
<p><b>nbdkit-vddk-plugin</b>(1) reports &quot;can_flush&quot; and &quot;can_fua&quot; based on what the version of VDDK supports. New debug flag <i>-D vddk.stats=1</i> prints the amount of time spent in VDDK calls on exit which can be useful for profiling performance.</p> <h3>Filters</h3>
<p><b>nbdkit-cow-filter</b>(1) and <b>nbdkit-cache-filter</b>(1) no longer break up large read requests into page-sized requests. In addition the default block size for both filters is now 64K. Both changes greatly improve performance.</p>
<p><b>nbdkit-cache-filter</b>(1) has a new &quot;cache-on-read=/PATH&quot; parameter allowing callers to enable and disable the cache-on-read feature at runtime. Also there is a new &quot;cache-min-block-size&quot; parameter letting you select the block size at runtime (thanks Martin Kletzander).</p>
<p><b>nbdkit-cow-filter</b>(1) has a new &quot;cow-on-read&quot; parameter which works similarly to the corresponding cache filter feature. The new &quot;cow-block-size&quot; parameter lets you select the block size at runtime.</p>
<p><b>nbdkit-cow-filter</b>(1) has less verbose debugging. To restore the old debug output use <i>-D cow.verbose=1</i></p>
<p><b>nbdkit-delay-filter</b>(1) has new &quot;delay-open&quot; and &quot;delay-close&quot; parameters to inject delays when clients connect and disconnect. Delay filter parameters are now parsed more accurately (thanks Ming Xie).</p> <h3>Language bindings</h3>
<p>The OCaml bindings now call &quot;caml_shutdown&quot; when unloading the plugin. This causes &quot;Stdlib.at_exit&quot; handlers to run correctly, closes file descriptors, releases dependent shared libraries and frees memory. Valgrind on OCaml plugins should not show any false positives about leaked memory.</p>
<p>OCaml and Python bindings may now use the &quot;.cleanup&quot; method.</p>
<p>References to Python 2 in <b>nbdkit-python-plugin</b>(3) have been removed.</p> <h3>Server</h3>
<p>Fix captive nbdkit $uri variable so when TLS is used the URI is constructed with the &quot;nbds:&quot; prefix. Additionally add a new variable $tls which can be used by the subprocess to tell if TLS is enabled.</p>
<p>Debug messages are now printed atomically. This means that debug messages are no longer broken up across multiple lines if there are other processes writing to stderr at the same time (which often happened when using captive nbdkit).</p>
<p>Enhanced valgrind support (<i>./configure --enable-valgrind</i>) can now be enabled safely and with no performance impact even in production builds (Eric Blake).</p> <h3>API</h3>
<p>Plugins or filters using &quot;nbdkit_nanosleep&quot; now don't hang if the client closes the socket abruptly (thanks Ming Xie).</p> <h3>Bug fixes</h3>
<p><b>nbdkit-data-plugin</b>(1) and <b>nbdkit-memory-plugin</b>(1) using allocator=malloc no longer crash because of memory corruption in some corner cases (only seen on s390x, but could happen on other architectures). Meanwhile &quot;allocator=zstd&quot; no longer crashes when zeroing unallocated space.</p> <h3>Tests</h3>
<p>Tests now use the new &quot;GLIBC_TUNABLES&quot; feature, replacing &quot;MALLOC_CHECK_&quot; on glibc ≥ 2.34 (thanks Eric Blake, Siddhesh Poyarekar).</p> <h3>Build</h3>
<p><i>configure.ac</i> now uses spaces consistently, and has been modernized to support the latest autotools (Eric Blake).</p>
<p><i>podwrapper.pl</i> has been unified (almost) with the copy in libnbd.</p>
<p>Continue fuzzing using AFL++. Updated the fuzzing documentation.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.28:</p>
<dl> 
<dt>Daniel P. Berrangé</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Martin Kletzander</dt> 
 
<dt>Nolan Leake</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
