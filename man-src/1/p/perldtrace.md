---

title: "perldtrace(1)"
name: "perldtrace"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perldtrace/"
description: "perldtrace – Perl's support for DTrace"
---

<p>perldtrace – Perl's support for DTrace</p> <h2>SYNOPSIS</h2>
<pre><code> # dtrace -Zn 'perl::sub-entry, perl::sub-return { trace(copyinstr(arg0)) }'
 dtrace: description 'perl::sub-entry, perl::sub-return ' matched 10 probes
 # perl -E 'sub outer { inner(@_) } sub inner { say shift } outer("hello")'
 hello
 (dtrace output)
 CPU     ID                    FUNCTION:NAME
   0  75915       Perl_pp_entersub:sub-entry   BEGIN
   0  75915       Perl_pp_entersub:sub-entry   import
   0  75922      Perl_pp_leavesub:sub-return   import
   0  75922      Perl_pp_leavesub:sub-return   BEGIN
   0  75915       Perl_pp_entersub:sub-entry   outer
   0  75915       Perl_pp_entersub:sub-entry   inner
   0  75922      Perl_pp_leavesub:sub-return   inner
   0  75922      Perl_pp_leavesub:sub-return   outer</code></pre><h2>DESCRIPTION</h2>
<p>DTrace is a framework for comprehensive system- and application-level tracing. Perl is a DTrace <i>provider</i>, meaning it exposes several <i>probes</i> for instrumentation. You can use these in conjunction with kernel-level probes, as well as probes from other providers such as MySQL, in order to diagnose software defects, or even just your application's bottlenecks.</p>
<p>Perl must be compiled with the &quot;-Dusedtrace&quot; option in order to make use of the provided probes. While DTrace aims to have no overhead when its instrumentation is not active, Perl's support itself cannot uphold that guarantee, so it is built without DTrace probes under most systems. One notable exception is that Mac OS X ships a <i>/usr/bin/perl</i> with DTrace support enabled.</p> <h2>HISTORY</h2>
<dl> 
<dt>5.10.1</dt> 
<dd>Perl's initial DTrace support was added, providing &quot;sub-entry&quot; and &quot;sub-return&quot; probes.</dd> 
<dt>5.14.0</dt> 
<dd>The &quot;sub-entry&quot; and &quot;sub-return&quot; probes gain a fourth argument: the package name of the function.</dd> 
<dt>5.16.0</dt> 
<dd>The &quot;phase-change&quot; probe was added.</dd> 
<dt>5.18.0</dt> 
<dd>The &quot;op-entry&quot;, &quot;loading-file&quot;, and &quot;loaded-file&quot; probes were added.</dd>
</dl> <h2>PROBES</h2>
<dl> 
<dt>sub-entry(SUBNAME, FILE, LINE, PACKAGE)</dt> 
<dd>Traces the entry of any subroutine. Note that all of the variables refer to the subroutine that is being invoked; there is currently no way to get ahold of any information about the subroutine's <i>caller</i> from a DTrace action.  <pre> :*perl*::sub-entry {
     printf(&quot;%s::%s entered at %s line %d\n&quot;,
           copyinstr(arg3), copyinstr(arg0), copyinstr(arg1), arg2);
 }
    </pre> </dd> 
<dt>sub-return(SUBNAME, FILE, LINE, PACKAGE)</dt> 
<dd>Traces the exit of any subroutine. Note that all of the variables refer to the subroutine that is returning; there is currently no way to get ahold of any information about the subroutine's <i>caller</i> from a DTrace action.  <pre> :*perl*::sub-return {
     printf(&quot;%s::%s returned at %s line %d\n&quot;,
           copyinstr(arg3), copyinstr(arg0), copyinstr(arg1), arg2);
 }
    </pre> </dd> 
<dt>phase-change(NEWPHASE, OLDPHASE)</dt> 
<dd>Traces changes to Perl's interpreter state. You can internalize this as tracing changes to Perl's &quot;${^GLOBAL_PHASE}&quot; variable, especially since the values for &quot;NEWPHASE&quot; and &quot;OLDPHASE&quot; are the strings that &quot;${^GLOBAL_PHASE}&quot; reports.  <pre> :*perl*::phase-change {
     printf(&quot;Phase changed from %s to %s\n&quot;,
         copyinstr(arg1), copyinstr(arg0));
 }
    </pre> </dd> 
<dt>op-entry(OPNAME)</dt> 
<dd>Traces the execution of each opcode in the Perl runloop. This probe is fired before the opcode is executed. When the Perl debugger is enabled, the DTrace probe is fired <i>after</i> the debugger hooks (but still before the opcode itself is executed).  <pre> :*perl*::op-entry {
     printf(&quot;About to execute opcode %s\n&quot;, copyinstr(arg0));
 }
    </pre> </dd> 
<dt>loading-file(FILENAME)</dt> 
<dd>Fires when Perl is about to load an individual file, whether from &quot;use&quot;, &quot;require&quot;, or &quot;do&quot;. This probe fires before the file is read from disk. The filename argument is converted to local filesystem paths instead of providing &quot;Module::Name&quot;-style names.  <pre> :*perl*:loading-file {
     printf(&quot;About to load %s\n&quot;, copyinstr(arg0));
 }
    </pre> </dd> 
<dt>loaded-file(FILENAME)</dt> 
<dd>Fires when Perl has successfully loaded an individual file, whether from &quot;use&quot;, &quot;require&quot;, or &quot;do&quot;. This probe fires after the file is read from disk and its contents evaluated. The filename argument is converted to local filesystem paths instead of providing &quot;Module::Name&quot;-style names.  <pre> :*perl*:loaded-file {
     printf(&quot;Successfully loaded %s\n&quot;, copyinstr(arg0));
 }
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Most frequently called functions</dt> 
<dd> <pre> # dtrace -qZn 'sub-entry { @[strjoin(strjoin(copyinstr(arg3),&quot;::&quot;),copyinstr(arg0))] = count() } END {trunc(@, 10)}'
 Class::MOP::Attribute::slots                                    400
 Try::Tiny::catch                                                411
 Try::Tiny::try                                                  411
 Class::MOP::Instance::inline_slot_access                        451
 Class::MOP::Class::Immutable::Trait:::around                    472
 Class::MOP::Mixin::AttributeCore::has_initializer               496
 Class::MOP::Method::Wrapped::__ANON__                           544
 Class::MOP::Package::_package_stash                             737
 Class::MOP::Class::initialize                                  1128
 Class::MOP::get_metaclass_by_name                              1204
    </pre> </dd> 
<dt>Trace function calls</dt> 
<dd> <pre> # dtrace -qFZn 'sub-entry, sub-return { trace(copyinstr(arg0)) }'
 0  -&gt; Perl_pp_entersub                        BEGIN
 0  &lt;- Perl_pp_leavesub                        BEGIN
 0  -&gt; Perl_pp_entersub                        BEGIN
 0    -&gt; Perl_pp_entersub                      import
 0    &lt;- Perl_pp_leavesub                      import
 0  &lt;- Perl_pp_leavesub                        BEGIN
 0  -&gt; Perl_pp_entersub                        BEGIN
 0    -&gt; Perl_pp_entersub                      dress
 0    &lt;- Perl_pp_leavesub                      dress
 0    -&gt; Perl_pp_entersub                      dirty
 0    &lt;- Perl_pp_leavesub                      dirty
 0    -&gt; Perl_pp_entersub                      whiten
 0    &lt;- Perl_pp_leavesub                      whiten
 0  &lt;- Perl_dounwind                           BEGIN
    </pre> </dd> 
<dt>Function calls during interpreter cleanup</dt> 
<dd> <pre> # dtrace -Zn 'phase-change /copyinstr(arg0) == &quot;END&quot;/ { self-&gt;ending = 1 } sub-entry /self-&gt;ending/ { trace(copyinstr(arg0)) }'
 CPU     ID                    FUNCTION:NAME
   1  77214       Perl_pp_entersub:sub-entry   END
   1  77214       Perl_pp_entersub:sub-entry   END
   1  77214       Perl_pp_entersub:sub-entry   cleanup
   1  77214       Perl_pp_entersub:sub-entry   _force_writable
   1  77214       Perl_pp_entersub:sub-entry   _force_writable
    </pre> </dd> 
<dt>System calls at compile time</dt> 
<dd> <pre> # dtrace -qZn 'phase-change /copyinstr(arg0) == &quot;START&quot;/ { self-&gt;interesting = 1 } phase-change /copyinstr(arg0) == &quot;RUN&quot;/ { self-&gt;interesting = 0 } syscall::: /self-&gt;interesting/ { @[probefunc] = count() } END { trunc(@, 3) }'
 lseek                                                           310
 read                                                            374
 stat64                                                         1056
    </pre> </dd> 
<dt>Perl functions that execute the most opcodes</dt> 
<dd> <pre> # dtrace -qZn 'sub-entry { self-&gt;fqn = strjoin(copyinstr(arg3), strjoin(&quot;::&quot;, copyinstr(arg0))) } op-entry /self-&gt;fqn != &quot;&quot;/ { @[self-&gt;fqn] = count() } END { trunc(@, 3) }'
 warnings::unimport                                             4589
 Exporter::Heavy::_rebuild_cache                                5039
 Exporter::import                                              14578
    </pre> </dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt>DTrace Dynamic Tracing Guide</dt> 
<dd>&lt;https://illumos.org/books/dtrace/preface.html&gt;</dd> 
<dt>DTrace: Dynamic Tracing in Oracle Solaris, Mac OS X and FreeBSD</dt> 
<dd>&lt;https://www.amazon.com/DTrace-Dynamic-Tracing-Solaris-FreeBSD/dp/0132091518/&gt;</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Devel::DTrace::Provider</dt> 
<dd>This CPAN module lets you create application-level DTrace probes written in Perl.</dd>
</dl> <h2>AUTHORS</h2>
<p>Shawn M Moore &quot;sartak@gmail.com&quot;</p>
