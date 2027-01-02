---
title: "sdcpp(1)"
name: "sdcpp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdcpp/"
description: "sdcpp – C preprocessor for SDCC"
---

<p>sdcpp – C preprocessor for SDCC</p> <h2>SYNOPSIS</h2>
<pre><code>sdcppold [options] filename</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sdccp</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, you can read the documentation in /usr/share/doc/sdcc-doc.</p>
<p><b>SDCC</b> is a Freeware, retargettable, optimizing ANSI-C compiler designed for 8 bit Microprocessors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-include </b><i>&lt;file&gt;</i></dt> 
<dd>Include the contents of <i>&lt;file&gt;</i> before other files.</dd> 
<dt><b>-imacros </b><i>&lt;file&gt;</i></dt> 
<dd>Accept definition of macros in <i>&lt;file&gt;</i>.</dd> 
<dt><b>-iprefix </b><i>&lt;path&gt;</i></dt> 
<dd>Specify <i>&lt;path&gt;</i> as a prefix for next two options.</dd> 
<dt><b>-iwithprefix </b><i>&lt;dir&gt;</i></dt> 
<dd>Add <i>&lt;dir&gt;</i> to the end of the system include path.</dd> 
<dt><b>-iwithprefixbefore </b><i>&lt;dir&gt;</i></dt> 
<dd>Add <i>&lt;dir&gt;</i> to the end of the main include path.</dd> 
<dt><b>-isystem </b><i>&lt;dir&gt;</i></dt> 
<dd>Add <i>&lt;dir&gt;</i> to the start of the system include path.</dd> 
<dt><b>-idirafter </b><i>&lt;dir&gt;</i></dt> 
<dd>Add <i>&lt;dir&gt;</i> to the end of the system include path.</dd> 
<dt><b>-I </b><i>&lt;dir&gt;</i></dt> 
<dd>Add <i>&lt;dir&gt;</i> to the end of the main include path.</dd> 
<dt><b>-I-</b></dt> 
<dd>Fine-grained include path control; see info docs.</dd> 
<dt><b>-nostdinc</b></dt> 
<dd>Do not search system include directories (dirs specified with <b>-isystem</b> will still be used).</dd> 
<dt><b>-nostdinc++</b></dt> 
<dd>Do not search system include directories for C++.</dd> 
<dt><b>-o </b><i>&lt;file&gt;</i></dt> 
<dd>Put output into <i>&lt;file&gt;</i>.</dd> 
<dt><b>-pedantic</b></dt> 
<dd>Issue all warnings demanded by strict ISO C.</dd> 
<dt><b>-pedantic-errors</b></dt> 
<dd>Issue <i>-pedantic</i> warnings as errors instead.</dd> 
<dt><b>-trigraphs</b></dt> 
<dd>Support ISO C trigraphs.</dd> 
<dt><b>-lang-c</b></dt> 
<dd>Assume that the input sources are in C.</dd> 
<dt><b>-lang-c89</b></dt> 
<dd>Assume that the input sources are in C89.</dd> 
<dt><b>-lang-c++</b></dt> 
<dd>Assume that the input sources are in C++.</dd> 
<dt><b>-lang-objc</b></dt> 
<dd>Assume that the input sources are in ObjectiveC.</dd> 
<dt><b>-lang-objc++</b></dt> 
<dd>Assume that the input sources are in ObjectiveC++.</dd> 
<dt><b>-lang-asm</b></dt> 
<dd>Assume that the input sources are in assembler.</dd> 
<dt><b>-std=</b><i>&lt;std name&gt;</i></dt> 
<dd>Specify the conformance standard; one of: gnu89, gnu99, c89, c99, iso9899:1990, iso9899:199409, iso9899:1999</dd> 
<dt><b>-+</b></dt> 
<dd>Allow parsing of C++ style features.</dd> 
<dt><b>-w</b></dt> 
<dd>Inhibit warning messages.</dd> 
<dt><b>-Wtrigraphs</b></dt> 
<dd>Warn if trigraphs are encountered.</dd> 
<dt><b>-Wno-trigraphs</b></dt> 
<dd>Do not warn about trigraphs.</dd> 
<dt><b>-Wcomment{s}</b></dt> 
<dd>Warn if one comment starts inside another.</dd> 
<dt><b>-Wno-comment{s}</b></dt> 
<dd>Do not warn about comments.</dd> 
<dt><b>-Wtraditional</b></dt> 
<dd>Warn about features not present in traditional C;</dd> 
<dt><b>-Wno-traditional</b></dt> 
<dd>Do not warn about traditional C;</dd> 
<dt><b>-Wundef</b></dt> 
<dd>Warn if an undefined macro is used by #if.</dd> 
<dt><b>-Wno-undef</b></dt> 
<dd>Do not warn about testing undefined macros.</dd> 
<dt><b>-Wimport</b></dt> 
<dd>Warn about the use of the #import directive.</dd> 
<dt><b>-Wno-import</b></dt> 
<dd>Do not warn about the use of #import.</dd> 
<dt><b>-Werror</b></dt> 
<dd>Treat all warnings as errors.</dd> 
<dt><b>-Wno-error</b></dt> 
<dd>Do not treat warnings as errors.</dd> 
<dt><b>-Wsystem-headers</b></dt> 
<dd>Do not suppress warnings from system headers.</dd> 
<dt><b>-Wno-system-headers</b></dt> 
<dd>Suppress warnings from system headers.</dd> 
<dt><b>-Wall</b></dt> 
<dd>Enable all preprocessor warnings.</dd> 
<dt><b>-M</b></dt> 
<dd>Generate make dependencies.</dd> 
<dt><b>-MM</b></dt> 
<dd>As <b>-M </b>, but ignore system header files.</dd> 
<dt><b>-MF </b><i>&lt;file&gt;</i></dt> 
<dd>Write dependency output to the given file.</dd> 
<dt><b>-MG</b></dt> 
<dd>Treat missing header file as generated files.</dd> 
<dt><b>-MP</b></dt> 
<dd>Generate phony targets for all headers.</dd> 
<dt><b>-MQ </b><i>&lt;target&gt;</i></dt> 
<dd>Add a MAKE-quoted target.</dd> 
<dt><b>-MT </b><i>&lt;target&gt;</i></dt> 
<dd>Add an unquoted target.</dd> 
<dt><b>-D</b><i>&lt;macro&gt;</i></dt> 
<dd>Define a <i>&lt;macro&gt;</i> with string '1' as its value.</dd> 
<dt><b>-D</b><i>&lt;macro&gt;=&lt;val&gt;</i></dt> 
<dd>Define a <i>&lt;macro&gt;</i> with <i>&lt;val&gt;</i> as its value.</dd> 
<dt><b>-A</b><i>&lt;question&gt; (&lt;answer&gt;)</i></dt> 
<dd>Assert the <i>&lt;answer&gt;</i> to <i>&lt;question&gt;</i>.</dd> 
<dt><b>-A-</b><i>&lt;question&gt; (&lt;answer&gt;)</i></dt> 
<dd>Disable <i>&lt;answer&gt;</i> to <i>&lt;question&gt;</i>.</dd> 
<dt><b>-U</b><i>&lt;macro&gt;</i></dt> 
<dd>Undefine <i>&lt;macro&gt;</i>.</dd> 
<dt><b>-H</b></dt> 
<dd>Print the name of header files as they are used.</dd> 
<dt><b>-C</b></dt> 
<dd>Do not discard comments.</dd> 
<dt><b>-dM</b></dt> 
<dd>Display a list of macro definitions active at end.</dd> 
<dt><b>-dD</b></dt> 
<dd>Preserve macro definitions in output.</dd> 
<dt><b>-dN</b></dt> 
<dd>As <b>-dD</b> except that only the names are preserved.</dd> 
<dt><b>-dI</b></dt> 
<dd>Include #include directives in the output.</dd> 
<dt><b>-fpreprocessed</b></dt> 
<dd>Treat the input file as already preprocessed.</dd> 
<dt><b>-ftabstop=</b><i>&lt;number&gt;</i></dt> 
<dd>Distance between tab stops for column reporting.</dd> 
<dt><b>-P</b></dt> 
<dd>Do not generate #line directives.</dd> 
<dt><b>-$</b></dt> 
<dd>Do not allow '$' in identifiers.</dd> 
<dt><b>-remap</b></dt> 
<dd>Remap file names when including files.</dd> 
<dt><b>-v or --version</b></dt> 
<dd>Display the version number.</dd> 
<dt><b>-h or --help</b></dt> 
<dd>Show summary of options.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
