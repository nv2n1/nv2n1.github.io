---
title: "perl5360delta(1)"
name: "perl5360delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5360delta/"
description: "perl5360delta – what is new for perl v5.36.0"
---

<p>perl5360delta – what is new for perl v5.36.0</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.34.0 release and the 5.36.0 release.</p> <h2>Core Enhancements</h2> <h3>&quot;use v5.36&quot;</h3>
<p>As always, &quot;use v5.36&quot; turns on the feature bundle for that version of Perl.</p>
<p>The 5.36 bundle enables the &quot;signatures&quot; feature. Introduced in Perl version 5.20.0, and modified several times since, the subroutine signatures feature is now no longer considered experimental. It is now considered a stable language feature and no longer prints a warning.</p>

<pre>    use v5.36;
    sub add ($x, $y) {
      return $x + $y;
    }
</pre>
<p>Despite this, certain elements of signatured subroutines remain experimental; see below.</p>
<p>The 5.36 bundle enables the &quot;isa&quot; feature. Introduced in Perl version 5.32.0, this operator has remained unchanged since then. The operator is now considered a stable language feature. For more detail see &quot;Class Instance Operator&quot; in perlop.</p>
<p>The 5.36 bundle also <i>disables</i> the features &quot;indirect&quot;, and &quot;multidimensional&quot;. These will forbid, respectively: the use of &quot;indirect&quot; method calls (like &quot;$x = new Class;&quot;); the use of a list expression as a hash key to simulate sparse multidimensional arrays. The specifics of these changes can be found in feature, but the short version is: this is a bit like having more &quot;use strict&quot; turned on, disabling features that cause more trouble than they're worth.</p>
<p>Furthermore, &quot;use v5.36&quot; will also enable warnings as if you'd written &quot;use warnings&quot;.</p>
<p>Finally, with this release, the experimental &quot;switch&quot; feature, present in every feature bundle since they were introduced in v5.10, has been removed from the v5.36 bundle. If you want to use it (against our advice), you'll have to enable it explicitly.</p> <h3>-g command-line flag</h3>
<p>A new command-line flag, -g, is available. It is a simpler alias for -0777.</p>
<p>For more information, see &quot;-g&quot; in perlrun.</p> <h3>Unicode 14.0 is supported</h3>
<p>See &lt;https://www.unicode.org/versions/Unicode14.0.0/&gt; for details.</p> <h3>regex sets are no longer considered experimental</h3>
<p>Prior to this release, the regex sets feature (officially named &quot;Extended Bracketed Character Classes&quot;) was considered experimental. Introduced in Perl version 5.18.0, and modified several times since, this is now considered a stable language feature and its use no longer prints a warning. See &quot;Extended Bracketed Character Classes&quot; in perlrecharclass.</p> <h3>Variable length lookbehind is mostly no longer considered experimental</h3>
<p>Prior to this release, any form of variable length lookbehind was considered experimental. With this release the experimental status has been reduced to cover only lookbehind that contains capturing parenthesis. This is because it is not clear if</p>

<pre>    &quot;aaz&quot;=~/(?=z)(?&lt;=(a|aa))/
</pre>
<p>should match and leave $1 equaling &quot;a&quot; or &quot;aa&quot;. Currently it will match the longest possible alternative, &quot;aa&quot;. While we are confident that the overall construct will now match only when it should, we are not confident that we will keep the current &quot;longest match&quot; behavior.</p> <h3>SIGFPE no longer deferred</h3>
<p>Floating-point exceptions are now delivered immediately, in the same way as other &quot;fault&quot;-like signals such as SIGSEGV. This means one has at least a chance to catch such a signal with a $SIG{FPE} handler, e.g. so that &quot;die&quot; can report the line in perl that triggered it.</p> <h3>Stable boolean tracking</h3>
<p>The &quot;true&quot; and &quot;false&quot; boolean values, often accessed by constructions like &quot;!!0&quot; and &quot;!!1&quot;, as well as being returned from many core functions and operators, now remember their boolean nature even through assignment into variables. The new function is_bool() in builtin can check whether a value has boolean nature.</p>
<p>This is likely to be useful when interoperating with other languages or data-type serialisation, among other places.</p> <h3>iterating over multiple values at a time (experimental)</h3>
<p>You can now iterate over multiple values at a time by specifying a list of lexicals within parentheses. For example,</p>

<pre>    for my ($key, $value) (%hash) { ... }
    for my ($left, $right, $gripping) (@moties) { ... }
</pre>
<p>Prior to perl v5.36, attempting to specify a list after &quot;for my&quot; was a syntax error.</p>
<p>This feature is currently experimental and will cause a warning of category &quot;experimental::for_list&quot;. For more detail see &quot;Compound Statements&quot; in perlsyn. See also &quot;builtin::indexed&quot; in this document, which is a handy companion to n-at-a-time foreach.</p> <h3>builtin functions (experimental)</h3>
<p>A new core module builtin has been added, which provides documentation for new always-present functions that are built into the interpreter.</p>

<pre>    say &quot;Reference type of arrays is &quot;, builtin::reftype([]);
</pre>
<p>It also provides a lexical import mechanism for providing short name versions of these functions.</p>

<pre>    use builtin 'reftype';
    say &quot;Reference type of arrays is &quot;, reftype([]);
</pre>
<p>This builtin function mechanism and the functions it provides are all currently <b>experimental</b>. We expect that &quot;builtin&quot; itself will cease to be experimental in the near future, but that individual functions in it may become stable on an ongoing basis. Other functions will be added to &quot;builtin&quot; over time.</p>
<p>For details, see builtin, but here's a summary of builtin functions in v5.36:</p>
<dl> 
<dt>builtin::trim</dt> 
<dd>This function treats its argument as a string, returning the result of removing all white space at its beginning and ending.</dd> 
<dt>builtin::indexed</dt> 
<dd>This function returns a list twice as big as its argument list, where each item is preceded by its index within that list. This is primarily useful for using the new &quot;foreach&quot; syntax with multiple iterator variables to iterate over an array or list, while also tracking the index of each item:  <pre>    use builtin 'indexed';
    foreach my ($index, $val) (indexed @array) {
        ...
    }
    </pre> </dd> 
<dt>builtin::true, builtin::false, builtin::is_bool</dt> 
<dd>&quot;true&quot; and &quot;false&quot; return boolean true and false values. Perl is still perl, and doesn't have strict typing of booleans, but these values will be known to have been created as booleans. &quot;is_bool&quot; will tell you whether a value was known to have been created as a boolean.</dd> 
<dt>builtin::weaken, builtin::unweaken, builtin::is_weak</dt> 
<dd>These functions will, respectively: weaken a reference; strengthen a reference; and return whether a reference is weak. (A weak reference is not counted for garbage collection purposes. See perlref.) These can take the place of some similar routines in Scalar::Util.</dd> 
<dt>builtin::blessed, builtin::refaddr, builtin::reftype</dt> 
<dd>These functions provide more data about references (or non-references, actually!) and can take the place of similar routines found in Scalar::Util.</dd> 
<dt>builtin::ceil, builtin::floor</dt> 
<dd>&quot;ceil&quot; returns the smallest integer greater than or equal to its argument. &quot;floor&quot; returns the largest integer less than or equal to its argument. These can take the place of similar routines found in POSIX.</dd>
</dl> <h3>&quot;defer&quot; blocks (experimental)</h3>
<p>This release adds support for &quot;defer&quot; blocks, which are blocks of code prefixed by the &quot;defer&quot; modifier. They provide a section of code which runs at a later time, during scope exit.</p>
<p>In brief, when a &quot;defer&quot; block is reached at runtime, its body is set aside to be run when the enclosing scope is exited. It is unlike a UNITCHECK (among other reasons) in that if the block <i>containing</i> the &quot;defer&quot; block is exited before the block is reached, it will not be run.</p>
<p>&quot;defer&quot; blocks can be used to take the place of &quot;scope guard&quot; objects where an object is passed a code block to be run by its destructor.</p>
<p>For more information, see &quot;defer blocks&quot; in perlsyn.</p> <h3>try/catch can now have a &quot;finally&quot; block (experimental)</h3>
<p>The experimental &quot;try&quot;/&quot;catch&quot; syntax has been extended to support an optional third block introduced by the &quot;finally&quot; keyword.</p>

<pre>    try {
        attempt();
        print &quot;Success\n&quot;;
    }
    catch ($e) {
        print &quot;Failure\n&quot;;
    }
    finally {
        print &quot;This happens regardless\n&quot;;
    }
</pre>
<p>This provides code which runs at the end of the &quot;try&quot;/&quot;catch&quot; construct, even if aborted by an exception or control-flow keyword. They are similar to &quot;defer&quot; blocks.</p>
<p>For more information, see &quot;Try Catch Exception Handling&quot; in perlsyn.</p> <h3>non-ASCII delimiters for quote-like operators (experimental)</h3>
<p>Perl traditionally has allowed just four pairs of string/pattern delimiters: &quot;( )&quot; &quot;{ }&quot; &quot;[ ]&quot; and &quot;&lt; &gt;&quot;, all in the ASCII range. Unicode has hundreds more possibilities, and using this feature enables many of them. When enabled, you can say &quot;qr« »&quot; for example, or &quot;use utf8; q𝄃string𝄂&quot;. See &quot;The 'extra_paired_delimiters' feature&quot; in feature for details.</p> <h3>@_ is now experimental within signatured subs</h3>
<p>Even though subroutine signatures are now stable, use of the legacy arguments array (@_) with a subroutine that has a signature <i>remains</i> experimental, with its own warning category. Silencing the &quot;experimental::signatures&quot; warning category is not sufficient to dismiss this. The new warning is emitted with the category name &quot;experimental::args_array_with_signatures&quot;.</p>
<p>Any subroutine that has a signature and tries to make use of the defaults argument array or an element thereof (@_ or $_[INDEX]), either explicitly or implicitly (such as &quot;shift&quot; or &quot;pop&quot; with no argument) will provoke a warning at compile-time:</p>

<pre>    use v5.36;
    sub f ($x, $y = 123) {
      say &quot;The first argument is $_[0]&quot;;
    }
</pre>

<pre>    Use of @_ in array element with signatured subroutine is experimental
    at file.pl line 4.
</pre>
<p>The behaviour of code which attempts to do this is no longer specified, and may be subject to change in a future version.</p> <h2>Incompatible Changes</h2> <h3>A physically empty sort is now a compile-time error</h3>
<pre>    @a = sort @empty; # unaffected
    @a = sort;        # now a compile-time error
    @a = sort ();     # also a compile-time error
</pre>
<p>A bare sort used to be a weird way to create an empty list; now it croaks at compile time. This change is intended to free up some of the syntax space for possible future enhancements to &quot;sort&quot;.</p> <h2>Deprecations</h2> <h3>&quot;use VERSION&quot; (where VERSION is below v5.11) after &quot;use v5.11&quot; is deprecated</h3>
<p>When in the scope of &quot;use v5.11&quot; or later, a &quot;use vX&quot; line where <i>X</i> is lower than v5.11 will now issue a warning:</p>

<pre>    Downgrading a use VERSION declaration to below v5.11 is deprecated
</pre>
<p>For example:</p>

<pre>    use v5.14;
    say &quot;The say statement is permitted&quot;;
    use v5.8;                               # This will print a warning
    print &quot;We must use print\n&quot;;
</pre>
<p>This is because the Perl team plans to change the behavior in this case. Since Perl v5.12 (and parts of v5.11), strict is enabled <i>unless it had previously</i> <i>been disabled</i>. In other words:</p>

<pre>    no strict;
    use v5.12;  # will not enable strict, because &quot;no strict&quot; preceded it
    $x = 1;     # permitted, despite no &quot;my&quot; declaration
</pre>
<p>In the future, this behavior will be eliminated and &quot;use VERSION&quot; will <i>always</i> enable strict for versions v5.12 and later.</p>
<p>Code which wishes to mix versions in this manner should use lexical scoping with block syntax to ensure that the differently versioned regions remain lexically isolated.</p>

<pre>    {
        use v5.14;
        say &quot;The say statement is permitted&quot;;
    }
    {
        use v5.8;                           # No warning is emitted
        print &quot;We must use print\n&quot;;
    }
</pre>
<p>Of course, this is probably not something you ever need to do! If the first block compiles, it means you're using perl v5.14.0 or later.</p> <h2>Performance Enhancements</h2>
<ul> <li>We now probe for compiler support for C11 thread local storage, and where available use this for &quot;implicit context&quot; for XS extensions making API calls for a threaded Perl build. This requires fewer function calls at the C level than POSIX thread specific storage. We continue to use the pthreads approach if the C11 approach is not available. <p><i>Configure</i> run with the defaults will build an unthreaded Perl (which is slightly faster), but most operating systems ship a threaded Perl.</p> </li> <li>Perl can now be configured to no longer allocate keys for large hashes from the shared string table. <p>The same internal datatype (&quot;PVHV&quot;) is used for all of</p> </li>
</ul> <ul> <li>Symbol tables</li> <li>Objects (by default)</li> <li>Associative arrays</li>
</ul> <p>The shared string table was originally added to improve performance for blessed hashes used as objects, because every object instance has the same keys, so it is an optimisation to share memory between them. It also makes sense for symbol tables, where derived classes will have the same keys (typically method names), and the OP trees built for method calls can also share memory. The shared string table behaves roughly like a cache for hash keys.</p>
<p>But for hashes actually used as associative arrays - mapping keys to values - typically the keys are not re-used in other hashes. For example, &quot;seen&quot; hashes are keyed by object IDs (or addresses), and logically these keys won't repeat in other hashes.</p>
<p>Storing these &quot;used just once&quot; keys in the shared string table increases CPU and RAM use for no gain. For such keys the shared string table behaves as a cache with a 0% hit rate. Storing all the keys there increases the total size of the shared string table, as well as increasing the number of times it is resized as it grows. <b>Worse</b> - in any environment that has &quot;copy on write&quot; memory for child process (such as a pre-forking server), the memory pages used for the shared string table rapidly need to be copied as the child process manipulates hashes. Hence if most of the shared string table is such that keys are used only in one place, there is no benefit from re-use within the perl interpreter, but a high cost due to more pages for the OS to copy.</p>
<p>The perl interpreter can now be Configured to disable shared hash keys for &quot;large&quot; hashes (that are neither objects nor symbol tables). To do so, add &quot;-Accflags='-DPERL_USE_UNSHARED_KEYS_IN_LARGE_HASHES'&quot; to your <i>Configure</i> options. &quot;Large&quot; is a heuristic -- currently the heuristic is that sharing is disabled when adding a key to a hash triggers allocation of more storage, and the hash has more than 42 keys.</p>
<p>This <b>might</b> cause slightly increased memory usage for programs that create (unblessed) data structures that contain multiple large hashes that share the same keys. But generally our testing suggests that for the specific cases described it is a win, and other code is unaffected.</p> <dl> 
<dt>•</dt> 
<dd>In certain scenarios, creation of new scalars is now noticeably faster. <p>For example, the following code is now executing ~30% faster:</p>  <pre>    $str = &quot;A&quot; x 64;
    for (0..1_000_000) {
        @svs = split //, $str
    }
    </pre> <p>(You can read more about this one in [perl #19414] &lt;https://github.com/Perl/perl5/pull/19414&gt;.)</p> </dd>
</dl> <h2>Modules and Pragmata</h2> <h3>Updated Modules and Pragmata</h3>
<ul> <li>Archive::Tar has been upgraded from version 2.38 to 2.40.</li> <li>Attribute::Handlers has been upgraded from version 1.01 to 1.02.</li> <li>attributes has been upgraded from version 0.33 to 0.34.</li> <li>B has been upgraded from version 1.82 to 1.83.</li> <li>B::Concise has been upgraded from version 1.004 to 1.006.</li> <li>B::Deparse has been upgraded from version 1.56 to 1.64.</li> <li>bignum has been upgraded from version 0.51 to 0.65.</li> <li>charnames has been upgraded from version 1.48 to 1.50.</li> <li>Compress::Raw::Bzip2 has been upgraded from version 2.101 to 2.103.</li> <li>Compress::Raw::Zlib has been upgraded from version 2.101 to 2.105.</li> <li>CPAN has been upgraded from version 2.28 to 2.33.</li> <li>Data::Dumper has been upgraded from version 2.179 to 2.184.</li> <li>DB_File has been upgraded from version 1.855 to 1.857.</li> <li>Devel::Peek has been upgraded from version 1.30 to 1.32.</li> <li>Devel::PPPort has been upgraded from version 3.62 to 3.68.</li> <li>diagnostics has been upgraded from version 1.37 to 1.39.</li> <li>Digest has been upgraded from version 1.19 to 1.20.</li> <li>DynaLoader has been upgraded from version 1.50 to 1.52.</li> <li>Encode has been upgraded from version 3.08 to 3.17.</li> <li>Errno has been upgraded from version 1.33 to 1.36.</li> <li>experimental has been upgraded from version 0.024 to 0.028.</li> <li>Exporter has been upgraded from version 5.76 to 5.77.</li> <li>ExtUtils::MakeMaker has been upgraded from version 7.62 to 7.64.</li> <li>ExtUtils::Miniperl has been upgraded from version 1.10 to 1.11.</li> <li>ExtUtils::ParseXS has been upgraded from version 3.43 to 3.45.</li> <li>ExtUtils::Typemaps has been upgraded from version 3.43 to 3.45.</li> <li>Fcntl has been upgraded from version 1.14 to 1.15.</li> <li>feature has been upgraded from version 1.64 to 1.72.</li> <li>File::Compare has been upgraded from version 1.1006 to 1.1007.</li> <li>File::Copy has been upgraded from version 2.35 to 2.39.</li> <li>File::Fetch has been upgraded from version 1.00 to 1.04.</li> <li>File::Find has been upgraded from version 1.39 to 1.40.</li> <li>File::Glob has been upgraded from version 1.33 to 1.37.</li> <li>File::Spec has been upgraded from version 3.80 to 3.84.</li> <li>File::stat has been upgraded from version 1.09 to 1.12.</li> <li>FindBin has been upgraded from version 1.52 to 1.53.</li> <li>GDBM_File has been upgraded from version 1.19 to 1.23.</li> <li>Hash::Util has been upgraded from version 0.25 to 0.28.</li> <li>Hash::Util::FieldHash has been upgraded from version 1.21 to 1.26.</li> <li>HTTP::Tiny has been upgraded from version 0.076 to 0.080.</li> <li>I18N::Langinfo has been upgraded from version 0.19 to 0.21.</li> <li>if has been upgraded from version 0.0609 to 0.0610.</li> <li>IO has been upgraded from version 1.46 to 1.50.</li> <li>IO-Compress has been upgraded from version 2.102 to 2.106.</li> <li>IPC::Open3 has been upgraded from version 1.21 to 1.22.</li> <li>JSON::PP has been upgraded from version 4.06 to 4.07.</li> <li>libnet has been upgraded from version 3.13 to 3.14.</li> <li>Locale::Maketext has been upgraded from version 1.29 to 1.31.</li> <li>Math::BigInt has been upgraded from version 1.999818 to 1.999830.</li> <li>Math::BigInt::FastCalc has been upgraded from version 0.5009 to 0.5012.</li> <li>Math::BigRat has been upgraded from version 0.2614 to 0.2621.</li> <li>Module::CoreList has been upgraded from version 5.20210520 to 5.20220520.</li> <li>mro has been upgraded from version 1.25_001 to 1.26.</li> <li>NEXT has been upgraded from version 0.68 to 0.69.</li> <li>Opcode has been upgraded from version 1.50 to 1.57.</li> <li>open has been upgraded from version 1.12 to 1.13.</li> <li>overload has been upgraded from version 1.33 to 1.35.</li> <li>perlfaq has been upgraded from version 5.20210411 to 5.20210520.</li> <li>PerlIO has been upgraded from version 1.11 to 1.12.</li> <li>Pod::Functions has been upgraded from version 1.13 to 1.14.</li> <li>Pod::Html has been upgraded from version 1.27 to 1.33.</li> <li>Pod::Simple has been upgraded from version 3.42 to 3.43.</li> <li>POSIX has been upgraded from version 1.97 to 2.03.</li> <li>re has been upgraded from version 0.41 to 0.43.</li> <li>Scalar::Util has been upgraded from version 1.55 to 1.62.</li> <li>sigtrap has been upgraded from version 1.09 to 1.10.</li> <li>Socket has been upgraded from version 2.031 to 2.033.</li> <li>sort has been upgraded from version 2.04 to 2.05.</li> <li>Storable has been upgraded from version 3.23 to 3.26.</li> <li>Sys::Hostname has been upgraded from version 1.23 to 1.24.</li> <li>Test::Harness has been upgraded from version 3.43 to 3.44.</li> <li>Test::Simple has been upgraded from version 1.302183 to 1.302190.</li> <li>Text::ParseWords has been upgraded from version 3.30 to 3.31.</li> <li>Text::Tabs has been upgraded from version 2013.0523 to 2021.0814.</li> <li>Text::Wrap has been upgraded from version 2013.0523 to 2021.0814.</li> <li>threads has been upgraded from version 2.26 to 2.27.</li> <li>threads::shared has been upgraded from version 1.62 to 1.64.</li> <li>Tie::Handle has been upgraded from version 4.2 to 4.3.</li> <li>Tie::Hash has been upgraded from version 1.05 to 1.06.</li> <li>Tie::Scalar has been upgraded from version 1.05 to 1.06.</li> <li>Tie::SubstrHash has been upgraded from version 1.00 to 1.01.</li> <li>Time::HiRes has been upgraded from version 1.9767 to 1.9770.</li> <li>Unicode::Collate has been upgraded from version 1.29 to 1.31.</li> <li>Unicode::Normalize has been upgraded from version 1.28 to 1.31.</li> <li>Unicode::UCD has been upgraded from version 0.75 to 0.78.</li> <li>UNIVERSAL has been upgraded from version 1.13 to 1.14.</li> <li>version has been upgraded from version 0.9928 to 0.9929.</li> <li>VMS::Filespec has been upgraded from version 1.12 to 1.13.</li> <li>VMS::Stdio has been upgraded from version 2.45 to 2.46.</li> <li>warnings has been upgraded from version 1.51 to 1.58.</li> <li>Win32 has been upgraded from version 0.57 to 0.59.</li> <li>XS::APItest has been upgraded from version 1.16 to 1.22.</li> <li>XS::Typemap has been upgraded from version 0.18 to 0.19.</li> <li>XSLoader has been upgraded from version 0.30 to 0.31.</li>
</ul> <h2>Documentation</h2> <h3>New Documentation</h3>
<p><i>Porting/vote_admin_guide.pod</i></p>
<p>This document provides the process for administering an election or vote within the Perl Core Team.</p> <h3>Changes to Existing Documentation</h3>
<p>We have attempted to update the documentation to reflect the changes listed in this document. If you find any we have missed, open an issue at &lt;https://github.com/Perl/perl5/issues&gt;.</p>
<p>Additionally, the following selected changes have been made:</p>
<p><i>perlapi</i></p>
<dl> 
<dt>•</dt> 
<dd>This has been cleaned up some, and more than 80% of the (previously many) undocumented functions have now either been documented or deemed to have been inappropriately marked as API. <p>As always, Patches Welcome!</p> </dd>
</dl>
<p><i>perldeprecation</i></p>
<dl> 
<dt>•</dt> 
<dd>notes the new location for functions moved from Pod::Html to Pod::Html::Util that are no longer intended to be used outside of core.</dd>
</dl>
<p><i>perlexperiment</i></p>
<dl> 
<dt>•</dt> 
<dd>notes the &quot;:win32&quot; IO pseudolayer is removed (this happened in 5.35.2).</dd>
</dl>
<p><i>perlgov</i></p>
<ul> <li>The election process has been finetuned to allow the vote to be skipped if there are no more candidates than open seats.</li> <li>A special election is now allowed to be postponed for up to twelve weeks, for example until a normal election.</li>
</ul>
<p><i>perlop</i></p>
<dl> 
<dt>•</dt> 
<dd>now notes that an invocant only needs to be an object or class name for method calls, not for subroutine references.</dd>
</dl>
<p><i>perlre</i></p>
<dl> 
<dt>•</dt> 
<dd>Updated to discourage the use of the /d regexp modifier.</dd>
</dl>
<p><i>perlrun</i></p>
<ul> <li><b>-?</b> is now a synonym for <b>-h</b></li> <li><b>-g</b> is now a synonym for <b>-0777</b></li>
</ul> <h2>Diagnostics</h2>
<p>The following additions or changes have been made to diagnostic output, including warnings and fatal error messages. For the complete list of diagnostic messages, see perldiag.</p> <h3>New Diagnostics</h3>
<p><i>New Errors</i></p>
<ul> <li>Can't &quot;%s&quot; out of a &quot;defer&quot; block <p>(F) An attempt was made to jump out of the scope of a defer block by using a control-flow statement such as &quot;return&quot;, &quot;goto&quot; or a loop control. This is not permitted.</p> </li> <li>Can't modify %s in %s (for scalar assignment to &quot;undef&quot;) <p>Attempting to perform a scalar assignment to &quot;undef&quot;, for example via &quot;undef = $foo;&quot;, previously triggered a fatal runtime error with the message &quot;Modification of a read-only value attempted.&quot; It is more helpful to detect such attempted assignments prior to runtime, so they are now compile time errors, resulting in the message &quot;Can't modify undef operator in scalar assignment&quot;.</p> </li> <li>panic: newFORLOOP, %s <p>The parser failed an internal consistency check while trying to parse a &quot;foreach&quot; loop.</p> </li>
</ul>
<p><i>New Warnings</i></p>
<ul> <li>Built-in function '%s' is experimental <p>A call is being made to a function in the &quot;builtin::&quot; namespace, which is currently experimental.</p> </li> <li>defer is experimental <p>The &quot;defer&quot; block modifier is experimental. If you want to use the feature, disable the warning with &quot;no warnings 'experimental::defer'&quot;, but know that in doing so you are taking the risk that your code may break in a future Perl version.</p> </li> <li>Downgrading a use VERSION declaration to below v5.11 is deprecated <p>This warning is emitted on a &quot;use VERSION&quot; statement that requests a version below v5.11 (when the effects of &quot;use strict&quot; would be disabled), after a previous declaration of one having a larger number (which would have enabled these effects)</p> </li> <li>for my (...) is experimental <p>This warning is emitted if you use &quot;for&quot; to iterate multiple values at a time. This syntax is currently experimental and its behaviour may change in future releases of Perl.</p> </li> <li>Implicit use of @_ in %s with signatured subroutine is experimental <p>An expression that implicitly involves the @_ arguments array was found in a subroutine that uses a signature.</p> </li> <li>Use of @_ in %s with signatured subroutine is experimental <p>An expression involving the @_ arguments array was found in a subroutine that uses a signature.</p> </li> <li>Wide character in $0 <p>Attempts to put wide characters into the program name ($0) now provoke this warning.</p> </li>
</ul> <h3>Changes to Existing Diagnostics</h3>
<ul> <li>'/' does not take a repeat count in %s <p>This warning used to not include the &quot;in %s&quot;.</p> </li> <li>Subroutine %s redefined <p>Localized subroutine redefinitions no longer trigger this warning.</p> </li> <li>unexpected constant lvalue entersub entry via type/targ %d:%d&quot; now has a panic prefix <p>This makes it consistent with other checks of internal consistency when compiling a subroutine.</p> </li> <li>Useless use of sort in scalar context is now in the new &quot;scalar&quot; category. <p>When &quot;sort&quot; is used in scalar context, it provokes a warning that doing this is not useful. This warning used to be in the &quot;void&quot; category. A new category for warnings about scalar context has now been added, called &quot;scalar&quot;.</p> </li> <li>Removed a number of diagnostics <p>Many diagnostics that have been removed from the perl core across many years have now <i>also</i> been removed from the documentation.</p> </li>
</ul> <h2>Configuration and Compilation</h2>
<ul> <li>The Perl C source code now uses some C99 features, which we have verified are supported by all compilers we target. This means that Perl's headers now contain some code that is legal in C99 but not C89. <p>This may cause problems for some XS modules that unconditionally add &quot;-Werror=declaration-after-statement&quot; to their C compiler flags if compiling with gcc or clang. Earlier versions of Perl support long obsolete compilers that are strict in rejecting certain C99 features, particularly mixed declarations and code, and hence it makes sense for XS module authors to audit that their code does not violate this. However, doing this is now only possible on these earlier versions of Perl, hence these modules need to be changed to only add this flag for &quot;$] &lt; 5.035005&quot;.</p> </li> <li>The makedepend step is now run in parallel by using make <p>When using MAKEFLAGS=-j8, this significantly reduces the time required for:</p>  <pre>    sh ./makedepend MAKE=make cflags
    </pre> </li> <li><i>Configure</i> now tests whether &quot;#include &lt;xlocale.h&gt;&quot; is required to use the POSIX 1003 thread-safe locale functions or some related extensions. This prevents problems where a non-public <i>xlocale.h</i> is removed in a library update, or <i>xlocale.h</i> isn't intended for public use. (github #18936 &lt;https://github.com/Perl/perl5/pull/18936&gt;)</li>
</ul> <h2>Testing</h2>
<p>Tests were added and changed to reflect the other additions and changes in this release.</p> <h2>Platform Support</h2> <h3>Windows</h3>
<ul> <li>Support for old MSVC++ (pre-VC12) has been removed <p>These did not support C99 and hence can no longer be used to compile perl.</p> </li> <li>Support for compiling perl on Windows using Microsoft Visual Studio 2022 (containing Visual C++ 14.3) has been added.</li> <li>The :win32 IO layer has been removed. This experimental replacement for the :unix layer never reached maturity in its nearly two decades of existence.</li>
</ul> <h3>VMS</h3>
<dl> 
<dt>&quot;keys %ENV&quot; on VMS returns consistent results</dt> 
<dd>On VMS entries in the %ENV hash are loaded from the OS environment on first access, hence the first iteration of %ENV requires the entire environment to be scanned to find all possible keys. This initialisation had always been done correctly for full iteration, but previously was not happening for %ENV in scalar context, meaning that &quot;scalar %ENV&quot; would return 0 if called before any other %ENV access, or would only return the count of keys accessed if there had been no iteration. <p>These bugs are now fixed - %ENV and &quot;keys %ENV&quot; in scalar context now return the correct result - the count of all keys in the environment.</p> </dd>
</dl> <h3>Discontinued Platforms</h3>
<dl> 
<dt>AT&amp;T UWIN</dt> 
<dd>UWIN is a UNIX compatibility layer for Windows. It was last released in 2012 and has been superseded by Cygwin these days.</dd> 
<dt>DOS/DJGPP</dt> 
<dd>DJGPP is a port of the GNU toolchain to 32-bit x86 systems running DOS. The last known attempt to build Perl on it was on 5.20, which only got as far as building miniperl.</dd> 
<dt>NetWare</dt> 
<dd>Support code for Novell NetWare has been removed. NetWare was a server operating system by Novell. The port was last updated in July 2002, and the platform itself in May 2009. <p>Unrelated changes accidentally broke the build for the NetWare port in September 2009, and in 12 years no-one has reported this.</p> </dd>
</dl> <h3>Platform-Specific Notes</h3>
<dl> 
<dt>z/OS</dt> 
<dd>This update enables us to build EBCDIC static/dynamic and 31-bit/64-bit addressing mode Perl. The number of tests that pass is consistent with the baseline before these updates. <p>These changes also provide the base support to be able to provide ASCII static/dynamic and 31-bit/64-bit addressing mode Perl.</p> <p>The z/OS (previously called OS/390) README was updated to describe ASCII and EBCDIC builds.</p> </dd>
</dl> <h2>Internal Changes</h2>
<ul> <li>Since the removal of PERL_OBJECT in Perl 5.8, PERL_IMPLICIT_CONTEXT and MULTIPLICITY have been synonymous and they were being used interchangeably. To simplify the code, all instances of PERL_IMPLICIT_CONTEXT have been replaced with MULTIPLICITY. <p>PERL_IMPLICIT_CONTEXT will remain defined for compatibility with XS modules.</p> </li> <li>The API constant formerly named &quot;G_ARRAY&quot;, indicating list context, has now been renamed to a more accurate &quot;G_LIST&quot;. A compatibility macro &quot;G_ARRAY&quot; has been added to allow existing code to work unaffected. New code should be written using the new constant instead. This is supported by &quot;Devel::PPPort&quot; version 3.63.</li> <li>Macros have been added to <i>perl.h</i> to facilitate version comparisons: &quot;PERL_GCC_VERSION_GE&quot;, &quot;PERL_GCC_VERSION_GT&quot;, &quot;PERL_GCC_VERSION_LE&quot; and &quot;PERL_GCC_VERSION_LT&quot;. <p>Inline functions have been added to <i>embed.h</i> to determine the position of the least significant 1 bit in a word: &quot;lsbit_pos32&quot; and &quot;lsbit_pos64&quot;.</p> </li> <li>&quot;Perl_ptr_table_clear&quot; has been deleted. This has been marked as deprecated since v5.14.0 (released in 2011), and is not used by any code on CPAN.</li> <li>Added new boolean macros and functions. See &quot;Stable boolean tracking&quot; for related information and perlapi for documentation.</li>
</ul> <ul> <li>sv_setbool</li> <li>sv_setbool_mg</li> <li>SvIsBOOL</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Added 4 missing functions for dealing with RVs:</dd>
</dl> <ul> <li>sv_setrv_noinc</li> <li>sv_setrv_noinc_mg</li> <li>sv_setrv_inc</li> <li>sv_setrv_inc_mg</li>
</ul> 
<ul> <li>xs_handshake()'s two failure modes now provide distinct messages.</li> <li>Memory for hash iterator state (&quot;struct xpvhv_aux&quot;) is now allocated as part of the hash body, instead of as part of the block of memory allocated for the main hash array.</li> <li>A new <b>phase_name()</b> interface provides access to the name for each interpreter phase (i.e., PL_phase value).</li> <li>The &quot;pack&quot; behavior of &quot;U&quot; has changed for EBCDIC.</li> <li>New equality-test functions &quot;sv_numeq&quot; and &quot;sv_streq&quot; have been added, along with &quot;..._flags&quot;-suffixed variants. These expose a simple and consistent API to perform numerical or string comparison which is aware of operator overloading.</li> <li>Reading the string form of an integer value no longer sets the flag &quot;SVf_POK&quot;. The string form is still cached internally, and still re-read directly by the macros SvPV(sv) <i>etc</i> (inline, without calling a C function). XS code that already calls the APIs to get values will not be affected by this change. XS code that accesses flags directly instead of using API calls to express its intent <i>might</i> break, but such code likely is already buggy if passed some other values, such as floating point values or objects with string overloading. <p>This small change permits code (such as JSON serializers) to reliably determine between</p> </li>
</ul> <ul> <li>a value that was initially <b>written</b> as an integer, but then <b>read</b> as a string  <pre>    my $answer = 42;
    print &quot;The answer is $answer\n&quot;;
    </pre> </li> <li>that same value that was initially <b>written</b> as a string, but then <b>read</b> as an integer  <pre>    my $answer = &quot;42&quot;;
    print &quot;That doesn't look right\n&quot;
        unless $answer == 6 * 9;
    </pre> </li>
</ul> <p>For the first case (originally written as an integer), we now have:</p>

<pre>    use Devel::Peek;
    my $answer = 42;
    Dump ($answer);
    my $void = &quot;$answer&quot;;
    print STDERR &quot;\n&quot;;
    Dump($answer)
    SV = IV(0x562538925778) at 0x562538925788
      REFCNT = 1
      FLAGS = (IOK,pIOK)
      IV = 42
    SV = PVIV(0x5625389263c0) at 0x562538925788
      REFCNT = 1
      FLAGS = (IOK,pIOK,pPOK)
      IV = 42
      PV = 0x562538919b50 &quot;42&quot;\0
      CUR = 2
      LEN = 10
</pre>
<p>For the second (originally written as a string), we now have:</p>

<pre>    use Devel::Peek;
    my $answer = &quot;42&quot;;
    Dump ($answer);
    my $void = $answer == 6 * 9;
    print STDERR &quot;\n&quot;;
    Dump($answer)'
    SV = PV(0x5586ffe9bfb0) at 0x5586ffec0788
      REFCNT = 1
      FLAGS = (POK,IsCOW,pPOK)
      PV = 0x5586ffee7fd0 &quot;42&quot;\0
      CUR = 2
      LEN = 10
      COW_REFCNT = 1
    SV = PVIV(0x5586ffec13c0) at 0x5586ffec0788
      REFCNT = 1
      FLAGS = (IOK,POK,IsCOW,pIOK,pPOK)
      IV = 42
      PV = 0x5586ffee7fd0 &quot;42&quot;\0
      CUR = 2
      LEN = 10
      COW_REFCNT = 1
</pre>
<p>(One can't rely on the presence or absence of the flag &quot;SVf_IsCOW&quot; to determine the history of operations on a scalar.)</p>
<p>Previously both cases would be indistinguishable, with all 4 flags set:</p>

<pre>    SV = PVIV(0x55d4d62edaf0) at 0x55d4d62f0930
      REFCNT = 1
      FLAGS = (IOK,POK,pIOK,pPOK)
      IV = 42
      PV = 0x55d4d62e1740 &quot;42&quot;\0
      CUR = 2
      LEN = 10
</pre>
<p>(and possibly &quot;SVf_IsCOW&quot;, but not always)</p>
<p>This now means that if XS code <i>really</i> needs to determine which form a value was first written as, it should implement logic roughly</p>

<pre>    if (flags &amp; SVf_IOK|SVf_NOK) &amp;&amp; !(flags &amp; SVf_POK)
        serialize as number
    else if (flags &amp; SVf_POK)
        serialize as string
    else
        the existing guesswork ...
</pre>
<p>Note that this doesn't cover &quot;dualvars&quot; - scalars that report different values when asked for their string form or number form (such as $!). Most serialization formats cannot represent such duplicity.</p>
<p><i>The existing guesswork</i> remains because as well as dualvars, values might be &quot;undef&quot;, references, overloaded references, typeglobs and other things that Perl itself can represent but do not map one-to-one into external formats, so need some amount of approximation or encapsulation.</p> <dl> 
<dt>•</dt> 
<dd>&quot;sv_dump&quot; (and Devel::Peek’s &quot;Dump&quot; function) now escapes high-bit octets in the PV as hex rather than octal. Since most folks understand hex more readily than octal, this should make these dumps a bit more legible. This does <b>not</b> affect any other diagnostic interfaces like &quot;pv_display&quot;.</dd>
</dl> <h2>Selected Bug Fixes</h2>
<ul> <li><b>utime()</b> now correctly sets errno/$! when called on a closed handle.</li> <li>The flags on the OPTVAL parameter to <b>setsockopt()</b> were previously checked before magic was called, possibly treating a numeric value as a packed buffer or vice versa. It also ignored the UTF-8 flag, potentially treating the internal representation of an upgraded SV as the bytes to supply to the <b>setsockopt()</b> system call. (github #18660 &lt;https://github.com/Perl/perl5/issues/18660&gt;)</li> <li>Only set IOKp, not IOK on $) and $(. This was issue #18955 &lt;https://github.com/Perl/perl5/issues/18955&gt;: This will prevent serializers from serializing these variables as numbers (which loses the additional groups). This restores behaviour from 5.16</li> <li>Use of the &quot;mktables&quot; debugging facility would cause perl to croak since v5.31.10; this problem has now been fixed.</li> <li>&quot;makedepend&quot; logic is now compatible with BSD make (fixes GH #19046 &lt;https://github.com/Perl/perl5/issues/19046&gt;).</li> <li>Calling &quot;untie&quot; on a tied hash that is partway through iteration now frees the iteration state immediately. <p>Iterating a tied hash causes perl to store a copy of the current hash key to track the iteration state, with this stored copy passed as the second parameter to &quot;NEXTKEY&quot;. This internal state is freed immediately when tie hash iteration completes, or if the hash is destroyed, but due to an implementation oversight, it was not freed if the hash was untied. In that case, the internal copy of the key would persist until the earliest of</p> </li>
</ul> <dl> 
<dt>1.</dt> 
<dd>&quot;tie&quot; was called again on the same hash</dd> 
<dt>2.</dt> 
<dd>The (now untied) hash was iterated (ie passed to any of &quot;keys&quot;, &quot;values&quot; or &quot;each&quot;)</dd> 
<dt>3.</dt> 
<dd>The hash was destroyed.</dd>
</dl> <p>This inconsistency is now fixed - the internal state is now freed immediately by &quot;untie&quot;.</p>
<p>As the precise timing of this behaviour can be observed with pure Perl code (the timing of &quot;DESTROY&quot; on objects returned from &quot;FIRSTKEY&quot; and &quot;NEXTKEY&quot;) it's just possible that some code is sensitive to it.</p> <ul> <li>The Internals::getcwd() function added for bootstrapping miniperl in perl 5.30.0 is now only available in miniperl. [github #19122]</li> <li>Setting a breakpoint on a BEGIN or equivalently a &quot;use&quot; statement could cause a memory write to a freed &quot;dbstate&quot; op. [GH #19198 &lt;https://github.com/Perl/perl5/issues/19198&gt;]</li> <li>When bareword filehandles are disabled, the parser was interpreting any bareword as a filehandle, even when immediately followed by parens.</li>
</ul> <h2>Errata From Previous Releases</h2>
<dl> 
<dt>•</dt> 
<dd>perl5300delta mistakenly identified a CVE whose correct identification is CVE-2015-1592.</dd>
</dl> <h2>Obituaries</h2>
<p>Raun &quot;Spider&quot; Boardman (SPIDB on CPAN), author of at least 66 commits to the Perl 5 core distribution between 1996 and 2002, passed away May 24, 2021 from complications of COVID. He will be missed.</p>
<p>David H. Adler (DHA) passed away on November 16, 2021. In 1997, David co-founded NY.pm, the first Perl user group, and in 1998 co-founded Perl Mongers to help establish other user groups across the globe. He was a frequent attendee at Perl conferences in both North America and Europe and well known for his role in organizing <i>Bad Movie Night</i> celebrations at those conferences. He also contributed to the work of the Perl Foundation, including administering the White Camel awards for community service. He will be missed.</p> <h2>Acknowledgements</h2>
<p>Perl 5.36.0 represents approximately a year of development since Perl 5.34.0 and contains approximately 250,000 lines of changes across 2,000 files from 82 authors.</p>
<p>Excluding auto-generated files, documentation and release tools, there were approximately 190,000 lines of changes to 1,300 .pm, .t, .c and .h files.</p>
<p>Perl continues to flourish into its fourth decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.36.0:</p>
<p>Alyssa Ross, Andrew Fresh, Aristotle Pagaltzis, Asher Mancinelli, Atsushi Sugawara, Ben Cornett, Bernd, Biswapriyo Nath, Brad Barden, Bram, Branislav Zahradník, brian d foy, Chad Granum, Chris 'BinGOs' Williams, Christian Walde (Mithaldu), Christopher Yeleighton, Craig A. Berry, cuishuang, Curtis Poe, Dagfinn Ilmari Mannsåker, Dan Book, Daniel Laügt, Dan Jacobson, Dan Kogai, Dave Cross, Dave Lambley, David Cantrell, David Golden, David Marshall, David Mitchell, E. Choroba, Eugen Konkov, Felipe Gasper, François Perrad, Graham Knop, H.Merijn Brand, Hugo van der Sanden, Ilya Sashcheka, Ivan Panchenko, Jakub Wilk, James E Keenan, James Raspass, Karen Etheridge, Karl Williamson, Leam Hall, Leon Timmermans, Magnus Woldrich, Matthew Horsfall, Max Maischein, Michael G Schwern, Michiel Beijen, Mike Fulton, Neil Bowers, Nicholas Clark, Nicolas R, Niyas Sait, Olaf Alders, Paul Evans, Paul Marquess, Petar-Kaleychev, Pete Houston, Renee Baecker, Ricardo Signes, Richard Leach, Robert Rothenberg, Sawyer X, Scott Baker, Sergey Poznyakoff, Sergey Zhmylove, Sisyphus, Slaven Rezic, Steve Hay, Sven Kirmess, TAKAI Kousuke, Thibault Duponchelle, Todd Rinaldo, Tomasz Konojacki, Tomoyuki Sadahiro, Tony Cook, Unicode Consortium, Yves Orton, Михаил Козачков.</p>
<p>The list above is almost certainly incomplete as it is automatically generated from version control history. In particular, it does not include the names of the (very much appreciated) contributors who reported issues to the Perl bug tracker.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p>
<p>For a more complete list of all of Perl's historical contributors, please see the AUTHORS file in the Perl source distribution.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the perl bug database at &lt;https://github.com/Perl/perl5/issues&gt;. There may also be information at &lt;http://www.perl.org/&gt;, the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please open an issue at &lt;https://github.com/Perl/perl5/issues&gt;. Be sure to trim your bug down to a tiny but sufficient test case.</p>
<p>If the bug you are reporting has security implications which make it inappropriate to send to a public issue tracker, then see &quot;SECURITY VULNERABILITY CONTACT INFORMATION&quot; in perlsec for details of how to report the issue.</p> <h2>Give Thanks</h2>
<p>If you wish to thank the Perl 5 Porters for the work we had done in Perl 5, you can do so by running the &quot;perlthanks&quot; program:</p>

<pre>    perlthanks
</pre>
<p>This will send an email to the Perl 5 Porters list with your show of thanks.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
