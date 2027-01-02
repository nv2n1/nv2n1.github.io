---
title: "zmk.Program(5)"
name: "zmk-program"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-program/"
description: "Program – template for compiling C/C++/ObjC programs"
---

<p><code>Program</code> – template for compiling C/C++/ObjC programs</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
# programName is any valid identifier.
programName.Sources = hello.c
$(eval $(call ZMK.Expand,Program,programName))</code></pre><h2>DESCRIPTION</h2>
<p>The template <code>Program</code> once <i>expanded</i> with a <i>program name</i> to creates rules for compiling, cleaning, installing and removing a single program written in C, C++ or Objective C.</p>
<p>Source files are compiled to object files prefixed with <i>$(programName)-</i>, so that a single source file can be compiled separately with distinct preprocessor, compiler and linker options.</p>
<p>When cross-compiling for <i>Windows</i> or <i>DOS</i>, the <i>$(exe)</i> variable expands to <i>.exe</i></p> <h2>TARGETS</h2>
<p>This module provides the following targets.</p> <h3>$(programName)$(exe)</h3>
<p>This target represents the program executable.</p> <h3>all</h3>
<p>This <i>phony</i> target depends on <i>$(programName)$(exe)</i></p> <h3>clean</h3>
<p>This <i>phony</i> target removes <i>$(programName)$(exe)</i> as well as constituent <i>object files</i> and <i>dependency files</i>.</p> <h3>install</h3>
<p>This <i>phony</i> target copies <i>$(programName)</i> to <i>$(programName.InstallDir)</i>, with the name <i>$(programName.InstallName)</i> and mode <i>$(programName.InstallMode)</i>. The target directory is automatically created if required.</p>
<p>The variables <code>Configure.ProgramPrefix</code>, <code>Configure.ProgramSuffix</code> and <code>Configure.ProgramTransformName</code> automatically impact the installed names of all the programs.</p> <h3>uninstall</h3>
<p>This <i>phony</i> target removes <i>$(programName)$(exe)</i> as installed by the <i>install</i> target.</p> <h2>VARIABLES</h2>
<p>This module provides the following variables.</p> <h3>$(programName).Sources</h3>
<p>List of source files to compile.</p>
<p>There is no default value. This variable must be set before <i>expanding</i> the template.</p> <h3>$(programName).Objects</h3>
<p>List of object files to link.</p>
<p>The default value is all the elements of <i>$(programName).Sources</i> with the added prefix <i>$(programName)-</i> and with the extension replaced by <i>.o</i>.</p> <h3>$(programName).Linker</h3>
<p>Linker required to link object files together.</p>
<p>The default value depends on the type of source files used, ensuring that C++ sources are linked with the C++ linker.</p> <h3>$(programName).InstallDir</h3>
<p>The directory <i>$(programName)$(exe)</i> is installed to.</p>
<p>The default value is <i>$(bindir)</i> but <i>$(sbindir)</i> or <i>$(libexecdir)</i> are commonly used as well. The special value <i>noinst</i> disables the rules related to installation and uninstallation.</p> <h3>$(programName).InstallName</h3>
<p>The name of the program after installation.</p>
<p>The default value is <i>$(programName)</i></p> <h3>$(programName).InstallMode</h3>
<p>The UNIX mode <i>$(programName)$(exe)</i> is installed with.</p>
<p>The default value is <i>0755</i>.</p> <h3>DESTDIR</h3>
<p>Path added to all installation targets.</p>
<p>This variable is normally set externally, to install a compiled program into a staging area during construction of a compiled binary package.</p> <h3>CFLAGS, CXXFLAGS, OBJCFLAGS</h3>
<p>Options for the C, C++ and the Objective C compiler, respectively.</p> <h3>CPPFLAGS</h3>
<p>Options for the preprocessor.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>Program</code> uses <code>InstallUninstall</code> to handle installation and removal. The <code>exe</code> variable is automatically set to <i>.exe</i> where appropriate.</p> <h2>EXAMPLES</h2>
<p>With the following <i>true_false.c</i> file:</p> <pre>#include &lt;stdlib.h&gt;

int main(void) {
	return EXIT_CODE;
}</pre> <p>The following <i>Makefile</i> builds the classic programs <i>true</i> and <i>false</i>.</p> <pre>include z.mk

true.Sources = true_false.c
$(eval $(call ZMK.Expand,Program,true))
true$(exe): CPPFLAGS += -DEXIT_CODE=EXIT_SUCCESS

false.Sources = true_false.c
$(eval $(call ZMK.Expand,Program,false))
false$(exe): CPPFLAGS += -DEXIT_CODE=EXIT_FAILURE</pre> <h2>HISTORY</h2>
<p>The <code>Program</code> template first appeared in zmk 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
