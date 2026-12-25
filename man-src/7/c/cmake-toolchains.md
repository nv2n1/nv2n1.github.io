---
title: "cmake-toolchains(7)"
name: "cmake-toolchains"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-toolchains/"
description: "cmake-toolchains – CMake Toolchains Reference"
---

<p>cmake-toolchains – CMake Toolchains Reference</p> <h2>INTRODUCTION</h2>
<p>CMake uses a toolchain of utilities to compile, link libraries and create archives, and other tasks to drive the build. The toolchain utilities available are determined by the languages enabled. In normal builds, CMake automatically determines the toolchain for host builds based on system introspection and defaults. In cross-compiling scenarios, a toolchain file may be specified with information about compiler and utility paths.</p>
<p>Added in version 3.19: One may use <b><a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)&gt; to specify toolchain files.</p>
 <h2>LANGUAGES</h2>
<p>Languages are enabled by the <b>project()</b> &lt;#command:project&gt; command. Language-specific built-in variables, such as <b>CMAKE_CXX_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;, <b>CMAKE_CXX_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; etc are set by invoking the <b>project()</b> &lt;#command:project&gt; command. If no project command is in the top-level CMakeLists file, one will be implicitly generated. By default the enabled languages are <b>C</b> and <b>CXX</b>:</p> 
<pre>project(C_Only C)
</pre>
<p>A special value of <b>NONE</b> can also be used with the <b>project()</b> &lt;#command:project&gt; command to enable no languages:</p> 
<pre>project(MyProject NONE)
</pre>
<p>The <b>enable_language()</b> &lt;#command:enable_language&gt; command can be used to enable languages after the <b>project()</b> &lt;#command:project&gt; command:</p> 
<pre>enable_language(CXX)
</pre>
<p>When a language is enabled, CMake finds a compiler for that language, and determines some information, such as the vendor and version of the compiler, the target architecture and bitwidth, the location of corresponding utilities etc.</p>
<p>The <b>ENABLED_LANGUAGES</b> &lt;#prop_gbl:ENABLED_LANGUAGES&gt; global property contains the languages which are currently enabled.</p> <h2>VARIABLES AND PROPERTIES</h2>
<p>Several variables relate to the language components of a toolchain which are enabled:</p> <dl> 
<dt><b><b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;</b></dt> 
<dd>The full path to the compiler used for <b>&lt;LANG&gt;</b></dd> 
<dt><b><b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt;</b></dt> 
<dd>The compiler identifier used by CMake</dd> 
<dt><b><b>CMAKE_&lt;LANG&gt;_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_VERSION&gt;</b></dt> 
<dd>The version of the compiler.</dd> 
<dt><b><b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt;</b></dt> 
<dd>These variables and the configuration-specific equivalents contain flags that will be added to all invocations of the compiler for a particular language, including those driving compiling and linking.</dd> 
<dt><b><b>CMAKE_&lt;LANG&gt;_LINK_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS&gt;</b></dt> 
<dd>Added in version 4.3.  <p>These variables and the configuration-specific equivalents contain flags that will be added to all invocations of the compiler for a particular language when driving linking only.</p> </dd>
</dl><p>CMake needs a way to determine which compiler to use to invoke the linker. This is determined by the <b>LANGUAGE</b> &lt;#prop_sf:LANGUAGE&gt; property of source files of the <b>target</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt;, and in the case of static libraries, the <b>LANGUAGE</b> of the dependent libraries. The choice CMake makes may be overridden with the <b>LINKER_LANGUAGE</b> &lt;#prop_tgt:LINKER_LANGUAGE&gt; target property.</p> <h2>TOOLCHAIN FEATURES</h2>
<p>CMake provides the <b>try_compile()</b> &lt;#command:try_compile&gt; command and modules such as <b>CheckSourceCompiles</b> &lt;#module:CheckSourceCompiles&gt;, <b>CheckCXXSymbolExists</b> &lt;#module:CheckCXXSymbolExists&gt; and <b>CheckIncludeFile</b> &lt;#module:CheckIncludeFile&gt; to test capability and availability of various toolchain features. These APIs test the toolchain in some way and cache the result so that the test does not have to be performed again the next time CMake runs.</p>
<p>Some toolchain features have built-in handling in CMake, and do not require compile-tests. For example, <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; allows specifying that a target should be built as position-independent code, if the compiler supports that feature. The <b>&lt;LANG&gt;_VISIBILITY_PRESET</b> &lt;#prop_tgt:&lt;LANG&gt;_VISIBILITY_PRESET&gt; and <b>VISIBILITY_INLINES_HIDDEN</b> &lt;#prop_tgt:VISIBILITY_INLINES_HIDDEN&gt; target properties add flags for hidden visibility, if supported by the compiler.</p> <h2>CROSS COMPILING</h2>
<p>If <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; is invoked with the command line parameter <b>--toolchain path/to/file</b> &lt;#cmdoption-cmake-toolchain&gt; or <b>-DCMAKE_TOOLCHAIN_FILE=path/to/file</b> &lt;#cmdoption-cmake-D&gt;, the file will be loaded early to set values for the compilers. The <b>CMAKE_CROSSCOMPILING</b> &lt;#variable:CMAKE_CROSSCOMPILING&gt; variable is set to true when CMake is cross-compiling.</p>
<p>Note that using the <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt; or <b>CMAKE_BINARY_DIR</b> &lt;#variable:CMAKE_BINARY_DIR&gt; variables inside a toolchain file is typically undesirable. The toolchain file is used in contexts where these variables have different values when used in different places (e.g. as part of a call to <b>try_compile()</b> &lt;#command:try_compile&gt;). In most cases, where there is a need to evaluate paths inside a toolchain file, the more appropriate variable to use would be <b>CMAKE_CURRENT_LIST_DIR</b> &lt;#variable:CMAKE_CURRENT_LIST_DIR&gt;, since it always has an unambiguous, predictable value.</p> <h3>Cross Compiling for Linux</h3>
<p>A typical cross-compiling toolchain for Linux has content such as:</p> 
<pre>set(CMAKE_SYSTEM_NAME Linux)
set(CMAKE_SYSTEM_PROCESSOR arm)
set(CMAKE_SYSROOT /home/devel/rasp-pi-rootfs)
set(CMAKE_STAGING_PREFIX /home/devel/stage)
set(tools /home/devel/gcc-4.7-linaro-rpi-gnueabihf)
set(CMAKE_C_COMPILER ${tools}/bin/arm-linux-gnueabihf-gcc)
set(CMAKE_CXX_COMPILER ${tools}/bin/arm-linux-gnueabihf-g++)
set(CMAKE_FIND_ROOT_PATH_MODE_PROGRAM NEVER)
set(CMAKE_FIND_ROOT_PATH_MODE_LIBRARY ONLY)
set(CMAKE_FIND_ROOT_PATH_MODE_INCLUDE ONLY)
set(CMAKE_FIND_ROOT_PATH_MODE_PACKAGE ONLY)
</pre>
<p>Where:</p> <dl> 
<dt><b><b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt;</b></dt> 
<dd>is the CMake-identifier of the target platform to build for.</dd> 
<dt><b><b>CMAKE_SYSTEM_PROCESSOR</b> &lt;#variable:CMAKE_SYSTEM_PROCESSOR&gt;</b></dt> 
<dd>is the CMake-identifier of the target architecture.</dd> 
<dt><b><b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt;</b></dt> 
<dd>is optional, and may be specified if a sysroot is available.</dd> 
<dt><b><b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt;</b></dt> 
<dd>is also optional. It may be used to specify a path on the host to install to. The <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; is always the runtime installation location, even when cross-compiling.</dd> 
<dt><b><b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;</b></dt> 
<dd>variable may be set to full paths, or to names of compilers to search for in standard locations. For toolchains that do not support linking binaries without custom flags or scripts one may set the <b>CMAKE_TRY_COMPILE_TARGET_TYPE</b> &lt;#variable:CMAKE_TRY_COMPILE_TARGET_TYPE&gt; variable to <b>STATIC_LIBRARY</b> to tell CMake not to try to link executables during its checks.</dd>
</dl><p>CMake <b>find_*</b> commands will look in the sysroot, and the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; entries by default in all cases, as well as looking in the host system root prefix. Although this can be controlled on a case-by-case basis, when cross-compiling, it can be useful to exclude looking in either the host or the target for particular artifacts. Generally, includes, libraries and packages should be found in the target system prefixes, whereas executables which must be run as part of the build should be found only on the host and not on the target. This is the purpose of the <b>CMAKE_FIND_ROOT_PATH_MODE_*</b> variables.</p> <h3>Cross Compiling for the Cray Linux Environment</h3>
<p>Cross compiling for compute nodes in the Cray Linux Environment can be done without needing a separate toolchain file. Specifying <b>-DCMAKE_SYSTEM_NAME=CrayLinuxEnvironment</b> on the CMake command line will ensure that the appropriate build settings and search paths are configured. The platform will pull its configuration from the current environment variables and will configure a project to use the compiler wrappers from the Cray Programming Environment's <b>PrgEnv-*</b> modules if present and loaded.</p>
<p>The default configuration of the Cray Programming Environment is to only support static libraries. This can be overridden and shared libraries enabled by setting the <b>CRAYPE_LINK_TYPE</b> environment variable to <b>dynamic</b>.</p>
<p>Running CMake without specifying <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; will run the configure step in host mode assuming a standard Linux environment. If not overridden, the <b>PrgEnv-*</b> compiler wrappers will end up getting used, which if targeting the either the login node or compute node, is likely not the desired behavior. The exception to this would be if you are building directly on a NID instead of cross-compiling from a login node. If trying to build software for a login node, you will need to either first unload the currently loaded <b>PrgEnv-*</b> module or explicitly tell CMake to use the system compilers in <b>/usr/bin</b> instead of the Cray wrappers. If instead targeting a compute node is desired, just specify the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; as mentioned above.</p> <h3>Cross Compiling using Clang</h3>
<p>Some compilers such as Clang are inherently cross compilers. The <b>CMAKE_&lt;LANG&gt;_COMPILER_TARGET</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_TARGET&gt; can be set to pass a value to those supported compilers when compiling:</p> 
<pre>set(CMAKE_SYSTEM_NAME Linux)
set(CMAKE_SYSTEM_PROCESSOR arm)
set(triple arm-linux-gnueabihf)
set(CMAKE_C_COMPILER clang)
set(CMAKE_C_COMPILER_TARGET ${triple})
set(CMAKE_CXX_COMPILER clang++)
set(CMAKE_CXX_COMPILER_TARGET ${triple})
</pre>
<p>Similarly, some compilers do not ship their own supplementary utilities such as linkers, but provide a way to specify the location of the external toolchain which will be used by the compiler driver. The <b>CMAKE_&lt;LANG&gt;_COMPILER_EXTERNAL_TOOLCHAIN</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_EXTERNAL_TOOLCHAIN&gt; variable can be set in a toolchain file to pass the path to the compiler driver.</p> <h3>Cross Compiling for QNX</h3>
<p>As the Clang compiler the QNX QCC compile is inherently a cross compiler. And the <b>CMAKE_&lt;LANG&gt;_COMPILER_TARGET</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_TARGET&gt; can be set to pass a value to those supported compilers when compiling:</p> 
<pre>set(CMAKE_SYSTEM_NAME QNX)
set(arch gcc_ntoaarch64)
set(CMAKE_C_COMPILER qcc)
set(CMAKE_C_COMPILER_TARGET ${arch})
set(CMAKE_CXX_COMPILER q++)
set(CMAKE_CXX_COMPILER_TARGET ${arch})
set(CMAKE_SYSROOT $ENV{QNX_TARGET})
</pre>
<h3>Cross Compiling for Windows CE</h3>
<p>Cross compiling for Windows CE requires the corresponding SDK being installed on your system. These SDKs are usually installed under <b>C:/Program Files (x86)/Windows CE Tools/SDKs</b>.</p>
<p>A toolchain file to configure Visual Studio Generators &lt;#visual-studio-generators&gt; for Windows CE may look like this:</p> 
<pre>set(CMAKE_SYSTEM_NAME WindowsCE)
set(CMAKE_SYSTEM_VERSION 8.0)
set(CMAKE_SYSTEM_PROCESSOR arm)
set(CMAKE_GENERATOR_TOOLSET CE800) # Can be omitted for 8.0
set(CMAKE_GENERATOR_PLATFORM SDK_AM335X_SK_WEC2013_V310)
</pre>
<p>The <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt; tells the generator which SDK to use. Further <b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt; tells the generator what version of Windows CE to use. Currently version 8.0 (Windows Embedded Compact 2013) is supported out of the box. Other versions may require one to set <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; to the correct value.</p> <h3>Cross Compiling for Windows 10 Universal Applications</h3>
<p>A toolchain file to configure Visual Studio Generators &lt;#visual-studio-generators&gt; for a Windows 10 Universal Application may look like this:</p> 
<pre>set(CMAKE_SYSTEM_NAME WindowsStore)
set(CMAKE_SYSTEM_VERSION 10.0)
</pre>
<p>A Windows 10 Universal Application targets both Windows Store and Windows Phone. Specify the <b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt; variable to be <b>10.0</b> or higher.</p>
<p>CMake selects a Windows SDK as described by documentation of the <b>CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION</b> &lt;#variable:CMAKE_VS_WINDOWS_TARGET_PLATFORM_VERSION&gt; variable.</p> <h3>Cross Compiling for Windows Phone</h3>
<p>A toolchain file to configure Visual Studio Generators &lt;#visual-studio-generators&gt; for Windows Phone may look like this:</p> 
<pre>set(CMAKE_SYSTEM_NAME WindowsPhone)
set(CMAKE_SYSTEM_VERSION 8.1)
</pre>
<h3>Cross Compiling for Windows Store</h3>
<p>A toolchain file to configure a Visual Studio Generators &lt;#visual-studio-generators&gt; for Windows Store may look like this:</p> 
<pre>set(CMAKE_SYSTEM_NAME WindowsStore)
set(CMAKE_SYSTEM_VERSION 8.1)
</pre>
<h3>Cross Compiling for ADSP SHARC/Blackfin</h3>
<p>Cross-compiling for ADSP SHARC or Blackfin can be configured by setting the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable to <b>ADSP</b> and the <b>CMAKE_SYSTEM_PROCESSOR</b> &lt;#variable:CMAKE_SYSTEM_PROCESSOR&gt; variable to the &quot;part number&quot;, excluding the <b>ADSP-</b> prefix, for example, <b>21594</b>, <b>SC589</b>, etc. This value is case insensitive.</p>
<p>CMake will automatically search for CCES or VDSP++ installs in their default install locations and select the most recent version found. CCES will be selected over VDSP++ if both are installed. Custom install paths can be set via the <b>CMAKE_ADSP_ROOT</b> &lt;#variable:CMAKE_ADSP_ROOT&gt; variable or the <b>ADSP_ROOT</b> &lt;#envvar:ADSP_ROOT&gt; environment variable.</p>
<p>The compiler (<b>cc21k</b> vs. <b>ccblkfn</b>) is selected automatically based on the <b>CMAKE_SYSTEM_PROCESSOR</b> &lt;#variable:CMAKE_SYSTEM_PROCESSOR&gt; value provided.</p> <h3>Cross Compiling for Android</h3>
<p>A toolchain file may configure cross-compiling for Android by setting the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable to <b>Android</b>. Further configuration is specific to the Android development environment to be used.</p>
<p>For Visual Studio Generators &lt;#visual-studio-generators&gt;, CMake expects NVIDIA Nsight Tegra Visual Studio Edition or the Visual Studio tools for Android to be installed. See those sections for further configuration details.</p>
<p>For Makefile Generators &lt;#makefile-generators&gt; and the <b>Ninja</b> &lt;#generator:Ninja&gt; generator, CMake expects one of these environments:</p> <ul> <li>NDK</li> <li>Standalone Toolchain</li>
</ul><p>CMake uses the following steps to select one of the environments:</p> <ul> <li>If the <b>CMAKE_ANDROID_NDK</b> &lt;#variable:CMAKE_ANDROID_NDK&gt; variable is set, the NDK at the specified location will be used.</li> <li>Else, if the <b>CMAKE_ANDROID_STANDALONE_TOOLCHAIN</b> &lt;#variable:CMAKE_ANDROID_STANDALONE_TOOLCHAIN&gt; variable is set, the Standalone Toolchain at the specified location will be used.</li> <li>Else, if the <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable is set to a directory of the form <b>&lt;ndk&gt;/platforms/android-&lt;api&gt;/arch-&lt;arch&gt;</b>, the <b>&lt;ndk&gt;</b> part will be used as the value of <b>CMAKE_ANDROID_NDK</b> &lt;#variable:CMAKE_ANDROID_NDK&gt; and the NDK will be used.</li> <li>Else, if the <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable is set to a directory of the form <b>&lt;standalone-toolchain&gt;/sysroot</b>, the <b>&lt;standalone-toolchain&gt;</b> part will be used as the value of <b>CMAKE_ANDROID_STANDALONE_TOOLCHAIN</b> &lt;#variable:CMAKE_ANDROID_STANDALONE_TOOLCHAIN&gt; and the Standalone Toolchain will be used.</li> <li>Else, if a cmake variable <b>ANDROID_NDK</b> is set it will be used as the value of <b>CMAKE_ANDROID_NDK</b> &lt;#variable:CMAKE_ANDROID_NDK&gt;, and the NDK will be used.</li> <li>Else, if a cmake variable <b>ANDROID_STANDALONE_TOOLCHAIN</b> is set, it will be used as the value of <b>CMAKE_ANDROID_STANDALONE_TOOLCHAIN</b> &lt;#variable:CMAKE_ANDROID_STANDALONE_TOOLCHAIN&gt;, and the Standalone Toolchain will be used.</li> <li>Else, if an environment variable <b>ANDROID_NDK_ROOT</b> or <b>ANDROID_NDK</b> is set, it will be used as the value of <b>CMAKE_ANDROID_NDK</b> &lt;#variable:CMAKE_ANDROID_NDK&gt;, and the NDK will be used.</li> <li>Else, if an environment variable <b>ANDROID_STANDALONE_TOOLCHAIN</b> is set then it will be used as the value of <b>CMAKE_ANDROID_STANDALONE_TOOLCHAIN</b> &lt;#variable:CMAKE_ANDROID_STANDALONE_TOOLCHAIN&gt;, and the Standalone Toolchain will be used.</li> <li>Else, an error diagnostic will be issued that neither the NDK or Standalone Toolchain can be found.</li>
</ul><p>Added in version 3.20: If an Android NDK is selected, its version number is reported in the <b>CMAKE_ANDROID_NDK_VERSION</b> &lt;#variable:CMAKE_ANDROID_NDK_VERSION&gt; variable.</p>
 <h3>Cross Compiling for Android with the NDK</h3>
<p>A toolchain file may configure Makefile Generators &lt;#makefile-generators&gt;, Ninja Generators &lt;#ninja-generators&gt;, or Visual Studio Generators &lt;#visual-studio-generators&gt; to target Android for cross-compiling.</p>
<p>Configure use of an Android NDK with the following variables:</p> <dl> 
<dt><b><b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt;</b></dt> 
<dd>Set to <b>Android</b>. Must be specified to enable cross compiling for Android.</dd> 
<dt><b><b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt;</b></dt> 
<dd>Set to the Android API level. If not specified, the value is determined as follows:</dd>
</dl> <ul> <li>If the <b>CMAKE_ANDROID_API</b> &lt;#variable:CMAKE_ANDROID_API&gt; variable is set, its value is used as the API level.</li> <li>If the <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable is set, the API level is detected from the NDK directory structure containing the sysroot.</li> <li>Otherwise, the latest API level available in the NDK is used.</li>
</ul>
<dl> 
<dt><b><b>CMAKE_ANDROID_ARCH_ABI</b> &lt;#variable:CMAKE_ANDROID_ARCH_ABI&gt;</b></dt> 
<dd>Set to the Android ABI (architecture). If not specified, this variable will default to the first supported ABI in the list of <b>armeabi</b>, <b>armeabi-v7a</b> and <b>arm64-v8a</b>. The <b>CMAKE_ANDROID_ARCH</b> &lt;#variable:CMAKE_ANDROID_ARCH&gt; variable will be computed from <b>CMAKE_ANDROID_ARCH_ABI</b> automatically. Also see the <b>CMAKE_ANDROID_ARM_MODE</b> &lt;#variable:CMAKE_ANDROID_ARM_MODE&gt; and <b>CMAKE_ANDROID_ARM_NEON</b> &lt;#variable:CMAKE_ANDROID_ARM_NEON&gt; variables.</dd> 
<dt><b><b>CMAKE_ANDROID_NDK</b> &lt;#variable:CMAKE_ANDROID_NDK&gt;</b></dt> 
<dd>Set to the absolute path to the Android NDK root directory. If not specified, a default for this variable will be chosen as specified above.</dd> 
<dt><b><b>CMAKE_ANDROID_NDK_DEPRECATED_HEADERS</b> &lt;#variable:CMAKE_ANDROID_NDK_DEPRECATED_HEADERS&gt;</b></dt> 
<dd>Set to a true value to use the deprecated per-api-level headers instead of the unified headers. If not specified, the default will be false unless using a NDK that does not provide unified headers.</dd> 
<dt><b><b>CMAKE_ANDROID_NDK_TOOLCHAIN_VERSION</b> &lt;#variable:CMAKE_ANDROID_NDK_TOOLCHAIN_VERSION&gt;</b></dt> 
<dd>On NDK r19 or above, this variable must be unset or set to <b>clang</b>. On NDK r18 or below, set this to the version of the NDK toolchain to be selected as the compiler. If not specified, the default will be the latest available GCC toolchain.</dd> 
<dt><b><b>CMAKE_ANDROID_STL_TYPE</b> &lt;#variable:CMAKE_ANDROID_STL_TYPE&gt;</b></dt> 
<dd>Set to specify which C++ standard library to use. If not specified, a default will be selected as described in the variable documentation.</dd>
</dl><p>The following variables will be computed and provided automatically:</p> <dl> 
<dt><b><b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_PREFIX</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_PREFIX&gt;</b></dt> 
<dd>The absolute path prefix to the binutils in the NDK toolchain.</dd> 
<dt><b><b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_SUFFIX</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_SUFFIX&gt;</b></dt> 
<dd>The host platform suffix of the binutils in the NDK toolchain.</dd>
</dl><p>For example, a toolchain file might contain:</p> 
<pre>set(CMAKE_SYSTEM_NAME Android)
set(CMAKE_SYSTEM_VERSION 21) # API level
set(CMAKE_ANDROID_ARCH_ABI arm64-v8a)
set(CMAKE_ANDROID_NDK /path/to/android-ndk)
set(CMAKE_ANDROID_STL_TYPE gnustl_static)
</pre>
<p>Alternatively one may specify the values without a toolchain file:</p> 
<pre>$ cmake ../src \
  -DCMAKE_SYSTEM_NAME=Android \
  -DCMAKE_SYSTEM_VERSION=21 \
  -DCMAKE_ANDROID_ARCH_ABI=arm64-v8a \
  -DCMAKE_ANDROID_NDK=/path/to/android-ndk \
  -DCMAKE_ANDROID_STL_TYPE=gnustl_static
</pre>
<h3>Cross Compiling for Android with a Standalone Toolchain</h3>
<p>A toolchain file may configure Makefile Generators &lt;#makefile-generators&gt; or the <b>Ninja</b> &lt;#generator:Ninja&gt; generator to target Android for cross-compiling using a standalone toolchain.</p>
<p>Configure use of an Android standalone toolchain with the following variables:</p> <dl> 
<dt><b><b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt;</b></dt> 
<dd>Set to <b>Android</b>. Must be specified to enable cross compiling for Android.</dd> 
<dt><b><b>CMAKE_ANDROID_STANDALONE_TOOLCHAIN</b> &lt;#variable:CMAKE_ANDROID_STANDALONE_TOOLCHAIN&gt;</b></dt> 
<dd>Set to the absolute path to the standalone toolchain root directory. A <b>${CMAKE_ANDROID_STANDALONE_TOOLCHAIN}/sysroot</b> directory must exist. If not specified, a default for this variable will be chosen as specified above.</dd> 
<dt><b><b>CMAKE_ANDROID_ARM_MODE</b> &lt;#variable:CMAKE_ANDROID_ARM_MODE&gt;</b></dt> 
<dd>When the standalone toolchain targets ARM, optionally set this to <b>ON</b> to target 32-bit ARM instead of 16-bit Thumb. See variable documentation for details.</dd> 
<dt><b><b>CMAKE_ANDROID_ARM_NEON</b> &lt;#variable:CMAKE_ANDROID_ARM_NEON&gt;</b></dt> 
<dd>When the standalone toolchain targets ARM v7, optionally set thisto <b>ON</b> to target ARM NEON devices. See variable documentation for details.</dd>
</dl><p>The following variables will be computed and provided automatically:</p> <dl> 
<dt><b><b>CMAKE_SYSTEM_VERSION</b> &lt;#variable:CMAKE_SYSTEM_VERSION&gt;</b></dt> 
<dd>The Android API level detected from the standalone toolchain.</dd> 
<dt><b><b>CMAKE_ANDROID_ARCH_ABI</b> &lt;#variable:CMAKE_ANDROID_ARCH_ABI&gt;</b></dt> 
<dd>The Android ABI detected from the standalone toolchain.</dd> 
<dt><b><b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_PREFIX</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_PREFIX&gt;</b></dt> 
<dd>The absolute path prefix to the <b>binutils</b> in the standalone toolchain.</dd> 
<dt><b><b>CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_SUFFIX</b> &lt;#variable:CMAKE_&lt;LANG&gt;_ANDROID_TOOLCHAIN_SUFFIX&gt;</b></dt> 
<dd>The host platform suffix of the <b>binutils</b> in the standalone toolchain.</dd>
</dl><p>For example, a toolchain file might contain:</p> 
<pre>set(CMAKE_SYSTEM_NAME Android)
set(CMAKE_ANDROID_STANDALONE_TOOLCHAIN /path/to/android-toolchain)
</pre>
<p>Alternatively one may specify the values without a toolchain file:</p> 
<pre>$ cmake ../src \
  -DCMAKE_SYSTEM_NAME=Android \
  -DCMAKE_ANDROID_STANDALONE_TOOLCHAIN=/path/to/android-toolchain
</pre>
<h3>Cross Compiling for Android with NVIDIA Nsight Tegra Visual Studio Edition</h3>
<p>A toolchain file to configure one of the Visual Studio Generators &lt;#visual-studio-generators&gt; to build using NVIDIA Nsight Tegra targeting Android may look like this:</p> 
<pre>set(CMAKE_SYSTEM_NAME Android)
</pre>
<p>The <b>CMAKE_GENERATOR_TOOLSET</b> &lt;#variable:CMAKE_GENERATOR_TOOLSET&gt; may be set to select the Nsight Tegra &quot;Toolchain Version&quot; value.</p>
<p>See also target properties:</p> <ul> <li><b>ANDROID_ANT_ADDITIONAL_OPTIONS</b> &lt;#prop_tgt:ANDROID_ANT_ADDITIONAL_OPTIONS&gt;</li> <li><b>ANDROID_API_MIN</b> &lt;#prop_tgt:ANDROID_API_MIN&gt;</li> <li><b>ANDROID_API</b> &lt;#prop_tgt:ANDROID_API&gt;</li> <li><b>ANDROID_ARCH</b> &lt;#prop_tgt:ANDROID_ARCH&gt;</li> <li><b>ANDROID_ASSETS_DIRECTORIES</b> &lt;#prop_tgt:ANDROID_ASSETS_DIRECTORIES&gt;</li> <li><b>ANDROID_GUI</b> &lt;#prop_tgt:ANDROID_GUI&gt;</li> <li><b>ANDROID_JAR_DEPENDENCIES</b> &lt;#prop_tgt:ANDROID_JAR_DEPENDENCIES&gt;</li> <li><b>ANDROID_JAR_DIRECTORIES</b> &lt;#prop_tgt:ANDROID_JAR_DIRECTORIES&gt;</li> <li><b>ANDROID_JAVA_SOURCE_DIR</b> &lt;#prop_tgt:ANDROID_JAVA_SOURCE_DIR&gt;</li> <li><b>ANDROID_NATIVE_LIB_DEPENDENCIES</b> &lt;#prop_tgt:ANDROID_NATIVE_LIB_DEPENDENCIES&gt;</li> <li><b>ANDROID_NATIVE_LIB_DIRECTORIES</b> &lt;#prop_tgt:ANDROID_NATIVE_LIB_DIRECTORIES&gt;</li> <li><b>ANDROID_PROCESS_MAX</b> &lt;#prop_tgt:ANDROID_PROCESS_MAX&gt;</li> <li><b>ANDROID_PROGUARD_CONFIG_PATH</b> &lt;#prop_tgt:ANDROID_PROGUARD_CONFIG_PATH&gt;</li> <li><b>ANDROID_PROGUARD</b> &lt;#prop_tgt:ANDROID_PROGUARD&gt;</li> <li><b>ANDROID_SECURE_PROPS_PATH</b> &lt;#prop_tgt:ANDROID_SECURE_PROPS_PATH&gt;</li> <li><b>ANDROID_SKIP_ANT_STEP</b> &lt;#prop_tgt:ANDROID_SKIP_ANT_STEP&gt;</li> <li><b>ANDROID_STL_TYPE</b> &lt;#prop_tgt:ANDROID_STL_TYPE&gt;</li>
</ul><h3>Cross Compiling for iOS, tvOS, visionOS, or watchOS</h3>
<p>For cross-compiling to iOS, tvOS, visionOS, or watchOS, the <b>Xcode</b> &lt;#generator:Xcode&gt; generator is recommended. The <b>Unix Makefiles</b> &lt;#generator:Unix Makefiles&gt; or <b>Ninja</b> &lt;#generator:Ninja&gt; generators can also be used, but they require the project to handle more areas like target CPU selection and code signing.</p>
<p>Any of the Apple device platforms can be targeted by setting the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable to a value from the table below. By default, the latest Device SDK is chosen. As for all Apple platforms, a different SDK (e.g. a simulator) can be selected by setting the <b>CMAKE_OSX_SYSROOT</b> &lt;#variable:CMAKE_OSX_SYSROOT&gt; variable, although this should rarely be necessary (see Switching Between Device and Simulator below). A list of available SDKs can be obtained by running <b>xcodebuild -showsdks</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">OS</td> <td style="border-right-style: solid;">CMAKE_SYSTEM_NAME</td> <td style="border-right-style: solid;">Device SDK (default)</td> <td style="border-right-style: solid;">Simulator SDK</td> <td>Catalyst SDK</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">iOS</td> <td style="border-right-style: solid;">iOS</td> <td style="border-right-style: solid;">iphoneos</td> <td style="border-right-style: solid;">iphonesimulator</td> <td>macosx</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">tvOS</td> <td style="border-right-style: solid;">tvOS</td> <td style="border-right-style: solid;">appletvos</td> <td style="border-right-style: solid;">appletvsimulator</td> <td>N/A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">visionOS</td> <td style="border-right-style: solid;">visionOS</td> <td style="border-right-style: solid;">xros</td> <td style="border-right-style: solid;">xrsimulator</td> <td>N/A</td> </tr> <tr> <td style="border-right-style: solid;">watchOS</td> <td style="border-right-style: solid;">watchOS</td> <td style="border-right-style: solid;">watchos</td> <td style="border-right-style: solid;">watchsimulator</td> <td>N/A</td> </tr>
</table>
<p>For example, to create a CMake configuration for iOS, the following command is sufficient:</p> 
<pre>cmake .. -GXcode -DCMAKE_SYSTEM_NAME=iOS
</pre>
<p>Variable <b>CMAKE_OSX_ARCHITECTURES</b> &lt;#variable:CMAKE_OSX_ARCHITECTURES&gt; can be used to set architectures for both device and simulator. Variable <b>CMAKE_OSX_DEPLOYMENT_TARGET</b> &lt;#variable:CMAKE_OSX_DEPLOYMENT_TARGET&gt; can be used to set an iOS/tvOS/visionOS/watchOS deployment target.</p>
<p>The next example installs five architectures in a universal binary for an iOS library. It adds the relevant <b>-miphoneos-version-min=9.3</b> or <b>-mios-simulator-version-min=9.3</b> compiler flag where appropriate. Note that the <b>CMAKE_IOS_INSTALL_COMBINED</b> &lt;#variable:CMAKE_IOS_INSTALL_COMBINED&gt; variable used in the example is now deprecated, so this approach is no longer recommended.</p> 
<pre>$ cmake -S. -B_builds -GXcode \
    -DCMAKE_SYSTEM_NAME=iOS \
    &quot;-DCMAKE_OSX_ARCHITECTURES=armv7;armv7s;arm64;i386;x86_64&quot; \
    -DCMAKE_OSX_DEPLOYMENT_TARGET=9.3 \
    -DCMAKE_INSTALL_PREFIX=`pwd`/_install \
    -DCMAKE_XCODE_ATTRIBUTE_ONLY_ACTIVE_ARCH=NO \
    -DCMAKE_IOS_INSTALL_COMBINED=YES
</pre>
<p>Example:</p> 
<pre># CMakeLists.txt
cmake_minimum_required(VERSION 3.14)
project(foo)
add_library(foo foo.cpp)
install(TARGETS foo DESTINATION lib)
</pre>
<p>Install:</p> 
<pre>$ cmake --build _builds --config Release --target install
</pre>
<p>Check library:</p> 
<pre>$ lipo -info _install/lib/libfoo.a
Architectures in the fat file: _install/lib/libfoo.a are: i386 armv7 armv7s x86_64 arm64
</pre>

<pre>$ otool -l _install/lib/libfoo.a | grep -A2 LC_VERSION_MIN_IPHONEOS
      cmd LC_VERSION_MIN_IPHONEOS
  cmdsize 16
  version 9.3
</pre>
<h3>Code Signing</h3>
<p>Some build artifacts for the embedded Apple platforms require mandatory code signing. If the <b>Xcode</b> &lt;#generator:Xcode&gt; generator is being used and code signing is required or desired, the development team ID can be specified via the <b>CMAKE_XCODE_ATTRIBUTE_DEVELOPMENT_TEAM</b> CMake variable. This team ID will then be included in the generated Xcode project. By default, CMake avoids the need for code signing during the internal configuration phase (i.e compiler ID and feature detection).</p> <h3>Switching Between Device and Simulator</h3>
<p>When configuring for any of the embedded platforms, one can target either real devices or the simulator. Both have their own separate SDK, but CMake only supports specifying a single SDK for the configuration phase. This means the developer must select one or the other at configuration time. When using the <b>Xcode</b> &lt;#generator:Xcode&gt; generator, this is less of a limitation because Xcode still allows you to build for either a device or a simulator, even though configuration was only performed for one of the two. From within the Xcode IDE, builds are performed for the selected &quot;destination&quot; platform. When building from the command line, the desired sdk can be specified directly by passing a <b>-sdk</b> option to the underlying build tool (<b>xcodebuild</b>). For example:</p> 
<pre>$ cmake --build ... -- -sdk iphonesimulator
</pre>
<p>Please note that checks made during configuration were performed against the configure-time SDK and might not hold true for other SDKs. Commands like <b>find_package()</b> &lt;#command:find_package&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, etc. store and use details only for the configured SDK/platform, so they can be problematic if wanting to switch between device and simulator builds. You can follow the next rules to make device + simulator configuration work:</p> <ul> <li>Use explicit <b>-l</b> linker flag, e.g. <b>target_link_libraries(foo PUBLIC &quot;-lz&quot;)</b></li> <li>Use explicit <b>-framework</b> linker flag, e.g. <b>target_link_libraries(foo PUBLIC &quot;-framework CoreFoundation&quot;)</b></li> <li>Use <b>find_package()</b> &lt;#command:find_package&gt; only for libraries installed with <b>CMAKE_IOS_INSTALL_COMBINED</b> &lt;#variable:CMAKE_IOS_INSTALL_COMBINED&gt; feature</li>
</ul><h3>Cross Compiling for Emscripten</h3>
<p>Added in version 4.2.</p>

<p>A toolchain file may configure cross-compiling for Emscripten &lt;https://emscripten.org/&gt; by setting the <b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt; variable to <b>Emscripten</b>. For example, a toolchain file might contain:</p> 
<pre>set(CMAKE_SYSTEM_NAME Emscripten)
set(CMAKE_C_COMPILER /path/to/emcc)
set(CMAKE_CXX_COMPILER /path/to/em++)
</pre>
<h3>Cross Compiling using Renesas compilers</h3>
<p>For cross-compiling with Renesas compilers, specify at least:</p> <dl> 
<dt><b><b>CMAKE_SYSTEM_NAME</b> &lt;#variable:CMAKE_SYSTEM_NAME&gt;</b></dt> 
<dd>Set to <b>Generic</b>. Must be specified to enable cross compiling.</dd> 
<dt><b><b>CMAKE_C_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt;</b></dt> 
<dd>Set to the path to the Renesas C compiler, e.g., <b>ccrx</b>, <b>ccrl</b>, or <b>ccrh</b>.</dd> 
<dt><b><b>CMAKE_C_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt;</b></dt> 
<dd>Set to the <b>-isa=</b> or <b>-cpu=</b> flag the compiler requires.</dd>
</dl><p>See example toolchain files in the following sections.</p> <h3>Renesas CC-RX</h3> 
<pre>set(CMAKE_SYSTEM_NAME Generic)
set(CMAKE_C_COMPILER &quot;ccrx.exe&quot;)
set(CMAKE_ASM_COMPILER &quot;ccrx.exe&quot;) # if using ASM language
set(CMAKE_C_FLAGS &quot;-isa=rxv3&quot;) # specify the version of target RX CPU
set(CMAKE_EXE_LINKER_FLAGS &quot;-lnkopt=&lt;your linker option here&gt;&quot;)
</pre>
<h3>Renesas CC-RL</h3> 
<pre>set(CMAKE_SYSTEM_NAME Generic)
set(CMAKE_C_COMPILER &quot;ccrl.exe&quot;)
set(CMAKE_ASM_COMPILER &quot;ccrl.exe&quot;) # if using ASM language
set(CMAKE_C_FLAGS &quot;-cpu=S3&quot;) # specify the version of target RL CPU
# To avoid test executable runs out of const section's size.
set(CMAKE_TRY_COMPILE_TARGET_TYPE STATIC_LIBRARY)
# Specifying device file and section layout linker options through compiler driver.
set(CMAKE_EXE_LINKER_FLAGS &quot;-lnkopt=-device=dr5f10y14.dvf -lnkopt=-auto_section_layout&quot;)
</pre>
<h3>Renesas CC-RH</h3> 
<pre>set(CMAKE_SYSTEM_NAME Generic)
set(CMAKE_C_COMPILER &quot;ccrh.exe&quot;)
set(CMAKE_ASM_COMPILER &quot;ccrh.exe&quot;) # if using ASM language
set(CMAKE_C_FLAGS &quot;-Xcommon=rh850&quot;) # specify the version of target RH850 CPU
set(CMAKE_EXE_LINKER_FLAGS &quot;-lnkopt=&lt;your linker option here&gt;&quot;)
</pre>
<h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
