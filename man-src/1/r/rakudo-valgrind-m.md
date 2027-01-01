---
title: "rakudo-valgrind-m(1)"
name: "rakudo-valgrind-m"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rakudo-valgrind-m/"
description: "raku – Rakudo Raku Compiler"
---

<p>raku – Rakudo Raku Compiler</p> <h2>SYNOPSIS</h2>
<pre><code> raku [switches] [--] [programfile] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>With no arguments, enters a REPL. With a &quot;[programfile]&quot; or the &quot;-e&quot; option, compiles the given program and by default also executes the compiled code.</p>

<pre>  -c                   check syntax only (runs BEGIN and CHECK blocks)
  --doc                extract documentation and print it as text
  -e program           one line of program, strict is enabled by default
  -h, --help           display this help text
  -n                   run program once for each line of input
  -p                   same as -n, but also print $_ at the end of lines
  -I path              adds the path to the module search path
  -M module            loads the module prior to running the program
  --target=[stage]     specify compilation stage to emit
  --optimize=[level]   use the given level of optimization (0..3)
  --encoding=[mode]    specify string encoding mode
  -o, --output=[name]  specify name of output file
  -v, --version        display version information
  --stagestats         display time spent in the compilation stages
  --ll-exception       display a low level backtrace on errors
  --profile            write profile information as HTML file (MoarVM)
  --profile-filename   provide a different filename (also allows .json)
  --doc=[module]       Use Pod::To::[module] to render inline documentation.
  --full-cleanup       try to free all memory and exit cleanly (MoarVM)
  --debug-port=port    listen for incoming debugger connections (MoarVM)
  --debug-suspend      pause execution at the entry point (MoarVM)
  --tracing            output a line to stderr on every interpreter instr (only
                       if enabled in MoarVM)
</pre>
<p>Note that only boolean single-letter options may be bundled.</p>
<p>The supported values for &quot;--target&quot; are:</p>

<pre>  Target     Backend  Description
  ======     =======  ===========
  parse      all      a representation of the parse tree
  ast        all      an abstract syntax tree (before optimizations)
  optimize   all      an abstract syntax tree (after optimizations)
  mbc        MoarVM   MoarVM byte code
  jar        JVM      JVM archive
</pre>
<p>For &quot;--profile-filename&quot;, specifying a name ending in &quot;.json&quot; will write a raw JSON profile dump. The default if this is omitted is &quot;profile-<i>[timestamp]</i>.html&quot;.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Rakudo's behavior can be tweaked by a (growing) number of environment variables; this section attempts to document all those currently in use. They are interpreter specific in all cases, except where some use conventional names such as &quot;PATH&quot;.</p>
<p>The underlying virtual machine is also sensitive to a series of environment variables; they are listed in this wiki page &lt;https://github.com/rakudo/rakudo/wiki/dev-env-vars#moarvm&gt;.</p> <h3>Module loading</h3>
<dl> 
<dt>&quot;RAKUDOLIB&quot;, &quot;RAKULIB&quot; (<i>Str</i>; <i>src/core/Inc.pm</i>)</dt> 
<dd>&quot;RAKUDOLIB&quot; and &quot;RAKULIB&quot; append a comma-delimited list of paths to the search list for modules. &quot;RAKUDOLIB&quot; is evaluated first. <b>NOTE:</b> These env vars were added in the Rakudo compiler in version 2020.05. The deprecated older env var &quot;PERL6LIB&quot; is still available.</dd> 
<dt>&quot;RAKUDO_MODULE_DEBUG&quot; (<i>Bool</i>; <i>src/Perl6/ModuleLoader.nqp</i>)</dt> 
<dd>If true, causes the module loader to print debugging information to standard error.</dd>
</dl> <h3>Error message verbosity and strictness</h3>
<dl> 
<dt>&quot;RAKU_EXCEPTIONS_HANDLER&quot;</dt> 
<dd>If present, the &quot;print_exception&quot; routine will use a class of that name to process the exception for output. Rakudo currently ships with &quot;Exceptions::JSON&quot; (invoked by setting this variable to &quot;JSON&quot;), to override the default output. <b>NOTE:</b> This env var was added in version 6.e. Early implementation has been available in Rakudo compiler as of version 2019.12, and before that it was available as &quot;PERL6_EXCEPTIONS_HANDLER&quot;.</dd> 
<dt>&quot;RAKUDO_NO_DEPRECATIONS&quot; (<i>Bool</i>; <i>src/core.c/Deprecations.pm6</i>)</dt> 
<dd>If true, suppresses deprecation warnings triggered by the &quot;is DEPRECATED&quot; trait.</dd> 
<dt>&quot;RAKUDO_DEPRECATIONS_FATAL&quot; (<i>Bool</i>; <i>src/core.c/Deprecations.pm6</i>)</dt> 
<dd>If true, deprecation warnings become thrown exceptions.</dd> 
<dt>&quot;RAKUDO_VERBOSE_STACKFRAME&quot; (<i>UInt</i>; <i>src/core.c/Backtrace.pm6</i>)</dt> 
<dd>Displays source code in stack frames surrounded by the specified number of lines of context; for instance &quot;RAKUDO_VERBOSE_STACKFRAME = 1&quot; will use one context line.</dd> 
<dt>&quot;RAKUDO_BACKTRACE_SETTING&quot; (<i>Bool</i>; <i>src/core.c/Backtrace.pm6</i>)</dt> 
<dd>Controls whether &quot;.setting&quot; files are included in backtraces.</dd>
</dl> <h3>Affecting precompilation</h3>
<dl> 
<dt>&quot;RAKUDO_PREFIX&quot; (<i>Str</i>; <i>src/core.c/CompUnit/RepositoryRegistry.pm6</i>)</dt> 
<dd>When this is set, Rakudo will look for the standard repositories (perl, vendor, site) in the specified directory. This is intended as an escape hatch for build-time bootstrapping issues, where Rakudo may be built as an unprivileged user without write access to the runtime paths in NQP's config.</dd> 
<dt>&quot;RAKUDO_PRECOMP_DIST&quot; (<i>src/core.c/CompUnit/PrecompilationRepository.pm6</i>)</dt>
<dt>&quot;RAKUDO_PRECOMP_LOADING&quot; (<i>src/core.c/CompUnit/PrecompilationRepository.pm6</i>)</dt>
<dt>&quot;RAKUDO_PRECOMP_WITH&quot; (<i>src/core.c/CompUnit/PrecompilationRepository.pm6</i>)</dt> 
<dd>These are internal variables for passing serialized state to precompilation jobs in child processes. Please do not set them manually.</dd> 
<dt>&quot;RAKUDO_LOG_PRECOMP&quot;</dt> 
<dd>If set to 1, diagnostic information about the precompilation process is emitted.</dd>
</dl> <h3>Line editor</h3>
<dl> 
<dt>&quot;RAKUDO_LINE_EDITOR&quot;</dt> 
<dd>This specifies the preferred line editor to use; valid values are &quot;Readline&quot;, &quot;Linenoise&quot;, &quot;LineEditor&quot;, and &quot;none&quot;. A value of &quot;none&quot; is useful if you want to avoid the recommendation message upon REPL startup.</dd> 
<dt>&quot;RAKUDO_DISABLE_MULTILINE&quot;</dt> 
<dd>If set to 1, will disable multiline input for the REPL.</dd> 
<dt>&quot;RAKUDO_HIST&quot;</dt> 
<dd>This specifies the location of the history file used by the line editor; the default is &quot;~/.raku/rakudo-history&quot;. Before Rakudo version 2020.02 the default was &quot;~/.perl6/rakudo-history&quot;. If the older default file exists and the newer one does not, it will be automatically migrated.</dd>
</dl> <h3>Other</h3>
<dl> 
<dt>&quot;RAKUDO_DEFAULT_READ_ELEMS&quot;</dt> 
<dd>This specifies the default number of characters to read on an L«&quot;IO::Handle&quot;|/type/IO::Handle» by setting the L«&quot;$*DEFAULT-READ-ELEMS&quot;|/language/variables#$*DEFAULT-READ-ELEMS» dynamic variable.</dd> 
<dt>&quot;RAKUDO_ERROR_COLOR&quot; (<i>Bool</i>; <i>src/core.c/Exception.pm6</i>)</dt> 
<dd>Controls whether to emit ANSI codes for error highlighting. Defaults to true if unset, except on Windows.</dd> 
<dt>&quot;RAKUDO_MAX_THREADS&quot; (<i>UInt</i>; <i>src/core.c/ThreadPoolScheduler.pm6</i>)</dt> 
<dd>Indicates the maximum number of threads used by default when creating a &quot;ThreadPoolScheduler&quot;. Defaults to 64.</dd> 
<dt>&quot;TMPDIR&quot;, &quot;TEMP&quot;, &quot;TMP&quot; (<i>Str</i>; <i>src/core.c/IO/Spec/</i>)</dt> 
<dd>The &quot;IO::Spec::Unix.tmpdir&quot; method will return $TMPDIR if it points to a directory with full access permissions for the current user, with a fallback default of '/tmp'. <p>&quot;IO::Spec::Cygwin&quot; and &quot;IO::Spec::Win32&quot; use more Windows-appropriate lists which also include the &quot;%TEMP%&quot; and &quot;%TMP%&quot; environment variables.</p> </dd> 
<dt>&quot;PATH&quot;, &quot;Path&quot; (<i>Str</i>; <i>src/core.c/IO/Spec/</i>)</dt> 
<dd>The &quot;IO::Spec::Unix.path&quot; method splits $PATH as a shell would; i.e. as a colon-separated list. &quot;IO::Spec::Cygwin&quot; inherits this from &quot;IO::Spec::Unix&quot;. &quot;IO::Spec::Win32.path&quot; will read the first defined of either &quot;%PATH%&quot; or &quot;%Path%&quot; as a semicolon-delimited list.</dd> 
<dt>&quot;RAKUDO_SNAPPER&quot;</dt> 
<dd>Indicates the period in which the telemetry snapper will take a snapshot. Defaults to .1 for 10 snapshots per second.</dd> 
<dt>&quot;RAKUDO_HOME&quot;</dt> 
<dd>Allows to override the Raku installation path. Defaults to &quot;[rakudo_executable_dir]/../share/perl6&quot; in relocatable builds and the absolute path to that folder in non-relocatable builds.</dd> 
<dt>&quot;NQP_HOME&quot;</dt> 
<dd>Allows to override the NQP installation path. Defaults to &quot;[rakudo_executable_dir]/../share/nqp&quot; in relocatable builds and the absolute path to that folder in non-relocatable builds.</dd>
</dl> <h2>WINDOWS PECULIARITIES</h2> <h3>Non-console applications</h3>
<p>On Windows programs are compiled to either be <i>console</i> applications or <i>non-console</i> applications. <i>Console</i> applications always open a console window. There is no straightforward way to suppress this window.</p>
<p>Rakudo provides a separate set of executables suffixed with a 'w' (&quot;rakuw.exe&quot;, &quot;rakudow.exe&quot;, ...) that are compiled as <i>non-console</i> applications. These do not spawn this console window.</p>
<p><b>WARNING</b> By default these <i>non-console</i> applications will silently swallow everything that is printed to &quot;STDOUT&quot; and &quot;STDERR&quot;.</p>
<p>To receive the output of the program it suffices to redirect it externally:</p>

<pre>  rakuw.exe script.raku &gt;stdout.txt 2&gt;stderr.txt
</pre> <h2>AUTHORS</h2>
<p>Written by the Rakudo contributors, see the CREDITS file.</p>
<p>This manual page was written by Reini Urban, Moritz Lenz and the Rakudo contributors.</p>
<p># vim: expandtab softtabstop=4 shiftwidth=4 ft=perl6</p>
