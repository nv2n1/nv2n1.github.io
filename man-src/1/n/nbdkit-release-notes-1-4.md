---
title: "nbdkit-release-notes-1.4(1)"
name: "nbdkit-release-notes-1-4"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-4/"
description: "nbdkit-release-notes-1.4 – release notes for nbdkit 1.4"
---

<p>nbdkit-release-notes-1.4 – release notes for nbdkit 1.4</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.4. This describes the major changes since 1.2.</p>
<p>nbdkit 1.4.0 was released on 6th July 2018.</p> <h3>New features</h3>
<ul> <li>You can write plugins in Tcl, see <b>nbdkit-tcl-plugin</b>(3).</li> <li>Other new plugins: nbdkit-ext2-plugin, <b>nbdkit-random-plugin</b>(1), <b>nbdkit-zero-plugin</b>(1).</li> <li>New filters: <b>nbdkit-blocksize-filter</b>(1), <b>nbdkit-fua-filter</b>(1), <b>nbdkit-log-filter</b>(1), <b>nbdkit-nozero-filter</b>(1).</li> <li>Bash tab completion of nbdkit commands.</li> <li>TLS Pre-Shared Keys (PSK) authentication.</li> <li>We now default to the newstyle protocol, use -o to select oldstyle.</li> <li>On-demand ramping of thread pool.</li> <li>TRIM support in the file plugin.</li> <li>Reworked error handling.</li> <li>New &quot;can_zero&quot;, &quot;can_fua&quot; methods and better handling of FUA.</li> <li>New &quot;nbdkit_realpath&quot; function.</li> <li>&quot;nbdkit_parse_size&quot; rewritten.</li> <li>Better handling of shutdown path to ensure plugins can do long cleanups.</li> <li>New &quot;PKG_CHECK_VAR&quot; variables.</li> <li>Regression test for IPv6 connections.</li> <li>Of course numerous smaller bug fixes and improvements.</li>
</ul> <h3>Acknowledgements</h3>
<p>Thanks in particular to Eric Blake and Pino Toscano.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), https://www.redhat.com/archives/libguestfs/2018-July/msg00023.html.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
