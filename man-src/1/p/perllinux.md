---

title: "perllinux(1)"
name: "perllinux"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perllinux/"
description: "perllinux – Perl version 5 on Linux systems"
---

<p>perllinux – Perl version 5 on Linux systems</p> <h2>DESCRIPTION</h2>
<p>This document describes various features of Linux that will affect how Perl version 5 (hereafter just Perl) is compiled and/or runs.</p> <h3>Deploying Perl on Linux</h3>
<p>Normally one can install <i>/usr/bin/perl</i> on Linux using your distribution's package manager (e.g: &quot;sudo apt-get install perl&quot;, or &quot;sudo dnf install perl&quot;). Note that sometimes one needs to install some extra system packages in order to be able to use CPAN frontends, and that messing with the system's perl is not always recommended. One can use perlbrew &lt;https://perlbrew.pl/&gt; to avoid such issues.</p>
<p>Otherwise, perl should build fine on Linux using the mainstream compilers GCC and clang, while following the usual instructions.</p> <h3>Experimental Support for Sun Studio Compilers for Linux OS</h3>
<p>Sun Microsystems has released a port of their Sun Studio compilers for Linux. As of May 2019, the last stable release took place on 2017, and one can buy support contracts for them.</p>
<p>There are some special instructions for building Perl with Sun Studio on Linux. Following the normal &quot;Configure&quot;, you have to run make as follows:</p>

<pre>    LDLOADLIBS=-lc make
</pre>
<p>&quot;LDLOADLIBS&quot; is an environment variable used by the linker to link &quot;/ext&quot; modules to glibc. Currently, that environment variable is not getting populated by a combination of &quot;Config&quot; entries and &quot;ExtUtil::MakeMaker&quot;. While there may be a bug somewhere in Perl's configuration or &quot;ExtUtil::MakeMaker&quot; causing the problem, the most likely cause is an incomplete understanding of Sun Studio by this author. Further investigation is needed to get this working better.</p> <h2>AUTHOR</h2>
<p>Steve Peters &lt;steve@fisharerojo.org&gt;</p>
<p>Please report any errors, updates, or suggestions to &lt;https://github.com/Perl/perl5/issues&gt;.</p>
