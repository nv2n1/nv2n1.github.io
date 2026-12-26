---

title: "perl5101delta(1)"
name: "perl5101delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5101delta/"
description: "perl5101delta – what is new for perl v5.10.1"
---

<p>perl5101delta – what is new for perl v5.10.1</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.10.0 release and the 5.10.1 release.</p>
<p>If you are upgrading from an earlier release such as 5.8.8, first read the perl5100delta, which describes differences between 5.8.8 and 5.10.0</p> <h2>Incompatible Changes</h2> <h3>Switch statement changes</h3>
<p>The handling of complex expressions by the &quot;given&quot;/&quot;when&quot; switch statement has been enhanced. There are two new cases where &quot;when&quot; now interprets its argument as a boolean, instead of an expression to be used in a smart match:</p>
<dl> 
<dt>flip-flop operators</dt> 
<dd>The &quot;..&quot; and &quot;...&quot; flip-flop operators are now evaluated in boolean context, following their usual semantics; see &quot;Range Operators&quot; in perlop. <p>Note that, as in perl 5.10.0, &quot;when (1..10)&quot; will not work to test whether a given value is an integer between 1 and 10; you should use &quot;when ([1..10])&quot; instead (note the array reference).</p> <p>However, contrary to 5.10.0, evaluating the flip-flop operators in boolean context ensures it can now be useful in a when(), notably for implementing bistable conditions, like in:</p>  <pre>    when (/^=begin/ .. /^=end/) {
      # do something
    }
    </pre> </dd> 
<dt>defined-or operator</dt> 
<dd>A compound expression involving the defined-or operator, as in &quot;when (expr1 // expr2)&quot;, will be treated as boolean if the first expression is boolean. (This just extends the existing rule that applies to the regular or operator, as in &quot;when (expr1 || expr2)&quot;.)</dd>
</dl>
<p>The next section details more changes brought to the semantics to the smart match operator, that naturally also modify the behaviour of the switch statements where smart matching is implicitly used.</p> <h3>Smart match changes</h3>
<p><i>Changes to type-based dispatch</i></p>
<p>The smart match operator &quot;~~&quot; is no longer commutative. The behaviour of a smart match now depends primarily on the type of its right hand argument. Moreover, its semantics have been adjusted for greater consistency or usefulness in several cases. While the general backwards compatibility is maintained, several changes must be noted:</p>
<ul> <li>Code references with an empty prototype are no longer treated specially. They are passed an argument like the other code references (even if they choose to ignore it).</li> <li>&quot;%hash ~~ sub {}&quot; and &quot;@array ~~ sub {}&quot; now test that the subroutine returns a true value for each key of the hash (or element of the array), instead of passing the whole hash or array as a reference to the subroutine.</li> <li>Due to the commutativity breakage, code references are no longer treated specially when appearing on the left of the &quot;~~&quot; operator, but like any vulgar scalar.</li> <li>&quot;undef ~~ %hash&quot; is always false (since &quot;undef&quot; can't be a key in a hash). No implicit conversion to &quot;&quot; is done (as was the case in perl 5.10.0).</li> <li>&quot;$scalar ~~ @array&quot; now always distributes the smart match across the elements of the array. It's true if one element in @array verifies &quot;$scalar ~~ $element&quot;. This is a generalization of the old behaviour that tested whether the array contained the scalar.</li>
</ul>
<p>The full dispatch table for the smart match operator is given in &quot;Smart matching in detail&quot; in perlsyn.</p>
<p><i>Smart match and overloading</i></p>
<p>According to the rule of dispatch based on the rightmost argument type, when an object overloading &quot;~~&quot; appears on the right side of the operator, the overload routine will always be called (with a 3rd argument set to a true value, see overload.) However, when the object will appear on the left, the overload routine will be called only when the rightmost argument is a simple scalar. This way distributivity of smart match across arrays is not broken, as well as the other behaviours with complex types (coderefs, hashes, regexes). Thus, writers of overloading routines for smart match mostly need to worry only with comparing against a scalar, and possibly with stringification overloading; the other common cases will be automatically handled consistently.</p>
<p>&quot;~~&quot; will now refuse to work on objects that do not overload it (in order to avoid relying on the object's underlying structure). (However, if the object overloads the stringification or the numification operators, and if overload fallback is active, it will be used instead, as usual.)</p> <h3>Other incompatible changes</h3>
<ul> <li>The semantics of &quot;use feature :5.10*&quot; have changed slightly. See &quot;Modules and Pragmata&quot; for more information.</li> <li>It is now a run-time error to use the smart match operator &quot;~~&quot; with an object that has no overload defined for it. (This way &quot;~~&quot; will not break encapsulation by matching against the object's internal representation as a reference.)</li> <li>The version control system used for the development of the perl interpreter has been switched from Perforce to git. This is mainly an internal issue that only affects people actively working on the perl core; but it may have minor external visibility, for example in some of details of the output of &quot;perl -V&quot;. See perlrepository for more information.</li> <li>The internal structure of the &quot;ext/&quot; directory in the perl source has been reorganised. In general, a module &quot;Foo::Bar&quot; whose source was stored under <i>ext/Foo/Bar/</i> is now located under <i>ext/Foo-Bar/</i>. Also, some modules have been moved from <i>lib/</i> to <i>ext/</i>. This is purely a source tarball change, and should make no difference to the compilation or installation of perl, unless you have a very customised build process that explicitly relies on this structure, or which hard-codes the &quot;nonxs_ext&quot; <i>Configure</i> parameter. Specifically, this change does not by default alter the location of any files in the final installation.</li> <li>As part of the &quot;Test::Harness&quot; 2.x to 3.x upgrade, the experimental &quot;Test::Harness::Straps&quot; module has been removed. See &quot;Updated Modules&quot; for more details.</li> <li>As part of the &quot;ExtUtils::MakeMaker&quot; upgrade, the &quot;ExtUtils::MakeMaker::bytes&quot; and &quot;ExtUtils::MakeMaker::vmsish&quot; modules have been removed from this distribution.</li> <li>&quot;Module::CoreList&quot; no longer contains the %:patchlevel hash.</li> <li>This one is actually a change introduced in 5.10.0, but it was missed from that release's perldelta, so it is mentioned here instead. <p>A bugfix related to the handling of the &quot;/m&quot; modifier and &quot;qr&quot; resulted in a change of behaviour between 5.8.x and 5.10.0:</p>  <pre>    # matches in 5.8.x, doesn't match in 5.10.0
    $re = qr/^bar/; &quot;foo\nbar&quot; =~ /$re/m;
    </pre> </li>
</ul> <h2>Core Enhancements</h2> <h3>Unicode Character Database 5.1.0</h3>
<p>The copy of the Unicode Character Database included in Perl 5.10.1 has been updated to 5.1.0 from 5.0.0. See &lt;http://www.unicode.org/versions/Unicode5.1.0/#Notable_Changes&gt; for the notable changes.</p> <h3>A proper interface for pluggable Method Resolution Orders</h3>
<p>As of Perl 5.10.1 there is a new interface for plugging and using method resolution orders other than the default (linear depth first search). The C3 method resolution order added in 5.10.0 has been re-implemented as a plugin, without changing its Perl-space interface. See perlmroapi for more information.</p> <h3>The &quot;overloading&quot; pragma</h3>
<p>This pragma allows you to lexically disable or enable overloading for some or all operations. (Yuval Kogman)</p> <h3>Parallel tests</h3>
<p>The core distribution can now run its regression tests in parallel on Unix-like platforms. Instead of running &quot;make test&quot;, set &quot;TEST_JOBS&quot; in your environment to the number of tests to run in parallel, and run &quot;make test_harness&quot;. On a Bourne-like shell, this can be done as</p>

<pre>    TEST_JOBS=3 make test_harness  # Run 3 tests in parallel
</pre>
<p>An environment variable is used, rather than parallel make itself, because TAP::Harness needs to be able to schedule individual non-conflicting test scripts itself, and there is no standard interface to &quot;make&quot; utilities to interact with their job schedulers.</p>
<p>Note that currently some test scripts may fail when run in parallel (most notably &quot;ext/IO/t/io_dir.t&quot;). If necessary run just the failing scripts again sequentially and see if the failures go away.</p> <h3>DTrace support</h3>
<p>Some support for DTrace has been added. See &quot;DTrace support&quot; in <i>INSTALL</i>.</p> <h3>Support for &quot;configure_requires&quot; in CPAN module metadata</h3>
<p>Both &quot;CPAN&quot; and &quot;CPANPLUS&quot; now support the &quot;configure_requires&quot; keyword in the &quot;META.yml&quot; metadata file included in most recent CPAN distributions. This allows distribution authors to specify configuration prerequisites that must be installed before running <i>Makefile.PL</i> or <i>Build.PL</i>.</p>
<p>See the documentation for &quot;ExtUtils::MakeMaker&quot; or &quot;Module::Build&quot; for more on how to specify &quot;configure_requires&quot; when creating a distribution for CPAN.</p> <h2>Modules and Pragmata</h2> <h3>New Modules and Pragmata</h3>
<dl> 
<dt>&quot;autodie&quot;</dt> 
<dd>This is a new lexically-scoped alternative for the &quot;Fatal&quot; module. The bundled version is 2.06_01. Note that in this release, using a string eval when &quot;autodie&quot; is in effect can cause the autodie behaviour to leak into the surrounding scope. See &quot;BUGS&quot; in autodie for more details.</dd> 
<dt>&quot;Compress::Raw::Bzip2&quot;</dt> 
<dd>This has been added to the core (version 2.020).</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>This pragma establishes an ISA relationship with base classes at compile time. It provides the key feature of &quot;base&quot; without the feature creep.</dd> 
<dt>&quot;Parse::CPAN::Meta&quot;</dt> 
<dd>This has been added to the core (version 1.39).</dd>
</dl> <h3>Pragmata Changes</h3>
<dl> 
<dt>&quot;attributes&quot;</dt> 
<dd>Upgraded from version 0.08 to 0.09.</dd> 
<dt>&quot;attrs&quot;</dt> 
<dd>Upgraded from version 1.02 to 1.03.</dd> 
<dt>&quot;base&quot;</dt> 
<dd>Upgraded from version 2.13 to 2.14. See parent for a replacement.</dd> 
<dt>&quot;bigint&quot;</dt> 
<dd>Upgraded from version 0.22 to 0.23.</dd> 
<dt>&quot;bignum&quot;</dt> 
<dd>Upgraded from version 0.22 to 0.23.</dd> 
<dt>&quot;bigrat&quot;</dt> 
<dd>Upgraded from version 0.22 to 0.23.</dd> 
<dt>&quot;charnames&quot;</dt> 
<dd>Upgraded from version 1.06 to 1.07. <p>The Unicode <i>NameAliases.txt</i> database file has been added. This has the effect of adding some extra &quot;\N&quot; character names that formerly wouldn't have been recognised; for example, &quot;\N{LATIN CAPITAL LETTER GHA}&quot;.</p> </dd> 
<dt>&quot;constant&quot;</dt> 
<dd>Upgraded from version 1.13 to 1.17.</dd> 
<dt>&quot;feature&quot;</dt> 
<dd>The meaning of the &quot;:5.10&quot; and &quot;:5.10.X&quot; feature bundles has changed slightly. The last component, if any (i.e. &quot;X&quot;) is simply ignored. This is predicated on the assumption that new features will not, in general, be added to maintenance releases. So &quot;:5.10&quot; and &quot;:5.10.X&quot; have identical effect. This is a change to the behaviour documented for 5.10.0.</dd> 
<dt>&quot;fields&quot;</dt> 
<dd>Upgraded from version 2.13 to 2.14 (this was just a version bump; there were no functional changes).</dd> 
<dt>&quot;lib&quot;</dt> 
<dd>Upgraded from version 0.5565 to 0.62.</dd> 
<dt>&quot;open&quot;</dt> 
<dd>Upgraded from version 1.06 to 1.07.</dd> 
<dt>&quot;overload&quot;</dt> 
<dd>Upgraded from version 1.06 to 1.07.</dd> 
<dt>&quot;overloading&quot;</dt> 
<dd>See &quot;The &quot;overloading&quot; pragma&quot; above.</dd> 
<dt>&quot;version&quot;</dt> 
<dd>Upgraded from version 0.74 to 0.77.</dd>
</dl> <h3>Updated Modules</h3>
<dl> 
<dt>&quot;Archive::Extract&quot;</dt> 
<dd>Upgraded from version 0.24 to 0.34.</dd> 
<dt>&quot;Archive::Tar&quot;</dt> 
<dd>Upgraded from version 1.38 to 1.52.</dd> 
<dt>&quot;Attribute::Handlers&quot;</dt> 
<dd>Upgraded from version 0.79 to 0.85.</dd> 
<dt>&quot;AutoLoader&quot;</dt> 
<dd>Upgraded from version 5.63 to 5.68.</dd> 
<dt>&quot;AutoSplit&quot;</dt> 
<dd>Upgraded from version 1.05 to 1.06.</dd> 
<dt>&quot;B&quot;</dt> 
<dd>Upgraded from version 1.17 to 1.22.</dd> 
<dt>&quot;B::Debug&quot;</dt> 
<dd>Upgraded from version 1.05 to 1.11.</dd> 
<dt>&quot;B::Deparse&quot;</dt> 
<dd>Upgraded from version 0.83 to 0.89.</dd> 
<dt>&quot;B::Lint&quot;</dt> 
<dd>Upgraded from version 1.09 to 1.11.</dd> 
<dt>&quot;B::Xref&quot;</dt> 
<dd>Upgraded from version 1.01 to 1.02.</dd> 
<dt>&quot;Benchmark&quot;</dt> 
<dd>Upgraded from version 1.10 to 1.11.</dd> 
<dt>&quot;Carp&quot;</dt> 
<dd>Upgraded from version 1.08 to 1.11.</dd> 
<dt>&quot;CGI&quot;</dt> 
<dd>Upgraded from version 3.29 to 3.43. (also includes the &quot;default_value for <b>popup_menu()</b>&quot; fix from 3.45).</dd> 
<dt>&quot;Compress::Zlib&quot;</dt> 
<dd>Upgraded from version 2.008 to 2.020.</dd> 
<dt>&quot;CPAN&quot;</dt> 
<dd>Upgraded from version 1.9205 to 1.9402. &quot;CPAN::FTP&quot; has a local fix to stop it being too verbose on download failure.</dd> 
<dt>&quot;CPANPLUS&quot;</dt> 
<dd>Upgraded from version 0.84 to 0.88.</dd> 
<dt>&quot;CPANPLUS::Dist::Build&quot;</dt> 
<dd>Upgraded from version 0.06_02 to 0.36.</dd> 
<dt>&quot;Cwd&quot;</dt> 
<dd>Upgraded from version 3.25_01 to 3.30.</dd> 
<dt>&quot;Data::Dumper&quot;</dt> 
<dd>Upgraded from version 2.121_14 to 2.124.</dd> 
<dt>&quot;DB&quot;</dt> 
<dd>Upgraded from version 1.01 to 1.02.</dd> 
<dt>&quot;DB_File&quot;</dt> 
<dd>Upgraded from version 1.816_1 to 1.820.</dd> 
<dt>&quot;Devel::PPPort&quot;</dt> 
<dd>Upgraded from version 3.13 to 3.19.</dd> 
<dt>&quot;Digest::MD5&quot;</dt> 
<dd>Upgraded from version 2.36_01 to 2.39.</dd> 
<dt>&quot;Digest::SHA&quot;</dt> 
<dd>Upgraded from version 5.45 to 5.47.</dd> 
<dt>&quot;DirHandle&quot;</dt> 
<dd>Upgraded from version 1.01 to 1.03.</dd> 
<dt>&quot;Dumpvalue&quot;</dt> 
<dd>Upgraded from version 1.12 to 1.13.</dd> 
<dt>&quot;DynaLoader&quot;</dt> 
<dd>Upgraded from version 1.08 to 1.10.</dd> 
<dt>&quot;Encode&quot;</dt> 
<dd>Upgraded from version 2.23 to 2.35.</dd> 
<dt>&quot;Errno&quot;</dt> 
<dd>Upgraded from version 1.10 to 1.11.</dd> 
<dt>&quot;Exporter&quot;</dt> 
<dd>Upgraded from version 5.62 to 5.63.</dd> 
<dt>&quot;ExtUtils::CBuilder&quot;</dt> 
<dd>Upgraded from version 0.21 to 0.2602.</dd> 
<dt>&quot;ExtUtils::Command&quot;</dt> 
<dd>Upgraded from version 1.13 to 1.16.</dd> 
<dt>&quot;ExtUtils::Constant&quot;</dt> 
<dd>Upgraded from 0.20 to 0.22. (Note that neither of these versions are available on CPAN.)</dd> 
<dt>&quot;ExtUtils::Embed&quot;</dt> 
<dd>Upgraded from version 1.27 to 1.28.</dd> 
<dt>&quot;ExtUtils::Install&quot;</dt> 
<dd>Upgraded from version 1.44 to 1.54.</dd> 
<dt>&quot;ExtUtils::MakeMaker&quot;</dt> 
<dd>Upgraded from version 6.42 to 6.55_02. <p>Note that &quot;ExtUtils::MakeMaker::bytes&quot; and &quot;ExtUtils::MakeMaker::vmsish&quot; have been removed from this distribution.</p> </dd> 
<dt>&quot;ExtUtils::Manifest&quot;</dt> 
<dd>Upgraded from version 1.51_01 to 1.56.</dd> 
<dt>&quot;ExtUtils::ParseXS&quot;</dt> 
<dd>Upgraded from version 2.18_02 to 2.2002.</dd> 
<dt>&quot;Fatal&quot;</dt> 
<dd>Upgraded from version 1.05 to 2.06_01. See also the new pragma &quot;autodie&quot;.</dd> 
<dt>&quot;File::Basename&quot;</dt> 
<dd>Upgraded from version 2.76 to 2.77.</dd> 
<dt>&quot;File::Compare&quot;</dt> 
<dd>Upgraded from version 1.1005 to 1.1006.</dd> 
<dt>&quot;File::Copy&quot;</dt> 
<dd>Upgraded from version 2.11 to 2.14.</dd> 
<dt>&quot;File::Fetch&quot;</dt> 
<dd>Upgraded from version 0.14 to 0.20.</dd> 
<dt>&quot;File::Find&quot;</dt> 
<dd>Upgraded from version 1.12 to 1.14.</dd> 
<dt>&quot;File::Path&quot;</dt> 
<dd>Upgraded from version 2.04 to 2.07_03.</dd> 
<dt>&quot;File::Spec&quot;</dt> 
<dd>Upgraded from version 3.2501 to 3.30.</dd> 
<dt>&quot;File::stat&quot;</dt> 
<dd>Upgraded from version 1.00 to 1.01.</dd> 
<dt>&quot;File::Temp&quot;</dt> 
<dd>Upgraded from version 0.18 to 0.22.</dd> 
<dt>&quot;FileCache&quot;</dt> 
<dd>Upgraded from version 1.07 to 1.08.</dd> 
<dt>&quot;FileHandle&quot;</dt> 
<dd>Upgraded from version 2.01 to 2.02.</dd> 
<dt>&quot;Filter::Simple&quot;</dt> 
<dd>Upgraded from version 0.82 to 0.84.</dd> 
<dt>&quot;Filter::Util::Call&quot;</dt> 
<dd>Upgraded from version 1.07 to 1.08.</dd> 
<dt>&quot;FindBin&quot;</dt> 
<dd>Upgraded from version 1.49 to 1.50.</dd> 
<dt>&quot;GDBM_File&quot;</dt> 
<dd>Upgraded from version 1.08 to 1.09.</dd> 
<dt>&quot;Getopt::Long&quot;</dt> 
<dd>Upgraded from version 2.37 to 2.38.</dd> 
<dt>&quot;Hash::Util::FieldHash&quot;</dt> 
<dd>Upgraded from version 1.03 to 1.04. This fixes a memory leak.</dd> 
<dt>&quot;I18N::Collate&quot;</dt> 
<dd>Upgraded from version 1.00 to 1.01.</dd> 
<dt>&quot;IO&quot;</dt> 
<dd>Upgraded from version 1.23_01 to 1.25. <p>This makes non-blocking mode work on Windows in &quot;IO::Socket::INET&quot; [CPAN #43573].</p> </dd> 
<dt>&quot;IO::Compress::*&quot;</dt> 
<dd>Upgraded from version 2.008 to 2.020.</dd> 
<dt>&quot;IO::Dir&quot;</dt> 
<dd>Upgraded from version 1.06 to 1.07.</dd> 
<dt>&quot;IO::Handle&quot;</dt> 
<dd>Upgraded from version 1.27 to 1.28.</dd> 
<dt>&quot;IO::Socket&quot;</dt> 
<dd>Upgraded from version 1.30_01 to 1.31.</dd> 
<dt>&quot;IO::Zlib&quot;</dt> 
<dd>Upgraded from version 1.07 to 1.09.</dd> 
<dt>&quot;IPC::Cmd&quot;</dt> 
<dd>Upgraded from version 0.40_1 to 0.46.</dd> 
<dt>&quot;IPC::Open3&quot;</dt> 
<dd>Upgraded from version 1.02 to 1.04.</dd> 
<dt>&quot;IPC::SysV&quot;</dt> 
<dd>Upgraded from version 1.05 to 2.01.</dd> 
<dt>&quot;lib&quot;</dt> 
<dd>Upgraded from version 0.5565 to 0.62.</dd> 
<dt>&quot;List::Util&quot;</dt> 
<dd>Upgraded from version 1.19 to 1.21.</dd> 
<dt>&quot;Locale::MakeText&quot;</dt> 
<dd>Upgraded from version 1.12 to 1.13.</dd> 
<dt>&quot;Log::Message&quot;</dt> 
<dd>Upgraded from version 0.01 to 0.02.</dd> 
<dt>&quot;Math::BigFloat&quot;</dt> 
<dd>Upgraded from version 1.59 to 1.60.</dd> 
<dt>&quot;Math::BigInt&quot;</dt> 
<dd>Upgraded from version 1.88 to 1.89.</dd> 
<dt>&quot;Math::BigInt::FastCalc&quot;</dt> 
<dd>Upgraded from version 0.16 to 0.19.</dd> 
<dt>&quot;Math::BigRat&quot;</dt> 
<dd>Upgraded from version 0.21 to 0.22.</dd> 
<dt>&quot;Math::Complex&quot;</dt> 
<dd>Upgraded from version 1.37 to 1.56.</dd> 
<dt>&quot;Math::Trig&quot;</dt> 
<dd>Upgraded from version 1.04 to 1.20.</dd> 
<dt>&quot;Memoize&quot;</dt> 
<dd>Upgraded from version 1.01_02 to 1.01_03 (just a minor documentation change).</dd> 
<dt>&quot;Module::Build&quot;</dt> 
<dd>Upgraded from version 0.2808_01 to 0.34_02.</dd> 
<dt>&quot;Module::CoreList&quot;</dt> 
<dd>Upgraded from version 2.13 to 2.18. This release no longer contains the %Module::CoreList::patchlevel hash.</dd> 
<dt>&quot;Module::Load&quot;</dt> 
<dd>Upgraded from version 0.12 to 0.16.</dd> 
<dt>&quot;Module::Load::Conditional&quot;</dt> 
<dd>Upgraded from version 0.22 to 0.30.</dd> 
<dt>&quot;Module::Loaded&quot;</dt> 
<dd>Upgraded from version 0.01 to 0.02.</dd> 
<dt>&quot;Module::Pluggable&quot;</dt> 
<dd>Upgraded from version 3.6 to 3.9.</dd> 
<dt>&quot;NDBM_File&quot;</dt> 
<dd>Upgraded from version 1.07 to 1.08.</dd> 
<dt>&quot;Net::Ping&quot;</dt> 
<dd>Upgraded from version 2.33 to 2.36.</dd> 
<dt>&quot;NEXT&quot;</dt> 
<dd>Upgraded from version 0.60_01 to 0.64.</dd> 
<dt>&quot;Object::Accessor&quot;</dt> 
<dd>Upgraded from version 0.32 to 0.34.</dd> 
<dt>&quot;OS2::REXX&quot;</dt> 
<dd>Upgraded from version 1.03 to 1.04.</dd> 
<dt>&quot;Package::Constants&quot;</dt> 
<dd>Upgraded from version 0.01 to 0.02.</dd> 
<dt>&quot;PerlIO&quot;</dt> 
<dd>Upgraded from version 1.04 to 1.06.</dd> 
<dt>&quot;PerlIO::via&quot;</dt> 
<dd>Upgraded from version 0.04 to 0.07.</dd> 
<dt>&quot;Pod::Man&quot;</dt> 
<dd>Upgraded from version 2.16 to 2.22.</dd> 
<dt>&quot;Pod::Parser&quot;</dt> 
<dd>Upgraded from version 1.35 to 1.37.</dd> 
<dt>&quot;Pod::Simple&quot;</dt> 
<dd>Upgraded from version 3.05 to 3.07.</dd> 
<dt>&quot;Pod::Text&quot;</dt> 
<dd>Upgraded from version 3.08 to 3.13.</dd> 
<dt>&quot;POSIX&quot;</dt> 
<dd>Upgraded from version 1.13 to 1.17.</dd> 
<dt>&quot;Safe&quot;</dt> 
<dd>Upgraded from 2.12 to 2.18.</dd> 
<dt>&quot;Scalar::Util&quot;</dt> 
<dd>Upgraded from version 1.19 to 1.21.</dd> 
<dt>&quot;SelectSaver&quot;</dt> 
<dd>Upgraded from 1.01 to 1.02.</dd> 
<dt>&quot;SelfLoader&quot;</dt> 
<dd>Upgraded from 1.11 to 1.17.</dd> 
<dt>&quot;Socket&quot;</dt> 
<dd>Upgraded from 1.80 to 1.82.</dd> 
<dt>&quot;Storable&quot;</dt> 
<dd>Upgraded from 2.18 to 2.20.</dd> 
<dt>&quot;Switch&quot;</dt> 
<dd>Upgraded from version 2.13 to 2.14. Please see &quot;Deprecations&quot;.</dd> 
<dt>&quot;Symbol&quot;</dt> 
<dd>Upgraded from version 1.06 to 1.07.</dd> 
<dt>&quot;Sys::Syslog&quot;</dt> 
<dd>Upgraded from version 0.22 to 0.27.</dd> 
<dt>&quot;Term::ANSIColor&quot;</dt> 
<dd>Upgraded from version 1.12 to 2.00.</dd> 
<dt>&quot;Term::ReadLine&quot;</dt> 
<dd>Upgraded from version 1.03 to 1.04.</dd> 
<dt>&quot;Term::UI&quot;</dt> 
<dd>Upgraded from version 0.18 to 0.20.</dd> 
<dt>&quot;Test::Harness&quot;</dt> 
<dd>Upgraded from version 2.64 to 3.17. <p>Note that one side-effect of the 2.x to 3.x upgrade is that the experimental &quot;Test::Harness::Straps&quot; module (and its supporting &quot;Assert&quot;, &quot;Iterator&quot;, &quot;Point&quot; and &quot;Results&quot; modules) have been removed. If you still need this, then they are available in the (unmaintained) &quot;Test-Harness-Straps&quot; distribution on CPAN.</p> </dd> 
<dt>&quot;Test::Simple&quot;</dt> 
<dd>Upgraded from version 0.72 to 0.92.</dd> 
<dt>&quot;Text::ParseWords&quot;</dt> 
<dd>Upgraded from version 3.26 to 3.27.</dd> 
<dt>&quot;Text::Tabs&quot;</dt> 
<dd>Upgraded from version 2007.1117 to 2009.0305.</dd> 
<dt>&quot;Text::Wrap&quot;</dt> 
<dd>Upgraded from version 2006.1117 to 2009.0305.</dd> 
<dt>&quot;Thread::Queue&quot;</dt> 
<dd>Upgraded from version 2.00 to 2.11.</dd> 
<dt>&quot;Thread::Semaphore&quot;</dt> 
<dd>Upgraded from version 2.01 to 2.09.</dd> 
<dt>&quot;threads&quot;</dt> 
<dd>Upgraded from version 1.67 to 1.72.</dd> 
<dt>&quot;threads::shared&quot;</dt> 
<dd>Upgraded from version 1.14 to 1.29.</dd> 
<dt>&quot;Tie::RefHash&quot;</dt> 
<dd>Upgraded from version 1.37 to 1.38.</dd> 
<dt>&quot;Tie::StdHandle&quot;</dt> 
<dd>This has documentation changes, and has been assigned a version for the first time: version 4.2.</dd> 
<dt>&quot;Time::HiRes&quot;</dt> 
<dd>Upgraded from version 1.9711 to 1.9719.</dd> 
<dt>&quot;Time::Local&quot;</dt> 
<dd>Upgraded from version 1.18 to 1.1901.</dd> 
<dt>&quot;Time::Piece&quot;</dt> 
<dd>Upgraded from version 1.12 to 1.15.</dd> 
<dt>&quot;Unicode::Normalize&quot;</dt> 
<dd>Upgraded from version 1.02 to 1.03.</dd> 
<dt>&quot;Unicode::UCD&quot;</dt> 
<dd>Upgraded from version 0.25 to 0.27. <p>charinfo() now works on Unified CJK code points added to later versions of Unicode.</p> <p>casefold() has new fields returned to provide both a simpler interface and previously missing information. The old fields are retained for backwards compatibility. Information about Turkic-specific code points is now returned.</p> <p>The documentation has been corrected and expanded.</p> </dd> 
<dt>&quot;UNIVERSAL&quot;</dt> 
<dd>Upgraded from version 1.04 to 1.05.</dd> 
<dt>&quot;Win32&quot;</dt> 
<dd>Upgraded from version 0.34 to 0.39.</dd> 
<dt>&quot;Win32API::File&quot;</dt> 
<dd>Upgraded from version 0.1001_01 to 0.1101.</dd> 
<dt>&quot;XSLoader&quot;</dt> 
<dd>Upgraded from version 0.08 to 0.10.</dd>
</dl> <h2>Utility Changes</h2>
<dl> 
<dt><i>h2ph</i></dt> 
<dd>Now looks in &quot;include-fixed&quot; too, which is a recent addition to gcc's search path.</dd> 
<dt><i>h2xs</i></dt> 
<dd>No longer incorrectly treats enum values like macros (Daniel Burr). <p>Now handles C++ style constants (&quot;//&quot;) properly in enums. (A patch from Rainer Weikusat was used; Daniel Burr also proposed a similar fix).</p> </dd> 
<dt><i>perl5db.pl</i></dt> 
<dd>&quot;LVALUE&quot; subroutines now work under the debugger. <p>The debugger now correctly handles proxy constant subroutines, and subroutine stubs.</p> </dd> 
<dt><i>perlthanks</i></dt> 
<dd>Perl 5.10.1 adds a new utility <i>perlthanks</i>, which is a variant of <i>perlbug</i>, but for sending non-bug-reports to the authors and maintainers of Perl. Getting nothing but bug reports can become a bit demoralising: we'll see if this changes things.</dd>
</dl> <h2>New Documentation</h2>
<dl> 
<dt>perlhaiku</dt> 
<dd>This contains instructions on how to build perl for the Haiku platform.</dd> 
<dt>perlmroapi</dt> 
<dd>This describes the new interface for pluggable Method Resolution Orders.</dd> 
<dt>perlperf</dt> 
<dd>This document, by Richard Foley, provides an introduction to the use of performance and optimization techniques which can be used with particular reference to perl programs.</dd> 
<dt>perlrepository</dt> 
<dd>This describes how to access the perl source using the <i>git</i> version control system.</dd> 
<dt>perlthanks</dt> 
<dd>This describes the new <i>perlthanks</i> utility.</dd>
</dl> <h2>Changes to Existing Documentation</h2>
<p>The various large &quot;Changes*&quot; files (which listed every change made to perl over the last 18 years) have been removed, and replaced by a small file, also called &quot;Changes&quot;, which just explains how that same information may be extracted from the git version control system.</p>
<p>The file <i>Porting/patching.pod</i> has been deleted, as it mainly described interacting with the old Perforce-based repository, which is now obsolete. Information still relevant has been moved to perlrepository.</p>
<p>perlapi, perlintern, perlmodlib and perltoc are now all generated at build time, rather than being shipped as part of the release.</p> <h2>Performance Enhancements</h2>
<ul> <li>A new internal cache means that isa() will often be faster.</li> <li>Under &quot;use locale&quot;, the locale-relevant information is now cached on read-only values, such as the list returned by &quot;keys %hash&quot;. This makes operations such as &quot;sort keys %hash&quot; in the scope of &quot;use locale&quot; much faster.</li> <li>Empty &quot;DESTROY&quot; methods are no longer called.</li>
</ul> <h2>Installation and Configuration Improvements</h2> <h3><i>ext/</i> reorganisation</h3>
<p>The layout of directories in <i>ext</i> has been revised. Specifically, all extensions are now flat, and at the top level, with &quot;/&quot; in pathnames replaced by &quot;-&quot;, so that <i>ext/Data/Dumper/</i> is now <i>ext/Data-Dumper/</i>, etc. The names of the extensions as specified to <i>Configure</i>, and as reported by %Config::Config under the keys &quot;dynamic_ext&quot;, &quot;known_extensions&quot;, &quot;nonxs_ext&quot; and &quot;static_ext&quot; have not changed, and still use &quot;/&quot;. Hence this change will not have any effect once perl is installed. However, &quot;Attribute::Handlers&quot;, &quot;Safe&quot; and &quot;mro&quot; have now become extensions in their own right, so if you run <i>Configure</i> with options to specify an exact list of extensions to build, you will need to change it to account for this.</p>
<p>For 5.10.2, it is planned that many dual-life modules will have been moved from <i>lib</i> to <i>ext</i>; again this will have no effect on an installed perl, but will matter if you invoke <i>Configure</i> with a pre-canned list of extensions to build.</p> <h3>Configuration improvements</h3>
<p>If &quot;vendorlib&quot; and &quot;vendorarch&quot; are the same, then they are only added to @INC once.</p>
<p>$Config{usedevel} and the C-level &quot;PERL_USE_DEVEL&quot; are now defined if perl is built with &quot;-Dusedevel&quot;.</p>
<p><i>Configure</i> will enable use of &quot;-fstack-protector&quot;, to provide protection against stack-smashing attacks, if the compiler supports it.</p>
<p><i>Configure</i> will now determine the correct prototypes for re-entrant functions, and for &quot;gconvert&quot;, if you are using a C++ compiler rather than a C compiler.</p>
<p>On Unix, if you build from a tree containing a git repository, the configuration process will note the commit hash you have checked out, for display in the output of &quot;perl -v&quot; and &quot;perl -V&quot;. Unpushed local commits are automatically added to the list of local patches displayed by &quot;perl -V&quot;.</p> <h3>Compilation improvements</h3>
<p>As part of the flattening of <i>ext</i>, all extensions on all platforms are built by <i>make_ext.pl</i>. This replaces the Unix-specific <i>ext/util/make_ext</i>, VMS-specific <i>make_ext.com</i> and Win32-specific <i>win32/buildext.pl</i>.</p> <h3>Platform Specific Changes</h3>
<dl> 
<dt>AIX</dt> 
<dd>Removed <i>libbsd</i> for AIX 5L and 6.1. Only <b>flock()</b> was used from <i>libbsd</i>. <p>Removed <i>libgdbm</i> for AIX 5L and 6.1. The <i>libgdbm</i> is delivered as an optional package with the AIX Toolbox. Unfortunately the 64 bit version is broken.</p> <p>Hints changes mean that AIX 4.2 should work again.</p> </dd> 
<dt>Cygwin</dt> 
<dd>On Cygwin we now strip the last number from the DLL. This has been the behaviour in the cygwin.com build for years. The hints files have been updated.</dd> 
<dt>FreeBSD</dt> 
<dd>The hints files now identify the correct threading libraries on FreeBSD 7 and later.</dd> 
<dt>Irix</dt> 
<dd>We now work around a bizarre preprocessor bug in the Irix 6.5 compiler: &quot;cc -E -&quot; unfortunately goes into K&amp;R mode, but &quot;cc -E file.c&quot; doesn't.</dd> 
<dt>Haiku</dt> 
<dd>Patches from the Haiku maintainers have been merged in. Perl should now build on Haiku.</dd> 
<dt>MirOS BSD</dt> 
<dd>Perl should now build on MirOS BSD.</dd> 
<dt>NetBSD</dt> 
<dd>Hints now supports versions 5.*.</dd> 
<dt>Stratus VOS</dt> 
<dd>Various changes from Stratus have been merged in.</dd> 
<dt>Symbian</dt> 
<dd>There is now support for Symbian S60 3.2 SDK and S60 5.0 SDK.</dd> 
<dt>Win32</dt> 
<dd>Improved message window handling means that &quot;alarm&quot; and &quot;kill&quot; messages will no longer be dropped under race conditions.</dd> 
<dt>VMS</dt> 
<dd>Reads from the in-memory temporary files of &quot;PerlIO::scalar&quot; used to fail if $/ was set to a numeric reference (to indicate record-style reads). This is now fixed. <p>VMS now supports &quot;getgrgid&quot;.</p> <p>Many improvements and cleanups have been made to the VMS file name handling and conversion code.</p> <p>Enabling the &quot;PERL_VMS_POSIX_EXIT&quot; logical name now encodes a POSIX exit status in a VMS condition value for better interaction with GNV's bash shell and other utilities that depend on POSIX exit values. See &quot;$?&quot; in perlvms for details.</p> </dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li>5.10.0 inadvertently disabled an optimisation, which caused a measurable performance drop in list assignment, such as is often used to assign function parameters from @_. The optimisation has been re-instated, and the performance regression fixed.</li> <li>Fixed memory leak on &quot;while (1) { map 1, 1 }&quot; [RT #53038].</li> <li>Some potential coredumps in PerlIO fixed [RT #57322,54828].</li> <li>The debugger now works with lvalue subroutines.</li> <li>The debugger's &quot;m&quot; command was broken on modules that defined constants [RT #61222].</li> <li>crypt() and string complement could return tainted values for untainted arguments [RT #59998].</li> <li>The &quot;-i.suffix&quot; command-line switch now recreates the file using restricted permissions, before changing its mode to match the original file. This eliminates a potential race condition [RT #60904].</li> <li>On some Unix systems, the value in $? would not have the top bit set (&quot;$? &amp; 128&quot;) even if the child core dumped.</li> <li>Under some circumstances, $^R could incorrectly become undefined [RT #57042].</li> <li>(XS) In various hash functions, passing a pre-computed hash to when the key is UTF-8 might result in an incorrect lookup.</li> <li>(XS) Including <i>XSUB.h</i> before <i>perl.h</i> gave a compile-time error [RT #57176].</li> <li>&quot;$object-&gt;isa('Foo')&quot; would report false if the package &quot;Foo&quot; didn't exist, even if the object's @ISA contained &quot;Foo&quot;.</li> <li>Various bugs in the new-to 5.10.0 mro code, triggered by manipulating @ISA, have been found and fixed.</li> <li>Bitwise operations on references could crash the interpreter, e.g. &quot;$x=\$y; $x |= &quot;foo&quot;&quot; [RT #54956].</li> <li>Patterns including alternation might be sensitive to the internal UTF-8 representation, e.g.  <pre>    my $byte = chr(192);
    my $utf8 = chr(192); utf8::upgrade($utf8);
    $utf8 =~ /$byte|X}/i;       # failed in 5.10.0
    </pre> </li> <li>Within UTF8-encoded Perl source files (i.e. where &quot;use utf8&quot; is in effect), double-quoted literal strings could be corrupted where a &quot;\xNN&quot;, &quot;\0NNN&quot; or &quot;\N{}&quot; is followed by a literal character with ordinal value greater than 255 [RT #59908].</li> <li>&quot;B::Deparse&quot; failed to correctly deparse various constructs: &quot;readpipe STRING&quot; [RT #62428], CORE::require(STRING) [RT #62488], &quot;sub foo(_)&quot; [RT #62484].</li> <li>Using setpgrp() with no arguments could corrupt the perl stack.</li> <li>The block form of &quot;eval&quot; is now specifically trappable by &quot;Safe&quot; and &quot;ops&quot;. Previously it was erroneously treated like string &quot;eval&quot;.</li> <li>In 5.10.0, the two characters &quot;[~&quot; were sometimes parsed as the smart match operator (&quot;~~&quot;) [RT #63854].</li> <li>In 5.10.0, the &quot;*&quot; quantifier in patterns was sometimes treated as &quot;{0,32767}&quot; [RT #60034, #60464]. For example, this match would fail:  <pre>    (&quot;ab&quot; x 32768) =~ /^(ab)*$/
    </pre> </li> <li>&quot;shmget&quot; was limited to a 32 bit segment size on a 64 bit OS [RT #63924].</li> <li>Using &quot;next&quot; or &quot;last&quot; to exit a &quot;given&quot; block no longer produces a spurious warning like the following:  <pre>    Exiting given via last at foo.pl line 123
    </pre> </li> <li>On Windows, '.\foo' and '..\foo' were treated differently than './foo' and '../foo' by &quot;do&quot; and &quot;require&quot; [RT #63492].</li> <li>Assigning a format to a glob could corrupt the format; e.g.:  <pre>     *bar=*foo{FORMAT}; # foo format now bad
    </pre> </li> <li>Attempting to coerce a typeglob to a string or number could cause an assertion failure. The correct error message is now generated, &quot;Can't coerce GLOB to <i>$type</i>&quot;.</li> <li>Under &quot;use filetest 'access'&quot;, &quot;-x&quot; was using the wrong access mode. This has been fixed [RT #49003].</li> <li>&quot;length&quot; on a tied scalar that returned a Unicode value would not be correct the first time. This has been fixed.</li> <li>Using an array &quot;tie&quot; inside in array &quot;tie&quot; could SEGV. This has been fixed. [RT #51636]</li> <li>A race condition inside PerlIOStdio_close() has been identified and fixed. This used to cause various threading issues, including SEGVs.</li> <li>In &quot;unpack&quot;, the use of &quot;()&quot; groups in scalar context was internally placing a list on the interpreter's stack, which manifested in various ways, including SEGVs. This is now fixed [RT #50256].</li> <li>Magic was called twice in &quot;substr&quot;, &quot;\&amp;$x&quot;, &quot;tie $x, $m&quot; and &quot;chop&quot;. These have all been fixed.</li> <li>A 5.10.0 optimisation to clear the temporary stack within the implicit loop of &quot;s///ge&quot; has been reverted, as it turned out to be the cause of obscure bugs in seemingly unrelated parts of the interpreter [commit ef0d4e17921ee3de].</li> <li>The line numbers for warnings inside &quot;elsif&quot; are now correct.</li> <li>The &quot;..&quot; operator now works correctly with ranges whose ends are at or close to the values of the smallest and largest integers.</li> <li>&quot;binmode STDIN, ':raw'&quot; could lead to segmentation faults on some platforms. This has been fixed [RT #54828].</li> <li>An off-by-one error meant that &quot;index $str, ...&quot; was effectively being executed as &quot;index &quot;$str\0&quot;, ...&quot;. This has been fixed [RT #53746].</li> <li>Various leaks associated with named captures in regexes have been fixed [RT #57024].</li> <li>A weak reference to a hash would leak. This was affecting &quot;DBI&quot; [RT #56908].</li> <li>Using (?|) in a regex could cause a segfault [RT #59734].</li> <li>Use of a UTF-8 &quot;tr//&quot; within a closure could cause a segfault [RT #61520].</li> <li>Calling sv_chop() or otherwise upgrading an SV could result in an unaligned 64-bit access on the SPARC architecture [RT #60574].</li> <li>In the 5.10.0 release, &quot;inc_version_list&quot; would incorrectly list &quot;5.10.*&quot; after &quot;5.8.*&quot;; this affected the @INC search order [RT #67628].</li> <li>In 5.10.0, &quot;pack &quot;a*&quot;, $tainted_value&quot; returned a non-tainted value [RT #52552].</li> <li>In 5.10.0, &quot;printf&quot; and &quot;sprintf&quot; could produce the fatal error &quot;panic: utf8_mg_pos_cache_update&quot; when printing UTF-8 strings [RT #62666].</li> <li>In the 5.10.0 release, a dynamically created &quot;AUTOLOAD&quot; method might be missed (method cache issue) [RT #60220,60232].</li> <li>In the 5.10.0 release, a combination of &quot;use feature&quot; and &quot;//ee&quot; could cause a memory leak [RT #63110].</li> <li>&quot;-C&quot; on the shebang (&quot;#!&quot;) line is once more permitted if it is also specified on the command line. &quot;-C&quot; on the shebang line used to be a silent no-op <i>if</i> it was not also on the command line, so perl 5.10.0 disallowed it, which broke some scripts. Now perl checks whether it is also on the command line and only dies if it is not [RT #67880].</li> <li>In 5.10.0, certain types of re-entrant regular expression could crash, or cause the following assertion failure [RT #60508]:  <pre>    Assertion rx-&gt;sublen &gt;= (s - rx-&gt;subbeg) + i failed
    </pre> </li>
</ul> <h2>New or Changed Diagnostics</h2>
<dl> 
<dt>&quot;panic: sv_chop %s&quot;</dt> 
<dd>This new fatal error occurs when the C routine Perl_sv_chop() was passed a position that is not within the scalar's string buffer. This could be caused by buggy XS code, and at this point recovery is not possible.</dd> 
<dt>&quot;Can't locate package %s for the parents of %s&quot;</dt> 
<dd>This warning has been removed. In general, it only got produced in conjunction with other warnings, and removing it allowed an ISA lookup optimisation to be added.</dd> 
<dt>&quot;v-string in use/require is non-portable&quot;</dt> 
<dd>This warning has been removed.</dd> 
<dt>&quot;Deep recursion on subroutine &quot;%s&quot;&quot;</dt> 
<dd>It is now possible to change the depth threshold for this warning from the default of 100, by recompiling the <i>perl</i> binary, setting the C pre-processor macro &quot;PERL_SUB_DEPTH_WARN&quot; to the desired value.</dd>
</dl> <h2>Changed Internals</h2>
<ul> <li>The J.R.R. Tolkien quotes at the head of C source file have been checked and proper citations added, thanks to a patch from Tom Christiansen.</li> <li>vcroak() now accepts a null first argument. In addition, a full audit was made of the &quot;not NULL&quot; compiler annotations, and those for several other internal functions were corrected.</li> <li>New macros &quot;dSAVEDERRNO&quot;, &quot;dSAVE_ERRNO&quot;, &quot;SAVE_ERRNO&quot;, &quot;RESTORE_ERRNO&quot; have been added to formalise the temporary saving of the &quot;errno&quot; variable.</li> <li>The function &quot;Perl_sv_insert_flags&quot; has been added to augment &quot;Perl_sv_insert&quot;.</li> <li>The function Perl_newSV_type(type) has been added, equivalent to Perl_newSV() followed by Perl_sv_upgrade(type).</li> <li>The function Perl_newSVpvn_flags() has been added, equivalent to Perl_newSVpvn() and then performing the action relevant to the flag. <p>Two flag bits are currently supported.</p> </li>
</ul> <dl> 
<dt>&quot;SVf_UTF8&quot;</dt> 
<dd>This will call SvUTF8_on() for you. (Note that this does not convert a sequence of ISO 8859-1 characters to UTF-8). A wrapper, newSVpvn_utf8() is available for this.</dd> 
<dt>&quot;SVs_TEMP&quot;</dt> 
<dd>Call sv_2mortal() on the new SV.</dd>
</dl> <p>There is also a wrapper that takes constant strings, newSVpvs_flags().</p> <ul> <li>The function &quot;Perl_croak_xs_usage&quot; has been added as a wrapper to &quot;Perl_croak&quot;.</li> <li>The functions &quot;PerlIO_find_layer&quot; and &quot;PerlIO_list_alloc&quot; are now exported.</li> <li>&quot;PL_na&quot; has been exterminated from the core code, replaced by local STRLEN temporaries, or *_nolen() calls. Either approach is faster than &quot;PL_na&quot;, which is a pointer deference into the interpreter structure under ithreads, and a global variable otherwise.</li> <li>Perl_mg_free() used to leave freed memory accessible via <b>SvMAGIC()</b> on the scalar. It now updates the linked list to remove each piece of magic as it is freed.</li> <li>Under ithreads, the regex in &quot;PL_reg_curpm&quot; is now reference counted. This eliminates a lot of hackish workarounds to cope with it not being reference counted.</li> <li>Perl_mg_magical() would sometimes incorrectly turn on SvRMAGICAL(). This has been fixed.</li> <li>The <i>public</i> IV and NV flags are now not set if the string value has trailing &quot;garbage&quot;. This behaviour is consistent with not setting the public IV or NV flags if the value is out of range for the type.</li> <li>SV allocation tracing has been added to the diagnostics enabled by &quot;-Dm&quot;. The tracing can alternatively output via the &quot;PERL_MEM_LOG&quot; mechanism, if that was enabled when the <i>perl</i> binary was compiled.</li> <li>Uses of &quot;Nullav&quot;, &quot;Nullcv&quot;, &quot;Nullhv&quot;, &quot;Nullop&quot;, &quot;Nullsv&quot; etc have been replaced by &quot;NULL&quot; in the core code, and non-dual-life modules, as &quot;NULL&quot; is clearer to those unfamiliar with the core code.</li> <li>A macro MUTABLE_PTR(p) has been added, which on (non-pedantic) gcc will not cast away &quot;const&quot;, returning a &quot;void *&quot;. Macros MUTABLE_SV(av), MUTABLE_SV(cv) etc build on this, casting to &quot;AV *&quot; etc without casting away &quot;const&quot;. This allows proper compile-time auditing of &quot;const&quot; correctness in the core, and helped picked up some errors (now fixed).</li> <li>Macros mPUSHs() and mXPUSHs() have been added, for pushing SVs on the stack and mortalizing them.</li> <li>Use of the private structure &quot;mro_meta&quot; has changed slightly. Nothing outside the core should be accessing this directly anyway.</li> <li>A new tool, &quot;Porting/expand-macro.pl&quot; has been added, that allows you to view how a C preprocessor macro would be expanded when compiled. This is handy when trying to decode the macro hell that is the perl guts.</li>
</ul> <h2>New Tests</h2>
<p>Many modules updated from CPAN incorporate new tests.</p>
<p>Several tests that have the potential to hang forever if they fail now incorporate a &quot;watchdog&quot; functionality that will kill them after a timeout, which helps ensure that &quot;make test&quot; and &quot;make test_harness&quot; run to completion automatically. (Jerry Hedden).</p>
<p>Some core-specific tests have been added:</p>
<dl> 
<dt>t/comp/retainedlines.t</dt> 
<dd>Check that the debugger can retain source lines from &quot;eval&quot;.</dd> 
<dt>t/io/perlio_fail.t</dt> 
<dd>Check that bad layers fail.</dd> 
<dt>t/io/perlio_leaks.t</dt> 
<dd>Check that PerlIO layers are not leaking.</dd> 
<dt>t/io/perlio_open.t</dt> 
<dd>Check that certain special forms of open work.</dd> 
<dt>t/io/perlio.t</dt> 
<dd>General PerlIO tests.</dd> 
<dt>t/io/pvbm.t</dt> 
<dd>Check that there is no unexpected interaction between the internal types &quot;PVBM&quot; and &quot;PVGV&quot;.</dd> 
<dt>t/mro/package_aliases.t</dt> 
<dd>Check that mro works properly in the presence of aliased packages.</dd> 
<dt>t/op/dbm.t</dt> 
<dd>Tests for &quot;dbmopen&quot; and &quot;dbmclose&quot;.</dd> 
<dt>t/op/index_thr.t</dt> 
<dd>Tests for the interaction of &quot;index&quot; and threads.</dd> 
<dt>t/op/pat_thr.t</dt> 
<dd>Tests for the interaction of esoteric patterns and threads.</dd> 
<dt>t/op/qr_gc.t</dt> 
<dd>Test that &quot;qr&quot; doesn't leak.</dd> 
<dt>t/op/reg_email_thr.t</dt> 
<dd>Tests for the interaction of regex recursion and threads.</dd> 
<dt>t/op/regexp_qr_embed_thr.t</dt> 
<dd>Tests for the interaction of patterns with embedded &quot;qr//&quot; and threads.</dd> 
<dt>t/op/regexp_unicode_prop.t</dt> 
<dd>Tests for Unicode properties in regular expressions.</dd> 
<dt>t/op/regexp_unicode_prop_thr.t</dt> 
<dd>Tests for the interaction of Unicode properties and threads.</dd> 
<dt>t/op/reg_nc_tie.t</dt> 
<dd>Test the tied methods of &quot;Tie::Hash::NamedCapture&quot;.</dd> 
<dt>t/op/reg_posixcc.t</dt> 
<dd>Check that POSIX character classes behave consistently.</dd> 
<dt>t/op/re.t</dt> 
<dd>Check that exportable &quot;re&quot; functions in <i>universal.c</i> work.</dd> 
<dt>t/op/setpgrpstack.t</dt> 
<dd>Check that &quot;setpgrp&quot; works.</dd> 
<dt>t/op/substr_thr.t</dt> 
<dd>Tests for the interaction of &quot;substr&quot; and threads.</dd> 
<dt>t/op/upgrade.t</dt> 
<dd>Check that upgrading and assigning scalars works.</dd> 
<dt>t/uni/lex_utf8.t</dt> 
<dd>Check that Unicode in the lexer works.</dd> 
<dt>t/uni/tie.t</dt> 
<dd>Check that Unicode and &quot;tie&quot; work.</dd>
</dl> <h2>Known Problems</h2>
<p>This is a list of some significant unfixed bugs, which are regressions from either 5.10.0 or 5.8.x.</p>
<ul> <li>&quot;List::Util::first&quot; misbehaves in the presence of a lexical $_ (typically introduced by &quot;my $_&quot; or implicitly by &quot;given&quot;). The variable which gets set for each iteration is the package variable $_, not the lexical $_ [RT #67694]. <p>A similar issue may occur in other modules that provide functions which take a block as their first argument, like</p>  <pre>    foo { ... $_ ...} list
    </pre> </li> <li>The &quot;charnames&quot; pragma may generate a run-time error when a regex is interpolated [RT #56444]:  <pre>    use charnames ':full';
    my $r1 = qr/\N{THAI CHARACTER SARA I}/;
    &quot;foo&quot; =~ $r1;    # okay
    &quot;foo&quot; =~ /$r1+/; # runtime error
    </pre> <p>A workaround is to generate the character outside of the regex:</p>  <pre>    my $a = &quot;\N{THAI CHARACTER SARA I}&quot;;
    my $r1 = qr/$a/;
    </pre> </li> <li>Some regexes may run much more slowly when run in a child thread compared with the thread the pattern was compiled into [RT #55600].</li>
</ul> <h2>Deprecations</h2>
<p>The following items are now deprecated.</p>
<ul> <li>&quot;Switch&quot; is buggy and should be avoided. From perl 5.11.0 onwards, it is intended that any use of the core version of this module will emit a warning, and that the module will eventually be removed from the core (probably in perl 5.14.0). See &quot;Switch statements&quot; in perlsyn for its replacement.</li> <li>&quot;suidperl&quot; will be removed in 5.12.0. This provides a mechanism to emulate setuid permission bits on systems that don't support it properly.</li>
</ul> <h2>Acknowledgements</h2>
<p>Some of the work in this release was funded by a TPF grant.</p>
<p>Nicholas Clark officially retired from maintenance pumpking duty at the end of 2008; however in reality he has put much effort in since then to help get 5.10.1 into a fit state to be released, including writing a considerable chunk of this perldelta.</p>
<p>Steffen Mueller and David Golden in particular helped getting CPAN modules polished and synchronised with their in-core equivalents.</p>
<p>Craig Berry was tireless in getting maint to run under VMS, no matter how many times we broke it for him.</p>
<p>The other core committers contributed most of the changes, and applied most of the patches sent in by the hundreds of contributors listed in <i>AUTHORS</i>.</p>
<p>(Sorry to all the people I haven't mentioned by name).</p>
<p>Finally, thanks to Larry Wall, without whom none of this would be necessary.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://rt.perl.org/perlbug/ . There may also be information at http://www.perl.org/ , the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
