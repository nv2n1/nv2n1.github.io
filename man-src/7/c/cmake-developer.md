---
title: "cmake-developer(7)"
name: "cmake-developer"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-developer/"
description: "cmake-developer – CMake Developer Reference"
---

<p>cmake-developer – CMake Developer Reference</p> <h2>INTRODUCTION</h2>
<p>This manual is intended for reference by developers working with <b><a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)&gt; code, whether writing their own modules, authoring their own build systems, or working on CMake itself.</p>
<p>See &lt;https://cmake.org/get-involved/&gt; to get involved in development of CMake upstream. It includes links to contribution instructions, which in turn link to developer guides for CMake itself.</p> <h2>ACCESSING WINDOWS REGISTRY</h2>
<p>CMake offers some facilities to access the registry on <b>Windows</b> platforms.</p> <h3>Query Windows Registry</h3>
<p>Added in version 3.24.</p>

<p>The <b>cmake_host_system_information()</b> &lt;#command:cmake_host_system_information&gt; command offers the possibility to query the registry on the local computer. See the <b>cmake_host_system_information(QUERY WINDOWS_REGISTRY)</b> &lt;#query-windows-registry&gt; sub-command for more information.</p> <h3>Find Using Windows Registry</h3>
<p>Changed in version 3.24.</p>

<p>Options <b>HINTS</b> and <b>PATHS</b> of <b>find_file()</b> &lt;#command:find_file&gt;, <b>find_library()</b> &lt;#command:find_library&gt;, <b>find_path()</b> &lt;#command:find_path&gt;, <b>find_program()</b> &lt;#command:find_program&gt;, and <b>find_package()</b> &lt;#command:find_package&gt; commands offer the possibility, on <b>Windows</b> platform, to query the registry.</p>
<p>The formal syntax, as specified using BNF &lt;https://en.wikipedia.org/wiki/Backus%E2%80%93Naur_form&gt; notation with the regular extensions, for registry query is the following:</p>

<pre><b>registry_query</b>  ::= '[' <b>sep_definition</b>? <b>root_key</b>
                    ((<b>key_separator</b> <b>sub_key</b>)? (<b>value_separator</b> <b>value_name</b>_)?)? ']'
<b>sep_definition</b>  ::= '{' <b>value_separator</b> '}'
<b>root_key</b>        ::= 'HKLM' | 'HKEY_LOCAL_MACHINE' | 'HKCU' | 'HKEY_CURRENT_USER' |
                    'HKCR' | 'HKEY_CLASSES_ROOT' | 'HKCC' | 'HKEY_CURRENT_CONFIG' |
                    'HKU' | 'HKEY_USERS'
<b>sub_key</b>         ::= <b>element</b> (<b>key_separator</b> <b>element</b>)*
<b>key_separator</b>   ::= '/' | '\\'
<b>value_separator</b> ::= <b>element</b> | ';'
<b>value_name</b>      ::= <b>element</b> | '(default)'
<b>element</b>         ::= <b>character</b>\+
<b>character</b>       ::= &lt;any character except <b>key_separator</b> and <b>value_separator</b>&gt;
</pre>
<p>The <b>sep_definition</b> optional item offers the possibility to specify the string used to separate the <b>sub_key</b> from the <b>value_name</b> item. If not specified, the character <b>;</b> is used. Multiple <b>registry_query</b> items can be specified as part of a path.</p> 
<pre># example using default separator
find_file(... PATHS &quot;/root/[HKLM/Stuff;InstallDir]/lib[HKLM\\\\Stuff;Architecture]&quot;)
# example using different specified separators
find_library(... HINTS &quot;/root/[{|}HKCU/Stuff|InstallDir]/lib[{@@}HKCU\\\\Stuff@@Architecture]&quot;)
</pre>
<p>If the <b>value_name</b> item is not specified or has the special name <b>(default)</b>, the content of the default value, if any, will be returned. The supported types for the <b>value_name</b> are:</p> <ul> <li><b>REG_SZ</b>.</li> <li><b>REG_EXPAND_SZ</b>. The returned data is expanded.</li> <li><b>REG_DWORD</b>.</li> <li><b>REG_QWORD</b>.</li>
</ul><p>When the registry query failed, typically because the key does not exist or the data type is not supported, the string <b>/REGISTRY-NOTFOUND</b> is substituted to the <b>[]</b> query expression.</p> <h2>FIND MODULES</h2>
<p>A &quot;find module&quot; is a <b>Find&lt;PackageName&gt;.cmake</b> file to be loaded by the <b>find_package()</b> &lt;#command:find_package&gt; command when invoked for <b>&lt;PackageName&gt;</b>.</p>
<p>The primary task of a find module is to determine whether a package is available, set the <b>&lt;PackageName&gt;_FOUND</b> variable to reflect this and provide any variables, macros and imported targets required to use the package. A find module is useful in cases where an upstream library does not provide a config file package &lt;#config-file-packages&gt;.</p>
<p>The traditional approach is to use variables for everything, including libraries and executables: see the Standard Variable Names section below. This is what most of the existing find modules provided by CMake do.</p>
<p>The more modern approach is to behave as much like config file packages &lt;#config-file-packages&gt; files as possible, by providing imported target &lt;#imported-targets&gt;. This has the advantage of propagating usage requirements &lt;#target-usage-requirements&gt; to consumers.</p>
<p>In either case (or even when providing both variables and imported targets), find modules should provide backwards compatibility with old versions that had the same name.</p>
<p>A FindFoo.cmake module will typically be loaded by the command:</p> 
<pre>find_package(Foo [major[.minor[.patch[.tweak]]]]
             [EXACT] [QUIET] [REQUIRED]
             [[COMPONENTS] [components...]]
             [OPTIONAL_COMPONENTS components...]
             [NO_POLICY_SCOPE])
</pre>
<p>See the <b>find_package()</b> &lt;#command:find_package&gt; documentation for details on what variables are set for the find module. Most of these are dealt with by using <b>FindPackageHandleStandardArgs</b> &lt;#module:FindPackageHandleStandardArgs&gt;.</p>
<p>Briefly, the module should only locate versions of the package compatible with the requested version, as described by the <b>Foo_FIND_VERSION</b> family of variables. If <b>Foo_FIND_QUIETLY</b> is set to true, it should avoid printing messages, including anything complaining about the package not being found. If <b>Foo_FIND_REQUIRED</b> is set to true, the module should issue a <b>FATAL_ERROR</b> if the package cannot be found. If neither are set to true, it should print a non-fatal message if it cannot find the package.</p>
<p>Packages that find multiple semi-independent parts (like bundles of libraries) should search for the components listed in <b>Foo_FIND_COMPONENTS</b> if it is set , and only set <b>Foo_FOUND</b> to true if for each searched-for component <b>&lt;c&gt;</b> that was not found, <b>Foo_FIND_REQUIRED_&lt;c&gt;</b> is not set to true. The <b>HANDLE_COMPONENTS</b> argument of <b>find_package_handle_standard_args()</b> &lt;#command:find_package_handle_standard_args&gt; can be used to implement this.</p>
<p>If <b>Foo_FIND_COMPONENTS</b> is not set, which modules are searched for and required is up to the find module, but should be documented.</p>
<p>For internal implementation, it is a generally accepted convention that variables starting with underscore are for temporary use only.</p> <h3>Standard Variable Names</h3>
<p>For a <b>FindXxx.cmake</b> module that takes the approach of setting variables (either instead of or in addition to creating imported targets), the following variable names should be used to keep things consistent between Find modules. Note that all variables start with <b>Xxx_</b>, which (unless otherwise noted) must match exactly the name of the <b>FindXxx.cmake</b> file, including upper/lowercase. This prefix on the variable names ensures that they do not conflict with variables of other Find modules. The same pattern should also be followed for any macros, functions and imported targets defined by the Find module.</p> <dl> 
<dt><b><b>Xxx_INCLUDE_DIRS</b></b></dt> 
<dd>The final set of include directories listed in one variable for use by client code. This should not be a cache entry (note that this also means this variable should not be used as the result variable of a <b>find_path()</b> &lt;#command:find_path&gt; command - see <b>Xxx_INCLUDE_DIR</b> below for that).</dd> 
<dt><b><b>Xxx_LIBRARIES</b></b></dt> 
<dd>The libraries to use with the module. These may be CMake targets, full absolute paths to a library binary or the name of a library that the linker must find in its search path. This should not be a cache entry (note that this also means this variable should not be used as the result variable of a <b>find_library()</b> &lt;#command:find_library&gt; command - see <b>Xxx_LIBRARY</b> below for that).</dd> 
<dt><b><b>Xxx_DEFINITIONS</b></b></dt> 
<dd>The compile definitions to use when compiling code that uses the module. This really shouldn't include options such as <b>-DHAS_JPEG</b> that a client source-code file uses to decide whether to <b>#include &lt;jpeg.h&gt;</b></dd> 
<dt><b><b>Xxx_EXECUTABLE</b></b></dt> 
<dd>The full absolute path to an executable. In this case, <b>Xxx</b> might not be the name of the module, it might be the name of the tool (usually converted to all uppercase), assuming that tool has such a well-known name that it is unlikely that another tool with the same name exists. It would be appropriate to use this as the result variable of a <b>find_program()</b> &lt;#command:find_program&gt; command.</dd> 
<dt><b><b>Xxx_YYY_EXECUTABLE</b></b></dt> 
<dd>Similar to <b>Xxx_EXECUTABLE</b> except here the <b>Xxx</b> is always the module name and <b>YYY</b> is the tool name (again, usually fully uppercase). Prefer this form if the tool name is not very widely known or has the potential to clash with another tool. For greater consistency, also prefer this form if the module provides more than one executable.</dd> 
<dt><b><b>Xxx_LIBRARY_DIRS</b></b></dt> 
<dd>Optionally, the final set of library directories listed in one variable for use by client code. This should not be a cache entry.</dd> 
<dt><b><b>Xxx_ROOT_DIR</b></b></dt> 
<dd>The base directory of the installation of <b>Xxx</b> that can be optionally set by the find module if <b>Xxx</b> is found. This is useful for large packages where many files need to be referenced relative to a common base (or root) directory. Not to be confused with the <b>Xxx_ROOT</b> hint variable set from the outside for the find module to know where to look for the <b>Xxx</b>.</dd> 
<dt><b><b>Xxx_VERSION_VV</b></b></dt> 
<dd>Variables of this form specify whether the <b>Xxx</b> module being provided is version <b>VV</b> of the module. There should not be more than one variable of this form set to true for a given module. For example, a module <b>Barry</b> might have evolved over many years and gone through a number of different major versions. Version 3 of the <b>Barry</b> module might set the variable <b>Barry_VERSION_3</b> to true, whereas an older version of the module might set <b>Barry_VERSION_2</b> to true instead. It would be an error for both <b>Barry_VERSION_3</b> and <b>Barry_VERSION_2</b> to both be set to true.</dd> 
<dt><b><b>Xxx_WRAP_YY</b></b></dt> 
<dd>When a variable of this form is set to false, it indicates that the relevant wrapping command should not be used. The wrapping command depends on the module, it may be implied by the module name or it might be specified by the <b>YY</b> part of the variable.</dd> 
<dt><b><b>Xxx_Yy_FOUND</b></b></dt> 
<dd>For variables of this form, <b>Yy</b> is the name of a component for the module. It should match exactly one of the valid component names that may be passed to the <b>find_package()</b> &lt;#command:find_package&gt; command for the module. If a variable of this form is set to false, it means that the <b>Yy</b> component of module <b>Xxx</b> was not found or is not available. Variables of this form would typically be used for optional components so that the caller can check whether an optional component is available.</dd> 
<dt><b><b>Xxx_FOUND</b></b></dt> 
<dd>When the <b>find_package()</b> &lt;#command:find_package&gt; command returns to the caller, this variable will be set to true if the module was deemed to have been found successfully.</dd> 
<dt><b><b>Xxx_NOT_FOUND_MESSAGE</b></b></dt> 
<dd>Should be set by config-files in the case that it has set <b>Xxx_FOUND</b> to FALSE. The contained message will be printed by the <b>find_package()</b> &lt;#command:find_package&gt; command and by <b>find_package_handle_standard_args()</b> &lt;#command:find_package_handle_standard_args&gt; to inform the user about the problem. Use this instead of calling <b>message()</b> &lt;#command:message&gt; directly to report a reason for failing to find the module or package.</dd> 
<dt><b><b>Xxx_RUNTIME_LIBRARY_DIRS</b></b></dt> 
<dd>Optionally, the runtime library search path for use when running an executable linked to shared libraries. The list should be used by user code to create the <b>PATH</b> on windows or <b>LD_LIBRARY_PATH</b> on UNIX. This should not be a cache entry.</dd> 
<dt><b><b>Xxx_VERSION</b></b></dt> 
<dd>The full version string of the package found, if any. Note that some existing modules may also provide <b>Xxx_VERSION_STRING</b>, as it was traditionally used before the current naming convention.</dd> 
<dt><b><b>Xxx_VERSION_MAJOR</b></b></dt> 
<dd>The major version of the package found, if any.</dd> 
<dt><b><b>Xxx_VERSION_MINOR</b></b></dt> 
<dd>The minor version of the package found, if any.</dd> 
<dt><b><b>Xxx_VERSION_PATCH</b></b></dt> 
<dd>The patch version of the package found, if any.</dd>
</dl><p>The following names should not usually be used in <b>CMakeLists.txt</b> files. They are intended for use by Find modules to specify and cache the locations of specific files or directories. Users are typically able to set and edit these variables to control the behavior of Find modules (like entering the path to a library manually):</p> <dl> 
<dt><b><b>Xxx_LIBRARY</b></b></dt> 
<dd>The path of the library. Use this form only when the module provides a single library. It is appropriate to use this as the result variable in a <b>find_library()</b> &lt;#command:find_library&gt; command.</dd> 
<dt><b><b>Xxx_Yy_LIBRARY</b></b></dt> 
<dd>The path of library <b>Yy</b> provided by the module <b>Xxx</b>. Use this form when the module provides more than one library or where other modules may also provide a library of the same name. It is also appropriate to use this form as the result variable in a <b>find_library()</b> &lt;#command:find_library&gt; command.</dd> 
<dt><b><b>Xxx_INCLUDE_DIR</b></b></dt> 
<dd>When the module provides only a single library, this variable can be used to specify where to find headers for using the library (or more accurately, the path that consumers of the library should add to their header search path). It would be appropriate to use this as the result variable in a <b>find_path()</b> &lt;#command:find_path&gt; command.</dd> 
<dt><b><b>Xxx_Yy_INCLUDE_DIR</b></b></dt> 
<dd>If the module provides more than one library or where other modules may also provide a library of the same name, this form is recommended for specifying where to find headers for using library <b>Yy</b> provided by the module. Again, it would be appropriate to use this as the result variable in a <b>find_path()</b> &lt;#command:find_path&gt; command.</dd>
</dl><p>To prevent users being overwhelmed with settings to configure, try to keep as many options as possible out of the cache, leaving at least one option which can be used to disable use of the module, or locate a not-found library (e.g. <b>Xxx_ROOT_DIR</b>). For the same reason, mark most cache options as advanced. For packages which provide both debug and release binaries, it is common to create cache variables with a <b>_LIBRARY_&lt;CONFIG&gt;</b> suffix, such as <b>Foo_LIBRARY_RELEASE</b> and <b>Foo_LIBRARY_DEBUG</b>. The <b>SelectLibraryConfigurations</b> &lt;#module:SelectLibraryConfigurations&gt; module can be helpful for such cases.</p>
<p>While these are the standard variable names, backward compatibility should be provided for any previously used names in the find module that is replacing an older version. Old variable names should be documented as deprecated to discourage further use.</p> <h3>A Sample Find Module</h3>
<p>We will describe how to create a simple find module for a library <b>Foo</b>.</p>
<p>The top of the module should begin with a license notice, followed by a blank line, and then followed by a Bracket Comment &lt;#bracket-comment&gt;. The comment should begin with <b>.rst:</b> to indicate that the rest of its content is reStructuredText-format documentation. For example:</p> 
<pre># Distributed under the OSI-approved BSD 3-Clause License.  See accompanying
# file LICENSE.rst or https://cmake.org/licensing for details.
#[=======================================================================[.rst:
FindFoo
-------
Finds the Foo library.
Imported Targets
^^^^^^^^^^^^^^^^
This module provides the following imported targets, if found:
``Foo::Foo``
  The Foo library
Result Variables
^^^^^^^^^^^^^^^^
This module defines the following variables:
``Foo_FOUND``
  Boolean indicating whether (the requested version of) Foo was found.
``Foo_VERSION``
  The version of the Foo library which was found.
``Foo_INCLUDE_DIRS``
  Include directories needed to use Foo.
``Foo_LIBRARIES``
  Libraries needed to link to Foo.
Cache Variables
^^^^^^^^^^^^^^^
The following cache variables may also be set:
``Foo_INCLUDE_DIR``
  The directory containing ``foo.h``.
``Foo_LIBRARY``
  The path to the Foo library.
#]=======================================================================]
</pre>
<p>The module documentation consists of:</p> <ul> <li>An underlined heading specifying the module name.</li> <li>A simple description of what the module finds. More description may be required for some packages. If there are caveats or other details users of the module should be aware of, specify them here.</li> <li>A section listing imported targets provided by the module, if any.</li> <li>A section listing result variables provided by the module.</li> <li>Optionally a section listing cache variables used by the module, if any.</li>
</ul><p>If the package provides any macros or functions, they should be listed in an additional section, but can be documented by additional <b>.rst:</b> comment blocks immediately above where those macros or functions are defined.</p>
<p>The find module implementation may begin below the documentation block. Now the actual libraries and so on have to be found. The code here will obviously vary from module to module (dealing with that, after all, is the point of find modules), but there tends to be a common pattern for libraries.</p>
<p>First, we try to use <b>pkg-config</b> to find the library. Note that we cannot rely on this, as it may not be available, but it provides a good starting point.</p> 
<pre>find_package(PkgConfig)
if(PkgConfig_FOUND)
  pkg_check_modules(PC_Foo QUIET Foo)
endif()
</pre>
<p>This should define some variables starting <b>PC_Foo_</b> that contain the information from the <b>Foo.pc</b> file.</p>
<p>Now we need to find the libraries and include files; we use the information from <b>pkg-config</b> to provide hints to CMake about where to look before checking other default paths.</p> 
<pre>find_path(Foo_INCLUDE_DIR
  NAMES foo.h
  HINTS ${PC_Foo_INCLUDE_DIRS}
  PATH_SUFFIXES Foo
)
find_library(Foo_LIBRARY
  NAMES foo
  HINTS ${PC_Foo_LIBRARY_DIRS}
)
</pre>
<p>Alternatively, if the library is available with multiple configurations, the <b>SelectLibraryConfigurations</b> &lt;#module:SelectLibraryConfigurations&gt; module can be used to automatically set the <b>Foo_LIBRARY</b> variable instead:</p> 
<pre>find_library(Foo_LIBRARY_RELEASE
  NAMES foo
  HINTS ${PC_Foo_LIBRARY_DIRS}/Release
)
find_library(Foo_LIBRARY_DEBUG
  NAMES foo
  HINTS ${PC_Foo_LIBRARY_DIRS}/Debug
)
include(SelectLibraryConfigurations)
select_library_configurations(Foo)
</pre>
<p>If there is a good way of getting the version (from a header file, for example), that information can be used to set <b>Foo_VERSION</b>. Otherwise, attempt to use the information from the <b>pkg-config</b>:</p> 
<pre>set(Foo_VERSION ${PC_Foo_VERSION})
</pre>
<p>Now we can use the <b>FindPackageHandleStandardArgs</b> &lt;#module:FindPackageHandleStandardArgs&gt; module to handle most of the remaining steps for us:</p> 
<pre>include(FindPackageHandleStandardArgs)
find_package_handle_standard_args(Foo
  REQUIRED_VARS
    Foo_LIBRARY
    Foo_INCLUDE_DIR
  VERSION_VAR Foo_VERSION
)
</pre>
<p>This will check that the <b>REQUIRED_VARS</b> contain values (that do not end in <b>-NOTFOUND</b>) and set <b>Foo_FOUND</b> appropriately. It will also cache those values. If <b>Foo_VERSION</b> is set, and a required version was passed to <b>find_package()</b> &lt;#command:find_package&gt;, it will check the requested version against the one in <b>Foo_VERSION</b>. It will also print messages as appropriate; note that if the package was found, it will print the contents of the first required variable to indicate where it was found.</p>
<p>At this point, we have to provide a way for users of the find module to link to the library or libraries that were found. There are two approaches, as discussed in the Find Modules section above. The traditional variable approach looks like</p> 
<pre>if(Foo_FOUND)
  set(Foo_LIBRARIES ${Foo_LIBRARY})
  set(Foo_INCLUDE_DIRS ${Foo_INCLUDE_DIR})
  set(Foo_DEFINITIONS ${PC_Foo_CFLAGS_OTHER})
endif()
</pre>
<p>If more than one library was found, all of them should be included in these variables (see the Standard Variable Names section for more information).</p>
<p>When providing imported targets, these should be namespaced (hence the <b>Foo::</b> prefix); CMake will recognize that values passed to <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; that contain <b>::</b> in their name are supposed to be imported targets (rather than just library names), and will produce appropriate diagnostic messages if that target does not exist (see policy <b>CMP0028</b> &lt;#policy:CMP0028&gt;).</p> 
<pre>if(Foo_FOUND AND NOT TARGET Foo::Foo)
  add_library(Foo::Foo UNKNOWN IMPORTED)
  set_target_properties(Foo::Foo PROPERTIES
    IMPORTED_LOCATION &quot;${Foo_LIBRARY}&quot;
    INTERFACE_COMPILE_OPTIONS &quot;${PC_Foo_CFLAGS_OTHER}&quot;
    INTERFACE_INCLUDE_DIRECTORIES &quot;${Foo_INCLUDE_DIR}&quot;
  )
endif()
</pre>
<p>One thing to note about this is that the <b>INTERFACE_INCLUDE_DIRECTORIES</b> and similar properties should only contain information about the target itself, and not any of its dependencies. Instead, those dependencies should also be targets, and CMake should be told that they are dependencies of this target. CMake will then combine all the necessary information automatically.</p>
<p>The type of the <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target created in the <b>add_library()</b> &lt;#command:add_library&gt; command can always be specified as <b>UNKNOWN</b> type. This simplifies the code in cases where static or shared variants may be found, and CMake will determine the type by inspecting the files.</p>
<p>If the library is available with multiple configurations, the <b>IMPORTED_CONFIGURATIONS</b> &lt;#prop_tgt:IMPORTED_CONFIGURATIONS&gt; target property should also be populated:</p> 
<pre>if(Foo_FOUND)
  if (NOT TARGET Foo::Foo)
    add_library(Foo::Foo UNKNOWN IMPORTED)
  endif()
  if (Foo_LIBRARY_RELEASE)
    set_property(TARGET Foo::Foo APPEND PROPERTY
      IMPORTED_CONFIGURATIONS RELEASE
    )
    set_target_properties(Foo::Foo PROPERTIES
      IMPORTED_LOCATION_RELEASE &quot;${Foo_LIBRARY_RELEASE}&quot;
    )
  endif()
  if (Foo_LIBRARY_DEBUG)
    set_property(TARGET Foo::Foo APPEND PROPERTY
      IMPORTED_CONFIGURATIONS DEBUG
    )
    set_target_properties(Foo::Foo PROPERTIES
      IMPORTED_LOCATION_DEBUG &quot;${Foo_LIBRARY_DEBUG}&quot;
    )
  endif()
  set_target_properties(Foo::Foo PROPERTIES
    INTERFACE_COMPILE_OPTIONS &quot;${PC_Foo_CFLAGS_OTHER}&quot;
    INTERFACE_INCLUDE_DIRECTORIES &quot;${Foo_INCLUDE_DIR}&quot;
  )
endif()
</pre>
<p>The <b>RELEASE</b> variant should be listed first in the property so that the variant is chosen if the user uses a configuration which is not an exact match for any listed <b>IMPORTED_CONFIGURATIONS</b>.</p>
<p>Most of the cache variables should be marked as advanced to remain hidden in GUI interfaces such as <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; or <b><a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)&gt;, unless the user explicitly chooses to display and modify them:</p> 
<pre>mark_as_advanced(
  Foo_INCLUDE_DIR
  Foo_LIBRARY
)
</pre>
<p>If this find module replaces an older module version that provided variables before the current standard variables naming conventions, also backward compatibility variables should be provided to cause the least disruption possible. For example:</p> 
<pre># Backward compatibility variables
set(Foo_VERSION_STRING ${Foo_VERSION})
</pre>
<h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
