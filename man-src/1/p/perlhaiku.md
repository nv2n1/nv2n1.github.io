---

title: "perlhaiku(1)"
name: "perlhaiku"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlhaiku/"
description: "perlhaiku – Perl version 5.10+ on Haiku"
---

<p>perlhaiku – Perl version 5.10+ on Haiku</p> <h2>DESCRIPTION</h2>
<p>This file contains instructions how to build Perl for Haiku and lists known problems.</p> <h2>BUILD AND INSTALL</h2>
<p>The build procedure is completely standard:</p>

<pre>  ./Configure -de
  make
  make install
</pre>
<p>Make perl executable and create a symlink for libperl:</p>

<pre>  chmod a+x /boot/common/bin/perl
  cd /boot/common/lib; ln -s perl5/5.42.3/BePC-haiku/CORE/libperl.so .
</pre>
<p>Replace 5.42.3 with your respective version of Perl.</p> <h2>KNOWN PROBLEMS</h2>
<p>The following problems are encountered with Haiku revision 28311:</p>
<ul> <li>Perl cannot be compiled with threading support ATM.</li> <li>The <i>cpan/Socket/t/socketpair.t</i> test fails. More precisely: the subtests using datagram sockets fail. Unix datagram sockets aren't implemented in Haiku yet.</li> <li>A subtest of the <i>cpan/Sys-Syslog/t/syslog.t</i> test fails. This is due to Haiku not implementing <i>/dev/log</i> support yet.</li> <li>The tests <i>dist/Net-Ping/t/450_service.t</i> and <i>dist/Net-Ping/t/510_ping_udp.t</i> fail. This is due to bugs in Haiku's network stack implementation.</li>
</ul> <h2>CONTACT</h2>
<p>For Haiku specific problems contact the HaikuPorts developers: &lt;https://github.com/haikuports/haikuports&gt;</p>
<p>The initial Haiku port was done by Ingo Weinhold &lt;ingo_weinhold@gmx.de&gt;.</p>
<p>Last update: 2008-10-29</p>
