---
title: "nbdkit-release-notes-1.6(1)"
name: "nbdkit-release-notes-1-6"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-6/"
description: "nbdkit-release-notes-1.6 – release notes for nbdkit 1.6"
---

<p>nbdkit-release-notes-1.6 – release notes for nbdkit 1.6</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.6. This describes the major changes since 1.4.</p>
<p>nbdkit 1.6.0 was released on 28th August 2018.</p> <h3>New features</h3>
<ul> <li>You can now write plugins in the Lua scripting language, see <b>nbdkit-lua-plugin</b>(3).</li> <li>nbdkit and common plugins are now &quot;63 bit clean&quot;: the maximum disk size supported is 2⁶³-1 bytes, and the core server and plugins now have additional tests to check this works, even on 32 bit machines.</li> <li>Multiple improvements to the <b>nbdkit-file-plugin</b>(1) to make zeroing and trimming perform better, work correctly with block devices, and work on older Linux kernels [Nir Soffer, Eric Blake].</li> <li>New <b>nbdkit-pattern-plugin</b>(1) generates a simple, fixed test pattern for testing nbdkit filters and NBD clients.</li> <li>New <b>nbdkit-truncate-filter</b>(1) can: truncate or extend the size of plugins, or round up or down the size to next multiple of a power of 2. Useful for NBD clients like qemu which can only handle NBD sizes which are a multiple of 512 bytes.</li> <li>New <b>nbdkit-error-filter</b>(1) which can be used to inject errors into the protocol for testing how clients can handle and recover from errors.</li> <li>New <b>nbdkit-data-plugin</b>(1) allows you to specify (small) disk images directly on the command line.</li> <li>Enhanced error reporting in the Python plugin so full tracebacks from errors are now displayed instead of being lost as before.</li> <li>&quot;NBD_OPT_GO&quot; now supported, so we can return errors when negotiating the export name.</li> <li>Support for logging error messages to syslog.</li> <li>nbdkit can now be compiled with Clang (as well as GCC).</li> <li>nbdkit can now be compiled on FreeBSD.</li> <li><b>nbdkit-vddk-plugin</b>(1) is compiled unconditionally. You no longer need to install the proprietary VDDK to compile it.</li> <li>Debug messages now include the name of the filter when invoked from a filter context.</li> <li>Debug flags (<i>-D</i> option) provides lightweight debugging for plugin authors.</li>
</ul> <h3>Acknowledgements</h3>
<p>Thanks to all who contributed, especially Nir Soffer and Eric Blake.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), https://www.redhat.com/archives/libguestfs/2018-August/msg00279.html.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
