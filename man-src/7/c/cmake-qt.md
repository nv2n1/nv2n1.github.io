---
title: "cmake-qt(7)"
name: "cmake-qt"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-qt/"
description: "cmake-qt – CMake Qt Features Reference"
---

<p>cmake-qt – CMake Qt Features Reference</p> <h2>INTRODUCTION</h2>
<p>CMake can find and use Qt 4, Qt 5 and Qt 6 libraries. The Qt 4 libraries are found by the <b>FindQt4</b> &lt;#module:FindQt4&gt; find-module shipped with CMake, whereas the Qt 5 and Qt 6 libraries are found using &quot;Config-file Packages&quot; shipped with Qt 5 and Qt 6. See <b><a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)&gt; for more information about CMake packages, and see the Qt cmake manual &lt;https://doc.qt.io/qt-6/cmake-manual.html&gt; for your Qt version.</p>
<p>Qt 4, Qt 5 and Qt 6 may be used together in the same <b>CMake buildsystem</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt;:</p> 
<pre>cmake_minimum_required(VERSION 3.16 FATAL_ERROR)
project(Qt4_5_6)
set(CMAKE_AUTOMOC ON)
find_package(Qt6 COMPONENTS Widgets DBus REQUIRED)
add_executable(publisher publisher.cpp)
target_link_libraries(publisher Qt6::Widgets Qt6::DBus)
find_package(Qt5 COMPONENTS Gui DBus REQUIRED)
add_executable(subscriber1 subscriber1.cpp)
target_link_libraries(subscriber1 Qt5::Gui Qt5::DBus)
find_package(Qt4 REQUIRED)
add_executable(subscriber2 subscriber2.cpp)
target_link_libraries(subscriber2 Qt4::QtGui Qt4::QtDBus)
</pre>
<p>A CMake target may not link to more than one Qt version. A diagnostic is issued if this is attempted or results from transitive target dependency evaluation.</p> <h2>QT BUILD TOOLS</h2>
<p>Qt relies on some bundled tools for code generation, such as <b>moc</b> for meta-object code generation, <b>uic</b> for widget layout and population, and <b>rcc</b> for virtual file system content generation. These tools may be automatically invoked by <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; if the appropriate conditions are met. The automatic tool invocation may be used with Qt version 4 to 6.</p> <h3>AUTOMOC</h3>
<p>The <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; target property controls whether <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; inspects the C++ files in the target to determine if they require <b>moc</b> to be run, and to create rules to execute <b>moc</b> at the appropriate time.</p>
<p>If a macro from <b>AUTOMOC_MACRO_NAMES</b> &lt;#prop_tgt:AUTOMOC_MACRO_NAMES&gt; is found in a header file, <b>moc</b> will be run on the file. The result will be put into a file named according to <b>moc_&lt;basename&gt;.cpp</b>. If the macro is found in a C++ implementation file, the moc output will be put into a file named according to <b>&lt;basename&gt;.moc</b>, following the Qt conventions. The <b>&lt;basename&gt;.moc</b> must be included by the user in the C++ implementation file with a preprocessor <b>#include</b>.</p>
<p>Included <b>moc_*.cpp</b> and <b>*.moc</b> files will be generated in the <b>&lt;AUTOGEN_BUILD_DIR&gt;/include</b> directory which is automatically added to the target's <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt;.</p> <ul> <li>This differs from CMake 3.7 and below; see their documentation for details.</li> <li>For <b>multi configuration generators</b> &lt;#prop_gbl:GENERATOR_IS_MULTI_CONFIG&gt;, the include directory is <b>&lt;AUTOGEN_BUILD_DIR&gt;/include_&lt;CONFIG&gt;</b>.</li> <li>See <b>AUTOGEN_BUILD_DIR</b> &lt;#prop_tgt:AUTOGEN_BUILD_DIR&gt;.</li>
</ul><p>Not included <b>moc_&lt;basename&gt;.cpp</b> files will be generated in custom folders to avoid name collisions and included in a separate file which is compiled into the target, named either <b>&lt;AUTOGEN_BUILD_DIR&gt;/mocs_compilation.cpp</b> or <b>&lt;AUTOGEN_BUILD_DIR&gt;/mocs_compilation_$&lt;CONFIG&gt;.cpp</b>.</p> <dl> 
<dt>•</dt> 
<dd>See <b>AUTOGEN_BUILD_DIR</b> &lt;#prop_tgt:AUTOGEN_BUILD_DIR&gt;.</dd>
</dl><p>The <b>moc</b> command line will consume the <b>COMPILE_DEFINITIONS</b> &lt;#prop_tgt:COMPILE_DEFINITIONS&gt; and <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt; target properties from the target it is being invoked for, and for the appropriate build configuration.</p>
<p>The <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; target property may be pre-set for all following targets by setting the <b>CMAKE_AUTOMOC</b> &lt;#variable:CMAKE_AUTOMOC&gt; variable. The <b>AUTOMOC_MOC_OPTIONS</b> &lt;#prop_tgt:AUTOMOC_MOC_OPTIONS&gt; target property may be populated to set options to pass to <b>moc</b>. The <b>CMAKE_AUTOMOC_MOC_OPTIONS</b> &lt;#variable:CMAKE_AUTOMOC_MOC_OPTIONS&gt; variable may be populated to pre-set the options for all following targets.</p>
<p>Additional macro names to search for can be added to <b>AUTOMOC_MACRO_NAMES</b> &lt;#prop_tgt:AUTOMOC_MACRO_NAMES&gt;.</p>
<p>Additional <b>moc</b> dependency file names can be extracted from source code by using <b>AUTOMOC_DEPEND_FILTERS</b> &lt;#prop_tgt:AUTOMOC_DEPEND_FILTERS&gt;.</p>
<p>Source C++ files can be excluded from <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; processing by enabling <b>SKIP_AUTOMOC</b> &lt;#prop_sf:SKIP_AUTOMOC&gt; or the broader <b>SKIP_AUTOGEN</b> &lt;#prop_sf:SKIP_AUTOGEN&gt;.</p> <h3>AUTOUIC</h3>
<p>The <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; target property controls whether <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; inspects the C++ files in the target to determine if they require <b>uic</b> to be run, and to create rules to execute <b>uic</b> at the appropriate time.</p>
<p>If a preprocessor <b>#include</b> directive is found which matches <b>&lt;path&gt;ui_&lt;basename&gt;.h</b>, and a <b>&lt;basename&gt;.ui</b> file exists, then <b>uic</b> will be executed to generate the appropriate file. The <b>&lt;basename&gt;.ui</b> file is searched for in the following places</p> <dl> 
<dt>1.</dt> 
<dd><b>&lt;source_dir&gt;/&lt;basename&gt;.ui</b></dd> 
<dt>2.</dt> 
<dd><b>&lt;source_dir&gt;/&lt;path&gt;&lt;basename&gt;.ui</b></dd> 
<dt>3.</dt> 
<dd><b>&lt;AUTOUIC_SEARCH_PATHS&gt;/&lt;basename&gt;.ui</b></dd> 
<dt>4.</dt> 
<dd><b>&lt;AUTOUIC_SEARCH_PATHS&gt;/&lt;path&gt;&lt;basename&gt;.ui</b></dd>
</dl><p>where <b>&lt;source_dir&gt;</b> is the directory of the C++ file and <b>AUTOUIC_SEARCH_PATHS</b> &lt;#prop_tgt:AUTOUIC_SEARCH_PATHS&gt; is a list of additional search paths.</p>
<p>The generated generated <b>ui_*.h</b> files are placed in the <b>&lt;AUTOGEN_BUILD_DIR&gt;/include</b> directory which is automatically added to the target's <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt;.</p> <ul> <li>This differs from CMake 3.7 and below; see their documentation for details.</li> <li>For <b>multi configuration generators</b> &lt;#prop_gbl:GENERATOR_IS_MULTI_CONFIG&gt;, the include directory is <b>&lt;AUTOGEN_BUILD_DIR&gt;/include_&lt;CONFIG&gt;</b>.</li> <li>See <b>AUTOGEN_BUILD_DIR</b> &lt;#prop_tgt:AUTOGEN_BUILD_DIR&gt;.</li>
</ul><p>The <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; target property may be pre-set for all following targets by setting the <b>CMAKE_AUTOUIC</b> &lt;#variable:CMAKE_AUTOUIC&gt; variable. The <b>AUTOUIC_OPTIONS</b> &lt;#prop_tgt:AUTOUIC_OPTIONS&gt; target property may be populated to set options to pass to <b>uic</b>. The <b>CMAKE_AUTOUIC_OPTIONS</b> &lt;#variable:CMAKE_AUTOUIC_OPTIONS&gt; variable may be populated to pre-set the options for all following targets. The <b>AUTOUIC_OPTIONS</b> &lt;#prop_sf:AUTOUIC_OPTIONS&gt; source file property may be set on the <b>&lt;basename&gt;.ui</b> file to set particular options for the file. This overrides options from the <b>AUTOUIC_OPTIONS</b> &lt;#prop_tgt:AUTOUIC_OPTIONS&gt; target property.</p>
<p>A target may populate the <b>INTERFACE_AUTOUIC_OPTIONS</b> &lt;#prop_tgt:INTERFACE_AUTOUIC_OPTIONS&gt; target property with options that should be used when invoking <b>uic</b>. This must be consistent with the <b>AUTOUIC_OPTIONS</b> &lt;#prop_tgt:AUTOUIC_OPTIONS&gt; target property content of the depender target. The <b>CMAKE_DEBUG_TARGET_PROPERTIES</b> &lt;#variable:CMAKE_DEBUG_TARGET_PROPERTIES&gt; variable may be used to track the origin target of such <b>INTERFACE_AUTOUIC_OPTIONS</b> &lt;#prop_tgt:INTERFACE_AUTOUIC_OPTIONS&gt;. This means that a library which provides an alternative translation system for Qt may specify options which should be used when running <b>uic</b>:</p> 
<pre>add_library(KI18n klocalizedstring.cpp)
target_link_libraries(KI18n Qt6::Core)
# KI18n uses the tr2i18n() function instead of tr().  That function is
# declared in the klocalizedstring.h header.
set(autouic_options
  -tr tr2i18n
  -include klocalizedstring.h
)
set_property(TARGET KI18n APPEND PROPERTY
  INTERFACE_AUTOUIC_OPTIONS ${autouic_options}
)
</pre>
<p>A consuming project linking to the target exported from upstream automatically uses appropriate options when <b>uic</b> is run by <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt;, as a result of linking with the <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target:</p> 
<pre>set(CMAKE_AUTOUIC ON)
# Uses a libwidget.ui file:
add_library(LibWidget libwidget.cpp)
target_link_libraries(LibWidget
  KF5::KI18n
  Qt5::Widgets
)
</pre>
<p>Source files can be excluded from <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; processing by enabling <b>SKIP_AUTOUIC</b> &lt;#prop_sf:SKIP_AUTOUIC&gt; or the broader <b>SKIP_AUTOGEN</b> &lt;#prop_sf:SKIP_AUTOGEN&gt;.</p> <h3>AUTORCC</h3>
<p>The <b>AUTORCC</b> &lt;#prop_tgt:AUTORCC&gt; target property controls whether <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; creates rules to execute <b>rcc</b> at the appropriate time on source files which have the suffix <b>.qrc</b>.</p> 
<pre>add_executable(myexe main.cpp resource_file.qrc)
</pre>
<p>The <b>AUTORCC</b> &lt;#prop_tgt:AUTORCC&gt; target property may be pre-set for all following targets by setting the <b>CMAKE_AUTORCC</b> &lt;#variable:CMAKE_AUTORCC&gt; variable. The <b>AUTORCC_OPTIONS</b> &lt;#prop_tgt:AUTORCC_OPTIONS&gt; target property may be populated to set options to pass to <b>rcc</b>. The <b>CMAKE_AUTORCC_OPTIONS</b> &lt;#variable:CMAKE_AUTORCC_OPTIONS&gt; variable may be populated to pre-set the options for all following targets. The <b>AUTORCC_OPTIONS</b> &lt;#prop_sf:AUTORCC_OPTIONS&gt; source file property may be set on the <b>&lt;name&gt;.qrc</b> file to set particular options for the file. This overrides options from the <b>AUTORCC_OPTIONS</b> &lt;#prop_tgt:AUTORCC_OPTIONS&gt; target property.</p>
<p>Source files can be excluded from <b>AUTORCC</b> &lt;#prop_tgt:AUTORCC&gt; processing by enabling <b>SKIP_AUTORCC</b> &lt;#prop_sf:SKIP_AUTORCC&gt; or the broader <b>SKIP_AUTOGEN</b> &lt;#prop_sf:SKIP_AUTOGEN&gt;.</p> <h2>THE &lt;ORIGIN&gt;_AUTOGEN TARGET</h2>
<p>The <b>moc</b> and <b>uic</b> tools are executed as part of a synthesized <b>&lt;ORIGIN&gt;_autogen</b> <b>custom target</b> &lt;#command:add_custom_target&gt; generated by CMake. By default, that <b>&lt;ORIGIN&gt;_autogen</b> target inherits the dependencies of the <b>&lt;ORIGIN&gt;</b> target (see <b>AUTOGEN_ORIGIN_DEPENDS</b> &lt;#prop_tgt:AUTOGEN_ORIGIN_DEPENDS&gt;). Target dependencies may be added to the <b>&lt;ORIGIN&gt;_autogen</b> target by adding them to the <b>AUTOGEN_TARGET_DEPENDS</b> &lt;#prop_tgt:AUTOGEN_TARGET_DEPENDS&gt; target property.</p>
<p><b>Note:</b></p> <p>If Qt 5.15 or later is used and the generator is either <b>Ninja</b> &lt;#generator:Ninja&gt; or Makefile Generators &lt;#makefile-generators&gt;, see The &lt;ORIGIN&gt;_autogen_timestamp_deps target.</p><h2>THE &lt;ORIGIN&gt;_AUTOGEN_TIMESTAMP_DEPS TARGET</h2>
<p>If Qt 5.15 or later is used and the generator is either <b>Ninja</b> &lt;#generator:Ninja&gt; or Makefile Generators &lt;#makefile-generators&gt;, the <b>&lt;ORIGIN&gt;_autogen_timestamp_deps</b> target is also created in addition to the &lt;ORIGIN&gt;_autogen target. This target does not have any sources or commands to execute, but it has dependencies that were previously inherited by the pre-Qt 5.15 &lt;ORIGIN&gt;_autogen target. These dependencies will serve as a list of order-only dependencies for the custom command, without forcing the custom command to re-execute.</p> <h2>VISUAL STUDIO GENERATORS</h2>
<p>When using the Visual Studio Generators &lt;#visual-studio-generators&gt;, CMake generates a <b>PRE_BUILD</b> <b>custom command</b> &lt;#command:add_custom_command&gt; instead of the &lt;ORIGIN&gt;_autogen <b>custom target</b> &lt;#command:add_custom_target&gt; (for <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; and <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt;). This isn't always possible though and an &lt;ORIGIN&gt;_autogen <b>custom target</b> &lt;#command:add_custom_target&gt; is used, when either</p> <ul> <li>the <b>&lt;ORIGIN&gt;</b> target depends on <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; files which aren't excluded from <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; and <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; by <b>SKIP_AUTOMOC</b> &lt;#prop_sf:SKIP_AUTOMOC&gt;, <b>SKIP_AUTOUIC</b> &lt;#prop_sf:SKIP_AUTOUIC&gt;, <b>SKIP_AUTOGEN</b> &lt;#prop_sf:SKIP_AUTOGEN&gt; or <b>CMP0071</b> &lt;#policy:CMP0071&gt;</li> <li><b>AUTOGEN_TARGET_DEPENDS</b> &lt;#prop_tgt:AUTOGEN_TARGET_DEPENDS&gt; lists a source file</li> <li><b>CMAKE_GLOBAL_AUTOGEN_TARGET</b> &lt;#variable:CMAKE_GLOBAL_AUTOGEN_TARGET&gt; is enabled</li>
</ul><h2>QTMAIN.LIB ON WINDOWS</h2>
<p>The Qt 4 and 5 <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets for the QtGui libraries specify that the qtmain.lib static library shipped with Qt will be linked by all dependent executables which have the <b>WIN32_EXECUTABLE</b> &lt;#prop_tgt:WIN32_EXECUTABLE&gt; enabled.</p>
<p>To disable this behavior, enable the <b>Qt5_NO_LINK_QTMAIN</b> target property for Qt 5 based targets or <b>QT4_NO_LINK_QTMAIN</b> target property for Qt 4 based targets.</p> 
<pre>add_executable(myexe WIN32 main.cpp)
target_link_libraries(myexe Qt4::QtGui)
add_executable(myexe_no_qtmain WIN32 main_no_qtmain.cpp)
set_property(TARGET main_no_qtmain PROPERTY QT4_NO_LINK_QTMAIN ON)
target_link_libraries(main_no_qtmain Qt4::QtGui)
</pre>
<h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
