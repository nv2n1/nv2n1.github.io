---
title: "cmake-buildsystem(7)"
name: "cmake-buildsystem"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-buildsystem/"
description: "cmake-buildsystem – CMake Buildsystem Reference"
---

<p>cmake-buildsystem – CMake Buildsystem Reference</p> <h2>INTRODUCTION</h2>
<p>A CMake-based buildsystem is organized as a set of high-level logical targets. Each target corresponds to an executable or library, or is a custom target containing custom commands. Dependencies between the targets are expressed in the buildsystem to determine the build order and the rules for regeneration in response to change.</p> <h2>BINARY TARGETS</h2>
<p>Executables and libraries are defined using the <b>add_executable()</b> &lt;#command:add_executable&gt; and <b>add_library()</b> &lt;#command:add_library&gt; commands. The resulting binary files have appropriate <b>PREFIX</b> &lt;#prop_tgt:PREFIX&gt;, <b>SUFFIX</b> &lt;#prop_tgt:SUFFIX&gt; and extensions for the platform targeted. Dependencies between binary targets are expressed using the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command:</p> 
<pre>add_library(archive archive.cpp zip.cpp lzma.cpp)
add_executable(zipapp zipapp.cpp)
target_link_libraries(zipapp archive)
</pre>
<p><b>archive</b> is defined as a <b>STATIC</b> library -- an archive containing objects compiled from <b>archive.cpp</b>, <b>zip.cpp</b>, and <b>lzma.cpp</b>. <b>zipapp</b> is defined as an executable formed by compiling and linking <b>zipapp.cpp</b>. When linking the <b>zipapp</b> executable, the <b>archive</b> static library is linked in.</p> <h3>Executables</h3>
<p>Executables are binaries created by linking object files together, one of which contains a program entry point, e.g., <b>main</b>.</p>
<p>The <b>add_executable()</b> &lt;#command:add_executable&gt; command defines an executable target:</p> 
<pre>add_executable(mytool mytool.cpp)
</pre>
<p>CMake generates build rules to compile the source files into object files and link them into an executable.</p>
<p>Link dependencies of executables may be specified using the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command. Linkers start with the object files compiled from the executable's own source files, and then resolve remaining symbol dependencies by searching linked libraries.</p>
<p>Commands such as <b>add_custom_command()</b> &lt;#command:add_custom_command&gt;, which generates rules to be run at build time can transparently use an <b>EXECUTABLE</b> &lt;#prop_tgt:TYPE&gt; target as a <b>COMMAND</b> executable. The buildsystem rules will ensure that the executable is built before attempting to run the command.</p> <h3>Static Libraries</h3>
<p>Static libraries are archives of object files. They are produced by an archiver, not a linker. Executables, Shared Libraries, and Module Libraries may link to static libraries as dependencies. Linkers select subsets of object files from static libraries as needed to resolve symbols and link them into consuming binaries. Each binary that links to a static library gets its own copy of the symbols, and the static library itself is not needed at runtime.</p>
<p>The <b>add_library()</b> &lt;#command:add_library&gt; command defines a static library target when called with the <b>STATIC</b> library type:</p> 
<pre>add_library(archive STATIC archive.cpp zip.cpp lzma.cpp)
</pre>
<p>or, when the <b>BUILD_SHARED_LIBS</b> &lt;#variable:BUILD_SHARED_LIBS&gt; variable is false, with no type:</p> 
<pre>add_library(archive archive.cpp zip.cpp lzma.cpp)
</pre>
<p>CMake generates build rules to compile the source files into object files and archive them into a static library.</p>
<p>Link dependencies of static libraries may be specified using the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command. Since static libraries are archives rather than linked binaries, object files from their link dependencies are not included in the libraries themselves (except for Object Libraries specified as <i>direct</i> link dependencies). Instead, CMake records static libraries' link dependencies for transitive use when linking consuming binaries.</p> <h3>Shared Libraries</h3>
<p>Shared libraries are binaries created by linking object files together. Executables, other shared libraries, and Module Libraries may link to shared libraries as dependencies. Linkers record references to shared libraries in consuming binaries. At runtime, a dynamic loader searches for referenced shared libraries on disk and loads their symbols.</p>
<p>The <b>add_library()</b> &lt;#command:add_library&gt; command defines a shared library target when called with the <b>SHARED</b> library type:</p> 
<pre>add_library(archive SHARED archive.cpp zip.cpp lzma.cpp)
</pre>
<p>or, when the <b>BUILD_SHARED_LIBS</b> &lt;#variable:BUILD_SHARED_LIBS&gt; variable is true, with no type:</p> 
<pre>add_library(archive archive.cpp zip.cpp lzma.cpp)
</pre>
<p>CMake generates build rules to compile the source files into object files and link them into a shared library.</p>
<p>Link dependencies of shared libraries may be specified using the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command. Linkers start with the object files compiled from the shared library's own source files, and then resolve remaining symbol dependencies by searching linked libraries.</p>
<p><b>Note:</b></p> <p>CMake expects shared libraries to export at least one symbol. If a library does not export any unmanaged symbols, e.g., a Windows resource DLL or C++/CLI DLL, make it a Module Library instead.</p><h3>Apple Frameworks</h3>
<p>Shared Libraries and Static Libraries may be marked with the <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; target property to create a macOS or iOS Framework. A library with the <b>FRAMEWORK</b> target property should also set the <b>FRAMEWORK_VERSION</b> &lt;#prop_tgt:FRAMEWORK_VERSION&gt; target property. This property is typically set to the value of &quot;A&quot; by macOS conventions. The <b>MACOSX_FRAMEWORK_IDENTIFIER</b> sets the <b>CFBundleIdentifier</b> key and it uniquely identifies the bundle.</p> 
<pre>add_library(MyFramework SHARED MyFramework.cpp)
set_target_properties(MyFramework PROPERTIES
  FRAMEWORK TRUE
  FRAMEWORK_VERSION A # Version &quot;A&quot; is macOS convention
  MACOSX_FRAMEWORK_IDENTIFIER org.cmake.MyFramework
)
</pre>
<h3>Module Libraries</h3>
<p>Module libraries are binaries created by linking object files together. Unlike Shared Libraries, module libraries may not be linked by other binaries as dependencies -- do not name them in the right-hand side of the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command. Instead, module libraries are plugins that an application can dynamically load on-demand at runtime, e.g., by <b>dlopen</b>.</p>
<p>The <b>add_library()</b> &lt;#command:add_library&gt; command defines a module library target when called with the <b>MODULE</b> library type:</p> 
<pre>add_library(archivePlugin MODULE 7z.cpp)
</pre>
<p>CMake generates build rules to compile the source files into object files and link them into a module library.</p>
<p>Link dependencies of module libraries may be specified using the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command. Linkers start with the object files compiled from the module library's own source files, and then resolve remaining symbol dependencies by searching linked libraries.</p> <h3>Object Libraries</h3>
<p>Object libraries are collections of object files created by compiling source files without any archiving or linking. The object files may be used when linking Executables, Shared Libraries, and Module Libraries, or when archiving Static Libraries.</p>
<p>The <b>add_library()</b> &lt;#command:add_library&gt; command defines an object library target when called with the <b>OBJECT</b> library type:</p> 
<pre>add_library(archiveObjs OBJECT archive.cpp zip.cpp lzma.cpp)
</pre>
<p>CMake generates build rules to compile the source files into object files.</p>
<p>Other targets may specify the object files as source inputs by using the <b>generator expression</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; syntax <b>$&lt;TARGET_OBJECTS:name&gt;</b> &lt;#genex:TARGET_OBJECTS&gt;:</p> 
<pre>add_library(archiveExtras STATIC $&lt;TARGET_OBJECTS:archiveObjs&gt; extras.cpp)
add_executable(test_exe $&lt;TARGET_OBJECTS:archiveObjs&gt; test.cpp)
</pre>
<p>The consuming targets are linked (or archived) using object files both from their own sources and from the named object libraries.</p>
<p>Alternatively, object libraries may be specified as link dependencies of other targets:</p> 
<pre>add_library(archiveExtras STATIC extras.cpp)
target_link_libraries(archiveExtras PUBLIC archiveObjs)
add_executable(test_exe test.cpp)
target_link_libraries(test_exe archiveObjs)
</pre>
<p>The consuming targets are linked (or archived) using object files both from their own sources and from object libraries specified as <i>direct</i> link dependencies by <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;. See Linking Object Libraries &lt;#linking-object-libraries&gt;.</p>
<p>Object libraries may not be used as the <b>TARGET</b> in a use of the <b>add_custom_command(TARGET)</b> &lt;#target&gt; command signature. However, the list of objects can be used by <b>add_custom_command(OUTPUT)</b> &lt;#output&gt; or <b>file(GENERATE)</b> &lt;#generate&gt; by using <b>$&lt;TARGET_OBJECTS:objlib&gt;</b>.</p> <h2>BUILD SPECIFICATION AND USAGE REQUIREMENTS</h2>
<p>Targets build according to their own build specification in combination with usage requirements propagated from their link dependencies. Both may be specified using target-specific commands.</p>
<p>For example:</p> 
<pre>add_library(archive SHARED archive.cpp zip.cpp)
if (LZMA_FOUND)
  # Add a source implementing support for lzma.
  target_sources(archive PRIVATE lzma.cpp)
  # Compile the 'archive' library sources with '-DBUILDING_WITH_LZMA'.
  target_compile_definitions(archive PRIVATE BUILDING_WITH_LZMA)
endif()
target_compile_definitions(archive INTERFACE USING_ARCHIVE_LIB)
add_executable(consumer consumer.cpp)
# Link 'consumer' to 'archive'.  This also consumes its usage requirements,
# so 'consumer.cpp' is compiled with '-DUSING_ARCHIVE_LIB'.
target_link_libraries(consumer archive)
</pre>
<h3>Target Commands</h3>
<p>Target-specific commands populate the build specification of Binary Targets and usage requirements of Binary Targets, Interface Libraries, and Imported Targets.</p>
<p>Invocations must specify scope keywords, each affecting the visibility of arguments following it. The scopes are:</p> <dl> 
<dt><b><b>PUBLIC</b></b></dt> 
<dd>Populates both properties for building and properties for using a target.</dd> 
<dt><b><b>PRIVATE</b></b></dt> 
<dd>Populates only properties for building a target.</dd> 
<dt><b><b>INTERFACE</b></b></dt> 
<dd>Populates only properties for using a target.</dd>
</dl><p>The commands are:</p> <dl> 
<dt><b><b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;</b></dt> 
<dd>Populates the <b>COMPILE_DEFINITIONS</b> &lt;#prop_tgt:COMPILE_DEFINITIONS&gt; build specification and <b>INTERFACE_COMPILE_DEFINITIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_DEFINITIONS&gt; usage requirement properties. <p>For example, the call</p> </dd>
</dl> 
<pre>target_compile_definitions(archive
  PRIVATE   BUILDING_WITH_LZMA
  INTERFACE USING_ARCHIVE_LIB
)
</pre>
<p>appends <b>BUILDING_WITH_LZMA</b> to the target's <b>COMPILE_DEFINITIONS</b> property and appends <b>USING_ARCHIVE_LIB</b> to the target's <b>INTERFACE_COMPILE_DEFINITIONS</b> property.</p>
<dl> 
<dt><b><b>target_compile_options()</b> &lt;#command:target_compile_options&gt;</b></dt> 
<dd>Populates the <b>COMPILE_OPTIONS</b> &lt;#prop_tgt:COMPILE_OPTIONS&gt; build specification and <b>INTERFACE_COMPILE_OPTIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_OPTIONS&gt; usage requirement properties.</dd> 
<dt><b><b>target_compile_features()</b> &lt;#command:target_compile_features&gt;</b></dt> 
<dd>Added in version 3.1.  <p>Populates the <b>COMPILE_FEATURES</b> &lt;#prop_tgt:COMPILE_FEATURES&gt; build specification and <b>INTERFACE_COMPILE_FEATURES</b> &lt;#prop_tgt:INTERFACE_COMPILE_FEATURES&gt; usage requirement properties.</p> </dd> 
<dt><b><b>target_include_directories()</b> &lt;#command:target_include_directories&gt;</b></dt> 
<dd>Populates the <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt; build specification and <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; usage requirement properties. With the <b>SYSTEM</b> option, it also populates the <b>INTERFACE_SYSTEM_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_SYSTEM_INCLUDE_DIRECTORIES&gt; usage requirement. <p>For convenience, the <b>CMAKE_INCLUDE_CURRENT_DIR</b> &lt;#variable:CMAKE_INCLUDE_CURRENT_DIR&gt; variable may be enabled to add the source directory and corresponding build directory as <b>INCLUDE_DIRECTORIES</b> on all targets. Similarly, the <b>CMAKE_INCLUDE_CURRENT_DIR_IN_INTERFACE</b> &lt;#variable:CMAKE_INCLUDE_CURRENT_DIR_IN_INTERFACE&gt; variable may be enabled to add them as <b>INTERFACE_INCLUDE_DIRECTORIES</b> on all targets.</p> </dd> 
<dt><b><b>target_sources()</b> &lt;#command:target_sources&gt;</b></dt> 
<dd>Added in version 3.1.  <p>Populates the <b>SOURCES</b> &lt;#prop_tgt:SOURCES&gt; build specification and <b>INTERFACE_SOURCES</b> &lt;#prop_tgt:INTERFACE_SOURCES&gt; usage requirement properties.</p> <p>It also supports specifying File Sets &lt;#file-sets&gt;, which can add C++ module sources and headers not listed in the <b>SOURCES</b> and <b>INTERFACE_SOURCES</b> properties. File sets may also populate the <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt; build specification and <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; usage requirement properties with the include directories containing the headers.</p> </dd> 
<dt><b><b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt;</b></dt> 
<dd>Added in version 3.16.  <p>Populates the <b>PRECOMPILE_HEADERS</b> &lt;#prop_tgt:PRECOMPILE_HEADERS&gt; build specification and <b>INTERFACE_PRECOMPILE_HEADERS</b> &lt;#prop_tgt:INTERFACE_PRECOMPILE_HEADERS&gt; usage requirement properties.</p> </dd> 
<dt><b><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</b></dt> 
<dd>Populates the <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt; build specification and <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; usage requirement properties. <p>This is the primary mechanism by which link dependencies and their usage requirements are transitively propagated to affect compilation and linking of a target.</p> </dd> 
<dt><b><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Populates the <b>LINK_DIRECTORIES</b> &lt;#prop_tgt:LINK_DIRECTORIES&gt; build specification and <b>INTERFACE_LINK_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_LINK_DIRECTORIES&gt; usage requirement properties.</p> </dd> 
<dt><b><b>target_link_options()</b> &lt;#command:target_link_options&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Populates the <b>LINK_OPTIONS</b> &lt;#prop_tgt:LINK_OPTIONS&gt; build specification and <b>INTERFACE_LINK_OPTIONS</b> &lt;#prop_tgt:INTERFACE_LINK_OPTIONS&gt; usage requirement properties.</p> </dd>
</dl><h3>Target Build Specification</h3>
<p>The build specification of Binary Targets is represented by target properties. For each of the following compile and link properties, compilation and linking of the target is affected both by its own value and by the corresponding usage requirement property, named with an <b>INTERFACE_</b> prefix, collected from the transitive closure of link dependencies.</p> <h3>Target Compile Properties</h3>
<p>These represent the build specification for compiling a target.</p> <dl> 
<dt><b><b>COMPILE_DEFINITIONS</b> &lt;#prop_tgt:COMPILE_DEFINITIONS&gt;</b></dt> 
<dd>List of compile definitions for compiling sources in the target. These are passed to the compiler with <b>-D</b> flags, or equivalent, in an unspecified order. <p>When compiling sources of a <b>SHARED</b> library, a <b>MODULE</b> library, or an <b>EXECUTABLE</b> with <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; enabled, CMake automatically defines a target-specific preprocessor symbol. By default the definition is of the form <b>&lt;target&gt;_EXPORTS</b>, but it can be overridden by the <b>DEFINE_SYMBOL</b> &lt;#prop_tgt:DEFINE_SYMBOL&gt; target property. This allows headers to detect whether they are included from inside their implementation sources, and to correctly set up export/import annotations or visibility of symbols.</p> </dd> 
<dt><b><b>COMPILE_OPTIONS</b> &lt;#prop_tgt:COMPILE_OPTIONS&gt;</b></dt> 
<dd>List of compile options for compiling sources in the target. These are passed to the compiler as flags, in the order of appearance. <p>Compile options are automatically escaped for the shell.</p> <p>Some compile options are best specified via dedicated settings, such as the <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; target property.</p> </dd> 
<dt><b><b>COMPILE_FEATURES</b> &lt;#prop_tgt:COMPILE_FEATURES&gt;</b></dt> 
<dd>Added in version 3.1.  <p>List of <b>compile features</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; needed for compiling sources in the target. Typically these ensure the target's sources are compiled using a sufficient language standard level.</p> </dd> 
<dt><b><b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt;</b></dt> 
<dd>List of include directories for compiling sources in the target. These are passed to the compiler with <b>-I</b> or <b>-isystem</b> flags, or equivalent, in the order of appearance. <p>For convenience, the <b>CMAKE_INCLUDE_CURRENT_DIR</b> &lt;#variable:CMAKE_INCLUDE_CURRENT_DIR&gt; variable may be enabled to add the source directory and corresponding build directory as <b>INCLUDE_DIRECTORIES</b> on all targets.</p> </dd> 
<dt><b><b>SOURCES</b> &lt;#prop_tgt:SOURCES&gt;</b></dt> 
<dd>List of source files associated with the target. This includes sources specified when the target was created by the <b>add_executable()</b> &lt;#command:add_executable&gt;, <b>add_library()</b> &lt;#command:add_library&gt;, or <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; command. It also includes sources added by the <b>target_sources()</b> &lt;#command:target_sources&gt; command, but does not include File Sets &lt;#file-sets&gt;.</dd> 
<dt><b><b>PRECOMPILE_HEADERS</b> &lt;#prop_tgt:PRECOMPILE_HEADERS&gt;</b></dt> 
<dd>Added in version 3.16.  <p>List of header files to precompile and include when compiling sources in the target.</p> </dd> 
<dt><b><b>AUTOMOC_MACRO_NAMES</b> &lt;#prop_tgt:AUTOMOC_MACRO_NAMES&gt;</b></dt> 
<dd>Added in version 3.10.  <p>List of macro names used by <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; to determine if a C++ source in the target needs to be processed by <b>moc</b>.</p> </dd> 
<dt><b><b>AUTOUIC_OPTIONS</b> &lt;#prop_tgt:AUTOUIC_OPTIONS&gt;</b></dt> 
<dd>Added in version 3.0.  <p>List of options used by <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; when invoking <b>uic</b> for the target.</p> </dd>
</dl><h3>Target Link Properties</h3>
<p>These represent the build specification for linking a target.</p> <dl> 
<dt><b><b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt;</b></dt> 
<dd>List of link libraries for linking the target, if it is an executable, shared library, or module library. Entries for Static Libraries and Shared Libraries are passed to the linker either via paths to their link artifacts, or with <b>-l</b> flags or equivalent. Entries for Object Libraries are passed to the linker via paths to their object files. <p>Additionally, for compiling and linking the target itself, usage requirements are propagated from <b>LINK_LIBRARIES</b> entries naming Static Libraries, Shared Libraries, Interface Libraries, Object Libraries, and Imported Targets, collected over the transitive closure of their <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; properties.</p> </dd> 
<dt><b><b>LINK_DIRECTORIES</b> &lt;#prop_tgt:LINK_DIRECTORIES&gt;</b></dt> 
<dd>Added in version 3.13.  <p>List of link directories for linking the target, if it is an executable, shared library, or module library. The directories are passed to the linker with <b>-L</b> flags, or equivalent.</p> </dd> 
<dt><b><b>LINK_OPTIONS</b> &lt;#prop_tgt:LINK_OPTIONS&gt;</b></dt> 
<dd>Added in version 3.13.  <p>List of link options for linking the target, if it is an executable, shared library, or module library. The options are passed to the linker as flags, in the order of appearance.</p> <p>Link options are automatically escaped for the shell.</p> </dd> 
<dt><b><b>LINK_DEPENDS</b> &lt;#prop_tgt:LINK_DEPENDS&gt;</b></dt> 
<dd>List of files on which linking the target depends, if it is an executable, shared library, or module library. For example, linker scripts specified via <b>LINK_OPTIONS</b> &lt;#prop_tgt:LINK_OPTIONS&gt; may be listed here such that changing them causes binaries to be linked again.</dd>
</dl><h3>Target Usage Requirements</h3>
<p>The <i>usage requirements</i> of a target are settings that propagate to consumers, which link to the target via <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;, in order to correctly compile and link with it. They are represented by transitive compile and link properties.</p>
<p>Note that usage requirements are not designed as a way to make downstreams use particular <b>COMPILE_OPTIONS</b> &lt;#prop_tgt:COMPILE_OPTIONS&gt;, <b>COMPILE_DEFINITIONS</b> &lt;#prop_tgt:COMPILE_DEFINITIONS&gt;, etc. for convenience only. The contents of the properties must be <b>requirements</b>, not merely recommendations.</p>
<p>See the Creating Relocatable Packages &lt;#creating-relocatable-packages&gt; section of the <b><a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)&gt; manual for discussion of additional care that must be taken when specifying usage requirements while creating packages for redistribution.</p>
<p>The usage requirements of a target can transitively propagate to the dependents. The <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command has <b>PRIVATE</b>, <b>INTERFACE</b> and <b>PUBLIC</b> keywords to control the propagation.</p> 
<pre>add_library(archive archive.cpp)
target_compile_definitions(archive INTERFACE USING_ARCHIVE_LIB)
add_library(serialization serialization.cpp)
target_compile_definitions(serialization INTERFACE USING_SERIALIZATION_LIB)
add_library(archiveExtras extras.cpp)
target_link_libraries(archiveExtras PUBLIC archive)
target_link_libraries(archiveExtras PRIVATE serialization)
# archiveExtras is compiled with -DUSING_ARCHIVE_LIB
# and -DUSING_SERIALIZATION_LIB
add_executable(consumer consumer.cpp)
# consumer is compiled with -DUSING_ARCHIVE_LIB
target_link_libraries(consumer archiveExtras)
</pre>
<p>Because the <b>archive</b> is a <b>PUBLIC</b> dependency of <b>archiveExtras</b>, the usage requirements of it are propagated to <b>consumer</b> too.</p>
<p>Because <b>serialization</b> is a <b>PRIVATE</b> dependency of <b>archiveExtras</b>, the usage requirements of it are not propagated to <b>consumer</b>.</p>
<p>Generally, a dependency should be specified in a use of <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; with the <b>PRIVATE</b> keyword if it is used by only the implementation of a library, and not in the header files. If a dependency is additionally used in the header files of a library (e.g. for class inheritance), then it should be specified as a <b>PUBLIC</b> dependency. A dependency which is not used by the implementation of a library, but only by its headers should be specified as an <b>INTERFACE</b> dependency. The <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command may be invoked with multiple uses of each keyword:</p> 
<pre>target_link_libraries(archiveExtras
  PUBLIC archive
  PRIVATE serialization
)
</pre>
<p>Usage requirements are propagated by reading the <b>INTERFACE_</b> variants of target properties from dependencies and appending the values to the non-<b>INTERFACE_</b> variants of the operand. For example, the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; of dependencies is read and appended to the <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt; of the operand. In cases where order is relevant and maintained, and the order resulting from the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; calls does not allow correct compilation, use of an appropriate command to set the property directly may update the order.</p>
<p>For example, if the linked libraries for a target must be specified in the order <b>lib1</b> <b>lib2</b> <b>lib3</b> , but the include directories must be specified in the order <b>lib3</b> <b>lib1</b> <b>lib2</b>:</p> 
<pre>target_link_libraries(myExe lib1 lib2 lib3)
target_include_directories(myExe
  PRIVATE $&lt;TARGET_PROPERTY:lib3,INTERFACE_INCLUDE_DIRECTORIES&gt;)
</pre>
<p>Note that care must be taken when specifying usage requirements for targets which will be exported for installation using the <b>install(EXPORT)</b> &lt;#export&gt; command. See Creating Packages &lt;#creating-packages&gt; for more.</p> <h3>Transitive Compile Properties</h3>
<p>These represent usage requirements for compiling consumers.</p> <dl> 
<dt><b><b>INTERFACE_COMPILE_DEFINITIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_DEFINITIONS&gt;</b></dt> 
<dd>List of compile definitions for compiling sources in the target's consumers. Typically these are used by the target's header files.</dd> 
<dt><b><b>INTERFACE_COMPILE_OPTIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_OPTIONS&gt;</b></dt> 
<dd>List of compile options for compiling sources in the target's consumers.</dd> 
<dt><b><b>INTERFACE_COMPILE_FEATURES</b> &lt;#prop_tgt:INTERFACE_COMPILE_FEATURES&gt;</b></dt> 
<dd>Added in version 3.1.  <p>List of <b>compile features</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; needed for compiling sources in the target's consumers. Typically these ensure the target's header files are processed when compiling consumers using a sufficient language standard level.</p> </dd> 
<dt><b><b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt;</b></dt> 
<dd>List of include directories for compiling sources in the target's consumers. Typically these are the locations of the target's header files.</dd> 
<dt><b><b>INTERFACE_SYSTEM_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_SYSTEM_INCLUDE_DIRECTORIES&gt;</b></dt> 
<dd>List of directories that, when specified as include directories, e.g., by <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt; or <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt;, should be treated as &quot;system&quot; include directories when compiling sources in the target's consumers.</dd> 
<dt><b><b>INTERFACE_SOURCES</b> &lt;#prop_tgt:INTERFACE_SOURCES&gt;</b></dt> 
<dd>List of source files to associate with the target's consumers.</dd> 
<dt><b><b>INTERFACE_PRECOMPILE_HEADERS</b> &lt;#prop_tgt:INTERFACE_PRECOMPILE_HEADERS&gt;</b></dt> 
<dd>Added in version 3.16.  <p>List of header files to precompile and include when compiling sources in the target's consumers.</p> </dd> 
<dt><b><b>INTERFACE_AUTOMOC_MACRO_NAMES</b> &lt;#prop_tgt:INTERFACE_AUTOMOC_MACRO_NAMES&gt;</b></dt> 
<dd>Added in version 3.27.  <p>List of macro names used by <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; to determine if a C++ source in the target's consumers needs to be processed by <b>moc</b>.</p> </dd> 
<dt><b><b>INTERFACE_AUTOUIC_OPTIONS</b> &lt;#prop_tgt:INTERFACE_AUTOUIC_OPTIONS&gt;</b></dt> 
<dd>Added in version 3.0.  <p>List of options used by <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; when invoking <b>uic</b> for the target's consumers.</p> </dd>
</dl><h3>Transitive Link Properties</h3>
<p>These represent usage requirements for linking consumers.</p> <dl> 
<dt><b><b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;</b></dt> 
<dd>List of link libraries for linking the target's consumers, for those that are executables, shared libraries, or module libraries. These are the transitive dependencies of the target. <p>Additionally, for compiling and linking the target's consumers, usage requirements are collected from the transitive closure of <b>INTERFACE_LINK_LIBRARIES</b> entries naming Static Libraries, Shared Libraries, Interface Libraries, Object Libraries, and Imported Targets,</p> </dd> 
<dt><b><b>INTERFACE_LINK_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_LINK_DIRECTORIES&gt;</b></dt> 
<dd>Added in version 3.13.  <p>List of link directories for linking the target's consumers, for those that are executables, shared libraries, or module libraries.</p> </dd> 
<dt><b><b>INTERFACE_LINK_OPTIONS</b> &lt;#prop_tgt:INTERFACE_LINK_OPTIONS&gt;</b></dt> 
<dd>Added in version 3.13.  <p>List of link options for linking the target's consumers, for those that are executables, shared libraries, or module libraries.</p> </dd> 
<dt><b><b>INTERFACE_LINK_DEPENDS</b> &lt;#prop_tgt:INTERFACE_LINK_DEPENDS&gt;</b></dt> 
<dd>Added in version 3.13.  <p>List of files on which linking the target's consumers depends, for those that are executables, shared libraries, or module libraries.</p> </dd>
</dl><h3>Custom Transitive Properties</h3>
<p>Added in version 3.30.</p>

<p>The <b>TARGET_PROPERTY</b> &lt;#genex:TARGET_PROPERTY&gt; generator expression evaluates the above build specification and usage requirement properties as builtin transitive properties. It also supports custom transitive properties defined by the <b>TRANSITIVE_COMPILE_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_COMPILE_PROPERTIES&gt; and <b>TRANSITIVE_LINK_PROPERTIES</b> &lt;#prop_tgt:TRANSITIVE_LINK_PROPERTIES&gt; properties on the target and its link dependencies.</p>
<p>For example:</p> 
<pre>add_library(example INTERFACE)
set_target_properties(example PROPERTIES
  TRANSITIVE_COMPILE_PROPERTIES &quot;CUSTOM_C&quot;
  TRANSITIVE_LINK_PROPERTIES    &quot;CUSTOM_L&quot;
  INTERFACE_CUSTOM_C &quot;EXAMPLE_CUSTOM_C&quot;
  INTERFACE_CUSTOM_L &quot;EXAMPLE_CUSTOM_L&quot;
  )
add_library(mylib STATIC mylib.c)
target_link_libraries(mylib PRIVATE example)
set_target_properties(mylib PROPERTIES
  CUSTOM_C           &quot;MYLIB_PRIVATE_CUSTOM_C&quot;
  CUSTOM_L           &quot;MYLIB_PRIVATE_CUSTOM_L&quot;
  INTERFACE_CUSTOM_C &quot;MYLIB_IFACE_CUSTOM_C&quot;
  INTERFACE_CUSTOM_L &quot;MYLIB_IFACE_CUSTOM_L&quot;
  )
add_executable(myexe myexe.c)
target_link_libraries(myexe PRIVATE mylib)
set_target_properties(myexe PROPERTIES
  CUSTOM_C &quot;MYEXE_CUSTOM_C&quot;
  CUSTOM_L &quot;MYEXE_CUSTOM_L&quot;
  )
add_custom_target(print ALL VERBATIM
  COMMAND ${CMAKE_COMMAND} -E echo
    # Prints &quot;MYLIB_PRIVATE_CUSTOM_C;EXAMPLE_CUSTOM_C&quot;
    &quot;$&lt;TARGET_PROPERTY:mylib,CUSTOM_C&gt;&quot;
    # Prints &quot;MYLIB_PRIVATE_CUSTOM_L;EXAMPLE_CUSTOM_L&quot;
    &quot;$&lt;TARGET_PROPERTY:mylib,CUSTOM_L&gt;&quot;
    # Prints &quot;MYEXE_CUSTOM_C&quot;
    &quot;$&lt;TARGET_PROPERTY:myexe,CUSTOM_C&gt;&quot;
    # Prints &quot;MYEXE_CUSTOM_L;MYLIB_IFACE_CUSTOM_L;EXAMPLE_CUSTOM_L&quot;
    &quot;$&lt;TARGET_PROPERTY:myexe,CUSTOM_L&gt;&quot;
  )
</pre>
<h3>Compatible Interface Properties</h3>
<p>Some target properties are required to be compatible between a target and the interface of each dependency. For example, the <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; target property may specify a boolean value of whether a target should be compiled as position-independent-code, which has platform-specific consequences. A target may also specify the usage requirement <b>INTERFACE_POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:INTERFACE_POSITION_INDEPENDENT_CODE&gt; to communicate that consumers must be compiled as position-independent-code.</p> 
<pre>add_executable(exe1 exe1.cpp)
set_property(TARGET exe1 PROPERTY POSITION_INDEPENDENT_CODE ON)
add_library(lib1 SHARED lib1.cpp)
set_property(TARGET lib1 PROPERTY INTERFACE_POSITION_INDEPENDENT_CODE ON)
add_executable(exe2 exe2.cpp)
target_link_libraries(exe2 lib1)
</pre>
<p>Here, both <b>exe1</b> and <b>exe2</b> will be compiled as position-independent-code. <b>lib1</b> will also be compiled as position-independent-code because that is the default setting for <b>SHARED</b> libraries. If dependencies have conflicting, non-compatible requirements <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; issues a diagnostic:</p> 
<pre>add_library(lib1 SHARED lib1.cpp)
set_property(TARGET lib1 PROPERTY INTERFACE_POSITION_INDEPENDENT_CODE ON)
add_library(lib2 SHARED lib2.cpp)
set_property(TARGET lib2 PROPERTY INTERFACE_POSITION_INDEPENDENT_CODE OFF)
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 lib1)
set_property(TARGET exe1 PROPERTY POSITION_INDEPENDENT_CODE OFF)
add_executable(exe2 exe2.cpp)
target_link_libraries(exe2 lib1 lib2)
</pre>
<p>The <b>lib1</b> requirement <b>INTERFACE_POSITION_INDEPENDENT_CODE</b> is not &quot;compatible&quot; with the <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; property of the <b>exe1</b> target. The library requires that consumers are built as position-independent-code, while the executable specifies to not built as position-independent-code, so a diagnostic is issued.</p>
<p>The <b>lib1</b> and <b>lib2</b> requirements are not &quot;compatible&quot;. One of them requires that consumers are built as position-independent-code, while the other requires that consumers are not built as position-independent-code. Because <b>exe2</b> links to both and they are in conflict, a CMake error message is issued:</p> 
<pre>CMake Error: The INTERFACE_POSITION_INDEPENDENT_CODE property of &quot;lib2&quot; does
not agree with the value of POSITION_INDEPENDENT_CODE already determined
for &quot;exe2&quot;.
</pre>
<p>To be &quot;compatible&quot;, the <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; property, if set must be either the same, in a boolean sense, as the <b>INTERFACE_POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:INTERFACE_POSITION_INDEPENDENT_CODE&gt; property of all transitively specified dependencies on which that property is set.</p>
<p>This property of &quot;compatible interface requirement&quot; may be extended to other properties by specifying the property in the content of the <b>COMPATIBLE_INTERFACE_BOOL</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_BOOL&gt; target property. Each specified property must be compatible between the consuming target and the corresponding property with an <b>INTERFACE_</b> prefix from each dependency:</p> 
<pre>add_library(lib1Version2 SHARED lib1_v2.cpp)
set_property(TARGET lib1Version2 PROPERTY INTERFACE_CUSTOM_PROP ON)
set_property(TARGET lib1Version2 APPEND PROPERTY
  COMPATIBLE_INTERFACE_BOOL CUSTOM_PROP
)
add_library(lib1Version3 SHARED lib1_v3.cpp)
set_property(TARGET lib1Version3 PROPERTY INTERFACE_CUSTOM_PROP OFF)
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 lib1Version2) # CUSTOM_PROP will be ON
add_executable(exe2 exe2.cpp)
target_link_libraries(exe2 lib1Version2 lib1Version3) # Diagnostic
</pre>
<p>Non-boolean properties may also participate in &quot;compatible interface&quot; computations. Properties specified in the <b>COMPATIBLE_INTERFACE_STRING</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_STRING&gt; property must be either unspecified or compare to the same string among all transitively specified dependencies. This can be useful to ensure that multiple incompatible versions of a library are not linked together through transitive requirements of a target:</p> 
<pre>add_library(lib1Version2 SHARED lib1_v2.cpp)
set_property(TARGET lib1Version2 PROPERTY INTERFACE_LIB_VERSION 2)
set_property(TARGET lib1Version2 APPEND PROPERTY
  COMPATIBLE_INTERFACE_STRING LIB_VERSION
)
add_library(lib1Version3 SHARED lib1_v3.cpp)
set_property(TARGET lib1Version3 PROPERTY INTERFACE_LIB_VERSION 3)
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 lib1Version2) # LIB_VERSION will be &quot;2&quot;
add_executable(exe2 exe2.cpp)
target_link_libraries(exe2 lib1Version2 lib1Version3) # Diagnostic
</pre>
<p>The <b>COMPATIBLE_INTERFACE_NUMBER_MAX</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_NUMBER_MAX&gt; target property specifies that content will be evaluated numerically and the maximum number among all specified will be calculated:</p> 
<pre>add_library(lib1Version2 SHARED lib1_v2.cpp)
set_property(TARGET lib1Version2 PROPERTY INTERFACE_CONTAINER_SIZE_REQUIRED 200)
set_property(TARGET lib1Version2 APPEND PROPERTY
  COMPATIBLE_INTERFACE_NUMBER_MAX CONTAINER_SIZE_REQUIRED
)
add_library(lib1Version3 SHARED lib1_v3.cpp)
set_property(TARGET lib1Version3 PROPERTY INTERFACE_CONTAINER_SIZE_REQUIRED 1000)
add_executable(exe1 exe1.cpp)
# CONTAINER_SIZE_REQUIRED will be &quot;200&quot;
target_link_libraries(exe1 lib1Version2)
add_executable(exe2 exe2.cpp)
# CONTAINER_SIZE_REQUIRED will be &quot;1000&quot;
target_link_libraries(exe2 lib1Version2 lib1Version3)
</pre>
<p>Similarly, the <b>COMPATIBLE_INTERFACE_NUMBER_MIN</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_NUMBER_MIN&gt; may be used to calculate the numeric minimum value for a property from dependencies.</p>
<p>Each calculated &quot;compatible&quot; property value may be read in the consumer at generate-time using generator expressions.</p>
<p>Note that for each dependee, the set of properties specified in each compatible interface property must not intersect with the set specified in any of the other properties.</p> <h3>Property Origin Debugging</h3>
<p>Because build specifications can be determined by dependencies, the lack of locality of code which creates a target and code which is responsible for setting build specifications may make the code more difficult to reason about. <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; provides a debugging facility to print the origin of the contents of properties which may be determined by dependencies. The properties which can be debugged are listed in the <b>CMAKE_DEBUG_TARGET_PROPERTIES</b> &lt;#variable:CMAKE_DEBUG_TARGET_PROPERTIES&gt; variable documentation:</p> 
<pre>set(CMAKE_DEBUG_TARGET_PROPERTIES
  INCLUDE_DIRECTORIES
  COMPILE_DEFINITIONS
  POSITION_INDEPENDENT_CODE
  CONTAINER_SIZE_REQUIRED
  LIB_VERSION
)
add_executable(exe1 exe1.cpp)
</pre>
<p>In the case of properties listed in <b>COMPATIBLE_INTERFACE_BOOL</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_BOOL&gt; or <b>COMPATIBLE_INTERFACE_STRING</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_STRING&gt;, the debug output shows which target was responsible for setting the property, and which other dependencies also defined the property. In the case of <b>COMPATIBLE_INTERFACE_NUMBER_MAX</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_NUMBER_MAX&gt; and <b>COMPATIBLE_INTERFACE_NUMBER_MIN</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_NUMBER_MIN&gt;, the debug output shows the value of the property from each dependency, and whether the value determines the new extreme.</p> <h3>Build Specification with Generator Expressions</h3>
<p>Build specifications may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; containing content which may be conditional or known only at generate-time. For example, the calculated &quot;compatible&quot; value of a property may be read with the <b>TARGET_PROPERTY</b> expression:</p> 
<pre>add_library(lib1Version2 SHARED lib1_v2.cpp)
set_property(TARGET lib1Version2 PROPERTY
  INTERFACE_CONTAINER_SIZE_REQUIRED 200)
set_property(TARGET lib1Version2 APPEND PROPERTY
  COMPATIBLE_INTERFACE_NUMBER_MAX CONTAINER_SIZE_REQUIRED
)
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 lib1Version2)
target_compile_definitions(exe1 PRIVATE
    CONTAINER_SIZE=$&lt;TARGET_PROPERTY:CONTAINER_SIZE_REQUIRED&gt;
)
</pre>
<p>In this case, the <b>exe1</b> source files will be compiled with <b>-DCONTAINER_SIZE=200</b>.</p>
<p>The unary <b>TARGET_PROPERTY</b> generator expression and the <b>TARGET_POLICY</b> generator expression are evaluated with the consuming target context. This means that a usage requirement specification may be evaluated differently based on the consumer:</p> 
<pre>add_library(lib1 lib1.cpp)
target_compile_definitions(lib1 INTERFACE
  $&lt;$&lt;STREQUAL:$&lt;TARGET_PROPERTY:TYPE&gt;,EXECUTABLE&gt;:LIB1_WITH_EXE&gt;
  $&lt;$&lt;STREQUAL:$&lt;TARGET_PROPERTY:TYPE&gt;,SHARED_LIBRARY&gt;:LIB1_WITH_SHARED_LIB&gt;
  $&lt;$&lt;TARGET_POLICY:CMP0182&gt;:CONSUMER_CMP0182_NEW&gt;
)
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 lib1)
cmake_policy(SET CMP0182 NEW)
add_library(shared_lib shared_lib.cpp)
target_link_libraries(shared_lib lib1)
</pre>
<p>The <b>exe1</b> executable will be compiled with <b>-DLIB1_WITH_EXE</b>, while the <b>shared_lib</b> shared library will be compiled with <b>-DLIB1_WITH_SHARED_LIB</b> and <b>-DCONSUMER_CMP0182_NEW</b>, because policy <b>CMP0182</b> &lt;#policy:CMP0182&gt; is <b>NEW</b> at the point where the <b>shared_lib</b> target is created.</p>
<p>The <b>BUILD_INTERFACE</b> expression wraps requirements which are only used when consumed from a target in the same buildsystem, or when consumed from a target exported to the build directory using the <b>export()</b> &lt;#command:export&gt; command. The <b>INSTALL_INTERFACE</b> expression wraps requirements which are only used when consumed from a target which has been installed and exported with the <b>install(EXPORT)</b> &lt;#export&gt; command:</p> 
<pre>add_library(ClimbingStats climbingstats.cpp)
target_compile_definitions(ClimbingStats INTERFACE
  $&lt;BUILD_INTERFACE:ClimbingStats_FROM_BUILD_LOCATION&gt;
  $&lt;INSTALL_INTERFACE:ClimbingStats_FROM_INSTALLED_LOCATION&gt;
)
install(TARGETS ClimbingStats EXPORT libExport ${InstallArgs})
install(EXPORT libExport NAMESPACE Upstream::
        DESTINATION lib/cmake/ClimbingStats)
export(EXPORT libExport NAMESPACE Upstream::)
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 ClimbingStats)
</pre>
<p>In this case, the <b>exe1</b> executable will be compiled with <b>-DClimbingStats_FROM_BUILD_LOCATION</b>. The exporting commands generate <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets with either the <b>INSTALL_INTERFACE</b> or the <b>BUILD_INTERFACE</b> omitted, and the <b>*_INTERFACE</b> marker stripped away. A separate project consuming the <b>ClimbingStats</b> package would contain:</p> 
<pre>find_package(ClimbingStats REQUIRED)
add_executable(Downstream main.cpp)
target_link_libraries(Downstream Upstream::ClimbingStats)
</pre>
<p>Depending on whether the <b>ClimbingStats</b> package was used from the build location or the install location, the <b>Downstream</b> target would be compiled with either <b>-DClimbingStats_FROM_BUILD_LOCATION</b> or <b>-DClimbingStats_FROM_INSTALL_LOCATION</b>. For more about packages and exporting see the <b><a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)&gt; manual.</p> <h3>Include Directories and Usage Requirements</h3>
<p>Include directories require some special consideration when specified as usage requirements and when used with generator expressions. The <b>target_include_directories()</b> &lt;#command:target_include_directories&gt; command accepts both relative and absolute include directories:</p> 
<pre>add_library(lib1 lib1.cpp)
target_include_directories(lib1 PRIVATE
  /absolute/path
  relative/path
)
</pre>
<p>Relative paths are interpreted relative to the source directory where the command appears. Relative paths are not allowed in the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; of <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets.</p>
<p>In cases where a non-trivial generator expression is used, the <b>INSTALL_PREFIX</b> expression may be used within the argument of an <b>INSTALL_INTERFACE</b> expression. It is a replacement marker which expands to the installation prefix when imported by a consuming project.</p>
<p>Include directories usage requirements commonly differ between the build-tree and the install-tree. The <b>BUILD_INTERFACE</b> and <b>INSTALL_INTERFACE</b> generator expressions can be used to describe separate usage requirements based on the usage location. Relative paths are allowed within the <b>INSTALL_INTERFACE</b> expression and are interpreted relative to the installation prefix. For example:</p> 
<pre>add_library(ClimbingStats climbingstats.cpp)
target_include_directories(ClimbingStats INTERFACE
  $&lt;BUILD_INTERFACE:${CMAKE_CURRENT_BINARY_DIR}/generated&gt;
  $&lt;INSTALL_INTERFACE:/absolute/path&gt;
  $&lt;INSTALL_INTERFACE:relative/path&gt;
  $&lt;INSTALL_INTERFACE:$&lt;INSTALL_PREFIX&gt;/$&lt;CONFIG&gt;/generated&gt;
)
</pre>
<p>Two convenience APIs are provided relating to include directories usage requirements. The <b>CMAKE_INCLUDE_CURRENT_DIR_IN_INTERFACE</b> &lt;#variable:CMAKE_INCLUDE_CURRENT_DIR_IN_INTERFACE&gt; variable may be enabled, with an equivalent effect to:</p> 
<pre>set_property(TARGET tgt APPEND PROPERTY INTERFACE_INCLUDE_DIRECTORIES
  $&lt;BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR};${CMAKE_CURRENT_BINARY_DIR}&gt;
)
</pre>
<p>for each target affected. The convenience for installed targets is an <b>INCLUDES DESTINATION</b> component with the <b>install(TARGETS)</b> &lt;#targets&gt; command:</p> 
<pre>install(TARGETS foo bar bat EXPORT tgts ${dest_args}
  INCLUDES DESTINATION include
)
install(EXPORT tgts ${other_args})
install(FILES ${headers} DESTINATION include)
</pre>
<p>This is equivalent to appending <b>${CMAKE_INSTALL_PREFIX}/include</b> to the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; of each of the installed <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets when generated by <b>install(EXPORT)</b> &lt;#export&gt;.</p>
<p>When the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; of an imported target is consumed, the entries in the property may be treated as system include directories. The effects of that are toolchain-dependent, but one common effect is to omit compiler warnings for headers found in those directories. The <b>SYSTEM</b> &lt;#prop_tgt:SYSTEM&gt; property of the installed target determines this behavior (see the <b>EXPORT_NO_SYSTEM</b> &lt;#prop_tgt:EXPORT_NO_SYSTEM&gt; property for how to modify the installed value for a target). It is also possible to change how consumers interpret the system behavior of consumed imported targets by setting the <b>NO_SYSTEM_FROM_IMPORTED</b> &lt;#prop_tgt:NO_SYSTEM_FROM_IMPORTED&gt; target property on the <i>consumer</i>.</p>
<p>If a binary target is linked transitively to a macOS <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt;, the <b>Headers</b> directory of the framework is also treated as a usage requirement. This has the same effect as passing the framework directory as an include directory.</p> <h3>Link Libraries and Generator Expressions</h3>
<p>Like build specifications, <b>link libraries</b> &lt;#prop_tgt:LINK_LIBRARIES&gt; may be specified with generator expression conditions. However, as consumption of usage requirements is based on collection from linked dependencies, there is an additional limitation that the link dependencies must form a &quot;directed acyclic graph&quot;. That is, if linking to a target is dependent on the value of a target property, that target property may not be dependent on the linked dependencies:</p> 
<pre>add_library(lib1 lib1.cpp)
add_library(lib2 lib2.cpp)
target_link_libraries(lib1 PUBLIC
  $&lt;$&lt;TARGET_PROPERTY:POSITION_INDEPENDENT_CODE&gt;:lib2&gt;
)
add_library(lib3 lib3.cpp)
set_property(TARGET lib3 PROPERTY INTERFACE_POSITION_INDEPENDENT_CODE ON)
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 lib1 lib3)
</pre>
<p>As the value of the <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; property of the <b>exe1</b> target is dependent on the linked libraries (<b>lib3</b>), and the edge of linking <b>exe1</b> is determined by the same <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; property, the dependency graph above contains a cycle. <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; issues an error message.</p> <h3>Output Artifacts</h3>
<p>The buildsystem targets created by the <b>add_library()</b> &lt;#command:add_library&gt; and <b>add_executable()</b> &lt;#command:add_executable&gt; commands create rules to create binary outputs. The exact output location of the binaries can only be determined at generate-time because it can depend on the build-configuration and the link-language of linked dependencies etc. <b>TARGET_FILE</b>, <b>TARGET_LINKER_FILE</b> and related expressions can be used to access the name and location of generated binaries. These expressions do not work for <b>OBJECT</b> libraries however, as there is no single file generated by such libraries which is relevant to the expressions.</p>
<p>There are three kinds of output artifacts that may be build by targets as detailed in the following sections. Their classification differs between DLL platforms and non-DLL platforms. All Windows-based systems including Cygwin are DLL platforms.</p> <h3>Runtime Output Artifacts</h3>
<p>A <i>runtime</i> output artifact of a buildsystem target may be:</p> <ul> <li>The executable file (e.g. <b>.exe</b>) of an executable target created by the <b>add_executable()</b> &lt;#command:add_executable&gt; command.</li> <li>On DLL platforms: the executable file (e.g. <b>.dll</b>) of a shared library target created by the <b>add_library()</b> &lt;#command:add_library&gt; command with the <b>SHARED</b> option.</li>
</ul><p>The <b>RUNTIME_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:RUNTIME_OUTPUT_DIRECTORY&gt; and <b>RUNTIME_OUTPUT_NAME</b> &lt;#prop_tgt:RUNTIME_OUTPUT_NAME&gt; target properties may be used to control runtime output artifact locations and names in the build tree.</p> <h3>Library Output Artifacts</h3>
<p>A <i>library</i> output artifact of a buildsystem target may be:</p> <ul> <li>The loadable module file (e.g. <b>.dll</b> or <b>.so</b>) of a module library target created by the <b>add_library()</b> &lt;#command:add_library&gt; command with the <b>MODULE</b> option.</li> <li>On non-DLL platforms: the shared library file (e.g. <b>.so</b> or <b>.dylib</b>) of a shared library target created by the <b>add_library()</b> &lt;#command:add_library&gt; command with the <b>SHARED</b> option.</li>
</ul><p>The <b>LIBRARY_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:LIBRARY_OUTPUT_DIRECTORY&gt; and <b>LIBRARY_OUTPUT_NAME</b> &lt;#prop_tgt:LIBRARY_OUTPUT_NAME&gt; target properties may be used to control library output artifact locations and names in the build tree.</p> <h3>Archive Output Artifacts</h3>
<p>An <i>archive</i> output artifact of a buildsystem target may be:</p> <ul> <li>The static library file (e.g. <b>.lib</b> or <b>.a</b>) of a static library target created by the <b>add_library()</b> &lt;#command:add_library&gt; command with the <b>STATIC</b> option.</li> <li>On DLL platforms: the import library file (e.g. <b>.lib</b>) of a shared library target created by the <b>add_library()</b> &lt;#command:add_library&gt; command with the <b>SHARED</b> option. This file is only guaranteed to exist if the library exports at least one unmanaged symbol.</li> <li>On DLL platforms: the import library file (e.g. <b>.lib</b>) of an executable target created by the <b>add_executable()</b> &lt;#command:add_executable&gt; command when its <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; target property is set.</li> <li>On AIX: the linker import file (e.g. <b>.imp</b>) of an executable target created by the <b>add_executable()</b> &lt;#command:add_executable&gt; command when its <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; target property is set.</li> <li>On macOS: the linker import file (e.g. <b>.tbd</b>) of a shared library target created by the <b>add_library()</b> &lt;#command:add_library&gt; command with the <b>SHARED</b> option and when its <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; target property is set.</li>
</ul><p>The <b>ARCHIVE_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_DIRECTORY&gt; and <b>ARCHIVE_OUTPUT_NAME</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_NAME&gt; target properties may be used to control archive output artifact locations and names in the build tree.</p> <h3>Directory-Scoped Commands</h3>
<p>The <b>target_include_directories()</b> &lt;#command:target_include_directories&gt;, <b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt; and <b>target_compile_options()</b> &lt;#command:target_compile_options&gt; commands have an effect on only one target at a time. The commands <b>add_compile_definitions()</b> &lt;#command:add_compile_definitions&gt;, <b>add_compile_options()</b> &lt;#command:add_compile_options&gt; and <b>include_directories()</b> &lt;#command:include_directories&gt; have a similar function, but operate at directory scope instead of target scope for convenience.</p> <h2>BUILD CONFIGURATIONS</h2>
<p>Configurations determine specifications for a certain type of build, such as <b>Release</b> or <b>Debug</b>. The way this is specified depends on the type of <b>generator</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt; being used. For single configuration generators like Makefile Generators &lt;#makefile-generators&gt; and <b>Ninja</b> &lt;#generator:Ninja&gt;, the configuration is specified at configure time by the <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; variable. For multi-configuration generators like Visual Studio &lt;#visual-studio-generators&gt;, <b>Xcode</b> &lt;#generator:Xcode&gt;, and <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt;, the configuration is chosen by the user at build time and <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; is ignored. In the multi-configuration case, the set of <i>available</i> configurations is specified at configure time by the <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt; variable, but the actual configuration used cannot be known until the build stage. This difference is often misunderstood, leading to problematic code like the following:</p> 
<pre># WARNING: This is wrong for multi-config generators because they don't use
#          and typically don't even set CMAKE_BUILD_TYPE
string(TOLOWER ${CMAKE_BUILD_TYPE} build_type)
if (build_type STREQUAL debug)
  target_compile_definitions(exe1 PRIVATE DEBUG_BUILD)
endif()
</pre>
<p><b>Generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; should be used instead to handle configuration-specific logic correctly, regardless of the generator used. For example:</p> 
<pre># Works correctly for both single and multi-config generators
target_compile_definitions(exe1 PRIVATE
  $&lt;$&lt;CONFIG:Debug&gt;:DEBUG_BUILD&gt;
)
</pre>
<p>In the presence of <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets, the content of <b>MAP_IMPORTED_CONFIG_DEBUG</b> &lt;#prop_tgt:MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;&gt; is also accounted for by the above <b>$&lt;CONFIG:Debug&gt;</b> &lt;#genex:CONFIG&gt; expression.</p> <h3>Case Sensitivity</h3>
<p><b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; and <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt; are just like other variables in that any string comparisons made with their values will be case-sensitive. The <b>$&lt;CONFIG&gt;</b> &lt;#genex:CONFIG&gt; generator expression also preserves the casing of the configuration as set by the user or CMake defaults. For example:</p> 
<pre># NOTE: Don't use these patterns, they are for illustration purposes only.
set(CMAKE_BUILD_TYPE Debug)
if(CMAKE_BUILD_TYPE STREQUAL DEBUG)
  # ... will never get here, &quot;Debug&quot; != &quot;DEBUG&quot;
endif()
add_custom_target(print_config ALL
  # Prints &quot;Config is Debug&quot; in this single-config case
  COMMAND ${CMAKE_COMMAND} -E echo &quot;Config is $&lt;CONFIG&gt;&quot;
  VERBATIM
)
set(CMAKE_CONFIGURATION_TYPES Debug Release)
if(DEBUG IN_LIST CMAKE_CONFIGURATION_TYPES)
  # ... will never get here, &quot;Debug&quot; != &quot;DEBUG&quot;
endif()
</pre>
<p>In contrast, CMake treats the configuration type case-insensitively when using it internally in places that modify behavior based on the configuration. For example, the <b>$&lt;CONFIG:Debug&gt;</b> &lt;#genex:CONFIG&gt; generator expression will evaluate to 1 for a configuration of not only <b>Debug</b>, but also <b>DEBUG</b>, <b>debug</b> or even <b>DeBuG</b>. Therefore, you can specify configuration types in <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; and <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt; with any mixture of upper and lowercase, although there are strong conventions (see the next section). If you must test the value in string comparisons, always convert the value to upper or lowercase first and adjust the test accordingly.</p> <h3>Default And Custom Configurations</h3>
<p>By default, CMake defines a number of standard configurations:</p> <ul> <li><b>Debug</b></li> <li><b>Release</b></li> <li><b>RelWithDebInfo</b></li> <li><b>MinSizeRel</b></li>
</ul><p>In multi-config generators, the <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt; variable will be populated with (potentially a subset of) the above list by default, unless overridden by the project or user. The actual configuration used is selected by the user at build time.</p>
<p>For single-config generators, the configuration is specified with the <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; variable at configure time and cannot be changed at build time. The default value will often be none of the above standard configurations and will instead be an empty string. A common misunderstanding is that this is the same as <b>Debug</b>, but that is not the case. Users should always explicitly specify the build type instead to avoid this common problem.</p>
<p>The above standard configuration types provide reasonable behavior on most platforms, but they can be extended to provide other types. Each configuration defines a set of compiler and linker flag variables for the language in use. These variables follow the convention <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt;, where <b>&lt;CONFIG&gt;</b> is always the uppercase configuration name. When defining a custom configuration type, make sure these variables are set appropriately, typically as cache variables.</p> <h2>PSEUDO TARGETS</h2>
<p>Some target types do not represent outputs of the buildsystem, but only inputs such as external dependencies, aliases or other non-build artifacts. Pseudo targets are not represented in the generated buildsystem.</p> <h3>Imported Targets</h3>
<p>An <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target represents a pre-existing dependency. Usually such targets are defined by an upstream package and should be treated as immutable. After declaring an <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target one can adjust its target properties by using the customary commands such as <b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;, <b>target_include_directories()</b> &lt;#command:target_include_directories&gt;, <b>target_compile_options()</b> &lt;#command:target_compile_options&gt; or <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; just like with any other regular target.</p>
<p><b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets may have the same usage requirement properties populated as binary targets, such as <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt;, <b>INTERFACE_COMPILE_DEFINITIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_DEFINITIONS&gt;, <b>INTERFACE_COMPILE_OPTIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_OPTIONS&gt;, <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;, and <b>INTERFACE_POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:INTERFACE_POSITION_INDEPENDENT_CODE&gt;.</p>
<p>The <b>LOCATION</b> &lt;#prop_tgt:LOCATION&gt; may also be read from an IMPORTED target, though there is rarely reason to do so. Commands such as <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; can transparently use an <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; <b>EXECUTABLE</b> &lt;#prop_tgt:TYPE&gt; target as a <b>COMMAND</b> executable.</p>
<p>The scope of the definition of an <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target is the directory where it was defined. It may be accessed and used from subdirectories, but not from parent directories or sibling directories. The scope is similar to the scope of a cmake variable.</p>
<p>It is also possible to define a <b>GLOBAL</b> <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target which is accessible globally in the buildsystem.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)&gt; manual for more on creating packages with <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets.</p> <h3>Alias Targets</h3>
<p>An <b>ALIAS</b> target is a name which may be used interchangeably with a binary target name in read-only contexts. A primary use-case for <b>ALIAS</b> targets is for example or unit test executables accompanying a library, which may be part of the same buildsystem or built separately based on user configuration.</p> 
<pre>add_library(lib1 lib1.cpp)
install(TARGETS lib1 EXPORT lib1Export ${dest_args})
install(EXPORT lib1Export NAMESPACE Upstream:: ${other_args})
add_library(Upstream::lib1 ALIAS lib1)
</pre>
<p>In another directory, we can link unconditionally to the <b>Upstream::lib1</b> target, which may be an <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target from a package, or an <b>ALIAS</b> target if built as part of the same buildsystem.</p> 
<pre>if (NOT TARGET Upstream::lib1)
  find_package(lib1 REQUIRED)
endif()
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 Upstream::lib1)
</pre>
<p><b>ALIAS</b> targets are not mutable, installable or exportable. They are entirely local to the buildsystem description. A name can be tested for whether it is an <b>ALIAS</b> name by reading the <b>ALIASED_TARGET</b> &lt;#prop_tgt:ALIASED_TARGET&gt; property from it:</p> 
<pre>get_target_property(_aliased Upstream::lib1 ALIASED_TARGET)
if(_aliased)
  message(STATUS &quot;The name Upstream::lib1 is an ALIAS for ${_aliased}.&quot;)
endif()
</pre>
<h3>Interface Libraries</h3>
<p>An <b>INTERFACE</b> library target does not compile sources and does not produce a library artifact on disk, so it has no <b>LOCATION</b> &lt;#prop_tgt:LOCATION&gt;.</p>
<p>It may specify usage requirements, compatible interface properties, and custom transitive properties. Only the <b>INTERFACE</b> modes of the <b>target_include_directories()</b> &lt;#command:target_include_directories&gt;, <b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;, <b>target_compile_options()</b> &lt;#command:target_compile_options&gt;, <b>target_sources()</b> &lt;#command:target_sources&gt;, and <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; commands may be used with <b>INTERFACE</b> libraries.</p>
<p>Since CMake 3.19, an <b>INTERFACE</b> library target may optionally contain source files. An interface library that contains source files will be included as a build target in the generated buildsystem. It does not compile sources, but may contain custom commands to generate other sources. Additionally, IDEs will show the source files as part of the target for interactive reading and editing.</p>
<p>A primary use-case for <b>INTERFACE</b> libraries is header-only libraries. Since CMake 3.23, header files may be associated with a library by adding them to a header set using the <b>target_sources()</b> &lt;#command:target_sources&gt; command:</p> 
<pre>add_library(Eigen INTERFACE)
target_sources(Eigen PUBLIC
  FILE_SET HEADERS
    BASE_DIRS src
    FILES src/eigen.h src/vector.h src/matrix.h
)
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 Eigen)
</pre>
<p>When we specify the <b>FILE_SET</b> here, the <b>BASE_DIRS</b> we define automatically become include directories in the usage requirements for the target <b>Eigen</b>. The usage requirements from the target are consumed and used when compiling, but have no effect on linking.</p>
<p>Another use-case is to employ an entirely target-focussed design for usage requirements:</p> 
<pre>add_library(pic_on INTERFACE)
set_property(TARGET pic_on PROPERTY INTERFACE_POSITION_INDEPENDENT_CODE ON)
add_library(pic_off INTERFACE)
set_property(TARGET pic_off PROPERTY INTERFACE_POSITION_INDEPENDENT_CODE OFF)
add_library(enable_rtti INTERFACE)
target_compile_options(enable_rtti INTERFACE
  $&lt;$&lt;OR:$&lt;COMPILER_ID:GNU&gt;,$&lt;COMPILER_ID:Clang&gt;&gt;:-rtti&gt;
)
add_executable(exe1 exe1.cpp)
target_link_libraries(exe1 pic_on enable_rtti)
</pre>
<p>This way, the build specification of <b>exe1</b> is expressed entirely as linked targets, and the complexity of compiler-specific flags is encapsulated in an <b>INTERFACE</b> library target.</p>
<p><b>INTERFACE</b> libraries may be installed and exported. We can install the default header set along with the target:</p> 
<pre>add_library(Eigen INTERFACE)
target_sources(Eigen PUBLIC
  FILE_SET HEADERS
    BASE_DIRS src
    FILES src/eigen.h src/vector.h src/matrix.h
)
install(TARGETS Eigen EXPORT eigenExport
  FILE_SET HEADERS DESTINATION include/Eigen)
install(EXPORT eigenExport NAMESPACE Upstream::
  DESTINATION lib/cmake/Eigen
)
</pre>
<p>Here, the headers defined in the header set are installed to <b>include/Eigen</b>. The install destination automatically becomes an include directory that is a usage requirement for consumers.</p> <h3>Properties Allowed on Interface Libraries</h3>
<p>Since CMake 3.19, interface libraries allow setting or reading target properties with any name, just like other target kinds always have.</p>
<p>Prior to CMake 3.19, interface libraries only allowed setting or reading target properties with a limited set of names:</p> <ul> <li>Properties named with an <b>INTERFACE_</b> prefix, either builtin usage requirements, or custom names.</li> <li>Built-in properties named with a <b>COMPATIBLE_INTERFACE_</b> prefix (compatible interface properties).</li> <li>Built-in properties <b>NAME</b> &lt;#prop_tgt:NAME&gt;, <b>EXPORT_NAME</b> &lt;#prop_tgt:EXPORT_NAME&gt;, <b>EXPORT_PROPERTIES</b> &lt;#prop_tgt:EXPORT_PROPERTIES&gt;, <b>MANUALLY_ADDED_DEPENDENCIES</b> &lt;#prop_tgt:MANUALLY_ADDED_DEPENDENCIES&gt;, <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt;, <b>IMPORTED_LIBNAME_&lt;CONFIG&gt;</b> &lt;#prop_tgt:IMPORTED_LIBNAME_&lt;CONFIG&gt;&gt;, and <b>MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;</b> &lt;#prop_tgt:MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;&gt;.</li> <li>Added in version 3.11: Properties named with a leading underscore (<b>_</b>) or lowercase ASCII character.  </li>
</ul><h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
