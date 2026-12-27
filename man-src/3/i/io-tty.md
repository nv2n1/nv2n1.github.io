---
title: "IO::Tty(3)"
name: "io-tty"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-tty/"
description: "IO::Tty – Low-level allocate a pseudo-Tty, import constants."
---

<p>IO::Tty – Low-level allocate a pseudo-Tty, import constants.</p> <h2>VERSION</h2>
<p>1.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Tty qw(TIOCNOTTY);
    ...
    # use only to import constants, see IO::Pty to create ptys.</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Tty&quot; is used internally by IO::Pty to create a pseudo-tty. You wouldn't want to use it directly except to import constants, use IO::Pty. For a list of importable constants, see IO::Tty::Constant.</p>
<p>Windows is now supported under the Cygwin environment, see &lt;http://cygwin.com/&gt;.</p>
<p>Please note that pty creation is very system-dependent. Any modern POSIX system should be fine. The test suite is run via GitHub Actions CI on Linux, macOS, FreeBSD, OpenBSD, and NetBSD.</p>
<p>If you have problems on your system and it is listed below, you probably have a non-standard setup, e.g. you compiled your Linux-kernel yourself and disabled ptys (bummer!). Please ask your friendly sysadmin for help.</p>
<p>If your system is not listed, unpack the latest version of &quot;IO::Tty&quot;, do a 'perl Makefile.PL; make; make test; uname -a' and report issues at &lt;https://github.com/cpan-authors/IO-Tty/issues&gt;.</p> <h2>PLATFORMS AND KNOWN ISSUES</h2>
<p>&quot;IO::Tty&quot; is tested via CI on Linux, macOS, FreeBSD, OpenBSD, and NetBSD across multiple Perl versions. It is also known to work on AIX, Solaris/illumos, HP-UX, IRIX, z/OS, and Windows (under Cygwin).</p>
<p>Known platform-specific behaviors:</p>
<ul> <li>Linux, AIX <p>Returns EIO instead of EOF when the slave is closed. Benign.</p> </li> <li>FreeBSD, OpenBSD, HP-UX, Solaris <p>EOF on the slave tty is not reported back to the master.</p> </li> <li>OpenBSD <p>The ioctl TIOCSCTTY sometimes fails. This is also known in Tcl/Expect.</p> </li> <li>Solaris <p>Has the &quot;feature&quot; of returning EOF just once.</p> </li> <li>Cygwin <p>When you send (print) a too long line (&gt;160 chars) to a non-raw pty, the call just hangs forever and even <b>alarm()</b> cannot get you out.</p> </li>
</ul>
<p>Please report issues at &lt;https://github.com/cpan-authors/IO-Tty/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>IO::Pty, IO::Tty::Constant</p>
<p>Source code and issue tracker at &lt;https://github.com/cpan-authors/IO-Tty&gt;.</p> <h2>AUTHORS</h2>
<p>Originally by Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;, based on the Ptty module by Nick Ing-Simmons &lt;<i>nik@tiuk.ti.com</i>&gt;.</p>
<p>Heavily rewritten by Roland Giersig &lt;<i>RGiersig@cpan.org</i>&gt;.</p>
<p>Currently maintained by Todd Rinaldo.</p>
<p>Contains copyrighted stuff from openssh v3.0p1, authored by Tatu Ylonen &lt;ylo@cs.hut.fi&gt;, Markus Friedl and Todd C. Miller &lt;Todd.Miller@courtesan.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Now all code is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Nevertheless the above AUTHORS retain their copyrights to the various parts and want to receive credit if their source code is used. See the source for details.</p> <h2>DISCLAIMER</h2>
<p>THIS SOFTWARE IS PROVIDED ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
<p>In other words: Use at your own risk. Provided as is. Your mileage may vary. Read the source, Luke!</p>
<p>And finally, just to be sure:</p>
<p>Any Use of This Product, in Any Manner Whatsoever, Will Increase the Amount of Disorder in the Universe. Although No Liability Is Implied Herein, the Consumer Is Warned That This Process Will Ultimately Lead to the Heat Death of the Universe.</p>
