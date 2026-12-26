---

title: "perlsynology(1)"
name: "perlsynology"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlsynology/"
description: "perlsynology – Perl 5 on Synology DSM systems"
---

<p>perlsynology – Perl 5 on Synology DSM systems</p> <h2>DESCRIPTION</h2>
<p>Synology manufactures a vast number of Network Attached Storage (NAS) devices that are very popular in large organisations as well as small businesses and homes.</p>
<p>The NAS systems are equipped with Synology Disk Storage Manager (DSM), which is a trimmed-down Linux system enhanced with several tools for managing the NAS. There are several flavours of hardware: Marvell Armada (ARMv5tel, ARMv7l), Intel Atom (i686, x86_64), Freescale QorIQ (PPC), and more. For a full list see the Synology FAQ &lt;https://kb.synology.com/en-global/DSM/tutorial/What_kind_of_CPU_does_my_NAS_have&gt;.</p>
<p>Since it is based on Linux, the NAS can run many popular Linux software packages, including Perl. In fact, Synology provides a ready-to-install package for Perl, depending on the version of DSM the installed perl ranges from 5.8.6 on DSM-4.3 to 5.28.1 on DSM-7.1.</p>
<p>There is an active user community that provides many software packages for the Synology DSM systems; at the time of writing this document they provide Perl version 5.28.1.</p>
<p>This document describes various features of Synology DSM operating system that will affect how Perl 5 (hereafter just Perl) is configured, compiled and/or runs. It has been compiled and verified by Johan Vromans for the Synology DS413 (QorIQ), with feedback from H.Merijn Brand (DS213: ARMv5tel, RS815: Intel Atom x64, and DS218+: Celeron J3355).</p> <h3>Setting up the build environment</h3>
<p><i>DSM 7</i></p>
<p>For a comfortable development environment, Entware is currently the only viable solution. Just follow the detailed instructions on Install Entware on Synology NAS &lt;https://github.com/Entware/Entware/wiki/Install-on-Synology-NAS&gt;. supported architectures are armv5, armv7, mipsel, wl500g, x86_32, and x86_64. Check here &lt;https://pkg.entware.net/binaries/&gt; for supported platforms.</p>
<p>That github link also shows what environments should be supported.</p>
<p>It was tested on DSM-7.1 by H.Merijn Brand on a DS218+ and a DS220+ (both Intel x64).</p>
<p>Entware comes with a precompiled 5.26.1 (Jan 2018) that allowes building shared XS code. Note that this installation does <b>not</b> use a site_perl folder. The available &quot;cpan&quot; works. If all required development packages are installed too, also for XS.</p>
<p>Installing perl from the Community package center:</p>
<ul> <li>Using your favourite browser open the DSM management page and start the Package Center.</li> <li>In Settings, add the following Package Sources:  <pre>  Name:     Community
  Location: https://synopackage.com/repository/spk/All
    </pre> </li> <li>Still in Settings, in Channel Update, select Beta Channel.</li>
</ul>
<p>To complete the development environment, install make and gcc</p>

<pre> ds220# opkg install make gcc
</pre>
<p>Then, optionally, make sure you use the more recent bash and gawk.</p>

<pre> ds220# opkg install bash gawk
 ds220# cd /usr/bin
 ds220# mv bash bash.syno
 ds220# ln -s /opt/bin/bash .
</pre>
<p>In order to have Configure find the required libraries</p>

<pre> ds220# cd /opt/lib
 ds220# ln -s libcrypt.so.?       libcrypt.so
 ds220# ln -s libdl.so.?          libdl.so
 ds220# ln -s libgdbm.so.?        libgdbm.so
 ds220# ln -s libgdbm_compat.so.? libgdbm_compat.so
 ds220# ln -s libm.so.?           libm.so
 ds220# ln -s libpthread.so.?     libpthread.so
 ds220# ln -s libutil.so.?        libutil.so
</pre>
<p><i>DSM 6</i></p>
<p>Using iPkg has been deprecated on DSM 6, but an alternative is available for DSM 6: entware/opkg. For instructions on how to use that, please read Install Entware-ng on Synology NAS &lt;https://github.com/Entware-ng/Entware-ng/wiki/Install-on-Synology-NAS&gt;</p>
<p>That sadly does not (yet) work on QorIQ. At the moment of writing, the supported architectures are armv5, armv7, mipsel, wl500g, x86_32, and x86_64. Check here &lt;https://pkg.entware.net/binaries/&gt; for supported platforms.</p>
<p>Entware-ng comes with a precompiled 5.24.1 (June 2017) that allowes building shared XS code. Note that this installation does <b>not</b> use a site_perl folder. The available &quot;cpan&quot; works. If all required development packages are installed too, also for XS.</p>
<p><i>DSM 5</i></p>
<p>As DSM is a trimmed-down Linux system, it lacks many of the tools and libraries commonly found on Linux. The basic tools like sh, cp, rm, etc. are implemented using BusyBox &lt;https://en.wikipedia.org/wiki/BusyBox&gt;.</p>
<ul> <li>Using your favourite browser open the DSM management page and start the Package Center.</li> <li>If you want to smoke test Perl, install &quot;Perl&quot;.</li> <li>In Settings, add the following Package Sources:  <pre>  https://www.cphub.net
  http://packages.quadrat4.de
    </pre> <p>As these two are both discontinued, it is unlikely you will be able to set up a build environment on DSM 5.</p> </li> <li>Still in Settings, in Channel Update, select Beta Channel.</li> <li>Press Refresh. In the left panel the item &quot;Community&quot; will appear. Click it. Select &quot;Bootstrap Installer Beta&quot; and install it.</li> <li>Likewise, install &quot;iPKGui Beta&quot;. <p>The application window should now show an icon for iPKGui.</p> </li> <li>Start iPKGui. Install the packages &quot;make&quot;, &quot;gcc&quot; and &quot;coreutils&quot;. <p>If you want to smoke test Perl, install &quot;patch&quot;.</p> </li>
</ul>
<p>The next step is to add some symlinks to system libraries. For example, the development software expect a library &quot;libm.so&quot; that normally is a symlink to &quot;libm.so.6&quot;. Synology only provides the latter and not the symlink.</p>
<p>Here the actual architecture of the Synology system matters. You have to find out where the gcc libraries have been installed. Look in /opt for a directory similar to arm-none-linux-gnueab or powerpc-linux-gnuspe. In the instructions below I'll use powerpc-linux-gnuspe as an example.</p>
<ul> <li>On the DSM management page start the Control Panel.</li> <li>Click Terminal, and enable SSH service.</li> <li>Close Terminal and the Control Panel.</li> <li>Open a shell on the Synology using ssh and become root.</li> <li>Execute the following commands:  <pre>  cd /lib
  ln -s libm.so.6 libm.so
  ln -s libcrypt.so.1 libcrypt.so
  ln -s libdl.so.2 libdl.so
  cd /opt/powerpc-linux-gnuspe/lib  (or
                                    /opt/arm-none-linux-gnueabi/lib)
  ln -s /lib/libdl.so.2 libdl.so
    </pre> </li>
</ul>
<p><b>WARNING:</b> When you perform a system software upgrade, these links will disappear and need to be re-established.</p> <h3>Compiling Perl 5</h3>
<p>When the build environment has been set up, building and testing Perl is straightforward. The only thing you need to do is download the sources as usual, and add a file Policy.sh as follows:</p>

<pre>  # Administrivia.
  perladmin=&quot;your.email@goes.here&quot;
  # Install Perl in a tree in /opt/perl instead of /opt/bin.
  prefix=/opt/perl
  # Select the compiler. Note that there is no 'cc' alias or link
  # on older DSM versions
  cc=gcc
  awk=/opt/bin/gawk
  # Build flags. Optional
  ccflags=&quot;-DDEBUGGING&quot;
  # Library and include paths.
  locincpth=&quot;/opt/include&quot;
  loclibpth=&quot;/opt/lib /usr/local/lib /usr/lib&quot;
  libpth=&quot;/opt/lib /usr/local/lib /usr/lib&quot;
</pre>
<p>You may want to create the destination directory and give it the right permissions before installing, thus eliminating the need to build Perl as a super user.</p>
<p>In the directory where you unpacked the sources, issue the familiar commands:</p>

<pre>  $ bash ./Configure -Dusedevel -Duseshrplib -Duse64bitall -des
  $ make -j2
  $ env TEST_JOBS=2 make test_harness
  $ make install
</pre> <h3>Known problems</h3>
<p><i>Configure</i></p>
<p>The GNU C-compiler might spit out unexpected stuff under -v, which causes the analysis of cppsymbols to fail because of unmatched quotes.</p>
<p>You'll note if config.sh fails with a syntax error.</p>
<p><i>Build</i></p>
<dl> 
<dt>Error message &quot;No error definitions found&quot;.</dt> 
<dd>This error is generated when it is not possible to find the local definitions for error codes, due to the uncommon structure of the Synology file system. <p>This error was fixed in the Perl development git for version 5.19, commit 7a8f1212e5482613c8a5b0402528e3105b26ff24.</p> </dd>
</dl>
<p><i>Failing tests</i></p>
<dl> 
<dt><i>ext/DynaLoader/t/DynaLoader.t</i></dt> 
<dd>One subtest fails due to the uncommon structure of the Synology file system. The file <i>/lib/glibc.so</i> is missing. <p><b>WARNING:</b> Do not symlink <i>/lib/glibc.so.6</i> to <i>/lib/glibc.so</i> or some system components will start to fail.</p> </dd>
</dl> <h3>Smoke testing Perl</h3>
<p>If building completes successfully, you can set up smoke testing as described in the Test::Smoke documentation.</p>
<p>For smoke testing you need a running Perl. You can either install the Synology supplied package for Perl 5.8.6, or build and install your own, much more recent version.</p>
<p>Note that I could not run successful smokes when initiated by the Synology Task Scheduler. I resorted to initiating the smokes via a cron job run on another system, using ssh:</p>

<pre>  ssh nas1 wrk/Test-Smoke/smoke/smokecurrent.sh
</pre>
<p><i>Local patches</i></p>
<p>When local patches are applied with smoke testing, the test driver will automatically request regeneration of certain tables after the patches are applied. The Synology supplied Perl 5.8.6 (at least on the DS413) <b>is NOT capable</b> of generating these tables. It will generate opcodes with bogus values, causing the build to fail.</p>
<p>You can prevent regeneration by adding the setting</p>

<pre>  'flags' =&gt; 0,
</pre>
<p>to the smoke config, or by adding another patch that inserts</p>

<pre>  exit 0 if $] == 5.008006;
</pre>
<p>in the beginning of the &quot;regen.pl&quot; program.</p> <h3>Adding libraries</h3>
<p>The above procedure describes a basic environment and hence results in a basic Perl. If you want to add additional libraries to Perl, you may need some extra settings.</p>
<p>For example, the basic Perl does not have any of the DB libraries (db, dbm, ndbm, gdsm). You can add these using iPKGui, however, you need to set environment variable LD_LIBRARY_PATH to the appropriate value:</p>

<pre>  LD_LIBRARY_PATH=/lib:/opt/lib
  export LD_LIBRARY_PATH
</pre>
<p>This setting needs to be in effect while Perl is built, but also when the programs are run.</p> <h2>REVISION</h2>
<p>July 2022, for DSM 5.1.5022 and DSM 6.1-15101-4, and DSM-7.1-42661-3.</p> <h2>AUTHOR</h2>
<p>Johan Vromans &lt;jvromans@squirrel.nl&gt; H. Merijn Brand &lt;cpan@tux.freedom.nl&gt;</p>
