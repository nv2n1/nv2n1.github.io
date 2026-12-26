---

title: "perlqnx(1)"
name: "perlqnx"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlqnx/"
description: "perlqnx – Perl version 5 on QNX"
---

<p>perlqnx – Perl version 5 on QNX</p> <h2>DESCRIPTION</h2>
<p>As of perl5.7.2 all tests pass under:</p>

<pre>  QNX 4.24G
  Watcom 10.6 with Beta/970211.wcc.update.tar.F
  socket3r.lib Nov21 1996.
</pre>
<p>As of perl5.8.1 there is at least one test still failing.</p>
<p>Some tests may complain under known circumstances.</p>
<p>See below and hints/qnx.sh for more information.</p>
<p>Under QNX 6.2.0 there are still a few tests which fail. See below and hints/qnx.sh for more information.</p> <h3>Required Software for Compiling Perl on QNX4</h3>
<p>As with many unix ports, this one depends on a few &quot;standard&quot; unix utilities which are not necessarily standard for QNX4.</p>
<dl> 
<dt>/bin/sh</dt> 
<dd>This is used heavily by Configure and then by perl itself. QNX4's version is fine, but Configure will choke on the 16-bit version, so if you are running QNX 4.22, link /bin/sh to /bin32/ksh</dd> 
<dt>ar</dt> 
<dd>This is the standard unix library builder. We use wlib. With Watcom 10.6, when wlib is linked as &quot;ar&quot;, it behaves like ar and all is fine. Under 9.5, a cover is required. One is included in ../qnx</dd> 
<dt>nm</dt> 
<dd>This is used (optionally) by configure to list the contents of libraries. I will generate a cover function on the fly in the UU directory.</dd> 
<dt>cpp</dt> 
<dd>Configure and perl need a way to invoke a C preprocessor. I have created a simple cover for cc which does the right thing. Without this, Configure will create its own wrapper which works, but it doesn't handle some of the command line arguments that perl will throw at it.</dd> 
<dt>make</dt> 
<dd>You really need GNU make to compile this. GNU make ships by default with QNX 4.23, but you can get it from quics for earlier versions.</dd>
</dl> <h3>Outstanding Issues with Perl on QNX4</h3>
<p>There is no support for dynamically linked libraries in QNX4.</p>
<p>If you wish to compile with the Socket extension, you need to have the TCP/IP toolkit, and you need to make sure that -lsocket locates the correct copy of socket3r.lib. Beware that the Watcom compiler ships with a stub version of socket3r.lib which has very little functionality. Also beware the order in which wlink searches directories for libraries. You may have /usr/lib/socket3r.lib pointing to the correct library, but wlink may pick up /usr/watcom/10.6/usr/lib/socket3r.lib instead. Make sure they both point to the correct library, that is, /usr/tcptk/current/usr/lib/socket3r.lib.</p>
<p>The following tests may report errors under QNX4:</p>
<p>dist/Cwd/Cwd.t will complain if `pwd` and cwd don't give the same results. cwd calls `fullpath -t`, so if you cd `fullpath -t` before running the test, it will pass.</p>
<p>lib/File/Find/taint.t will complain if '.' is in your PATH. The PATH test is triggered because cwd calls `fullpath -t`.</p>
<p>ext/IO/lib/IO/t/io_sock.t: Subtests 14 and 22 are skipped due to the fact that the functionality to read back the non-blocking status of a socket is not implemented in QNX's TCP/IP. This has been reported to QNX and it may work with later versions of TCP/IP.</p>
<p>t/io/tell.t: Subtest 27 is failing. We are still investigating.</p> <h3>QNX auxiliary files</h3>
<p>The files in the &quot;qnx&quot; directory are:</p>
<dl> 
<dt>qnx/ar</dt> 
<dd>A script that emulates the standard unix archive (aka library) utility. Under Watcom 10.6, ar is linked to wlib and provides the expected interface. With Watcom 9.5, a cover function is required. This one is fairly crude but has proved adequate for compiling perl.</dd> 
<dt>qnx/cpp</dt> 
<dd>A script that provides C preprocessing functionality. Configure can generate a similar cover, but it doesn't handle all the command-line options that perl throws at it. This might be reasonably placed in /usr/local/bin.</dd>
</dl> <h3>Outstanding issues with perl under QNX6</h3>
<p>The following tests are still failing for Perl 5.8.1 under QNX 6.2.0:</p>

<pre>  op/sprintf.........................FAILED at test 91
  lib/Benchmark......................FAILED at test 26
</pre>
<p>This is due to a bug in the C library's printf routine. printf(&quot;'%e'&quot;, 0. ) produces '0.000000e+0', but ANSI requires '0.000000e+00'. QNX has acknowledged the bug.</p> <h3>Cross-compilation</h3>
<p>Perl supports cross-compiling to QNX NTO through the Native Development Kit (NDK) for the Blackberry 10. This means that you can cross-compile for both ARM and x86 versions of the platform.</p>
<p><i>Setting up a cross-compilation environment</i></p>
<p>You can download the NDK from &lt;http://developer.blackberry.com/native/downloads/&gt;.</p>
<p>See &lt;http://developer.blackberry.com/native/documentation/cascades/getting_started/setting_up.html&gt; for instructions to set up your device prior to attempting anything else.</p>
<p>Once you've installed the NDK and set up your device, all that's left to do is setting up the device and the cross-compilation environment. Blackberry provides a script, &quot;bbndk-env.sh&quot; (occasionally named something like &quot;bbndk-env_10_1_0_4828.sh&quot;) which can be used to do this. However, there's a bit of a snag that we have to work through: The script modifies PATH so that 'gcc' or 'ar' point to their cross-compilation equivalents, which screws over the build process.</p>
<p>So instead you'll want to do something like this:</p>

<pre>    $ orig_path=$PATH
    $ source $location_of_bbndk/bbndk-env*.sh
    $ export PATH=&quot;$orig_path:$PATH&quot;
</pre>
<p>Besides putting the cross-compiler and the rest of the toolchain in your PATH, this will also provide the QNX_TARGET variable, which we will pass to Configure through -Dsysroot.</p>
<p><i>Preparing the target system</i></p>
<p>It's quite possible that the target system doesn't have a readily available /tmp, so it's generally safer to do something like this:</p>

<pre> $ ssh $TARGETUSER@$TARGETHOST 'rm -rf perl; mkdir perl; mkdir perl/tmp'
 $ export TARGETDIR=`ssh $TARGETUSER@$TARGETHOST pwd`/perl
 $ export TARGETENV=&quot;export TMPDIR=$TARGETDIR/tmp; &quot;
</pre>
<p>Later on, we'll pass this to Configure through -Dtargetenv</p>
<p><i>Calling Configure</i></p>
<p>If you are targetting an ARM device -- which currently includes the vast majority of phones and tablets -- you'll want to pass -Dcc=arm-unknown-nto-qnx8.0.0eabi-gcc to Configure. Alternatively, if you are targetting an x86 device, or using the simulator provided with the NDK, you should specify -Dcc=ntox86-gcc instead.</p>
<p>A sample Configure invocation looks something like this:</p>

<pre>    ./Configure -des -Dusecrosscompile \
        -Dsysroot=$QNX_TARGET          \
        -Dtargetdir=$TARGETDIR         \
        -Dtargetenv=&quot;$TARGETENV&quot;       \
        -Dcc=ntox86-gcc                \
        -Dtarghost=... # Usual cross-compilation options
</pre> <h2>AUTHOR</h2>
<p>Norton T. Allen (allen@huarp.harvard.edu)</p>
