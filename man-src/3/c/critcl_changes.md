---
title: "critcl_changes(3)"
name: "critcl_changes"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_changes/"
description: "critcl_changes – CriTcl Releases & Changes"
---

<p>critcl_changes – CriTcl Releases &amp; Changes</p> <h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>Adding C code to <i>Tcl</i> [http://core.tcl-lang.org/tcl]/<i>Tk</i> [http://core.tcl-lang.org/tk] has never been easier.</p>
<p>Improve performance by rewriting the performance bottlenecks in C.</p>
<p>Import the functionality of shared libraries into Tcl scripts. See the changes done in each release of <i>CriTcl</i>, from the latest at the top to the beginning of the project.</p>
<p>The latest changes are found at the top.</p> <h2>CHANGES FOR VERSION 3.3.1</h2>
<dl> 
<dt>[1]</dt> 
<dd>Oops. Added refresh of tcl 8.6, 8.7 headers which was left behind behind.</dd> 
<dt>[2]</dt> 
<dd>Oops. Fixed mismatch of package directories computed by install vs uninstall.</dd>
</dl> <h2>CHANGES FOR VERSION 3.3</h2>
<dl> 
<dt>[1]</dt> 
<dd>As announced with 3.2:</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>Removed support for Tcl 8.4 and 8.5.</dd> 
<dt>[2]</dt> 
<dd>Removed support for the argument types <b>int*</b>, <b>float*</b>, <b>double*</b>, <b>bytearray</b>, <b>rawchar</b>, and <b>rawchar*</b>.</dd>
</dl> <dl> 
<dt>[2]</dt> 
<dd>Modified packages to accept operation under Tcl 9. Bumped package versions appropriately. Bumped copyrights. <p>The <i>How To Adapt Critcl Packages for Tcl 9</i> contains the details relevant to writers of <i>CriTcl</i>-based packages.</p> </dd> 
<dt>[3]</dt> 
<dd>Set different minimum Tcl requirements for the 8.x and 9.x series. <p>If no minimum is declared the minimum depends on the Tcl version used to run the critcl package or application.</p> <p>When running under Tcl 9 the default minimum is version <b>9</b>. For anything else the new default minimum is <b>8.6</b>.</p> <p><i>Reminder</i>: Support for Tcl 8.4 and 8.5 was removed.</p> </dd> 
<dt>[4]</dt> 
<dd>Made &quot;<i>~</i>&quot;-handling portable across the 8.x and 9 boundary (via <b>HOME</b> environment variable).</dd> 
<dt>[5]</dt> 
<dd>Bumped embedded <b>tclconfig</b> to version 2.67. Patch supplied by Paul Obermeier.</dd> 
<dt>[6]</dt> 
<dd><i>Bug Fix</i> <i>#127</i> [https://github.com/andreas-kupries/critcl/issues/127]</dd> 
<dt>[7]</dt> 
<dd><i>Bug Fix</i> <i>#128</i> [https://github.com/andreas-kupries/critcl/issues/128]</dd> 
<dt>[8]</dt> 
<dd><i>Bug Fix</i> <i>#129</i> [https://github.com/andreas-kupries/critcl/issues/129] Fixed various typos in the documentation.</dd> 
<dt>[9]</dt> 
<dd>Reworked internals of <b>critcl::cutil</b>'s tracer to support operation in a multi-threaded environment. This new mode is also default. The old single-threaded mode can be (re)activated by defining <b>CRITCL_TRACE_NOTHREADS</b>. <p>Package bumped to version 0.4.</p> </dd> 
<dt>[10]</dt> 
<dd>Reworked the installer to add <b>tclX</b> markers to the installation directories of the C-based support packages (<b>critcl::callback</b>, <b>critcl::md5c</b>), where <b>X</b> is the major version number of the <b>tclsh</b> which ran critcl.</dd> 
<dt>[11]</dt> 
<dd>In other words, one of <b>tcl8</b> or <b>tcl9</b>.</dd> 
<dt>[12]</dt> 
<dd>Broke lingering dependencies on the Tcllib packages <b>cmdline</b> and <b>fileutil</b>. <p>There are no circularities between Critcl and Tcllib any longer, simplifying installation.</p> </dd>
</dl> <h2>CHANGES FOR VERSION 3.2</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>BREAKING</i> <i>CriTcl</i> now requires Tcl 8.6 to be run. <p>It also generates Tcl 8.6 extensions by default.</p> <p>It is still possible to generates extensions for Tcl 8.4 and 8.5, properly setting it via <b>critcl::tcl</b>.</p> <p><i>ATTENTION</i> It is planned to completely remove 8.4 and 8.5 support with <i>CriTcl</i> 3.3. No date has been set for that release yet.</p> <p>All utility packages have their versions and requirements bumped accordingly as well.</p> </dd> 
<dt>[2]</dt> 
<dd><i>BREAKING</i> <i>Bug Fix</i> Issue <i>#115</i> [https://github.com/andreas-kupries/critcl/issues/115]. <p>Distributions using <b>build.tcl</b> for installation of critcl in their packaging scripts have to be updated to the changed command signature of <b>build.tcl</b> install, etc. See the details below.</p> <p>Redone the argument handling for <b>install</b>, <b>uninstall</b>, and <b>targets</b>. The destination argument is gone. All commands now take options similar to what is known from GNU <b>configure</b>, i.e.</p> </dd>
</dl> <dl> 
<dt><b>--prefix</b> path</dt> 
 
<dt><b>--exec-prefix</b> path</dt> 
 
<dt><b>--bin-dir</b> path</dt> 
 
<dt><b>--lib-dir</b> path</dt> 
 
<dt><b>--include-dir</b> path</dt> 

</dl> <p>They now also respect the environment variable <b>DESTDIR</b>, and the associated option <b>--dest-dir</b>.</p>
<p>The <b>--prefix</b> defaults to the topdir from the bin directory holding the <b>tclsh</b> running <b>build.tcl</b>. As Tcl command:</p> <pre>    file dirname [file dirname [info nameofexecutable]]
</pre> <p>Added a command <b>dirs</b> doing the same argument handling, for debugging.</p>
<dl> 
<dt>[3]</dt> 
<dd>Removed the irrelevant packages <b>autoscroll</b>, <b>cmdline</b>, <b>dict84</b>, <b>lassign84</b>, <b>lmap84</b>, <b>snit</b>, <b>snitbutton</b>, and <b>wikit</b>.</dd> 
<dt>[4]</dt> 
<dd><i>Documentation Redo</i> Issue <i>#116</i> [https://github.com/andreas-kupries/critcl/issues/116]. Reworked the documentation to use the system of 4 quadrants. Reworked the introduction (How To Use Critcl) to be strongly based on a series of examples.</dd> 
<dt>[5]</dt> 
<dd><i>Bug Fix</i> Issue <i>#125</i> [https://github.com/andreas-kupries/critcl/issues/125]. Added missing method <b>create</b> in object creation example of installer documentation.</dd> 
<dt>[6]</dt> 
<dd><i>Feature</i>. Extended <b>cproc</b> argument type processing. Now able to auto-create restricted scalar types. I.e. types derived from <i>int</i>, etc. and limited in the range of allowed values. <p>Further able to auto-create restricted list types, i.e. types derived from <i>list</i> and either limited in length, or in the type of the elements, or both.</p> </dd> 
<dt>[7]</dt> 
<dd><i>Bug Fix / Enhancement</i> Issue <i>#118</i> [https://github.com/andreas-kupries/critcl/issues/118]. Modified <b>critcl::cproc</b> to accept C syntax for arguments, i.e. Trailing comma on argument names, leading comma on type names, and lone comma characters.</dd> 
<dt>[8]</dt> 
<dd><i>Performance Fix</i> for <i>compile &amp; run</i> mode. Issue <i>#112</i> [https://github.com/andreas-kupries/critcl/issues/112]. <p>Moved the command activating more precise code location tracking out of package <b>critcl</b> into package <b>critcl::app</b>.</p> <p>Because generating packages ahead of time can bear the performance penalty invoked by this <i>global</i> setting.</p> <p>Arbitrary libraries and applications using critcl dynamically (<i>compile &amp; run</i>) on the other hand likely cannot, and should not.</p> </dd> 
<dt>[9]</dt> 
<dd><i>Fix</i> Issue <i>#109</i> [https://github.com/andreas-kupries/critcl/issues/109]. Ignore <b>clang</b> suffices when computing the target identifier from a configuration identifier.</dd> 
<dt>[10]</dt> 
<dd><i>Feature</i>. Bumped package <b>critcl::cutil</b> to version 0.2.1. Simplified the implementation of macro <b>ASSERT</b> by taking the underlying <b>Tcl_Panic</b>'s printf ability into account and added a new macro <b>ASSERT_VA</b> exporting the same ability to the user.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.18.1</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>Attention</i>: While the overall version (of the bundle) moves to 3.1.18.1 the versions of packages <b>critcl</b> and <b>critcl::app</b> are <i>unchanged</i>.</dd> 
<dt>[2]</dt> 
<dd><i>Bugfix</i> Generally removed a number of 8.5-isms which slipped into 3.1.18, breaking ability to use it with Tcl 8.4.</dd> 
<dt>[3]</dt> 
<dd><i>Bugfix</i> Corrected broken <i>build.tcl uninstall</i>.</dd> 
<dt>[4]</dt> 
<dd><i>Bugfix</i> Package <b>critcl::class</b> bumped to version 1.1.1. Fixed partial template substitution breaking compilation of the generated code.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.18</h2>
<dl> 
<dt>[1]</dt> 
<dd>Feature (Developer support). Merged pull request #96 from sebres/main-direct-invoke. Enables direct invokation of the &quot;<i>main.tcl</i>&quot; file for starkits from within a dev checkout, i.e. outside of a starkit, or starpack.</dd> 
<dt>[2]</dt> 
<dd>Feature. Added channel types to the set of builtin argument and result types. The argument types are for simple channel access, access requiring unshared channels, and taking the channel fully into the C level, away from Tcl. The result type comes in variants for newly created channels, known channels, and to return taken channels back to Tcl. The first will register the returned value in the interpreter, the second assumes that it already is.</dd> 
<dt>[3]</dt> 
<dd>Bugfix. Issue #96. Reworked the documentation around the argument type <b>Tcl_Interp*</b> to make its special status more visible, explain uses, and call it out from result types where its use will be necessary or at least useful.</dd> 
<dt>[4]</dt> 
<dd>Feature. Package <b>critcl::class</b> bumped to version 1.1. Extended with the ability to create a C API for classes, and the ability to disable the generation of the Tcl API.</dd> 
<dt>[5]</dt> 
<dd>Bugfix. Merged pull request #99 from pooryorick/master. Fixes to the target directory calculations done by the install code.</dd> 
<dt>[6]</dt> 
<dd>Merged pull request #94 from andreas-kupries/documentation. A larger documentation cleanup. The main work was done by pooryorick, followed by tweaks done by myself.</dd> 
<dt>[7]</dt> 
<dd>Extended the test suite with lots of cases based on the examples for the various generator packages. IOW the new test cases replicate/encapsulate the examples and demonstrate that the packages used by the examples generate working code.</dd> 
<dt>[8]</dt> 
<dd>Bugfix. Issue #95. Changed the field <b>critcl_bytes.s</b> to <b>unsigned char*</b> to match Tcl's type. Further constified the field to make clear that read-only usage is the common case for it.</dd> 
<dt>[9]</dt> 
<dd>Bugfix/Feature. Package <b>critcl::cutil</b> bumped to version 0.2. Fixed missing inclusion of header &quot;<i>string.h</i>&quot; in &quot;<i>critcl_alloc.h</i>&quot;, needed for <b>memcpy</b> in macro <b>STREP</b>. Added macros <b>ALLOC_PLUS</b> and <b>STRDUP</b>. Moved documentation of <b>STREP...</b> macros into proper place (alloc section, not assert).</dd> 
<dt>[10]</dt> 
<dd>Merged pull request #83 from apnadkarni/vc-fixes. Removed deprecated -Gs for MSVC builds, and other Windows fixups.</dd> 
<dt>[11]</dt> 
<dd>Feature. Package <b>critcl::iassoc</b> bumped to version 1.1. Refactored internals to generate an include header for use by .c files. This now matches what other generator packages do. The template file is inlined and removed.</dd> 
<dt>[12]</dt> 
<dd>Merged pull request #82 from gahr/home-symlink Modified tests to handle possibility of $HOME a symlink.</dd> 
<dt>[13]</dt> 
<dd>Merged pull request #81 from gahr/test-not-installed Modified test support to find uninstalled critcl packages when running tests. Handles all but critcl::md5.</dd> 
<dt>[14]</dt> 
<dd>Merged pull request #85 from snoe925/issue-84 to fix Issue #84 breaking installation on OSX.</dd> 
<dt>[15]</dt> 
<dd>Merged pull request #87 from apnadkarni/tea-fixes to fix Issue #86, broken -tea option, generating an incomplete package.</dd> 
<dt>[16]</dt> 
<dd>Feature. New package <b>critcl::callback</b> providing C-level functions and data structures to manage callbacks from C to Tcl.</dd> 
<dt>[17]</dt> 
<dd>Feature. Package <b>critcl::literals</b> bumped to version 1.3. Added mode <b>+list</b> enabling the conversion of multiple literals into a list of their strings.</dd> 
<dt>[18]</dt> 
<dd>Feature. Package <b>critcl::enum</b> bumped to version 1.1. Added basic mode handling, supporting <b>tcl</b> (default) and <b>+list</b> (extension enabling the conversion of multiple enum values into a list of their strings).</dd> 
<dt>[19]</dt> 
<dd>Feature. Package <b>critcl::emap</b> bumped to version 1.2. Extended existing mode handling with <b>+list</b> extension enabling the conversion of multiple emap values into a list of their strings.</dd> 
<dt>[20]</dt> 
<dd>Feature. Extended the set of available types by applying a few range restrictions to the scalar types (<i>int</i>, <i>long</i>, <i>wideint</i>, <i>double</i>, <i>float</i>). <p>Example: <i>int &gt; 0</i> is now a viable type name.</p> <p>This is actually more limited than the description might let you believe.</p> <p>See the package reference for the details.</p> </dd>
</dl> <h2>CHANGES FOR VERSION 3.1.17</h2>
<dl> 
<dt>[1]</dt> 
<dd>Extension: Allow duplicate arg- and result-type definitions if they are fully identical.</dd> 
<dt>[2]</dt> 
<dd>Bugfix. The application mishandled the possibility of identical-named <b>critcl::tsource</b>s. Possible because <b>critcl::tsource</b>s can be in subdirectories, a structure which is <i>not</i> retained in the assembled package, causing such files to overwrite each other and at least one lost. Fixed by adding a serial number to the file names in the assembled package.</dd> 
<dt>[3]</dt> 
<dd>Bugfix in the static scanner which made it loose requirement information. Further added code to generally cleanup results at the end (removal of duplicates, mainly).</dd> 
<dt>[4]</dt> 
<dd>Bugfix: Fixed issue #76. Support installation directories which are not in the <b>auto_path</b>. Without the patch the installed <b>critcl</b> will not find its own packages and fail. Thank you to <i>Simon Bachmann</i> [https://github.com/lupylucke] for the report and patch, and then his patience with me to getting to actually apply it.</dd> 
<dt>[5]</dt> 
<dd>Bugfix: Fixed issue #75. Extended <b>critcl::include</b> to now take multiple paths.</dd> 
<dt>[6]</dt> 
<dd>Added new compatibility package <b>lmap84</b>.</dd> 
<dt>[7]</dt> 
<dd>Fixed typos in various documentation files.</dd> 
<dt>[8]</dt> 
<dd>Fixed bug introduced by commit 86f415dd30 (3.1.16 release). The separation of <b>critcl::ccode</b> into user and work layers means that location retrieval has to go one more level up to find the user location.</dd> 
<dt>[9]</dt> 
<dd>New supporting package <b>critcl::cutil</b>. Provides common C level facilities useful to packages (assertions, tracing, memory allocation shorthands).</dd> 
<dt>[10]</dt> 
<dd>Modified package <b>critcl</b> to make use of the new tracing facilities to provide tracing of arguments and results for <b>critcl::ccommand</b> and <b>critcl::cproc</b> invokations.</dd> 
<dt>[11]</dt> 
<dd>Modified packages <b>critcl</b> and <b>critcl::class</b> to provide better function names for (class) method tracing. Bumped package <b>critcl::class</b> to version 1.0.7.</dd> 
<dt>[12]</dt> 
<dd>Extended the support package <b>critcl::literals</b> with limited configurability. It is now able to generate code for C-level access to the pool without Tcl types (Mode <b>c</b>). The previously existing functionality is accesssible under mode <b>tcl</b>, which also is the default. Both modes can be used together.</dd> 
<dt>[13]</dt> 
<dd>Extended the support package <b>critcl::emap</b> with limited configurability. It is now able to generate code for C-level access to the mapping without Tcl types (Mode <b>c</b>). The previously existing functionality is accessible under mode <b>tcl</b>, which also is the default. Both modes can be used together.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.16</h2>
<dl> 
<dt>[1]</dt> 
<dd>New feature. Extended <b>critcl::cproc</b>'s argument handling to allow arbitrary mixing of required and optional arguments.</dd> 
<dt>[2]</dt> 
<dd>New feature. <i>Potential Incompatibility</i>. <p>Extended <b>critcl::cproc</b>'s argument handling to treat an argument <b>args</b> as variadic if it is the last argument of the procedure.</p> </dd> 
<dt>[3]</dt> 
<dd>New feature. Added two introspection commands, <b>critcl::has-argtype</b> and <b>critcl::has-resulttype</b>. These enable a user to test if a specific (named) type conversion is implemented or not.</dd> 
<dt>[4]</dt> 
<dd>Added new result type <b>Tcl_Obj*0</b>, with alias <b>object0</b>. The difference to <b>Tcl_Obj*</b> is in the reference counting.</dd> 
<dt>[5]</dt> 
<dd>Extended the command <b>critcl::argtypesupport</b> with new optional argument through which to explicitly specify the identifier for guarding against multiple definitions.</dd> 
<dt>[6]</dt> 
<dd>Bugfix: Fixed problem with the implementation of issue #54 (See 3.1.14). Always create the secondary log file. Otherwise end-of-log handling may break, unconditionally assuming its existence.</dd> 
<dt>[7]</dt> 
<dd>Bugfix: Fixed problem with the internal change to the hook <b>HandleDeclAfterBuild</b>. Corrected the forgotten <b>critcl::cconst</b>.</dd> 
<dt>[8]</dt> 
<dd>Debugging aid: Added comment holding the name of the result type when emitting result conversions.</dd> 
<dt>[9]</dt> 
<dd>Bugfix: Fixed issue #60. Unbundled the package directories containing multiple packages. All directories under &quot;<i>lib/</i>&quot; now contain exactly one package.</dd> 
<dt>[10]</dt> 
<dd>Bugfix: Fixed issue #62, a few <b>dict exists</b> commands operating on a fixed string instead of a variable.</dd> 
<dt>[11]</dt> 
<dd>Bugfix: Fixed issue #56. Release builders are reminded to run the tests.</dd> 
<dt>[12]</dt> 
<dd>Bugfix: Fixed issue #55. For FreeBSD critcl's platform package now identifies the Kernel ABI version. Initialization of the cache directory now also uses <b>platform::identify</b> for the default path, instead of <b>platform::generic</b>.</dd> 
<dt>[13]</dt> 
<dd>Bugfix: Fixed issue #58. Simplified the setup and use of md5. CriTcl now makes use of its own package for md5, using itself to built it. There is no chicken/egg problem with this as the <b>-pkg</b> mode used for this does not use md5. That is limited to mode <i>compile &amp; run</i>.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.15</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed version number bogosity with <b>3.1.14</b>.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.14</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed issue #36. Added message to target <b>all</b> of the Makefile generated for TEA mode. Additionally tweaked other parts of the output to be less noisy.</dd> 
<dt>[2]</dt> 
<dd>Accepted request implied in issue #54. Unconditionally save the compiler/linker build log into key <b>log</b> of the dictionary returned by <b>cresults</b>, and save a copy of only the execution output in the new key <b>exl</b> (&quot;execution log&quot;).</dd> 
<dt>[3]</dt> 
<dd>Fixed issue #53. Clarified the documentation of commands <b>critcl::load</b> and <b>critcl::failed</b> with regard to their results and the throwing of errors (does not happen).</dd> 
<dt>[4]</dt> 
<dd>Fixed issue #48. Modified mode &quot;compile &amp; run&quot; to allow new declarations in a file, after it was build, instead of erroring out. The new decls are build when needed. Mode &quot;precompile&quot; is unchanged and will continue to trap the situation.</dd> 
<dt>[5]</dt> 
<dd>Fixed issue #52. Updated the local Tcl/Tk headers to 8.4.20, 8.5.13, and 8.6.4.</dd> 
<dt>[6]</dt> 
<dd>Fixed issue #45. New feature command <b>critcl::cconst</b>.</dd> 
<dt>[7]</dt> 
<dd><b>critcl::util</b>: New command <b>locate</b> to find a file across a set of paths, and report an error when not found. This is for use in autoconf-like header-searches and similar configuration tests.</dd> 
<dt>[8]</dt> 
<dd>Modified 'AbortWhenCalledAfterBuild' to dump the entire stack (info frame!). This should make it easier to determine the location of the troubling declaration.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.13</h2>
<dl> 
<dt>[1]</dt> 
<dd>Merged PR #43. Fixed bug loading adjunct Tcl sources.</dd> 
<dt>[2]</dt> 
<dd>Fixes in documentation and generated code of package &quot;critcl::enum&quot;. Bumped to version 1.0.1.</dd> 
<dt>[3]</dt> 
<dd>Fixes in documentation of package &quot;critcl::bitmap&quot;.</dd> 
<dt>[4]</dt> 
<dd>New package &quot;critcl::emap&quot;. In essence a variant or cross of &quot;critcl::bitmap&quot; with behaviour like &quot;critcl::enum&quot;.</dd> 
<dt>[5]</dt> 
<dd>Merged PR #49. Fixed documentation typo.</dd> 
<dt>[6]</dt> 
<dd>Merged PR #46. Fixed documentation typo.</dd> 
<dt>[7]</dt> 
<dd>Merged PR #47. Fixes to test results to match the accumulated code changes. Also made portable across Tcl versions (varying error syntax).</dd> 
<dt>[8]</dt> 
<dd>New predefined argument- and result-type &quot;wideint&quot; mapping to Tcl_WideInt.</dd> 
<dt>[9]</dt> 
<dd>New predefined argument-type &quot;bytes&quot; mapping to tuple of byte-array data and length. Note: The existing &quot;bytearray&quot; type (and its aliases) was left untouched, to keep backward compatibility.</dd> 
<dt>[10]</dt> 
<dd>Modified the internal interface between the Tcl shim and C function underneath &quot;critcl::cproc&quot; with respect to the handling of optional arguments. An optional argument &quot;X&quot; now induces the use of two C arguments, &quot;X&quot; and &quot;has_X&quot;. The new argument &quot;has_X&quot; is of boolean (int) type. It is set to true when X is set, and set to false when X has the default value. C code which cares about knowing if the argument is default or not is now able to check that quickly, without having to code the default value inside. NOTE: This change is visible in the output of the advanced commands &quot;argcnames&quot;, &quot;argcsignature&quot;, &quot;argvardecls&quot;, and &quot;argconversion&quot;.</dd> 
<dt>[11]</dt> 
<dd>Fixed issue #50 and documented the availability of variable &quot;interp&quot; (type Tcl_Interp*) within &quot;critcl::cinit&quot; C code fragments. Note that while the old, undocumented name of the variable, &quot;ip&quot;, is still usable, it is deprecated. It will be fully removed in two releases, i.e. for release 3.1.15. The variable name was changed to be consistent with other code environments.</dd> 
<dt>[12]</dt> 
<dd>Fixed issue #51. Disabled the generation of #line directives for &quot;critcl::config lines 0&quot; coming from template files, or code generated with them before the final value of this setting was known.</dd> 
<dt>[13]</dt> 
<dd>Fixed issue with handling of namespaced package names in &quot;critcl::iassoc&quot;. Equivalent to a bug in &quot;critcl::class&quot; fixed for critcl 3.1.1, critcl::class 1.0.1. Note: &quot;literals&quot;, &quot;enum&quot;, &quot;emap&quot;, and &quot;bitmap&quot; do not require a fix as they are all built on top of &quot;iassoc&quot;.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.12</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed issue 42. Clear ::errorInfo immediately after startup to prevent leakage of irrelevant (caught) errors into our script and confusing the usage code.</dd> 
<dt>[2]</dt> 
<dd>Fixed issue 40. Keep the order of libraries, and allow duplicates. Both are things which are occasionally required for proper linking.</dd> 
<dt>[3]</dt> 
<dd>Extended the utility package <b>critcl::literals</b> to declare a cproc result-type for a pool. <p>Further fixed the generated header to handle multiple inclusion.</p> <p>Bumped version to 1.1.</p> </dd> 
<dt>[4]</dt> 
<dd>Fixed issue with utility package <b>critcl::bitmap</b>. <p>Fixed the generated header to handle multiple inclusion.</p> <p>Bumped version to 1.0.1.</p> </dd> 
<dt>[5]</dt> 
<dd>Created new utility package <b>critcl::enum</b> for the quick and easy setup and use of mappings between C values and Tcl strings. Built on top of <b>critcl::literals</b>.</dd> 
<dt>[6]</dt> 
<dd>Added examples demonstrating the use of the utility packages <b>critcl::literals</b>, <b>critcl::bitmap</b>, and <b>critcl::enum</b></dd>
</dl> <h2>CHANGES FOR VERSION 3.1.11</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed issue #37, via pull request #38, with thanks to Jos DeCoster. Information was stored into the v::delproc and v::clientdata arrays using a different key than when retrieving the same information, thus failing the latter.</dd> 
<dt>[2]</dt> 
<dd>New convenience command <b>critcl::include</b> for easy inclusion of headers and other C files.</dd> 
<dt>[3]</dt> 
<dd>New command <b>critcl::make</b> to generate a local header of other C files for use by other parts of a package through inclusion.</dd> 
<dt>[4]</dt> 
<dd>New utility package <b>critcl::literals</b> for quick and easy setup of and access to pools of fixed Tcl_Obj* strings. Built on top of <b>critcl::iassoc</b>.</dd> 
<dt>[5]</dt> 
<dd>New utility package <b>critcl::bitmap</b> for quick and easy setup and use of mappings between C bitsets and Tcl lists whose string elements represent that set. Built on top of <b>critcl::iassoc</b>.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.10</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed code version numbering forgotten with 3.1.9.</dd> 
<dt>[2]</dt> 
<dd>Fixed issue #35. In package mode (-pkg) the object cache directory is unique to the process, thus we do not need content-hashing to generate unique file names. A simple counter is sufficient and much faster. <p>Note that mode &quot;compile &amp; run&quot; is not as blessed and still uses content-hasing with md5 to ensure unique file names in its per-user object cache.</p> </dd> 
<dt>[3]</dt> 
<dd>Fixed issue where the <b>ccommand</b> forgot to use its body as input for the UUID generation. Thus ignoring changes to it in mode compile &amp; run, and not rebuilding a library for changed sources. Bug and fix reported by Peter Spjuth.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.9</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed issue #27. Added missing platform definitions for various alternate linux and OS X targets.</dd> 
<dt>[2]</dt> 
<dd>Fixed issue #28. Added missing -mXX flags for linking at the linux-{32,64}-* targets.</dd> 
<dt>[3]</dt> 
<dd>Fixed issue #29. Replaced the use of raw &quot;cheaders&quot; information in the processing of &quot;cdefines&quot; with the proper include directives derived from it.</dd> 
<dt>[4]</dt> 
<dd>Fixed the issue behind rejected pull request #30 by Andrew Shadura. Dynamically extract the stubs variable declarations from the Tcl header files and generate matching variable definitions for use in the package code. The generated code will now be always consistent with the headers, even when critcl's own copy of them is replaced by system headers.</dd> 
<dt>[5]</dt> 
<dd>Fixed issue #31. Accepted patch by Andrew Shadura, with changes (comments), for easier integration of critcl with OS package systems, replacing critcl's copies of Tcl headers with their own.</dd> 
<dt>[6]</dt> 
<dd>Fixed issue #32. Merged pull request by Andrew Shadura. Various typos in documentation and comments.</dd> 
<dt>[7]</dt> 
<dd>Fixed issue #34. Handle files starting with a dot better.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.8</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed issue with package indices generated for Tcl 8.4. Join the list of commands with semi-colon, not newline.</dd> 
<dt>[2]</dt> 
<dd>Fixed issue #26 which brought up use-cases I had forgotten to consider while fixing bug #21 (see critcl 3.1.6).</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.7</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed issue #24. Extract and unconditionally display compiler warnings found in the build log. Prevents users from missing warnings which, while not causing the build to fail, may still indicate problems.</dd> 
<dt>[2]</dt> 
<dd>New feature. Output hook. All non-messaging user output is now routed through the command <b>critcl::print</b>, and users are allowed to override it when using the critcl application-as-package.</dd> 
<dt>[3]</dt> 
<dd>New feature, by Ashok P. Nadkarni. Platform configurations can inherit values from configurations defined before them.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.6</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed issue #21. While the multi-definition of the stub-table pointer variables was ok with for all the C linkers seen so far C++ linkers did not like this at all. Reworked the code to ensure that this set of variables is generated only once, in the wrapper around all the pieces to assemble.</dd> 
<dt>[2]</dt> 
<dd>Fixed issue #22, the handling of the command identifier arguments of <b>critcl::ccommand</b>, <b>critcl::cproc</b>, and <b>critcl::cdata</b>. We now properly allow any Tcl identifier and generate proper internal C identifiers from them. <p>As part of this the signature of command <b>critcl::name2c</b> changed. The command now delivers a list of four values instead of three. The new value was added at the end.</p> <p>Further adapted the implementation of package <b>critcl::class</b>, a user of <b>critcl::name2c</b>. This package is now at version 1.0.6 and requires critcl 3.1.6</p> <p>Lastly fixed the mis-handling of option <b>-cname</b> in <b>critcl::ccommand</b>, and <b>critcl::cproc</b>.</p> </dd> 
<dt>[3]</dt> 
<dd>Fixed issue #23.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.5</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed issue #19. Made the regular expression extracting the MSVC version number more general to make it work on german language systems. This may have to be revisited in the future, for other Windows locales.</dd> 
<dt>[2]</dt> 
<dd>Fixed issue #20. Made option -tea work on windows, at least in a unix emulation environment like msys/mingw.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.4</h2>
<dl> 
<dt>[1]</dt> 
<dd>Bugfix in package <b>critcl::class</b>. Generate a dummy field in the class structure if the class has no class variables. Without this change the structure would be empty, and a number of compilers are not able to handle such a type.</dd> 
<dt>[2]</dt> 
<dd>Fixed a typo which broke the win64 configuration.</dd> 
<dt>[3]</dt> 
<dd>Fixed issue #16, a typo in the documentation of command <b>critcl::class</b>.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.3</h2>
<dl> 
<dt>[1]</dt> 
<dd>Enhancement. In detail:</dd> 
<dt>[2]</dt> 
<dd>Added new argument type &quot;pstring&quot;, for &quot;Pascal String&quot;, a counted string, i.e. a combination of string pointer and string length.</dd> 
<dt>[3]</dt> 
<dd>Added new methods <b>critcl::argtypesupport</b> and <b>::critcl::argsupport</b> to define and use additional supporting code for an argument type, here used by &quot;pstring&quot; above to define the necessary structure.</dd> 
<dt>[4]</dt> 
<dd>Semi-bugfixes in the packages <b>critcl::class</b> and <b>critcl::iassoc</b>. Pragmas for the AS meta data scanner to ensure that the template files are made part of the package. Versions bumped to 1.0.4 and 1.0.1 respectively.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.2</h2>
<dl> 
<dt>[1]</dt> 
<dd>Enhancement. In detail:</dd> 
<dt>[2]</dt> 
<dd>Extended <b>critcl::cproc</b> to be able to handle optional arguments, in a limited way. This is automatically available to <b>critcl::class</b> cproc-based methods as well.</dd> 
<dt>[3]</dt> 
<dd>Bugfix in <b>lassign</b> emulation for Tcl 8.4. Properly set unused variables to the empty string. Bumped version of emulation package <b>lassign84</b> to 1.0.1.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1.1</h2>
<dl> 
<dt>[1]</dt> 
<dd>Bugfixes all around. In detail:</dd> 
<dt>[2]</dt> 
<dd>Fixed the generation of wrong#args errors for <b>critcl::cproc</b> and derived code (<b>critcl::class</b> cproc-based methods). Use NULL if there are no arguments, and take the offset into account.</dd> 
<dt>[3]</dt> 
<dd>Fixed the handling of package names by <b>critcl::class</b>. Forgot that they may contain namespace separators. Bumped to version 1.0.1.</dd> 
<dt>[4]</dt> 
<dd>Extended a <b>critcl::class</b> generated error message in instance creation for clarity. Bumped to version 1.0.2.</dd>
</dl> <h2>CHANGES FOR VERSION 3.1</h2>
<dl> 
<dt>[1]</dt> 
<dd>Added a new higher-level package <b>critcl::iassoc</b>. <p>This package simplifies the creation of code associating data with an interpreter via Tcl's <b>Tcl_(Get|Set)AssocData()</b> APIs. The user can concentrate on his data while all the necessary boilerplate C code to support this is generated by the package.</p> <p>This package uses several of the new features which were added to the core <b>critcl</b> package, see below.</p> </dd> 
<dt>[2]</dt> 
<dd>Added the higher-level package <b>critcl::class</b>. <p>This package simplifies the creation of C level objects with class and instance commands. The user can write a class definition with class- and instance-variables and -methods similar to a TclOO class, with all the necessary boilerplate C code to support this generated by the package.</p> <p>This package uses several of the new features which were added to the core <b>critcl</b> package, see below.</p> </dd> 
<dt>[3]</dt> 
<dd>Extended the API for handling TEApot metadata. Added the command <b>critcl::meta?</b> to query the stored information. Main use currently envisioned is retrieval of the current package's name by utility commands, for use in constructed names. This particular information is always available due to the static scan of the package file on execution of the first critcl command. <p>The new packages <b>critcl::iassoc</b> and <b>critcl::class</b> (see above) are users of this command.</p> </dd> 
<dt>[4]</dt> 
<dd>Extended the API with a command, <b>critcl::name2c</b>, exposing the process of converting a Tcl name into base name, namespace, and C namespace. This enables higher-level code generators to generate the same type of C identifiers as <b>critcl</b> itself. <p>The new package <b>critcl::class</b> (see above) is a user of this command.</p> </dd> 
<dt>[5]</dt> 
<dd>Extended the API with a command, <b>critcl::source</b>, executing critcl commands found in a separate file in the context of the current file. This enables easier management of larger bodies of code as it allows the user to split such up into easier to digest smaller chunks without causing the generation of multiple packages.</dd> 
<dt>[6]</dt> 
<dd>Related to the previous item, extended the API with commands to divert collection of generated C code into memory. This makes it easier to use the commands for embedded C code in higher-level code generators. <p>See the section <b>Advanced: Diversions</b> for details of the provided commands.</p> <p>The new package <b>critcl::class</b> (see above) is a user of these facilities.</p> </dd> 
<dt>[7]</dt> 
<dd>Extended the API with commands helping developers with the generation of proper C <i>#line</i> directives. This allows higher-level code generators to generate and insert their own directives, ensuring that compile errors in their code are properly attributed. <p>See the section <b>Advanced: Location management</b> for details of the provided commands.</p> <p>The new packages <b>critcl::iassoc</b> and <b>critcl::class</b> (see above) are users of these facilities.</p> </dd> 
<dt>[8]</dt> 
<dd>Extended the API with commands giving users the ability to define custom argument and result types for <b>::critcl::cproc</b>. <p>See the section <b>CriTcl cproc Type Reference</b> for details of the provided commands.</p> </dd>
</dl> <h2>CHANGES FOR VERSION 3.0.7</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed the code generated by <b>critcl::c++command</b>. The emitted code handed a non-static string table to <b>Tcl_GetIndexFromObj</b>, in violation of the contract, which requires the table to have a fixed address. This was a memory smash waiting to happen. Thanks to Brian Griffin for alrerting us to the general problem.</dd>
</dl> <h2>CHANGES FOR VERSION 3.0.6</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed github issue 10. The critcl application now delivers a proper exit code (1) on build failure, instead of always indicating success (status 0).</dd> 
<dt>[2]</dt> 
<dd>Fixed github issue 13. Handling of bufferoverflowU.lib for release builds was inconsistent with handling for debug builds. It is now identically handled (conditional) by both cases.</dd> 
<dt>[3]</dt> 
<dd>Documentation cleanup, mainly in the installation guide, and the README.md shown by github</dd>
</dl> <h2>CHANGES FOR VERSION 3.0.5</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed bug in the new code for #line pragmas triggered when specifying C code without leading whitespace.</dd> 
<dt>[2]</dt> 
<dd>Extended the documentation to have manpages for the license, source retrieval, installer, and developer's guides.</dd>
</dl> <h2>CHANGES FOR VERSION 3.0.4</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed generation of the package's initname when the incoming code is read from stdin and has no proper path.</dd> 
<dt>[2]</dt> 
<dd>Fixed github issue 11. Now using /LIBPATH instead of -L on Windows (libinclude configuration setting).</dd> 
<dt>[3]</dt> 
<dd>Extended critcl to handle -l:path format of -l options. GNU ld 2.22+ handles this by searching for the path as is. Good when specifying static libraries, as plain -l looks for shared libraries in preference over static. critcl handles it now, as older GNU ld's do not understand it, nor the various vendor-specific linkers.</dd> 
<dt>[4]</dt> 
<dd>Fixed github issue #12. CriTcl now determines the version of MSVC in use and uses it to switch between various link debug options. Simplified the handling of bufferoverflowU.lib also, making use of the same mechanism and collapsing the two configurations sections we had back into one.</dd> 
<dt>[5]</dt> 
<dd>Reworked the insertion of #line pragmas into the generated C code to avoid limitations on the line number argument imposed by various compilers, and be more accurate.</dd> 
<dt>[6]</dt> 
<dd>Modified argument processing. Option -libdir now also implies -L for its argument.</dd> 
<dt>[7]</dt> 
<dd>Extended handling of option -show (<b>critcl::showconfig</b>) to list the path of the configuration file the data is coming from. Good for debugging configuration processing.</dd> 
<dt>[8]</dt> 
<dd>Extended the build script with targets to regenerate the embedded documentation, and diagrams, and to generate a release.</dd>
</dl> <h2>CHANGES FOR VERSION 3.0.3</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed github issues 5 and 8, for the example build.tcl scripts. Working around a missing variable ::errorInfo. It should always be present, however there seem to be revisions of Tcl around which violate this assumption.</dd>
</dl> <h2>CHANGES FOR VERSION 3.0.2</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed issue in compile-and-run mode where commands put into the auto_index are not found by Tcl's [unknown] command.</dd> 
<dt>[2]</dt> 
<dd>Fixed an array key mismatch breaking usage of client data and delete function for procedure. Reported by Jos DeCoster, with patch.</dd> 
<dt>[3]</dt> 
<dd>Implemented a command line option <b>-L</b>, an equivalent of option <b>-I</b>, just for library search paths.</dd> 
<dt>[4]</dt> 
<dd>Fixed github issues 5 and 8. Working around a missing variable ::errorInfo. It should always be present, however there seem to be revisions of Tcl around which violate this assumption.</dd>
</dl> <h2>CHANGES FOR VERSION 3.0.1</h2>
<dl> 
<dt>[1]</dt> 
<dd>Bugfixes all around. In detail:</dd> 
<dt>[2]</dt> 
<dd>Fixed recording of Tcl version requirements. Keep package name and version together, unbreaking generated meta data and generated package load command.</dd> 
<dt>[3]</dt> 
<dd>Fixed the build scripts: When installing, or wrapping for TEA, generate any missing directories</dd> 
<dt>[4]</dt> 
<dd>Modified the build scripts to properly exit the application when the window of their GUI is closed through the (X) button.</dd> 
<dt>[5]</dt> 
<dd>Removed an 8.5-ism (open wb) which had slipped into the main build script.</dd> 
<dt>[6]</dt> 
<dd>Modified the example build scripts to separate the output for the different examples (and packages) by adding empty lines.</dd> 
<dt>[7]</dt> 
<dd>stack::c example bugfix: Include API declarations for use in the companion files.</dd> 
<dt>[8]</dt> 
<dd>Extended the documentation: Noted the need for a working installation of a C compiler.</dd> 
<dt>[9]</dt> 
<dd>Extended the Windows target definitions and code to handle the manifest files used by modern MS development environments. Note that this code handles both possibilities, environment using manifests, and (old(er)) environments without.</dd> 
<dt>[10]</dt> 
<dd>Extended the Windows 64bit target definitions and code to auto-detect the need for the helper library &quot;bufferoverflowU.lib&quot; and reconfigure the compile and link commands appropriately. We assume that the library must be linked when present. This should be no harm if the library is present, yet not needed. Just superfluous. We search for the library in the paths specified by the environment variable LIB.</dd>
</dl> <h2>CHANGES FOR VERSION 3</h2>
<dl> 
<dt>[1]</dt> 
<dd>The command <b>critcl::platform</b> was deprecated in version 2.1, superceded by <b>critcl::targetplatform</b>, yet kept for compatibility. Now it has been removed.</dd> 
<dt>[2]</dt> 
<dd>The command <b>critcl::compiled</b> was kept with in version 2.1 with semantics in contradiction to its, for compatibility. This contradiction has been removed, changing the visible semantics of the command to be in line with its name.</dd> 
<dt>[3]</dt> 
<dd>The change to version 3 became necessary because of the two incompatible visible changes above.</dd> 
<dt>[4]</dt> 
<dd>Extended the application package with code handling a new option <b>-tea</b>. Specifying this option invokes a special mode where critcl generates a TEA package, i.e. wraps the input into a directory hierarchy and support files which provide it TEA-lookalike buildsystem. <p>This new option, and <b>-pkg</b>, exclude each other. If both are specified the last used option takes precedence.</p> <p>The generated package directory hierarchy is mostly self-contained, but not fully. It requires not only a working installation of Tcl, but also working installations of the packages <b>md5</b> and <b>cmdline</b>. Both of these are provided by the <b>Tcllib</b> bundle. Not required, but recommended to have installed are any of the packages which can accelerate md5's operation, i.e. <b>cryptkit</b>, <b>tcllibc</b>, or <b>Trf</b>.</p> </dd> 
<dt>[5]</dt> 
<dd>Extended the critcl package with a new command <b>critcl::scan</b> taking the path to a &quot;<i>.critcl</i>&quot; file, statically scanning it, and returning license, version, a list of its companion files, list of imported APIs, and list of developer-specified custom configuration options. This data is the foundation for the TEA wrapping described above. <p>Note that this is a <i>static</i> scan. While the other build modes can (must) execute the &quot;<i>.critcl</i>&quot; file and make platform-specific decisions regarding the assembled C code, companion files, etc. the TEA wrap mode is not in a position to make platform-specific decisions. It has to wrap everything which might conceivably be needed when actually building. Hence the static scan. This has however its own set of problems, namely the inability to figure out any dynamic construction of companion file paths, at least on its own. Thus:</p> </dd> 
<dt>[6]</dt> 
<dd>Extended the API used by critcl-based packages with the command <b>critcl::owns</b>. While this command is ignored by the regular build modes the static scanner described above takes its arguments as the names of companion files which have to be wrapped into the TEA package and could not be figured by the scanner otherwise, like because of dynamic paths to <b>critcl::tsources</b>, <b>critcl::csources</b>, getting sourced directly, or simply being adjunct datafiles.</dd> 
<dt>[7]</dt> 
<dd>Extended the API used by critcl-based packages with the command <b>critcl::api</b> for the management of stubs tables, be it their use, and/or declaration and export. <p>Please see section <i>Stubs Table Management</i> of the <b>critcl</b> package documentation for details.</p> </dd> 
<dt>[8]</dt> 
<dd>Extended the API used by critcl-based packages with the command <b>critcl::userconfig</b> for the management of developer-specified custom configuration options, be it their use and/or declaration. <p>Please see section <i>Custom Build Configuration</i> of the <b>critcl</b> package documentation for details.</p> </dd> 
<dt>[9]</dt> 
<dd>Extended the API used by critcl-based packages with the commands <b>critcl::description</b>, <b>critcl::summary</b>, <b>critcl::subject</b>, <b>critcl::meta</b>, and <b>critcl::buildrequirement</b> for the declaration of TEApot meta data for/about the package. <p>Please see section <i>Package Meta Data</i> of the <b>critcl</b> package documentation for details.</p> </dd>
</dl> <h2>CHANGES FOR VERSION 2.1</h2>
<dl> 
<dt>[1]</dt> 
<dd>Fixed bug where <b>critcl::tsources</b> interpreted relative paths as relative to the current working directory instead of relative to the &quot;<i>.critcl</i>&quot; file using the command, as all other commands of this type do.</dd> 
<dt>[2]</dt> 
<dd>Fixed internals, preventing information collected for multiple &quot;<i>.critcl</i>&quot; files to leak between them. Notably, <b>critcl::tk</b> is not a global configuration option anymore.</dd> 
<dt>[3]</dt> 
<dd>Fixed the command <b>critcl::license</b> to be a null-operation in mode &quot;compile &amp; run&quot;, instead of throwing an error.</dd> 
<dt>[4]</dt> 
<dd>Fixed the critcl application's interference with the &quot;compile &amp; run&quot; result cache in <b>-pkg</b> mode by having it use a wholly separate (and by default transient) directory for that mode.</dd> 
<dt>[5]</dt> 
<dd>Fixed bug where changes to a &quot;<i>.critcl</i>&quot; file did not result in a rebuild for mode &quot;compile &amp; run&quot;. All relevant API commands now ensure UUID changes.</dd> 
<dt>[6]</dt> 
<dd>Fixed bug in the backend handling of <b>critcl::debug</b> where the companion c-sources of a &quot;<i>.critcl</i>&quot; file were not compiled with debug options, although the &quot;<i>.critcl</i>&quot; file was.</dd> 
<dt>[7]</dt> 
<dd>Fixed bug in <b>critcl::debug</b> which prevented recognition of mode &quot;all&quot; when it was not the first argument to the command.</dd> 
<dt>[8]</dt> 
<dd>Fixed bug in &quot;<i>preload.c</i>&quot; preventing its compilation on non-windows platforms.</dd> 
<dt>[9]</dt> 
<dd>Fixed long-standing bug in the handling of namespace qualifiers in the command name argument of <b>critcl::cproc</b> and <b>critcl::ccommand</b>. It is now possible to specify a fully qualified command name without issues.</dd> 
<dt>[10]</dt> 
<dd>Extended/reworked <b>critcl::tsources</b> to be the canonical way of declaring &quot;<i>.tcl</i>&quot; companion files even for mode &quot;compile &amp; run&quot;.</dd> 
<dt>[11]</dt> 
<dd>Extended/reworked <b>critcl::tsources</b> to allow the use of a &quot;<i>.critcl</i>&quot; file as its own Tcl companion file.</dd> 
<dt>[12]</dt> 
<dd>Extended <b>critcl::framework</b> to internally check for OS X build target, and to ignore the declaration if its not.</dd> 
<dt>[13]</dt> 
<dd>Extended <b>critcl::failed</b> to be callable more than once in a &quot;<i>.critcl</i>&quot; file. The first call forces the build, if it was not done already, to get the result. Further calls return the cached result of the first call.</dd> 
<dt>[14]</dt> 
<dd>Extended the handling of environment variable CC in the code determining the compiler to use to deal with (i.e. remove) paths to the compiler, compiler file extensions, and compiler options specified after the compiler itself, leaving only the bare name of the compiler.</dd> 
<dt>[15]</dt> 
<dd>Extended the code handling the search for preloaded libraries to print the paths it searched, making debugging of a search failure easier.</dd> 
<dt>[16]</dt> 
<dd>A new command <b>critcl::tcl</b> can be used to declare the version of Tcl minimally needed to build and run the &quot;<i>.critcl</i>&quot; file and package. Defaults to 8.4 if not declared. Extended critcl to have the stubs and headers for all of Tcl 8.4, 8.5, and 8.6.</dd> 
<dt>[17]</dt> 
<dd>A new command <b>critcl::load</b> forces the build and load of a &quot;<i>.critcl</i>&quot; file. This is the official way for overriding critcl's default lazy-build-&amp;-load-on-demand scheme for mode &quot;compile &amp; run&quot;. <p><i>Note</i> that after using <b>critcl::load</b> / <b>critcl::failed</b> in a &quot;<i>.critcl</i>&quot; file it is not possible to use critcl commands in that file anymore. Doing so will throw an error.</p> </dd> 
<dt>[18]</dt> 
<dd>Extended the generation of '#line' pragmas to use <b>info frame</b> (if available) to provide the C compiler with exact line numbers into the &quot;<i>.critcl</i>&quot; file for the reporting of warnings and errors.</dd> 
<dt>[19]</dt> 
<dd>Extended <b>critcl::check</b> with logging to help with debugging build-time checks of the environment, plus an additional optional argument to provide labeling.</dd> 
<dt>[20]</dt> 
<dd>Added a new command <b>critcl::checklink</b> which not only tries to check the environment via compiling the code, but also its linkability.</dd> 
<dt>[21]</dt> 
<dd>Added a new command <b>critcl::msg</b> for messaging, like command <b>critcl::error</b> is for error reporting. Likewise this is a hook a user of the package is allowed to override. The default implementation, used by mode <i>compile &amp; run</i> does nothing. The implementation for mode <i>generate package</i> prints the message to stdout. <p>Envisioned use is for the reporting of results determined by <b>critcl::check</b> and <b>critcl::checklink</b> during building, to help with debugging when something goes wrong with a check.</p> </dd> 
<dt>[22]</dt> 
<dd>Exposed the argument processing internals of <b>critcl::proc</b> for use by advanced users. The new commands are</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd><b>critcl::argnames</b></dd> 
<dt>[2]</dt> 
<dd><b>critcl::argcnames</b></dd> 
<dt>[3]</dt> 
<dd><b>critcl::argcsignature</b></dd> 
<dt>[4]</dt> 
<dd><b>critcl::argvardecls</b></dd> 
<dt>[5]</dt> 
<dd><b>critcl::argconversion</b></dd>
</dl> <dl> 
 
<dd>Please see section <i>Advanced Embedded C Code</i> of the <b>critcl</b> package documentation for details.</dd> 
<dt>[23]</dt> 
<dd>Extended the critcl package to intercept <b>package</b> <b>provide</b> and record the file -&gt; package name mapping. Plus other internal changes now allow the use of namespaced package names while still using proper path names and init function.</dd> 
<dt>[24]</dt> 
<dd>Dropped the unused commands <b>critcl::optimize</b> and <b>critcl::include</b>.</dd> 
<dt>[25]</dt> 
<dd>Dropped <b>-lib</b> mode from the critcl application.</dd> 
<dt>[26]</dt> 
<dd>Dropped remnants of support for Tcl 8.3 and before.</dd>
</dl> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>
