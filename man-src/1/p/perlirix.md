---

title: "perlirix(1)"
name: "perlirix"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlirix/"
description: "perlirix – Perl version 5 on Irix systems"
---

<p>perlirix – Perl version 5 on Irix systems</p> <h2>DESCRIPTION</h2>
<p>This document describes various features of Irix that will affect how Perl version 5 (hereafter just Perl) is compiled and/or runs.</p> <h3>Building 32-bit Perl in Irix</h3>
<p>Use</p>

<pre>        sh Configure -Dcc='cc -n32'
</pre>
<p>to compile Perl 32-bit. Don't bother with -n32 unless you have 7.1 or later compilers (use cc -version to check).</p>
<p>(Building 'cc -n32' is the default.)</p> <h3>Building 64-bit Perl in Irix</h3>
<p>Use</p>

<pre>        sh Configure -Dcc='cc -64' -Duse64bitint
</pre>
<p>This requires require a 64-bit MIPS CPU (R8000, R10000, ...)</p>
<p>You can also use</p>

<pre>        sh Configure -Dcc='cc -64' -Duse64bitall
</pre>
<p>but that makes no difference compared with the -Duse64bitint because of the &quot;cc -64&quot;.</p>
<p>You can also do</p>

<pre>        sh Configure -Dcc='cc -n32' -Duse64bitint
</pre>
<p>to use long longs for the 64-bit integer type, in case you don't have a 64-bit CPU.</p>
<p>If you are using gcc, just</p>

<pre>        sh Configure -Dcc=gcc -Duse64bitint
</pre>
<p>should be enough, the Configure should automatically probe for the correct 64-bit settings.</p> <h3>About Compiler Versions of Irix</h3>
<p>Some Irix cc versions, e.g. 7.3.1.1m (try cc -version) have been known to have issues (coredumps) when compiling perl.c. If you've used -OPT:fast_io=ON and this happens, try removing it. If that fails, or you didn't use that, then try adjusting other optimization options (-LNO, -INLINE, -O3 to -O2, et cetera). The compiler bug has been reported to SGI. (Allen Smith &lt;easmith@beatrice.rutgers.edu&gt;)</p> <h3>Linker Problems in Irix</h3>
<p>If you get complaints about so_locations then search in the file hints/irix_6.sh for &quot;lddflags&quot; and do the suggested adjustments. (David Billinghurst &lt;David.Billinghurst@riotinto.com.au&gt;)</p> <h3>Malloc in Irix</h3>
<p>Do not try to use Perl's malloc, this will lead into very mysterious errors (especially with -Duse64bitall).</p> <h3>Building with threads in Irix</h3>
<p>Run Configure with -Duseithreads which will configure Perl with the Perl 5.8.0 &quot;interpreter threads&quot;, see threads.</p>
<p>For Irix 6.2 with perl threads, you have to have the following patches installed:</p>

<pre>        1404 Irix 6.2 Posix 1003.1b man pages
        1645 Irix 6.2 &amp; 6.3 POSIX header file updates
        2000 Irix 6.2 Posix 1003.1b support modules
        2254 Pthread library fixes
        2401 6.2 all platform kernel rollup
</pre>
<p><b>IMPORTANT</b>: Without patch 2401, a kernel bug in Irix 6.2 will cause your machine to panic and crash when running threaded perl. Irix 6.3 and later are okay.</p>

<pre>    Thanks to Hannu Napari &lt;Hannu.Napari@hut.fi&gt; for the IRIX
    pthreads patches information.
</pre> <h3>Irix 5.3</h3>
<p>While running Configure and when building, you are likely to get quite a few of these warnings:</p>

<pre>  ld:
  The shared object /usr/lib/libm.so did not resolve any symbols.
        You may want to remove it from your link line.
</pre>
<p>Ignore them: in IRIX 5.3 there is no way to quieten ld about this.</p>
<p>During compilation you will see this warning from toke.c:</p>

<pre>  uopt: Warning: Perl_yylex: this procedure not optimized because it
        exceeds size threshold; to optimize this procedure, use -Olimit
        option with value &gt;= 4252.
</pre>
<p>Ignore the warning.</p>
<p>In IRIX 5.3 and with Perl 5.8.1 (Perl 5.8.0 didn't compile in IRIX 5.3) the following failures are known.</p>

<pre> Failed Test                  Stat Wstat Total Fail  Failed|Failing List
 -----------------------------------------------------------------------
 ../ext/List/Util/t/shuffle.t    0   139    ??   ??       %  ??
 ../lib/Math/Trig.t            255 65280    29   12  41.38%  24-29
 ../lib/sort.t                   0   138   119   72  60.50%  48-119
 56 tests and 474 subtests skipped.
 Failed 3/811 test scripts, 99.63% okay. 78/75813 subtests failed,
    99.90% okay.
</pre>
<p>They are suspected to be compiler errors (at least the shuffle.t failure is known from some IRIX 6 setups) and math library errors (the Trig.t failure), but since IRIX 5 is long since end-of-lifed, further fixes for the IRIX are unlikely. If you can get gcc for 5.3, you could try that, too, since gcc in IRIX 6 is a known workaround for at least the shuffle.t and sort.t failures.</p> <h2>AUTHOR</h2>
<p>Jarkko Hietaniemi &lt;jhi@iki.fi&gt;</p>
<p>Please report any errors, updates, or suggestions to &lt;https://github.com/Perl/perl5/issues&gt;.</p>
