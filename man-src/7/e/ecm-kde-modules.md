---
title: "ecm-kde-modules(7)"
name: "ecm-kde-modules"
section: "7"
letter: "e"
url: "/docs/linux/man/7-ecm-kde-modules/"
description: "ecm-kde-modules – ECM KDE Modules Reference"
---

<p>ecm-kde-modules – ECM KDE Modules Reference</p> <h2>INTRODUCTION</h2>
<p>Extra CMake Modules (ECM) provides several modules that provide default settings (like installation directories, compiler flags and other CMake options) aimed at software produced by the KDE modules; these are documented here. ECM also provides modules with more general functionality, documented in <b><a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)&gt;, and ones that extend the functionality of the <b>find_package</b> command, documented in <b><a href="/docs/linux/man/7-ecm-find-modules/">ecm-find-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-find-modules/">ecm-find-modules</a>(7)&gt;.</p>
<p>To use these modules, you need to tell CMake to find the ECM package, and then add either <b>${ECM_MODULE_PATH}</b> or <b>${ECM_KDE_MODULE_DIR}</b> to the <b>CMAKE_MODULE_PATH</b> variable:</p> 
<pre>find_package(ECM REQUIRED NO_MODULE)
set(CMAKE_MODULE_PATH ${ECM_MODULE_DIR})
</pre>
<p>Using <b>${ECM_MODULE_PATH}</b> will also make the other types of modules available.</p> <h2>ALL KDE MODULES</h2> <h3>KDECMakeSettings</h3>
<p>Changes various CMake settings to what the KDE community views as more sensible defaults.</p>
<p>It is recommended to include this module with the <b>NO_POLICY_SCOPE</b> flag, otherwise you may get spurious warnings with some versions of CMake.</p>
<p>It is split into three parts, which can be independently disabled if desired.</p> <h3>Runtime Paths</h3>
<p>The default runtime path (used on Unix systems to search for dynamically-linked libraries) is set to include the location that libraries will be installed to (as set in <b>LIB_INSTALL_DIR</b> or, if the former is not set, <b>KDE_INSTALL_LIBDIR</b>), and also the linker search path.</p>
<p><b>Note:</b></p> <p><b>LIB_INSTALL_DIR</b> or alternatively <b>KDE_INSTALL_LIBDIR</b> needs to be set before including this module. Typically, this is done by including the <b>KDEInstallDirs</b> &lt;#kde-module:KDEInstallDirs&gt; module.</p><p>This section can be disabled by setting <b>KDE_SKIP_RPATH_SETTINGS</b> to <b>TRUE</b> before including this module.</p> <h3>Testing</h3>
<p>Testing is enabled by default, and an option <b>BUILD_TESTING</b> is provided for users to control this. See the CTest module documentation in the CMake manual for more details.</p>
<p>This section can be disabled by setting <b>KDE_SKIP_TEST_SETTINGS</b> to <b>TRUE</b> before including this module.</p> <h3>Build Settings</h3>
<p>Various CMake build defaults are altered, such as searching source and build directories for includes first, enabling automoc by default.</p>
<p>When <b>find_package(ECM 5.38)</b> or higher is called, this also selects a layout for the build dir that helps running executables without installing: all executables are built into a toplevel “bin” dir, making it possible to find helper binaries, and to find uninstalled plugins (provided that you use <b>kcoreaddons_add_plugin()</b> or set <b>LIBRARY_OUTPUT_DIRECTORY</b> as documented on &lt;https://community.kde.org/Guidelines_and_HOWTOs/Making_apps_run_uninstalled&gt;).</p>
<p>This section can be disabled by setting <b>KDE_SKIP_BUILD_SETTINGS</b> to <b>TRUE</b> before including this module.</p>
<p>This section also provides an <b>uninstall</b> target that can be individually disabled by setting <b>KDE_SKIP_UNINSTALL_TARGET</b> to <b>TRUE</b> before including this module.</p>
<p>By default on OS X, X11 and XCB related detections are disabled. However if the need would arise to use these technologies, the detection can be enabled by setting <b>APPLE_FORCE_X11</b> to <b>ON</b>.</p>
<p>A warning is printed for the developer to know that the detection is disabled on OS X. This message can be turned off by setting <b>APPLE_SUPPRESS_X11_WARNING</b> to <b>ON</b>.</p>
<p>Since pre-1.0.0.</p>
<p><b>ENABLE_CLAZY</b> option is added (<b>OFF</b> by default) when clang is being used. Turning this option on will force clang to load the clazy plugins for richer warnings on Qt-related code.</p>
<p>If clang is not being used, this won’t have an effect. See &lt;https://commits.kde.org/clazy?path=README.md&gt;</p>
<p>Since 5.17.0</p> <ul> <li><b>uninstall</b> target functionality since 1.7.0</li> <li><b>APPLE_FORCE_X11</b> option since 5.14.0 (detecting X11 was previously the default behavior)</li> <li><b>APPLE_SUPPRESS_X11_WARNING</b> option since 5.14.0</li> <li><b>CMAKE_AUTORCC</b> enabled by default when supported by CMake (&gt;= 3.0) since 5.62.0</li>
</ul><p>Since 6.25.0</p>
<p>Disable <b>CMAKE_CXX_SCAN_FOR_MODULES</b> by default.</p> <h3>Translations (deprecated)</h3>
<p>A fetch-translations target will be set up that will download translations for projects using l10n.kde.org.</p>
<p><b>KDE_L10N_BRANCH</b> will be responsible for choosing which l10n branch to use for the translations.</p>
<p><b>KDE_L10N_AUTO_TRANSLATIONS</b> (<b>OFF</b> by default) will indicate whether translations should be downloaded when building the project.</p>
<p>Since 5.34.0</p>
<p><b>KDE_L10N_SYNC_TRANSLATIONS</b> (<b>OFF</b> by default) will download the translations at configuration time instead of build time.</p>
<p>Since 5.50.0</p>
<p>All <b>KDE_L10N_*</b> options have been deprecated since 5.102.0, as translations are meanwhile present inside the source code repositories.</p> <h3>KDEClangFormat</h3>
<p>This module provides a functionality to format the source code of your repository according to a predefined KDE clang-format file.</p>
<p>This module provides the following function:</p> 
<pre>kde_clang_format(&lt;files&gt;)
</pre>
<p>Using this function will create a clang-format target that will format all <b>&lt;files&gt;</b> passed to the function with the predefined KDE clang-format style. To format the files you have to invoke the target with <b>make clang-format</b> or <b>ninja clang-format</b>. Once the project is formatted it is recommended to enforce the formatting using a pre-commit hook, this can be done using <b>KDEGitCommitHooks</b> &lt;#kde-module:KDEGitCommitHooks&gt;.</p>
<p>The <b>.clang-format</b> file from ECM will be copied to the source directory. This file should not be added to version control. It is recommended to add it to the <b>.gitignore</b> file: <b>/.clang-format</b>.</p>
<p>Since 5.79: If the source folder already contains a .clang-format file it is not overwritten. Since version 5.80 this function is called by default in <b>KDEFrameworkCompilerSettings</b> &lt;#kde-module:KDEFrameworkCompilerSettings&gt;. If directories should be excluded from the formatting a .clang-format file with <b>DisableFormat: true</b> and <b>SortIncludes: false</b> should be created.</p>
<p>Example usage:</p> 
<pre>include(KDEClangFormat)
file(GLOB_RECURSE ALL_CLANG_FORMAT_SOURCE_FILES *.cpp *.h *.hpp *.c)
kde_clang_format(${ALL_CLANG_FORMAT_SOURCE_FILES})
</pre>
<p>To exclude directories from the formatting add a <b>.clang-format</b> file in the directory with the following contents:</p> 
<pre>DisableFormat: true
SortIncludes: false
</pre>
<p>Since 5.64</p> <h3>KDECompilerSettings</h3>
<p>Set useful compile and link flags for C++ (and C) code.</p>
<p>Enables many more warnings than the default, and sets stricter modes for some compiler features. By default, exceptions are disabled; <b>kde_target_enable_exceptions()</b> can be used to re-enable them for a specific target.</p>
<p><b>Note:</b></p> <p>It is recommended to include this module with the <b>NO_POLICY_SCOPE</b> flag, otherwise you may get spurious warnings with some versions of CMake.</p><p>Since 5.85 newer settings are controlled by a variable <b>KDE_COMPILERSETTINGS_LEVEL</b>, taking an ECM version as value. That version can not be greater than the minimum required ECM version. The settings which are default at that version will then be used, but can be overridden by more fine-grained controls (see respective settings). This variable needs to be set before including this module, otherwise defaults to the minimum required ECM version.</p> <h3>Modern code</h3>
<p>The following CMake C standard default variables are set:</p>
<p>For <b>KDE_COMPILERSETTINGS_LEVEL</b> &gt;= 5.85:</p> <ul> <li><b>CMAKE_C_STANDARD</b>: <b>99</b></li> <li><b>CMAKE_C_STANDARD_REQUIRED</b>: <b>TRUE</b></li> <li><b>CMAKE_C_EXTENSIONS</b>: <b>OFF</b></li>
</ul><p>Otherwise:</p> <ul> <li><b>CMAKE_C_STANDARD</b>: <b>90</b></li> <li><b>CMAKE_C_STANDARD_REQUIRED</b>: not modified</li> <li><b>CMAKE_C_EXTENSIONS</b>: not modified</li>
</ul><p>If the variable <b>CMAKE_C_STANDARD</b> is already set when including this module, none of the above variables will be modified.</p>
<p>The following CMake C++ standard default variables are set:</p>
<p>For <b>KDE_COMPILERSETTINGS_LEVEL</b> &gt;= 6.13:</p> <ul> <li><b>CMAKE_CXX_STANDARD</b>: <b>20</b></li> <li><b>CMAKE_CXX_STANDARD_REQUIRED</b>: <b>TRUE</b></li> <li><b>CMAKE_CXX_EXTENSIONS</b>: <b>OFF</b></li>
</ul><p>For <b>KDE_COMPILERSETTINGS_LEVEL</b> &gt;= 5.85:</p> <ul> <li><b>CMAKE_CXX_STANDARD</b>: <b>17</b></li> <li><b>CMAKE_CXX_STANDARD_REQUIRED</b>: <b>TRUE</b></li> <li><b>CMAKE_CXX_EXTENSIONS</b>: <b>OFF</b></li>
</ul><p>Otherwise:</p> <ul> <li><b>CMAKE_CXX_STANDARD</b>: <b>11</b></li> <li><b>CMAKE_CXX_STANDARD_REQUIRED</b>: <b>TRUE</b></li> <li><b>CMAKE_CXX_EXTENSIONS</b>: not modified.</li>
</ul><p>If the variable <b>CMAKE_CXX_STANDARD</b> is already set when including this module, none of the above variables will be modified.</p>
<p>The following C++ compiler flags are set:</p> <ul> <li><b>-pedantic</b> (GNU and Clang compilers, since 5.85) <p>Can be disabled by setting <b>KDE_SKIP_PEDANTIC_WARNINGS_SETTINGS</b> to <b>TRUE</b> before including this module (default is <b>FALSE</b> for <b>KDE_COMPILERSETTINGS_LEVEL</b> &gt;= 5.85, <b>TRUE</b> otherwise).</p> </li> <li><b>-Wmissing-include-dirs</b> (GNU compilers, since 5.85) <p>Can be disabled by setting <b>KDE_SKIP_MISSING_INCLUDE_DIRS_WARNINGS_SETTINGS</b> to <b>TRUE</b> before including this module (default is <b>FALSE</b> for <b>KDE_COMPILERSETTINGS_LEVEL</b> &gt;= 5.85, <b>TRUE</b> otherwise).</p> </li> <li><b>-Wzero-as-null-pointer-constant</b> (GNU and Clang compilers, since 5.85) <p>Can be disabled by setting <b>KDE_SKIP_NULLPTR_WARNINGS_SETTINGS</b> to <b>TRUE</b> before including this module (default is <b>FALSE</b> for <b>KDE_COMPILERSETTINGS_LEVEL</b> &gt;= 5.85, <b>TRUE</b> otherwise).</p> </li> <li><b>-Werror=undef</b> (GNU and Clang compilers, since 5.96.0)</li> <li>Qt related preprocessor definitions (since 5.85.0):</li>
</ul> <ul> <li><b>-DQT_NO_CAST_TO_ASCII</b></li> <li><b>-DQT_NO_CAST_FROM_ASCII</b></li> <li><b>-DQT_NO_URL_CAST_FROM_STRING</b></li> <li><b>-DQT_NO_CAST_FROM_BYTEARRAY</b></li> <li><b>-DQT_USE_QSTRINGBUILDER</b></li> <li><b>-DQT_NO_NARROWING_CONVERSIONS_IN_CONNECT</b></li> <li><b>-DQT_NO_KEYWORDS</b></li> <li><b>-DQT_NO_FOREACH</b></li> <li><b>-DQT_STRICT_ITERATORS</b> <p>Strict iterators are not enabled on Windows, because they lead to a link error when application code iterates over a QVector&lt;QPoint&gt; for instance, unless Qt itself was also built with strict iterators. See example at &lt;https://bugreports.qt.io/browse/AUTOSUITE-946&gt;</p> </li>
</ul>
<p>Can be controlled by setting <b>KDE_QT_MODERNCODE_DEFINITIONS_LEVEL</b> to the version of ECM where the wanted set of definitions has been added before including this module (default is <b>KDE_COMPILERSETTINGS_LEVEL</b>). To disable individual definitions instead use <b>remove_definitions()</b> directly after including this module.</p><h3>Functions</h3>
<p>This module provides the following functions:</p> 
<pre>kde_source_files_enable_exceptions([file1 [file2 [...]]])
</pre>
<p>Enables exceptions for specific source files. This should not be used on source files in a language other than C++.</p> 
<pre>kde_target_enable_exceptions(target &lt;INTERFACE|PUBLIC|PRIVATE&gt;)
</pre>
<p>Enables exceptions for a specific target. This should not be used on a target that has source files in a language other than C++.</p> 
<pre>kde_enable_exceptions()
</pre>
<p>Enables exceptions for C++ source files compiled for the CMakeLists.txt file in the current directory and all subdirectories.</p> <h3>Variables</h3>
<p>Inclusion of this module defines the following variables:</p> <dl> 
<dt><b><b>ENABLE_BSYMBOLICFUNCTIONS</b></b></dt> 
<dd>indicates whether we make use of <b>-Bsymbolic-functions</b> for linking. It ensures libraries bind global function references locally rather than at runtime. This option only has an effect on ELF-based systems. <p>The option is disabled by default except when using <b>KDEFrameworkCompilerSettings</b> &lt;#kde-module:KDEFrameworkCompilerSettings&gt; where it’s enabled. Projects can enable it by calling <b>set(ENABLE_BSYMBOLICFUNCTIONS ON)</b> or passing <b>-DENABLE BSYMBOLICFUNCTIONS=ON</b> when configuring the build directory.</p> <p>Since 5.85</p> </dd> 
<dt><b><b>ECM_FORCE_ASSERTS</b></b></dt> 
<dd>Enable Q_ASSERT regardless of <b>CMAKE_BUILD_TYPE</b>. Off by default. <p>Since 6.24</p> </dd>
</dl><p>Example usages:</p> 
<pre># needing some macro/feature only available with ECM 5.80.0
find_package(ECM 5.80.0 NO_MODULE)
# requiring ECM 5.80.0 above will default KDE_COMPILERSETTINGS_LEVEL also to 5.80.0,
# thus not activate any newer settings
include(KDECompilerSettings NO_POLICY_SCOPE)
</pre>

<pre># needing some macro/feature only available with ECM 5.87.0
find_package(ECM 5.87.0 NO_MODULE)
# project uses settings default as of KDECompilerSettings in ECM 5.85.0
set(KDE_COMPILERSETTINGS_LEVEL 5.85.0)
include(KDECompilerSettings NO_POLICY_SCOPE)
</pre>

<pre># needing some macro/feature only available with ECM 5.87.0
find_package(ECM 5.87.0 NO_MODULE)
# project mainly uses settings default as of KDECompilerSettings in ECM 5.85.0
# with some small twisting
set(KDE_COMPILERSETTINGS_LEVEL 5.85.0)
# not ready yet for pedantic compilers
set(KDE_SKIP_PEDANTIC_WARNINGS_SETTINGS TRUE)
# avoid any Qt definitions
set(KDE_QT_MODERNCODE_DEFINITIONS_LEVEL 5.84.0)
include(KDECompilerSettings NO_POLICY_SCOPE)
</pre>

<pre># needing some macro/feature only available with ECM 5.85.0
find_package(ECM 5.85.0 NO_MODULE)
# requiring ECM 5.85.0 above will default KDE_COMPILERSETTINGS_LEVEL also to 5.85.0,
# which again defaults KDE_QT_MODERNCODE_DEFINITIONS_LEVEL also to 5.85.0
include(KDECompilerSettings NO_POLICY_SCOPE)
# project is fine with almost all added Qt definitions as of 5.85.0, but not these ones:
remove_definitions(
    -DQT_NO_KEYWORDS
    -DQT_NO_FOREACH
)
</pre>
<p>Since pre-1.0.0.</p> <h3>KDEFrameworkCompilerSettings</h3>
<p>Set stricter compile and link flags for KDE Frameworks modules.</p>
<p><b>Warning:</b></p> <p>Do not use this module for software which is not part of KDE-Frameworks. There is no guarantee for backward-compatibility in newer versions.</p><p>The <b>KDECompilerSettings</b> &lt;#kde-module:KDECompilerSettings&gt; module is included and, in addition, various defines that affect the Qt libraries are set to enforce certain conventions.</p>
<p>For example, constructions like <b>QString(&quot;foo&quot;)</b> are prohibited, instead forcing the use of QLatin1String or QStringLiteral, and some Qt-defined keywords like signals and slots will not be defined.</p>
<p><b>Note:</b></p> <p>It is recommended to include this module with the NO_POLICY_SCOPE flag, otherwise you may get spurious warnings with some versions of CMake.</p><p>Since pre-1.0.0.</p> <h3>KDEGitCommitHooks</h3>
<p>This module provides a functionality to enforce formatting or in the future other QS checks.</p>
<p>This module provides the following function:</p> 
<pre>kde_configure_git_pre_commit_hook(
   CHECKS &lt;check1&gt; [&lt;check2&gt; [...]
   [CUSTOM_SCRIPTS [&lt;script paths&gt; [&lt;script paths&gt; ...]]] # since 5.109
)
</pre>
<p>This function will create a pre-commit hook which contains all the given checks. In addition to that, you can pass in paths to custom scripts that will be run as the pre-commit hook. If a custom hooks directory is set via <b>core.hooksPath</b>, a warning is issued.</p>
<p>The created pre-commit script will also execute any custom user-provided scripts located in .git/hooks/pre-commit.d directory.</p>
<p>Checks:</p> <ul> <li><b>CLANG_FORMAT</b> With this check enabled the <b>git clang-format</b> tool will be used to make sure that the changed parts are properly formatted. In case the changes are not properly formatted an error message with the command to preview the formatting changes and to format the files in place will be displayed. This tool will reuse the existing <b>.clang-format</b> file, in case you want to use the one provided by ECM you can include <b>include(KDEClangFormat)</b> which will copy the file to the source dir. It is also recommended to reformat the entire project before enforcing the formatting using this commit hook.</li> <li><b>JSON_SCHEMA</b> Since 5.110, uses the check-jsonschema CLI tool to ensure that all files are valid JSON and match the KPluginMetaData spec. This only applied if the JSON file has a “KPlugin” object in its root. To ignore invalid files, for example for testing error handling, given files can be excluded in the .kde-ci.yml file Define Options.json-validate-ignore with an array of the files you want to ignore</li>
</ul><p>Example usage:</p> 
<pre>include(KDEGitCommitHooks)
kde_configure_git_pre_commit_hook(CHECKS JSON_SCHEMA CLANG_FORMAT)
</pre>
<p>Since 5.79</p> <h3>KDEInstallDirs</h3>
<p>Compatibility wrapper around <b>KDEInstallDirs5</b> &lt;#kde-module:KDEInstallDirs5&gt;.</p>
<p>Since 5.82.0, prior to that equivalent to <b>KDEInstallDirs5</b> &lt;#kde-module:KDEInstallDirs5&gt;.</p> <h3>KDEInstallDirs5</h3>
<p>Define KDE standard installation directories for Qt5/KF5 based software.</p>
<p>Note that none of the variables defined by this module provide any information about the location of already-installed KDE software.</p>
<p>Also sets <b>CMAKE_INSTALL_PREFIX</b> to the installation prefix of ECM, unless that variable has been already explicitly set by something else (since 5.61 and with CMake &gt;= 3.7).</p>
<p>Inclusion of this module defines the following variables:</p> <dl> 
<dt><b><b>KDE_INSTALL_&lt;dir&gt;</b></b></dt> 
<dd>destination for files of a given type</dd> 
<dt><b><b>KDE_INSTALL_FULL_&lt;dir&gt;</b></b></dt> 
<dd>corresponding absolute path</dd>
</dl><p>where <b>&lt;dir&gt;</b> is one of (default values in parentheses and alternative, deprecated variable name in square brackets):</p> <dl> 
<dt><b><b>BUNDLEDIR</b></b></dt> 
<dd>application bundles (<b>/Applications/KDE</b>) [<b>BUNDLE_INSTALL_DIR</b>]</dd> 
<dt><b><b>EXECROOTDIR</b></b></dt> 
<dd>executables and libraries (<b>&lt;empty&gt;</b>) [<b>EXEC_INSTALL_PREFIX</b>]</dd> 
<dt><b><b>BINDIR</b></b></dt> 
<dd>user executables (<b>EXECROOTDIR/bin</b>) [<b>BIN_INSTALL_DIR</b>]</dd> 
<dt><b><b>SBINDIR</b></b></dt> 
<dd>system admin executables (<b>EXECROOTDIR/sbin</b>) [<b>SBIN_INSTALL_DIR</b>]</dd> 
<dt><b><b>LIBDIR</b></b></dt> 
<dd>object code libraries (<b>EXECROOTDIR/lib</b>, <b>EXECROOTDIR/lib64</b> or <b>EXECROOTDIR/lib/&lt;multiarch-tuple</b> on Debian) [<b>LIB_INSTALL_DIR</b>]</dd> 
<dt><b><b>LIBEXECDIR</b></b></dt> 
<dd>executables for internal use by programs and libraries (<b>BINDIR</b> on Windows, <b>LIBDIR/libexec</b> otherwise) [<b>LIBEXEC_INSTALL_DIR</b>]</dd> 
<dt><b><b>CMAKEPACKAGEDIR</b></b></dt> 
<dd>CMake packages, including config files (<b>LIBDIR/cmake</b>) [<b>CMAKECONFIG_INSTALL_PREFIX</b>]</dd> 
<dt><b><b>QTPLUGINDIR</b></b></dt> 
<dd>Qt plugins (<b>LIBDIR/plugins</b> or qmake-qt5’s <b>QT_INSTALL_PLUGINS</b>) [<b>QT_PLUGIN_INSTALL_DIR</b>]</dd> 
<dt><b><b>PLUGINDIR</b></b></dt> 
<dd>Plugins (<b>QTPLUGINDIR</b>) [<b>PLUGIN_INSTALL_DIR</b>]</dd> 
<dt><b><b>QTQUICKIMPORTSDIR</b></b></dt> 
<dd>QtQuick1 imports (<b>QTPLUGINDIR/imports</b> or qmake-qt5’s <b>QT_INSTALL_IMPORTS</b>) [<b>IMPORTS_INSTALL_DIR</b>]</dd> 
<dt><b><b>QMLDIR</b></b></dt> 
<dd>QtQuick2 imports (<b>LIBDIR/qml</b> or qmake-qt5’s <b>QT_INSTALL_QML</b>) [<b>QML_INSTALL_DIR</b>]</dd> 
<dt><b><b>INCLUDEDIR</b></b></dt> 
<dd>C and C++ header files (<b>include</b>) [<b>INCLUDE_INSTALL_DIR</b>]</dd> 
<dt><b><b>LOCALSTATEDIR</b></b></dt> 
<dd>modifiable single-machine data (<b>var</b>)</dd> 
<dt><b><b>SHAREDSTATEDIR</b></b></dt> 
<dd>modifiable architecture-independent data (<b>com</b>)</dd> 
<dt><b><b>DATAROOTDIR</b></b></dt> 
<dd>read-only architecture-independent data root (<b>BINDIR/data</b> on Windows, <b>share</b> otherwise) [<b>SHARE_INSTALL_PREFIX</b>]</dd> 
<dt><b><b>DATADIR</b></b></dt> 
<dd>read-only architecture-independent data (<b>DATAROOTDIR</b>) [<b>DATA_INSTALL_DIR</b>]</dd> 
<dt><b><b>DOCBUNDLEDIR</b></b></dt> 
<dd>documentation bundles generated using kdoctools (<b>DATAROOTDIR/doc/HTML</b>) [<b>HTML_INSTALL_DIR</b>]</dd> 
<dt><b><b>KCFGDIR</b></b></dt> 
<dd>kconfig description files (<b>DATAROOTDIR/config.kcfg</b>) [<b>KCFG_INSTALL_DIR</b>]</dd> 
<dt><b><b>KCONFUPDATEDIR</b></b></dt> 
<dd>kconf_update scripts (<b>DATAROOTDIR/kconf_update</b>) [<b>KCONF_UPDATE_INSTALL_DIR</b>]</dd> 
<dt><b><b>KSERVICES5DIR</b> or (since 5.89) <b>KSERVICESDIR</b></b></dt> 
<dd>services for KDE Frameworks 5 (<b>DATAROOTDIR/kservices5</b>) [<b>SERVICES_INSTALL_DIR</b>]</dd> 
<dt><b><b>KSERVICETYPES5DIR</b> or (since 5.89) <b>KSERVICETYPESDIR</b></b></dt> 
<dd>service types for KDE Frameworks 5 (<b>DATAROOTDIR/kservicetypes5</b>) [<b>SERVICETYPES_INSTALL_DIR</b>]</dd> 
<dt><b><b>KXMLGUI5DIR</b> or (since 5.89) <b>KXMLGUIDIR</b></b></dt> 
<dd>kxmlgui .rc files (<b>DATAROOTDIR/kxmlgui5</b>) [<b>KXMLGUI_INSTALL_DIR</b>]</dd> 
<dt><b><b>KAPPTEMPLATESDIR</b></b></dt> 
<dd>KAppTemplate and KDevelop templates (<b>DATAROOTDIR/kdevappwizard/templates</b>) [<b>KDE_INSTALL_KTEMPLATESDIR</b>] Since 5.77.</dd> 
<dt><b><b>KFILETEMPLATESDIR</b></b></dt> 
<dd>KDevelop file templates (<b>DATAROOTDIR/kdevfiletemplates/templates</b>) Since 5.77.</dd> 
<dt><b><b>KNOTIFY5RCDIR</b> or (since 5.89) <b>KNOTIFYRCDIR</b></b></dt> 
<dd>knotify description files (<b>DATAROOTDIR/knotifications5</b>) [<b>KNOTIFYRC_INSTALL_DIR</b>]</dd> 
<dt><b><b>ICONDIR</b></b></dt> 
<dd>icons (<b>DATAROOTDIR/icons</b>) [<b>ICON_INSTALL_DIR</b>]</dd> 
<dt><b><b>LOCALEDIR</b></b></dt> 
<dd>locale-dependent data (<b>DATAROOTDIR/locale</b>) [<b>LOCALE_INSTALL_DIR</b>]</dd> 
<dt><b><b>SOUNDDIR</b></b></dt> 
<dd>sound files (<b>DATAROOTDIR/sounds</b>) [<b>SOUND_INSTALL_DIR</b>]</dd> 
<dt><b><b>TEMPLATEDIR</b></b></dt> 
<dd>templates (<b>DATAROOTDIR/templates</b>) [<b>TEMPLATES_INSTALL_DIR</b>]</dd> 
<dt><b><b>WALLPAPERDIR</b></b></dt> 
<dd>desktop wallpaper images (<b>DATAROOTDIR/wallpapers</b>) [<b>WALLPAPER_INSTALL_DIR</b>]</dd> 
<dt><b><b>APPDIR</b></b></dt> 
<dd>application desktop files (<b>DATAROOTDIR/applications</b>) Since 1.1.0. [<b>XDG_APPS_INSTALL_DIR</b>]</dd> 
<dt><b><b>DESKTOPDIR</b></b></dt> 
<dd>desktop directories (<b>DATAROOTDIR/desktop-directories</b>) [<b>XDG_DIRECTORY_INSTALL_DIR</b>]</dd> 
<dt><b><b>MIMEDIR</b></b></dt> 
<dd>mime description files (<b>DATAROOTDIR/mime/packages</b>) [<b>XDG_MIME_INSTALL_DIR</b>]</dd> 
<dt><b><b>METAINFODIR</b></b></dt> 
<dd>AppStream component metadata files (<b>DATAROOTDIR/metainfo</b>)</dd> 
<dt><b><b>QTQCHDIR</b></b></dt> 
<dd>documentation bundles in QCH format for Qt-extending libraries (<b>DATAROOTDIR/doc/qch</b> or qmake-qt5’s <b>QT_INSTALL_DOCS</b>) Since 5.36.0.</dd> 
<dt><b><b>QCHDIR</b></b></dt> 
<dd>documentation bundles in QCH format (<b>DATAROOTDIR/doc/qch</b>) Since 5.36.0.</dd> 
<dt><b><b>MANDIR</b></b></dt> 
<dd>man documentation (<b>DATAROOTDIR/man</b>) [<b>MAN_INSTALL_DIR</b>]</dd> 
<dt><b><b>INFODIR</b></b></dt> 
<dd>info documentation (<b>DATAROOTDIR/info</b>)</dd> 
<dt><b><b>DBUSDIR</b></b></dt> 
<dd>D-Bus (<b>DATAROOTDIR/dbus-1</b>)</dd> 
<dt><b><b>DBUSINTERFACEDIR</b></b></dt> 
<dd>D-Bus interfaces (<b>DBUSDIR/interfaces</b>) [<b>DBUS_INTERFACES_INSTALL_DIR</b>]</dd> 
<dt><b><b>DBUSSERVICEDIR</b></b></dt> 
<dd>D-Bus session services (<b>DBUSDIR/services</b>) [<b>DBUS_SERVICES_INSTALL_DIR</b>]</dd> 
<dt><b><b>DBUSSYSTEMSERVICEDIR</b></b></dt> 
<dd>D-Bus system services (<b>DBUSDIR/system-services</b>) [<b>DBUS_SYSTEM_SERVICES_INSTALL_DIR</b>]</dd> 
<dt><b><b>SYSCONFDIR</b></b></dt> 
<dd>read-only single-machine data (<b>etc</b>, or <b>/etc</b> if <b>CMAKE_INSTALL_PREFIX</b> is <b>/usr</b>) [<b>SYSCONF_INSTALL_DIR</b>]</dd> 
<dt><b><b>CONFDIR</b></b></dt> 
<dd>application configuration files (<b>SYSCONFDIR/xdg</b>) [<b>CONFIG_INSTALL_DIR</b>]</dd> 
<dt><b><b>AUTOSTARTDIR</b></b></dt> 
<dd>autostart files (<b>CONFDIR/autostart</b>) [<b>AUTOSTART_INSTALL_DIR</b>]</dd> 
<dt><b><b>LOGGINGCATEGORIESDIR</b></b></dt> 
<dd>Qt logging categories files directory (<b>DATAROOTDIR/qlogging-categories5</b>) Since 5.59.0</dd> 
<dt><b><b>JARDIR</b></b></dt> 
<dd>Java AAR/JAR files for Android. Since 5.62.0</dd> 
<dt><b><b>SYSTEMDUNITDIR</b></b></dt> 
<dd>Systemd Units (<b>lib/systemd</b>) [<b>SYSTEMD_UNIT_INSTALL_DIR</b>]. Since 5.65</dd> 
<dt><b><b>SYSTEMDUSERUNITDIR</b></b></dt> 
<dd>Systemd User Units (<b>lib/systemd/user</b>) [<b>SYSTEMD_USER_UNIT_INSTALL_DIR</b>]. Since 5.65</dd> 
<dt><b><b>ZSHAUTOCOMPLETEDIR</b></b></dt> 
<dd>Zsh functions and autocompletion definitions (<b>zsh/site-functions</b>) Since 5.101</dd>
</dl><p>If <b>KDE_INSTALL_USE_QT_SYS_PATHS</b> is set to <b>TRUE</b> before including this module, the default values for some variables are instead queried from Qt5’s qmake (where mentioned in the parentheses above). If not set, it will default to <b>TRUE</b> if Qt5’s qmake is found and it’s <b>QT_INSTALL_PREFIX</b> is the same as <b>CMAKE_INSTALL_PREFIX</b>, otherwise default to <b>FALSE</b>. This variable should NOT be set from within CMakeLists.txt files, instead is intended to be set manually when configuring a project which uses KDEInstallDirs (e.g. by packagers).</p>
<p>If <b>KDE_INSTALL_DIRS_NO_DEPRECATED</b> is set to <b>TRUE</b> before including this module, the deprecated variables (listed in the square brackets above) are not defined.</p>
<p>In addition, for each <b>KDE_INSTALL_*</b> variable, an equivalent <b>CMAKE_INSTALL_*</b> variable is defined. If <b>KDE_INSTALL_DIRS_NO_DEPRECATED</b> is set to <b>TRUE</b>, only those variables defined by the <b>GNUInstallDirs</b> module (shipped with CMake) are defined. If <b>KDE_INSTALL_DIRS_NO_CMAKE_VARIABLES</b> is set to <b>TRUE</b>, no variables with a <b>CMAKE_</b> prefix will be defined by this module (other than <b>CMAKE_INSTALL_DEFAULT_COMPONENT_NAME</b> - see below).</p>
<p>The <b>KDE_INSTALL_&lt;dir&gt;</b> variables (or their <b>CMAKE_INSTALL_&lt;dir&gt;</b> or deprecated counterparts) may be passed to the <b>DESTINATION</b> options of <b>install()</b> commands for the corresponding file type. They are set in the CMake cache, and so the defaults above can be overridden by users.</p>
<p>Note that if the <b>KDE_INSTALL_&lt;dir&gt;</b>, <b>CMAKE_INSTALL_&lt;dir&gt;</b> or deprecated form of the variable are set before <b>include(KDEInstallDirs)</b>, they won’t be overwritten by <b>KDEInstallDirs</b>. This is useful if you eg. want to use CMake command line variable definitions to set custom values. There are however some other implications you need to be aware of: <b>GNUInstallDirs</b> defines <b>CMAKE_INSTALL_&lt;dir&gt;</b> variables, before hence <b>KDEInstallDirs</b> will not overwrite them if it is included later. In most cases this is unintended and if you need to include <b>GNUInstallDirs</b> you should always do that after after you included <b>KDEInstallDirs</b>.</p>
<p>If you set custom values to <b>KDE_INSTALL_&lt;dir&gt;</b> or <b>CMAKE_INSTALL_&lt;dir&gt;</b> as described above always both forms of the variable will be affected. The effect of passing multiple forms of the same variable eg. on the command line (such as <b>KDE_INSTALL_BINDIR</b> and <b>CMAKE_INSTALL_BINDIR</b>) is undefined and should be avoided.</p>
<p>The variable <b>KDE_INSTALL_TARGETS_DEFAULT_ARGS</b> is also defined (along with the deprecated form <b>INSTALL_TARGETS_DEFAULT_ARGS</b>). This should be used when libraries or user-executable applications are installed, in the following manner:</p> 
<pre>install(TARGETS mylib myapp ${KDE_INSTALL_TARGETS_DEFAULT_ARGS})
</pre>
<p>It MUST NOT be used for installing plugins, system admin executables or executables only intended for use internally by other code. Those should use <b>KDE_INSTALL_PLUGINDIR</b>, <b>KDE_INSTALL_SBINDIR</b> or <b>KDE_INSTALL_LIBEXECDIR</b> respectively.</p>
<p>Additionally, <b>CMAKE_INSTALL_DEFAULT_COMPONENT_NAME</b> will be set to <b>${PROJECT_NAME}</b> to provide a sensible default for this CMake option.</p>
<p>Note that mixing absolute and relative paths, particularly for <b>BINDIR</b>, <b>LIBDIR</b> and <b>INCLUDEDIR</b>, can cause issues with exported targets. Given that the default values for these are relative paths, relative paths should be used on the command line when possible (eg: use <b>-DKDE_INSTALL_LIBDIR=lib64</b> instead of <b>-DKDE_INSTALL_LIBDIR=/usr/lib/lib64</b> to override the library directory).</p>
<p>Since 5.82.0, prior to that available as <b>KDEInstallDirs</b> &lt;#kde-module:KDEInstallDirs&gt;.</p>
<p>NB: The variables starting <b>KDE_INSTALL_</b> are available since 1.6.0, unless otherwise noted with the variable.</p>
<p>The <b>KDE_INSTALL_PREFIX_SCRIPT</b> option will install a ${CMAKE_INSTALL_PREFIX}/prefix.sh file that allows to easily incorporate the necessary environment variables for the prefix into a process.</p> <h3>KDEInstallDirs6</h3>
<p>Define KDE standard installation directories for Qt6/KF6 based software.</p>
<p>Note that none of the variables defined by this module provide any information about the location of already-installed KDE software.</p>
<p>Also sets <b>CMAKE_INSTALL_PREFIX</b> to the installation prefix of ECM, unless that variable has been already explicitly set by something else.</p>
<p>Inclusion of this module defines the following variables:</p> <dl> 
<dt><b><b>KDE_INSTALL_&lt;dir&gt;</b></b></dt> 
<dd>destination for files of a given type</dd> 
<dt><b><b>KDE_INSTALL_FULL_&lt;dir&gt;</b></b></dt> 
<dd>corresponding absolute path</dd>
</dl><p>where <b>&lt;dir&gt;</b> is one of (default values in parentheses):</p> <dl> 
<dt><b><b>BUNDLEDIR</b></b></dt> 
<dd>application bundles (<b>/Applications/KDE</b>)</dd> 
<dt><b><b>EXECROOTDIR</b></b></dt> 
<dd>executables and libraries (<b>&lt;empty&gt;</b>)</dd> 
<dt><b><b>BINDIR</b></b></dt> 
<dd>user executables (<b>EXECROOTDIR/bin</b>)</dd> 
<dt><b><b>SBINDIR</b></b></dt> 
<dd>system admin executables (<b>EXECROOTDIR/sbin</b>)</dd> 
<dt><b><b>LIBDIR</b></b></dt> 
<dd>object code libraries (<b>EXECROOTDIR/lib</b>, <b>EXECROOTDIR/lib64</b> or <b>EXECROOTDIR/lib/&lt;multiarch-tuple</b> on Debian)</dd> 
<dt><b><b>LIBEXECDIR</b></b></dt> 
<dd>executables for internal use by programs and libraries (<b>BINDIR</b> on Windows, <b>LIBDIR/libexec</b> otherwise)</dd> 
<dt><b><b>CMAKEPACKAGEDIR</b></b></dt> 
<dd>CMake packages, including config files (<b>LIBDIR/cmake</b>)</dd> 
<dt><b><b>QTPLUGINDIR</b></b></dt> 
<dd>Qt plugins (<b>LIBDIR/plugins</b> or qtpaths’s <b>QT_INSTALL_PLUGINS</b>)</dd> 
<dt><b><b>PLUGINDIR</b></b></dt> 
<dd>Plugins (<b>QTPLUGINDIR</b>) [<b>PLUGIN_INSTALL_DIR</b>]</dd> 
<dt><b><b>QMLDIR</b></b></dt> 
<dd>QtQuick2 imports (<b>LIBDIR/qml</b> or qtpaths’s <b>QT_INSTALL_QML</b>)</dd> 
<dt><b><b>INCLUDEDIR</b></b></dt> 
<dd>C and C++ header files (<b>include</b>)</dd> 
<dt><b><b>LOCALSTATEDIR</b></b></dt> 
<dd>modifiable single-machine data (<b>var</b>)</dd> 
<dt><b><b>SHAREDSTATEDIR</b></b></dt> 
<dd>modifiable architecture-independent data (<b>com</b>)</dd> 
<dt><b><b>DATAROOTDIR</b></b></dt> 
<dd>read-only architecture-independent data root (<b>BINDIR/data</b> on Windows, <b>share</b> otherwise)</dd> 
<dt><b><b>DATADIR</b></b></dt> 
<dd>read-only architecture-independent data (<b>DATAROOTDIR</b>)</dd> 
<dt><b><b>DOCBUNDLEDIR</b></b></dt> 
<dd>documentation bundles generated using kdoctools (<b>DATAROOTDIR/doc/HTML</b>)</dd> 
<dt><b><b>KCFGDIR</b></b></dt> 
<dd>kconfig description files (<b>DATAROOTDIR/config.kcfg</b>)</dd> 
<dt><b><b>KCONFUPDATEDIR</b></b></dt> 
<dd>kconf_update scripts (<b>DATAROOTDIR/kconf_update</b>)</dd> 
<dt><b><b>KXMLGUIDIR</b></b></dt> 
<dd>kxmlgui .rc files (<b>DATAROOTDIR/kxmlgui5</b>)</dd> 
<dt><b><b>KAPPTEMPLATESDIR</b></b></dt> 
<dd>KAppTemplate and KDevelop templates (<b>DATAROOTDIR/kdevappwizard/templates</b>)</dd> 
<dt><b><b>KFILETEMPLATESDIR</b></b></dt> 
<dd>KDevelop file templates (<b>DATAROOTDIR/kdevfiletemplates/templates</b>)</dd> 
<dt><b><b>KNOTIFYRCDIR</b></b></dt> 
<dd>knotify description files (<b>DATAROOTDIR/knotifications6</b>)</dd> 
<dt><b><b>ICONDIR</b></b></dt> 
<dd>icons (<b>DATAROOTDIR/icons</b>)</dd> 
<dt><b><b>LOCALEDIR</b></b></dt> 
<dd>locale-dependent data (<b>DATAROOTDIR/locale</b>)</dd> 
<dt><b><b>SOUNDDIR</b></b></dt> 
<dd>sound files (<b>DATAROOTDIR/sounds</b>)</dd> 
<dt><b><b>TEMPLATEDIR</b></b></dt> 
<dd>templates (<b>DATAROOTDIR/templates</b>)</dd> 
<dt><b><b>WALLPAPERDIR</b></b></dt> 
<dd>desktop wallpaper images (<b>DATAROOTDIR/wallpapers</b>)</dd> 
<dt><b><b>APPDIR</b></b></dt> 
<dd>application desktop files (<b>DATAROOTDIR/applications</b>)</dd> 
<dt><b><b>DESKTOPDIR</b></b></dt> 
<dd>desktop directories (<b>DATAROOTDIR/desktop-directories</b>)</dd> 
<dt><b><b>MIMEDIR</b></b></dt> 
<dd>mime description files (<b>DATAROOTDIR/mime/packages</b>)</dd> 
<dt><b><b>METAINFODIR</b></b></dt> 
<dd>AppStream component metadata files (<b>DATAROOTDIR/metainfo</b>)</dd> 
<dt><b><b>QTQCHDIR</b></b></dt> 
<dd>documentation bundles in QCH format for Qt-extending libraries (<b>DATAROOTDIR/doc/qch</b> or qtpaths’s <b>QT_INSTALL_DOCS</b>)</dd> 
<dt><b><b>QCHDIR</b></b></dt> 
<dd>documentation bundles in QCH format (<b>DATAROOTDIR/doc/qch</b>)</dd> 
<dt><b><b>QTMETATYPESDIR</b></b></dt> 
<dd>Qt metatypes files (<b>metatypes</b> or qtpaths’s <b>QT_INSTALL_ARCHDATA/metatypes</b>). Since 6.27.</dd> 
<dt><b><b>MANDIR</b></b></dt> 
<dd>man documentation (<b>DATAROOTDIR/man</b>)</dd> 
<dt><b><b>INFODIR</b></b></dt> 
<dd>info documentation (<b>DATAROOTDIR/info</b>)</dd> 
<dt><b><b>DBUSDIR</b></b></dt> 
<dd>D-Bus (<b>DATAROOTDIR/dbus-1</b>)</dd> 
<dt><b><b>DBUSINTERFACEDIR</b></b></dt> 
<dd>D-Bus interfaces (<b>DBUSDIR/interfaces</b>)</dd> 
<dt><b><b>DBUSSERVICEDIR</b></b></dt> 
<dd>D-Bus session services (<b>DBUSDIR/services</b>)</dd> 
<dt><b><b>DBUSSYSTEMSERVICEDIR</b></b></dt> 
<dd>D-Bus system services (<b>DBUSDIR/system-services</b>)</dd> 
<dt><b><b>SYSCONFDIR</b></b></dt> 
<dd>read-only single-machine data (<b>etc</b>, or <b>/etc</b> if <b>CMAKE_INSTALL_PREFIX</b> is <b>/usr</b>)</dd> 
<dt><b><b>CONFDIR</b></b></dt> 
<dd>application configuration files (<b>SYSCONFDIR/xdg</b>)</dd> 
<dt><b><b>AUTOSTARTDIR</b></b></dt> 
<dd>autostart files (<b>CONFDIR/autostart</b>)</dd> 
<dt><b><b>LOGGINGCATEGORIESDIR</b></b></dt> 
<dd>Qt logging categories files directory (<b>DATAROOTDIR/qlogging-categories6</b>)</dd> 
<dt><b><b>JARDIR</b></b></dt> 
<dd>Java AAR/JAR files for Android.</dd> 
<dt><b><b>SYSTEMDUNITDIR</b></b></dt> 
<dd>Systemd Units (<b>lib/systemd</b>)</dd> 
<dt><b><b>SYSTEMDUSERUNITDIR</b></b></dt> 
<dd>Systemd User Units (<b>lib/systemd/user</b>)</dd>
</dl><p>If <b>KDE_INSTALL_USE_QT_SYS_PATHS</b> is set to <b>TRUE</b> before including this module, the default values for some variables are instead queried from Qt6’s qmake (where mentioned in the parentheses above). If not set, it will default to <b>TRUE</b> if Qt6’s qmake is found and it’s <b>QT_INSTALL_PREFIX</b> is the same as <b>CMAKE_INSTALL_PREFIX</b>, otherwise default to <b>FALSE</b>. This variable should NOT be set from within CMakeLists.txt files, instead is intended to be set manually when configuring a project which uses KDEInstallDirs (e.g. by packagers).</p>
<p>In addition, for each <b>KDE_INSTALL_*</b> variable, an equivalent <b>CMAKE_INSTALL_*</b> variable is defined, if such a variable is also defined by the <b>GNUInstallDirs</b> module (shipped with CMake). If <b>KDE_INSTALL_DIRS_NO_CMAKE_VARIABLES</b> is set to <b>TRUE</b>, no variables with a <b>CMAKE_</b> prefix will be defined by this module (other than <b>CMAKE_INSTALL_DEFAULT_COMPONENT_NAME</b> - see below).</p>
<p>The <b>KDE_INSTALL_&lt;dir&gt;</b> variables may be passed to the <b>DESTINATION</b> options of <b>install()</b> commands for the corresponding file type. They are set in the CMake cache, and so the defaults above can be overridden by users.</p>
<p>Note that if the <b>KDE_INSTALL_&lt;dir&gt;</b> or <b>CMAKE_INSTALL_&lt;dir&gt;</b> variables are set before <b>include(KDEInstallDirs)</b>, they won’t be overwritten by <b>KDEInstallDirs</b>. This is useful if you eg. want to use CMake command line variable definitions to set custom values. There are however some other implications you need to be aware of: <b>GNUInstallDirs</b> defines <b>CMAKE_INSTALL_&lt;dir&gt;</b> variables, before hence <b>KDEInstallDirs</b> will not overwrite them if it is included later. In most cases this is unintended and if you need to include <b>GNUInstallDirs</b> you should always do that after after you included <b>KDEInstallDirs</b>. Be aware that Qt uses <b>GNUInstallDirs</b> since Qt6 and hence <b>find_package(Qt6 ...)</b> is equivalent to <b>include(GNUInstallDirs)</b> in this case.</p>
<p>If you set custom values to <b>KDE_INSTALL_&lt;dir&gt;</b> or <b>CMAKE_INSTALL_&lt;dir&gt;</b> as described above always both forms of the variable will be affected. The effect of passing multiple forms of the same variable eg. on the command line (such as <b>KDE_INSTALL_BINDIR</b> and <b>CMAKE_INSTALL_BINDIR</b>) is undefined and should be avoided.</p>
<p>The variable <b>KDE_INSTALL_TARGETS_DEFAULT_ARGS</b> is also defined. This should be used when libraries or user-executable applications are installed, in the following manner:</p> 
<pre>install(TARGETS mylib myapp ${KDE_INSTALL_TARGETS_DEFAULT_ARGS})
</pre>
<p>It MUST NOT be used for installing plugins, system admin executables or executables only intended for use internally by other code. Those should use <b>KDE_INSTALL_PLUGINDIR</b>, <b>KDE_INSTALL_SBINDIR</b> or <b>KDE_INSTALL_LIBEXECDIR</b> respectively.</p>
<p>Additionally, <b>CMAKE_INSTALL_DEFAULT_COMPONENT_NAME</b> will be set to <b>${PROJECT_NAME}</b> to provide a sensible default for this CMake option.</p>
<p>Note that mixing absolute and relative paths, particularly for <b>BINDIR</b>, <b>LIBDIR</b> and <b>INCLUDEDIR</b>, can cause issues with exported targets. Given that the default values for these are relative paths, relative paths should be used on the command line when possible (eg: use <b>-DKDE_INSTALL_LIBDIR=lib64</b> instead of <b>-DKDE_INSTALL_LIBDIR=/usr/lib/lib64</b> to override the library directory).</p>
<p>The <b>KDE_INSTALL_PREFIX_SCRIPT</b> option will install a ${CMAKE_INSTALL_PREFIX}/prefix.sh file that allows to easily incorporate the necessary environment variables for the prefix into a process.</p> <h3>KDEMetaInfoPlatformCheck</h3>
<p>By including this module there will be an automatic check between the supported platforms listed in the metainfo.yaml file and the current platform that is the target of the build</p>
<p>If the current platform that is the target of the build is not supported a CMake <b>FATAL_ERROR</b> will be issued</p>
<p>The check can be ignored by setting <b>KF_IGNORE_PLATFORM_CHECK</b> to <b>ON</b>.</p>
<p>Since 5.93</p> <h3>KDEPackageAppTemplates</h3>
<p>Packages KApptemplate/KDevelop compatible application templates</p>
<p>This module provides a functionality to package in a tarball and install project templates compatible with the format used by KApptemplate and KDevelop. Useful for providing minimal examples for the usage of the KDE Frameworks.</p>
<p>This module provides the following function:</p> 
<pre>kde_package_app_templates(TEMPLATES &lt;template&gt; [&lt;template&gt; [...]]
                          INSTALL_DIR &lt;directory&gt;)
</pre>
<p><b>INSTALL_DIR</b> is the directory to install the template package to. In most cases you will want to use the variable <b>KDE_INSTALL_KAPPTEMPLATESDIR</b> from <b>KDEInstallDirs</b> &lt;#kde-module:KDEInstallDirs&gt;.</p>
<p><b>TEMPLATES</b> lists subdirectories containing template files; each <b>&lt;template&gt;</b> directory will be packaged into a file named <b>&lt;template&gt;.tar.bz2</b> and installed to the appropriate location.</p>
<p>The template is a minimal source tree of an application as if it was an application project by itself, with names (file names or text inside) the text files replaced by the following placeholders when needed:</p> <dl> 
<dt><b><b>%{PROJECTDIRNAME}</b></b></dt> 
<dd>name of generated project base folder ex: <b>%{APPNAMELC}</b> for KAppTemplate</dd> 
<dt><b><b>%{APPNAME}</b></b></dt> 
<dd>project name as entered by user ex: MyKApp</dd> 
<dt><b><b>%{APPNAMELC}</b></b></dt> 
<dd>project name in lower case ex: mykapp</dd> 
<dt><b><b>%{APPNAMEUC}</b></b></dt> 
<dd>project name in upper case ex: MYKAPP</dd> 
<dt><b><b>%{CPP_TEMPLATE}</b></b></dt> 
<dd>license header for cpp file</dd> 
<dt><b><b>%{H_TEMPLATE}</b></b></dt> 
<dd>license header for h file</dd> 
<dt><b><b>%{AUTHOR}</b></b></dt> 
<dd>author name ex: George Ignacious</dd> 
<dt><b><b>%{EMAIL}</b></b></dt> 
<dd>author email ex: &lt;foo@bar.org&gt;</dd> 
<dt><b><b>%{VERSION}</b></b></dt> 
<dd>project version ex: 0.1</dd>
</dl><p>Deprecated:</p> <dl> 
<dt><b><b>%{dest}</b></b></dt> 
<dd>path of generated project base folder, used in .kdevtemplate with the <b>ShowFilesAfterGeneration</b> entry KDevelop &gt;= 5.1.1 supports relative paths with that entry, making this placeholder obsolete</dd>
</dl><p>Multiple templates can be passed at once.</p>
<p>Unless setting KDE_INSTALL_APP_TEMPLATES, this function is skipped when cross-compiling.</p>
<p>Since 5.18</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ecm/">ecm</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm/">ecm</a>(7)&gt;, <b><a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)&gt;, <b><a href="/docs/linux/man/7-ecm-find-modules/">ecm-find-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-find-modules/">ecm-find-modules</a>(7)&gt;</p> <h2>Copyright</h2>
<p>KDE Developers</p>
