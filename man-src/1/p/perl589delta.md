---

title: "perl589delta(1)"
name: "perl589delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl589delta/"
description: "perl589delta – what is new for perl v5.8.9"
---

<p>perl589delta – what is new for perl v5.8.9</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.8.8 release and the 5.8.9 release.</p> <h2>Notice</h2>
<p>The 5.8.9 release will be the last significant release of the 5.8.x series. Any future releases of 5.8.x will likely only be to deal with security issues, and platform build failures. Hence you should look to migrating to 5.10.x, if you have not started already. See &quot;Known Problems&quot; for more information.</p> <h2>Incompatible Changes</h2>
<p>A particular construction in the source code of extensions written in C++ may need changing. See &quot;Changed Internals&quot; for more details. All extensions written in C, most written in C++, and all existing compiled extensions are unaffected. This was necessary to improve C++ support.</p>
<p>Other than this, there are no changes intentionally incompatible with 5.8.8. If any exist, they are bugs and reports are welcome.</p> <h2>Core Enhancements</h2> <h3>Unicode Character Database 5.1.0</h3>
<p>The copy of the Unicode Character Database included in Perl 5.8 has been updated to 5.1.0 from 4.1.0. See &lt;http://www.unicode.org/versions/Unicode5.1.0/#NotableChanges&gt; for the notable changes.</p> <h3>stat and -X on directory handles</h3>
<p>It is now possible to call &quot;stat&quot; and the &quot;-X&quot; filestat operators on directory handles. As both directory and file handles are barewords, there can be ambiguities over which was intended. In these situations the file handle semantics are preferred. Both also treat *FILE{IO} filehandles like *FILE filehandles.</p> <h3>Source filters in @INC</h3>
<p>It's possible to enhance the mechanism of subroutine hooks in @INC by adding a source filter on top of the filehandle opened and returned by the hook. This feature was planned a long time ago, but wasn't quite working until now. See &quot;require&quot; in perlfunc for details. (Nicholas Clark)</p> <h3>Exceptions in constant folding</h3>
<p>The constant folding routine is now wrapped in an exception handler, and if folding throws an exception (such as attempting to evaluate 0/0), perl now retains the current optree, rather than aborting the whole program. Without this change, programs would not compile if they had expressions that happened to generate exceptions, even though those expressions were in code that could never be reached at runtime. (Nicholas Clark, Dave Mitchell)</p> <h3>&quot;no VERSION&quot;</h3>
<p>You can now use &quot;no&quot; followed by a version number to specify that you want to use a version of perl older than the specified one.</p> <h3>Improved internal UTF-8 caching code</h3>
<p>The code that caches calculated UTF-8 byte offsets for character offsets for a string has been re-written. Several bugs have been located and eliminated, and the code now makes better use of the information it has, so should be faster. In particular, it doesn't scan to the end of a string before calculating an offset within the string, which should speed up some operations on long strings. It is now possible to disable the caching code at run time, to verify that it is not the cause of suspected problems.</p> <h3>Runtime relocatable installations</h3>
<p>There is now <i>Configure</i> support for creating a perl tree that is relocatable at run time. see &quot;Relocatable installations&quot;.</p> <h3>New internal variables</h3>
<dl> 
<dt>&quot;${^CHILD_ERROR_NATIVE}&quot;</dt> 
<dd>This variable gives the native status returned by the last pipe close, backtick command, successful call to &quot;wait&quot; or &quot;waitpid&quot;, or from the &quot;system&quot; operator. See perlvar for details. (Contributed by Gisle Aas.)</dd> 
<dt>&quot;${^UTF8CACHE}&quot;</dt> 
<dd>This variable controls the state of the internal UTF-8 offset caching code. 1 for on (the default), 0 for off, -1 to debug the caching code by checking all its results against linear scans, and panicking on any discrepancy.</dd>
</dl> <h3>&quot;readpipe&quot; is now overridable</h3>
<p>The built-in function &quot;readpipe&quot; is now overridable. Overriding it permits also to override its operator counterpart, &quot;qx//&quot; (also known as ``).</p> <h3>simple exception handling macros</h3>
<p>Perl 5.8.9 (and 5.10.0 onwards) now provides a couple of macros to do very basic exception handling in XS modules. You can use these macros if you call code that may &quot;croak&quot;, but you need to do some cleanup before giving control back to Perl. See &quot;Exception Handling&quot; in perlguts for more details.</p> <h3>-D option enhancements</h3>
<ul> <li>&quot;-Dq&quot; suppresses the <i>EXECUTING...</i> message when running under &quot;-D&quot;</li> <li>&quot;-Dl&quot; logs runops loop entry and exit, and jump level popping.</li> <li>&quot;-Dv&quot; displays the process id as part of the trace output.</li>
</ul> <h3>XS-assisted SWASHGET</h3>
<p>Some pure-perl code that the regexp engine was using to retrieve Unicode properties and transliteration mappings has been reimplemented in XS for faster execution. (SADAHIRO Tomoyuki)</p> <h3>Constant subroutines</h3>
<p>The interpreter internals now support a far more memory efficient form of inlineable constants. Storing a reference to a constant value in a symbol table is equivalent to a full typeglob referencing a constant subroutine, but using about 400 bytes less memory. This proxy constant subroutine is automatically upgraded to a real typeglob with subroutine if necessary. The approach taken is analogous to the existing space optimisation for subroutine stub declarations, which are stored as plain scalars in place of the full typeglob.</p>
<p>However, to aid backwards compatibility of existing code, which (wrongly) does not expect anything other than typeglobs in symbol tables, nothing in core uses this feature, other than the regression tests.</p>
<p>Stubs for prototyped subroutines have been stored in symbol tables as plain strings, and stubs for unprototyped subroutines as the number -1, since 5.005, so code which assumes that the core only places typeglobs in symbol tables has been making incorrect assumptions for over 10 years.</p> <h2>New Platforms</h2>
<p>Compile support added for:</p>
<ul> <li>DragonFlyBSD</li> <li>MidnightBSD</li> <li>MirOS BSD</li> <li>RISC OS</li> <li>Cray XT4/Catamount</li>
</ul> <h2>Modules and Pragmata</h2> <h3>New Modules</h3>
<ul> <li>&quot;Module::Pluggable&quot; is a simple framework to create modules that accept pluggable sub-modules. The bundled version is 3.8</li> <li>&quot;Module::CoreList&quot; is a hash of hashes that is keyed on perl version as indicated in $]. The bundled version is 2.17</li> <li>&quot;Win32API::File&quot; now available in core on Microsoft Windows. The bundled version is 0.1001_01</li> <li>&quot;Devel::InnerPackage&quot; finds all the packages defined by a single file. It is part of the &quot;Module::Pluggable&quot; distribution. The bundled version is 0.3</li>
</ul> <h3>Updated Modules</h3>
<ul> <li>&quot;attributes&quot; upgraded to version 0.09</li> <li>&quot;AutoLoader&quot; upgraded to version 5.67</li> <li>&quot;AutoSplit&quot; upgraded to 1.06</li> <li>&quot;autouse&quot; upgraded to version 1.06</li> <li>&quot;B&quot; upgraded from 1.09_01 to 1.19</li>
</ul> <ul> <li>provides new pad related abstraction macros &quot;B::NV::COP_SEQ_RANGE_LOW&quot;, &quot;B::NV::COP_SEQ_RANGE_HIGH&quot;, &quot;B::NV::PARENT_PAD_INDEX&quot;, &quot;B::NV::PARENT_FAKELEX_FLAGS&quot;, which hides the difference in storage in 5.10.0 and later.</li> <li>provides &quot;B::sub_generation&quot;, which exposes &quot;PL_sub_generation&quot;</li> <li>provides &quot;B::GV::isGV_with_GP&quot;, which on pre-5.10 perls always returns true.</li> <li>New type &quot;B::HE&quot; added with methods &quot;VAL&quot;, &quot;HASH&quot; and &quot;SVKEY_force&quot;</li> <li>The &quot;B::GVf_IMPORTED_CV&quot; flag is now set correctly when a proxy constant subroutine is imported.</li> <li>bugs fixed in the handling of &quot;PMOP&quot;s.</li> <li>&quot;B::BM::PREVIOUS&quot; returns now &quot;U32&quot;, not &quot;U16&quot;. &quot;B::CV::START&quot; and &quot;B:CV::ROOT&quot; return now &quot;NULL&quot; on an XSUB, &quot;B::CV::XSUB&quot; and &quot;B::CV::XSUBANY&quot; return 0 on a non-XSUB.</li>
</ul> 
<ul> <li>&quot;B::C&quot; upgraded to 1.05</li> <li>&quot;B::Concise&quot; upgraded to 0.76</li>
</ul> <ul> <li>new option &quot;-src&quot; causes the rendering of each statement (starting with the nextstate OP) to be preceded by the first line of source code that generates it.</li> <li>new option &quot;-stash=&quot;somepackage&quot;&quot;, &quot;require&quot;s &quot;somepackage&quot;, and then renders each function defined in its namespace.</li> <li>now has documentation of detailed hint symbols.</li>
</ul> 
<ul> <li>&quot;B::Debug&quot; upgraded to version 1.05</li> <li>&quot;B::Deparse&quot; upgraded to version 0.87</li>
</ul> <ul> <li>properly deparse &quot;print readpipe $x, $y&quot;.</li> <li>now handles &quot;''-&gt;()&quot;, ::(), &quot;sub :: {}&quot;, <i>etc.</i> correctly [RT #43010]. All bugs in parsing these kinds of syntax are now fixed:  <pre>    perl -MO=Deparse -e '&quot;my %h = &quot;-&gt;()'
    perl -MO=Deparse -e '::-&gt;()'
    perl -MO=Deparse -e 'sub :: {}'
    perl -MO=Deparse -e 'package a; sub a::b::c {}'
    perl -MO=Deparse -e 'sub the::main::road {}'
    </pre> </li> <li>does <b>not</b> deparse $^H{v_string}, which is automatically set by the internals.</li>
</ul> 
<ul> <li>&quot;B::Lint&quot; upgraded to version 1.11</li> <li>&quot;B::Terse&quot; upgraded to version 1.05</li> <li>&quot;base&quot; upgraded to version 2.13</li>
</ul> <ul> <li>loading a module via base.pm would mask a global $SIG{__DIE__} in that module.</li> <li>push all classes at once in @ISA</li>
</ul> 
<ul> <li>&quot;Benchmark&quot; upgraded to version 1.10</li> <li>&quot;bigint&quot; upgraded to 0.23</li> <li>&quot;bignum&quot; upgraded to 0.23</li> <li>&quot;bigrat&quot; upgraded to 0.23</li> <li>&quot;blib&quot; upgraded to 0.04</li> <li>&quot;Carp&quot; upgraded to version 1.10 <p>The argument backtrace code now shows &quot;undef&quot; as &quot;undef&quot;, instead of a string <i>&quot;undef&quot;</i>.</p> </li> <li>&quot;CGI&quot; upgraded to version 3.42</li> <li>&quot;charnames&quot; upgraded to 1.06</li> <li>&quot;constant&quot; upgraded to version 1.17</li> <li>&quot;CPAN&quot; upgraded to version 1.9301</li> <li>&quot;Cwd&quot; upgraded to version 3.29 with some platform specific improvements (including for VMS).</li> <li>&quot;Data::Dumper&quot; upgraded to version 2.121_17</li>
</ul> <ul> <li>Fixes hash iterator current position with the pure Perl version [RT #40668]</li> <li>Performance enhancements, which will be most evident on platforms where repeated calls to C's realloc() are slow, such as Win32.</li>
</ul> 
<ul> <li>&quot;DB_File&quot; upgraded to version 1.817</li> <li>&quot;DB_Filter&quot; upgraded to version 0.02</li> <li>&quot;Devel::DProf&quot; upgraded to version 20080331.00</li> <li>&quot;Devel::Peek&quot; upgraded to version 1.04</li> <li>&quot;Devel::PPPort&quot; upgraded to version 3.14</li> <li>&quot;diagnostics&quot; upgraded to version 1.16</li> <li>&quot;Digest&quot; upgraded to version 1.15</li> <li>&quot;Digest::MD5&quot; upgraded to version 2.37</li> <li>&quot;DirHandle&quot; upgraded to version 1.02</li>
</ul> <dl> 
<dt>•</dt> 
<dd>now localises $., $@, $!, $^E, and $? before closing the directory handle to suppress leaking any side effects of warnings about it already being closed.</dd>
</dl> 
<ul> <li>&quot;DynaLoader&quot; upgraded to version 1.09 <p>&quot;DynaLoader&quot; can now dynamically load a loadable object from a file with a non-default file extension.</p> </li> <li>&quot;Encode&quot; upgraded to version 2.26 <p>&quot;Encode::Alias&quot; includes a fix for encoding &quot;646&quot; on Solaris (better known as ASCII).</p> </li> <li>&quot;English&quot; upgraded to version 1.03</li> <li>&quot;Errno&quot; upgraded to version 1.10</li> <li>&quot;Exporter&quot; upgraded to version 5.63</li> <li>&quot;ExtUtils::Command&quot; upgraded to version 1.15</li> <li>&quot;ExtUtils::Constant&quot; upgraded to version 0.21</li> <li>&quot;ExtUtils::Embed&quot; upgraded to version 1.28</li> <li>&quot;ExtUtils::Install&quot; upgraded to version 1.50_01</li> <li>&quot;ExtUtils::Installed&quot; upgraded to version 1.43</li> <li>&quot;ExtUtils::MakeMaker&quot; upgraded to version 6.48</li>
</ul> <dl> 
<dt>•</dt> 
<dd>support for &quot;INSTALLSITESCRIPT&quot; and &quot;INSTALLVENDORSCRIPT&quot; configuration.</dd>
</dl> 
<ul> <li>&quot;ExtUtils::Manifest&quot; upgraded to version 1.55</li> <li>&quot;ExtUtils::ParseXS&quot; upgraded to version 2.19</li> <li>&quot;Fatal&quot; upgraded to version 1.06</li>
</ul> <dl> 
<dt>•</dt> 
<dd>allows built-ins in &quot;CORE::GLOBAL&quot; to be made fatal.</dd>
</dl> 
<ul> <li>&quot;Fcntl&quot; upgraded to version 1.06</li> <li>&quot;fields&quot; upgraded to version 2.12</li> <li>&quot;File::Basename&quot; upgraded to version 2.77</li> <li>&quot;FileCache&quot; upgraded to version 1.07</li> <li>&quot;File::Compare&quot; upgraded to 1.1005</li> <li>&quot;File::Copy&quot; upgraded to 2.13</li>
</ul> <dl> 
<dt>•</dt> 
<dd>now uses 3-arg open.</dd>
</dl> 
<ul> <li>&quot;File::DosGlob&quot; upgraded to 1.01</li> <li>&quot;File::Find&quot; upgraded to version 1.13</li> <li>&quot;File::Glob&quot; upgraded to version 1.06</li>
</ul> <dl> 
<dt>•</dt> 
<dd>fixes spurious results with brackets inside braces.</dd>
</dl> 
<ul> <li>&quot;File::Path&quot; upgraded to version 2.07_02</li> <li>&quot;File::Spec&quot; upgraded to version 3.29</li>
</ul> <ul> <li>improved handling of bad arguments.</li> <li>some platform specific improvements (including for VMS and Cygwin), with an optimisation on &quot;abs2rel&quot; when handling both relative arguments.</li>
</ul> 
<ul> <li>&quot;File::stat&quot; upgraded to version 1.01</li> <li>&quot;File::Temp&quot; upgraded to version 0.20</li> <li>&quot;filetest&quot; upgraded to version 1.02</li> <li>&quot;Filter::Util::Call&quot; upgraded to version 1.07</li> <li>&quot;Filter::Simple&quot; upgraded to version 0.83</li> <li>&quot;FindBin&quot; upgraded to version 1.49</li> <li>&quot;GDBM_File&quot; upgraded to version 1.09</li> <li>&quot;Getopt::Long&quot; upgraded to version 2.37</li> <li>&quot;Getopt::Std&quot; upgraded to version 1.06</li> <li>&quot;Hash::Util&quot; upgraded to version 0.06</li> <li>&quot;if&quot; upgraded to version 0.05</li> <li>&quot;IO&quot; upgraded to version 1.23 <p>Reduced number of calls to &quot;getpeername&quot; in &quot;IO::Socket&quot;</p> </li> <li>&quot;IPC::Open&quot; upgraded to version 1.03</li> <li>&quot;IPC::Open3&quot; upgraded to version 1.03</li> <li>&quot;IPC::SysV&quot; upgraded to version 2.00</li> <li>&quot;lib&quot; upgraded to version 0.61</li>
</ul> <dl> 
<dt>•</dt> 
<dd>avoid warning about loading <i>.par</i> files.</dd>
</dl> 
<ul> <li>&quot;libnet&quot; upgraded to version 1.22</li> <li>&quot;List::Util&quot; upgraded to 1.19</li> <li>&quot;Locale::Maketext&quot; upgraded to 1.13</li> <li>&quot;Math::BigFloat&quot; upgraded to version 1.60</li> <li>&quot;Math::BigInt&quot; upgraded to version 1.89</li> <li>&quot;Math::BigRat&quot; upgraded to version 0.22</li>
</ul> <dl> 
<dt>•</dt> 
<dd>implements new &quot;as_float&quot; method.</dd>
</dl> 
<ul> <li>&quot;Math::Complex&quot; upgraded to version 1.54.</li> <li>&quot;Math::Trig&quot; upgraded to version 1.18.</li> <li>&quot;NDBM_File&quot; upgraded to version 1.07</li>
</ul> <dl> 
<dt>•</dt> 
<dd>improve <i>g++</i> handling for systems using GDBM compatibility headers.</dd>
</dl> 
<ul> <li>&quot;Net::Ping&quot; upgraded to version 2.35</li> <li>&quot;NEXT&quot; upgraded to version 0.61</li>
</ul> <dl> 
<dt>•</dt> 
<dd>fix several bugs with &quot;NEXT&quot; when working with &quot;AUTOLOAD&quot;, &quot;eval&quot; block, and within overloaded stringification.</dd>
</dl> 
<ul> <li>&quot;ODBM_File&quot; upgraded to 1.07</li> <li>&quot;open&quot; upgraded to 1.06</li> <li>&quot;ops&quot; upgraded to 1.02</li> <li>&quot;PerlIO::encoding&quot; upgraded to version 0.11</li> <li>&quot;PerlIO::scalar&quot; upgraded to version 0.06</li>
</ul> <dl> 
<dt>•</dt> 
<dd>[RT #40267] &quot;PerlIO::scalar&quot; doesn't respect readonly-ness.</dd>
</dl> 
<ul> <li>&quot;PerlIO::via&quot; upgraded to version 0.05</li> <li>&quot;Pod::Html&quot; upgraded to version 1.09</li> <li>&quot;Pod::Parser&quot; upgraded to version 1.35</li> <li>&quot;Pod::Usage&quot; upgraded to version 1.35</li> <li>&quot;POSIX&quot; upgraded to version 1.15</li>
</ul> <ul> <li>&quot;POSIX&quot; constants that duplicate those in &quot;Fcntl&quot; are now imported from &quot;Fcntl&quot; and re-exported, rather than being duplicated by &quot;POSIX&quot;</li> <li>&quot;POSIX::remove&quot; can remove empty directories.</li> <li>&quot;POSIX::setlocale&quot; safer to call multiple times.</li> <li>&quot;POSIX::SigRt&quot; added, which provides access to POSIX realtime signal functionality on systems that support it.</li>
</ul> 
<ul> <li>&quot;re&quot; upgraded to version 0.06_01</li> <li>&quot;Safe&quot; upgraded to version 2.16</li> <li>&quot;Scalar::Util&quot; upgraded to 1.19</li> <li>&quot;SDBM_File&quot; upgraded to version 1.06</li> <li>&quot;SelfLoader&quot; upgraded to version 1.17</li> <li>&quot;Shell&quot; upgraded to version 0.72</li> <li>&quot;sigtrap&quot; upgraded to version 1.04</li> <li>&quot;Socket&quot; upgraded to version 1.81</li>
</ul> <dl> 
<dt>•</dt> 
<dd>this fixes an optimistic use of &quot;gethostbyname&quot;</dd>
</dl> 
<ul> <li>&quot;Storable&quot; upgraded to 2.19</li> <li>&quot;Switch&quot; upgraded to version 2.13</li> <li>&quot;Sys::Syslog&quot; upgraded to version 0.27</li> <li>&quot;Term::ANSIColor&quot; upgraded to version 1.12</li> <li>&quot;Term::Cap&quot; upgraded to version 1.12</li> <li>&quot;Term::ReadLine&quot; upgraded to version 1.03</li> <li>&quot;Test::Builder&quot; upgraded to version 0.80</li> <li>&quot;Test::Harness&quot; upgraded version to 2.64</li>
</ul> <dl> 
<dt>•</dt> 
<dd>this makes it able to handle newlines.</dd>
</dl> 
<ul> <li>&quot;Test::More&quot; upgraded to version 0.80</li> <li>&quot;Test::Simple&quot; upgraded to version 0.80</li> <li>&quot;Text::Balanced&quot; upgraded to version 1.98</li> <li>&quot;Text::ParseWords&quot; upgraded to version 3.27</li> <li>&quot;Text::Soundex&quot; upgraded to version 3.03</li> <li>&quot;Text::Tabs&quot; upgraded to version 2007.1117</li> <li>&quot;Text::Wrap&quot; upgraded to version 2006.1117</li> <li>&quot;Thread&quot; upgraded to version 2.01</li> <li>&quot;Thread::Semaphore&quot; upgraded to version 2.09</li> <li>&quot;Thread::Queue&quot; upgraded to version 2.11</li>
</ul> <ul> <li>added capability to add complex structures (e.g., hash of hashes) to queues.</li> <li>added capability to dequeue multiple items at once.</li> <li>added new methods to inspect and manipulate queues: &quot;peek&quot;, &quot;insert&quot; and &quot;extract&quot;</li>
</ul> 
<ul> <li>&quot;Tie::Handle&quot; upgraded to version 4.2</li> <li>&quot;Tie::Hash&quot; upgraded to version 1.03</li> <li>&quot;Tie::Memoize&quot; upgraded to version 1.1</li>
</ul> <dl> 
<dt>•</dt> 
<dd>&quot;Tie::Memoize::EXISTS&quot; now correctly caches its results.</dd>
</dl> 
<ul> <li>&quot;Tie::RefHash&quot; upgraded to version 1.38</li> <li>&quot;Tie::Scalar&quot; upgraded to version 1.01</li> <li>&quot;Tie::StdHandle&quot; upgraded to version 4.2</li> <li>&quot;Time::gmtime&quot; upgraded to version 1.03</li> <li>&quot;Time::Local&quot; upgraded to version 1.1901</li> <li>&quot;Time::HiRes&quot; upgraded to version 1.9715 with various build improvements (including VMS) and minor platform-specific bug fixes (including for HP-UX 11 ia64).</li> <li>&quot;threads&quot; upgraded to 1.71</li>
</ul> <ul> <li>new thread state information methods: &quot;is_running&quot;, &quot;is_detached&quot; and &quot;is_joinable&quot;. &quot;list&quot; method enhanced to return running or joinable threads.</li> <li>new thread signal method: &quot;kill&quot;</li> <li>added capability to specify thread stack size.</li> <li>added capability to control thread exiting behavior. Added a new &quot;exit&quot; method.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;threads::shared&quot; upgraded to version 1.27</dd>
</dl> <ul> <li>smaller and faster implementation that eliminates one internal structure and the consequent level of indirection.</li> <li>user locks are now stored in a safer manner.</li> <li>new function &quot;shared_clone&quot; creates a copy of an object leaving shared elements as-is and deep-cloning non-shared elements.</li> <li>added new &quot;is_shared&quot; method.</li>
</ul> 
<ul> <li>&quot;Unicode::Normalize&quot; upgraded to version 1.02</li> <li>&quot;Unicode::UCD&quot; upgraded to version 0.25</li> <li>&quot;warnings&quot; upgraded to version 1.05_01</li> <li>&quot;Win32&quot; upgraded to version 0.38</li>
</ul> <dl> 
<dt>•</dt> 
<dd>added new function &quot;GetCurrentProcessId&quot; which returns the regular Windows process identifier of the current process, even when called from within a fork.</dd>
</dl> 
<ul> <li>&quot;XSLoader&quot; upgraded to version 0.10</li> <li>&quot;XS::APItest&quot; and &quot;XS::Typemap&quot; are for internal use only and hence no longer installed. Many more tests have been added to &quot;XS::APItest&quot;.</li>
</ul> <h2>Utility Changes</h2> <h3>debugger upgraded to version 1.31</h3>
<ul> <li>Andreas König contributed two functions to save and load the debugger history.</li> <li>&quot;NEXT::AUTOLOAD&quot; no longer emits warnings under the debugger.</li> <li>The debugger should now correctly find tty the device on OS X 10.5 and VMS when the program &quot;fork&quot;s.</li> <li>LVALUE subs now work inside the debugger.</li>
</ul> <h3><i>perlthanks</i></h3>
<p>Perl 5.8.9 adds a new utility <i>perlthanks</i>, which is a variant of <i>perlbug</i>, but for sending non-bug-reports to the authors and maintainers of Perl. Getting nothing but bug reports can become a bit demoralising - we'll see if this changes things.</p> <h3><i>perlbug</i></h3>
<p><i>perlbug</i> now checks if you're reporting about a non-core module and suggests you report it to the CPAN author instead.</p> <h3><i>h2xs</i></h3>
<ul> <li>won't define an empty string as a constant [RT #25366]</li> <li>has examples for &quot;h2xs -X&quot;</li>
</ul> <h3><i>h2ph</i></h3>
<ul> <li>now attempts to deal sensibly with the difference in path implications between &quot;&quot; and &quot;&lt;&gt;&quot; quoting in &quot;#include&quot; statements.</li> <li>now generates correct code for &quot;#if defined A || defined B&quot; [RT #39130]</li>
</ul> <h2>New Documentation</h2>
<p>As usual, the documentation received its share of corrections, clarifications and other nitfixes. More &quot;&quot; tags were added for indexing.</p>
<p>perlunitut is a tutorial written by Juerd Waalboer on Unicode-related terminology and how to correctly handle Unicode in Perl scripts.</p>
<p>perlunicode is updated in section user defined properties.</p>
<p>perluniintro has been updated in the example of detecting data that is not valid in particular encoding.</p>
<p>perlcommunity provides an overview of the Perl Community along with further resources.</p>
<p>CORE documents the pseudo-namespace for Perl's core routines.</p> <h2>Changes to Existing Documentation</h2>
<p>perlglossary adds <i>deprecated modules and features</i> and <i>to be dropped modules</i>.</p>
<p>perlhack has been updated and added resources on smoke testing.</p>
<p>The Perl FAQs (<i>perlfaq1</i>..<i>perlfaq9</i>) have been updated.</p>
<p>perlcheat is updated with better details on &quot;\w&quot;, &quot;\d&quot;, and &quot;\s&quot;.</p>
<p>perldebug is updated with information on how to call the debugger.</p>
<p>perldiag documentation updated with <i>subroutine with an ampersand</i> on the argument to &quot;exists&quot; and &quot;delete&quot; and also several terminology updates on warnings.</p>
<p>perlfork documents the limitation of &quot;exec&quot; inside pseudo-processes.</p>
<p>perlfunc:</p>
<ul> <li>Documentation is fixed in section &quot;caller&quot; and &quot;pop&quot;.</li> <li>Function &quot;alarm&quot; now mentions &quot;Time::HiRes::ualarm&quot; in preference to &quot;select&quot;.</li> <li>Regarding precedence in &quot;-X&quot;, filetest operators are the same as unary operators, but not regarding parsing and parentheses (spotted by Eirik Berg Hanssen).</li> <li>&quot;reverse&quot; function documentation received scalar context examples.</li>
</ul>
<p>perllocale documentation is adjusted for number localization and &quot;POSIX::setlocale&quot; to fix Debian bug #379463.</p>
<p>perlmodlib is updated with &quot;CPAN::API::HOWTO&quot; and &quot;Sys::Syslog::win32::Win32&quot;</p>
<p>perlre documentation updated to reflect the differences between &quot;[[:xxxxx:]]&quot; and &quot;\p{IsXxxxx}&quot; matches. Also added section on &quot;/g&quot; and &quot;/c&quot; modifiers.</p>
<p>perlreguts describe the internals of the regular expressions engine. It has been contributed by Yves Orton.</p>
<p>perlrebackslash describes all perl regular expression backslash and escape sequences.</p>
<p>perlrecharclass describes the syntax and use of character classes in Perl Regular Expressions.</p>
<p>perlrun is updated to clarify on the hash seed <i>PERL_HASH_SEED</i>. Also more information in options &quot;-x&quot; and &quot;-u&quot;.</p>
<p>perlsub example is updated to use a lexical variable for &quot;opendir&quot; syntax.</p>
<p>perlvar fixes confusion about real GID $( and effective GID $).</p>
<p>Perl thread tutorial example is fixed in section &quot;Queues: Passing Data Around&quot; in perlthrtut and perlthrtut.</p>
<p>perlhack documentation extensively improved by Jarkko Hietaniemi and others.</p>
<p>perltoot provides information on modifying @UNIVERSAL::ISA.</p>
<p>perlport documentation extended to include different &quot;kill(-9, ...)&quot; semantics on Windows. It also clearly states &quot;dump&quot; is not supported on Win32 and cygwin.</p>
<p><i>INSTALL</i> has been updated and modernised.</p> <h2>Performance Enhancements</h2>
<ul> <li>The default since perl 5.000 has been for perl to create an empty scalar with every new typeglob. The increased use of lexical variables means that most are now unused. Thanks to Nicholas Clark's efforts, Perl can now be compiled with &quot;-DPERL_DONT_CREATE_GVSV&quot; to avoid creating these empty scalars. This will significantly decrease the number of scalars allocated for all configurations, and the number of scalars that need to be copied for ithread creation. Whilst this option is binary compatible with existing perl installations, it does change a long-standing assumption about the internals, hence it is not enabled by default, as some third party code may rely on the old behaviour. <p>We would recommend testing with this configuration on new deployments of perl, particularly for multi-threaded servers, to see whether all third party code is compatible with it, as this configuration may give useful performance improvements. For existing installations we would not recommend changing to this configuration unless thorough testing is performed before deployment.</p> </li> <li>&quot;diagnostics&quot; no longer uses $&amp;, which results in large speedups for regexp matching in all code using it.</li> <li>Regular expressions classes of a single character are now treated the same as if the character had been used as a literal, meaning that code that uses char-classes as an escaping mechanism will see a speedup. (Yves Orton)</li> <li>Creating anonymous array and hash references (i.e. &quot;[]&quot; and &quot;{}&quot;) now incurs no more overhead than creating an anonymous list or hash. Nicholas Clark provided changes with a saving of two ops and one stack push, which was measured as a slightly better than 5% improvement for these operations.</li> <li>Many calls to strlen() have been eliminated, either because the length was already known, or by adopting or enhancing APIs that pass lengths. This has been aided by the adoption of a my_sprintf() wrapper, which returns the correct C89 value - the length of the formatted string. Previously we could not rely on the return value of sprintf(), because on some ancient but extant platforms it still returns &quot;char *&quot;.</li> <li>&quot;index&quot; is now faster if the search string is stored in UTF-8 but only contains characters in the Latin-1 range.</li> <li>The Unicode swatch cache inside the regexp engine is now used. (the lookup had a key mismatch, present since the initial implementation). [RT #42839]</li>
</ul> <h2>Installation and Configuration Improvements</h2> <h3>Relocatable installations</h3>
<p>There is now <i>Configure</i> support for creating a relocatable perl tree. If you <i>Configure</i> with &quot;-Duserelocatableinc&quot;, then the paths in @INC (and everything else in %Config) can be optionally located via the path of the <i>perl</i> executable.</p>
<p>At start time, if any paths in @INC or &quot;Config&quot; that <i>Configure</i> marked as relocatable (by starting them with &quot;.../&quot;), then they are prefixed the directory of $^X. This allows the relocation can be configured on a per-directory basis, although the default with &quot;-Duserelocatableinc&quot; is that everything is relocated. The initial install is done to the original configured prefix.</p> <h3>Configuration improvements</h3>
<p><i>Configure</i> is now better at removing temporary files. Tom Callaway (from RedHat) also contributed patches that complete the set of flags passed to the compiler and the linker, in particular that &quot;-fPIC&quot; is now enabled on Linux. It will also croak when your <i>/dev/null</i> isn't a device.</p>
<p>A new configuration variable &quot;d_pseudofork&quot; has been to <i>Configure</i>, and is available as $Config{d_pseudofork} in the &quot;Config&quot; module. This distinguishes real &quot;fork&quot; support from the pseudofork emulation used on Windows platforms.</p>
<p><i>Config.pod</i> and <i>config.sh</i> are now placed correctly for cross-compilation.</p>
<p>$Config{useshrplib} is now 'true' rather than 'yes' when using a shared perl library.</p> <h3>Compilation improvements</h3>
<p>Parallel makes should work properly now, although there may still be problems if &quot;make test&quot; is instructed to run in parallel.</p>
<p>Many compilation warnings have been cleaned up. A very stubborn compiler warning in S_emulate_eaccess() was killed after six attempts. <i>g++</i> support has been tuned, especially for FreeBSD.</p>
<p><i>mkppport</i> has been integrated, and all <i>ppport.h</i> files in the core will now be autogenerated at build time (and removed during cleanup).</p> <h3>Installation improvements</h3>
<p><i>installman</i> now works with &quot;-Duserelocatableinc&quot; and &quot;DESTDIR&quot;.</p>
<p><i>installperl</i> no longer installs:</p>
<ul> <li>static library files of statically linked extensions when a shared perl library is being used. (They are not needed. See &quot;Windows&quot; below).</li> <li><i>SIGNATURE</i> and <i>PAUSE*.pub</i> (CPAN files)</li> <li><i>NOTES</i> and <i>PATCHING</i> (ExtUtils files)</li> <li><i>perlld</i> and <i>ld2</i> (Cygwin files)</li>
</ul> <h3>Platform Specific Changes</h3>
<p>There are improved hints for AIX, Cygwin, DEC/OSF, FreeBSD, HP/UX, Irix 6 Linux, MachTen, NetBSD, OS/390, QNX, SCO, Solaris, SunOS, System V Release 5.x (UnixWare 7, OpenUNIX 8), Ultrix, UMIPS, uts and VOS.</p>
<p><i>FreeBSD</i></p>
<dl> 
<dt>•</dt> 
<dd>Drop &quot;-std=c89&quot; and &quot;-ansi&quot; if using &quot;long long&quot; as the main integral type, else in FreeBSD 6.2 (and perhaps other releases), system headers do not declare some functions required by perl.</dd>
</dl>
<p><i>Solaris</i></p>
<dl> 
<dt>•</dt> 
<dd>Starting with Solaris 10, we do not want versioned shared libraries, because those often indicate a private use only library. These problems could often be triggered when SUNWbdb (Berkeley DB) was installed. Hence if Solaris 10 is detected set &quot;ignore_versioned_solibs=y&quot;.</dd>
</dl>
<p><i>VMS</i></p>
<ul> <li>Allow IEEE math to be deselected on OpenVMS I64 (but it remains the default).</li> <li>Record IEEE usage in &quot;config.h&quot;</li> <li>Help older VMS compilers by using &quot;ccflags&quot; when building &quot;munchconfig.exe&quot;.</li> <li>Don't try to build old &quot;Thread&quot; extension on VMS when &quot;-Duseithreads&quot; has been chosen.</li> <li>Passing a raw string of &quot;NaN&quot; to <i>nawk</i> causes a core dump - so the string has been changed to &quot;*NaN*&quot;</li> <li><i>t/op/stat.t</i> tests will now test hard links on VMS if they are supported.</li>
</ul>
<p><i>Windows</i></p>
<ul> <li>When using a shared perl library <i>installperl</i> no longer installs static library files, import library files and export library files (of statically linked extensions) and empty bootstrap files (of dynamically linked extensions). This fixes a problem building PAR-Packer on Win32 with a debug build of perl.</li> <li>Various improvements to the win32 build process, including support for Visual C++ 2005 Express Edition (aka Visual C++ 8.x).</li> <li><i>perl.exe</i> will now have an icon if built with MinGW or Borland.</li> <li>Improvements to the perl-static.exe build process.</li> <li>Add Win32 makefile option to link all extensions statically.</li> <li>The <i>WinCE</i> directory has been merged into the <i>Win32</i> directory.</li> <li>&quot;setlocale&quot; tests have been re-enabled for Windows XP onwards.</li>
</ul> <h2>Selected Bug Fixes</h2> <h3>Unicode</h3>
<p>Many many bugs related to the internal Unicode implementation (UTF-8) have been fixed. In particular, long standing bugs related to returning Unicode via &quot;tie&quot;, overloading or $@ are now gone, some of which were never reported.</p>
<p>&quot;unpack&quot; will internally convert the string back from UTF-8 on numeric types. This is a compromise between the full consistency now in 5.10, and the current behaviour, which is often used as a &quot;feature&quot; on string types.</p>
<p>Using &quot;:crlf&quot; and &quot;UTF-16&quot; IO layers together will now work.</p>
<p>Fixed problems with &quot;split&quot;, Unicode &quot;/\s+/&quot; and &quot;/ \0/&quot;.</p>
<p>Fixed bug RT #40641 - encoding of Unicode characters in regular expressions.</p>
<p>Fixed a bug where using certain patterns in a regexp led to a panic. [RT #45337]</p>
<p>Perl no longer segfaults (due to infinite internal recursion) if the locale's character is not UTF-8 [RT #41442]:</p>

<pre>    use open ':locale';
    print STDERR &quot;\x{201e}&quot;; # &amp;bdquo;
</pre> <h3>PerlIO</h3>
<p>Inconsistencies have been fixed in the reference counting PerlIO uses to keep track of Unix file descriptors, and the API used by XS code to manage getting and releasing &quot;FILE *&quot;s</p> <h3>Magic</h3>
<p>Several bugs have been fixed in Magic, the internal system used to implement features such as &quot;tie&quot;, tainting and threads sharing.</p>
<p>&quot;undef @array&quot; on a tied array now correctly calls the &quot;CLEAR&quot; method.</p>
<p>Some of the bitwise ops were not checking whether their arguments were magical before using them. [RT #24816]</p>
<p>Magic is no longer invoked twice by the expression &quot;\&amp;$x&quot;</p>
<p>A bug with assigning large numbers and tainting has been resolved. [RT #40708]</p>
<p>A new entry has been added to the MAGIC vtable - &quot;svt_local&quot;. This is used when copying magic to the new value during &quot;local&quot;, allowing certain problems with localising shared variables to be resolved.</p>
<p>For the implementation details, see &quot;Magic Virtual Tables&quot; in perlguts.</p> <h3>Reblessing overloaded objects now works</h3>
<p>Internally, perl object-ness is on the referent, not the reference, even though methods can only be called via a reference. However, the original implementation of overloading stored flags related to overloading on the reference, relying on the flags being copied when the reference was copied, or set at the creation of a new reference. This manifests in a bug - if you rebless an object from a class that has overloading, into one that does not, then any other existing references think that they (still) point to an overloaded object, choose these C code paths, and then throw errors. Analogously, blessing into an overloaded class when other references exist will result in them not using overloading.</p>
<p>The implementation has been fixed for 5.10, but this fix changes the semantics of flag bits, so is not binary compatible, so can't be applied to 5.8.9. However, 5.8.9 has a work-around that implements the same bug fix. If the referent has multiple references, then all the other references are located and corrected. A full search is avoided whenever possible by scanning lexicals outwards from the current subroutine, and the argument stack.</p>
<p>A certain well known Linux vendor applied incomplete versions of this bug fix to their <i>/usr/bin/perl</i> and then prematurely closed bug reports about performance issues without consulting back upstream. This not being enough, they then proceeded to ignore the necessary fixes to these unreleased changes for 11 months, until massive pressure was applied by their long-suffering paying customers, catalysed by the failings being featured on a prominent blog and Slashdot.</p> <h3>&quot;strict&quot; now propagates correctly into string evals</h3>
<p>Under 5.8.8 and earlier:</p>

<pre>    $ perl5.8.8 -e 'use strict; eval &quot;use foo bar&quot; or die $@'
    Can't locate foo.pm in @INC (@INC contains: ... .) at (eval 1) line 2.
    BEGIN failed--compilation aborted at (eval 1) line 2.
</pre>
<p>Under 5.8.9 and later:</p>

<pre>    $ perl5.8.9 -e 'use strict; eval &quot;use foo bar&quot; or die $@'
    Bareword &quot;bar&quot; not allowed while &quot;strict subs&quot; in use at (eval 1) line 1.
</pre>
<p>This may cause problems with programs that parse the error message and rely on the buggy behaviour.</p> <h3>Other fixes</h3>
<ul> <li>The tokenizer no longer treats &quot;=cute&quot; (and other words beginning with &quot;=cut&quot;) as a synonym for &quot;=cut&quot;.</li> <li>Calling &quot;CORE::require&quot; <p>&quot;CORE::require&quot; and &quot;CORE::do&quot; were always parsed as &quot;require&quot; and &quot;do&quot; when they were overridden. This is now fixed.</p> </li> <li>Stopped memory leak on long <i>/etc/groups</i> entries.</li> <li>&quot;while (my $x ...) { ...; redo }&quot; shouldn't &quot;undef $x&quot;. <p>In the presence of &quot;my&quot; in the conditional of a while(), until(), or for(;;) loop, we now add an extra scope to the body so that &quot;redo&quot; doesn't &quot;undef&quot; the lexical.</p> </li> <li>The &quot;encoding&quot; pragma now correctly ignores anything following an &quot;@&quot; character in the &quot;LC_ALL&quot; and &quot;LANG&quot; environment variables. [RT # 49646]</li> <li>A segfault observed with some <i>gcc</i> 3.3 optimisations is resolved.</li> <li>A possible segfault when &quot;unpack&quot; used in scalar context with &quot;()&quot; groups is resolved. [RT #50256]</li> <li>Resolved issue where $! could be changed by a signal handler interrupting a &quot;system&quot; call.</li> <li>Fixed bug RT #37886, symbolic dereferencing was allowed in the argument of &quot;defined&quot; even under the influence of &quot;use strict 'refs'&quot;.</li> <li>Fixed bug RT #43207, where &quot;lc&quot;/&quot;uc&quot; inside &quot;sort&quot; affected the return value.</li> <li>Fixed bug RT #45607, where &quot;*{&quot;BONK&quot;} = \&amp;{&quot;BONK&quot;}&quot; didn't work correctly.</li> <li>Fixed bug RT #35878, croaking from a XSUB called via &quot;goto &amp;xsub&quot; corrupts perl internals.</li> <li>Fixed bug RT #32539, <i>DynaLoader.o</i> is moved into <i>libperl.so</i> to avoid the need to statically link DynaLoader into the stub perl executable. With this <i>libperl.so</i> provides everything needed to get a functional embedded perl interpreter to run.</li> <li>Fix bug RT #36267 so that assigning to a tied hash doesn't change the underlying hash.</li> <li>Fix bug RT #6006, regexp replaces using large replacement variables fail some of the time, <i>i.e.</i> when substitution contains something like &quot;${10}&quot; (note the bracket) instead of just $10.</li> <li>Fix bug RT #45053, Perl_newCONSTSUB() is now thread safe.</li>
</ul> <h3>Platform Specific Fixes</h3>
<p><i>Darwin / MacOS X</i></p>
<ul> <li>Various improvements to 64 bit builds.</li> <li>Mutex protection added in PerlIOStdio_close() to avoid race conditions. Hopefully this fixes failures in the threads tests <i>free.t</i> and <i>blocks.t</i>.</li> <li>Added forked terminal support to the debugger, with the ability to update the window title.</li>
</ul>
<p><i>OS/2</i></p>
<ul> <li>A build problem with specifying &quot;USE_MULTI&quot; and &quot;USE_ITHREADS&quot; but without &quot;USE_IMP_SYS&quot; has been fixed.</li> <li>&quot;OS2::REXX&quot; upgraded to version 1.04</li>
</ul>
<p><i>Tru64</i></p>
<dl> 
<dt>•</dt> 
<dd>Aligned floating point build policies for <i>cc</i> and <i>gcc</i>.</dd>
</dl>
<p><i>RedHat Linux</i></p>
<dl> 
<dt>•</dt> 
<dd>Revisited a patch from 5.6.1 for RH7.2 for Intel's <i>icc</i> [RT #7916], added an additional check for $Config{gccversion}.</dd>
</dl>
<p><i>Solaris/i386</i></p>
<dl> 
<dt>•</dt> 
<dd>Use &quot;-DPTR_IS_LONG&quot; when using 64 bit integers</dd>
</dl>
<p><i>VMS</i></p>
<ul> <li>Fixed &quot;PerlIO::Scalar&quot; in-memory file record-style reads.</li> <li>pipe shutdown at process exit should now be more robust.</li> <li>Bugs in VMS exit handling tickled by &quot;Test::Harness&quot; 2.64 have been fixed.</li> <li>Fix fcntl() locking capability test in <i>configure.com</i>.</li> <li>Replaced &quot;shrplib='define'&quot; with &quot;useshrplib='true'&quot; on VMS.</li>
</ul>
<p><i>Windows</i></p>
<ul> <li>&quot;File::Find&quot; used to fail when the target directory is a bare drive letter and &quot;no_chdir&quot; is 1 (the default is 0). [RT #41555]</li> <li>A build problem with specifying &quot;USE_MULTI&quot; and &quot;USE_ITHREADS&quot; but without &quot;USE_IMP_SYS&quot; has been fixed.</li> <li>The process id is no longer truncated to 16 bits on some Windows platforms ( http://bugs.activestate.com/show_bug.cgi?id=72443 )</li> <li>Fixed bug RT #54828 in <i>perlio.c</i> where calling &quot;binmode&quot; on Win32 and Cygwin may cause a segmentation fault.</li>
</ul> <h3>Smaller fixes</h3>
<ul> <li>It is now possible to overload &quot;eq&quot; when using &quot;nomethod&quot;.</li> <li>Various problems using &quot;overload&quot; with 64 bit integers corrected.</li> <li>The reference count of &quot;PerlIO&quot; file descriptors is now correctly handled.</li> <li>On VMS, escaped dots will be preserved when converted to Unix syntax.</li> <li>&quot;keys %+&quot; no longer throws an 'ambiguous' warning.</li> <li>Using &quot;#!perl -d&quot; could trigger an assertion, which has been fixed.</li> <li>Don't stringify tied code references in @INC when calling &quot;require&quot;.</li> <li>Code references in @INC report the correct file name when &quot;__FILE__&quot; is used.</li> <li>Width and precision in sprintf didn't handle characters above 255 correctly. [RT #40473]</li> <li>List slices with indices out of range now work more consistently. [RT #39882]</li> <li>A change introduced with perl 5.8.1 broke the parsing of arguments of the form &quot;-foo=bar&quot; with the &quot;-s&quot; on the &lt;#!&gt; line. This has been fixed. See http://bugs.activestate.com/show_bug.cgi?id=43483</li> <li>&quot;tr///&quot; is now threadsafe. Previously it was storing a swash inside its OP, rather than in a pad.</li> <li><i>pod2html</i> labels anchors more consistently and handles nested definition lists better.</li> <li>&quot;threads&quot; cleanup veto has been extended to include perl_free() and perl_destruct()</li> <li>On some systems, changes to $ENV{TZ} would not always be respected by the underlying calls to localtime_r(). Perl now forces the inspection of the environment on these systems.</li> <li>The special variable $^R is now more consistently set when executing regexps using the &quot;(?{...})&quot; construct. In particular, it will still be set even if backreferences or optional sub-patterns &quot;(?:...)?&quot; are used.</li>
</ul> <h2>New or Changed Diagnostics</h2> <h3>panic: sv_chop %s</h3>
<p>This new fatal error occurs when the C routine Perl_sv_chop() was passed a position that is not within the scalar's string buffer. This is caused by buggy XS code, and at this point recovery is not possible.</p> <h3>Maximal count of pending signals (%s) exceeded</h3>
<p>This new fatal error occurs when the perl process has to abort due to too many pending signals, which is bound to prevent perl from being able to handle further incoming signals safely.</p> <h3>panic: attempt to call %s in %s</h3>
<p>This new fatal error occurs when the ACL version file test operator is used where it is not available on the current platform. Earlier checks mean that it should never be possible to get this.</p> <h3>FETCHSIZE returned a negative value</h3>
<p>New error indicating that a tied array has claimed to have a negative number of elements.</p> <h3>Can't upgrade %s (%d) to %d</h3>
<p>Previously the internal error from the SV upgrade code was the less informative <i>Can't upgrade that kind of scalar</i>. It now reports the current internal type, and the new type requested.</p> <h3>%s argument is not a HASH or ARRAY element or a subroutine</h3>
<p>This error, thrown if an invalid argument is provided to &quot;exists&quot; now correctly includes &quot;or a subroutine&quot;. [RT #38955]</p> <h3>Cannot make the non-overridable builtin %s fatal</h3>
<p>This error in &quot;Fatal&quot; previously did not show the name of the builtin in question (now represented by %s above).</p> <h3>Unrecognized character '%s' in column %d</h3>
<p>This error previously did not state the column.</p> <h3>Offset outside string</h3>
<p>This can now also be generated by a &quot;seek&quot; on a file handle using &quot;PerlIO::scalar&quot;.</p> <h3>Invalid escape in the specified encoding in regexp; marked by &lt;-- HERE in m/%s/</h3>
<p>New error, introduced as part of the fix to RT #40641 to handle encoding of Unicode characters in regular expression comments.</p> <h3>Your machine doesn't support dump/undump</h3>
<p>A more informative fatal error issued when calling &quot;dump&quot; on Win32 and Cygwin. (Given that the purpose of &quot;dump&quot; is to abort with a core dump, and core dumps can't be produced on these platforms, this is more useful than silently exiting.)</p> <h2>Changed Internals</h2>
<p>The perl sources can now be compiled with a C++ compiler instead of a C compiler. A necessary implementation details is that under C++, the macro &quot;XS&quot; used to define XSUBs now includes an &quot;extern &quot;C&quot;&quot; definition. A side effect of this is that <b>C++</b> code that used the construction</p>

<pre>    typedef XS(SwigPerlWrapper);
</pre>
<p>now needs to be written</p>

<pre>    typedef XSPROTO(SwigPerlWrapper);
</pre>
<p>using the new &quot;XSPROTO&quot; macro, in order to compile. C extensions are unaffected, although C extensions are encouraged to use &quot;XSPROTO&quot; too. This change was present in the 5.10.0 release of perl, so any actively maintained code that happened to use this construction should already have been adapted. Code that needs changing will fail with a compilation error.</p>
<p>&quot;set&quot; magic on localizing/assigning to a magic variable will now only trigger for <i>container magics</i>, i.e. it will for %ENV or %SIG but not for $#array.</p>
<p>The new API macro newSVpvs() can be used in place of constructions such as &quot;newSVpvn(&quot;ISA&quot;, 3)&quot;. It takes a single string constant, and at C compile time determines its length.</p>
<p>The new API function Perl_newSV_type() can be used as a more efficient replacement of the common idiom</p>

<pre>    sv = newSV(0);
    sv_upgrade(sv, type);
</pre>
<p>Similarly Perl_newSVpvn_flags() can be used to combine Perl_newSVpv() with Perl_sv_2mortal() or the equivalent Perl_sv_newmortal() with Perl_sv_setpvn()</p>
<p>Two new macros mPUSHs() and mXPUSHs() are added, to make it easier to push mortal SVs onto the stack. They were then used to fix several bugs where values on the stack had not been mortalised.</p>
<p>A Perl_signbit() function was added to test the sign of an &quot;NV&quot;. It maps to the system one when available.</p>
<p>Perl_av_reify(), Perl_lex_end(), Perl_mod(), Perl_op_clear(), Perl_pop_return(), Perl_qerror(), Perl_setdefout(), Perl_vivify_defelem() and Perl_yylex() are now visible to extensions. This was required to allow &quot;Data::Alias&quot; to work on Windows.</p>
<p>Perl_find_runcv() is now visible to perl core extensions. This was required to allow &quot;Sub::Current&quot; to work on Windows.</p>
<p>&quot;ptr_table*&quot; functions are now available in unthreaded perl. &quot;Storable&quot; takes advantage of this.</p>
<p>There have been many small cleanups made to the internals. In particular, Perl_sv_upgrade() has been simplified considerably, with a straight-through code path that uses memset() and memcpy() to initialise the new body, rather than assignment via multiple temporary variables. It has also benefited from simplification and de-duplication of the arena management code.</p>
<p>A lot of small improvements in the code base were made due to reports from the Coverity static code analyzer.</p>
<p>Corrected use and documentation of Perl_gv_stashpv(), Perl_gv_stashpvn(), Perl_gv_stashsv() functions (last parameter is a bitmask, not boolean).</p>
<p>&quot;PERL_SYS_INIT&quot;, &quot;PERL_SYS_INIT3&quot; and &quot;PERL_SYS_TERM&quot; macros have been changed into functions.</p>
<p>&quot;PERLSYS_TERM&quot; no longer requires a context. PerlIO_teardown() is now called without a context, and debugging output in this function has been disabled because that required that an interpreter was present, an invalid assumption at termination time.</p>
<p>All compile time options which affect binary compatibility have been grouped together into a global variable (&quot;PL_bincompat_options&quot;).</p>
<p>The values of &quot;PERL_REVISION&quot;, &quot;PERL_VERSION&quot; and &quot;PERL_SUBVERSION&quot; are now baked into global variables (and hence into any shared perl library). Additionally under &quot;MULTIPLICITY&quot;, the perl executable now records the size of the interpreter structure (total, and for this version). Coupled with &quot;PL_bincompat_options&quot; this will allow 5.8.10 (and later), when compiled with a shared perl library, to perform sanity checks in main() to verify that the shared library is indeed binary compatible.</p>
<p>Symbolic references can now have embedded NULs. The new public function Perl_get_cvn_flags() can be used in extensions if you have to handle them.</p> <h3>Macro cleanups</h3>
<p>The core code, and XS code in <i>ext</i> that is not dual-lived on CPAN, no longer uses the macros &quot;PL_na&quot;, NEWSV(), Null(), &quot;Nullav&quot;, &quot;Nullcv&quot;, &quot;Nullhv&quot;, &quot;Nullhv&quot; <i>etc</i>. Their use is discouraged in new code, particularly &quot;PL_na&quot;, which is a small performance hit.</p> <h2>New Tests</h2>
<p>Many modules updated from CPAN incorporate new tests. Some core specific tests have been added:</p>
<dl> 
<dt>ext/DynaLoader/t/DynaLoader.t</dt> 
<dd>Tests for the &quot;DynaLoader&quot; module.</dd> 
<dt>t/comp/fold.t</dt> 
<dd>Tests for compile-time constant folding.</dd> 
<dt>t/io/pvbm.t</dt> 
<dd>Tests incorporated from 5.10.0 which check that there is no unexpected interaction between the internal types &quot;PVBM&quot; and &quot;PVGV&quot;.</dd> 
<dt>t/lib/proxy_constant_subs.t</dt> 
<dd>Tests for the new form of constant subroutines.</dd> 
<dt>t/op/attrhand.t</dt> 
<dd>Tests for &quot;Attribute::Handlers&quot;.</dd> 
<dt>t/op/dbm.t</dt> 
<dd>Tests for &quot;dbmopen&quot;.</dd> 
<dt>t/op/inccode-tie.t</dt> 
<dd>Calls all tests in <i>t/op/inccode.t</i> after first tying @INC.</dd> 
<dt>t/op/incfilter.t</dt> 
<dd>Tests for source filters returned from code references in @INC.</dd> 
<dt>t/op/kill0.t</dt> 
<dd>Tests for RT #30970.</dd> 
<dt>t/op/qrstack.t</dt> 
<dd>Tests for RT #41484.</dd> 
<dt>t/op/qr.t</dt> 
<dd>Tests for the &quot;qr//&quot; construct.</dd> 
<dt>t/op/regexp_qr_embed.t</dt> 
<dd>Tests for the &quot;qr//&quot; construct within another regexp.</dd> 
<dt>t/op/regexp_qr.t</dt> 
<dd>Tests for the &quot;qr//&quot; construct.</dd> 
<dt>t/op/rxcode.t</dt> 
<dd>Tests for RT #32840.</dd> 
<dt>t/op/studytied.t</dt> 
<dd>Tests for &quot;study&quot; on tied scalars.</dd> 
<dt>t/op/substT.t</dt> 
<dd>Tests for &quot;subst&quot; run under &quot;-T&quot; mode.</dd> 
<dt>t/op/symbolcache.t</dt> 
<dd>Tests for &quot;undef&quot; and &quot;delete&quot; on stash entries that are bound to subroutines or methods.</dd> 
<dt>t/op/upgrade.t</dt> 
<dd>Tests for Perl_sv_upgrade().</dd> 
<dt>t/mro/package_aliases.t</dt> 
<dd>MRO tests for &quot;isa&quot; and package aliases.</dd> 
<dt>t/pod/twice.t</dt> 
<dd>Tests for calling &quot;Pod::Parser&quot; twice.</dd> 
<dt>t/run/cloexec.t</dt> 
<dd>Tests for inheriting file descriptors across &quot;exec&quot; (close-on-exec).</dd> 
<dt>t/uni/cache.t</dt> 
<dd>Tests for the UTF-8 caching code.</dd> 
<dt>t/uni/chr.t</dt> 
<dd>Test that strange encodings do not upset Perl_pp_chr().</dd> 
<dt>t/uni/greek.t</dt> 
<dd>Tests for RT #40641.</dd> 
<dt>t/uni/latin2.t</dt> 
<dd>Tests for RT #40641.</dd> 
<dt>t/uni/overload.t</dt> 
<dd>Tests for returning Unicode from overloaded values.</dd> 
<dt>t/uni/tie.t</dt> 
<dd>Tests for returning Unicode from tied variables.</dd>
</dl> <h2>Known Problems</h2>
<p>There are no known new bugs.</p>
<p>However, programs that rely on bugs that have been fixed will have problems. Also, many bug fixes present in 5.10.0 can't be back-ported to the 5.8.x branch, because they require changes that are binary incompatible, or because the code changes are too large and hence too risky to incorporate.</p>
<p>We have only limited volunteer labour, and the maintenance burden is getting increasingly complex. Hence this will be the last significant release of the 5.8.x series. Any future releases of 5.8.x will likely only be to deal with security issues, and platform build failures. Hence you should look to migrating to 5.10.x, if you have not started already. Alternatively, if business requirements constrain you to continue to use 5.8.x, you may wish to consider commercial support from firms such as ActiveState.</p> <h2>Platform Specific Notes</h2> <h3>Win32</h3>
<p>readdir(), cwd(), $^X and @INC now use the alternate (short) filename if the long name is outside the current codepage (Jan Dubois).</p>
<p><i>Updated Modules</i></p>
<ul> <li>&quot;Win32&quot; upgraded to version 0.38. Now has a documented 'WinVista' response from &quot;GetOSName&quot; and support for Vista's privilege elevation in &quot;IsAdminUser&quot;. Support for Unicode characters in path names. Improved cygwin and Win64 compatibility.</li> <li>&quot;Win32API&quot; updated to 0.1001_01</li> <li>killpg() support added to &quot;MSWin32&quot; (Jan Dubois).</li> <li>&quot;File::Spec::Win32&quot; upgraded to version 3.2701</li>
</ul> <h3>OS/2</h3>
<p><i>Updated Modules</i></p>
<ul> <li>&quot;OS2::Process&quot; upgraded to 1.03 <p>Ilya Zakharevich has added and documented several &quot;Window*&quot; and &quot;Clipbrd*&quot; functions.</p> </li> <li>&quot;OS2::REXX::DLL&quot;, &quot;OS2::REXX&quot; updated to version 1.03</li>
</ul> <h3>VMS</h3>
<p><i>Updated Modules</i></p>
<ul> <li>&quot;DCLsym&quot; upgraded to version 1.03</li> <li>&quot;Stdio&quot; upgraded to version 2.4</li> <li>&quot;VMS::XSSymSet&quot; upgraded to 1.1.</li>
</ul> <h2>Obituary</h2>
<p>Nick Ing-Simmons, long time Perl hacker, author of the &quot;Tk&quot; and &quot;Encode&quot; modules, <i>perlio.c</i> in the core, and 5.003_02 pumpking, died of a heart attack on 25th September 2006. He will be missed.</p> <h2>Acknowledgements</h2>
<p>Some of the work in this release was funded by a TPF grant.</p>
<p>Steve Hay worked behind the scenes working out the causes of the differences between core modules, their CPAN releases, and previous core releases, and the best way to rectify them. He doesn't want to do it again. I know this feeling, and I'm very glad he did it this time, instead of me.</p>
<p>Paul Fenwick assembled a team of 18 volunteers, who broke the back of writing this document. In particular, Bradley Dean, Eddy Tan, and Vincent Pit provided half the team's contribution.</p>
<p>Schwern verified the list of updated module versions, correcting quite a few errors that I (and everyone else) had missed, both wrongly stated module versions, and changed modules that had not been listed.</p>
<p>The crack Berlin-based QA team of Andreas König and Slaven Rezic tirelessly re-built snapshots, tested most everything CPAN against them, and then identified the changes responsible for any module regressions, ensuring that several show-stopper bugs were stomped before the first release candidate was cut.</p>
<p>The other core committers contributed most of the changes, and applied most of the patches sent in by the hundreds of contributors listed in <i>AUTHORS</i>.</p>
<p>And obviously, Larry Wall, without whom we wouldn't have Perl.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at http://bugs.perl.org. There may also be information at http://www.perl.org, the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analysed by the Perl porting team. You can browse and search the Perl 5 bugs at http://bugs.perl.org/</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
