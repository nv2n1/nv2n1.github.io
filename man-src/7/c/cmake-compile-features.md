---
title: "cmake-compile-features(7)"
name: "cmake-compile-features"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-compile-features/"
description: "cmake-compile-features – CMake Compile Features Reference"
---

<p>cmake-compile-features – CMake Compile Features Reference</p> <h2>INTRODUCTION</h2>
<p>Project source code may depend on, or be conditional on, the availability of certain features of the compiler. There are three use-cases which arise: Compile Feature Requirements, Optional Compile Features and Conditional Compilation Options.</p>
<p>While features are typically specified in programming language standards, CMake provides a primary user interface based on granular handling of the features, not the language standard that introduced the feature.</p>
<p>The <b>CMAKE_C_KNOWN_FEATURES</b> &lt;#prop_gbl:CMAKE_C_KNOWN_FEATURES&gt;, <b>CMAKE_CUDA_KNOWN_FEATURES</b> &lt;#prop_gbl:CMAKE_CUDA_KNOWN_FEATURES&gt;, and <b>CMAKE_CXX_KNOWN_FEATURES</b> &lt;#prop_gbl:CMAKE_CXX_KNOWN_FEATURES&gt; global properties contain all the features known to CMake, regardless of compiler support for the feature. The <b>CMAKE_C_COMPILE_FEATURES</b> &lt;#variable:CMAKE_C_COMPILE_FEATURES&gt;, <b>CMAKE_CUDA_COMPILE_FEATURES</b> &lt;#variable:CMAKE_CUDA_COMPILE_FEATURES&gt; , and <b>CMAKE_CXX_COMPILE_FEATURES</b> &lt;#variable:CMAKE_CXX_COMPILE_FEATURES&gt; variables contain all features CMake knows are known to the compiler, regardless of language standard or compile flags needed to use them.</p>
<p>Features known to CMake are named mostly following the same convention as the Clang feature test macros. There are some exceptions, such as CMake using <b>cxx_final</b> and <b>cxx_override</b> instead of the single <b>cxx_override_control</b> used by Clang.</p>
<p>Note that there are no separate compile features properties or variables for the <b>OBJC</b> or <b>OBJCXX</b> languages. These are based off <b>C</b> or <b>C++</b> respectively, so the properties and variables for their corresponding base language should be used instead.</p> <h2>COMPILE FEATURE REQUIREMENTS</h2>
<p>Compile feature requirements may be specified with the <b>target_compile_features()</b> &lt;#command:target_compile_features&gt; command. For example, if a target must be compiled with compiler support for the <b>cxx_constexpr</b> &lt;#prop_gbl:CMAKE_CXX_KNOWN_FEATURES&gt; feature:</p> 
<pre>add_library(mylib requires_constexpr.cpp)
target_compile_features(mylib PRIVATE cxx_constexpr)
</pre>
<p>In processing the requirement for the <b>cxx_constexpr</b> feature, <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; will ensure that the in-use C++ compiler is capable of the feature, and will add any necessary flags such as <b>-std=gnu++11</b> to the compile lines of C++ files in the <b>mylib</b> target. A <b>FATAL_ERROR</b> is issued if the compiler is not capable of the feature.</p>
<p>The exact compile flags and language standard are deliberately not part of the user interface for this use-case. CMake will compute the appropriate compile flags to use by considering the features specified for each target.</p>
<p>Such compile flags are added even if the compiler supports the particular feature without the flag. For example, the GNU compiler supports variadic templates (with a warning) even if <b>-std=gnu++98</b> is used. CMake adds the <b>-std=gnu++11</b> flag if <b>cxx_variadic_templates</b> is specified as a requirement.</p>
<p>In the above example, <b>mylib</b> requires <b>cxx_constexpr</b> when it is built itself, but consumers of <b>mylib</b> are not required to use a compiler which supports <b>cxx_constexpr</b>. If the interface of <b>mylib</b> does require the <b>cxx_constexpr</b> feature (or any other known feature), that may be specified with the <b>PUBLIC</b> or <b>INTERFACE</b> signatures of <b>target_compile_features()</b> &lt;#command:target_compile_features&gt;:</p> 
<pre>add_library(mylib requires_constexpr.cpp)
# cxx_constexpr is a usage-requirement
target_compile_features(mylib PUBLIC cxx_constexpr)
# main.cpp will be compiled with -std=gnu++11 on GNU for cxx_constexpr.
add_executable(myexe main.cpp)
target_link_libraries(myexe mylib)
</pre>
<p>Feature requirements are evaluated transitively by consuming the link implementation. See <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; for more on transitive behavior of build properties and usage requirements.</p> <h3>Requiring Language Standards</h3>
<p>In projects that use a large number of commonly available features from a particular language standard (e.g. C++ 11) one may specify a meta-feature (e.g. <b>cxx_std_11</b>) that requires use of a compiler mode that is at minimum aware of that standard, but could be greater. This is simpler than specifying all the features individually, but does not guarantee the existence of any particular feature. Diagnosis of use of unsupported features will be delayed until compile time.</p>
<p>For example, if C++ 11 features are used extensively in a project's header files, then clients must use a compiler mode that is no less than C++ 11. This can be requested with the code:</p> 
<pre>target_compile_features(mylib PUBLIC cxx_std_11)
</pre>
<p>In this example, CMake will ensure the compiler is invoked in a mode of at-least C++ 11 (or C++ 14, C++ 17, ...), adding flags such as <b>-std=gnu++11</b> if necessary. This applies to sources within <b>mylib</b> as well as any dependents (that may include headers from <b>mylib</b>).</p>
<p><b>Note:</b></p> <p>If the compiler's default standard level is at least that of the requested feature, CMake may omit the <b>-std=</b> flag. The flag may still be added if the compiler's default extensions mode does not match the <b>&lt;LANG&gt;_EXTENSIONS</b> &lt;#prop_tgt:&lt;LANG&gt;_EXTENSIONS&gt; target property, or if the <b>&lt;LANG&gt;_STANDARD</b> &lt;#prop_tgt:&lt;LANG&gt;_STANDARD&gt; target property is set.</p><h3>Availability of Compiler Extensions</h3>
<p>The <b>&lt;LANG&gt;_EXTENSIONS</b> &lt;#prop_tgt:&lt;LANG&gt;_EXTENSIONS&gt; target property defaults to the compiler's default (see <b>CMAKE_&lt;LANG&gt;_EXTENSIONS_DEFAULT</b> &lt;#variable:CMAKE_&lt;LANG&gt;_EXTENSIONS_DEFAULT&gt;). Note that because most compilers enable extensions by default, this may expose portability bugs in user code or in the headers of third-party dependencies.</p>
<p><b>&lt;LANG&gt;_EXTENSIONS</b> &lt;#prop_tgt:&lt;LANG&gt;_EXTENSIONS&gt; used to default to <b>ON</b>. See <b>CMP0128</b> &lt;#policy:CMP0128&gt;.</p> <h2>OPTIONAL COMPILE FEATURES</h2>
<p>Compile features may be preferred if available, without creating a hard requirement. This can be achieved by <i>not</i> specifying features with <b>target_compile_features()</b> &lt;#command:target_compile_features&gt; and instead checking the compiler capabilities with preprocessor conditions in project code.</p>
<p>In this use-case, the project may wish to establish a particular language standard if available from the compiler, and use preprocessor conditions to detect the features actually available. A language standard may be established by Requiring Language Standards using <b>target_compile_features()</b> &lt;#command:target_compile_features&gt; with meta-features like <b>cxx_std_11</b>, or by setting the <b>CXX_STANDARD</b> &lt;#prop_tgt:CXX_STANDARD&gt; target property or <b>CMAKE_CXX_STANDARD</b> &lt;#variable:CMAKE_CXX_STANDARD&gt; variable.</p>
<p>See also policy <b>CMP0120</b> &lt;#policy:CMP0120&gt; and legacy documentation on Example Usage &lt;#wcdh-example-usage&gt; of the deprecated <b>WriteCompilerDetectionHeader</b> &lt;#module:WriteCompilerDetectionHeader&gt; module.</p> <h2>CONDITIONAL COMPILATION OPTIONS</h2>
<p>Libraries may provide entirely different header files depending on requested compiler features.</p>
<p>For example, a header at <b>with_variadics/interface.h</b> may contain:</p> 
<pre>template&lt;int I, int... Is&gt;
struct Interface;
template&lt;int I&gt;
struct Interface&lt;I&gt;
{
  static int accumulate()
  {
    return I;
  }
};
template&lt;int I, int... Is&gt;
struct Interface
{
  static int accumulate()
  {
    return I + Interface&lt;Is...&gt;::accumulate();
  }
};
</pre>
<p>while a header at <b>no_variadics/interface.h</b> may contain:</p> 
<pre>template&lt;int I1, int I2 = 0, int I3 = 0, int I4 = 0&gt;
struct Interface
{
  static int accumulate() { return I1 + I2 + I3 + I4; }
};
</pre>
<p>It may be possible to write an abstraction <b>interface.h</b> header containing something like:</p> 
<pre>#ifdef HAVE_CXX_VARIADIC_TEMPLATES
#include &quot;with_variadics/interface.h&quot;
#else
#include &quot;no_variadics/interface.h&quot;
#endif
</pre>
<p>However this could be unmaintainable if there are many files to abstract. What is needed is to use alternative include directories depending on the compiler capabilities.</p>
<p>CMake provides a <b>COMPILE_FEATURES</b> <b>generator expression</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; to implement such conditions. This may be used with the build-property commands such as <b>target_include_directories()</b> &lt;#command:target_include_directories&gt; and <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; to set the appropriate <b>buildsystem</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; properties:</p> 
<pre>add_library(foo INTERFACE)
set(with_variadics ${CMAKE_CURRENT_SOURCE_DIR}/with_variadics)
set(no_variadics ${CMAKE_CURRENT_SOURCE_DIR}/no_variadics)
target_include_directories(foo
  INTERFACE
    &quot;$&lt;$&lt;COMPILE_FEATURES:cxx_variadic_templates&gt;:${with_variadics}&gt;&quot;
    &quot;$&lt;$&lt;NOT:$&lt;COMPILE_FEATURES:cxx_variadic_templates&gt;&gt;:${no_variadics}&gt;&quot;
  )
</pre>
<p>Consuming code then simply links to the <b>foo</b> target as usual and uses the feature-appropriate include directory</p> 
<pre>add_executable(consumer_with consumer_with.cpp)
target_link_libraries(consumer_with foo)
set_property(TARGET consumer_with CXX_STANDARD 11)
add_executable(consumer_no consumer_no.cpp)
target_link_libraries(consumer_no foo)
</pre>
<h2>SUPPORTED COMPILERS</h2>
<p>CMake is currently aware of the <b>C++ standards</b> &lt;#prop_tgt:CXX_STANDARD&gt; and <b>compile features</b> &lt;#prop_gbl:CMAKE_CXX_KNOWN_FEATURES&gt; available from the following <b>compiler ids</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; as of the versions specified for each:</p> <ul> <li><b>AppleClang</b>: Apple Clang for Xcode versions 4.4+.</li> <li><b>Clang</b>: Clang compiler versions 2.9+.</li> <li><b>GNU</b>: GNU compiler versions 4.4+.</li> <li><b>MSVC</b>: Microsoft Visual Studio versions 2010+.</li> <li><b>SunPro</b>: Oracle SolarisStudio versions 12.4+.</li> <li><b>Intel</b>: Intel compiler versions 12.1+.</li>
</ul><p>CMake is currently aware of the <b>C standards</b> &lt;#prop_tgt:C_STANDARD&gt; and <b>compile features</b> &lt;#prop_gbl:CMAKE_C_KNOWN_FEATURES&gt; available from the following <b>compiler ids</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; as of the versions specified for each:</p> <ul> <li>all compilers and versions listed above for C++.</li> <li><b>GNU</b>: GNU compiler versions 3.4+</li>
</ul><p>CMake is currently aware of the <b>C++ standards</b> &lt;#prop_tgt:CXX_STANDARD&gt; and their associated meta-features (e.g. <b>cxx_std_11</b>) available from the following <b>compiler ids</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; as of the versions specified for each:</p> <ul> <li><b>Cray</b>: Cray Compiler Environment version 8.1+.</li> <li><b>Fujitsu</b>: Fujitsu HPC compiler 4.0+.</li> <li><b>PGI</b>: PGI version 12.10+.</li> <li><b>NVHPC</b>: NVIDIA HPC compilers version 11.0+.</li> <li><b>TI</b>: Texas Instruments compiler.</li> <li><b>TIClang</b>: Texas Instruments Clang-based compilers.</li> <li><b>XL</b>: IBM XL version 10.1+.</li>
</ul><p>CMake is currently aware of the <b>C standards</b> &lt;#prop_tgt:C_STANDARD&gt; and their associated meta-features (e.g. <b>c_std_99</b>) available from the following <b>compiler ids</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; as of the versions specified for each:</p> <dl> 
<dt>•</dt> 
<dd>all compilers and versions listed above with only meta-features for C++.</dd>
</dl><p>CMake is currently aware of the <b>CUDA standards</b> &lt;#prop_tgt:CUDA_STANDARD&gt; and their associated meta-features (e.g. <b>cuda_std_11</b>) available from the following <b>compiler ids</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; as of the versions specified for each:</p> <ul> <li><b>Clang</b>: Clang compiler 5.0+.</li> <li><b>NVIDIA</b>: NVIDIA nvcc compiler 7.5+.</li>
</ul><h2>LANGUAGE STANDARD FLAGS</h2>
<p>In order to satisfy requirements specified by the <b>target_compile_features()</b> &lt;#command:target_compile_features&gt; command or the <b>CMAKE_&lt;LANG&gt;_STANDARD</b> &lt;#variable:CMAKE_&lt;LANG&gt;_STANDARD&gt; variable, CMake may pass a language standard flag to the compiler, such as <b>-std=c++11</b>.</p>
<p>For Visual Studio Generators &lt;#visual-studio-generators&gt;, CMake cannot precisely control the placement of the language standard flag on the compiler command line. For Ninja Generators &lt;#ninja-generators&gt;, Makefile Generators &lt;#makefile-generators&gt;, and <b>Xcode</b> &lt;#generator:Xcode&gt;, CMake places the language standard flag just after the language-wide flags from <b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; and <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt;.</p>
<p>Changed in version 3.26: The language standard flag is placed before flags specified by other abstractions such as the <b>target_compile_options()</b> &lt;#command:target_compile_options&gt; command. Prior to CMake 3.26, the language standard flag was placed after them.</p>
 <h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
