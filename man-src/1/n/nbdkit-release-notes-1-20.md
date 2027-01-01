---
title: "nbdkit-release-notes-1.20(1)"
name: "nbdkit-release-notes-1-20"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-20/"
description: "nbdkit-release-notes-1.20 – release notes for nbdkit 1.20"
---

<p>nbdkit-release-notes-1.20 – release notes for nbdkit 1.20</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.20. This describes the major changes since 1.18.</p>
<p>nbdkit 1.20.0 was released on <b>2nd May 2020</b>.</p> <h3>Security</h3>
<p>There were no security issues found. All past security issues and information about how to report new ones can be found in <b>nbdkit-security</b>(1).</p> <h3>Plugins</h3>
<p>New <b>nbdkit-tmpdisk-plugin</b>(1) is a scriptable “remote tmpfs” for creating temporary filesystems (eg. for thin clients), and also for blank or prepopulated temporary disks.</p>
<p><b>nbdkit-data-plugin</b>(1) now has support for prepopulating disks with more complex test patterns such as repeated sequences of bytes.</p>
<p><b>nbdkit-curl-plugin</b>(1) now supports setting a proxy, enabling TCP keepalives, and disabling Nagle’s algorithm.</p>
<p><b>nbdkit-perl-plugin</b>(1) now supports API version 2. In particular the full NBD client flags are visible to plugins, along with support for the &quot;.get_ready&quot; callback. Also there is a new function &quot;Nbdkit::debug&quot; which is a wrapper around the &quot;nbdkit_debug&quot; API.</p>
<p><b>nbdkit-vddk-plugin</b>(1) drops support for VDDK 5.1.1. This version was last updated in 2014 and is no longer supported by VMware. Since this was the last version of VDDK to support i686, 32-bit support is also dropped (Eric Blake).</p> <h3>Language bindings</h3>
<p>Plugins may now be written in Golang, see <b>nbdkit-golang-plugin</b>(3) (thanks Dan Berrangé, James Shubin).</p>
<p>OCaml plugins can now access &quot;nbdkit_realpath&quot;, &quot;nbdkit_nanosleep&quot;, &quot;nbdkit_export_name&quot; and &quot;nbdkit_shutdown&quot;.</p>
<p>Python plugins now transparently support fail-fast zero (Eric Blake).</p> <h3>Filters</h3>
<p>New <b>nbdkit-exitlast-filter</b>(1) causes nbdkit to exit after the last client connection.</p>
<p>New <b>nbdkit-limit-filter</b>(1) allows you to limit the number of clients which can simultaneously connect to any plugin.</p> <h3>Server</h3>
<p>The <i>--run</i> option now waits for the nbdkit plugin and nbdkit to exit before returning to the caller. This allows for more predictable clean up in shell scripts using this feature.</p>
<p>nbdkit <i>--dump-config</i> output now includes separate lines for &quot;version_major&quot; and &quot;version_minor&quot;, making it easier to find out from shell scripts which version of nbdkit is installed.</p>
<p>nbdkit <i>-s</i> option (which connects to the client over stdin/stdout) now rejects various options that would also try to read from or write to stdin/stdout, for example <i>--dump-plugin</i> or &quot;password=-&quot; (Eric Blake).</p> <h3>API</h3>
<p>New &quot;nbdkit_shutdown&quot; call which allows plugins to ask for nbdkit to exit. This is used to implement the new &quot;exitlast&quot; filter.</p>
<p>New &quot;nbdkit_stdio_safe&quot; call allows plugins to check if reading from stdin or writing to stdout is safe, eg. if it is safe to read passwords interactively (Eric Blake).</p>
<p>&quot;can_*&quot; callbacks which return booleans can return any value ≥ 1 to mean true. Previous versions of nbdkit had inconsistent behaviour if plugins returned anything other than 1 for true (Eric Blake).</p> <h3>Bug fixes</h3>
<p>nbdkit-tar-plugin now works and there is a regression test for it.</p>
<p><b>nbdkit-curl-plugin</b>(1) <i>-D curl.version=1</i> option now works.</p>
<p>Fixed a rare hang when closing a connection in <b>nbdkit-nbd-plugin</b>(1) (Eric Blake).</p>
<p>Fix compilation on certain platforms with clang (Khem Raj).</p>
<p>Don’t leak $tmpdir from <b>nbdkit-sh-plugin</b>(3) into the <i>--run</i> subcommand.</p>
<p>nbdkit now correctly sets &quot;FD_CLOEXEC&quot; when using systemd socket activation (Eric Blake).</p> <h3>Documentation</h3>
<p>The <b>nbdkit-plugin</b>(3) man page has been overhauled completely to make it easier to follow. Also we now have documentation for how to compile plugins in various environments which was missing before.</p> <h3>Tests</h3>
<p>All valgrind tests now pass.</p>
<p>“Old plugin” tests were added for v1.18.2 on x86-64, and a variety of old plugins compiled on i686. The i686 plugins will allow us to test for regressions in 32 bit support.</p>
<p>Tests of the nbd plugin should now be stable (Eric Blake).</p>
<p>There is an additional test combining the offset and truncate filters, which tests several corner cases as well as providing tests of error handling between layers.</p> <h3>Build</h3>
<p><b>nbdkit-nbd-plugin</b>(1) now requires libnbd. (If libnbd is not present at build time then this plugin is not built). The fallback code in this plugin which made NBD connections by constructing NBD command packets without using libnbd has been removed (Eric Blake).</p>
<p><i>scripts/git.orderfile</i> has been improved so that commands like &quot;git diff&quot; and &quot;git show&quot; display OCaml sources in a natural order with interface first followed by implementation.</p>
<p>Various fixes for MinGW. Note MinGW / MSYS support is a work in progress and not finished yet (Frank Gu).</p>
<p>Multiple fixes to Haiku build.</p>
<p><b><a href="/docs/linux/man/1-awk/">awk</a></b>(1) is no longer required to run the tests. It was a “hidden” required dependency, but all use of it has now been eliminated.</p> <h3>Internals</h3>
<p>There is now an internal utility library for creating vectors/lists of objects, for example lists of strings (<i>common/utils/vector.h</i>). It is widely used by the server, plugins and filters.</p>
<p><i>README</i> discusses how to use <b><a href="/docs/linux/man/1-lcov/">lcov</a></b>(1) for code coverage reports.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of nbdkit 1.20:</p>
<dl> 
<dt>Eric Blake</dt> 
<dd>(33 commits)</dd> 
<dt>Khem Raj</dt> 
<dd>(1 commit)</dd> 
<dt>Richard W.M. Jones</dt> 
<dd>(134 commits)</dd> 
<dt>Frank Gu</dt> 
<dd>(6 commits)</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
