---
title: "cmake-packages(7)"
name: "cmake-packages"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-packages/"
description: "cmake-packages – CMake Packages Reference"
---

<p>cmake-packages – CMake Packages Reference</p> <h2>INTRODUCTION</h2>
<p>Packages provide dependency information to CMake based buildsystems. Packages are found with the <b>find_package()</b> &lt;#command:find_package&gt; command. The result of using <b>find_package()</b> &lt;#command:find_package&gt; is either a set of <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets, or a set of variables corresponding to build-relevant information.</p> <h2>USING PACKAGES</h2>
<p>CMake provides direct support for two forms of packages, Config-file Packages and Find-module Packages. Indirect support for <b>pkg-config</b> packages is also provided via the <b>FindPkgConfig</b> &lt;#module:FindPkgConfig&gt; module. In all cases, the basic form of <b>find_package()</b> &lt;#command:find_package&gt; calls is the same:</p> 
<pre>find_package(Qt4 4.7.0 REQUIRED) # CMake provides a Qt4 find-module
find_package(Qt5Core 5.1.0 REQUIRED) # Qt provides a Qt5 package config file.
find_package(LibXml2 REQUIRED) # Use pkg-config via the LibXml2 find-module
</pre>
<p>In cases where it is known that a package configuration file is provided by upstream, and only that should be used, the <b>CONFIG</b> keyword may be passed to <b>find_package()</b> &lt;#command:find_package&gt;:</p> 
<pre>find_package(Qt5Core 5.1.0 CONFIG REQUIRED)
find_package(Qt5Gui 5.1.0 CONFIG)
</pre>
<p>Similarly, the <b>MODULE</b> keyword says to use only a find-module:</p> 
<pre>find_package(Qt4 4.7.0 MODULE REQUIRED)
</pre>
<p>Specifying the type of package explicitly improves the error message shown to the user if it is not found.</p>
<p>Both types of packages also support specifying components of a package, either after the <b>REQUIRED</b> keyword:</p> 
<pre>find_package(Qt5 5.1.0 CONFIG REQUIRED Widgets Xml Sql)
</pre>
<p>or as a separate <b>COMPONENTS</b> list:</p> 
<pre>find_package(Qt5 5.1.0 COMPONENTS Widgets Xml Sql)
</pre>
<p>or as a separate <b>OPTIONAL_COMPONENTS</b> list:</p> 
<pre>find_package(Qt5 5.1.0 COMPONENTS Widgets
                       OPTIONAL_COMPONENTS Xml Sql
)
</pre>
<p>Handling of <b>COMPONENTS</b> and <b>OPTIONAL_COMPONENTS</b> is defined by the package.</p>
<p>By setting the <b>CMAKE_DISABLE_FIND_PACKAGE_&lt;PackageName&gt;</b> &lt;#variable:CMAKE_DISABLE_FIND_PACKAGE_&lt;PackageName&gt;&gt; variable to <b>TRUE</b>, the <b>&lt;PackageName&gt;</b> package will not be searched, and will always be <b>NOTFOUND</b>. Likewise, setting the <b>CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;</b> &lt;#variable:CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;&gt; to <b>TRUE</b> will make the package REQUIRED.</p> <h3>Config-file Packages</h3>
<p>A config-file package is a set of files provided by upstreams for downstreams to use. CMake searches in a number of locations for package configuration files, as described in the <b>find_package()</b> &lt;#command:find_package&gt; documentation. The most simple way for a CMake user to tell <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; to search in a non-standard prefix for a package is to set the <b>CMAKE_PREFIX_PATH</b> cache variable.</p>
<p>Config-file packages are provided by upstream vendors as part of development packages, that is, they belong with the header files and any other files provided to assist downstreams in using the package.</p>
<p>A set of variables which provide package status information are also set automatically when using a config-file package. The <b>&lt;PackageName&gt;_FOUND</b> variable is set to true or false, depending on whether the package was found. The <b>&lt;PackageName&gt;_DIR</b> cache variable is set to the location of the package configuration file.</p> <h3>Find-module Packages</h3>
<p>A find module is a file with a set of rules for finding the required pieces of a dependency, primarily header files and libraries. Typically, a find module is needed when the upstream is not built with CMake, or is not CMake-aware enough to otherwise provide a package configuration file. Unlike a package configuration file, it is not shipped with upstream, but is used by downstream to find the files by guessing locations of files with platform-specific hints.</p>
<p>Unlike the case of an upstream-provided package configuration file, no single point of reference identifies the package as being found, so the <b>&lt;PackageName&gt;_FOUND</b> variable is not automatically set by the <b>find_package()</b> &lt;#command:find_package&gt; command. It can still be expected to be set by convention however and should be set by the author of the Find-module. Similarly there is no <b>&lt;PackageName&gt;_DIR</b> variable, but each of the artifacts such as library locations and header file locations provide a separate cache variable.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-developer/">cmake-developer</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-developer/">cmake-developer</a>(7)&gt; manual for more information about creating Find-module files.</p> <h2>PACKAGE LAYOUT</h2>
<p>A config-file package consists of a Package Configuration File and optionally a Package Version File provided with the project distribution.</p> <h3>Package Configuration File</h3>
<p>Consider a project <b>Foo</b> that installs the following files:</p> 
<pre>&lt;prefix&gt;/include/foo-1.2/foo.h
&lt;prefix&gt;/lib/foo-1.2/libfoo.a
</pre>
<p>It may also provide a CMake package configuration file:</p> 
<pre>&lt;prefix&gt;/lib/cmake/foo-1.2/FooConfig.cmake
</pre>
<p>with content defining <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets, or defining variables, such as:</p> 
<pre># ...
# (compute PREFIX relative to file location)
# ...
set(Foo_INCLUDE_DIRS ${PREFIX}/include/foo-1.2)
set(Foo_LIBRARIES ${PREFIX}/lib/foo-1.2/libfoo.a)
</pre>
<p>If another project wishes to use <b>Foo</b> it need only to locate the <b>FooConfig.cmake</b> file and load it to get all the information it needs about package content locations. Since the package configuration file is provided by the package installation it already knows all the file locations.</p>
<p>The <b>find_package()</b> &lt;#command:find_package&gt; command may be used to search for the package configuration file. This command constructs a set of installation prefixes and searches under each prefix in several locations. Given the name <b>Foo</b>, it looks for a file called <b>FooConfig.cmake</b> or <b>foo-config.cmake</b>. The full set of locations is specified in the <b>find_package()</b> &lt;#command:find_package&gt; command documentation. One place it looks is:</p> 
<pre>&lt;prefix&gt;/lib/cmake/Foo*/
</pre>
<p>where <b>Foo*</b> is a case-insensitive globbing expression. In our example the globbing expression will match <b>&lt;prefix&gt;/lib/cmake/foo-1.2</b> and the package configuration file will be found.</p>
<p>Once found, a package configuration file is immediately loaded. It, together with a package version file, contains all the information the project needs to use the package.</p> <h3>Package Version File</h3>
<p>When the <b>find_package()</b> &lt;#command:find_package&gt; command finds a candidate package configuration file it looks next to it for a version file. The version file is loaded to test whether the package version is an acceptable match for the version requested. If the version file claims compatibility the configuration file is accepted. Otherwise it is ignored.</p>
<p>The name of the package version file must match that of the package configuration file but has either <b>-version</b> or <b>Version</b> appended to the name before the <b>.cmake</b> extension. For example, the files:</p> 
<pre>&lt;prefix&gt;/lib/cmake/foo-1.3/foo-config.cmake
&lt;prefix&gt;/lib/cmake/foo-1.3/foo-config-version.cmake
</pre>
<p>and:</p> 
<pre>&lt;prefix&gt;/lib/cmake/bar-4.2/BarConfig.cmake
&lt;prefix&gt;/lib/cmake/bar-4.2/BarConfigVersion.cmake
</pre>
<p>are each pairs of package configuration files and corresponding package version files.</p>
<p>When the <b>find_package()</b> &lt;#command:find_package&gt; command loads a version file it first sets the following variables:</p> <dl> 
<dt><b><b>PACKAGE_FIND_NAME</b></b></dt> 
<dd>The <b>&lt;PackageName&gt;</b></dd> 
<dt><b><b>PACKAGE_FIND_VERSION</b></b></dt> 
<dd>Full requested version string</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MAJOR</b></b></dt> 
<dd>Major version if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MINOR</b></b></dt> 
<dd>Minor version if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_PATCH</b></b></dt> 
<dd>Patch version if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_TWEAK</b></b></dt> 
<dd>Tweak version if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_COUNT</b></b></dt> 
<dd>Number of version components, 0 to 4</dd>
</dl><p>The version file must use these variables to check whether it is compatible or an exact match for the requested version and set the following variables with results:</p> <dl> 
<dt><b><b>PACKAGE_VERSION</b></b></dt> 
<dd>Full provided version string</dd> 
<dt><b><b>PACKAGE_VERSION_EXACT</b></b></dt> 
<dd>True if version is exact match</dd> 
<dt><b><b>PACKAGE_VERSION_COMPATIBLE</b></b></dt> 
<dd>True if version is compatible</dd> 
<dt><b><b>PACKAGE_VERSION_UNSUITABLE</b></b></dt> 
<dd>True if unsuitable as any version</dd>
</dl><p>Version files are loaded in a nested scope so they are free to set any variables they wish as part of their computation. The find_package command wipes out the scope when the version file has completed and it has checked the output variables. When the version file claims to be an acceptable match for the requested version the find_package command sets the following variables for use by the project:</p> <dl> 
<dt><b><b>&lt;PackageName&gt;_VERSION</b></b></dt> 
<dd>Full provided version string</dd> 
<dt><b><b>&lt;PackageName&gt;_VERSION_MAJOR</b></b></dt> 
<dd>Major version if provided, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_VERSION_MINOR</b></b></dt> 
<dd>Minor version if provided, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_VERSION_PATCH</b></b></dt> 
<dd>Patch version if provided, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_VERSION_TWEAK</b></b></dt> 
<dd>Tweak version if provided, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_VERSION_COUNT</b></b></dt> 
<dd>Number of version components, 0 to 4</dd>
</dl><p>The variables report the version of the package that was actually found. The <b>&lt;PackageName&gt;</b> part of their name matches the argument given to the <b>find_package()</b> &lt;#command:find_package&gt; command.</p> <h2>CREATING PACKAGES</h2>
<p>Usually, the upstream depends on CMake itself and can use some CMake facilities for creating the package files. Consider an upstream which provides a single shared library:</p> 
<pre>project(UpstreamLib)
set(CMAKE_INCLUDE_CURRENT_DIR ON)
set(CMAKE_INCLUDE_CURRENT_DIR_IN_INTERFACE ON)
set(Upstream_VERSION 3.4.1)
include(GenerateExportHeader)
add_library(ClimbingStats SHARED climbingstats.cpp)
generate_export_header(ClimbingStats)
set_property(TARGET ClimbingStats PROPERTY VERSION ${Upstream_VERSION})
set_property(TARGET ClimbingStats PROPERTY SOVERSION 3)
set_property(TARGET ClimbingStats PROPERTY
  INTERFACE_ClimbingStats_MAJOR_VERSION 3)
set_property(TARGET ClimbingStats APPEND PROPERTY
  COMPATIBLE_INTERFACE_STRING ClimbingStats_MAJOR_VERSION
)
install(TARGETS ClimbingStats EXPORT ClimbingStatsTargets
  LIBRARY DESTINATION lib
  ARCHIVE DESTINATION lib
  RUNTIME DESTINATION bin
  INCLUDES DESTINATION include
)
install(
  FILES
    climbingstats.h
    &quot;${CMAKE_CURRENT_BINARY_DIR}/climbingstats_export.h&quot;
  DESTINATION
    include
  COMPONENT
    Devel
)
include(CMakePackageConfigHelpers)
write_basic_package_version_file(
  &quot;${CMAKE_CURRENT_BINARY_DIR}/ClimbingStats/ClimbingStatsConfigVersion.cmake&quot;
  VERSION ${Upstream_VERSION}
  COMPATIBILITY AnyNewerVersion
)
export(EXPORT ClimbingStatsTargets
  FILE &quot;${CMAKE_CURRENT_BINARY_DIR}/ClimbingStats/ClimbingStatsTargets.cmake&quot;
  NAMESPACE Upstream::
)
configure_file(cmake/ClimbingStatsConfig.cmake
  &quot;${CMAKE_CURRENT_BINARY_DIR}/ClimbingStats/ClimbingStatsConfig.cmake&quot;
  COPYONLY
)
set(ConfigPackageLocation lib/cmake/ClimbingStats)
install(EXPORT ClimbingStatsTargets
  FILE
    ClimbingStatsTargets.cmake
  NAMESPACE
    Upstream::
  DESTINATION
    ${ConfigPackageLocation}
)
install(
  FILES
    cmake/ClimbingStatsConfig.cmake
    &quot;${CMAKE_CURRENT_BINARY_DIR}/ClimbingStats/ClimbingStatsConfigVersion.cmake&quot;
  DESTINATION
    ${ConfigPackageLocation}
  COMPONENT
    Devel
)
</pre>
<p>The <b>CMakePackageConfigHelpers</b> &lt;#module:CMakePackageConfigHelpers&gt; module provides a macro for creating a simple <b>ConfigVersion.cmake</b> file. This file sets the version of the package. It is read by CMake when <b>find_package()</b> &lt;#command:find_package&gt; is called to determine the compatibility with the requested version, and to set some version-specific variables <b>&lt;PackageName&gt;_VERSION</b>, <b>&lt;PackageName&gt;_VERSION_MAJOR</b>, <b>&lt;PackageName&gt;_VERSION_MINOR</b> etc. The <b>install(EXPORT)</b> &lt;#export&gt; command is used to export the targets in the <b>ClimbingStatsTargets</b> export-set, defined previously by the <b>install(TARGETS)</b> &lt;#targets&gt; command. This command generates the <b>ClimbingStatsTargets.cmake</b> file to contain <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets, suitable for use by downstreams and arranges to install it to <b>lib/cmake/ClimbingStats</b>. The generated <b>ClimbingStatsConfigVersion.cmake</b> and a <b>cmake/ClimbingStatsConfig.cmake</b> are installed to the same location, completing the package.</p>
<p>The generated <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets have appropriate properties set to define their usage requirements &lt;#target-usage-requirements&gt;, such as <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt;, <b>INTERFACE_COMPILE_DEFINITIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_DEFINITIONS&gt; and other relevant built-in <b>INTERFACE_</b> properties. The <b>INTERFACE</b> variant of user-defined properties listed in <b>COMPATIBLE_INTERFACE_STRING</b> &lt;#prop_tgt:COMPATIBLE_INTERFACE_STRING&gt; and other Compatible Interface Properties &lt;#compatible-interface-properties&gt; are also propagated to the generated <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets. In the above case, <b>ClimbingStats_MAJOR_VERSION</b> is defined as a string which must be compatible among the dependencies of any depender. By setting this custom defined user property in this version and in the next version of <b>ClimbingStats</b>, <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; will issue a diagnostic if there is an attempt to use version 3 together with version 4. Packages can choose to employ such a pattern if different major versions of the package are designed to be incompatible.</p>
<p>A <b>NAMESPACE</b> with double-colons is specified when exporting the targets for installation. This convention of double-colons gives CMake a hint that the name is an <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target when it is used by downstreams with the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command. This way, CMake can issue a diagnostic if the package providing it has not yet been found.</p>
<p>In this case, when using <b>install(TARGETS)</b> &lt;#targets&gt; the <b>INCLUDES DESTINATION</b> was specified. This causes the <b>IMPORTED</b> targets to have their <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; populated with the <b>include</b> directory in the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;. When the <b>IMPORTED</b> target is used by downstream, it automatically consumes the entries from that property.</p> <h3>Creating a Package Configuration File</h3>
<p>In this case, the <b>ClimbingStatsConfig.cmake</b> file could be as simple as:</p> 
<pre>include(&quot;${CMAKE_CURRENT_LIST_DIR}/ClimbingStatsTargets.cmake&quot;)
</pre>
<p>As this allows downstreams to use the <b>IMPORTED</b> targets. If any macros should be provided by the <b>ClimbingStats</b> package, they should be in a separate file which is installed to the same location as the <b>ClimbingStatsConfig.cmake</b> file, and included from there.</p>
<p>This can also be extended to cover dependencies:</p> 
<pre># ...
add_library(ClimbingStats SHARED climbingstats.cpp)
generate_export_header(ClimbingStats)
find_package(Stats 2.6.4 REQUIRED)
target_link_libraries(ClimbingStats PUBLIC Stats::Types)
</pre>
<p>As the <b>Stats::Types</b> target is a <b>PUBLIC</b> dependency of <b>ClimbingStats</b>, downstreams must also find the <b>Stats</b> package and link to the <b>Stats::Types</b> library. The <b>Stats</b> package should be found in the <b>ClimbingStatsConfig.cmake</b> file to ensure this. The <b>find_dependency</b> macro from the <b>CMakeFindDependencyMacro</b> &lt;#module:CMakeFindDependencyMacro&gt; helps with this by propagating whether the package is <b>REQUIRED</b>, or <b>QUIET</b> etc. All <b>REQUIRED</b> dependencies of a package should be found in the <b>Config.cmake</b> file:</p> 
<pre>include(CMakeFindDependencyMacro)
find_dependency(Stats 2.6.4)
include(&quot;${CMAKE_CURRENT_LIST_DIR}/ClimbingStatsTargets.cmake&quot;)
include(&quot;${CMAKE_CURRENT_LIST_DIR}/ClimbingStatsMacros.cmake&quot;)
</pre>
<p>The <b>find_dependency</b> macro also sets <b>ClimbingStats_FOUND</b> to <b>False</b> if the dependency is not found, along with a diagnostic that the <b>ClimbingStats</b> package can not be used without the <b>Stats</b> package.</p>
<p>If <b>COMPONENTS</b> are specified when the downstream uses <b>find_package()</b> &lt;#command:find_package&gt;, they are listed in the <b>&lt;PackageName&gt;_FIND_COMPONENTS</b> variable. If a particular component is non-optional, then the <b>&lt;PackageName&gt;_FIND_REQUIRED_&lt;comp&gt;</b> will be true. This can be tested with logic in the package configuration file:</p> 
<pre>include(CMakeFindDependencyMacro)
find_dependency(Stats 2.6.4)
include(&quot;${CMAKE_CURRENT_LIST_DIR}/ClimbingStatsTargets.cmake&quot;)
include(&quot;${CMAKE_CURRENT_LIST_DIR}/ClimbingStatsMacros.cmake&quot;)
set(_ClimbingStats_supported_components Plot Table)
foreach(_comp ${ClimbingStats_FIND_COMPONENTS})
  if (NOT &quot;;${_ClimbingStats_supported_components};&quot; MATCHES &quot;;${_comp};&quot;)
    set(ClimbingStats_FOUND False)
    set(ClimbingStats_NOT_FOUND_MESSAGE &quot;Unsupported component: ${_comp}&quot;)
  endif()
  include(&quot;${CMAKE_CURRENT_LIST_DIR}/ClimbingStats${_comp}Targets.cmake&quot;)
endforeach()
</pre>
<p>Here, the <b>ClimbingStats_NOT_FOUND_MESSAGE</b> is set to a diagnosis that the package could not be found because an invalid component was specified. This message variable can be set for any case where the <b>_FOUND</b> variable is set to <b>False</b>, and will be displayed to the user.</p> <h3>Creating a Package Configuration File for the Build Tree</h3>
<p>The <b>export(EXPORT)</b> &lt;#command:export&gt; command creates an <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; targets definition file which is specific to the build-tree, and is not relocatable. This can similarly be used with a suitable package configuration file and package version file to define a package for the build tree which may be used without installation. Consumers of the build tree can simply ensure that the <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt; contains the build directory, or set the <b>ClimbingStats_DIR</b> to <b>&lt;build_dir&gt;/ClimbingStats</b> in the cache.</p> <h3>Creating Relocatable Packages</h3>
<p>A relocatable package must not reference absolute paths of files on the machine where the package is built that will not exist on the machines where the package may be installed.</p>
<p>Packages created by <b>install(EXPORT)</b> &lt;#export&gt; are designed to be relocatable, using paths relative to the location of the package itself. When defining the interface of a target for <b>EXPORT</b>, keep in mind that the include directories should be specified as relative paths which are relative to the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;:</p> 
<pre>target_include_directories(tgt INTERFACE
  # Wrong, not relocatable:
  $&lt;INSTALL_INTERFACE:${CMAKE_INSTALL_PREFIX}/include/TgtName&gt;
)
target_include_directories(tgt INTERFACE
  # Ok, relocatable:
  $&lt;INSTALL_INTERFACE:include/TgtName&gt;
)
</pre>
<p>The <b>$&lt;INSTALL_PREFIX&gt;</b> <b>generator expression</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; may be used as a placeholder for the install prefix without resulting in a non-relocatable package. This is necessary if complex generator expressions are used:</p> 
<pre>target_include_directories(tgt INTERFACE
  # Ok, relocatable:
  $&lt;INSTALL_INTERFACE:$&lt;$&lt;CONFIG:Debug&gt;:$&lt;INSTALL_PREFIX&gt;/include/TgtName&gt;&gt;
)
</pre>
<p>This also applies to paths referencing external dependencies. It is not advisable to populate any properties which may contain paths, such as <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; and <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;, with paths relevant to dependencies. For example, this code may not work well for a relocatable package:</p> 
<pre>target_link_libraries(ClimbingStats INTERFACE
  ${Foo_LIBRARIES} ${Bar_LIBRARIES}
  )
target_include_directories(ClimbingStats INTERFACE
  &quot;$&lt;INSTALL_INTERFACE:${Foo_INCLUDE_DIRS};${Bar_INCLUDE_DIRS}&gt;&quot;
  )
</pre>
<p>The referenced variables may contain the absolute paths to libraries and include directories <b>as found on the machine the package was made on</b>. This would create a package with hard-coded paths to dependencies and not suitable for relocation.</p>
<p>Ideally such dependencies should be used through their own IMPORTED targets &lt;#imported-targets&gt; that have their own <b>IMPORTED_LOCATION</b> &lt;#prop_tgt:IMPORTED_LOCATION&gt; and usage requirement properties such as <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; populated appropriately. Those imported targets may then be used with the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command for <b>ClimbingStats</b>:</p> 
<pre>target_link_libraries(ClimbingStats INTERFACE Foo::Foo Bar::Bar)
</pre>
<p>With this approach the package references its external dependencies only through the names of IMPORTED targets &lt;#imported-targets&gt;. When a consumer uses the installed package, the consumer will run the appropriate <b>find_package()</b> &lt;#command:find_package&gt; commands (via the <b>find_dependency</b> macro described above) to find the dependencies and populate the imported targets with appropriate paths on their own machine.</p>
<p>Unfortunately many <b>modules</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)&gt; shipped with CMake do not yet provide IMPORTED targets &lt;#imported-targets&gt; because their development pre-dated this approach. This may improve incrementally over time. Workarounds to create relocatable packages using such modules include:</p> <ul> <li>When building the package, specify each <b>Foo_LIBRARY</b> cache entry as just a library name, e.g. <b>-DFoo_LIBRARY=foo</b>. This tells the corresponding find module to populate the <b>Foo_LIBRARIES</b> with just <b>foo</b> to ask the linker to search for the library instead of hard-coding a path.</li> <li>Or, after installing the package content but before creating the package installation binary for redistribution, manually replace the absolute paths with placeholders for substitution by the installation tool when the package is installed.</li>
</ul><h2>PACKAGE REGISTRY</h2>
<p>CMake provides two central locations to register packages that have been built or installed anywhere on a system:</p> <ul> <li>User Package Registry</li> <li>System Package Registry</li>
</ul><p>The registries are especially useful to help projects find packages in non-standard install locations or directly in their own build trees. A project may populate either the user or system registry (using its own means, see below) to refer to its location. In either case the package should store at the registered location a Package Configuration File (<b>&lt;PackageName&gt;Config.cmake</b>) and optionally a Package Version File (<b>&lt;PackageName&gt;ConfigVersion.cmake</b>).</p>
<p>The <b>find_package()</b> &lt;#command:find_package&gt; command searches the two package registries as two of the search steps specified in its documentation. If it has sufficient permissions it also removes stale package registry entries that refer to directories that do not exist or do not contain a matching package configuration file.</p> <h3>User Package Registry</h3>
<p>The User Package Registry is stored in a per-user location. The <b>export(PACKAGE)</b> &lt;#package&gt; command may be used to register a project build tree in the user package registry. CMake currently provides no interface to add install trees to the user package registry. Installers must be manually taught to register their packages if desired.</p>
<p>On Windows the user package registry is stored in the Windows registry under a key in <b>HKEY_CURRENT_USER</b>.</p>
<p>A <b>&lt;PackageName&gt;</b> may appear under registry key:</p> 
<pre>HKEY_CURRENT_USER\Software\Kitware\CMake\Packages\&lt;PackageName&gt;
</pre>
<p>as a <b>REG_SZ</b> value, with arbitrary name, that specifies the directory containing the package configuration file.</p>
<p>On UNIX platforms the user package registry is stored in the user home directory under <b>~/.cmake/packages</b>. A <b>&lt;PackageName&gt;</b> may appear under the directory:</p> 
<pre>~/.cmake/packages/&lt;PackageName&gt;
</pre>
<p>as a file, with arbitrary name, whose content specifies the directory containing the package configuration file.</p> <h3>System Package Registry</h3>
<p>The System Package Registry is stored in a system-wide location. CMake currently provides no interface to add to the system package registry. Installers must be manually taught to register their packages if desired.</p>
<p>On Windows the system package registry is stored in the Windows registry under a key in <b>HKEY_LOCAL_MACHINE</b>. A <b>&lt;PackageName&gt;</b> may appear under registry key:</p> 
<pre>HKEY_LOCAL_MACHINE\Software\Kitware\CMake\Packages\&lt;PackageName&gt;
</pre>
<p>as a <b>REG_SZ</b> value, with arbitrary name, that specifies the directory containing the package configuration file.</p>
<p>There is no system package registry on non-Windows platforms.</p> <h3>Disabling the Package Registry</h3>
<p>In some cases using the Package Registries is not desirable. CMake allows one to disable them using the following variables:</p> <ul> <li>The <b>export(PACKAGE)</b> &lt;#package&gt; command does not populate the user package registry when <b>CMP0090</b> &lt;#policy:CMP0090&gt; is set to <b>NEW</b> unless the <b>CMAKE_EXPORT_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_EXPORT_PACKAGE_REGISTRY&gt; variable explicitly enables it. When <b>CMP0090</b> &lt;#policy:CMP0090&gt; is <i>not</i> set to <b>NEW</b> then <b>export(PACKAGE)</b> &lt;#package&gt; populates the user package registry unless the <b>CMAKE_EXPORT_NO_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_EXPORT_NO_PACKAGE_REGISTRY&gt; variable explicitly disables it.</li> <li><b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt; disables the User Package Registry in all the <b>find_package()</b> &lt;#command:find_package&gt; calls when set to <b>FALSE</b>.</li> <li>Deprecated <b>CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY&gt; disables the User Package Registry in all the <b>find_package()</b> &lt;#command:find_package&gt; calls when set to <b>TRUE</b>. This variable is ignored when <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt; has been set.</li> <li><b>CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY&gt; disables the System Package Registry in all the <b>find_package()</b> &lt;#command:find_package&gt; calls.</li>
</ul><h3>Package Registry Example</h3>
<p>A simple convention for naming package registry entries is to use content hashes. They are deterministic and unlikely to collide (<b>export(PACKAGE)</b> &lt;#package&gt; uses this approach). The name of an entry referencing a specific directory is simply the content hash of the directory path itself.</p>
<p>If a project arranges for package registry entries to exist, such as:</p> 
<pre>&gt; reg query HKCU\Software\Kitware\CMake\Packages\MyPackage
HKEY_CURRENT_USER\Software\Kitware\CMake\Packages\MyPackage
 45e7d55f13b87179bb12f907c8de6fc4 REG_SZ c:/Users/Me/Work/lib/cmake/MyPackage
 7b4a9844f681c80ce93190d4e3185db9 REG_SZ c:/Users/Me/Work/MyPackage-build
</pre>
<p>or</p> 
<pre>$ cat ~/.cmake/packages/MyPackage/7d1fb77e07ce59a81bed093bbee945bd
/home/me/work/lib/cmake/MyPackage
$ cat ~/.cmake/packages/MyPackage/f92c1db873a1937f3100706657c63e07
/home/me/work/MyPackage-build
</pre>
<p>then the <b>CMakeLists.txt</b> code:</p> 
<pre>find_package(MyPackage)
</pre>
<p>will search the registered locations for package configuration files (<b>MyPackageConfig.cmake</b>). The search order among package registry entries for a single package is unspecified and the entry names (hashes in this example) have no meaning. Registered locations may contain package version files (<b>MyPackageConfigVersion.cmake</b>) to tell <b>find_package()</b> &lt;#command:find_package&gt; whether a specific location is suitable for the version requested.</p> <h3>Package Registry Ownership</h3>
<p>Package registry entries are individually owned by the project installations that they reference. A package installer is responsible for adding its own entry and the corresponding uninstaller is responsible for removing it.</p>
<p>The <b>export(PACKAGE)</b> &lt;#package&gt; command populates the user package registry with the location of a project build tree. Build trees tend to be deleted by developers and have no &quot;uninstall&quot; event that could trigger removal of their entries. In order to keep the registries clean the <b>find_package()</b> &lt;#command:find_package&gt; command automatically removes stale entries it encounters if it has sufficient permissions. CMake provides no interface to remove an entry referencing an existing build tree once <b>export(PACKAGE)</b> &lt;#package&gt; has been invoked. However, if the project removes its package configuration file from the build tree then the entry referencing the location will be considered stale.</p> <h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
