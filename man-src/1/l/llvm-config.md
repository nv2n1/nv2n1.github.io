---

title: "llvm-config(1)"
name: "llvm-config"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-config/"
description: "llvm-config – Print LLVM compilation options"
---

<p>llvm-config – Print LLVM compilation options</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-config option [components…]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-config</b> makes it easier to build applications that use LLVM. It can print the compiler flags, linker flags and object libraries needed to link against LLVM.</p> <h2>EXAMPLES</h2>
<p>To link against the JIT:</p> 
<pre>g++ `llvm-config --cxxflags` -o HowToUseJIT.o -c HowToUseJIT.cpp
g++ `llvm-config --ldflags` -o HowToUseJIT HowToUseJIT.o \
    `llvm-config --libs engine bcreader scalaropts`
</pre>
<h2>OPTIONS</h2>
<p><b>–assertion-mode</b></p> <p>Print the assertion mode used when LLVM was built (ON or OFF).</p><p><b>–bindir</b></p> <p>Print the installation directory for LLVM binaries.</p><p><b>–build-mode</b></p> <p>Print the build mode used when LLVM was built (e.g. Debug or Release).</p><p><b>–build-system</b></p> <p>Print the build system used to build LLVM (e.g. <i>cmake</i> or <i>gn</i>).</p><p><b>–cflags</b></p> <p>Print the C compiler flags needed to use LLVM headers.</p><p><b>–cmakedir</b></p> <p>Print the installation directory for LLVM CMake modules.</p><p><b>–components</b></p> <p>Print all valid component names.</p><p><b>–cppflags</b></p> <p>Print the C preprocessor flags needed to use LLVM headers.</p><p><b>–cxxflags</b></p> <p>Print the C++ compiler flags needed to use LLVM headers.</p><p><b>–has-rtti</b></p> <p>Print whether or not LLVM was built with rtti (YES or NO).</p><p><b>–help</b></p> <p>Print a summary of <b>llvm-config</b> arguments.</p><p><b>–host-target</b></p> <p>Print the target triple used to configure LLVM.</p><p><b>–ignore-libllvm</b></p> <p>Ignore libLLVM and link component libraries instead.</p><p><b>–includedir</b></p> <p>Print the installation directory for LLVM headers.</p><p><b>–ldflags</b></p> <p>Print the flags needed to link against LLVM libraries.</p><p><b>–libdir</b></p> <p>Print the installation directory for LLVM libraries.</p><p><b>–libfiles</b></p> <p>Similar to <b>–libs</b>, but print the full path to each library file. This is useful when creating makefile dependencies, to ensure that a tool is relinked if any library it uses changes.</p><p><b>–libnames</b></p> <p>Similar to <b>–libs</b>, but prints the bare filenames of the libraries without <b>-l</b> or pathnames. Useful for linking against a not-yet-installed copy of LLVM.</p><p><b>–libs</b></p> <p>Print all the libraries needed to link against the specified LLVM <i>components</i>, including any dependencies.</p><p><b>–link-shared</b></p> <p>Link the components as shared libraries.</p><p><b>–link-static</b></p> <p>Link the component libraries statically.</p><p><b>–obj-root</b></p> <p>Print the object root used to build LLVM.</p><p><b>–prefix</b></p> <p>Print the installation prefix for LLVM.</p><p><b>–quote-paths</b></p> <p>Quote and escape paths when needed, most notably when a quote, space, backslash or dollar sign characters are present in the path.</p><p><b>–shared-mode</b></p> <p>Print how the provided components can be collectively linked (<i>shared</i> or <i>static</i>).</p><p><b>–system-libs</b></p> <p>Print all the system libraries needed to link against the specified LLVM <i>components</i>, including any dependencies.</p><p><b>–targets-built</b></p> <p>Print the component names for all targets supported by this copy of LLVM.</p><p><b>–version</b></p> <p>Print the version number of LLVM.</p><h2>COMPONENTS</h2>
<p>To print a list of all available components, run <b>llvm-config</b> <b>–components</b>. In most cases, components correspond directly to LLVM libraries. Useful “virtual” components include:</p>
<p><b>all</b></p> <p>Includes all LLVM libraries. The default if no components are specified.</p><p><b>backend</b></p> <p>Includes either a native backend or the C backend.</p><p><b>engine</b></p> <p>Includes either a native JIT or the bitcode interpreter.</p><h2>EXIT STATUS</h2>
<p>If <b>llvm-config</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
