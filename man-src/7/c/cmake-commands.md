---
title: "cmake-commands(7)"
name: "cmake-commands"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-commands/"
description: "cmake-commands – CMake Language Command Reference"
---

<p>cmake-commands – CMake Language Command Reference</p> <h2>SCRIPTING COMMANDS</h2>
<p>These commands are always available.</p> <h3>block</h3>
<p>Added in version 3.25.</p>

<p>Evaluate a group of commands with a dedicated variable and/or policy scope.</p> 
<pre>block([SCOPE_FOR [POLICIES] [VARIABLES]] [PROPAGATE &lt;var-name&gt;...])
  &lt;commands&gt;
endblock()
</pre>
<p>All commands between <b>block()</b> and the matching <b>endblock()</b> &lt;#command:endblock&gt; are recorded without being invoked. Once the <b>endblock()</b> &lt;#command:endblock&gt; is evaluated, the recorded list of commands is invoked inside the requested scopes, then the scopes created by the <b>block()</b> command are removed.</p> <dl> 
<dt><b><b>SCOPE_FOR</b></b></dt> 
<dd>Specify which scopes must be created.</dd>
</dl> <dl> 
<dt><b><b>POLICIES</b></b></dt> 
<dd>Create a new policy scope. This is equivalent to <b>cmake_policy(PUSH)</b> &lt;#push&gt; with an automatic <b>cmake_policy(POP)</b> &lt;#pop&gt; when leaving the block scope.</dd> 
<dt><b><b>VARIABLES</b></b></dt> 
<dd>Create a new variable scope.</dd>
</dl>
<p>If <b>SCOPE_FOR</b> is not specified, this is equivalent to:</p> 
<pre>block(SCOPE_FOR VARIABLES POLICIES)
</pre>
<dl> 
<dt><b><b>PROPAGATE</b></b></dt> 
<dd>When a variable scope is created by the <b>block()</b> command, this option sets or unsets the specified variables in the parent scope. This is equivalent to <b>set(PARENT_SCOPE)</b> &lt;#command:set&gt; or <b>unset(PARENT_SCOPE)</b> &lt;#command:unset&gt; commands.</dd>
</dl> 
<pre>set(var1 &quot;INIT1&quot;)
set(var2 &quot;INIT2&quot;)
set(var3 &quot;INIT3&quot;)
block(PROPAGATE var1 var2)
  set(var1 &quot;VALUE1&quot;)
  unset(var2)
  set(var3 &quot;VALUE3&quot;)
endblock()
# Now var1 holds VALUE1, var2 is unset, and var3 holds the initial value INIT3
</pre>
<p>This option is only allowed when a variable scope is created. An error will be raised in the other cases.</p><p>When the <b>block()</b> is inside a <b>foreach()</b> &lt;#command:foreach&gt; or <b>while()</b> &lt;#command:while&gt; command, the <b>break()</b> &lt;#command:break&gt; and <b>continue()</b> &lt;#command:continue&gt; commands can be used inside the block.</p> 
<pre>while(TRUE)
  block()
     ...
     # the break() command will terminate the while() command
     break()
  endblock()
endwhile()
</pre>
<h3>See Also</h3> <ul> <li><b>endblock()</b> &lt;#command:endblock&gt;</li> <li><b>return()</b> &lt;#command:return&gt;</li> <li><b>cmake_policy()</b> &lt;#command:cmake_policy&gt;</li>
</ul><h3>break</h3>
<p>Break from an enclosing foreach or while loop.</p> 
<pre>break()
</pre>
<p>Breaks from an enclosing <b>foreach()</b> &lt;#command:foreach&gt; or <b>while()</b> &lt;#command:while&gt; loop.</p>
<p>See also the <b>continue()</b> &lt;#command:continue&gt; command.</p> <h3>cmake_host_system_information</h3>
<p>Query various host system information.</p> <h3>Synopsis</h3> 
<pre>Query host system specific information
  cmake_host_system_information(RESULT &lt;variable&gt; QUERY &lt;key&gt; ...)
Query the Windows registry
  cmake_host_system_information(RESULT &lt;variable&gt; QUERY WINDOWS_REGISTRY &lt;key&gt; ...)
</pre>
<h3>Query host system specific information</h3> <dl> 
<dt><b>cmake_host_system_information(RESULT &lt;variable&gt; QUERY &lt;key&gt; ...)</b></dt> 

</dl><p>Queries system information of the host system on which cmake runs. One or more <b>&lt;key&gt;</b> can be provided to select the information to be queried. The list of queried values is stored in <b>&lt;variable&gt;</b>.</p>
<p><b>&lt;key&gt;</b> can be one of the following values:</p> <dl> 
<dt><b><b>NUMBER_OF_LOGICAL_CORES</b></b></dt> 
<dd>Number of logical cores</dd> 
<dt><b><b>NUMBER_OF_PHYSICAL_CORES</b></b></dt> 
<dd>Number of physical cores</dd> 
<dt><b><b>HOSTNAME</b></b></dt> 
<dd>Hostname</dd> 
<dt><b><b>FQDN</b></b></dt> 
<dd>Fully qualified domain name</dd> 
<dt><b><b>TOTAL_VIRTUAL_MEMORY</b></b></dt> 
<dd>Total virtual memory in MiB [1]</dd> 
<dt><b><b>AVAILABLE_VIRTUAL_MEMORY</b></b></dt> 
<dd>Available virtual memory in MiB [1]</dd> 
<dt><b><b>TOTAL_PHYSICAL_MEMORY</b></b></dt> 
<dd>Total physical memory in MiB [1]</dd> 
<dt><b><b>AVAILABLE_PHYSICAL_MEMORY</b></b></dt> 
<dd>Available physical memory in MiB [1]</dd> 
<dt><b><b>IS_64BIT</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor is 64Bit</p> </dd> 
<dt><b><b>HAS_FPU</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor has floating point unit</p> </dd> 
<dt><b><b>HAS_MMX</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor supports MMX instructions</p> </dd> 
<dt><b><b>HAS_MMX_PLUS</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor supports Ext. MMX instructions</p> </dd> 
<dt><b><b>HAS_SSE</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor supports SSE instructions</p> </dd> 
<dt><b><b>HAS_SSE2</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor supports SSE2 instructions</p> </dd> 
<dt><b><b>HAS_SSE_FP</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor supports SSE FP instructions</p> </dd> 
<dt><b><b>HAS_SSE_MMX</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor supports SSE MMX instructions</p> </dd> 
<dt><b><b>HAS_AMD_3DNOW</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor supports 3DNow instructions</p> </dd> 
<dt><b><b>HAS_AMD_3DNOW_PLUS</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor supports 3DNow+ instructions</p> </dd> 
<dt><b><b>HAS_IA64</b></b></dt> 
<dd>Added in version 3.10.  <p>One if IA64 processor emulating x86</p> </dd> 
<dt><b><b>HAS_SERIAL_NUMBER</b></b></dt> 
<dd>Added in version 3.10.  <p>One if processor has serial number</p> </dd> 
<dt><b><b>HAS_APIC</b></b></dt> 
<dd>Added in version 4.3.  <p>One if processor supports APIC</p> </dd> 
<dt><b><b>HAS_L1_CACHE</b></b></dt> 
<dd>Added in version 4.3.  <p>One if processor has L1 cache</p> </dd> 
<dt><b><b>PROCESSOR_SERIAL_NUMBER</b></b></dt> 
<dd>Added in version 3.10.  <p>Processor serial number</p> </dd> 
<dt><b><b>PROCESSOR_NAME</b></b></dt> 
<dd>Added in version 3.10.  <p>Human readable processor name</p> </dd> 
<dt><b><b>PROCESSOR_DESCRIPTION</b></b></dt> 
<dd>Added in version 3.10.  <p>Human readable full processor description</p> </dd> 
<dt><b><b>LOCALE_CHARSET</b></b></dt> 
<dd>Added in version 4.3.  <p>The locale's character set, if known, otherwise empty.</p> <p>This is the encoding &lt;#cmake-language-encoding&gt; expected in <b><a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)&gt; files and scripts:</p> </dd>
</dl> <ul> <li>On Windows, this is always <b>UTF-8</b>.</li> <li>On UNIX and macOS, this is based on the current locale.</li>
</ul>
<dl> 
<dt><b><b>OS_NAME</b></b></dt> 
<dd>Added in version 3.10.  <p>The host operating system name:</p> </dd>
</dl> <ul> <li>On UNIX platforms, this is <b>uname -s</b>.</li> <li>On Apple platforms, this is <b>sw_vers -productName</b>.</li> <li>On Windows, this is <b>Windows</b>.</li>
</ul>
<p>See also <b>CMAKE_HOST_SYSTEM_NAME</b> &lt;#variable:CMAKE_HOST_SYSTEM_NAME&gt;.</p>
<dl> 
<dt><b><b>OS_RELEASE</b></b></dt> 
<dd>Added in version 3.10.  <p>The OS sub-type e.g. on Windows <b>Professional</b></p> </dd> 
<dt><b><b>OS_VERSION</b></b></dt> 
<dd>Added in version 3.10.  <p>The OS build ID</p> </dd> 
<dt><b><b>OS_PLATFORM</b></b></dt> 
<dd>Added in version 3.10.  <p>See <b>CMAKE_HOST_SYSTEM_PROCESSOR</b> &lt;#variable:CMAKE_HOST_SYSTEM_PROCESSOR&gt;</p> </dd> 
<dt><b><b>MSYSTEM_PREFIX</b></b></dt> 
<dd>Added in version 3.28.  <p>Available only on Windows hosts. In a MSYS or MinGW development environment that sets the <b>MSYSTEM</b> environment variable, this is its installation prefix. Otherwise, this is the empty string.</p> </dd> 
<dt><b><b>FAMILY_ID</b></b></dt> 
<dd>Added in version 4.3.  <p>The processor family name</p> </dd> 
<dt><b><b>MODEL_ID</b></b></dt> 
<dd>Added in version 4.3.  <p>The processor model ID</p> </dd> 
<dt><b><b>MODEL_NAME</b></b></dt> 
<dd>Added in version 4.3.  <p>The processor model name</p> </dd> 
<dt><b><b>PROCESSOR_APIC_ID</b></b></dt> 
<dd>Added in version 4.3.  <p>The processor APIC ID</p> </dd> 
<dt><b><b>PROCESSOR_CACHE_SIZE</b></b></dt> 
<dd>Added in version 4.3.  <p>The processor L1 cache size</p> </dd> 
<dt><b><b>PROCESSOR_CLOCK_FREQUENCY</b></b></dt> 
<dd>Added in version 4.3.  <p>The processor clock frequency</p> </dd> 
<dt><b><b>VENDOR_ID</b></b></dt> 
<dd>Added in version 4.3.  <p>The processor vendor ID</p> </dd> 
<dt><b><b>VENDOR_STRING</b></b></dt> 
<dd>Added in version 4.3.  <p>The processor vendor string</p> </dd> 
<dt><b><b>DISTRIB_INFO</b></b></dt> 
<dd>Added in version 3.22.  <p>Read <b>/etc/os-release</b> file and define the given <b>&lt;variable&gt;</b> into a list of read variables</p> </dd> 
<dt><b><b>DISTRIB_&lt;name&gt;</b></b></dt> 
<dd>Added in version 3.22.  <p>Get the <b>&lt;name&gt;</b> variable (see man 5 os-release &lt;https://www.freedesktop.org/software/systemd/man/latest/os-release.html&gt;) if it exists in the <b>/etc/os-release</b> file</p> <p>Example:</p> </dd>
</dl> 
<pre>cmake_host_system_information(RESULT PRETTY_NAME QUERY DISTRIB_PRETTY_NAME)
message(STATUS &quot;${PRETTY_NAME}&quot;)
cmake_host_system_information(RESULT DISTRO QUERY DISTRIB_INFO)
foreach(VAR IN LISTS DISTRO)
  message(STATUS &quot;${VAR}=`${${VAR}}`&quot;)
endforeach()
</pre>
<p>Output:</p> 
<pre>-- Ubuntu 20.04.2 LTS
-- DISTRO_BUG_REPORT_URL=`https://bugs.launchpad.net/ubuntu/`
-- DISTRO_HOME_URL=`https://www.ubuntu.com/`
-- DISTRO_ID=`ubuntu`
-- DISTRO_ID_LIKE=`debian`
-- DISTRO_NAME=`Ubuntu`
-- DISTRO_PRETTY_NAME=`Ubuntu 20.04.2 LTS`
-- DISTRO_PRIVACY_POLICY_URL=`https://www.ubuntu.com/legal/terms-and-policies/privacy-policy`
-- DISTRO_SUPPORT_URL=`https://help.ubuntu.com/`
-- DISTRO_UBUNTU_CODENAME=`focal`
-- DISTRO_VERSION=`20.04.2 LTS (Focal Fossa)`
-- DISTRO_VERSION_CODENAME=`focal`
-- DISTRO_VERSION_ID=`20.04`
</pre>
<p>If <b>/etc/os-release</b> file is not found, the command tries to gather OS identification via fallback scripts. The fallback script can use various distribution-specific files &lt;http://linuxmafia.com/faq/Admin/release-files.html&gt; to collect OS identification data and map it into man 5 os-release &lt;https://www.freedesktop.org/software/systemd/man/latest/os-release.html&gt; variables.</p> <h3>Fallback Interface Variables</h3> <dl> 
<dt><b>CMAKE_GET_OS_RELEASE_FALLBACK_SCRIPTS</b></dt> 
<dd>In addition to the scripts shipped with CMake, a user may append full paths of their script(s) to this list. The script filename has the following format: <b>NNN-&lt;name&gt;.cmake</b>, where <b>NNN</b> is three digits used to apply collected scripts in a specific order.</dd>
</dl><dl> 
<dt><b>CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_&lt;varname&gt;</b></dt> 
<dd>Variables collected by the user provided fallback script ought to be assigned to CMake variables using this naming convention. Example, the <b>ID</b> variable from the manual becomes <b>CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_ID</b>.</dd>
</dl><dl> 
<dt><b>CMAKE_GET_OS_RELEASE_FALLBACK_RESULT</b></dt> 
<dd>The fallback script ought to store names of all assigned <b>CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_&lt;varname&gt;</b> variables in this list.</dd>
</dl><p>Example:</p> 
<pre># 000-FallbackScript.cmake
#
# Try to detect some old distribution
# See also
# - http://linuxmafia.com/faq/Admin/release-files.html
#
if(NOT EXISTS &quot;${CMAKE_SYSROOT}/etc/foobar-release&quot;)
  return()
endif()
# Get the first string only
file(
    STRINGS &quot;${CMAKE_SYSROOT}/etc/foobar-release&quot; CMAKE_GET_OS_RELEASE_FALLBACK_CONTENT
    LIMIT_COUNT 1
  )
#
# Example:
#
#   Foobar distribution release 1.2.3 (server)
#
if(CMAKE_GET_OS_RELEASE_FALLBACK_CONTENT MATCHES &quot;Foobar distribution release ([0-9\.]+) .*&quot;)
  set(CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_NAME Foobar)
  set(CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_PRETTY_NAME &quot;${CMAKE_GET_OS_RELEASE_FALLBACK_CONTENT}&quot;)
  set(CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_ID foobar)
  set(CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_VERSION ${CMAKE_MATCH_1})
  set(CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_VERSION_ID ${CMAKE_MATCH_1})
  list(
      APPEND CMAKE_GET_OS_RELEASE_FALLBACK_RESULT
      CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_NAME
      CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_PRETTY_NAME
      CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_ID
      CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_VERSION
      CMAKE_GET_OS_RELEASE_FALLBACK_RESULT_VERSION_ID
    )
endif()
unset(CMAKE_GET_OS_RELEASE_FALLBACK_CONTENT)
</pre>
<p>Then this script can be applied as a fallback to determine the missing host system information:</p> 
<pre>list(
  APPEND
  CMAKE_GET_OS_RELEASE_FALLBACK_SCRIPTS
  ${CMAKE_CURRENT_SOURCE_DIR}/000-FallbackScript.cmake
)
cmake_host_system_information(RESULT info QUERY DISTRIB_INFO)
</pre>
<h2>FOOTNOTES</h2>
<dl> 
<dt>[1]</dt> 
<dd>One MiB (mebibyte) is equal to 1024x1024 bytes.</dd>
</dl> <h3>Query the Windows registry</h3>
<p>Added in version 3.24.</p>
 <dl> 
<dt><b>cmake_host_system_information(RESULT &lt;variable&gt; QUERY WINDOWS_REGISTRY &lt;key&gt; [VALUE_NAMES|SUBKEYS|VALUE &lt;name&gt;] [VIEW (64|32|64_32|32_64|HOST|TARGET|BOTH)] [SEPARATOR &lt;separator&gt;] [ERROR_VARIABLE &lt;result&gt;])</b></dt> 

</dl><p>Performs query operations on local computer registry subkey. Returns a list of subkeys or value names that are located under the specified subkey in the registry or the data of the specified value name. The result of the queried entity is stored in <b>&lt;variable&gt;</b>.</p>
<p><b>Note:</b></p> <p>Querying registry for any other platforms than <b>Windows</b>, including <b>CYGWIN</b>, will always returns an empty string and sets an error message in the variable specified with sub-option <b>ERROR_VARIABLE</b>.</p><p><b>&lt;key&gt;</b> specify the full path of a subkey on the local computer. The <b>&lt;key&gt;</b> must include a valid root key. Valid root keys for the local computer are:</p> <ul> <li><b>HKLM</b> or <b>HKEY_LOCAL_MACHINE</b></li> <li><b>HKCU</b> or <b>HKEY_CURRENT_USER</b></li> <li><b>HKCR</b> or <b>HKEY_CLASSES_ROOT</b></li> <li><b>HKU</b> or <b>HKEY_USERS</b></li> <li><b>HKCC</b> or <b>HKEY_CURRENT_CONFIG</b></li>
</ul><p>And, optionally, the path to a subkey under the specified root key. The path separator can be the slash or the backslash. <b>&lt;key&gt;</b> is not case sensitive. For example:</p> 
<pre>cmake_host_system_information(RESULT result QUERY WINDOWS_REGISTRY &quot;HKLM&quot;)
cmake_host_system_information(RESULT result QUERY WINDOWS_REGISTRY &quot;HKLM/SOFTWARE/Kitware&quot;)
cmake_host_system_information(RESULT result QUERY WINDOWS_REGISTRY &quot;HKCU\\SOFTWARE\\Kitware&quot;)
</pre>
<dl> 
<dt><b><b>VALUE_NAMES</b></b></dt> 
<dd>Request the list of value names defined under <b>&lt;key&gt;</b>. If a default value is defined, it will be identified with the special name <b>(default)</b>.</dd> 
<dt><b><b>SUBKEYS</b></b></dt> 
<dd>Request the list of subkeys defined under <b>&lt;key&gt;</b>.</dd> 
<dt><b><b>VALUE &lt;name&gt;</b></b></dt> 
<dd>Request the data stored in value named <b>&lt;name&gt;</b>. If <b>VALUE</b> is not specified or argument is the special name <b>(default)</b>, the content of the default value, if any, will be returned.</dd>
</dl> 
<pre># query default value for HKLM/SOFTWARE/Kitware key
cmake_host_system_information(RESULT result
                              QUERY WINDOWS_REGISTRY &quot;HKLM/SOFTWARE/Kitware&quot;)
# query default value for HKLM/SOFTWARE/Kitware key using special value name
cmake_host_system_information(RESULT result
                              QUERY WINDOWS_REGISTRY &quot;HKLM/SOFTWARE/Kitware&quot;
                              VALUE &quot;(default)&quot;)
</pre>
<p>Supported types are:</p> <ul> <li><b>REG_SZ</b>.</li> <li><b>REG_EXPAND_SZ</b>. The returned data is expanded.</li> <li><b>REG_MULTI_SZ</b>. The returned is expressed as a CMake list. See also <b>SEPARATOR</b> sub-option.</li> <li><b>REG_DWORD</b>.</li> <li><b>REG_QWORD</b>.</li>
</ul>
<p>For all other types, an empty string is returned.</p>
<dl> 
<dt><b><b>VIEW</b></b></dt> 
<dd>Specify which registry views must be queried. When not specified, <b>BOTH</b> view is used.</dd>
</dl> <dl> 
<dt><b><b>64</b></b></dt> 
<dd>Query the 64bit registry. On <b>32bit Windows</b>, returns always an empty string.</dd> 
<dt><b><b>32</b></b></dt> 
<dd>Query the 32bit registry.</dd> 
<dt><b><b>64_32</b></b></dt> 
<dd>For <b>VALUE</b> sub-option or default value, query the registry using view <b>64</b>, and if the request failed, query the registry using view <b>32</b>. For <b>VALUE_NAMES</b> and <b>SUBKEYS</b> sub-options, query both views (<b>64</b> and <b>32</b>) and merge the results (sorted and duplicates removed).</dd> 
<dt><b><b>32_64</b></b></dt> 
<dd>For <b>VALUE</b> sub-option or default value, query the registry using view <b>32</b>, and if the request failed, query the registry using view <b>64</b>. For <b>VALUE_NAMES</b> and <b>SUBKEYS</b> sub-options, query both views (<b>32</b> and <b>64</b>) and merge the results (sorted and duplicates removed).</dd> 
<dt><b><b>HOST</b></b></dt> 
<dd>Query the registry matching the architecture of the host: <b>64</b> on <b>64bit</b> <b>Windows</b> and <b>32</b> on <b>32bit Windows</b>.</dd> 
<dt><b><b>TARGET</b></b></dt> 
<dd>Query the registry matching the architecture specified by <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable. If not defined, fallback to <b>HOST</b> view.</dd> 
<dt><b><b>BOTH</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>). The order depends of the following rules: If <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is defined. Use the following view depending of the content of this variable:</dd>
</dl> <ul> <li><b>8</b>: <b>64_32</b></li> <li><b>4</b>: <b>32_64</b></li>
</ul>
<p>If <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is not defined, rely on architecture of the host:</p> <ul> <li><b>64bit</b>: <b>64_32</b></li> <li><b>32bit</b>: <b>32</b></li>
</ul>
<dl> 
<dt><b><b>SEPARATOR</b></b></dt> 
<dd>Specify the separator character for <b>REG_MULTI_SZ</b> type. When not specified, the character <b>\0</b> is used.</dd> 
<dt><b><b>ERROR_VARIABLE &lt;result&gt;</b></b></dt> 
<dd>Returns any error raised during query operation. In case of success, the variable holds an empty string.</dd>
</dl><h3>cmake_language</h3>
<p>Added in version 3.18.</p>

<p>Call meta-operations on CMake commands.</p> <h3>Synopsis</h3> 
<pre>cmake_language(CALL &lt;command&gt; [&lt;arg&gt;...])
cmake_language(EVAL CODE &lt;code&gt;...)
cmake_language(DEFER &lt;options&gt;... CALL &lt;command&gt; [&lt;arg&gt;...])
cmake_language(SET_DEPENDENCY_PROVIDER &lt;command&gt; SUPPORTED_METHODS &lt;methods&gt;...)
cmake_language(GET_MESSAGE_LOG_LEVEL &lt;out-var&gt;)
cmake_language(EXIT &lt;exit-code&gt;)
cmake_language(TRACE &lt;boolean&gt; ...)
</pre>
<h3>Introduction</h3>
<p>This command will call meta-operations on built-in CMake commands or those created via the <b>macro()</b> &lt;#command:macro&gt; or <b>function()</b> &lt;#command:function&gt; commands.</p>
<p><b>cmake_language</b> does not introduce a new variable or policy scope.</p> <h3>Calling Commands</h3> <dl> 
<dt><b>cmake_language(CALL &lt;command&gt; [&lt;arg&gt;...])</b></dt> 
<dd>Calls the named <b>&lt;command&gt;</b> with the given arguments (if any). For example, the code:</dd>
</dl> 
<pre>set(message_command &quot;message&quot;)
cmake_language(CALL ${message_command} STATUS &quot;Hello World!&quot;)
</pre>
<p>is equivalent to</p> 
<pre>message(STATUS &quot;Hello World!&quot;)
</pre>
<p><b>Note:</b></p> <p>To ensure consistency of the code, the following commands are not allowed:</p>
<ul> <li><b>if</b> / <b>elseif</b> / <b>else</b> / <b>endif</b></li> <li><b>block</b> / <b>endblock</b></li> <li><b>while</b> / <b>endwhile</b></li> <li><b>foreach</b> / <b>endforeach</b></li> <li><b>function</b> / <b>endfunction</b></li> <li><b>macro</b> / <b>endmacro</b></li>
</ul>
<h3>Evaluating Code</h3> <dl> 
<dt><b>cmake_language(EVAL CODE &lt;code&gt;...)</b></dt> 
<dd>Evaluates the <b>&lt;code&gt;...</b> as CMake code. <p>For example, the code:</p> </dd>
</dl> 
<pre>set(A TRUE)
set(B TRUE)
set(C TRUE)
set(condition &quot;(A AND B) OR C&quot;)
cmake_language(EVAL CODE &quot;
  if (${condition})
    message(STATUS TRUE)
  else()
    message(STATUS FALSE)
  endif()&quot;
)
</pre>
<p>is equivalent to</p> 
<pre>set(A TRUE)
set(B TRUE)
set(C TRUE)
set(condition &quot;(A AND B) OR C&quot;)
file(WRITE ${CMAKE_CURRENT_BINARY_DIR}/eval.cmake &quot;
  if (${condition})
    message(STATUS TRUE)
  else()
    message(STATUS FALSE)
  endif()&quot;
)
include(${CMAKE_CURRENT_BINARY_DIR}/eval.cmake)
</pre>
<h3>Deferring Calls</h3>
<p>Added in version 3.19.</p>
 <dl> 
<dt><b>cmake_language(DEFER &lt;options&gt;... CALL &lt;command&gt; [&lt;arg&gt;...])</b></dt> 
<dd>Schedules a call to the named <b>&lt;command&gt;</b> with the given arguments (if any) to occur at a later time. By default, deferred calls are executed as if written at the end of the current directory's <b>CMakeLists.txt</b> file, except that they run even after a <b>return()</b> &lt;#command:return&gt; call. Variable references in arguments are evaluated at the time the deferred call is executed. <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>DIRECTORY &lt;dir&gt;</b></b></dt> 
<dd>Schedule the call for the end of the given directory instead of the current directory. The <b>&lt;dir&gt;</b> may reference either a source directory or its corresponding binary directory. Relative paths are treated as relative to the current source directory. <p>The given directory must be known to CMake, being either the top-level directory or one added by <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt;. Furthermore, the given directory must not yet be finished processing. This means it can be the current directory or one of its ancestors.</p> </dd> 
<dt><b><b>ID &lt;id&gt;</b></b></dt> 
<dd>Specify an identification for the deferred call. The <b>&lt;id&gt;</b> may not be empty and may not begin with a capital letter <b>A-Z</b>. The <b>&lt;id&gt;</b> may begin with an underscore (<b>_</b>) only if it was generated automatically by an earlier call that used <b>ID_VAR</b> to get the id.</dd> 
<dt><b><b>ID_VAR &lt;var&gt;</b></b></dt> 
<dd>Specify a variable in which to store the identification for the deferred call. If <b>ID &lt;id&gt;</b> is not given, a new identification will be generated and the generated id will start with an underscore (<b>_</b>).</dd>
</dl>
<p>The currently scheduled list of deferred calls may be retrieved:</p> 
<pre>cmake_language(DEFER [DIRECTORY &lt;dir&gt;] GET_CALL_IDS &lt;var&gt;)
</pre>
<p>This will store in <b>&lt;var&gt;</b> a semicolon-separated list &lt;#cmake-language-lists&gt; of deferred call ids. The ids are for the directory scope in which the calls have been deferred to (i.e. where they will be executed), which can be different to the scope in which they were created. The <b>DIRECTORY</b> option can be used to specify the scope for which to retrieve the call ids. If that option is not given, the call ids for the current directory scope will be returned.</p>
<p>Details of a specific call may be retrieved from its id:</p> 
<pre>cmake_language(DEFER [DIRECTORY &lt;dir&gt;] GET_CALL &lt;id&gt; &lt;var&gt;)
</pre>
<p>This will store in <b>&lt;var&gt;</b> a semicolon-separated list &lt;#cmake-language-lists&gt; in which the first element is the name of the command to be called, and the remaining elements are its unevaluated arguments (any contained <b>;</b> characters are included literally and cannot be distinguished from multiple arguments). If multiple calls are scheduled with the same id, this retrieves the first one. If no call is scheduled with the given id in the specified <b>DIRECTORY</b> scope (or the current directory scope if no <b>DIRECTORY</b> option is given), this stores an empty string in the variable.</p>
<p>Deferred calls may be canceled by their id:</p> 
<pre>cmake_language(DEFER [DIRECTORY &lt;dir&gt;] CANCEL_CALL &lt;id&gt;...)
</pre>
<p>This cancels all deferred calls matching any of the given ids in the specified <b>DIRECTORY</b> scope (or the current directory scope if no <b>DIRECTORY</b> option is given). Unknown ids are silently ignored.</p><h3>Deferred Call Examples</h3>
<p>For example, the code:</p> 
<pre>cmake_language(DEFER CALL message &quot;${deferred_message}&quot;)
cmake_language(DEFER ID_VAR id CALL message &quot;Canceled Message&quot;)
cmake_language(DEFER CANCEL_CALL ${id})
message(&quot;Immediate Message&quot;)
set(deferred_message &quot;Deferred Message&quot;)
</pre>
<p>prints:</p> 
<pre>Immediate Message
Deferred Message
</pre>
<p>The <b>Canceled Message</b> is never printed because its command is canceled. The <b>deferred_message</b> variable reference is not evaluated until the call site, so it can be set after the deferred call is scheduled.</p>
<p>In order to evaluate variable references immediately when scheduling a deferred call, wrap it using <b>cmake_language(EVAL)</b>. However, note that arguments will be re-evaluated in the deferred call, though that can be avoided by using bracket arguments. For example:</p> 
<pre>set(deferred_message &quot;Deferred Message 1&quot;)
set(re_evaluated [[${deferred_message}]])
cmake_language(EVAL CODE &quot;
  cmake_language(DEFER CALL message [[${deferred_message}]])
  cmake_language(DEFER CALL message \&quot;${re_evaluated}\&quot;)
&quot;)
message(&quot;Immediate Message&quot;)
set(deferred_message &quot;Deferred Message 2&quot;)
</pre>
<p>also prints:</p> 
<pre>Immediate Message
Deferred Message 1
Deferred Message 2
</pre>
<h3>Dependency Providers</h3>
<p>Added in version 3.24.</p>

<p><b>Note:</b></p> <p>A high-level introduction to this feature can be found in the Using Dependencies Guide &lt;#dependency-providers-overview&gt;.</p><dl> 
<dt><b>cmake_language(SET_DEPENDENCY_PROVIDER &lt;command&gt; SUPPORTED_METHODS &lt;methods&gt;...)</b></dt> 
<dd>When a call is made to <b>find_package()</b> &lt;#command:find_package&gt; or <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt;, the call may be forwarded to a dependency provider which then has the opportunity to fulfill the request. If the request is for one of the <b>&lt;methods&gt;</b> specified when the provider was set, CMake calls the provider's <b>&lt;command&gt;</b> with a set of method-specific arguments. If the provider does not fulfill the request, or if the provider doesn't support the request's method, or no provider is set, the built-in <b>find_package()</b> &lt;#command:find_package&gt; or <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt; implementation is used to fulfill the request in the usual way. <p>One or more of the following values can be specified for the <b>&lt;methods&gt;</b> when setting the provider:</p> </dd>
</dl> <dl> 
<dt><b><b>FIND_PACKAGE</b></b></dt> 
<dd>The provider command accepts <b>find_package()</b> &lt;#command:find_package&gt; requests.</dd> 
<dt><b><b>FETCHCONTENT_MAKEAVAILABLE_SERIAL</b></b></dt> 
<dd>The provider command accepts <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt; requests. It expects each dependency to be fed to the provider command one at a time, not the whole list in one go.</dd>
</dl>
<p>Only one provider can be set at any point in time. If a provider is already set when <b>cmake_language(SET_DEPENDENCY_PROVIDER)</b> is called, the new provider replaces the previously set one. The specified <b>&lt;command&gt;</b> must already exist when <b>cmake_language(SET_DEPENDENCY_PROVIDER)</b> is called. As a special case, providing an empty string for the <b>&lt;command&gt;</b> and no <b>&lt;methods&gt;</b> will discard any previously set provider.</p>
<p>The dependency provider can only be set while processing one of the files specified by the <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt; variable. Thus, dependency providers can only be set as part of the first call to <b>project()</b> &lt;#command:project&gt;. Calling <b>cmake_language(SET_DEPENDENCY_PROVIDER)</b> outside of that context will result in an error.</p>
<p>Added in version 3.30: The <b>PROPAGATE_TOP_LEVEL_INCLUDES_TO_TRY_COMPILE</b> &lt;#prop_gbl:PROPAGATE_TOP_LEVEL_INCLUDES_TO_TRY_COMPILE&gt; global property can be set if the dependency provider also wants to be enabled in whole-project calls to <b>try_compile()</b> &lt;#command:try_compile&gt;.</p>

<p><b>Note:</b></p> <p>The choice of dependency provider should always be under the user's control. As a convenience, a project may choose to provide a file that users can list in their <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt; variable, but the use of such a file should always be the user's choice.</p><h3>Provider commands</h3>
<p>Providers define a single <b>&lt;command&gt;</b> to accept requests. The name of the command should be specific to that provider, not something overly generic that another provider might also use. This enables users to compose different providers in their own custom provider. The recommended form is <b>xxx_provide_dependency()</b>, where <b>xxx</b> is the provider-specific part (e.g. <b>vcpkg_provide_dependency()</b>, <b>conan_provide_dependency()</b>, <b>ourcompany_provide_dependency()</b>, and so on).</p> 
<pre>xxx_provide_dependency(&lt;method&gt; [&lt;method-specific-args&gt;...])
</pre>
<p>Because some methods expect certain variables to be set in the calling scope, the provider command should typically be implemented as a macro rather than a function. This ensures it does not introduce a new variable scope.</p>
<p>The arguments CMake passes to the dependency provider depend on the type of request. The first argument is always the method, and it will only ever be one of the <b>&lt;methods&gt;</b> that was specified when setting the provider.</p> <dl> 
<dt><b><b>FIND_PACKAGE</b></b></dt> 
<dd>The <b>&lt;method-specific-args&gt;</b> will be everything passed to the <b>find_package()</b> &lt;#command:find_package&gt; call that requested the dependency. The first of these <b>&lt;method-specific-args&gt;</b> will therefore always be the name of the dependency. Dependency names are case-sensitive for this method because <b>find_package()</b> &lt;#command:find_package&gt; treats them case-sensitively too. <p>If the provider command fulfills the request, it must set the same variable that <b>find_package()</b> &lt;#command:find_package&gt; expects to be set. For a dependency named <b>depName</b>, the provider must set <b>depName_FOUND</b> to true if it fulfilled the request. If the provider returns without setting this variable, CMake will assume the request was not fulfilled and will fall back to the built-in implementation.</p> <p>If the provider needs to call the built-in <b>find_package()</b> &lt;#command:find_package&gt; implementation as part of its processing, it can do so by including the <b>BYPASS_PROVIDER</b> keyword as one of the arguments.</p> </dd> 
<dt><b><b>FETCHCONTENT_MAKEAVAILABLE_SERIAL</b></b></dt> 
<dd>The <b>&lt;method-specific-args&gt;</b> will be everything passed to the <b>FetchContent_Declare()</b> &lt;#command:fetchcontent_declare&gt; call that corresponds to the requested dependency, with the following exceptions:</dd>
</dl> <ul> <li>If <b>SOURCE_DIR</b> or <b>BINARY_DIR</b> were not part of the original declared arguments, they will be added with their default values.</li> <li>If <b>FETCHCONTENT_TRY_FIND_PACKAGE_MODE</b> &lt;#variable:FETCHCONTENT_TRY_FIND_PACKAGE_MODE&gt; is set to <b>NEVER</b>, any <b>FIND_PACKAGE_ARGS</b> will be omitted.</li> <li>The <b>OVERRIDE_FIND_PACKAGE</b> keyword is always omitted.</li>
</ul>
<p>The first of the <b>&lt;method-specific-args&gt;</b> will always be the name of the dependency. Dependency names are case-insensitive for this method because <b>FetchContent</b> &lt;#module:FetchContent&gt; also treats them case-insensitively.</p>
<p>If the provider fulfills the request, it should call <b>FetchContent_SetPopulated()</b> &lt;#command:fetchcontent_setpopulated&gt;, passing the name of the dependency as the first argument. The <b>SOURCE_DIR</b> and <b>BINARY_DIR</b> arguments to that command should only be given if the provider makes the dependency's source and build directories available in exactly the same way as the built-in <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt; command.</p>
<p>If the provider returns without calling <b>FetchContent_SetPopulated()</b> &lt;#command:fetchcontent_setpopulated&gt; for the named dependency, CMake will assume the request was not fulfilled and will fall back to the built-in implementation.</p>
<p>Note that empty arguments may be significant for this method (e.g. an empty string following a <b>GIT_SUBMODULES</b> keyword). Therefore, if forwarding these arguments on to another command, extra care must be taken to avoid such arguments being silently dropped.</p>
<p>If <b>FETCHCONTENT_SOURCE_DIR_&lt;uppercaseDepName&gt;</b> is set, then the dependency provider will never see requests for the <b>&lt;depName&gt;</b> dependency for this method. When the user sets such a variable, they are explicitly overriding where to get that dependency from and are taking on the responsibility that their overriding version meets any requirements for that dependency and is compatible with whatever else in the project uses it. Depending on the value of <b>FETCHCONTENT_TRY_FIND_PACKAGE_MODE</b> &lt;#variable:FETCHCONTENT_TRY_FIND_PACKAGE_MODE&gt; and whether the <b>OVERRIDE_FIND_PACKAGE</b> option was given to <b>FetchContent_Declare()</b> &lt;#command:fetchcontent_declare&gt;, having <b>FETCHCONTENT_SOURCE_DIR_&lt;uppercaseDepName&gt;</b> set may also prevent the dependency provider from seeing requests for a <b>find_package(depName)</b> call too.</p><h3>Provider Examples</h3>
<p>This first example only intercepts <b>find_package()</b> &lt;#command:find_package&gt; calls. The provider command runs an external tool which copies the relevant artifacts into a provider-specific directory, if that tool knows about the dependency. It then relies on the built-in implementation to then find those artifacts. <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt; calls would not go through the provider.</p>
<p>mycomp_provider.cmake</p> 
<pre># Always ensure we have the policy settings this provider expects
cmake_minimum_required(VERSION 3.24)
set(MYCOMP_PROVIDER_INSTALL_DIR ${CMAKE_BINARY_DIR}/mycomp_packages
  CACHE PATH &quot;The directory this provider installs packages to&quot;
)
# Tell the built-in implementation to look in our area first, unless
# the find_package() call uses NO_..._PATH options to exclude it
list(APPEND CMAKE_MODULE_PATH ${MYCOMP_PROVIDER_INSTALL_DIR}/cmake)
list(APPEND CMAKE_PREFIX_PATH ${MYCOMP_PROVIDER_INSTALL_DIR})
macro(mycomp_provide_dependency method package_name)
  execute_process(
    COMMAND some_tool ${package_name} --installdir ${MYCOMP_PROVIDER_INSTALL_DIR}
    COMMAND_ERROR_IS_FATAL ANY
  )
endmacro()
cmake_language(
  SET_DEPENDENCY_PROVIDER mycomp_provide_dependency
  SUPPORTED_METHODS FIND_PACKAGE
)
</pre>
<p>The user would then typically use the above file like so:</p> 
<pre>cmake -DCMAKE_PROJECT_TOP_LEVEL_INCLUDES=/path/to/mycomp_provider.cmake ...
</pre>
<p>The next example demonstrates a provider that accepts both methods, but only handles one specific dependency. It enforces providing Google Test using <b>FetchContent</b> &lt;#module:FetchContent&gt;, but leaves all other dependencies to be fulfilled by CMake's built-in implementation. It accepts a few different names, which demonstrates one way of working around projects that hard-code an unusual or undesirable way of adding this particular dependency to the build. The example also demonstrates how to use the <b>list()</b> &lt;#command:list&gt; command to preserve variables that may be overwritten by a call to <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt;.</p>
<p>mycomp_provider.cmake</p> 
<pre>cmake_minimum_required(VERSION 3.24)
# Because we declare this very early, it will take precedence over any
# details the project might declare later for the same thing
include(FetchContent)
FetchContent_Declare(
  googletest
  GIT_REPOSITORY https://github.com/google/googletest.git
  GIT_TAG        e2239ee6043f73722e7aa812a459f54a28552929 # release-1.11.0
)
# Both FIND_PACKAGE and FETCHCONTENT_MAKEAVAILABLE_SERIAL methods provide
# the package or dependency name as the first method-specific argument.
macro(mycomp_provide_dependency method dep_name)
  if(&quot;${dep_name}&quot; MATCHES &quot;^(gtest|googletest)$&quot;)
    # Save our current command arguments in case we are called recursively
    list(APPEND mycomp_provider_args ${method} ${dep_name})
    # This will forward to the built-in FetchContent implementation,
    # which detects a recursive call for the same thing and avoids calling
    # the provider again if dep_name is the same as the current call.
    FetchContent_MakeAvailable(googletest)
    # Restore our command arguments
    list(POP_BACK mycomp_provider_args dep_name method)
    # Tell the caller we fulfilled the request
    if(&quot;${method}&quot; STREQUAL &quot;FIND_PACKAGE&quot;)
      # We need to set this if we got here from a find_package() call
      # since we used a different method to fulfill the request.
      # This example assumes projects only use the gtest targets,
      # not any of the variables the FindGTest module may define.
      set(${dep_name}_FOUND TRUE)
    elseif(NOT &quot;${dep_name}&quot; STREQUAL &quot;googletest&quot;)
      # We used the same method, but were given a different name to the
      # one we populated with. Tell the caller about the name it used.
      FetchContent_SetPopulated(${dep_name}
        SOURCE_DIR &quot;${googletest_SOURCE_DIR}&quot;
        BINARY_DIR &quot;${googletest_BINARY_DIR}&quot;
      )
    endif()
  endif()
endmacro()
cmake_language(
  SET_DEPENDENCY_PROVIDER mycomp_provide_dependency
  SUPPORTED_METHODS
    FIND_PACKAGE
    FETCHCONTENT_MAKEAVAILABLE_SERIAL
)
</pre>
<p>The final example demonstrates how to modify arguments to a <b>find_package()</b> &lt;#command:find_package&gt; call. It forces all such calls to have the <b>QUIET</b> keyword. It uses the <b>BYPASS_PROVIDER</b> keyword to prevent calling the provider command recursively for the same dependency.</p>
<p>mycomp_provider.cmake</p> 
<pre>cmake_minimum_required(VERSION 3.24)
macro(mycomp_provide_dependency method)
  find_package(${ARGN} BYPASS_PROVIDER QUIET)
endmacro()
cmake_language(
  SET_DEPENDENCY_PROVIDER mycomp_provide_dependency
  SUPPORTED_METHODS FIND_PACKAGE
)
</pre>
<h3>Getting current message log level</h3>
<p>Added in version 3.25.</p>
 <dl> 
<dt><b>cmake_language(GET_MESSAGE_LOG_LEVEL &lt;output_variable&gt;)</b></dt> 
<dd>Writes the current <b>message()</b> &lt;#command:message&gt; logging level into the given <b>&lt;output_variable&gt;</b>. <p>See <b>message()</b> &lt;#command:message&gt; for the possible logging levels.</p> <p>The current message logging level can be set either using the <b>--log-level</b> &lt;#cmdoption-cmake-log-level&gt; command line option of the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; program or using the <b>CMAKE_MESSAGE_LOG_LEVEL</b> &lt;#variable:CMAKE_MESSAGE_LOG_LEVEL&gt; variable.</p> <p>If both the command line option and the variable are set, the command line option takes precedence. If neither are set, the default logging level is returned.</p> </dd>
</dl><h3>Terminating Scripts</h3>
<p>Added in version 3.29.</p>
 <dl> 
<dt><b>cmake_language(EXIT &lt;exit-code&gt;)</b></dt> 
<dd>Terminate the current <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt; script and exit with <b>&lt;exit-code&gt;</b>. <p>This command works only in script mode &lt;#script-processing-mode&gt;. If used outside of that context, it will cause a fatal error.</p> <p>The <b>&lt;exit-code&gt;</b> should be non-negative. If <b>&lt;exit-code&gt;</b> is negative, then the behavior is unspecified (e.g., on Windows the error code -1 becomes <b>0xffffffff</b>, and on Linux it becomes 255). Exit codes above 255 may not be supported by the underlying shell or platform, and some shells may interpret values above 125 specially. Therefore, it is advisable to only specify an <b>&lt;exit-code&gt;</b> in the range 0 to 125.</p> </dd>
</dl><h3>Trace Control</h3>
<p>Added in version 4.2.</p>
 <dl> 
<dt><b>cmake_language(TRACE ON [EXPAND])</b></dt> 
 
<dt><b>cmake_language(TRACE OFF)</b></dt> 
<dd>The TRACE subcommand controls runtime tracing of executed CMake commands and macros within the current process. When enabled, trace output is written in the same format as if CMake had been started with the <b>cmake --trace</b> &lt;#cmdoption-cmake-trace&gt; or <b>cmake --trace-expand</b> &lt;#cmdoption-cmake-trace-expand&gt; command line options. <p>Tracing scopes are nestable. Multiple <b>TRACE ON</b> calls may be active at the same time, and each <b>TRACE OFF</b> deactivates one nesting level.</p> <p>If CMake is run with <b>cmake --trace</b> &lt;#cmdoption-cmake-trace&gt; or <b>cmake --trace-expand</b> &lt;#cmdoption-cmake-trace-expand&gt;, those options override and force tracing globally, regardless of <b>cmake_language(TRACE OFF)</b> calls. In such cases, the command may still be invoked but has no effect on the trace state.</p> </dd>
</dl><h3>cmake_minimum_required</h3>
<p>Require a minimum version of cmake.</p> 
<pre>cmake_minimum_required(VERSION &lt;min&gt;[...&lt;policy_max&gt;] [FATAL_ERROR])
</pre>
<p>Added in version 3.12: The optional <b>&lt;policy_max&gt;</b> version behavior; ignored in older CMake.</p>

<p>Sets the minimum required version of cmake for a project. Also updates the policy settings as explained below.</p>
<p><b>&lt;min&gt;</b> and the optional <b>&lt;policy_max&gt;</b> are each CMake versions of the form <b>major.minor[.patch[.tweak]]</b>, and the <b>...</b> is literal.</p>
<p>If the running version of CMake is lower than the <b>&lt;min&gt;</b> required version it will stop processing the project and report an error. The optional <b>&lt;policy_max&gt;</b> version, if specified, must be at least the <b>&lt;min&gt;</b> version and sets the Policy Version. If the running version of CMake is older than 3.12, the extra <b>...</b> dots will be seen as version component separators, resulting in the <b>...&lt;policy_max&gt;</b> part being ignored and preserving the pre-3.12 behavior of basing policies on <b>&lt;min&gt;</b>.</p>
<p>This command will set the value of the <b>CMAKE_MINIMUM_REQUIRED_VERSION</b> &lt;#variable:CMAKE_MINIMUM_REQUIRED_VERSION&gt; variable to <b>&lt;min&gt;</b>.</p>
<p>The <b>FATAL_ERROR</b> option is accepted but ignored by CMake 2.6 and higher. It should be specified so CMake versions 2.4 and lower fail with an error instead of just a warning.</p>
<p><b>Note:</b></p> <p>Call the <b>cmake_minimum_required()</b> command at the beginning of the top-level <b>CMakeLists.txt</b> file even before calling the <b>project()</b> &lt;#command:project&gt; command. It is important to establish version and policy settings before invoking other commands whose behavior they may affect. See also policy <b>CMP0000</b> &lt;#policy:CMP0000&gt;.</p><p>Calling <b>cmake_minimum_required()</b> inside a <b>function()</b> &lt;#command:function&gt; limits some effects to the function scope when invoked. For example, the <b>CMAKE_MINIMUM_REQUIRED_VERSION</b> &lt;#variable:CMAKE_MINIMUM_REQUIRED_VERSION&gt; variable won't be set in the calling scope. Functions do not introduce their own policy scope though, so policy settings of the caller <i>will</i> be affected (see below). Due to this mix of things that do and do not affect the calling scope, calling <b>cmake_minimum_required()</b> inside a function is generally discouraged.</p>
<h3>Policy Version</h3>
<p><b>cmake_minimum_required(VERSION &lt;min&gt;[...&lt;policy_max&gt;])</b> implicitly invokes</p> 
<pre>cmake_policy(VERSION &lt;min&gt;[...&lt;policy_max&gt;])
</pre>
<p>This specifies that the current CMake code is written for the given range of CMake versions, <b>&lt;min&gt;[...&lt;policy_max&gt;]</b>. It sets the &quot;policy version&quot; to:</p> <ul> <li>the range's <b>&lt;policy_max&gt;</b> version, if specified, or to</li> <li>the <b>&lt;min&gt;</b> version, or to</li> <li>the value of the <b>CMAKE_POLICY_VERSION_MINIMUM</b> &lt;#variable:CMAKE_POLICY_VERSION_MINIMUM&gt; variable if it is higher than the other two versions.</li>
</ul><p>The policy version effectively requests behavior preferred as of a given CMake version and tells newer CMake versions to warn about their new policies. All policies known to the running version of CMake and introduced in the policy version or earlier will be set to use <b>NEW</b> behavior. All policies introduced in later versions will be unset (unless the <b>CMAKE_POLICY_DEFAULT_CMP&lt;NNNN&gt;</b> &lt;#variable:CMAKE_POLICY_DEFAULT_CMP&lt;NNNN&gt;&gt; variable sets a default).</p>
<p><b>Note:</b></p> <p><b>...&lt;policy_max&gt;</b> does <i>not</i> signify that later CMake versions are forbidden. It merely specifies the highest CMake version for which the project or module has been actively updated and maintained.</p><p>Changed in version 4.0: Compatibility with versions of CMake older than 3.5 is removed. Calls to <b>cmake_minimum_required(VERSION)</b> or <b>cmake_policy(VERSION)</b> &lt;#version&gt; that do not specify at least 3.5 as their policy version (optionally via <b>...&lt;policy_max&gt;</b>) will produce an error in CMake 4.0 and above.</p>

<p>Changed in version 3.31: Compatibility with versions of CMake older than 3.10 is deprecated. Calls to <b>cmake_minimum_required(VERSION)</b> or <b>cmake_policy(VERSION)</b> &lt;#version&gt; that do not specify at least 3.10 as their policy version (optionally via <b>...&lt;policy_max&gt;</b>) will produce a deprecation warning in CMake 3.31 and above.</p>

<p>Changed in version 3.27: Compatibility with versions of CMake older than 3.5 is deprecated. Calls to <b>cmake_minimum_required(VERSION)</b> or <b>cmake_policy(VERSION)</b> &lt;#version&gt; that do not specify at least 3.5 as their policy version (optionally via <b>...&lt;policy_max&gt;</b>) will produce a deprecation warning in CMake 3.27 and above.</p>

<p>Changed in version 3.19: Compatibility with versions of CMake older than 2.8.12 is deprecated. Calls to <b>cmake_minimum_required(VERSION)</b> or <b>cmake_policy(VERSION)</b> &lt;#version&gt; that do not specify at least 2.8.12 as their policy version (optionally via <b>...&lt;policy_max&gt;</b>) will produce a deprecation warning in CMake 3.19 and above.</p>
 <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>cmake_policy()</b> &lt;#command:cmake_policy&gt;</dd>
</dl><h3>cmake_parse_arguments</h3>
<p>Parse function or macro arguments.</p> 
<pre>cmake_parse_arguments(&lt;prefix&gt; &lt;options&gt; &lt;one_value_keywords&gt;
                      &lt;multi_value_keywords&gt; &lt;args&gt;...)
cmake_parse_arguments(PARSE_ARGV &lt;N&gt; &lt;prefix&gt; &lt;options&gt;
                      &lt;one_value_keywords&gt; &lt;multi_value_keywords&gt;)
</pre>
<p>Added in version 3.5: This command is implemented natively. Previously, it has been defined in the module <b>CMakeParseArguments</b> &lt;#module:CMakeParseArguments&gt;.</p>

<p>This command is for use in macros or functions. It processes the arguments given to that macro or function, and defines a set of variables which hold the values of the respective options.</p>
<p>The first signature reads arguments passed in the <b>&lt;args&gt;...</b>. This may be used in either a <b>macro()</b> &lt;#command:macro&gt; or a <b>function()</b> &lt;#command:function&gt;.</p>
<p>Added in version 3.7: The <b>PARSE_ARGV</b> signature is only for use in a <b>function()</b> &lt;#command:function&gt; body. In this case, the arguments that are parsed come from the <b>ARGV#</b> variables of the calling function. The parsing starts with the <b>&lt;N&gt;</b>-th argument, where <b>&lt;N&gt;</b> is an unsigned integer. This allows for the values to have special characters like <b>;</b> in them.</p>

<p>The <b>&lt;options&gt;</b> argument contains all options for the respective function or macro. These are keywords that have no value following them, like the <b>OPTIONAL</b> keyword of the <b>install()</b> &lt;#command:install&gt; command.</p>
<p>The <b>&lt;one_value_keywords&gt;</b> argument contains all keywords for this function or macro which are followed by one value, like the <b>DESTINATION</b> keyword of the <b>install()</b> &lt;#command:install&gt; command.</p>
<p>The <b>&lt;multi_value_keywords&gt;</b> argument contains all keywords for this function or macro which can be followed by more than one value, like the <b>TARGETS</b> or <b>FILES</b> keywords of the <b>install()</b> &lt;#command:install&gt; command.</p>
<p>Changed in version 3.5: All keywords must be unique. Each keyword can only be specified once in any of the <b>&lt;options&gt;</b>, <b>&lt;one_value_keywords&gt;</b>, or <b>&lt;multi_value_keywords&gt;</b>. A warning will be emitted if uniqueness is violated.</p>

<p>When done, <b>cmake_parse_arguments</b> will consider for each of the keywords listed in <b>&lt;options&gt;</b>, <b>&lt;one_value_keywords&gt;</b>, and <b>&lt;multi_value_keywords&gt;</b>, a variable composed of the given <b>&lt;prefix&gt;</b> followed by <b>&quot;_&quot;</b> and the name of the respective keyword. For <b>&lt;one_value_keywords&gt;</b> and <b>&lt;multi_value_keywords&gt;</b>, these variables will then hold the respective value(s) from the argument list, or be undefined if the associated keyword was not given (policy <b>CMP0174</b> &lt;#policy:CMP0174&gt; can also affect the behavior for <b>&lt;one_value_keywords&gt;</b>). For the <b>&lt;options&gt;</b> keywords, these variables will always be defined, and they will be set to <b>TRUE</b> if the keyword is present, or <b>FALSE</b> if it is not.</p>
<p>All remaining arguments are collected in a variable <b>&lt;prefix&gt;_UNPARSED_ARGUMENTS</b> that will be undefined if all arguments were recognized. This can be checked afterwards to see whether your macro or function was called with unrecognized parameters.</p>
<p>Added in version 3.15: <b>&lt;one_value_keywords&gt;</b> and <b>&lt;multi_value_keywords&gt;</b> that were given no values at all are collected in a variable <b>&lt;prefix&gt;_KEYWORDS_MISSING_VALUES</b> that will be undefined if all keywords received values. This can be checked to see if there were keywords without any values given.</p>

<p>Changed in version 3.31: If a <b>&lt;one_value_keyword&gt;</b> is followed by an empty string as its value, policy <b>CMP0174</b> &lt;#policy:CMP0174&gt; controls whether a corresponding <b>&lt;prefix&gt;_&lt;keyword&gt;</b> variable is defined or not.</p>

<p>Choose a <b>&lt;prefix&gt;</b> carefully to avoid clashing with existing variable names. When used inside a function, it is usually suitable to use the prefix <b>arg</b>. There is a very strong convention that all keywords are fully uppercase, so this prefix results in variables of the form <b>arg_SOME_KEYWORD</b>. This makes the code more readable, and it minimizes the chance of clashing with cache variables, which also have a strong convention of being all uppercase.</p> 
<pre>function(my_install)
    set(options OPTIONAL FAST)
    set(oneValueArgs DESTINATION RENAME)
    set(multiValueArgs TARGETS CONFIGURATIONS)
    cmake_parse_arguments(PARSE_ARGV 0 arg
        &quot;${options}&quot; &quot;${oneValueArgs}&quot; &quot;${multiValueArgs}&quot;
    )
    # The above will set or unset variables with the following names:
    #   arg_OPTIONAL
    #   arg_FAST
    #   arg_DESTINATION
    #   arg_RENAME
    #   arg_TARGETS
    #   arg_CONFIGURATIONS
    #
    # The following will also be set or unset:
    #   arg_UNPARSED_ARGUMENTS
    #   arg_KEYWORDS_MISSING_VALUES
</pre>
<p>When used inside a macro, <b>arg</b> might not be a suitable prefix because the code will affect the calling scope. If another macro also called in the same scope were to use <b>arg</b> in its own call to <b>cmake_parse_arguments()</b>, and if there are any common keywords between the two macros, the later call's variables can overwrite or remove those of the earlier macro's call. Therefore, it is advisable to incorporate something unique from the macro name in the <b>&lt;prefix&gt;</b>, such as <b>arg_lowercase_macro_name</b>.</p> 
<pre>macro(my_install)
    set(options OPTIONAL FAST)
    set(oneValueArgs DESTINATION RENAME)
    set(multiValueArgs TARGETS CONFIGURATIONS)
    cmake_parse_arguments(arg_my_install
        &quot;${options}&quot; &quot;${oneValueArgs}&quot; &quot;${multiValueArgs}&quot;
        ${ARGN}
    )
    # ...
endmacro()
macro(my_special_install)
    # NOTE: Has the same keywords as my_install()
    set(options OPTIONAL FAST)
    set(oneValueArgs DESTINATION RENAME)
    set(multiValueArgs TARGETS CONFIGURATIONS)
    cmake_parse_arguments(arg_my_special_install
        &quot;${options}&quot; &quot;${oneValueArgs}&quot; &quot;${multiValueArgs}&quot;
        ${ARGN}
    )
    # ...
endmacro()
</pre>
<p>Suppose the above macros are called one after the other, like so:</p> 
<pre>my_install(TARGETS foo bar DESTINATION bin OPTIONAL blub CONFIGURATIONS)
my_special_install(TARGETS barry DESTINATION sbin RENAME FAST)
</pre>
<p>After these two calls, the following describes the variables that will be set or unset:</p> 
<pre>arg_my_install_OPTIONAL = TRUE
arg_my_install_FAST = FALSE # was not present in call to my_install
arg_my_install_DESTINATION = &quot;bin&quot;
arg_my_install_RENAME &lt;UNSET&gt; # was not present
arg_my_install_TARGETS = &quot;foo;bar&quot;
arg_my_install_CONFIGURATIONS &lt;UNSET&gt; # was not present
arg_my_install_UNPARSED_ARGUMENTS = &quot;blub&quot; # nothing expected after &quot;OPTIONAL&quot;
arg_my_install_KEYWORDS_MISSING_VALUES = &quot;CONFIGURATIONS&quot; # value was missing
arg_my_special_install_OPTIONAL = FALSE # was not present
arg_my_special_install_FAST = TRUE
arg_my_special_install_DESTINATION = &quot;sbin&quot;
arg_my_special_install_RENAME &lt;UNSET&gt; # value was missing
arg_my_special_install_TARGETS = &quot;barry&quot;
arg_my_special_install_CONFIGURATIONS &lt;UNSET&gt; # was not present
arg_my_special_install_UNPARSED_ARGUMENTS &lt;UNSET&gt;
arg_my_special_install_KEYWORDS_MISSING_VALUES = &quot;RENAME&quot;
</pre>
<p>Keywords terminate lists of values. If a keyword is given directly after a <b>&lt;one_value_keyword&gt;</b>, that preceding <b>&lt;one_value_keyword&gt;</b> receives no value and the keyword is added to the <b>&lt;prefix&gt;_KEYWORDS_MISSING_VALUES</b> variable. In the above example, the call to <b>my_special_install()</b> contains the <b>RENAME</b> keyword immediately followed by the <b>FAST</b> keyword. In this case, <b>FAST</b> terminates processing of the <b>RENAME</b> keyword. <b>arg_my_special_install_FAST</b> is set to <b>TRUE</b>, <b>arg_my_special_install_RENAME</b> is unset, and <b>arg_my_special_install_KEYWORDS_MISSING_VALUES</b> contains the value <b>RENAME</b>.</p> <h3>See Also</h3> <ul> <li><b>function()</b> &lt;#command:function&gt;</li> <li><b>macro()</b> &lt;#command:macro&gt;</li>
</ul><h3>cmake_path</h3>
<p>Added in version 3.20.</p>

<p>This command is for the manipulation of paths. Only syntactic aspects of paths are handled, there is no interaction of any kind with any underlying file system. The path may represent a non-existing path or even one that is not allowed to exist on the current file system or platform. For operations that do interact with the filesystem, see the <b>file()</b> &lt;#command:file&gt; command.</p>
<p><b>Note:</b></p> <p>The <b>cmake_path</b> command handles paths in the format of the build system (i.e. the host platform), not the target system. When cross-compiling, if the path contains elements that are not representable on the host platform (e.g. a drive letter when the host is not Windows), the results will be unpredictable.</p><h3>Synopsis</h3> 
<pre>Conventions
Path Structure And Terminology
Normalization
Decomposition
  cmake_path(GET &lt;path-var&gt; ROOT_NAME &lt;out-var&gt;)
  cmake_path(GET &lt;path-var&gt; ROOT_DIRECTORY &lt;out-var&gt;)
  cmake_path(GET &lt;path-var&gt; ROOT_PATH &lt;out-var&gt;)
  cmake_path(GET &lt;path-var&gt; FILENAME &lt;out-var&gt;)
  cmake_path(GET &lt;path-var&gt; EXTENSION [LAST_ONLY] &lt;out-var&gt;)
  cmake_path(GET &lt;path-var&gt; STEM [LAST_ONLY] &lt;out-var&gt;)
  cmake_path(GET &lt;path-var&gt; RELATIVE_PART &lt;out-var&gt;)
  cmake_path(GET &lt;path-var&gt; PARENT_PATH &lt;out-var&gt;)
Query
  cmake_path(HAS_ROOT_NAME &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(HAS_ROOT_DIRECTORY &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(HAS_ROOT_PATH &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(HAS_FILENAME &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(HAS_EXTENSION &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(HAS_STEM &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(HAS_RELATIVE_PART &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(HAS_PARENT_PATH &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(IS_ABSOLUTE &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(IS_RELATIVE &lt;path-var&gt; &lt;out-var&gt;)
  cmake_path(IS_PREFIX &lt;path-var&gt; &lt;input&gt; [NORMALIZE] &lt;out-var&gt;)
Comparison
  cmake_path(COMPARE &lt;input1&gt; &lt;op&gt; &lt;input2&gt; &lt;out-var&gt;)
Modification
  cmake_path(SET &lt;path-var&gt; [NORMALIZE] &lt;input&gt;)
  cmake_path(APPEND &lt;path-var&gt; [&lt;input&gt;...] [OUTPUT_VARIABLE &lt;out-var&gt;])
  cmake_path(APPEND_STRING &lt;path-var&gt; [&lt;input&gt;...] [OUTPUT_VARIABLE &lt;out-var&gt;])
  cmake_path(REMOVE_FILENAME &lt;path-var&gt; [OUTPUT_VARIABLE &lt;out-var&gt;])
  cmake_path(REPLACE_FILENAME &lt;path-var&gt; &lt;input&gt; [OUTPUT_VARIABLE &lt;out-var&gt;])
  cmake_path(REMOVE_EXTENSION &lt;path-var&gt; [LAST_ONLY] [OUTPUT_VARIABLE &lt;out-var&gt;])
  cmake_path(REPLACE_EXTENSION &lt;path-var&gt; [LAST_ONLY] &lt;input&gt; [OUTPUT_VARIABLE &lt;out-var&gt;])
Generation
  cmake_path(NORMAL_PATH &lt;path-var&gt; [OUTPUT_VARIABLE &lt;out-var&gt;])
  cmake_path(RELATIVE_PATH &lt;path-var&gt; [BASE_DIRECTORY &lt;input&gt;] [OUTPUT_VARIABLE &lt;out-var&gt;])
  cmake_path(ABSOLUTE_PATH &lt;path-var&gt; [BASE_DIRECTORY &lt;input&gt;] [NORMALIZE] [OUTPUT_VARIABLE &lt;out-var&gt;])
Native Conversion
  cmake_path(NATIVE_PATH &lt;path-var&gt; [NORMALIZE] &lt;out-var&gt;)
  cmake_path(CONVERT &lt;input&gt; TO_CMAKE_PATH_LIST &lt;out-var&gt; [NORMALIZE])
  cmake_path(CONVERT &lt;input&gt; TO_NATIVE_PATH_LIST &lt;out-var&gt; [NORMALIZE])
Hashing
  cmake_path(HASH &lt;path-var&gt; &lt;out-var&gt;)
</pre>
<h3>Conventions</h3>
<p>The following conventions are used in this command's documentation:</p> <dl> 
<dt><b><b>&lt;path-var&gt;</b></b></dt> 
<dd>Always the name of a variable. For commands that expect a <b>&lt;path-var&gt;</b> as input, the variable must exist and it is expected to hold a single path.</dd> 
<dt><b><b>&lt;input&gt;</b></b></dt> 
<dd>A string literal which may contain a path, path fragment, or multiple paths with a special separator depending on the command. See the description of each command to see how this is interpreted.</dd> 
<dt><b><b>&lt;input&gt;...</b></b></dt> 
<dd>Zero or more string literal arguments.</dd> 
<dt><b><b>&lt;out-var&gt;</b></b></dt> 
<dd>The name of a variable into which the result of a command will be written.</dd>
</dl><h3>Path Structure And Terminology</h3>
<p>A path has the following structure (all components are optional, with some constraints):</p> 
<pre>root-name root-directory-separator (item-name directory-separator)* filename
</pre>
<dl> 
<dt><b><b>root-name</b></b></dt> 
<dd>Identifies the root on a filesystem with multiple roots (such as <b>&quot;C:&quot;</b> or <b>&quot;//myserver&quot;</b>). It is optional.</dd> 
<dt><b><b>root-directory-separator</b></b></dt> 
<dd>A directory separator that, if present, indicates that this path is absolute. If it is missing and the first element other than the <b>root-name</b> is an <b>item-name</b>, then the path is relative.</dd> 
<dt><b><b>item-name</b></b></dt> 
<dd>A sequence of characters that aren't directory separators. This name may identify a file, a hard link, a symbolic link, or a directory. Two special cases are recognized:</dd>
</dl> <ul> <li>The item name consisting of a single dot character <b>.</b> is a directory name that refers to the current directory.</li> <li>The item name consisting of two dot characters <b>..</b> is a directory name that refers to the parent directory.</li>
</ul>
<p>The <b>(...)*</b> pattern shown above is to indicate that there can be zero or more item names, with multiple items separated by a <b>directory-separator</b>. The <b>()*</b> characters are not part of the path.</p>
<dl> 
<dt><b><b>directory-separator</b></b></dt> 
<dd>The only recognized directory separator is a forward slash character <b>/</b>. If this character is repeated, it is treated as a single directory separator. In other words, <b>/usr///////lib</b> is the same as <b>/usr/lib</b>.</dd>
</dl><dl> 
<dt><b><b>filename</b></b></dt> 
<dd>A path has a <b>filename</b> if it does not end with a <b>directory-separator</b>. The <b>filename</b> is effectively the last <b>item-name</b> of the path, so it can also be a hard link, symbolic link or a directory. <p>A <b>filename</b> can have an <i>extension</i>. By default, the extension is defined as the sub-string beginning at the left-most period (including the period) and until the end of the <b>filename</b>. In commands that accept a <b>LAST_ONLY</b> keyword, <b>LAST_ONLY</b> changes the interpretation to the sub-string beginning at the right-most period.</p> <p>The following exceptions apply to the above interpretation:</p> </dd>
</dl> <ul> <li>If the first character in the <b>filename</b> is a period, that period is ignored (i.e. a <b>filename</b> like <b>&quot;.profile&quot;</b> is treated as having no extension).</li> <li>If the <b>filename</b> is either <b>.</b> or <b>..</b>, it has no extension.</li>
</ul>
<p>The <i>stem</i> is the part of the <b>filename</b> before the extension.</p><p>Some commands refer to a <b>root-path</b>. This is the concatenation of <b>root-name</b> and <b>root-directory-separator</b>, either or both of which can be empty. A <b>relative-part</b> refers to the full path with any <b>root-path</b> removed.</p> <h3>Creating A Path Variable</h3>
<p>While a path can be created with care using an ordinary <b>set()</b> &lt;#command:set&gt; command, it is recommended to use <b>cmake_path(SET)</b> instead, as it automatically converts the path to the required form where required. The <b>cmake_path(APPEND)</b> subcommand may be another suitable alternative where a path needs to be constructed by joining fragments. The following example compares the three methods for constructing the same path:</p> 
<pre>set(path1 &quot;${CMAKE_CURRENT_SOURCE_DIR}/data&quot;)
cmake_path(SET path2 &quot;${CMAKE_CURRENT_SOURCE_DIR}/data&quot;)
cmake_path(APPEND path3 &quot;${CMAKE_CURRENT_SOURCE_DIR}&quot; &quot;data&quot;)
</pre>
<p>Modification and Generation sub-commands can either store the result in-place, or in a separate variable named after an <b>OUTPUT_VARIABLE</b> keyword. All other sub-commands store the result in a mandatory <b>&lt;out-var&gt;</b> variable.</p>
<p><b>Note:</b></p> <p>The <b>cmake_path</b> command can be used directly with variables provided by CMake representing paths (e.g., <b>CMAKE_SOURCE_DIR</b> &lt;#variable:CMAKE_SOURCE_DIR&gt;). However, since the command can modify these variables, and many of them have undefined behavior when modified, they should never be specified as an <b>&lt;out-var&gt;</b>, and only as the <b>&lt;path-var&gt;</b> when a separate <b>&lt;out-var&gt;</b> is specified. See <b><a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)&gt; for the list of CMake variables and identifiers reserved by CMake.</p><h3>Normalization</h3>
<p>Some sub-commands support <i>normalizing</i> a path. The algorithm used to normalize a path is as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If the path is empty, stop (the normalized form of an empty path is also an empty path).</dd> 
<dt>2.</dt> 
<dd>Replace each <b>directory-separator</b>, which may consist of multiple separators, with a single <b>/</b> (<b>/a///b --&gt; /a/b</b>).</dd> 
<dt>3.</dt> 
<dd>Remove each solitary period (<b>.</b>) and any immediately following <b>directory-separator</b> (<b>/a/./b/. --&gt; /a/b</b>).</dd> 
<dt>4.</dt> 
<dd>Remove each <b>item-name</b> (other than <b>..</b>) that is immediately followed by a <b>directory-separator</b> and a <b>..</b>, along with any immediately following <b>directory-separator</b> (<b>/a/b/../c --&gt; a/c</b>).</dd> 
<dt>5.</dt> 
<dd>If there is a <b>root-directory</b>, remove any <b>..</b> and any <b>directory-separators</b> immediately following them. The parent of the root directory is treated as still the root directory (<b>/../a --&gt; /a</b>).</dd> 
<dt>6.</dt> 
<dd>If the last <b>item-name</b> is <b>..</b>, remove any trailing <b>directory-separator</b> (<b>../ --&gt; ..</b>).</dd> 
<dt>7.</dt> 
<dd>If the path is empty by this stage, add a <b>dot</b> (normal form of <b>./</b> is <b>.</b>).</dd>
</dl><h3>Decomposition</h3>
<p>The following forms of the <b>GET</b> subcommand each retrieve a different component or group of components from a path. See Path Structure And Terminology for the meaning of each path component.</p> <dl> 
<dt><b>cmake_path(GET &lt;path-var&gt; ROOT_NAME &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(GET &lt;path-var&gt; ROOT_DIRECTORY &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(GET &lt;path-var&gt; ROOT_PATH &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(GET &lt;path-var&gt; FILENAME &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(GET &lt;path-var&gt; EXTENSION [LAST_ONLY] &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(GET &lt;path-var&gt; STEM [LAST_ONLY] &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(GET &lt;path-var&gt; RELATIVE_PART &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(GET &lt;path-var&gt; PARENT_PATH &lt;out-var&gt;)</b></dt> 
<dd>If a requested component is not present in the path, an empty string will be stored in <b>&lt;out-var&gt;</b>. For example, only Windows systems have the concept of a <b>root-name</b>, so when the host machine is non-Windows, the <b>ROOT_NAME</b> subcommand will always return an empty string. <p>For <b>PARENT_PATH</b>, if the <b>HAS_RELATIVE_PART</b> sub-command returns false, the result is a copy of <b>&lt;path-var&gt;</b>. Note that this implies that a root directory is considered to have a parent, with that parent being itself. Where <b>HAS_RELATIVE_PART</b> returns true, the result will essentially be <b>&lt;path-var&gt;</b> with one less element.</p> </dd>
</dl><h3>Root examples</h3> 
<pre>set(path &quot;c:/a&quot;)
cmake_path(GET path ROOT_NAME rootName)
cmake_path(GET path ROOT_DIRECTORY rootDir)
cmake_path(GET path ROOT_PATH rootPath)
message(&quot;Root name is \&quot;${rootName}\&quot;&quot;)
message(&quot;Root directory is \&quot;${rootDir}\&quot;&quot;)
message(&quot;Root path is \&quot;${rootPath}\&quot;&quot;)
</pre>

<pre>Root name is &quot;c:&quot;
Root directory is &quot;/&quot;
Root path is &quot;c:/&quot;
</pre>
<h3>Filename examples</h3> 
<pre>set(path &quot;/a/b&quot;)
cmake_path(GET path FILENAME filename)
message(&quot;First filename is \&quot;${filename}\&quot;&quot;)
# Trailing slash means filename is empty
set(path &quot;/a/b/&quot;)
cmake_path(GET path FILENAME filename)
message(&quot;Second filename is \&quot;${filename}\&quot;&quot;)
</pre>

<pre>First filename is &quot;b&quot;
Second filename is &quot;&quot;
</pre>
<h3>Extension and stem examples</h3> 
<pre>set(path &quot;name.ext1.ext2&quot;)
cmake_path(GET path EXTENSION fullExt)
cmake_path(GET path STEM fullStem)
message(&quot;Full extension is \&quot;${fullExt}\&quot;&quot;)
message(&quot;Full stem is \&quot;${fullStem}\&quot;&quot;)
# Effect of LAST_ONLY
cmake_path(GET path EXTENSION LAST_ONLY lastExt)
cmake_path(GET path STEM LAST_ONLY lastStem)
message(&quot;Last extension is \&quot;${lastExt}\&quot;&quot;)
message(&quot;Last stem is \&quot;${lastStem}\&quot;&quot;)
# Special cases
set(dotPath &quot;/a/.&quot;)
set(dotDotPath &quot;/a/..&quot;)
set(someMorePath &quot;/a/.some.more&quot;)
cmake_path(GET dotPath EXTENSION dotExt)
cmake_path(GET dotPath STEM dotStem)
cmake_path(GET dotDotPath EXTENSION dotDotExt)
cmake_path(GET dotDotPath STEM dotDotStem)
cmake_path(GET someMorePath EXTENSION someMoreExt)
cmake_path(GET someMorePath STEM someMoreStem)
message(&quot;Dot extension is \&quot;${dotExt}\&quot;&quot;)
message(&quot;Dot stem is \&quot;${dotStem}\&quot;&quot;)
message(&quot;Dot-dot extension is \&quot;${dotDotExt}\&quot;&quot;)
message(&quot;Dot-dot stem is \&quot;${dotDotStem}\&quot;&quot;)
message(&quot;.some.more extension is \&quot;${someMoreExt}\&quot;&quot;)
message(&quot;.some.more stem is \&quot;${someMoreStem}\&quot;&quot;)
</pre>

<pre>Full extension is &quot;.ext1.ext2&quot;
Full stem is &quot;name&quot;
Last extension is &quot;.ext2&quot;
Last stem is &quot;name.ext1&quot;
Dot extension is &quot;&quot;
Dot stem is &quot;.&quot;
Dot-dot extension is &quot;&quot;
Dot-dot stem is &quot;..&quot;
.some.more extension is &quot;.more&quot;
.some.more stem is &quot;.some&quot;
</pre>
<h3>Relative part examples</h3> 
<pre>set(path &quot;c:/a/b&quot;)
cmake_path(GET path RELATIVE_PART result)
message(&quot;Relative part is \&quot;${result}\&quot;&quot;)
set(path &quot;c/d&quot;)
cmake_path(GET path RELATIVE_PART result)
message(&quot;Relative part is \&quot;${result}\&quot;&quot;)
set(path &quot;/&quot;)
cmake_path(GET path RELATIVE_PART result)
message(&quot;Relative part is \&quot;${result}\&quot;&quot;)
</pre>

<pre>Relative part is &quot;a/b&quot;
Relative part is &quot;c/d&quot;
Relative part is &quot;&quot;
</pre>
<h3>Path traversal examples</h3> 
<pre>set(path &quot;c:/a/b&quot;)
cmake_path(GET path PARENT_PATH result)
message(&quot;Parent path is \&quot;${result}\&quot;&quot;)
set(path &quot;c:/&quot;)
cmake_path(GET path PARENT_PATH result)
message(&quot;Parent path is \&quot;${result}\&quot;&quot;)
</pre>

<pre>Parent path is &quot;c:/a&quot;
Parent path is &quot;c:/&quot;
</pre>
<h3>Query</h3>
<p>Each of the <b>GET</b> subcommands has a corresponding <b>HAS_...</b> subcommand which can be used to discover whether a particular path component is present. See Path Structure And Terminology for the meaning of each path component.</p> <dl> 
<dt><b>cmake_path(HAS_ROOT_NAME &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(HAS_ROOT_DIRECTORY &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(HAS_ROOT_PATH &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(HAS_FILENAME &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(HAS_EXTENSION &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(HAS_STEM &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(HAS_RELATIVE_PART &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(HAS_PARENT_PATH &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
<dd>Each of the above follows the predictable pattern of setting <b>&lt;out-var&gt;</b> to true if the path has the associated component, or false otherwise. Note the following special cases:</dd>
</dl> <ul> <li>For <b>HAS_ROOT_PATH</b>, a true result will only be returned if at least one of <b>root-name</b> or <b>root-directory</b> is non-empty.</li> <li>For <b>HAS_PARENT_PATH</b>, the root directory is also considered to have a parent, which will be itself. The result is true except if the path consists of just a filename.</li>
</ul>
<dl> 
<dt><b>cmake_path(IS_ABSOLUTE &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
<dd>Sets <b>&lt;out-var&gt;</b> to true if <b>&lt;path-var&gt;</b> is absolute. An absolute path is a path that unambiguously identifies the location of a file without reference to an additional starting location. On Windows, this means the path must have both a <b>root-name</b> and a <b>root-directory-separator</b> to be considered absolute. On other platforms, just a <b>root-directory-separator</b> is sufficient. Note that this means on Windows, <b>IS_ABSOLUTE</b> can be false while <b>HAS_ROOT_DIRECTORY</b> can be true.</dd>
</dl><dl> 
<dt><b>cmake_path(IS_RELATIVE &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
<dd>This will store the opposite of <b>IS_ABSOLUTE</b> in <b>&lt;out-var&gt;</b>.</dd>
</dl><dl> 
<dt><b>cmake_path(IS_PREFIX &lt;path-var&gt; &lt;input&gt; [NORMALIZE] &lt;out-var&gt;)</b></dt> 
<dd>Checks if <b>&lt;path-var&gt;</b> is the prefix of <b>&lt;input&gt;</b>. <p>When the <b>NORMALIZE</b> option is specified, <b>&lt;path-var&gt;</b> and <b>&lt;input&gt;</b> are normalized before the check.</p> </dd>
</dl> 
<pre>set(path &quot;/a/b/c&quot;)
cmake_path(IS_PREFIX path &quot;/a/b/c/d&quot; result) # result = true
cmake_path(IS_PREFIX path &quot;/a/b&quot; result)     # result = false
cmake_path(IS_PREFIX path &quot;/x/y/z&quot; result)   # result = false
set(path &quot;/a/b&quot;)
cmake_path(IS_PREFIX path &quot;/a/c/../b&quot; NORMALIZE result)   # result = true
</pre>
<h3>Comparison</h3> <dl> 
<dt><b>cmake_path(COMPARE &lt;input1&gt; EQUAL &lt;input2&gt; &lt;out-var&gt;)</b></dt> 
 
<dt><b>cmake_path(COMPARE &lt;input1&gt; NOT_EQUAL &lt;input2&gt; &lt;out-var&gt;)</b></dt> 
<dd>Compares the lexical representations of two paths provided as string literals. No normalization is performed on either path, except multiple consecutive directory separators are effectively collapsed into a single separator. Equality is determined according to the following pseudo-code logic:</dd>
</dl> 
<pre>if(NOT &lt;input1&gt;.root_name() STREQUAL &lt;input2&gt;.root_name())
  return FALSE
if(&lt;input1&gt;.has_root_directory() XOR &lt;input2&gt;.has_root_directory())
  return FALSE
Return FALSE if a relative portion of &lt;input1&gt; is not lexicographically
equal to the relative portion of &lt;input2&gt;. This comparison is performed path
component-wise. If all of the components compare equal, then return TRUE.
</pre>
<p><b>Note:</b></p> <p>Unlike most other <b>cmake_path()</b> subcommands, the <b>COMPARE</b> subcommand takes literal strings as input, not the names of variables.</p><h3>Modification</h3> <dl> 
<dt><b>cmake_path(SET &lt;path-var&gt; [NORMALIZE] &lt;input&gt;)</b></dt> 
<dd>Assigns the <b>&lt;input&gt;</b> path to <b>&lt;path-var&gt;</b>. If <b>&lt;input&gt;</b> is a native path, it is converted into a CMake-style path with forward-slashes (<b>/</b>). On Windows, the long filename marker is taken into account. <p>When the <b>NORMALIZE</b> option is specified, the path is normalized after the conversion.</p> <p>For example:</p> </dd>
</dl> 
<pre>set(native_path &quot;c:\\a\\b/..\\c&quot;)
cmake_path(SET path &quot;${native_path}&quot;)
message(&quot;CMake path is \&quot;${path}\&quot;&quot;)
cmake_path(SET path NORMALIZE &quot;${native_path}&quot;)
message(&quot;Normalized CMake path is \&quot;${path}\&quot;&quot;)
</pre>
<p>Output:</p> 
<pre>CMake path is &quot;c:/a/b/../c&quot;
Normalized CMake path is &quot;c:/a/c&quot;
</pre>
<dl> 
<dt><b>cmake_path(APPEND &lt;path-var&gt; [&lt;input&gt;...] [OUTPUT_VARIABLE &lt;out-var&gt;])</b></dt> 
<dd>Appends all the <b>&lt;input&gt;</b> arguments to the <b>&lt;path-var&gt;</b> using <b>/</b> as the <b>directory-separator</b>. Depending on the <b>&lt;input&gt;</b>, the previous contents of <b>&lt;path-var&gt;</b> may be discarded. For each <b>&lt;input&gt;</b> argument, the following algorithm (pseudo-code) applies:</dd>
</dl> 
<pre># &lt;path&gt; is the contents of &lt;path-var&gt;
if(&lt;input&gt;.is_absolute() OR
  (&lt;input&gt;.has_root_name() AND
    NOT &lt;input&gt;.root_name() STREQUAL &lt;path&gt;.root_name()))
  replace &lt;path&gt; with &lt;input&gt;
  return()
endif()
if(&lt;input&gt;.has_root_directory())
  remove any root-directory and the entire relative path from &lt;path&gt;
elseif(&lt;path&gt;.has_filename() OR
      (NOT &lt;path-var&gt;.has_root_directory() OR &lt;path&gt;.is_absolute()))
  append directory-separator to &lt;path&gt;
endif()
append &lt;input&gt; omitting any root-name to &lt;path&gt;
</pre>
<p>See Creating A Path Variable for details on the output variable.</p><dl> 
<dt><b>cmake_path(APPEND_STRING &lt;path-var&gt; [&lt;input&gt;...] [OUTPUT_VARIABLE &lt;out-var&gt;])</b></dt> 
<dd>Appends all the <b>&lt;input&gt;</b> arguments to the <b>&lt;path-var&gt;</b> without adding any <b>directory-separator</b>. <p>See Creating A Path Variable for details on the output variable.</p> </dd>
</dl><dl> 
<dt><b>cmake_path(REMOVE_FILENAME &lt;path-var&gt; [OUTPUT_VARIABLE &lt;out-var&gt;])</b></dt> 
<dd>Removes the filename component (as returned by <b>GET ... FILENAME</b>) from <b>&lt;path-var&gt;</b>. After removal, any trailing <b>directory-separator</b> is left alone, if present. <p><b>HAS_FILENAME</b> will return false for the result, whether stored in <b>&lt;out-var&gt;</b> or <b>&lt;path-var&gt;</b>.</p> <p>For example:</p> </dd>
</dl> 
<pre>set(path &quot;/a/b&quot;)
cmake_path(REMOVE_FILENAME path)
message(&quot;First path is \&quot;${path}\&quot;&quot;)
# filename is now already empty, the following removes nothing
cmake_path(REMOVE_FILENAME path)
message(&quot;Second path is \&quot;${path}\&quot;&quot;)
</pre>
<p>Output:</p> 
<pre>First path is &quot;/a/&quot;
Second path is &quot;/a/&quot;
</pre>
<p>See Creating A Path Variable for details on the output variable.</p><dl> 
<dt><b>cmake_path(REPLACE_FILENAME &lt;path-var&gt; &lt;input&gt; [OUTPUT_VARIABLE &lt;out-var&gt;])</b></dt> 
<dd>Replaces the filename component from <b>&lt;path-var&gt;</b> with <b>&lt;input&gt;</b>. If <b>&lt;path-var&gt;</b> has no filename component (i.e. <b>HAS_FILENAME</b> returns false), the path is unchanged. The operation is equivalent to the following:</dd>
</dl> 
<pre>cmake_path(HAS_FILENAME path has_filename)
if(has_filename)
  cmake_path(REMOVE_FILENAME path)
  cmake_path(APPEND path &quot;${input}&quot;)
endif()
</pre>
<p>See Creating A Path Variable for details on the output variable.</p><dl> 
<dt><b>cmake_path(REMOVE_EXTENSION &lt;path-var&gt; [LAST_ONLY] [OUTPUT_VARIABLE &lt;out-var&gt;])</b></dt> 
<dd>Removes the extension, if any, from <b>&lt;path-var&gt;</b>. <p>See Creating A Path Variable for details on the output variable.</p> </dd>
</dl><dl> 
<dt><b>cmake_path(REPLACE_EXTENSION &lt;path-var&gt; [LAST_ONLY] &lt;input&gt; [OUTPUT_VARIABLE &lt;out-var&gt;])</b></dt> 
<dd>Replaces the extension with <b>&lt;input&gt;</b>. Its effect is equivalent to the following:</dd>
</dl> 
<pre>cmake_path(REMOVE_EXTENSION path)
if(NOT input MATCHES &quot;^\\.&quot;)
  cmake_path(APPEND_STRING path &quot;.&quot;)
endif()
cmake_path(APPEND_STRING path &quot;${input}&quot;)
</pre>
<p>See Creating A Path Variable for details on the output variable.</p><h3>Generation</h3> <dl> 
<dt><b>cmake_path(NORMAL_PATH &lt;path-var&gt; [OUTPUT_VARIABLE &lt;out-var&gt;])</b></dt> 
<dd>Normalizes <b>&lt;path-var&gt;</b> according the steps described in Normalization. <p>See Creating A Path Variable for details on the output variable.</p> </dd>
</dl><dl> 
<dt><b>cmake_path(RELATIVE_PATH &lt;path-var&gt; [BASE_DIRECTORY &lt;input&gt;] [OUTPUT_VARIABLE &lt;out-var&gt;])</b></dt> 
<dd>Modifies <b>&lt;path-var&gt;</b> to make it relative to the <b>BASE_DIRECTORY</b> argument. If <b>BASE_DIRECTORY</b> is not specified, the default base directory will be <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;. <p>For reference, the algorithm used to compute the relative path is the same as that used by C++ std::filesystem::path::lexically_relative &lt;https://en.cppreference.com/w/cpp/filesystem/path/lexically_normal&gt;.</p> <p>See Creating A Path Variable for details on the output variable.</p> </dd>
</dl><dl> 
<dt><b>cmake_path(ABSOLUTE_PATH &lt;path-var&gt; [BASE_DIRECTORY &lt;input&gt;] [NORMALIZE] [OUTPUT_VARIABLE &lt;out-var&gt;])</b></dt> 
<dd>If <b>&lt;path-var&gt;</b> is a relative path (<b>IS_RELATIVE</b> is true), it is evaluated relative to the given base directory specified by <b>BASE_DIRECTORY</b> option. If <b>BASE_DIRECTORY</b> is not specified, the default base directory will be <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;. <p>When the <b>NORMALIZE</b> option is specified, the path is normalized after the path computation.</p> <p>Because <b>cmake_path()</b> does not access the filesystem, symbolic links are not resolved and any leading tilde is not expanded. To compute a real path with symbolic links resolved and leading tildes expanded, use the <b>file(REAL_PATH)</b> &lt;#real-path&gt; command instead.</p> <p>See Creating A Path Variable for details on the output variable.</p> </dd>
</dl><h3>Native Conversion</h3>
<p>For commands in this section, <i>native</i> refers to the host platform, not the target platform when cross-compiling.</p> <dl> 
<dt><b>cmake_path(NATIVE_PATH &lt;path-var&gt; [NORMALIZE] &lt;out-var&gt;)</b></dt> 
<dd>Converts a CMake-style <b>&lt;path-var&gt;</b> into a native path with platform-specific slashes (<b>\</b> on Windows hosts and <b>/</b> elsewhere). <p>When the <b>NORMALIZE</b> option is specified, the path is normalized before the conversion.</p> <p>See Creating A Path Variable for details on the output variable.</p> </dd>
</dl><dl> 
<dt><b>cmake_path(CONVERT &lt;input&gt; TO_CMAKE_PATH_LIST &lt;out-var&gt; [NORMALIZE])</b></dt> 
<dd>Converts a native <b>&lt;input&gt;</b> path into a CMake-style path with forward slashes (<b>/</b>). <p>On Windows hosts, the long filename marker is taken into account. The input can be a single path or a system search path like <b>$ENV{PATH}</b>. A search path will be converted to a semicolon-separated list &lt;#cmake-language-lists&gt; (on non-Windows platforms, this essentially means <b>:</b> separators are replaced with <b>;</b>).</p> <p>When the <b>NORMALIZE</b> option is specified, the path is normalized before the conversion.</p> <p>See Creating A Path Variable for details on the output variable.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Unlike most other <b>cmake_path()</b> subcommands, the <b>CONVERT</b> subcommand takes a literal string as input, not the name of a variable.</p><dl> 
<dt><b>cmake_path(CONVERT &lt;input&gt; TO_NATIVE_PATH_LIST &lt;out-var&gt; [NORMALIZE])</b></dt> 
<dd>Converts a CMake-style <b>&lt;input&gt;</b> path into a native path with platform-specific slashes (<b>\</b> on Windows hosts and <b>/</b> elsewhere). <p>The input can be a single path or a semicolon-separated list &lt;#cmake-language-lists&gt;. A list will be converted into a native search path (<b>;</b>-separated on Windows, <b>:</b>-separated on other platforms).</p> <p>When the <b>NORMALIZE</b> option is specified, the path is normalized before the conversion.</p> <p>See Creating A Path Variable for details on the output variable.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Unlike most other <b>cmake_path()</b> subcommands, the <b>CONVERT</b> subcommand takes a literal string as input, not the name of a variable.</p><p>For example:</p> 
<pre>set(paths &quot;/a/b/c&quot; &quot;/x/y/z&quot;)
cmake_path(CONVERT &quot;${paths}&quot; TO_NATIVE_PATH_LIST native_paths)
message(&quot;Native path list is \&quot;${native_paths}\&quot;&quot;)
</pre>
<p>Output on Windows:</p> 
<pre>Native path list is &quot;\a\b\c;\x\y\z&quot;
</pre>
<p>Output on all other platforms:</p> 
<pre>Native path list is &quot;/a/b/c:/x/y/z&quot;
</pre>
<h3>Hashing</h3> <dl> 
<dt><b>cmake_path(HASH &lt;path-var&gt; &lt;out-var&gt;)</b></dt> 
<dd>Computes a hash value of <b>&lt;path-var&gt;</b> such that for two paths <b>p1</b> and <b>p2</b> that compare equal (<b>COMPARE ... EQUAL</b>), the hash value of <b>p1</b> is equal to the hash value of <b>p2</b>. The path is always normalized before the hash is computed. <p>See Creating A Path Variable for details on the output variable.</p> </dd>
</dl><h3>cmake_pkg_config</h3>
<p>Added in version 3.31.</p>

<p>Process pkg-config format package files.</p> <h3>Synopsis</h3> 
<pre>cmake_pkg_config(EXTRACT &lt;package&gt; [&lt;version&gt;] [...])
cmake_pkg_config(POPULATE &lt;package&gt; [&lt;version&gt;] [...])
cmake_pkg_config(IMPORT &lt;package&gt; [&lt;version&gt;] [...])
</pre>
<h3>Introduction</h3>
<p>This command generates CMake variables and targets from pkg-config format package files natively, without needing to invoke or even require the presence of a pkg-config implementation. A <b>&lt;package&gt;</b> is either an absolute path to a package file, or a package name to be searched for using the typical pkg-config search patterns. The optional <b>&lt;version&gt;</b> string has the same format and semantics as a pkg-config style version specifier, with the exception that if no comparison operator is specified <b>=</b> is assumed.</p> <h3>PkgConfig Targets</h3>
<p><b>cmake_pkg_config</b> may recursively generate target-like names in the global scope in order to resolve a package <b>IMPORT</b> or <b>POPULATE</b> command. These names take the form of <b>@foreign_pkgcfg::[&lt;prefix&gt;_]&lt;package&gt;</b> and are exposed via the <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; target property of an <b>IMPORT</b>-generated target.</p>
<p>It is not possible to modify or address these pkg-config native targets via normal target-based commands. Limited control over their generation is possible via the <b>POPULATE</b> command, but modification should generally be performed inside the corresponding package file, not downstream in CMake.</p>
<p>Pkg-config targets are reused across commands. Once a given package name has been resolved via <b>POPULATE</b> or <b>IMPORT</b> (but not <b>EXTRACT</b>), all future requests for the corresponding package name by those commands will resolve to the previously generated pkg-config target.</p>
<p><b>EXTRACT</b> always performs the complete package name lookup in order to allow searches for multiple installations of the same package in custom dependency management schemes.</p> <h3>Common Options</h3>
<p>There are multiple signatures for this command, and some of the options are common between them. They are:</p> <dl> 
<dt><b><b>EXACT</b> / <b>QUIET</b> / <b>REQUIRED</b></b></dt> 
<dd>The <b>EXACT</b> option requests that the version string be matched exactly (including empty string, if no version is provided), overriding the typical pkg-config version comparison algorithm. This will ignore any comparison operator attached to the version string. <p>The <b>QUIET</b> option disables informational messages, including those indicating that the package cannot be found if it is not <b>REQUIRED</b>. The <b>REQUIRED</b> option stops processing with an error message if the package cannot be found.</p> </dd> 
<dt><b><b>STRICTNESS &lt;mode&gt;</b></b></dt> 
<dd>Specify how strictly the contents of the package files will be verified during parsing and resolution. An invalid file, under the provided strictness mode, will cause the command to fail. Possible modes are:</dd>
</dl> <ul> <li><b>STRICT</b>: Closely mirrors the behavior of the original FDO pkg-config. Variables and keywords must be unique. Variables must be defined before they are used. The Name, Description, and Version keywords must be present. The overall structure of the file must be valid and parsable.</li> <li><b>PERMISSIVE</b>: Closely mirrors the behavior of the pkgconf implementation. Duplicate variables are overridden. Duplicate keywords are appended. Undefined variables resolve to empty strings. The Name, Description, and Version keywords must be present. The overall structure of the file must be valid and parsable.</li> <li><b>BEST_EFFORT</b>: Same behavior as <b>PERMISSIVE</b> with regards to duplicate or uninitialized variables and keywords, but will not fail under any conditions. Package files which require BEST_EFFORT will fail validation under all other major implementations and should be fixed.</li>
</ul>
<p>The default strictness is <b>PERMISSIVE</b>.</p>
<dl> 
<dt><b><b>ENV_MODE</b></b></dt> 
<dd>Specifies which environment variables will be queried when running a given command. Possible modes are:</dd>
</dl> <ul> <li><b>FDO</b>: Queries only the original set of <b>PKG_CONFIG_*</b> environment variables used by the freedesktop.org <b>pkg-config</b> implementation.</li> <li><b>PKGCONF</b>: Queries the more extensive set of environment variables used by the <b>pkgconf</b> implementation.</li> <li><b>IGNORE</b>: Ignores the presence, absence, and value of environment variables entirely. In all cases an environment variable would be queried its treated as defined, but with a value of empty string for the purpose of the operation. This does not modify the current environment. For boolean environment variables, such as <b>PKG_CONFIG_ALLOW_*</b>, this means they are evaluated as truthy. <p><b>PKG_CONFIG_SYSROOT_PATH</b> is a minor exception. When <b>ENV_MODE IGNORE</b> is used, no root path prepending will occur by default and <b>pc_sysrootdir</b> remains defaulted to <b>/</b>.</p> </li>
</ul>
<p>Target-generating subcommands always ignore flag-filtering environment variables. The default environment mode is <b>PKGCONF</b>.</p>
<dl> 
<dt><b><b>PC_LIBDIR &lt;path&gt;...</b></b></dt> 
<dd>Overrides the default search location for package files; also used to derive the <b>pc_path</b> package variable. <p>When this option is not provided, the default library directory is the first available of the following values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>CMAKE_PKG_CONFIG_PC_LIB_DIRS</b></dd> 
<dt>2.</dt> 
<dd>The <b>PKG_CONFIG_LIBDIR</b> environment variable</dd> 
<dt>3.</dt> 
<dd>The output of <b>pkg-config --variable pc_path pkg-config</b></dd> 
<dt>4.</dt> 
<dd>A platform-dependent default value</dd>
</dl>
<dl> 
<dt><b><b>PC_PATH &lt;path&gt;...</b></b></dt> 
<dd>Overrides the supplemental package file directories which will be prepended to the search path; also used to derive the <b>pc_path</b> package variable. <p>When this option is not provided, the default paths are the first available of the following values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>CMAKE_PKG_CONFIG_PC_PATH</b></dd> 
<dt>2.</dt> 
<dd>The <b>PKG_CONFIG_PATH</b> environment variable</dd> 
<dt>3.</dt> 
<dd>Empty list</dd>
</dl>
<dl> 
<dt><b><b>DISABLE_UNINSTALLED &lt;bool&gt;</b></b></dt> 
<dd>Overrides the search behavior for &quot;uninstalled&quot; package files. These are package files with an &quot;-uninstalled&quot; suffix which describe packages integrated directly from a build tree. <p>Normally such package files have higher priority than &quot;installed&quot; packages. When <b>DISABLE_UNINSTALLED</b> is true, searching for &quot;uninstalled&quot; packages is disabled.</p> <p>When this option is not provided, the default search behavior is determined by the first available of the following values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>CMAKE_PKG_CONFIG_DISABLE_UNINSTALLED</b></dd> 
<dt>2.</dt> 
<dd>If the <b>PKG_CONFIG_DISABLE_UNINSTALLED</b> environment variable is defined the search is disabled, otherwise it is enabled.</dd>
</dl>
<dl> 
<dt><b><b>PC_SYSROOT_DIR &lt;path&gt;</b></b></dt> 
<dd>Overrides the root path which will be prepended to paths specified by <b>-I</b> compile flags and <b>-L</b> library search locations; also used to derive the <b>pc_sysrootdir</b> package variable. <p>When this option is not provided, the default root path is provided by the first available of the following values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>CMAKE_PKG_CONFIG_SYSROOT_DIR</b></dd> 
<dt>2.</dt> 
<dd>The <b>PKG_CONFIG_SYSROOT_DIR</b> environment variable</dd> 
<dt>3.</dt> 
<dd>If no root path is available, nothing will be prepended to include or library directory paths and <b>pc_sysrootdir</b> will be set to <b>/</b></dd>
</dl>
<dl> 
<dt><b><b>TOP_BUILD_DIR &lt;path&gt;</b></b></dt> 
<dd>Overrides the top build directory path used to derive the <b>pc_top_builddir</b> package variable. <p>When this option is not provided, the default top build directory path is the first available of the following values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>CMAKE_PKG_CONFIG_TOP_BUILD_DIR</b></dd> 
<dt>2.</dt> 
<dd>The <b>PKG_CONFIG_TOP_BUILD_DIR</b> environment variable</dd> 
<dt>3.</dt> 
<dd>If no top build directory path is available, the <b>pc_top_builddir</b> package variable is not set</dd>
</dl>
<dl> 
<dt><b><b>PREFIX &lt;name&gt;</b></b></dt> 
<dd>Specifying a prefix creates an independent collection of pkg-config targets separate from previously populated targets. This enables multiple version of a given package to co-exist, for example packages from different sysroots. <p>The default prefix is an empty string.</p> </dd> 
<dt><b><b>BIND_PC_REQUIRES &lt;&lt;name&gt;=&lt;target&gt;&gt;...</b></b></dt> 
<dd>A list of <b>&lt;name&gt;=&lt;target&gt;</b> pairs, the <b>name</b> is a package name as it appears in the <b>Requires</b> list of a pkg-config file and the <b>target</b> is a CMake-native target name (not a pkg-config target). <p>When a given package name appears in the <b>Requires</b> list of a package, it will be fulfilled with the associated CMake target. This behavior applies to all dependencies in the pkg-config graph that have not been previously populated.</p> </dd>
</dl><h3>Signatures</h3> <dl> 
<dt><b>cmake_pkg_config(EXTRACT &lt;package&gt; [&lt;version&gt;] [...])</b></dt> 
<dd>Added in version 3.31.  <p>Extract the contents of the package into variables.</p> </dd>
</dl> 
<pre>cmake_pkg_config(EXTRACT &lt;package&gt; [&lt;version&gt;]
                [REQUIRED] [EXACT] [QUIET]
                [SYSTEM_INCLUDE_DIRS &lt;path&gt;...]
                [SYSTEM_LIBRARY_DIRS &lt;path&gt;...]
                [ALLOW_SYSTEM_INCLUDES &lt;bool&gt;]
                [ALLOW_SYSTEM_LIBS &lt;bool&gt;]
                [STRICTNESS &lt;mode&gt;]
                [ENV_MODE &lt;mode&gt;]
                [PC_LIBDIR &lt;path&gt;...]
                [PC_PATH &lt;path&gt;...]
                [DISABLE_UNINSTALLED &lt;bool&gt;]
                [PC_SYSROOT_DIR &lt;path&gt;]
                [TOP_BUILD_DIR &lt;path&gt;])
</pre>
<p>The following variables will be populated from the contents of package file:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Variable</td> <td style="border-right-style: solid;">Type</td> <td>Definition</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_NAME</b></td> <td style="border-right-style: solid;">String</td> <td>Value of the <b>Name</b> keyword</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_DESCRIPTION</b></td> <td style="border-right-style: solid;">String</td> <td>Value of the <b>Description</b> keyword</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_VERSION</b></td> <td style="border-right-style: solid;">String</td> <td>Value of the <b>Version</b> keyword</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_PROVIDES</b></td> <td style="border-right-style: solid;">List</td> <td>Value of the <b>Provides</b> keyword</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_REQUIRES</b></td> <td style="border-right-style: solid;">List</td> <td>Value of the <b>Requires</b> keyword</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_CONFLICTS</b></td> <td style="border-right-style: solid;">List</td> <td>Value of the <b>Conflicts</b> keyword</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_CFLAGS</b></td> <td style="border-right-style: solid;">String</td> <td>Value of the <b>CFlags</b> / <b>Cflags</b> keyword</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_INCLUDES</b></td> <td style="border-right-style: solid;">List</td> <td>All <b>-I</b> prefixed flags from <b>CMAKE_PKG_CONFIG_CFLAGS</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_COMPILE_OPTIONS</b></td> <td style="border-right-style: solid;">List</td> <td>All flags not prefixed with <b>-I</b> from <b>CMAKE_PKG_CONFIG_CFLAGS</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_LIBS</b></td> <td style="border-right-style: solid;">String</td> <td>Value of the <b>Libs</b> keyword</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_LIBDIRS</b></td> <td style="border-right-style: solid;">List</td> <td>All <b>-L</b> prefixed flags from <b>CMAKE_PKG_CONFIG_LIBS</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_LIBNAMES</b></td> <td style="border-right-style: solid;">List</td> <td>All <b>-l</b> prefixed flags from <b>CMAKE_PKG_CONFIG_LIBS</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_LINK_OPTIONS</b></td> <td style="border-right-style: solid;">List</td> <td>All flags not prefixed with <b>-L</b> or <b>-l</b> from <b>CMAKE_PKG_CONFIG_LIBS</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>CMAKE_PKG_CONFIG_*_PRIVATE</b></td> <td style="border-right-style: solid;">*</td> <td><b>CFLAGS</b> / <b>LIBS</b> / <b>REQUIRES</b> and derived, but in their <b>.private</b> suffix forms</td> </tr>
</table> <dl> 
<dt><b><b>SYSTEM_INCLUDE_DIRS</b></b></dt> 
<dd>Overrides the &quot;system&quot; directories for the purpose of flag mangling include directories in <b>CMAKE_PKG_CONFIG_CFLAGS</b> and derived variables. <p>When this option is not provided, the default directories are provided by the first available of the following values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>CMAKE_PKG_CONFIG_SYS_INCLUDE_DIRS</b></dd> 
<dt>2.</dt> 
<dd>The <b>PKG_CONFIG_SYSTEM_INCLUDE_PATH</b> environment variable</dd> 
<dt>3.</dt> 
<dd>The output of <b>pkgconf --variable pc_system_includedirs pkg-config</b></dd> 
<dt>4.</dt> 
<dd>A platform-dependent default value</dd>
</dl>
<p>Additionally, when the <b>ENV_MODE</b> is <b>PKGCONF</b> the <b>CMAKE_PKG_CONFIG_PKGCONF_INCLUDES</b> variable will be concatenated to the list if available. If it is not available, the following environment variables will be queried and concatenated:</p> <ul> <li><b>CPATH</b></li> <li><b>C_INCLUDE_PATH</b></li> <li><b>CPLUS_INCLUDE_PATH</b></li> <li><b>OBJC_INCLUDE_PATH</b></li> <li><b>INCLUDE</b> (Windows Only)</li>
</ul>
<dl> 
<dt><b><b>SYSTEM_LIBRARY_DIRS</b></b></dt> 
<dd>Overrides the &quot;system&quot; directories for the purpose of flag mangling library directories in <b>CMAKE_PKG_CONFIG_LIBS</b> and derived variables. <p>When this option is not provided, the default directories are provided by the first available of the following values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>CMAKE_PKG_CONFIG_SYS_LIB_DIRS</b></dd> 
<dt>2.</dt> 
<dd>The <b>PKG_CONFIG_SYSTEM_LIBRARY_PATH</b> environment variable</dd> 
<dt>3.</dt> 
<dd>The output of <b>pkgconf --variable pc_system_libdirs pkg-config</b></dd> 
<dt>4.</dt> 
<dd>A platform-dependent default value</dd>
</dl>
<p>Additionally, when the <b>ENV_MODE</b> is <b>PKGCONF</b> the <b>CMAKE_PKG_CONFIG_PKGCONF_LIB_DIRS</b> variable will be concatenated to the list if available. If it is not available, the <b>LIBRARY_PATH</b> environment variable will be queried and concatenated.</p>
<dl> 
<dt><b><b>ALLOW_SYSTEM_INCLUDES</b></b></dt> 
<dd>Preserves &quot;system&quot; directories during flag mangling of include directories in <b>CMAKE_PKG_CONFIG_CFLAGS</b> and derived variables. <p>When this option is not provided, the default value is determined by the first available of the following values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>CMAKE_PKG_CONFIG_ALLOW_SYS_INCLUDES</b></dd> 
<dt>2.</dt> 
<dd>If the <b>PKG_CONFIG_ALLOW_SYSTEM_CFLAGS</b> environment variable is defined the flags are preserved, otherwise they are filtered during flag mangling.</dd>
</dl>
<dl> 
<dt><b><b>ALLOW_SYSTEM_LIBS</b></b></dt> 
<dd>Preserves &quot;system&quot; directories during flag mangling of library directories in <b>CMAKE_PKG_CONFIG_LIBS</b> and derived variables. <p>When this option is not provided, the default value is determined by the first available of the following values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>CMAKE_PKG_CONFIG_ALLOW_SYS_LIBS</b></dd> 
<dt>2.</dt> 
<dd>If the <b>PKG_CONFIG_ALLOW_SYSTEM_LIBS</b> environment variable is defined the flags are preserved, otherwise they are filtered during flag mangling.</dd>
</dl>
<dl> 
<dt><b>cmake_pkg_config(POPULATE &lt;package&gt; [&lt;version&gt;] [...])</b></dt> 
<dd>Added in version 4.1.  <p>Populate a package in the pkg-config target namespace</p> </dd>
</dl> 
<pre>cmake_pkg_config(POPULATE &lt;package&gt; [&lt;version&gt;]
                [REQUIRED] [EXACT] [QUIET]
                [PREFIX &lt;prefix&gt;]
                [BIND_PC_REQUIRES &lt;&lt;name&gt;=&lt;target&gt;&gt;...]
                [STRICTNESS &lt;mode&gt;]
                [ENV_MODE &lt;mode&gt;]
                [PC_LIBDIR &lt;path&gt;...]
                [PC_PATH &lt;path&gt;...]
                [DISABLE_UNINSTALLED &lt;bool&gt;]
                [PC_SYSROOT_DIR &lt;path&gt;]
                [TOP_BUILD_DIR &lt;path&gt;])
</pre>
<p><b>POPULATE</b> enables manual control of resolution of a given package's <b>Requires</b> list without importing onto a native CMake target. Once populated, a package and its dependencies will be used for resolution of all future <b>POPULATE</b> and <b>IMPORT</b> commands.</p>
<p>A <b>PKGCONFIG_&lt;package&gt;_FOUND</b> variable will be set to indicate whether the package was found.</p> <dl> 
<dt><b>cmake_pkg_config(IMPORT &lt;package&gt; [&lt;version&gt;] [...])</b></dt> 
<dd>Added in version 4.1.  <p>Import a pkg-config target as a CMake <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target</p> </dd>
</dl> 
<pre>cmake_pkg_config(IMPORT &lt;package&gt; [&lt;version&gt;]
                [REQUIRED] [EXACT] [QUIET]
                [NAME &lt;name&gt;]
                [PREFIX &lt;prefix&gt;]
                [BIND_PC_REQUIRES &lt;&lt;name&gt;=&lt;target&gt;&gt;...]
                [STRICTNESS &lt;mode&gt;]
                [ENV_MODE &lt;mode&gt;]
                [PC_LIBDIR &lt;path&gt;...]
                [PC_PATH &lt;path&gt;...]
                [DISABLE_UNINSTALLED &lt;bool&gt;]
                [PC_SYSROOT_DIR &lt;path&gt;]
                [TOP_BUILD_DIR &lt;path&gt;])
</pre>
<p>Creates a native CMake <b>IMPORTED</b> target that can be linked to via <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;. This new target is named <b>PkgConfig::&lt;package&gt;</b> by default.</p>
<p>A <b>PKGCONFIG_&lt;package&gt;_FOUND</b> variable will be set to indicate whether the package was found.</p> <dl> 
<dt><b><b>NAME</b></b></dt> 
<dd>Overrides the name of the created CMake target to <b>PkgConfig::&lt;name&gt;</b>. This <i>does not</i> affect the <b>PKGCONFIG_&lt;package&gt;_FOUND</b> variable.</dd>
</dl><h3>cmake_policy</h3>
<p>Manage CMake Policy settings. See the <b><a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)&gt; manual for defined policies.</p>
<p>As CMake evolves it is sometimes necessary to change existing behavior in order to fix bugs or improve implementations of existing features. The CMake Policy mechanism is designed to help keep existing projects building as new versions of CMake introduce changes in behavior. Each new policy (behavioral change) is given an identifier of the form <b>CMP&lt;NNNN&gt;</b> where <b>&lt;NNNN&gt;</b> is an integer index. Documentation associated with each policy describes the <b>OLD</b> and <b>NEW</b> behavior and the reason the policy was introduced. Projects may set each policy to select the desired behavior. When CMake needs to know which behavior to use it checks for a setting specified by the project. If no setting is available the <b>OLD</b> behavior is assumed and a warning is produced requesting that the policy be set.</p> <h3>Setting Policies by CMake Version</h3>
<p>The <b>cmake_policy</b> command is used to set policies to <b>OLD</b> or <b>NEW</b> behavior. While setting policies individually is supported, we encourage projects to set policies based on CMake versions:</p> <dl> 
<dt><b>cmake_policy(VERSION &lt;min&gt;[...&lt;policy_max&gt;])</b></dt> 

</dl><p>Added in version 3.12: The optional <b>&lt;policy_max&gt;</b> version.</p>

<p><b>&lt;min&gt;</b> and the optional <b>&lt;policy_max&gt;</b> are each CMake versions of the form <b>major.minor[.patch[.tweak]]</b>, and the <b>...</b> is literal. The <b>&lt;min&gt;</b> version must be at least <b>2.4</b> and at most the running version of CMake. The <b>&lt;policy_max&gt;</b> version, if specified, must be at least the <b>&lt;min&gt;</b> version but may exceed the running version of CMake. If the running version of CMake is older than 3.12, the extra <b>...</b> dots will be seen as version component separators, resulting in the <b>...&lt;policy_max&gt;</b> part being ignored and preserving the pre-3.12 behavior of basing policies on <b>&lt;min&gt;</b>.</p>
<p>This specifies that the current CMake code is written for the given range of CMake versions, <b>&lt;min&gt;[...&lt;policy_max&gt;]</b>. It sets the &quot;policy version&quot; to:</p> <ul> <li>the range's <b>&lt;policy_max&gt;</b> version, if specified, or to</li> <li>the <b>&lt;min&gt;</b> version, or to</li> <li>the value of the <b>CMAKE_POLICY_VERSION_MINIMUM</b> &lt;#variable:CMAKE_POLICY_VERSION_MINIMUM&gt; variable if it is higher than the other two versions.</li>
</ul><p>The policy version effectively requests behavior preferred as of a given CMake version and tells newer CMake versions to warn about their new policies. All policies known to the running version of CMake and introduced in the policy version or earlier will be set to use <b>NEW</b> behavior. All policies introduced in later versions will be unset (unless the <b>CMAKE_POLICY_DEFAULT_CMP&lt;NNNN&gt;</b> &lt;#variable:CMAKE_POLICY_DEFAULT_CMP&lt;NNNN&gt;&gt; variable sets a default).</p>
<p><b>Note:</b></p> <p><b>...&lt;policy_max&gt;</b> does <i>not</i> signify that later CMake versions are forbidden. It merely specifies the highest CMake version for which the project or module has been actively updated and maintained.</p><p>Note that the <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; command implicitly calls <b>cmake_policy(VERSION)</b> too.</p>
<p>Changed in version 4.0: Compatibility with versions of CMake older than 3.5 is removed. Calls to <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; or <b>cmake_policy(VERSION)</b> that do not specify at least 3.5 as their policy version (optionally via <b>...&lt;policy_max&gt;</b>) will produce an error in CMake 4.0 and above.</p>

<p>Changed in version 3.31: Compatibility with versions of CMake older than 3.10 is deprecated. Calls to <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; or <b>cmake_policy(VERSION)</b> that do not specify at least 3.10 as their policy version (optionally via <b>...&lt;policy_max&gt;</b>) will produce a deprecation warning in CMake 3.31 and above.</p>

<p>Changed in version 3.27: Compatibility with versions of CMake older than 3.5 is deprecated. Calls to <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; or <b>cmake_policy(VERSION)</b> that do not specify at least 3.5 as their policy version (optionally via <b>...&lt;policy_max&gt;</b>) will produce a deprecation warning in CMake 3.27 and above.</p>

<p>Changed in version 3.19: Compatibility with versions of CMake older than 2.8.12 is deprecated. Calls to <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; or <b>cmake_policy(VERSION)</b> that do not specify at least 2.8.12 as their policy version (optionally via <b>...&lt;policy_max&gt;</b>) will produce a deprecation warning in CMake 3.19 and above.</p>
 <h3>Setting Policies Explicitly</h3> <dl> 
<dt><b>cmake_policy(SET CMP&lt;NNNN&gt; NEW|OLD)</b></dt> 

</dl><p>Tell CMake to use the <b>OLD</b> or <b>NEW</b> behavior for a given policy. Projects depending on the old behavior of a given policy may silence a policy warning by setting the policy state to <b>OLD</b>. Alternatively one may fix the project to work with the new behavior and set the policy state to <b>NEW</b>.</p>
<p><b>Note:</b></p> <p>The <b>OLD</b> behavior of a policy is deprecated by definition &lt;#cmake-policies-intro&gt; and may be removed in a future version of CMake.</p><h3>Checking Policy Settings</h3> <dl> 
<dt><b>cmake_policy(GET CMP&lt;NNNN&gt; &lt;variable&gt;)</b></dt> 

</dl><p>Check whether a given policy is set to <b>OLD</b> or <b>NEW</b> behavior. The output <b>&lt;variable&gt;</b> value will be <b>OLD</b> or <b>NEW</b> if the policy is set, and empty otherwise.</p> <h3>CMake Policy Stack</h3>
<p>CMake keeps policy settings on a stack, so changes made by the <b>cmake_policy</b> command affect only the top of the stack. A new entry on the policy stack is managed automatically for each subdirectory to protect its parents and siblings. CMake also manages a new entry for scripts loaded by <b>include()</b> &lt;#command:include&gt; and <b>find_package()</b> &lt;#command:find_package&gt; commands except when invoked with the <b>NO_POLICY_SCOPE</b> option (see also policy <b>CMP0011</b> &lt;#policy:CMP0011&gt;). The <b>cmake_policy</b> command provides an interface to manage custom entries on the policy stack:</p> <dl> 
<dt><b>cmake_policy(PUSH)</b></dt> 
<dd>Create a new entry on the policy stack.</dd>
</dl><dl> 
<dt><b>cmake_policy(POP)</b></dt> 
<dd>Remove the last policy stack entry created with <b>cmake_policy(PUSH)</b>.</dd>
</dl><p>Each <b>PUSH</b> must have a matching <b>POP</b> to erase any changes. This is useful to make temporary changes to policy settings. Calls to the <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt;, <b>cmake_policy(VERSION)</b>, or <b>cmake_policy(SET)</b> commands influence only the current top of the policy stack.</p>
<p>Added in version 3.25: The <b>block(SCOPE_FOR POLICIES)</b> &lt;#command:block&gt; command offers a more flexible and more secure way to manage the policy stack. The pop action is done automatically when leaving the block scope, so there is no need to precede each <b>return()</b> &lt;#command:return&gt; with a call to <b>cmake_policy(POP)</b>.</p> 
<pre># stack management with cmake_policy()
function(my_func)
  cmake_policy(PUSH)
  cmake_policy(SET ...)
  if (&lt;cond1&gt;)
    ...
    cmake_policy(POP)
    return()
  elseif(&lt;cond2&gt;)
    ...
    cmake_policy(POP)
    return()
  endif()
  ...
  cmake_policy(POP)
endfunction()
# stack management with block()/endblock()
function(my_func)
  block(SCOPE_FOR POLICIES)
    cmake_policy(SET ...)
    if (&lt;cond1&gt;)
      ...
      return()
    elseif(&lt;cond2&gt;)
      ...
      return()
    endif()
    ...
  endblock()
endfunction()
</pre>

<p>Commands created by the <b>function()</b> &lt;#command:function&gt; and <b>macro()</b> &lt;#command:macro&gt; commands record policy settings when they are created and use the pre-record policies when they are invoked. If the function or macro implementation sets policies, the changes automatically propagate up through callers until they reach the closest nested policy stack entry.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>cmake_minimum_required()</b> &lt;#command:cmake_minimum_required&gt;</dd>
</dl><h3>configure_file</h3>
<p>Copy a file to another location and modify its contents.</p> 
<pre>configure_file(&lt;input&gt; &lt;output&gt;
               [NO_SOURCE_PERMISSIONS | USE_SOURCE_PERMISSIONS |
                FILE_PERMISSIONS &lt;permissions&gt;...]
               [COPYONLY] [ESCAPE_QUOTES] [@ONLY]
               [NEWLINE_STYLE [UNIX|DOS|WIN32|LF|CRLF]])
</pre>
<p>Copies an <b>&lt;input&gt;</b> file to an <b>&lt;output&gt;</b> file while performing transformations of the input file content.</p>
<p>If the input file is modified the build system will re-run CMake to re-configure the file and generate the build system again. The generated file is modified and its timestamp updated on subsequent cmake runs only if its content is changed.</p> <h3>Options</h3>
<p>The options are:</p> <dl> 
<dt><b><b>&lt;input&gt;</b></b></dt> 
<dd>Path to the input file. A relative path is treated with respect to the value of <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;. The input path must be a file, not a directory.</dd> 
<dt><b><b>&lt;output&gt;</b></b></dt> 
<dd>Path to the output file or directory. A relative path is treated with respect to the value of <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt;. If the path names an existing directory the output file is placed in that directory with the same file name as the input file. If the path contains non-existent directories, they are created.</dd> 
<dt><b><b>NO_SOURCE_PERMISSIONS</b></b></dt> 
<dd>Added in version 3.19.  <p>Do not transfer the permissions of the input file to the output file. The copied file permissions default to the standard 644 value (-rw-r--r--).</p> </dd> 
<dt><b><b>USE_SOURCE_PERMISSIONS</b></b></dt> 
<dd>Added in version 3.20.  <p>Transfer the permissions of the input file to the output file. This is already the default behavior if none of the three permissions-related keywords are given (<b>NO_SOURCE_PERMISSIONS</b>, <b>USE_SOURCE_PERMISSIONS</b> or <b>FILE_PERMISSIONS</b>). The <b>USE_SOURCE_PERMISSIONS</b> keyword mostly serves as a way of making the intended behavior clearer at the call site.</p> </dd> 
<dt><b><b>FILE_PERMISSIONS &lt;permissions&gt;...</b></b></dt> 
<dd>Added in version 3.20.  <p>Ignore the input file's permissions and use the specified <b>&lt;permissions&gt;</b> for the output file instead.</p> </dd> 
<dt><b><b>COPYONLY</b></b></dt> 
<dd>Copy the file without replacing any variable references or other content. This option may not be used with <b>NEWLINE_STYLE</b>.</dd> 
<dt><b><b>ESCAPE_QUOTES</b></b></dt> 
<dd>Escape any substituted quotes with backslashes (C-style).</dd> 
<dt><b><b>@ONLY</b></b></dt> 
<dd>Restrict variable replacement to references of the form <b>@VAR@</b>. This is useful for configuring scripts that use <b>${VAR}</b> syntax.</dd> 
<dt><b><b>NEWLINE_STYLE &lt;style&gt;</b></b></dt> 
<dd>Specify the newline style for the output file. Specify <b>UNIX</b> or <b>LF</b> for <b>\n</b> newlines, or specify <b>DOS</b>, <b>WIN32</b>, or <b>CRLF</b> for <b>\r\n</b> newlines. This option may not be used with <b>COPYONLY</b>.</dd>
</dl><h3>Transformations</h3>
<p>Variables &lt;#cmake-language-variables&gt; referenced in the input file content as <b>@VAR@</b>, <b>${VAR}</b>, <b>$CACHE{VAR}</b>, and environment variables &lt;#cmake-language-environment-variables&gt; referenced as <b>$ENV{VAR}</b>, will each be replaced with the current value of the variable, or the empty string if the variable is not defined. Furthermore, input lines of the form</p> 
<pre>#cmakedefine VAR ...
</pre>
<p>will be replaced with either</p> 
<pre>#define VAR ...
</pre>
<p>or</p> 
<pre>/* #undef VAR */
</pre>
<p>depending on whether <b>VAR</b> is set in CMake to any value not considered a false constant by the <b>if()</b> &lt;#command:if&gt; command. The &quot;...&quot; content on the line after the variable name, if any, is processed as above.</p>
<p>Unlike lines of the form <b>#cmakedefine VAR ...</b>, in lines of the form <b>#cmakedefine01 VAR</b>, <b>VAR</b> itself will expand to <b>VAR 0</b> or <b>VAR 1</b> rather than being assigned the value <b>...</b>. Therefore, input lines of the form</p> 
<pre>#cmakedefine01 VAR
</pre>
<p>will be replaced with either</p> 
<pre>#define VAR 0
</pre>
<p>or</p> 
<pre>#define VAR 1
</pre>
<p>Input lines of the form <b>#cmakedefine01 VAR ...</b> will expand as <b>#cmakedefine01 VAR ... 0</b> or <b>#cmakedefine01 VAR ... 1</b>, which may lead to undefined behavior.</p>
<p>Added in version 3.10: The result lines (with the exception of the <b>#undef</b> comments) can be indented using spaces and/or tabs between the <b>#</b> character and the <b>cmakedefine</b> or <b>cmakedefine01</b> words. This whitespace indentation will be preserved in the output lines:</p> 
<pre>#  cmakedefine VAR
#  cmakedefine01 VAR
</pre>
<p>will be replaced, if <b>VAR</b> is defined, with</p> 
<pre>#  define VAR
#  define VAR 1
</pre>
 <h3>Example</h3>
<p>Consider a source tree containing a <b>foo.h.in</b> file:</p> 
<pre>#cmakedefine FOO_ENABLE
#cmakedefine FOO_STRING &quot;@FOO_STRING@&quot;
</pre>
<p>An adjacent <b>CMakeLists.txt</b> may use <b>configure_file</b> to configure the header:</p> 
<pre>option(FOO_ENABLE &quot;Enable Foo&quot; ON)
if(FOO_ENABLE)
  set(FOO_STRING &quot;foo&quot;)
endif()
configure_file(foo.h.in foo.h @ONLY)
</pre>
<p>This creates a <b>foo.h</b> in the build directory corresponding to this source directory. If the <b>FOO_ENABLE</b> option is on, the configured file will contain:</p> 
<pre>#define FOO_ENABLE
#define FOO_STRING &quot;foo&quot;
</pre>
<p>Otherwise it will contain:</p> 
<pre>/* #undef FOO_ENABLE */
/* #undef FOO_STRING */
</pre>
<p>One may then use the <b>target_include_directories()</b> &lt;#command:target_include_directories&gt; command to specify the output directory as an include directory:</p> 
<pre>target_include_directories(&lt;target&gt; [SYSTEM] {INTERFACE|PUBLIC|PRIVATE} &quot;${CMAKE_CURRENT_BINARY_DIR}&quot;)
</pre>
<p>so that sources may include the header as <b>#include &lt;foo.h&gt;</b>.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>file(GENERATE)</b> &lt;#generate&gt;</dd>
</dl><h3>continue</h3>
<p>Added in version 3.2.</p>

<p>Continue to the top of enclosing foreach or while loop.</p> 
<pre>continue()
</pre>
<p>The <b>continue()</b> command allows a cmake script to abort the rest of the current iteration of a <b>foreach()</b> &lt;#command:foreach&gt; or <b>while()</b> &lt;#command:while&gt; loop, and start at the top of the next iteration.</p>
<p>See also the <b>break()</b> &lt;#command:break&gt; command.</p> <h3>else</h3>
<p>Starts the else portion of an if block.</p> 
<pre>else([&lt;condition&gt;])
</pre>
<p>See the <b>if()</b> &lt;#command:if&gt; command.</p>
<p>The optional <b>&lt;condition&gt;</b> argument is supported for backward compatibility only and is not evaluated.</p> <h3>elseif</h3>
<p>Starts an elseif portion of an if block.</p> 
<pre>elseif(&lt;condition&gt;)
</pre>
<p>See the <b>if()</b> &lt;#command:if&gt; command, especially for the syntax and logic of the <b>&lt;condition&gt;</b>.</p> <h3>endblock</h3>
<p>Added in version 3.25.</p>

<p>Ends a list of commands in a <b>block()</b> &lt;#command:block&gt; and removes the scopes created by the <b>block()</b> &lt;#command:block&gt; command.</p> 
<pre>endblock()
</pre>
<h3>endforeach</h3>
<p>Ends a list of commands in a foreach block.</p> 
<pre>endforeach([&lt;loop_var&gt;])
</pre>
<p>See the <b>foreach()</b> &lt;#command:foreach&gt; command.</p>
<p>The optional <b>&lt;loop_var&gt;</b> argument is supported for backward compatibility only. If used it must be a verbatim repeat of the <b>&lt;loop_var&gt;</b> argument of the opening <b>foreach</b> clause.</p> <h3>endfunction</h3>
<p>Ends a list of commands in a function block.</p> 
<pre>endfunction([&lt;name&gt;])
</pre>
<p>See the <b>function()</b> &lt;#command:function&gt; command.</p>
<p>The optional <b>&lt;name&gt;</b> argument is supported for backward compatibility only. If used it must be a verbatim repeat of the <b>&lt;name&gt;</b> argument of the opening <b>function</b> command.</p> <h3>endif</h3>
<p>Ends a list of commands in an if block.</p> 
<pre>endif([&lt;condition&gt;])
</pre>
<p>See the <b>if()</b> &lt;#command:if&gt; command.</p>
<p>The optional <b>&lt;condition&gt;</b> argument is supported for backward compatibility only. If used it must be a verbatim repeat of the argument of the opening <b>if</b> clause.</p> <h3>endmacro</h3>
<p>Ends a list of commands in a macro block.</p> 
<pre>endmacro([&lt;name&gt;])
</pre>
<p>See the <b>macro()</b> &lt;#command:macro&gt; command.</p>
<p>The optional <b>&lt;name&gt;</b> argument is supported for backward compatibility only. If used it must be a verbatim repeat of the <b>&lt;name&gt;</b> argument of the opening <b>macro</b> command.</p> <h3>endwhile</h3>
<p>Ends a list of commands in a while block.</p> 
<pre>endwhile([&lt;condition&gt;])
</pre>
<p>See the <b>while()</b> &lt;#command:while&gt; command.</p>
<p>The optional <b>&lt;condition&gt;</b> argument is supported for backward compatibility only. If used it must be a verbatim repeat of the argument of the opening <b>while</b> clause.</p> <h3>execute_process</h3>
<p>Execute one or more child processes.</p> 
<pre>execute_process(COMMAND &lt;cmd1&gt; [&lt;arguments&gt;]
                [COMMAND &lt;cmd2&gt; [&lt;arguments&gt;]]...
                [WORKING_DIRECTORY &lt;directory&gt;]
                [TIMEOUT &lt;seconds&gt;]
                [RESULT_VARIABLE &lt;variable&gt;]
                [RESULTS_VARIABLE &lt;variable&gt;]
                [OUTPUT_VARIABLE &lt;variable&gt;]
                [ERROR_VARIABLE &lt;variable&gt;]
                [INPUT_FILE &lt;file&gt;]
                [OUTPUT_FILE &lt;file&gt;]
                [ERROR_FILE &lt;file&gt;]
                [OUTPUT_QUIET]
                [ERROR_QUIET]
                [COMMAND_ECHO &lt;where&gt;]
                [OUTPUT_STRIP_TRAILING_WHITESPACE]
                [ERROR_STRIP_TRAILING_WHITESPACE]
                [ENCODING &lt;name&gt;]
                [ECHO_OUTPUT_VARIABLE]
                [ECHO_ERROR_VARIABLE]
                [COMMAND_ERROR_IS_FATAL &lt;ANY|LAST|NONE&gt;])
</pre>
<p>Runs the given sequence of one or more commands.</p>
<p>Commands are executed concurrently as a pipeline, with the standard output of each process piped to the standard input of the next. A single standard error pipe is used for all processes.</p>
<p><b>execute_process</b> runs commands while CMake is configuring the project, prior to build system generation. Use the <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; and <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; commands to create custom commands that run at build time.</p>
<p>Options:</p> <dl> 
<dt><b><b>COMMAND</b></b></dt> 
<dd>A child process command line. <p>CMake executes the child process using operating system APIs directly:</p> </dd>
</dl> <ul> <li>On POSIX platforms, the command line is passed to the child process in an <b>argv[]</b> style array. No intermediate shell is executed, so shell operators such as <b>&gt;</b> are treated as normal arguments.</li> <li>On Windows platforms, the command line is encoded as a string such that child processes using CommandLineToArgvW &lt;https://learn.microsoft.com/en-us/windows/win32/api/shellapi/nf-shellapi-commandlinetoargvw&gt; will decode the original arguments. <p>If the command runs a <b>.exe</b>, <b>.com</b>, or other executable, no intermediate command interpreter is executed, so shell operators such as <b>&gt;</b> are treated as normal arguments.</p> <p>If the command runs a <b>.bat</b> or <b>.cmd</b> script, it is executed through the <b>cmd</b> command interpreter. The command interpreter does not use CommandLineToArgvW &lt;https://learn.microsoft.com/en-us/windows/win32/api/shellapi/nf-shellapi-commandlinetoargvw&gt;, so some arguments may be received by the script with extra quoting.</p> <p>Changed in version 4.0: <b>.bat</b> and <b>.cmd</b> scripts are now explicitly executed through the command interpreter by prepending <b>cmd /c call</b> to the command line. Previously, they were implicitly executed through <b>cmd /c</b>, without <b>call</b>, by undocumented behavior of CreateProcessW &lt;https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessw&gt;.</p>  </li>
</ul>
<p>Use the <b>INPUT_*</b>, <b>OUTPUT_*</b>, and <b>ERROR_*</b> options to redirect stdin, stdout, and stderr.</p>
<p>For <b>sequential execution</b> of multiple commands use multiple <b>execute_process</b> calls each with a single <b>COMMAND</b> argument.</p>
<dl> 
<dt><b><b>WORKING_DIRECTORY</b></b></dt> 
<dd>The named directory will be set as the current working directory of the child processes. If not given, the child processes' working directory is unspecified.</dd> 
<dt><b><b>TIMEOUT</b></b></dt> 
<dd>After the specified number of seconds (fractions allowed), all unfinished child processes will be terminated, and the <b>RESULT_VARIABLE</b> will be set to a string mentioning the &quot;timeout&quot;.</dd> 
<dt><b><b>RESULT_VARIABLE</b></b></dt> 
<dd>The variable will be set to contain the result of last child process. This will be an integer return code from the last child or a string describing an error condition.</dd> 
<dt><b><b>RESULTS_VARIABLE &lt;variable&gt;</b></b></dt> 
<dd>Added in version 3.10.  <p>The variable will be set to contain the result of all processes as a semicolon-separated list &lt;#cmake-language-lists&gt;, in order of the given <b>COMMAND</b> arguments. Each entry will be an integer return code from the corresponding child or a string describing an error condition.</p> </dd> 
<dt><b><b>INPUT_FILE &lt;file&gt;</b></b></dt> 
<dd><b>&lt;file&gt;</b> is attached to the standard input pipe of the <i>first</i> <b>COMMAND</b> process.</dd> 
<dt><b><b>OUTPUT_FILE &lt;file&gt;</b></b></dt> 
<dd><b>&lt;file&gt;</b> is attached to the standard output pipe of the <i>last</i> <b>COMMAND</b> process.</dd> 
<dt><b><b>ERROR_FILE &lt;file&gt;</b></b></dt> 
<dd><b>&lt;file&gt;</b> is attached to the standard error pipe of <i>all</i> <b>COMMAND</b> processes.</dd>
</dl><p>Added in version 3.3: If the same <b>&lt;file&gt;</b> is named for both <b>OUTPUT_FILE</b> and <b>ERROR_FILE</b> then it will be used for both standard output and standard error pipes.</p>
 <dl> 
<dt><b><b>OUTPUT_QUIET</b>, <b>ERROR_QUIET</b></b></dt> 
<dd>The standard output on <b>OUTPUT_VARIABLE</b> or standard error on <b>ERROR_VARIABLE</b> are not connected (no variable content). The <b>*_FILE</b> and <b>ECHO_*_VARIABLE</b> options are not affected.</dd> 
<dt><b><b>OUTPUT_VARIABLE</b>, <b>ERROR_VARIABLE</b></b></dt> 
<dd>The variable named will be set with the contents of the standard output and standard error pipes, respectively. If the same variable is named for both pipes their output will be merged in the order produced.</dd> 
<dt><b><b>OUTPUT_STRIP_TRAILING_WHITESPACE</b>, <b>ERROR_STRIP_TRAILING_WHITESPACE</b></b></dt> 
<dd>Removes whitespace characters from the end of the values stored in the corresponding <b>OUTPUT_VARIABLE</b> and <b>ERROR_VARIABLE</b> variables.</dd> 
<dt><b><b>ECHO_OUTPUT_VARIABLE</b>, <b>ECHO_ERROR_VARIABLE</b></b></dt> 
<dd>Added in version 3.18.  <p>The standard output or standard error will not be exclusively redirected to the specified variables.</p> <p>The output will be duplicated into the specified variables and also onto standard output or standard error analogous to the <b>tee</b> Unix command.</p> </dd>
</dl><p><b>Note:</b></p> <p>If more than one <b>OUTPUT_*</b> or <b>ERROR_*</b> option is given for the same pipe the precedence is <i>not specified</i>. If no <b>OUTPUT_*</b> or <b>ERROR_*</b> options are given the output will be shared with the corresponding pipes of the CMake process itself.</p><dl> 
<dt><b><b>COMMAND_ECHO &lt;where&gt;</b></b></dt> 
<dd>Added in version 3.15.  <p>The command being run will be echo'ed to <b>&lt;where&gt;</b> with <b>&lt;where&gt;</b> being set to one of <b>STDERR</b>, <b>STDOUT</b> or <b>NONE</b>. See the <b>CMAKE_EXECUTE_PROCESS_COMMAND_ECHO</b> &lt;#variable:CMAKE_EXECUTE_PROCESS_COMMAND_ECHO&gt; variable for a way to control the default behavior when this option is not present.</p> </dd> 
<dt><b><b>ENCODING &lt;name&gt;</b></b></dt> 
<dd>Added in version 3.8.  <p>On Windows, the encoding that is used to decode output from the process. Ignored on other platforms. Valid encoding names are:</p> </dd>
</dl> <dl> 
<dt><b><b>NONE</b></b></dt> 
<dd>Perform no decoding. This assumes that the process output is encoded in the same way as CMake's internal encoding (UTF-8). <p>This was the default in CMake 3.14 and older.</p> </dd> 
<dt><b><b>AUTO</b></b></dt> 
<dd>Use the current active console's codepage or if that isn't available then use ANSI. <p>This was the default in CMake 3.15 through 3.30.</p> </dd> 
<dt><b><b>ANSI</b></b></dt> 
<dd>Use the ANSI codepage.</dd> 
<dt><b><b>OEM</b></b></dt> 
<dd>Use the original equipment manufacturer (OEM) code page.</dd> 
<dt><b><b>UTF-8</b></b></dt> 
<dd>Added in version 3.11.  <p>Use the UTF-8 codepage.</p> <p>This is the default since CMake 3.31. See policy <b>CMP0176</b> &lt;#policy:CMP0176&gt;.</p> </dd> 
<dt><b><b>UTF8</b></b></dt> 
<dd>Use the UTF-8 codepage. Use of this name is discouraged in favor of <b>UTF-8</b> to match the UTF-8 RFC &lt;https://datatracker.ietf.org/doc/html/rfc3629&gt; naming convention.</dd>
</dl>
<dl> 
<dt><b><b>COMMAND_ERROR_IS_FATAL &lt;ANY|LAST|NONE&gt;</b></b></dt> 
<dd>Added in version 3.19.  <p>The option following <b>COMMAND_ERROR_IS_FATAL</b> determines the behavior when an error is encountered:</p> </dd>
</dl> <dl> 
<dt><b><b>ANY</b></b></dt> 
<dd>If any of the commands in the list of commands fail, the <b>execute_process()</b> command halts with an error.</dd> 
<dt><b><b>LAST</b></b></dt> 
<dd>If the last command in the list of commands fails, the <b>execute_process()</b> command halts with an error. Commands earlier in the list will not cause a fatal error.</dd> 
<dt><b><b>NONE</b></b></dt> 
<dd>Added in version 4.0.  <p>Regardless of any of the commands failing, the <b>execute_process()</b> command will not halt with an error.</p> </dd>
</dl>
<p>Added in version 4.0: If not provided, the <b>CMAKE_EXECUTE_PROCESS_COMMAND_ERROR_IS_FATAL</b> &lt;#variable:CMAKE_EXECUTE_PROCESS_COMMAND_ERROR_IS_FATAL&gt; variable is checked. If the variable is not set, the default is <b>NONE</b>. If <b>RESULT_VARIABLE</b> or <b>RESULTS_VARIABLE</b> is supplied, <b>CMAKE_EXECUTE_PROCESS_COMMAND_ERROR_IS_FATAL</b> &lt;#variable:CMAKE_EXECUTE_PROCESS_COMMAND_ERROR_IS_FATAL&gt; is ignored.</p>
<h3>file</h3>
<p>File manipulation command.</p>
<p>This command is dedicated to file and path manipulation requiring access to the filesystem.</p>
<p>For other path manipulation, handling only syntactic aspects, see the <b>cmake_path()</b> &lt;#command:cmake_path&gt; command.</p>
<p><b>Note:</b></p> <p>The sub-commands <b>file(RELATIVE_PATH)</b>, <b>file(TO_CMAKE_PATH)</b>, and <b>file(TO_NATIVE_PATH)</b> have been superseded, respectively, by the sub-commands <b>cmake_path(RELATIVE_PATH)</b> &lt;#relative-path&gt;, <b>cmake_path(CONVERT ... TO_CMAKE_PATH_LIST)</b> &lt;#convert-to-cmake-path-list&gt;, and <b>cmake_path(CONVERT ... TO_NATIVE_PATH_LIST)</b> &lt;#convert-to-native-path-list&gt;.</p><h3>Synopsis</h3> 
<pre>Reading
  file(READ &lt;filename&gt; &lt;out-var&gt; [...])
  file(STRINGS &lt;filename&gt; &lt;out-var&gt; [...])
  file(&lt;HASH&gt; &lt;filename&gt; &lt;out-var&gt;)
  file(TIMESTAMP &lt;filename&gt; &lt;out-var&gt; [...])
Writing
  file({WRITE | APPEND} &lt;filename&gt; &lt;content&gt;...)
  file({TOUCH | TOUCH_NOCREATE} &lt;file&gt;...)
  file(GENERATE OUTPUT &lt;output-file&gt; [...])
  file(CONFIGURE OUTPUT &lt;output-file&gt; CONTENT &lt;content&gt; [...])
Filesystem
  file({GLOB | GLOB_RECURSE} &lt;out-var&gt; [...] &lt;globbing-expr&gt;...)
  file(MAKE_DIRECTORY &lt;directories&gt;... [...])
  file({REMOVE | REMOVE_RECURSE } &lt;files&gt;...)
  file(RENAME &lt;oldname&gt; &lt;newname&gt; [...])
  file(COPY_FILE &lt;oldname&gt; &lt;newname&gt; [...])
  file({COPY | INSTALL} &lt;file&gt;... DESTINATION &lt;dir&gt; [...])
  file(SIZE &lt;filename&gt; &lt;out-var&gt;)
  file(READ_SYMLINK &lt;linkname&gt; &lt;out-var&gt;)
  file(CREATE_LINK &lt;original&gt; &lt;linkname&gt; [...])
  file(CHMOD &lt;files&gt;... &lt;directories&gt;... PERMISSIONS &lt;permissions&gt;... [...])
  file(CHMOD_RECURSE &lt;files&gt;... &lt;directories&gt;... PERMISSIONS &lt;permissions&gt;... [...])
Path Conversion
  file(REAL_PATH &lt;path&gt; &lt;out-var&gt; [BASE_DIRECTORY &lt;dir&gt;] [EXPAND_TILDE])
  file(RELATIVE_PATH &lt;out-var&gt; &lt;directory&gt; &lt;file&gt;)
  file({TO_CMAKE_PATH | TO_NATIVE_PATH} &lt;path&gt; &lt;out-var&gt;)
Transfer
  file(DOWNLOAD &lt;url&gt; [&lt;file&gt;] [...])
  file(UPLOAD &lt;file&gt; &lt;url&gt; [...])
Locking
  file(LOCK &lt;path&gt; [...])
Archiving
  file(ARCHIVE_CREATE OUTPUT &lt;archive&gt; PATHS &lt;paths&gt;... [...])
  file(ARCHIVE_EXTRACT INPUT &lt;archive&gt; [...])
Handling Runtime Binaries
  file(GET_RUNTIME_DEPENDENCIES [...])
</pre>
<h3>Reading</h3> <dl> 
<dt><b>file(READ &lt;filename&gt; &lt;variable&gt; [OFFSET &lt;offset&gt;] [LIMIT &lt;max-in&gt;] [HEX])</b></dt> 
<dd>Read content from a file called <b>&lt;filename&gt;</b> and store it in a <b>&lt;variable&gt;</b>. Optionally start from the given <b>&lt;offset&gt;</b> and read at most <b>&lt;max-in&gt;</b> bytes. The <b>HEX</b> option causes data to be converted to a hexadecimal representation (useful for binary data). If the <b>HEX</b> option is specified, letters in the output (<b>a</b> through <b>f</b>) are in lowercase.</dd>
</dl><dl> 
<dt><b>file(STRINGS &lt;filename&gt; &lt;variable&gt; &lt;options&gt;...)</b></dt> 
<dd>Parse a list of ASCII strings from <b>&lt;filename&gt;</b> and store it in <b>&lt;variable&gt;</b>. Binary data in the file are ignored. Carriage return (<b>\r</b>, CR) characters are ignored. The options are:</dd>
</dl> <dl> 
<dt><b><b>LENGTH_MAXIMUM &lt;max-len&gt;</b></b></dt> 
<dd>Consider only strings of at most a given length.</dd> 
<dt><b><b>LENGTH_MINIMUM &lt;min-len&gt;</b></b></dt> 
<dd>Consider only strings of at least a given length.</dd> 
<dt><b><b>LIMIT_COUNT &lt;max-num&gt;</b></b></dt> 
<dd>Limit the number of distinct strings to be extracted.</dd> 
<dt><b><b>LIMIT_INPUT &lt;max-in&gt;</b></b></dt> 
<dd>Limit the number of input bytes to read from the file.</dd> 
<dt><b><b>LIMIT_OUTPUT &lt;max-out&gt;</b></b></dt> 
<dd>Limit the number of total bytes to store in the <b>&lt;variable&gt;</b>.</dd> 
<dt><b><b>NEWLINE_CONSUME</b></b></dt> 
<dd>Treat newline characters (<b>\n</b>, LF) as part of string content instead of terminating at them.</dd> 
<dt><b><b>NO_HEX_CONVERSION</b></b></dt> 
<dd>Intel Hex and Motorola S-record files are automatically converted to binary while reading unless this option is given.</dd> 
<dt><b><b>REGEX &lt;regex&gt;</b></b></dt> 
<dd>Consider only strings that match the given regular expression, as described under string(REGEX) &lt;#regex-specification&gt;. <p>Changed in version 3.29: Capture groups from the last match in the file are stored in <b>CMAKE_MATCH_&lt;n&gt;</b> &lt;#variable:CMAKE_MATCH_&lt;n&gt;&gt;, similar to <b>string(REGEX MATCHALL)</b> &lt;#regex-matchall&gt;. See policy <b>CMP0159</b> &lt;#policy:CMP0159&gt;.</p>  </dd> 
<dt><b><b>ENCODING &lt;encoding-type&gt;</b></b></dt> 
<dd>Added in version 3.1.  <p>Consider strings of a given encoding. Currently supported encodings are: <b>UTF-8</b>, <b>UTF-16LE</b>, <b>UTF-16BE</b>, <b>UTF-32LE</b>, <b>UTF-32BE</b>. If the <b>ENCODING</b> option is not provided and the file has a Byte Order Mark, the <b>ENCODING</b> option will be defaulted to respect the Byte Order Mark.</p> </dd>
</dl>
<p>Added in version 3.2: Added the <b>UTF-16LE</b>, <b>UTF-16BE</b>, <b>UTF-32LE</b>, <b>UTF-32BE</b> encodings.</p>

<p>For example, the code</p> 
<pre>file(STRINGS myfile.txt myfile)
</pre>
<p>stores a list in the variable <b>myfile</b> in which each item is a line from the input file.</p><dl> 
<dt><b>file(&lt;HASH&gt; &lt;filename&gt; &lt;variable&gt;)</b></dt> 
<dd>Compute a cryptographic hash of the content of <b>&lt;filename&gt;</b> and store it in a <b>&lt;variable&gt;</b>. The supported <b>&lt;HASH&gt;</b> algorithm names are those listed by the <b>string(&lt;HASH&gt;)</b> &lt;#hash&gt; command.</dd>
</dl><dl> 
<dt><b>file(TIMESTAMP &lt;filename&gt; &lt;variable&gt; [&lt;format&gt;] [UTC])</b></dt> 
<dd>Compute a string representation of the modification time of <b>&lt;filename&gt;</b> and store it in <b>&lt;variable&gt;</b>. Should the command be unable to obtain a timestamp variable will be set to the empty string (&quot;&quot;). <p>See the <b>string(TIMESTAMP)</b> &lt;#timestamp&gt; command for documentation of the <b>&lt;format&gt;</b> and <b>UTC</b> options.</p> </dd>
</dl><h3>Writing</h3> <dl> 
<dt><b>file(WRITE &lt;filename&gt; &lt;content&gt;...)</b></dt> 
 
<dt><b>file(APPEND &lt;filename&gt; &lt;content&gt;...)</b></dt> 
<dd>Write <b>&lt;content&gt;</b> into a file called <b>&lt;filename&gt;</b>. If the file does not exist, it will be created. If the file already exists, <b>WRITE</b> mode will overwrite it and <b>APPEND</b> mode will append to the end. Any directories in the path specified by <b>&lt;filename&gt;</b> that do not exist will be created. <p>If the file is a build input, use the <b>configure_file()</b> &lt;#command:configure_file&gt; command to update the file only when its content changes.</p> </dd>
</dl><dl> 
<dt><b>file(TOUCH &lt;files&gt;...)</b></dt> 
 
<dt><b>file(TOUCH_NOCREATE &lt;files&gt;...)</b></dt> 
<dd>Added in version 3.12.  <p>Create a file with no content if it does not yet exist. If the file already exists, its access and/or modification will be updated to the time when the function call is executed.</p> <p>Use <b>TOUCH_NOCREATE</b> to touch a file if it exists but not create it. If a file does not exist it will be silently ignored.</p> <p>With <b>TOUCH</b> and <b>TOUCH_NOCREATE</b>, the contents of an existing file will not be modified.</p> <p>Changed in version 3.30: <b>&lt;files&gt;</b> can be an empty list. CMake 3.29 and earlier required at least one file to be given.</p>  </dd>
</dl><dl> 
<dt><b>file(GENERATE [...])</b></dt> 
<dd>Generate an output file for each build configuration supported by the current <b>CMake Generator</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt;. Evaluate <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; from the input content to produce the output content.</dd>
</dl> 
<pre>file(GENERATE OUTPUT &lt;output-file&gt;
     &lt;INPUT &lt;input-file&gt;|CONTENT &lt;content&gt;&gt;
     [CONDITION &lt;expression&gt;] [TARGET &lt;target&gt;]
     [NO_SOURCE_PERMISSIONS | USE_SOURCE_PERMISSIONS |
      FILE_PERMISSIONS &lt;permissions&gt;...]
     [NEWLINE_STYLE [UNIX|DOS|WIN32|LF|CRLF]])
</pre>
<p>The options are:</p> <dl> 
<dt><b><b>CONDITION &lt;condition&gt;</b></b></dt> 
<dd>Generate the output file for a particular configuration only if the condition is true. The condition must be either <b>0</b> or <b>1</b> after evaluating generator expressions.</dd> 
<dt><b><b>CONTENT &lt;content&gt;</b></b></dt> 
<dd>Use the content given explicitly as input.</dd> 
<dt><b><b>INPUT &lt;input-file&gt;</b></b></dt> 
<dd>Use the content from a given file as input. <p>Changed in version 3.10: A relative path is treated with respect to the value of <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;. See policy <b>CMP0070</b> &lt;#policy:CMP0070&gt;.</p>  </dd> 
<dt><b><b>OUTPUT &lt;output-file&gt;</b></b></dt> 
<dd>Specify the output file name to generate. Use generator expressions such as <b>$&lt;CONFIG&gt;</b> &lt;#genex:CONFIG&gt; to specify a configuration-specific output file name. Multiple configurations may generate the same output file only if the generated content is identical. Otherwise, the <b>&lt;output-file&gt;</b> must evaluate to an unique name for each configuration. <p>Changed in version 3.10: A relative path (after evaluating generator expressions) is treated with respect to the value of <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt;. See policy <b>CMP0070</b> &lt;#policy:CMP0070&gt;.</p>  </dd> 
<dt><b><b>TARGET &lt;target&gt;</b></b></dt> 
<dd>Added in version 3.19.  <p>Specify which target to use when evaluating generator expressions that require a target for evaluation (e.g. <b>$&lt;COMPILE_FEATURES:...&gt;</b> &lt;#genex:COMPILE_FEATURES&gt;, <b>$&lt;TARGET_PROPERTY:prop&gt;</b> &lt;#genex:TARGET_PROPERTY&gt;).</p> </dd> 
<dt><b><b>NO_SOURCE_PERMISSIONS</b></b></dt> 
<dd>Added in version 3.20.  <p>The generated file permissions default to the standard 644 value (-rw-r--r--).</p> </dd> 
<dt><b><b>USE_SOURCE_PERMISSIONS</b></b></dt> 
<dd>Added in version 3.20.  <p>Transfer the file permissions of the <b>INPUT</b> file to the generated file. This is already the default behavior if none of the three permissions-related keywords are given (<b>NO_SOURCE_PERMISSIONS</b>, <b>USE_SOURCE_PERMISSIONS</b> or <b>FILE_PERMISSIONS</b>). The <b>USE_SOURCE_PERMISSIONS</b> keyword mostly serves as a way of making the intended behavior clearer at the call site. It is an error to specify this option without <b>INPUT</b>.</p> </dd> 
<dt><b><b>FILE_PERMISSIONS &lt;permissions&gt;...</b></b></dt> 
<dd>Added in version 3.20.  <p>Use the specified permissions for the generated file.</p> </dd> 
<dt><b><b>NEWLINE_STYLE &lt;style&gt;</b></b></dt> 
<dd>Added in version 3.20.  <p>Specify the newline style for the generated file. Specify <b>UNIX</b> or <b>LF</b> for <b>\n</b> newlines, or specify <b>DOS</b>, <b>WIN32</b>, or <b>CRLF</b> for <b>\r\n</b> newlines.</p> </dd>
</dl>
<p>Exactly one <b>CONTENT</b> or <b>INPUT</b> option must be given. A specific <b>OUTPUT</b> file may be named by at most one invocation of <b>file(GENERATE)</b>. Generated files are modified and their timestamp updated on subsequent cmake runs only if their content is changed.</p>
<p>Note also that <b>file(GENERATE)</b> does not create the output file until the generation phase. The output file will not yet have been written when the <b>file(GENERATE)</b> command returns, it is written only after processing all of a project's <b>CMakeLists.txt</b> files.</p><dl> 
<dt><b>file(CONFIGURE OUTPUT &lt;output-file&gt; CONTENT &lt;content&gt; [ESCAPE_QUOTES] [@ONLY] [NEWLINE_STYLE [UNIX|DOS|WIN32|LF|CRLF]])</b></dt> 
<dd>Added in version 3.18.  <p>Generate an output file using the input given by <b>CONTENT</b> and substitute variable values referenced as <b>@VAR@</b> or <b>${VAR}</b> contained therein. The substitution rules behave the same as the <b>configure_file()</b> &lt;#command:configure_file&gt; command. In order to match <b>configure_file()</b> &lt;#command:configure_file&gt;'s behavior, generator expressions are not supported for both <b>OUTPUT</b> and <b>CONTENT</b>, and the output file is only modified and its timestamp updated if the content is changed or the file previously didn't exist.</p> <p>The arguments are:</p> </dd>
</dl> <dl> 
<dt><b><b>OUTPUT &lt;output-file&gt;</b></b></dt> 
<dd>Specify the output file name to generate. A relative path is treated with respect to the value of <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt;. <b>&lt;output-file&gt;</b> does not support generator expressions.</dd> 
<dt><b><b>CONTENT &lt;content&gt;</b></b></dt> 
<dd>Use the content given explicitly as input. <b>&lt;content&gt;</b> does not support generator expressions.</dd> 
<dt><b><b>ESCAPE_QUOTES</b></b></dt> 
<dd>Escape any substituted quotes with backslashes (C-style).</dd> 
<dt><b><b>@ONLY</b></b></dt> 
<dd>Restrict variable replacement to references of the form <b>@VAR@</b>. This is useful for configuring scripts that use <b>${VAR}</b> syntax.</dd> 
<dt><b><b>NEWLINE_STYLE &lt;style&gt;</b></b></dt> 
<dd>Specify the newline style for the output file. Specify <b>UNIX</b> or <b>LF</b> for <b>\n</b> newlines, or specify <b>DOS</b>, <b>WIN32</b>, or <b>CRLF</b> for <b>\r\n</b> newlines.</dd>
</dl>
<h3>Filesystem</h3> <dl> 
<dt><b>file(GLOB &lt;variable&gt; [LIST_DIRECTORIES true|false] [RELATIVE &lt;path&gt;] [CONFIGURE_DEPENDS] &lt;globbing-expressions&gt;...)</b></dt> 
 
<dt><b>file(GLOB_RECURSE &lt;variable&gt; [FOLLOW_SYMLINKS] [LIST_DIRECTORIES true|false] [RELATIVE &lt;path&gt;] [CONFIGURE_DEPENDS] &lt;globbing-expressions&gt;...)</b></dt> 
<dd>Generate a list of files that match the <b>&lt;globbing-expressions&gt;</b> and store it into the <b>&lt;variable&gt;</b>. Globbing expressions are similar to regular expressions, but much simpler. If <b>RELATIVE</b> flag is specified, the results will be returned as relative paths to the given path. <p>Changed in version 3.6: The results will be ordered lexicographically.</p>  <p>On Windows and macOS, globbing is case-insensitive even if the underlying filesystem is case-sensitive (both filenames and globbing expressions are converted to lowercase before matching). On other platforms, globbing is case-sensitive.</p> <p>Added in version 3.3: By default <b>GLOB</b> lists directories. Directories are omitted in the result if <b>LIST_DIRECTORIES</b> is set to false.</p>  <p>Added in version 3.12: If the <b>CONFIGURE_DEPENDS</b> flag is specified, CMake will add logic to the main build system check target to rerun the flagged <b>GLOB</b> commands at build time. If any of the outputs change, CMake will regenerate the build system.</p>  <p><b>Note:</b></p> </dd>
</dl> <p>We do not recommend using GLOB to collect a list of source files from your source tree. If no CMakeLists.txt file changes when a source is added or removed then the generated build system cannot know when to ask CMake to regenerate. The <b>CONFIGURE_DEPENDS</b> flag may not work reliably on all generators, or if a new generator is added in the future that cannot support it, projects using it will be stuck. Even if <b>CONFIGURE_DEPENDS</b> works reliably, there is still a cost to perform the check on every rebuild.</p><p>Examples of globbing expressions include:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>*.cxx</b></td> <td>match all files with extension <b>cxx</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>*.vt?</b></td> <td>match all files with extension <b>vta</b>, ..., <b>vtz</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>f[3-5].txt</b></td> <td>match files <b>f3.txt</b>, <b>f4.txt</b>, <b>f5.txt</b></td> </tr>
</table>
<p>The <b>GLOB_RECURSE</b> mode will traverse all the subdirectories of the matched directory and match the files. Subdirectories that are symlinks are only traversed if <b>FOLLOW_SYMLINKS</b> is given or policy <b>CMP0009</b> &lt;#policy:CMP0009&gt; is not set to <b>NEW</b>.</p>
<p>Added in version 3.3: By default <b>GLOB_RECURSE</b> omits directories from result list. Setting <b>LIST_DIRECTORIES</b> to true adds directories to result list. If <b>FOLLOW_SYMLINKS</b> is given or policy <b>CMP0009</b> &lt;#policy:CMP0009&gt; is not set to <b>NEW</b> then <b>LIST_DIRECTORIES</b> treats symlinks as directories.</p>

<p>Examples of recursive globbing include:</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>/dir/*.py</b></td> <td>match all python files in <b>/dir</b> and subdirectories</td> </tr>
</table><dl> 
<dt><b>file(MAKE_DIRECTORY &lt;directories&gt;... [RESULT &lt;result&gt;])</b></dt> 
<dd>Create the given directories and their parents as needed. Relative input paths are evaluated with respect to the current source directory. <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>RESULT &lt;result&gt;</b></b></dt> 
<dd>Added in version 3.31.  <p>Set <b>&lt;result&gt;</b> variable to <b>0</b> on success or an error message otherwise. If <b>RESULT</b> is not specified and the operation fails, an error is emitted.</p> </dd>
</dl>
<p>Changed in version 3.30: <b>&lt;directories&gt;</b> can be an empty list. CMake 3.29 and earlier required at least one directory to be given.</p>
<dl> 
<dt><b>file(REMOVE &lt;files&gt;...)</b></dt> 
 
<dt><b>file(REMOVE_RECURSE &lt;files&gt;...)</b></dt> 
<dd>Remove the given files. The <b>REMOVE_RECURSE</b> mode will remove the given files and directories, including non-empty directories. No error is emitted if a given file does not exist. Relative input paths are evaluated with respect to the current source directory. <p>Changed in version 3.15: Empty input paths are ignored with a warning. Previous versions of CMake interpreted empty strings as a relative path with respect to the current directory and removed its contents.</p>  </dd>
</dl><dl> 
<dt><b>file(RENAME &lt;oldname&gt; &lt;newname&gt; [RESULT &lt;result&gt;] [NO_REPLACE])</b></dt> 
<dd>Move a file or directory within a filesystem from <b>&lt;oldname&gt;</b> to <b>&lt;newname&gt;</b>, replacing the destination atomically. <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>RESULT &lt;result&gt;</b></b></dt> 
<dd>Added in version 3.21.  <p>Set <b>&lt;result&gt;</b> variable to <b>0</b> on success or an error message otherwise. If <b>RESULT</b> is not specified and the operation fails, an error is emitted.</p> </dd> 
<dt><b><b>NO_REPLACE</b></b></dt> 
<dd>Added in version 3.21.  <p>If the <b>&lt;newname&gt;</b> path already exists, do not replace it. If <b>RESULT &lt;result&gt;</b> is used, the result variable will be set to <b>NO_REPLACE</b>. Otherwise, an error is emitted.</p> </dd>
</dl>
<dl> 
<dt><b>file(COPY_FILE &lt;oldname&gt; &lt;newname&gt; [RESULT &lt;result&gt;] [ONLY_IF_DIFFERENT] [INPUT_MAY_BE_RECENT])</b></dt> 
<dd>Added in version 3.21.  <p>Copy a file from <b>&lt;oldname&gt;</b> to <b>&lt;newname&gt;</b>. Directories are not supported. Symlinks are ignored and <b>&lt;oldfile&gt;</b>'s content is read and written to <b>&lt;newname&gt;</b> as a new file.</p> <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>RESULT &lt;result&gt;</b></b></dt> 
<dd>Set <b>&lt;result&gt;</b> variable to <b>0</b> on success or an error message otherwise. If <b>RESULT</b> is not specified and the operation fails, an error is emitted.</dd> 
<dt><b><b>ONLY_IF_DIFFERENT</b></b></dt> 
<dd>If the <b>&lt;newname&gt;</b> path already exists, do not replace it if the file's contents are already the same as <b>&lt;oldname&gt;</b> (this avoids updating <b>&lt;newname&gt;</b>'s timestamp).</dd> 
<dt><b><b>INPUT_MAY_BE_RECENT</b></b></dt> 
<dd>Added in version 3.26.  <p>Tell CMake that the input file may have been recently created. This is meaningful only on Windows, where files may be inaccessible for a short time after they are created. With this option, if permission is denied, CMake will retry reading the input a few times.</p> </dd>
</dl>
<p>This sub-command has some similarities to <b>configure_file()</b> &lt;#command:configure_file&gt; with the <b>COPYONLY</b> option. An important difference is that <b>configure_file()</b> &lt;#command:configure_file&gt; creates a dependency on the source file, so CMake will be re-run if it changes. The <b>file(COPY_FILE)</b> sub-command does not create such a dependency.</p>
<p>See also the <b>file(COPY)</b> sub-command just below which provides further file-copying capabilities.</p><dl> 
<dt><b>file(COPY [...])</b></dt> 
 
<dt><b>file(INSTALL [...])</b></dt> 
<dd>The <b>COPY</b> signature copies files, directories, and symlinks to a destination folder. Relative input paths are evaluated with respect to the current source directory, and a relative destination is evaluated with respect to the current build directory. Copying preserves input file timestamps, and optimizes out a file if it exists at the destination with the same timestamp. Copying preserves input permissions unless explicit permissions or <b>NO_SOURCE_PERMISSIONS</b> are given (default is <b>USE_SOURCE_PERMISSIONS</b>).</dd>
</dl> 
<pre>file(&lt;COPY|INSTALL&gt; &lt;files&gt;... DESTINATION &lt;dir&gt;
     [NO_SOURCE_PERMISSIONS | USE_SOURCE_PERMISSIONS]
     [FILE_PERMISSIONS &lt;permissions&gt;...]
     [DIRECTORY_PERMISSIONS &lt;permissions&gt;...]
     [FOLLOW_SYMLINK_CHAIN]
     [FILES_MATCHING]
     [[PATTERN &lt;pattern&gt; | REGEX &lt;regex&gt;]
      [EXCLUDE] [PERMISSIONS &lt;permissions&gt;...]] [...])
</pre>
<p><b>Note:</b></p> <p>For a simple file copying operation, the <b>file(COPY_FILE)</b> sub-command just above may be easier to use.</p><p>Added in version 3.15: If <b>FOLLOW_SYMLINK_CHAIN</b> is specified, <b>COPY</b> will recursively resolve the symlinks at the paths given until a real file is found, and install a corresponding symlink in the destination for each symlink encountered. For each symlink that is installed, the resolution is stripped of the directory, leaving only the filename, meaning that the new symlink points to a file in the same directory as the symlink. This feature is useful on some Unix systems, where libraries are installed as a chain of symlinks with version numbers, with less specific versions pointing to more specific versions. <b>FOLLOW_SYMLINK_CHAIN</b> will install all of these symlinks and the library itself into the destination directory. For example, if you have the following directory structure:</p> <ul> <li><b>/opt/foo/lib/libfoo.so.1.2.3</b></li> <li><b>/opt/foo/lib/libfoo.so.1.2 -&gt; libfoo.so.1.2.3</b></li> <li><b>/opt/foo/lib/libfoo.so.1 -&gt; libfoo.so.1.2</b></li> <li><b>/opt/foo/lib/libfoo.so -&gt; libfoo.so.1</b></li>
</ul>
<p>and you do:</p> 
<pre>file(COPY /opt/foo/lib/libfoo.so DESTINATION lib FOLLOW_SYMLINK_CHAIN)
</pre>
<p>This will install all of the symlinks and <b>libfoo.so.1.2.3</b> itself into <b>lib</b>.</p>

<p>See the <b>install(DIRECTORY)</b> &lt;#directory&gt; command for documentation of permissions, <b>FILES_MATCHING</b>, <b>PATTERN</b>, <b>REGEX</b>, and <b>EXCLUDE</b> options. Copying directories preserves the structure of their content even if options are used to select a subset of files.</p>
<p>The <b>INSTALL</b> signature differs slightly from <b>COPY</b>: it prints status messages, and <b>NO_SOURCE_PERMISSIONS</b> is default. Installation scripts generated by the <b>install()</b> &lt;#command:install&gt; command use this signature (with some undocumented options for internal use).</p>
<p>Changed in version 3.22: The environment variable <b>CMAKE_INSTALL_MODE</b> &lt;#envvar:CMAKE_INSTALL_MODE&gt; can override the default copying behavior of <b>file(INSTALL)</b>.</p>
<dl> 
<dt><b>file(SIZE &lt;filename&gt; &lt;variable&gt;)</b></dt> 
<dd>Added in version 3.14.  <p>Determine the file size of the <b>&lt;filename&gt;</b> and put the result in <b>&lt;variable&gt;</b> variable. Requires that <b>&lt;filename&gt;</b> is a valid path pointing to a file and is readable.</p> </dd>
</dl><dl> 
<dt><b>file(READ_SYMLINK &lt;linkname&gt; &lt;variable&gt;)</b></dt> 
<dd>Added in version 3.14.  <p>Query the symlink <b>&lt;linkname&gt;</b> and stores the path it points to in the result <b>&lt;variable&gt;</b>. If <b>&lt;linkname&gt;</b> does not exist or is not a symlink, CMake issues a fatal error.</p> <p>Note that this command returns the raw symlink path and does not resolve a relative path. The following is an example of how to ensure that an absolute path is obtained:</p> </dd>
</dl> 
<pre>set(linkname &quot;/path/to/foo.sym&quot;)
file(READ_SYMLINK &quot;${linkname}&quot; result)
if(NOT IS_ABSOLUTE &quot;${result}&quot;)
  get_filename_component(dir &quot;${linkname}&quot; DIRECTORY)
  set(result &quot;${dir}/${result}&quot;)
endif()
</pre>
<dl> 
<dt><b>file(CREATE_LINK &lt;original&gt; &lt;linkname&gt; [RESULT &lt;result&gt;] [COPY_ON_ERROR] [SYMBOLIC])</b></dt> 
<dd>Added in version 3.14.  <p>Create a link <b>&lt;linkname&gt;</b> that points to <b>&lt;original&gt;</b>. It will be a hard link by default, but providing the <b>SYMBOLIC</b> option results in a symbolic link instead. Hard links require that <b>&lt;original&gt;</b> exists and is a file, not a directory. If <b>&lt;linkname&gt;</b> already exists, it will be overwritten.</p> <p>The <b>&lt;result&gt;</b> variable, if specified, receives the status of the operation. It is set to <b>0</b> upon success or an error message otherwise. If <b>RESULT</b> is not specified and the operation fails, a fatal error is emitted.</p> <p>Specifying <b>COPY_ON_ERROR</b> enables copying the file as a fallback if creating the link fails. It can be useful for handling situations such as <b>&lt;original&gt;</b> and <b>&lt;linkname&gt;</b> being on different drives or mount points, which would make them unable to support a hard link.</p> <p>Changed in version 4.3: If the source is a directory, CMake versions prior to 4.3 will create the destination directory if it does not exist, but not copy any files. With CMake 4.3 and above, the contents of the source directory will be copied recursively to the destination. See policy <b>CMP0205</b> &lt;#policy:CMP0205&gt;.</p>  </dd>
</dl><dl> 
<dt><b>file(CHMOD &lt;files&gt;... &lt;directories&gt;... [PERMISSIONS &lt;permissions&gt;...] [FILE_PERMISSIONS &lt;permissions&gt;...] [DIRECTORY_PERMISSIONS &lt;permissions&gt;...])</b></dt> 
<dd>Added in version 3.19.  <p>Set the permissions for the <b>&lt;files&gt;...</b> and <b>&lt;directories&gt;...</b> specified. Valid permissions are <b>OWNER_READ</b>, <b>OWNER_WRITE</b>, <b>OWNER_EXECUTE</b>, <b>GROUP_READ</b>, <b>GROUP_WRITE</b>, <b>GROUP_EXECUTE</b>, <b>WORLD_READ</b>, <b>WORLD_WRITE</b>, <b>WORLD_EXECUTE</b>, <b>SETUID</b>, <b>SETGID</b>.</p> <p>Valid combination of keywords are:</p> </dd>
</dl> <dl> 
<dt><b><b>PERMISSIONS</b></b></dt> 
<dd>All items are changed.</dd> 
<dt><b><b>FILE_PERMISSIONS</b></b></dt> 
<dd>Only files are changed.</dd> 
<dt><b><b>DIRECTORY_PERMISSIONS</b></b></dt> 
<dd>Only directories are changed.</dd> 
<dt><b><b>PERMISSIONS</b> and <b>FILE_PERMISSIONS</b></b></dt> 
<dd><b>FILE_PERMISSIONS</b> overrides <b>PERMISSIONS</b> for files.</dd> 
<dt><b><b>PERMISSIONS</b> and <b>DIRECTORY_PERMISSIONS</b></b></dt> 
<dd><b>DIRECTORY_PERMISSIONS</b> overrides <b>PERMISSIONS</b> for directories.</dd> 
<dt><b><b>FILE_PERMISSIONS</b> and <b>DIRECTORY_PERMISSIONS</b></b></dt> 
<dd>Use <b>FILE_PERMISSIONS</b> for files and <b>DIRECTORY_PERMISSIONS</b> for directories.</dd>
</dl>
<dl> 
<dt><b>file(CHMOD_RECURSE &lt;files&gt;... &lt;directories&gt;... [PERMISSIONS &lt;permissions&gt;...] [FILE_PERMISSIONS &lt;permissions&gt;...] [DIRECTORY_PERMISSIONS &lt;permissions&gt;...])</b></dt> 
<dd>Added in version 3.19.  <p>Same as <b>CHMOD</b>, but change the permissions of files and directories present in the <b>&lt;directories&gt;...</b> recursively.</p> </dd>
</dl><h3>Path Conversion</h3> <dl> 
<dt><b>file(REAL_PATH &lt;path&gt; &lt;out-var&gt; [BASE_DIRECTORY &lt;dir&gt;] [EXPAND_TILDE])</b></dt> 
<dd>Added in version 3.19.  <p>Compute the absolute path to an existing file or directory with symlinks resolved. The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>BASE_DIRECTORY &lt;dir&gt;</b></b></dt> 
<dd>If the provided <b>&lt;path&gt;</b> is a relative path, it is evaluated relative to the given base directory <b>&lt;dir&gt;</b>. If no base directory is provided, the default base directory will be <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;.</dd> 
<dt><b><b>EXPAND_TILDE</b></b></dt> 
<dd>Added in version 3.21.  <p>If the <b>&lt;path&gt;</b> is <b>~</b> or starts with <b>~/</b>, the <b>~</b> is replaced by the user's home directory. The path to the home directory is obtained from environment variables. On Windows, the <b>USERPROFILE</b> environment variable is used, falling back to the <b>HOME</b> environment variable if <b>USERPROFILE</b> is not defined. On all other platforms, only <b>HOME</b> is used.</p> </dd>
</dl>
<p>Changed in version 3.28: All symlinks are resolved before collapsing <b>../</b> components. See policy <b>CMP0152</b> &lt;#policy:CMP0152&gt;.</p>
<dl> 
<dt><b>file(RELATIVE_PATH &lt;variable&gt; &lt;directory&gt; &lt;file&gt;)</b></dt> 
<dd>Compute the relative path from a <b>&lt;directory&gt;</b> to a <b>&lt;file&gt;</b> and store it in the <b>&lt;variable&gt;</b>.</dd>
</dl><dl> 
<dt><b>file(TO_CMAKE_PATH &quot;&lt;path&gt;&quot; &lt;variable&gt;)</b></dt> 
 
<dt><b>file(TO_NATIVE_PATH &quot;&lt;path&gt;&quot; &lt;variable&gt;)</b></dt> 
<dd>The <b>TO_CMAKE_PATH</b> mode converts a native <b>&lt;path&gt;</b> into a CMake-style path with forward-slashes (<b>/</b>). The input can be a single path or a system search path like <b>$ENV{PATH}</b>. A search path will be converted to a semicolon-separated list &lt;#cmake-language-lists&gt;. <p>The <b>TO_NATIVE_PATH</b> mode converts a CMake-style <b>&lt;path&gt;</b> into a native path with platform-specific slashes (<b>\</b> on Windows hosts and <b>/</b> elsewhere).</p> <p>Always use double quotes around the <b>&lt;path&gt;</b> to be sure it is treated as a single argument to this command.</p> </dd>
</dl><h3>Transfer</h3> <dl> 
<dt><b>file(DOWNLOAD &lt;url&gt; [&lt;file&gt;] &lt;options&gt;...)</b></dt> 
 
<dt><b>file(UPLOAD &lt;file&gt; &lt;url&gt; &lt;options&gt;...)</b></dt> 
<dd>The <b>DOWNLOAD</b> subcommand downloads the given <b>&lt;url&gt;</b> to a local <b>&lt;file&gt;</b>. The <b>UPLOAD</b> mode uploads a local <b>&lt;file&gt;</b> to a given <b>&lt;url&gt;</b>. <p>Added in version 3.19: If <b>&lt;file&gt;</b> is not specified for <b>file(DOWNLOAD)</b>, the file is not saved. This can be useful if you want to know if a file can be downloaded (for example, to check that it exists) without actually saving it anywhere.</p>  <p>Options to both <b>DOWNLOAD</b> and <b>UPLOAD</b> are:</p> </dd>
</dl> <dl> 
<dt><b><b>INACTIVITY_TIMEOUT &lt;seconds&gt;</b></b></dt> 
<dd>Terminate the operation after a period of inactivity.</dd> 
<dt><b><b>LOG &lt;variable&gt;</b></b></dt> 
<dd>Store a human-readable log of the operation in a variable.</dd> 
<dt><b><b>SHOW_PROGRESS</b></b></dt> 
<dd>Print progress information as status messages until the operation is complete.</dd> 
<dt><b><b>STATUS &lt;variable&gt;</b></b></dt> 
<dd>Store the resulting status of the operation in a variable. The status is a <b>;</b> separated list of length 2. The first element is the numeric return value for the operation, and the second element is a string value for the error. A <b>0</b> numeric error means no error in the operation.</dd> 
<dt><b><b>TIMEOUT &lt;seconds&gt;</b></b></dt> 
<dd>Terminate the operation after a given total time has elapsed.</dd> 
<dt><b><b>USERPWD &lt;username&gt;:&lt;password&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>Set username and password for operation.</p> </dd> 
<dt><b><b>HTTPHEADER &lt;HTTP-header&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>HTTP header for <b>DOWNLOAD</b> and <b>UPLOAD</b> operations. <b>HTTPHEADER</b> can be repeated for multiple options:</p> </dd>
</dl> 
<pre>file(DOWNLOAD &lt;url&gt;
     HTTPHEADER &quot;Authorization: Bearer &lt;auth-token&gt;&quot;
     HTTPHEADER &quot;UserAgent: Mozilla/5.0&quot;)
</pre>
<dl> 
<dt><b><b>NETRC &lt;level&gt;</b></b></dt> 
<dd>Added in version 3.11.  <p>Specify whether the .netrc file is to be used for operation. If this option is not specified, the value of the <b>CMAKE_NETRC</b> &lt;#variable:CMAKE_NETRC&gt; variable will be used instead.</p> <p>Valid levels are:</p> </dd>
</dl> <dl> 
<dt><b><b>IGNORED</b></b></dt> 
<dd>The .netrc file is ignored. This is the default.</dd> 
<dt><b><b>OPTIONAL</b></b></dt> 
<dd>The .netrc file is optional, and information in the URL is preferred. The file will be scanned to find which ever information is not specified in the URL.</dd> 
<dt><b><b>REQUIRED</b></b></dt> 
<dd>The .netrc file is required, and information in the URL is ignored.</dd>
</dl>
<dl> 
<dt><b><b>NETRC_FILE &lt;file&gt;</b></b></dt> 
<dd>Added in version 3.11.  <p>Specify an alternative .netrc file to the one in your home directory, if the <b>NETRC</b> level is <b>OPTIONAL</b> or <b>REQUIRED</b>. If this option is not specified, the value of the <b>CMAKE_NETRC_FILE</b> &lt;#variable:CMAKE_NETRC_FILE&gt; variable will be used instead.</p> </dd> 
<dt><b><b>TLS_VERSION &lt;min&gt;</b></b></dt> 
<dd>Added in version 3.30.  <p>Specify minimum TLS version for <b>https://</b> URLs. If this option is not specified, the value of the <b>CMAKE_TLS_VERSION</b> &lt;#variable:CMAKE_TLS_VERSION&gt; variable or <b>CMAKE_TLS_VERSION</b> &lt;#envvar:CMAKE_TLS_VERSION&gt; environment variable will be used instead. See <b>CMAKE_TLS_VERSION</b> &lt;#variable:CMAKE_TLS_VERSION&gt; for allowed values.</p> <p>Changed in version 3.31: The default is TLS 1.2. Previously, no minimum version was enforced by default.</p>  </dd> 
<dt><b><b>TLS_VERIFY &lt;ON|OFF&gt;</b></b></dt> 
<dd>Specify whether to verify the server certificate for <b>https://</b> URLs. If this option is not specified, the value of the <b>CMAKE_TLS_VERIFY</b> &lt;#variable:CMAKE_TLS_VERIFY&gt; variable or <b>CMAKE_TLS_VERIFY</b> &lt;#envvar:CMAKE_TLS_VERIFY&gt; environment variable will be used instead. If neither is set, the default is <i>on</i>. <p>Changed in version 3.31: The default is on. Previously, the default was off. Users may set the <b>CMAKE_TLS_VERIFY</b> &lt;#envvar:CMAKE_TLS_VERIFY&gt; environment variable to <b>0</b> to restore the old default.</p>  <p>Added in version 3.18: Added support to <b>file(UPLOAD)</b>.</p>  </dd> 
<dt><b><b>TLS_CAINFO &lt;file&gt;</b></b></dt> 
<dd>Specify a custom Certificate Authority file for <b>https://</b> URLs. If this option is not specified, the value of the <b>CMAKE_TLS_CAINFO</b> &lt;#variable:CMAKE_TLS_CAINFO&gt; variable will be used instead. <p>Added in version 3.18: Added support to <b>file(UPLOAD)</b>.</p>  </dd>
</dl>
<p>For <b>https://</b> URLs CMake must be built with SSL/TLS support.</p>
<p>Additional options to <b>DOWNLOAD</b> are:</p> <dl> 
<dt><b><b>EXPECTED_HASH &lt;algorithm&gt;=&lt;value&gt;</b></b></dt> 
<dd>Verify that the downloaded content hash matches the expected value, where <b>&lt;algorithm&gt;</b> is one of the algorithms supported by <b>&lt;HASH&gt;</b>. If the file already exists and matches the hash, the download is skipped. If the file already exists and does not match the hash, the file is downloaded again. If after download the file does not match the hash, the operation fails with an error. It is an error to specify this option if <b>DOWNLOAD</b> is not given a <b>&lt;file&gt;</b>.</dd> 
<dt><b><b>EXPECTED_MD5 &lt;value&gt;</b></b></dt> 
<dd>Historical short-hand for <b>EXPECTED_HASH MD5=&lt;value&gt;</b>. It is an error to specify this if <b>DOWNLOAD</b> is not given a <b>&lt;file&gt;</b>.</dd> 
<dt><b><b>RANGE_START &lt;value&gt;</b></b></dt> 
<dd>Added in version 3.24.  <p>Offset of the start of the range in file in bytes. Could be omitted to download up to the specified <b>RANGE_END</b>.</p> </dd> 
<dt><b><b>RANGE_END &lt;value&gt;</b></b></dt> 
<dd>Added in version 3.24.  <p>Offset of the end of the range in file in bytes. Could be omitted to download everything from the specified <b>RANGE_START</b> to the end of file.</p> </dd>
</dl>
<h3>Locking</h3> <dl> 
<dt><b>file(LOCK &lt;path&gt; [DIRECTORY] [RELEASE] [GUARD &lt;FUNCTION|FILE|PROCESS&gt;] [RESULT_VARIABLE &lt;variable&gt;] [TIMEOUT &lt;seconds&gt;])</b></dt> 
<dd>Added in version 3.2.  <p>Lock a file specified by <b>&lt;path&gt;</b> if no <b>DIRECTORY</b> option present and file <b>&lt;path&gt;/cmake.lock</b> otherwise. The file will be locked for the scope defined by the <b>GUARD</b> option (default value is <b>PROCESS</b>). The <b>RELEASE</b> option can be used to unlock the file explicitly. If the <b>TIMEOUT</b> option is not specified, CMake will wait until the lock succeeds or until a fatal error occurs. If <b>TIMEOUT</b> is set to <b>0</b>, locking will be tried once and the result will be reported immediately. If <b>TIMEOUT</b> is not <b>0</b>, CMake will try to lock the file for the period specified by the <b>TIMEOUT &lt;seconds&gt;</b> value. Any errors will be interpreted as fatal if there is no <b>RESULT_VARIABLE</b> option. Otherwise, the result will be stored in <b>&lt;variable&gt;</b> and will be <b>0</b> on success or an error message on failure.</p> <p>Note that lock is advisory; there is no guarantee that other processes will respect this lock, i.e. lock synchronize two or more CMake instances sharing some modifiable resources. Similar logic applies to the <b>DIRECTORY</b> option; locking a parent directory doesn't prevent other <b>LOCK</b> commands from locking any child directory or file.</p> <p>Trying to lock the same file twice is not allowed. Any intermediate directories and the file itself will be created if they not exist. The <b>GUARD</b> and <b>TIMEOUT</b> options are ignored on the <b>RELEASE</b> operation.</p> </dd>
</dl><h3>Archiving</h3> <dl> 
<dt><b>file(ARCHIVE_CREATE OUTPUT &lt;archive&gt; PATHS &lt;paths&gt;... [FORMAT &lt;format&gt;] [COMPRESSION &lt;compression&gt; [COMPRESSION_LEVEL &lt;compression-level&gt;]] [MTIME &lt;mtime&gt;] [THREADS &lt;number&gt;] [WORKING_DIRECTORY &lt;dir&gt;] [VERBOSE])</b></dt> 
<dd>Added in version 3.18.  <p>Creates the specified <b>&lt;archive&gt;</b> file with the files and directories listed in <b>&lt;paths&gt;</b>. Note that <b>&lt;paths&gt;</b> must list actual files or directories; wildcards are not supported.</p> <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>FORMAT &lt;format&gt;</b></b></dt> 
<dd>Specify the archive format. Supported values for <b>&lt;format&gt;</b> are <b>7zip</b>, <b>gnutar</b>, <b>pax</b>, <b>paxr</b>, <b>raw</b> and <b>zip</b>. If <b>FORMAT</b> is not given, the default format is <b>paxr</b>. <p>The default compression method depends on the format:</p> </dd>
</dl> <ul> <li><b>7zip</b> uses <b>LZMA</b> compression</li> <li><b>zip</b> uses <b>Deflate</b> compression</li> <li>others uses no compression by default</li>
</ul>
<dl> 
<dt><b><b>COMPRESSION &lt;compression&gt;</b></b></dt> 
<dd>Some archive formats allow the type of compression to be specified. The <b>7zip</b> and <b>zip</b> archive formats already imply a specific type of compression. The other formats use no compression by default, but can be directed to do so with the <b>COMPRESSION</b> option. Valid values for <b>&lt;compression&gt;</b> are:</dd>
</dl> <ul> <li><b>None</b></li> <li><b>BZip2</b></li> <li><b>Deflate</b> <p>Added in version 4.3.</p>  <p>This is an alias for <b>GZip</b>.</p> </li> <li><b>GZip</b></li> <li><b>LZMA</b> <p>Added in version 4.3.</p>  </li> <li><b>LZMA2</b> <p>Added in version 4.3.</p>  <p>This is an alias for <b>XZ</b>.</p> </li> <li><b>PPMd</b> <p>Added in version 4.3.</p>  <p>This compression method is only supported by the <b>7zip</b> archive format.</p> </li> <li><b>XZ</b></li> <li><b>Zstd</b></li>
</ul>
<p><b>Note:</b></p> <p>With <b>FORMAT</b> set to <b>raw</b>, only one file will be compressed with the compression type specified by <b>COMPRESSION</b>.</p><p>Added in version 4.3: The <b>7zip</b> and <b>zip</b> formats support changing the default compression.</p>

<dl> 
<dt><b><b>COMPRESSION_LEVEL &lt;compression-level&gt;</b></b></dt> 
<dd>Added in version 3.19.  <p>The compression level can be specified with the <b>COMPRESSION_LEVEL</b> option. The <b>&lt;compression-level&gt;</b> should be between 0-9, with the default being 0. The <b>COMPRESSION</b> option must be present when <b>COMPRESSION_LEVEL</b> is given.</p> <p>The value <b>0</b> is used to specify the default compression level. It is selected automatically by the archive library backend and not directly set by CMake itself. The default compression level may vary between archive formats, platforms, etc.</p> <p>Added in version 3.26: The <b>&lt;compression-level&gt;</b> of the <b>Zstd</b> algorithm can be set between 0-19.</p>  <p>Added in version 4.3: The <b>&lt;compression-level&gt;</b> can be specified for the <b>7zip</b> and <b>zip</b> formats too. The <b>Zstd</b> algorithm compression level can be set between 0-19, except for <b>zip</b> format.</p>  </dd> 
<dt><b><b>MTIME &lt;mtime&gt;</b></b></dt> 
<dd>Specify the modification time recorded in tarball entries.</dd> 
<dt><b><b>THREADS &lt;number&gt;</b></b></dt> 
<dd>Added in version 4.3.  <p>Use the <b>&lt;number&gt;</b> threads to operate on the archive.</p> <p>The number of available cores on the machine will be used if set to <b>0</b>. Note that not all compression modes support threading in all environments.</p> </dd> 
<dt><b><b>WORKING_DIRECTORY &lt;dir&gt;</b></b></dt> 
<dd>Added in version 3.31.  <p>Specify the directory in which the archive creation operation will be executed. Paths in the <b>&lt;paths&gt;</b> argument can be relative to this directory. If this option is not provided, the current working directory will be used by default.</p> </dd> 
<dt><b><b>VERBOSE</b></b></dt> 
<dd>Enable verbose output from the archive operation.</dd>
</dl>
<dl> 
<dt><b>file(ARCHIVE_EXTRACT INPUT &lt;archive&gt; [DESTINATION &lt;dir&gt;] [PATTERNS &lt;pattern&gt;...] [LIST_ONLY] [VERBOSE] [TOUCH])</b></dt> 
<dd>Added in version 3.18.  <p>Extracts or lists the content of the specified <b>&lt;archive&gt;</b>.</p> <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>DESTINATION &lt;dir&gt;</b></b></dt> 
<dd>Specify the directory under which the content of the archive will be extracted. If the directory does not exist, it will be created. If <b>DESTINATION</b> is not given, the current binary directory will be used.</dd> 
<dt><b><b>PATTERNS &lt;pattern&gt;...</b></b></dt> 
<dd>Extract/list only files and directories that match one of the given patterns. Wildcards are supported. If the <b>PATTERNS</b> option is not given, the entire archive will be listed or extracted.</dd> 
<dt><b><b>LIST_ONLY</b></b></dt> 
<dd>List the files in the archive rather than extract them.</dd> 
<dt><b><b>TOUCH</b></b></dt> 
<dd>Added in version 3.24.  <p>Give extracted files a current local timestamp instead of extracting file timestamps from the archive.</p> </dd> 
<dt><b><b>VERBOSE</b></b></dt> 
<dd>Enable verbose output from the extraction operation.</dd>
</dl>
<p>Changed in version 4.3: Archive entries containing path traversal sequences (<b>..</b>), or absolute paths, are rejected for security.</p>

<p><b>Note:</b></p> <p>The working directory for this subcommand is the <b>DESTINATION</b> directory (provided or computed) except when <b>LIST_ONLY</b> is specified. Therefore, outside of script mode, it may be best to provide absolute paths to <b>INPUT</b> archives as they are unlikely to be extracted where a relative path works.</p><h3>Handling Runtime Binaries</h3> <dl> 
<dt><b>file(GET_RUNTIME_DEPENDENCIES [...])</b></dt> 
<dd>Added in version 3.16.  <p>Recursively get the list of libraries depended on by the given files:</p> </dd>
</dl> 
<pre>file(GET_RUNTIME_DEPENDENCIES
  [RESOLVED_DEPENDENCIES_VAR &lt;deps_var&gt;]
  [UNRESOLVED_DEPENDENCIES_VAR &lt;unresolved_deps_var&gt;]
  [CONFLICTING_DEPENDENCIES_PREFIX &lt;conflicting_deps_prefix&gt;]
  [EXECUTABLES &lt;executable_files&gt;...]
  [LIBRARIES &lt;library_files&gt;...]
  [MODULES &lt;module_files&gt;...]
  [DIRECTORIES &lt;directories&gt;...]
  [BUNDLE_EXECUTABLE &lt;bundle_executable_file&gt;]
  [PRE_INCLUDE_REGEXES &lt;regexes&gt;...]
  [PRE_EXCLUDE_REGEXES &lt;regexes&gt;...]
  [POST_INCLUDE_REGEXES &lt;regexes&gt;...]
  [POST_EXCLUDE_REGEXES &lt;regexes&gt;...]
  [POST_INCLUDE_FILES &lt;files&gt;...]
  [POST_EXCLUDE_FILES &lt;files&gt;...]
  )
</pre>
<p>Please note that this sub-command is not intended to be used in project mode. It is intended for use at install time, either from code generated by the <b>install(RUNTIME_DEPENDENCY_SET)</b> &lt;#runtime-dependency-set&gt; command, or from code provided by the project via <b>install(CODE)</b> &lt;#code&gt; or <b>install(SCRIPT)</b> &lt;#script&gt;. For example:</p> 
<pre>install(CODE [[
  file(GET_RUNTIME_DEPENDENCIES
    # ...
    )
  ]])
</pre>
<p>The arguments are as follows:</p> <dl> 
<dt><b><b>RESOLVED_DEPENDENCIES_VAR &lt;deps_var&gt;</b></b></dt> 
<dd>Name of the variable in which to store the list of resolved dependencies.</dd> 
<dt><b><b>UNRESOLVED_DEPENDENCIES_VAR &lt;unresolved_deps_var&gt;</b></b></dt> 
<dd>Name of the variable in which to store the list of unresolved dependencies. If this variable is not specified, and there are any unresolved dependencies, an error is issued.</dd> 
<dt><b><b>CONFLICTING_DEPENDENCIES_PREFIX &lt;conflicting_deps_prefix&gt;</b></b></dt> 
<dd>Variable prefix in which to store conflicting dependency information. Dependencies are conflicting if two files with the same name are found in two different directories. The list of filenames that conflict are stored in <b>&lt;conflicting_deps_prefix&gt;_FILENAMES</b>. For each filename, the list of paths that were found for that filename are stored in <b>&lt;conflicting_deps_prefix&gt;_&lt;filename&gt;</b>.</dd> 
<dt><b><b>EXECUTABLES &lt;executable_files&gt;...</b></b></dt> 
<dd>List of executable files to read for dependencies. These are executables that are typically created with <b>add_executable()</b> &lt;#command:add_executable&gt;, but they do not have to be created by CMake. On Apple platforms, the paths to these files determine the value of <b>@executable_path</b> when recursively resolving the libraries. Specifying any kind of library (<b>STATIC</b>, <b>MODULE</b>, or <b>SHARED</b>) here will result in undefined behavior.</dd> 
<dt><b><b>LIBRARIES &lt;library_files&gt;...</b></b></dt> 
<dd>List of library files to read for dependencies. These are libraries that are typically created with <b>add_library(SHARED)</b> &lt;#command:add_library&gt;, but they do not have to be created by CMake. Specifying <b>STATIC</b> libraries, <b>MODULE</b> libraries, or executables here will result in undefined behavior.</dd> 
<dt><b><b>MODULES &lt;module_files&gt;...</b></b></dt> 
<dd>List of loadable module files to read for dependencies. These are modules that are typically created with <b>add_library(MODULE)</b> &lt;#command:add_library&gt;, but they do not have to be created by CMake. They are typically used by calling <b>dlopen()</b> at runtime rather than linked at link time with <b>ld -l</b>. Specifying <b>STATIC</b> libraries, <b>SHARED</b> libraries, or executables here will result in undefined behavior.</dd> 
<dt><b><b>DIRECTORIES &lt;directories&gt;...</b></b></dt> 
<dd>List of additional directories to search for dependencies. On Linux platforms, these directories are searched if the dependency is not found in any of the other usual paths. If it is found in such a directory, a warning is issued, because it means that the file is incomplete (it does not list all of the directories that contain its dependencies). On Windows platforms, these directories are searched if the dependency is not found in any of the other search paths, but no warning is issued, because searching other paths is a normal part of Windows dependency resolution. On Apple platforms, this argument has no effect.</dd> 
<dt><b><b>BUNDLE_EXECUTABLE &lt;bundle_executable_file&gt;</b></b></dt> 
<dd>Executable to treat as the &quot;bundle executable&quot; when resolving libraries. On Apple platforms, this argument determines the value of <b>@executable_path</b> when recursively resolving libraries for <b>LIBRARIES</b> and <b>MODULES</b> files. It has no effect on <b>EXECUTABLES</b> files. On other platforms, it has no effect. This is typically (but not always) one of the executables in the <b>EXECUTABLES</b> argument which designates the &quot;main&quot; executable of the package.</dd>
</dl>
<p>The following arguments specify filters for including or excluding libraries to be resolved. See below for a full description of how they work. Directory separators in file paths may be matched using forward slashes unless policy <b>CMP0207</b> &lt;#policy:CMP0207&gt; is not set to <b>NEW</b>.</p> <dl> 
<dt><b><b>PRE_INCLUDE_REGEXES &lt;regexes&gt;...</b></b></dt> 
<dd>List of pre-include regexes through which to filter the names of not-yet-resolved dependencies.</dd> 
<dt><b><b>PRE_EXCLUDE_REGEXES &lt;regexes&gt;...</b></b></dt> 
<dd>List of pre-exclude regexes through which to filter the names of not-yet-resolved dependencies.</dd> 
<dt><b><b>POST_INCLUDE_REGEXES &lt;regexes&gt;...</b></b></dt> 
<dd>List of post-include regexes through which to filter the names of resolved dependencies.</dd> 
<dt><b><b>POST_EXCLUDE_REGEXES &lt;regexes&gt;...</b></b></dt> 
<dd>List of post-exclude regexes through which to filter the names of resolved dependencies.</dd> 
<dt><b><b>POST_INCLUDE_FILES &lt;files&gt;...</b></b></dt> 
<dd>Added in version 3.21.  <p>List of post-include filenames through which to filter the names of resolved dependencies. Symlinks are resolved when attempting to match these filenames.</p> </dd> 
<dt><b><b>POST_EXCLUDE_FILES &lt;files&gt;...</b></b></dt> 
<dd>Added in version 3.21.  <p>List of post-exclude filenames through which to filter the names of resolved dependencies. Symlinks are resolved when attempting to match these filenames.</p> </dd>
</dl>
<p>These arguments can be used to exclude unwanted system libraries when resolving the dependencies, or to include libraries from a specific directory. The filtering works as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If the not-yet-resolved dependency matches any of the <b>PRE_INCLUDE_REGEXES</b>, steps 2 and 3 are skipped, and the dependency resolution proceeds to step 4.</dd> 
<dt>2.</dt> 
<dd>If the not-yet-resolved dependency matches any of the <b>PRE_EXCLUDE_REGEXES</b>, dependency resolution stops for that dependency.</dd> 
<dt>3.</dt> 
<dd>Otherwise, dependency resolution proceeds.</dd> 
<dt>4.</dt> 
<dd><b>file(GET_RUNTIME_DEPENDENCIES)</b> searches for the dependency according to the linking rules of the platform (see below).</dd> 
<dt>5.</dt> 
<dd>If the dependency is found, and its full path matches one of the <b>POST_INCLUDE_REGEXES</b> or <b>POST_INCLUDE_FILES</b>, the full path is added to the resolved dependencies, and <b>file(GET_RUNTIME_DEPENDENCIES)</b> recursively resolves that library's own dependencies. Otherwise, resolution proceeds to step 6.</dd> 
<dt>6.</dt> 
<dd>If the dependency is found, but its full path matches one of the <b>POST_EXCLUDE_REGEXES</b> or <b>POST_EXCLUDE_FILES</b>, it is not added to the resolved dependencies, and dependency resolution stops for that dependency.</dd> 
<dt>7.</dt> 
<dd>If the dependency is found, and its full path does not match either <b>POST_INCLUDE_REGEXES</b>, <b>POST_INCLUDE_FILES</b>, <b>POST_EXCLUDE_REGEXES</b>, or <b>POST_EXCLUDE_FILES</b>, the full path is added to the resolved dependencies, and <b>file(GET_RUNTIME_DEPENDENCIES)</b> recursively resolves that library's own dependencies.</dd>
</dl>
<p>Different platforms have different rules for how dependencies are resolved. These specifics are described here.</p>
<p>On Linux platforms, library resolution works as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If the depending file does not have any <b>RUNPATH</b> entries, and the library exists in one of the depending file's <b>RPATH</b> entries, or its parents', in that order, the dependency is resolved to that file.</dd> 
<dt>2.</dt> 
<dd>Otherwise, if the depending file has any <b>RUNPATH</b> entries, and the library exists in one of those entries, the dependency is resolved to that file.</dd> 
<dt>3.</dt> 
<dd>Otherwise, if the library exists in one of the directories listed by <b>ldconfig</b>, the dependency is resolved to that file.</dd> 
<dt>4.</dt> 
<dd>Otherwise, if the library exists in one of the <b>DIRECTORIES</b> entries, the dependency is resolved to that file. In this case, a warning is issued, because finding a file in one of the <b>DIRECTORIES</b> means that the depending file is not complete (it does not list all the directories from which it pulls dependencies).</dd> 
<dt>5.</dt> 
<dd>Otherwise, the dependency is unresolved.</dd>
</dl>
<p>Changed in version 3.31: Resolution of each encountered library file name occurs at most once while processing a given root ELF file (executable or shared object). If a library file name is encountered again in the dependency tree, the original resolution is assumed. This behavior more closely matches the dynamic loader's behavior on Linux.</p>

<p>On Windows platforms, library resolution works as follows:</p> <dl> 
<dt>1.</dt> 
<dd>DLL dependency names are converted to lowercase for matching filters. Windows DLL names are case-insensitive, and some linkers mangle the case of the DLL dependency names. However, this makes it more difficult for <b>PRE_INCLUDE_REGEXES</b>, <b>PRE_EXCLUDE_REGEXES</b>, <b>POST_INCLUDE_REGEXES</b>, and <b>POST_EXCLUDE_REGEXES</b> to properly filter DLL names - every regex would have to check for both uppercase and lowercase letters. For example:</dd>
</dl> 
<pre>file(GET_RUNTIME_DEPENDENCIES
  # ...
  PRE_INCLUDE_REGEXES &quot;^[Mm][Yy][Ll][Ii][Bb][Rr][Aa][Rr][Yy]\\.[Dd][Ll][Ll]$&quot;
  )
</pre>
<p>Converting the DLL name to lowercase allows the regexes to only match lowercase names, thus simplifying the regex. For example:</p> 
<pre>file(GET_RUNTIME_DEPENDENCIES
  # ...
  PRE_INCLUDE_REGEXES &quot;^mylibrary\\.dll$&quot;
  )
</pre>
<p>This regex will match <b>mylibrary.dll</b> regardless of how it is cased, either on disk or in the depending file. (For example, it will match <b>mylibrary.dll</b>, <b>MyLibrary.dll</b>, and <b>MYLIBRARY.DLL</b>.)</p>
<p>Changed in version 3.27: The conversion to lowercase only applies while matching filters. Results reported after filtering case-preserve each DLL name as it is found on disk, if resolved, and otherwise as it is referenced by the dependent binary.</p>
<p>Prior to CMake 3.27, the results were reported with lowercase DLL file names, but the directory portion retained its casing.</p>

<dl> 
<dt>2.</dt> 
<dd>(<b>Not yet implemented</b>) If the depending file is a Windows Store app, and the dependency is listed as a dependency in the application's package manifest, the dependency is resolved to that file.</dd> 
<dt>3.</dt> 
<dd>Otherwise, if the library exists in the same directory as the depending file, the dependency is resolved to that file.</dd> 
<dt>4.</dt> 
<dd>Otherwise, if the library exists in either the operating system's <b>system32</b> directory or the <b>Windows</b> directory, in that order, the dependency is resolved to that file.</dd> 
<dt>5.</dt> 
<dd>Otherwise, if the library exists in one of the directories specified by <b>DIRECTORIES</b>, in the order they are listed, the dependency is resolved to that file. In this case, a warning is not issued, because searching other directories is a normal part of Windows library resolution.</dd> 
<dt>6.</dt> 
<dd>Otherwise, the dependency is unresolved.</dd>
</dl>
<p>On Apple platforms, library resolution works as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If the dependency starts with <b>@executable_path/</b>, and an <b>EXECUTABLES</b> argument is in the process of being resolved, and replacing <b>@executable_path/</b> with the directory of the executable yields an existing file, the dependency is resolved to that file.</dd> 
<dt>2.</dt> 
<dd>Otherwise, if the dependency starts with <b>@executable_path/</b>, and there is a <b>BUNDLE_EXECUTABLE</b> argument, and replacing <b>@executable_path/</b> with the directory of the bundle executable yields an existing file, the dependency is resolved to that file.</dd> 
<dt>3.</dt> 
<dd>Otherwise, if the dependency starts with <b>@loader_path/</b>, and replacing <b>@loader_path/</b> with the directory of the depending file yields an existing file, the dependency is resolved to that file.</dd> 
<dt>4.</dt> 
<dd>Otherwise, if the dependency starts with <b>@rpath/</b>, and replacing <b>@rpath/</b> with one of the <b>RPATH</b> entries of the depending file yields an existing file, the dependency is resolved to that file. Note that <b>RPATH</b> entries that start with <b>@executable_path/</b> or <b>@loader_path/</b> also have these items replaced with the appropriate path.</dd> 
<dt>5.</dt> 
<dd>Otherwise, if the dependency is an absolute file that exists, the dependency is resolved to that file.</dd> 
<dt>6.</dt> 
<dd>Otherwise, the dependency is unresolved.</dd>
</dl>
<p>This function accepts several variables that determine which tool is used for dependency resolution:</p> <dl> 
<dt><b>CMAKE_GET_RUNTIME_DEPENDENCIES_PLATFORM</b></dt> 
<dd>Determines which operating system and executable format the files are built for. This could be one of several values:</dd>
</dl> <ul> <li><b>linux+elf</b></li> <li><b>windows+pe</b></li> <li><b>macos+macho</b></li>
</ul>
<p>If this variable is not specified, it is determined automatically by system introspection.</p>

<dl> 
<dt><b>CMAKE_GET_RUNTIME_DEPENDENCIES_TOOL</b></dt> 
<dd>Determines the tool to use for dependency resolution. It could be one of several values, depending on the value of <b>CMAKE_GET_RUNTIME_DEPENDENCIES_PLATFORM</b>: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CMAKE_GET_RUNTIME_DEPENDENCIES_PLATFORM</b></td> <td><b>CMAKE_GET_RUNTIME_DEPENDENCIES_TOOL</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>linux+elf</b></td> <td><b>objdump</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>windows+pe</b></td> <td><b>objdump</b> or <b>dumpbin</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>macos+macho</b></td> <td><b>otool</b></td> </tr> </table> <p>If this variable is not specified, it is determined automatically by system introspection.</p> </dd>
</dl>

<dl> 
<dt><b>CMAKE_GET_RUNTIME_DEPENDENCIES_COMMAND</b></dt> 
<dd>Determines the path to the tool to use for dependency resolution. This is the actual path to <b>objdump</b>, <b>dumpbin</b>, or <b>otool</b>. <p>If this variable is not specified, it is determined by the value of <b>CMAKE_OBJDUMP</b> &lt;#variable:CMAKE_OBJDUMP&gt; variable if set, else by system introspection.</p> <p>Added in version 3.18: Uses <b>CMAKE_OBJDUMP</b> &lt;#variable:CMAKE_OBJDUMP&gt; if set.</p>  </dd>
</dl>
<h3>find_file</h3>
<p>A short-hand signature is:</p> 
<pre>find_file (&lt;VAR&gt; &lt;name&gt; [&lt;path&gt;...])
</pre>
<p>The general signature is:</p> 
<pre>find_file (
          &lt;VAR&gt;
          {&lt;name&gt; | NAMES &lt;name&gt;...}
          [HINTS {&lt;path&gt; | ENV &lt;var&gt;}...]
          [PATHS {&lt;path&gt; | ENV &lt;var&gt;}...]
          [REGISTRY_VIEW {64|32|64_32|32_64|HOST|TARGET|BOTH}]
          [PATH_SUFFIXES &lt;suffix&gt;...]
          [VALIDATOR &lt;function&gt;]
          [DOC &quot;cache documentation string&quot;]
          [NO_CACHE]
          [REQUIRED|OPTIONAL]
          [NO_DEFAULT_PATH]
          [NO_PACKAGE_ROOT_PATH]
          [NO_CMAKE_PATH]
          [NO_CMAKE_ENVIRONMENT_PATH]
          [NO_SYSTEM_ENVIRONMENT_PATH]
          [NO_CMAKE_SYSTEM_PATH]
          [NO_CMAKE_INSTALL_PREFIX]
          [CMAKE_FIND_ROOT_PATH_BOTH |
           ONLY_CMAKE_FIND_ROOT_PATH |
           NO_CMAKE_FIND_ROOT_PATH]
         )
</pre>
<p>This command is used to find a full path to a named file.</p>
<p>Prior to searching, find_file checks if variable <b>&lt;VAR&gt;</b> is defined. If the variable is not defined, the search will be performed. If the variable is defined and its value is <b>NOTFOUND</b>, or ends in <b>-NOTFOUND</b>, the search will be performed. If the variable contains any other value the search is not performed.</p> <p><b>Note:</b></p> <p><b>VAR</b> is considered defined if it is available in the current scope. See the <a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7) variables &lt;#cmake-language-variables&gt; documentation for details on scopes, and the interaction of normal variables and cache entries.</p><p>The results of the search will be stored in a cache entry named <b>&lt;VAR&gt;</b>. Future calls to find_file will inspect this cache entry when specifying the same <b>&lt;VAR&gt;</b>. This optimization ensures successful searches will not be repeated unless the cache entry is <b>unset()</b> &lt;#command:unset&gt;.</p>
<p>If the full path to a file is found the recorded value in cache entry <b>&lt;VAR&gt;</b> will be the result of the search. If nothing is found, the recorded value will be <b>&lt;VAR&gt;-NOTFOUND</b>.</p>
<p>Options include:</p> <dl> 
<dt><b><b>NAMES</b></b></dt> 
<dd>Specify one or more possible names for the full path to a file. <p>When using this to specify names with and without a version suffix, we recommend specifying the unversioned name first so that locally-built packages can be found before those provided by distributions.</p> </dd> 
<dt><b><b>HINTS</b>, <b>PATHS</b></b></dt> 
<dd>Specify directories to search in addition to the default locations. The <b>ENV var</b> sub-option reads paths from a system environment variable. <p>Changed in version 3.24: On <b>Windows</b> platform, it is possible to include registry queries as part of the directories, using a dedicated syntax &lt;#find-using-windows-registry&gt;. Such specifications will be ignored on all other platforms.</p>  </dd> 
<dt><b><b>REGISTRY_VIEW</b></b></dt> 
<dd>Added in version 3.24.  <p>Specify which registry views must be queried. This option is only meaningful on <b>Windows</b> platforms and will be ignored on other ones. When not specified, the <b>TARGET</b> view is used when the <b>CMP0134</b> &lt;#policy:CMP0134&gt; policy is <b>NEW</b>. Refer to <b>CMP0134</b> &lt;#policy:CMP0134&gt; for the default view when the policy is <b>OLD</b>.</p> </dd>
</dl> <dl> 
<dt><b><b>64</b></b></dt> 
<dd>Query the 64-bit registry. On 32-bit Windows, it always returns the string <b>/REGISTRY-NOTFOUND</b>.</dd> 
<dt><b><b>32</b></b></dt> 
<dd>Query the 32-bit registry.</dd> 
<dt><b><b>64_32</b></b></dt> 
<dd>Query both views (<b>64</b> and <b>32</b>) and generate a path for each.</dd> 
<dt><b><b>32_64</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>) and generate a path for each.</dd> 
<dt><b><b>HOST</b></b></dt> 
<dd>Query the registry matching the architecture of the host: <b>64</b> on 64-bit Windows and <b>32</b> on 32-bit Windows.</dd> 
<dt><b><b>TARGET</b></b></dt> 
<dd>Query the registry matching the architecture specified by the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable. If not defined, fall back to <b>HOST</b> view.</dd> 
<dt><b><b>BOTH</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>). The order depends on the following rules: If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is defined, use the following view depending on the content of this variable:</dd>
</dl> <ul> <li><b>8</b>: <b>64_32</b></li> <li><b>4</b>: <b>32_64</b></li>
</ul>
<p>If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is not defined, rely on the architecture of the host:</p> <ul> <li>64-bit: <b>64_32</b></li> <li>32-bit: <b>32</b></li>
</ul>
<dl> 
<dt><b><b>PATH_SUFFIXES</b></b></dt> 
<dd>Specify additional subdirectories to check below each directory location otherwise considered.</dd> 
<dt><b><b>VALIDATOR</b></b></dt> 
<dd>Added in version 3.25.  <p>Specify a <b>function()</b> &lt;#command:function&gt; to be called for each candidate item found (a <b>macro()</b> &lt;#command:macro&gt; cannot be provided, that will result in an error). Two arguments will be passed to the validator function: the name of a result variable, and the absolute path to the candidate item. The item will be accepted and the search will end unless the function sets the value in the result variable to false in the calling scope. The result variable will hold a true value when the validator function is entered.</p> </dd>
</dl> 
<pre>function(my_check validator_result_var item)
  if(NOT item MATCHES ...)
    set(${validator_result_var} FALSE PARENT_SCOPE)
  endif()
endfunction()
find_file (result NAMES ... VALIDATOR my_check)
</pre>
<p>Note that if a cached result is used, the search is skipped and any <b>VALIDATOR</b> is ignored. The cached result is not required to pass the validation function.</p>
<dl> 
<dt><b><b>DOC</b></b></dt> 
<dd>Specify the documentation string for the <b>&lt;VAR&gt;</b> cache entry.</dd> 
<dt><b><b>NO_CACHE</b></b></dt> 
<dd>Added in version 3.21.  <p>The result of the search will be stored in a normal variable rather than a cache entry.</p> <p><b>Note:</b></p> </dd>
</dl> <p>find_file will still check for <b>&lt;VAR&gt;</b> as usual, checking first for a variable, and then a cache entry. If either indicate a previous successful search, the search will not be performed.</p><p><b>Warning:</b></p> <p>This option should be used with caution because it can greatly increase the cost of repeated configure steps.</p><dl> 
<dt><b><b>REQUIRED</b></b></dt> 
<dd>Added in version 3.18.  <p>Stop processing with an error message if nothing is found, otherwise the search will be attempted again the next time find_file is invoked with the same variable.</p> <p>Added in version 4.1: Every find_file command will be treated as <b>REQUIRED</b> when the <b>CMAKE_FIND_REQUIRED</b> &lt;#variable:CMAKE_FIND_REQUIRED&gt; variable is enabled.</p>  </dd> 
<dt><b><b>OPTIONAL</b></b></dt> 
<dd>Added in version 4.1.  <p>Ignore the value of <b>CMAKE_FIND_REQUIRED</b> &lt;#variable:CMAKE_FIND_REQUIRED&gt; and continue without an error message if nothing is found. Incompatible with <b>REQUIRED</b>.</p> </dd>
</dl><p>If <b>NO_DEFAULT_PATH</b> is specified, then no additional paths are added to the search. If <b>NO_DEFAULT_PATH</b> is not specified, the search process is as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If called from within a find module or any other script loaded by a call to <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt;, search prefixes unique to the current package being found. See policy <b>CMP0074</b> &lt;#policy:CMP0074&gt;. <p>Added in version 3.12.</p>  <p>Specifically, search paths specified by the following variables, in order:</p> </dd>
</dl> <dl> 
<dt>a.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>b.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#variable:&lt;PACKAGENAME&gt;_ROOT&gt; CMake variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd> 
<dt>c.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>d.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#envvar:&lt;PACKAGENAME&gt;_ROOT&gt; environment variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd>
</dl>
<p>The package root variables are maintained as a stack, so if called from nested find modules or config packages, root paths from the parent's find module or config package will be searched after paths from the current module or package. In other words, the search order would be <b>&lt;CurrentPackage&gt;_ROOT</b>, <b>ENV{&lt;CurrentPackage&gt;_ROOT}</b>, <b>&lt;ParentPackage&gt;_ROOT</b>, <b>ENV{&lt;ParentPackage&gt;_ROOT}</b>, etc. This can be skipped if <b>NO_PACKAGE_ROOT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; to <b>FALSE</b>.</p> <dl> 
<dt>•</dt> 
<dd><b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;</b> in the <b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable and the <b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable if called from within a find module loaded by <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt;</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>Search paths specified in cmake-specific cache variables. These are intended to be used on the command line with a <b>-DVAR=value</b>. The values are interpreted as semicolon-separated lists &lt;#cmake-language-lists&gt;. This can be skipped if <b>NO_CMAKE_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_INCLUDE_PATH</b> &lt;#variable:CMAKE_INCLUDE_PATH&gt;</li> <li><b>CMAKE_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_FRAMEWORK_PATH&gt;</li>
</ul>
<dl> 
<dt>3.</dt> 
<dd>Search paths specified in cmake-specific environment variables. These are intended to be set in the user's shell configuration, and therefore use the host's native path separator (<b>;</b> on Windows and <b>:</b> on UNIX). This can be skipped if <b>NO_CMAKE_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_PREFIX_PATH</b> &lt;#envvar:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_INCLUDE_PATH</b> &lt;#envvar:CMAKE_INCLUDE_PATH&gt;</li> <li><b>CMAKE_FRAMEWORK_PATH</b> &lt;#envvar:CMAKE_FRAMEWORK_PATH&gt;</li>
</ul>
<dl> 
<dt>4.</dt> 
<dd>Search the paths specified by the <b>HINTS</b> option. These should be paths computed by system introspection, such as a hint provided by the location of another item already found. Hard-coded guesses should be specified with the <b>PATHS</b> option.</dd> 
<dt>5.</dt> 
<dd>Search the standard system environment variables. This can be skipped if <b>NO_SYSTEM_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The directories in <b>INCLUDE</b> and <b>PATH</b>.</dd>
</dl>
<p>On Windows hosts, CMake 3.3 through 3.27 searched additional paths: <b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;/[s]bin</b> in <b>PATH</b>, and <b>&lt;entry&gt;/include</b> for other entries in <b>PATH</b>. This behavior was removed by CMake 3.28.</p>
<dl> 
<dt>6.</dt> 
<dd>Search cmake variables defined in the Platform files for the current system. The searching of <b>CMAKE_INSTALL_PREFIX</b> and <b>CMAKE_STAGING_PREFIX</b> can be skipped if <b>NO_CMAKE_INSTALL_PREFIX</b> is passed or by setting the <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt; to <b>FALSE</b>. All these locations can be skipped if <b>NO_CMAKE_SYSTEM_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;</li> <li><b>CMAKE_SYSTEM_INCLUDE_PATH</b> &lt;#variable:CMAKE_SYSTEM_INCLUDE_PATH&gt;</li> <li><b>CMAKE_SYSTEM_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_SYSTEM_FRAMEWORK_PATH&gt;</li>
</ul>
<p>The platform paths that these variables contain are locations that typically include installed software. An example being <b>/usr/local</b> for UNIX based platforms.</p>
<dl> 
<dt>7.</dt> 
<dd>Search the paths specified by the PATHS option or in the short-hand version of the command. These are typically hard-coded guesses.</dd>
</dl><p>The <b>CMAKE_IGNORE_PATH</b> &lt;#variable:CMAKE_IGNORE_PATH&gt;, <b>CMAKE_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_IGNORE_PREFIX_PATH&gt;, <b>CMAKE_SYSTEM_IGNORE_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PATH&gt; and <b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PREFIX_PATH&gt; variables can also cause some of the above locations to be ignored.</p>
<p>Added in version 3.16: Added <b>CMAKE_FIND_USE_&lt;CATEGORY&gt;_PATH</b> variables to globally disable various search locations.</p>

<p>On macOS the <b>CMAKE_FIND_FRAMEWORK</b> &lt;#variable:CMAKE_FIND_FRAMEWORK&gt; and <b>CMAKE_FIND_APPBUNDLE</b> &lt;#variable:CMAKE_FIND_APPBUNDLE&gt; variables determine the order of preference between Apple-style and unix-style package components.</p>
<p>The CMake variable <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; specifies one or more directories to be prepended to all other search directories. This effectively &quot;re-roots&quot; the entire search under given locations. Paths which are descendants of the <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt; are excluded from this re-rooting, because that variable is always a path on the host system. By default the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; is empty.</p>
<p>The <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable can also be used to specify exactly one directory to use as a prefix. Setting <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; also has other effects. See the documentation for that variable for more.</p>
<p>These variables are especially useful when cross-compiling to point to the root directory of the target environment and CMake will search there too. By default at first the directories listed in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; are searched, then the <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; directory is searched, and then the non-rooted directories will be searched. The default behavior can be adjusted by setting <b>CMAKE_FIND_ROOT_PATH_MODE_INCLUDE</b> &lt;#variable:CMAKE_FIND_ROOT_PATH_MODE_INCLUDE&gt;. This behavior can be manually overridden on a per-call basis using options:</p> <dl> 
<dt><b><b>CMAKE_FIND_ROOT_PATH_BOTH</b></b></dt> 
<dd>Search in the order described above.</dd> 
<dt><b><b>NO_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Do not use the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; variable.</dd> 
<dt><b><b>ONLY_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Search only the re-rooted directories and directories below <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt;.</dd>
</dl><p>The default search order is designed to be most-specific to least-specific for common use cases. Projects may override the order by simply calling the command multiple times and using the <b>NO_*</b> options:</p> 
<pre>find_file (&lt;VAR&gt; NAMES name PATHS &lt;paths&gt;... NO_DEFAULT_PATH)
find_file (&lt;VAR&gt; NAMES name)
</pre>
<p>Once one of the calls succeeds the result variable will be set and stored in the cache so that no call will search again.</p> <h3>find_library</h3>
<p>A short-hand signature is:</p> 
<pre>find_library (&lt;VAR&gt; &lt;name&gt; [&lt;path&gt;...])
</pre>
<p>The general signature is:</p> 
<pre>find_library (
          &lt;VAR&gt;
          {&lt;name&gt; | NAMES &lt;name&gt;... [NAMES_PER_DIR]}
          [HINTS {&lt;path&gt; | ENV &lt;var&gt;}...]
          [PATHS {&lt;path&gt; | ENV &lt;var&gt;}...]
          [REGISTRY_VIEW {64|32|64_32|32_64|HOST|TARGET|BOTH}]
          [PATH_SUFFIXES &lt;suffix&gt;...]
          [VALIDATOR &lt;function&gt;]
          [DOC &quot;cache documentation string&quot;]
          [NO_CACHE]
          [REQUIRED|OPTIONAL]
          [NO_DEFAULT_PATH]
          [NO_PACKAGE_ROOT_PATH]
          [NO_CMAKE_PATH]
          [NO_CMAKE_ENVIRONMENT_PATH]
          [NO_SYSTEM_ENVIRONMENT_PATH]
          [NO_CMAKE_SYSTEM_PATH]
          [NO_CMAKE_INSTALL_PREFIX]
          [CMAKE_FIND_ROOT_PATH_BOTH |
           ONLY_CMAKE_FIND_ROOT_PATH |
           NO_CMAKE_FIND_ROOT_PATH]
         )
</pre>
<p>This command is used to find a library.</p>
<p>Prior to searching, find_library checks if variable <b>&lt;VAR&gt;</b> is defined. If the variable is not defined, the search will be performed. If the variable is defined and its value is <b>NOTFOUND</b>, or ends in <b>-NOTFOUND</b>, the search will be performed. If the variable contains any other value the search is not performed.</p> <p><b>Note:</b></p> <p><b>VAR</b> is considered defined if it is available in the current scope. See the <a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7) variables &lt;#cmake-language-variables&gt; documentation for details on scopes, and the interaction of normal variables and cache entries.</p><p>The results of the search will be stored in a cache entry named <b>&lt;VAR&gt;</b>. Future calls to find_library will inspect this cache entry when specifying the same <b>&lt;VAR&gt;</b>. This optimization ensures successful searches will not be repeated unless the cache entry is <b>unset()</b> &lt;#command:unset&gt;.</p>
<p>If the library is found the recorded value in cache entry <b>&lt;VAR&gt;</b> will be the result of the search. If nothing is found, the recorded value will be <b>&lt;VAR&gt;-NOTFOUND</b>.</p>
<p>Options include:</p> <dl> 
<dt><b><b>NAMES</b></b></dt> 
<dd>Specify one or more possible names for the library. <p>When using this to specify names with and without a version suffix, we recommend specifying the unversioned name first so that locally-built packages can be found before those provided by distributions.</p> </dd> 
<dt><b><b>HINTS</b>, <b>PATHS</b></b></dt> 
<dd>Specify directories to search in addition to the default locations. The <b>ENV var</b> sub-option reads paths from a system environment variable. <p>Changed in version 3.24: On <b>Windows</b> platform, it is possible to include registry queries as part of the directories, using a dedicated syntax &lt;#find-using-windows-registry&gt;. Such specifications will be ignored on all other platforms.</p>  </dd> 
<dt><b><b>REGISTRY_VIEW</b></b></dt> 
<dd>Added in version 3.24.  <p>Specify which registry views must be queried. This option is only meaningful on <b>Windows</b> platforms and will be ignored on other ones. When not specified, the <b>TARGET</b> view is used when the <b>CMP0134</b> &lt;#policy:CMP0134&gt; policy is <b>NEW</b>. Refer to <b>CMP0134</b> &lt;#policy:CMP0134&gt; for the default view when the policy is <b>OLD</b>.</p> </dd>
</dl> <dl> 
<dt><b><b>64</b></b></dt> 
<dd>Query the 64-bit registry. On 32-bit Windows, it always returns the string <b>/REGISTRY-NOTFOUND</b>.</dd> 
<dt><b><b>32</b></b></dt> 
<dd>Query the 32-bit registry.</dd> 
<dt><b><b>64_32</b></b></dt> 
<dd>Query both views (<b>64</b> and <b>32</b>) and generate a path for each.</dd> 
<dt><b><b>32_64</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>) and generate a path for each.</dd> 
<dt><b><b>HOST</b></b></dt> 
<dd>Query the registry matching the architecture of the host: <b>64</b> on 64-bit Windows and <b>32</b> on 32-bit Windows.</dd> 
<dt><b><b>TARGET</b></b></dt> 
<dd>Query the registry matching the architecture specified by the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable. If not defined, fall back to <b>HOST</b> view.</dd> 
<dt><b><b>BOTH</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>). The order depends on the following rules: If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is defined, use the following view depending on the content of this variable:</dd>
</dl> <ul> <li><b>8</b>: <b>64_32</b></li> <li><b>4</b>: <b>32_64</b></li>
</ul>
<p>If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is not defined, rely on the architecture of the host:</p> <ul> <li>64-bit: <b>64_32</b></li> <li>32-bit: <b>32</b></li>
</ul>
<dl> 
<dt><b><b>PATH_SUFFIXES</b></b></dt> 
<dd>Specify additional subdirectories to check below each directory location otherwise considered.</dd> 
<dt><b><b>VALIDATOR</b></b></dt> 
<dd>Added in version 3.25.  <p>Specify a <b>function()</b> &lt;#command:function&gt; to be called for each candidate item found (a <b>macro()</b> &lt;#command:macro&gt; cannot be provided, that will result in an error). Two arguments will be passed to the validator function: the name of a result variable, and the absolute path to the candidate item. The item will be accepted and the search will end unless the function sets the value in the result variable to false in the calling scope. The result variable will hold a true value when the validator function is entered.</p> </dd>
</dl> 
<pre>function(my_check validator_result_var item)
  if(NOT item MATCHES ...)
    set(${validator_result_var} FALSE PARENT_SCOPE)
  endif()
endfunction()
find_library (result NAMES ... VALIDATOR my_check)
</pre>
<p>Note that if a cached result is used, the search is skipped and any <b>VALIDATOR</b> is ignored. The cached result is not required to pass the validation function.</p>
<dl> 
<dt><b><b>DOC</b></b></dt> 
<dd>Specify the documentation string for the <b>&lt;VAR&gt;</b> cache entry.</dd> 
<dt><b><b>NO_CACHE</b></b></dt> 
<dd>Added in version 3.21.  <p>The result of the search will be stored in a normal variable rather than a cache entry.</p> <p><b>Note:</b></p> </dd>
</dl> <p>find_library will still check for <b>&lt;VAR&gt;</b> as usual, checking first for a variable, and then a cache entry. If either indicate a previous successful search, the search will not be performed.</p><p><b>Warning:</b></p> <p>This option should be used with caution because it can greatly increase the cost of repeated configure steps.</p><dl> 
<dt><b><b>REQUIRED</b></b></dt> 
<dd>Added in version 3.18.  <p>Stop processing with an error message if nothing is found, otherwise the search will be attempted again the next time find_library is invoked with the same variable.</p> <p>Added in version 4.1: Every find_library command will be treated as <b>REQUIRED</b> when the <b>CMAKE_FIND_REQUIRED</b> &lt;#variable:CMAKE_FIND_REQUIRED&gt; variable is enabled.</p>  </dd> 
<dt><b><b>OPTIONAL</b></b></dt> 
<dd>Added in version 4.1.  <p>Ignore the value of <b>CMAKE_FIND_REQUIRED</b> &lt;#variable:CMAKE_FIND_REQUIRED&gt; and continue without an error message if nothing is found. Incompatible with <b>REQUIRED</b>.</p> </dd>
</dl><p>If <b>NO_DEFAULT_PATH</b> is specified, then no additional paths are added to the search. If <b>NO_DEFAULT_PATH</b> is not specified, the search process is as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If called from within a find module or any other script loaded by a call to <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt;, search prefixes unique to the current package being found. See policy <b>CMP0074</b> &lt;#policy:CMP0074&gt;. <p>Added in version 3.12.</p>  <p>Specifically, search paths specified by the following variables, in order:</p> </dd>
</dl> <dl> 
<dt>a.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>b.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#variable:&lt;PACKAGENAME&gt;_ROOT&gt; CMake variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd> 
<dt>c.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>d.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#envvar:&lt;PACKAGENAME&gt;_ROOT&gt; environment variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd>
</dl>
<p>The package root variables are maintained as a stack, so if called from nested find modules or config packages, root paths from the parent's find module or config package will be searched after paths from the current module or package. In other words, the search order would be <b>&lt;CurrentPackage&gt;_ROOT</b>, <b>ENV{&lt;CurrentPackage&gt;_ROOT}</b>, <b>&lt;ParentPackage&gt;_ROOT</b>, <b>ENV{&lt;ParentPackage&gt;_ROOT}</b>, etc. This can be skipped if <b>NO_PACKAGE_ROOT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; to <b>FALSE</b>.</p> <dl> 
<dt>•</dt> 
<dd><b>&lt;prefix&gt;/lib/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/lib</b> for each <b>&lt;prefix&gt;</b> in the <b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable and the <b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable if called from within a find module loaded by <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt;</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>Search paths specified in cmake-specific cache variables. These are intended to be used on the command line with a <b>-DVAR=value</b>. The values are interpreted as semicolon-separated lists &lt;#cmake-language-lists&gt;. This can be skipped if <b>NO_CMAKE_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/lib/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/lib</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_LIBRARY_PATH</b> &lt;#variable:CMAKE_LIBRARY_PATH&gt;</li> <li><b>CMAKE_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_FRAMEWORK_PATH&gt;</li>
</ul>
<dl> 
<dt>3.</dt> 
<dd>Search paths specified in cmake-specific environment variables. These are intended to be set in the user's shell configuration, and therefore use the host's native path separator (<b>;</b> on Windows and <b>:</b> on UNIX). This can be skipped if <b>NO_CMAKE_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/lib/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/lib</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_PREFIX_PATH</b> &lt;#envvar:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_LIBRARY_PATH</b> &lt;#envvar:CMAKE_LIBRARY_PATH&gt;</li> <li><b>CMAKE_FRAMEWORK_PATH</b> &lt;#envvar:CMAKE_FRAMEWORK_PATH&gt;</li>
</ul>
<dl> 
<dt>4.</dt> 
<dd>Search the paths specified by the <b>HINTS</b> option. These should be paths computed by system introspection, such as a hint provided by the location of another item already found. Hard-coded guesses should be specified with the <b>PATHS</b> option.</dd> 
<dt>5.</dt> 
<dd>Search the standard system environment variables. This can be skipped if <b>NO_SYSTEM_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The directories in <b>LIB</b> and <b>PATH</b>.</dd>
</dl>
<p>On Windows hosts, CMake 3.3 through 3.27 searched additional paths: <b>&lt;prefix&gt;/lib/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/lib</b> for each <b>&lt;prefix&gt;/[s]bin</b> in <b>PATH</b>, and <b>&lt;entry&gt;/lib</b> for other entries in <b>PATH</b>. This behavior was removed by CMake 3.28.</p>
<dl> 
<dt>6.</dt> 
<dd>Search cmake variables defined in the Platform files for the current system. The searching of <b>CMAKE_INSTALL_PREFIX</b> and <b>CMAKE_STAGING_PREFIX</b> can be skipped if <b>NO_CMAKE_INSTALL_PREFIX</b> is passed or by setting the <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt; to <b>FALSE</b>. All these locations can be skipped if <b>NO_CMAKE_SYSTEM_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/lib/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/lib</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;</li> <li><b>CMAKE_SYSTEM_LIBRARY_PATH</b> &lt;#variable:CMAKE_SYSTEM_LIBRARY_PATH&gt;</li> <li><b>CMAKE_SYSTEM_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_SYSTEM_FRAMEWORK_PATH&gt;</li>
</ul>
<p>The platform paths that these variables contain are locations that typically include installed software. An example being <b>/usr/local</b> for UNIX based platforms.</p>
<dl> 
<dt>7.</dt> 
<dd>Search the paths specified by the PATHS option or in the short-hand version of the command. These are typically hard-coded guesses.</dd>
</dl><p>The <b>CMAKE_IGNORE_PATH</b> &lt;#variable:CMAKE_IGNORE_PATH&gt;, <b>CMAKE_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_IGNORE_PREFIX_PATH&gt;, <b>CMAKE_SYSTEM_IGNORE_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PATH&gt; and <b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PREFIX_PATH&gt; variables can also cause some of the above locations to be ignored.</p>
<p>Added in version 3.16: Added <b>CMAKE_FIND_USE_&lt;CATEGORY&gt;_PATH</b> variables to globally disable various search locations.</p>

<p>On macOS the <b>CMAKE_FIND_FRAMEWORK</b> &lt;#variable:CMAKE_FIND_FRAMEWORK&gt; and <b>CMAKE_FIND_APPBUNDLE</b> &lt;#variable:CMAKE_FIND_APPBUNDLE&gt; variables determine the order of preference between Apple-style and unix-style package components.</p>
<p>The CMake variable <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; specifies one or more directories to be prepended to all other search directories. This effectively &quot;re-roots&quot; the entire search under given locations. Paths which are descendants of the <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt; are excluded from this re-rooting, because that variable is always a path on the host system. By default the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; is empty.</p>
<p>The <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable can also be used to specify exactly one directory to use as a prefix. Setting <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; also has other effects. See the documentation for that variable for more.</p>
<p>These variables are especially useful when cross-compiling to point to the root directory of the target environment and CMake will search there too. By default at first the directories listed in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; are searched, then the <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; directory is searched, and then the non-rooted directories will be searched. The default behavior can be adjusted by setting <b>CMAKE_FIND_ROOT_PATH_MODE_LIBRARY</b> &lt;#variable:CMAKE_FIND_ROOT_PATH_MODE_LIBRARY&gt;. This behavior can be manually overridden on a per-call basis using options:</p> <dl> 
<dt><b><b>CMAKE_FIND_ROOT_PATH_BOTH</b></b></dt> 
<dd>Search in the order described above.</dd> 
<dt><b><b>NO_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Do not use the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; variable.</dd> 
<dt><b><b>ONLY_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Search only the re-rooted directories and directories below <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt;.</dd>
</dl><p>The default search order is designed to be most-specific to least-specific for common use cases. Projects may override the order by simply calling the command multiple times and using the <b>NO_*</b> options:</p> 
<pre>find_library (&lt;VAR&gt; NAMES name PATHS &lt;paths&gt;... NO_DEFAULT_PATH)
find_library (&lt;VAR&gt; NAMES name)
</pre>
<p>Once one of the calls succeeds the result variable will be set and stored in the cache so that no call will search again.</p>
<p>When more than one value is given to the <b>NAMES</b> option this command by default will consider one name at a time and search every directory for it. The <b>NAMES_PER_DIR</b> option tells this command to consider one directory at a time and search for all names in it.</p>
<p>Each library name given to the <b>NAMES</b> option is first considered as is, if it contains a library suffix, and then considered with platform-specific prefixes (e.g. <b>lib</b>) and suffixes (e.g. <b>.so</b>), as defined by the variables <b>CMAKE_FIND_LIBRARY_PREFIXES</b> &lt;#variable:CMAKE_FIND_LIBRARY_PREFIXES&gt; and <b>CMAKE_FIND_LIBRARY_SUFFIXES</b> &lt;#variable:CMAKE_FIND_LIBRARY_SUFFIXES&gt;. Therefore one may specify library file names such as <b>libfoo.a</b> directly. This can be used to locate static libraries on UNIX-like systems.</p>
<p>If the library found is a framework, then <b>&lt;VAR&gt;</b> will be set to the full path to the framework <b>&lt;fullPath&gt;/A.framework</b>. When a full path to a framework is used as a library, CMake will use a <b>-framework A</b>, and a <b>-F&lt;fullPath&gt;</b> to link the framework to the target.</p>
<p>Added in version 3.28: The library found can now be a <b>.xcframework</b> folder.</p>

<p>If the <b>CMAKE_FIND_LIBRARY_CUSTOM_LIB_SUFFIX</b> &lt;#variable:CMAKE_FIND_LIBRARY_CUSTOM_LIB_SUFFIX&gt; variable is set all search paths will be tested as normal, with the suffix appended, and with all matches of <b>lib/</b> replaced with <b>lib${CMAKE_FIND_LIBRARY_CUSTOM_LIB_SUFFIX}/</b>. This variable overrides the <b>FIND_LIBRARY_USE_LIB32_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIB32_PATHS&gt;, <b>FIND_LIBRARY_USE_LIBX32_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIBX32_PATHS&gt;, and <b>FIND_LIBRARY_USE_LIB64_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIB64_PATHS&gt; global properties.</p>
<p>If the <b>FIND_LIBRARY_USE_LIB32_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIB32_PATHS&gt; global property is set all search paths will be tested as normal, with <b>32/</b> appended, and with all matches of <b>lib/</b> replaced with <b>lib32/</b>. This property is automatically set for the platforms that are known to need it if at least one of the languages supported by the <b>project()</b> &lt;#command:project&gt; command is enabled.</p>
<p>If the <b>FIND_LIBRARY_USE_LIBX32_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIBX32_PATHS&gt; global property is set all search paths will be tested as normal, with <b>x32/</b> appended, and with all matches of <b>lib/</b> replaced with <b>libx32/</b>. This property is automatically set for the platforms that are known to need it if at least one of the languages supported by the <b>project()</b> &lt;#command:project&gt; command is enabled.</p>
<p>If the <b>FIND_LIBRARY_USE_LIB64_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIB64_PATHS&gt; global property is set all search paths will be tested as normal, with <b>64/</b> appended, and with all matches of <b>lib/</b> replaced with <b>lib64/</b>. This property is automatically set for the platforms that are known to need it if at least one of the languages supported by the <b>project()</b> &lt;#command:project&gt; command is enabled.</p> <h3>find_package</h3>
<p><b>Note:</b></p> <p>The <b>Using Dependencies Guide</b> &lt;#guide:Using Dependencies Guide&gt; provides a high-level introduction to this general topic. It provides a broader overview of where the <b>find_package()</b> command fits into the bigger picture, including its relationship to the <b>FetchContent</b> &lt;#module:FetchContent&gt; module. The guide is recommended pre-reading before moving on to the details below.</p><p>Find a package (usually provided by something external to the project), and load its package-specific details. Calls to this command can also be intercepted by dependency providers &lt;#dependency-providers&gt;.</p> <h3>Typical Usage</h3>
<p>Most calls to <b>find_package()</b> typically have the following form:</p> 
<pre>find_package(&lt;PackageName&gt; [&lt;version&gt;] [REQUIRED] [COMPONENTS &lt;components&gt;...])
</pre>
<p>The <b>&lt;PackageName&gt;</b> is the only mandatory argument. The <b>&lt;version&gt;</b> is often omitted, and <b>REQUIRED</b> should be given if the project cannot be configured successfully without the package. Some more complicated packages support components which can be selected with the <b>COMPONENTS</b> keyword, but most packages don't have that level of complexity.</p>
<p>The above is a reduced form of the basic signature. Where possible, projects should find packages using this form. This reduces complexity and maximizes the ways in which the package can be found or provided.</p>
<p>Understanding the basic signature should be enough for general usage of <b>find_package()</b>. Project maintainers who intend to provide a package configuration file should understand the bigger picture, as explained in Full Signature and all subsequent sections on this page.</p> <h3>Search Modes</h3>
<p>The command has a few modes by which it searches for packages:</p> <dl> 
<dt><b>Module mode</b></dt> 
<dd>In this mode, CMake searches for a file called <b>Find&lt;PackageName&gt;.cmake</b>, looking first in the locations listed in the <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt;, then among the Find Modules &lt;#find-modules&gt; provided by the CMake installation. If the file is found, it is read and processed by CMake. It is responsible for finding the package, checking the version, and producing any needed messages. Some Find modules provide limited or no support for versioning; check the Find module's documentation. <p>The <b>Find&lt;PackageName&gt;.cmake</b> file is not typically provided by the package itself. Rather, it is normally provided by something external to the package, such as the operating system, CMake itself, or even the project from which the <b>find_package()</b> command was called. Being externally provided, Find Modules &lt;#find-modules&gt; tend to be heuristic in nature and are susceptible to becoming out-of-date. They typically search for certain libraries, files and other package artifacts.</p> <p>Module mode is only supported by the basic command signature.</p> </dd>
</dl><dl> 
<dt><b>Config mode</b></dt> 
<dd>In this mode, CMake searches for a file matching any of:</dd>
</dl> <ul> <li><b>&lt;PackageName&gt;.cps</b></li> <li><b>&lt;lowercasePackageName&gt;.cps</b></li> <li><b>&lt;lowercasePackageName&gt;-config.cmake</b></li> <li><b>&lt;PackageName&gt;Config.cmake</b></li>
</ul>
<p>If one of the latter two is found, CMake will also look respectively, for <b>&lt;lowercasePackageName&gt;-config-version.cmake</b> or <b>&lt;PackageName&gt;ConfigVersion.cmake</b> if version details were specified (see Config Mode Version Selection for an explanation of how these separate version files are used). The latter two options are CMake-script package descriptions. The first two are Common Package Specification &lt;https://cps-org.github.io/cps/&gt; (CPS) package descriptions, which are more portable and include version information in the 'base' file. Aside from any explicitly noted exceptions, any references to &quot;config files&quot;, &quot;config mode&quot;, &quot;package configuration files&quot;, and so forth refer equally to both CPS and CMake-script files.</p>
<p><b>Note:</b></p> <p>Search is implemented in a manner that will tend to prefer Common Package Specification files over CMake-script config files in most cases. Specifying <b>CONFIGS</b> suppresses consideration of CPS files.</p><p>In config mode, the command can be given a list of names to search for as package names. The locations where CMake searches for the config and version files is considerably more complicated than for Module mode (see Config Mode Search Procedure).</p>
<p>The config and version files are typically installed as part of the package, so they tend to be more reliable than Find modules. They usually contain direct knowledge of the package contents, so no searching or heuristics are needed within the config or version files themselves.</p>
<p>Config mode is supported by both the basic and full command signatures.</p>
<dl> 
<dt><b>FetchContent redirection mode</b></dt> 
<dd>Added in version 3.24: A call to <b>find_package()</b> can be redirected internally to a package provided by the <b>FetchContent</b> &lt;#module:FetchContent&gt; module. To the caller, the behavior will appear similar to Config mode, except that the search logic is by-passed and the component information is not used. See <b>FetchContent_Declare()</b> &lt;#command:fetchcontent_declare&gt; and <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt; for further details.  </dd>
</dl><p>When not redirected to a package provided by <b>FetchContent</b> &lt;#module:FetchContent&gt;, the command arguments determine whether Module or Config mode is used. When the basic signature is used, the command searches in Module mode first. If the package is not found, the search falls back to Config mode. A user may set the <b>CMAKE_FIND_PACKAGE_PREFER_CONFIG</b> &lt;#variable:CMAKE_FIND_PACKAGE_PREFER_CONFIG&gt; variable to true to reverse the priority and direct CMake to search using Config mode first before falling back to Module mode. The basic signature can also be forced to use only Module mode with a <b>MODULE</b> keyword. If the full signature is used, the command only searches in Config mode.</p> <h3>Basic Signature</h3> 
<pre>find_package(&lt;PackageName&gt; [&lt;version&gt;] [EXACT] [QUIET] [MODULE]
             [REQUIRED|OPTIONAL] [[COMPONENTS] &lt;component&gt;...]
             [OPTIONAL_COMPONENTS &lt;component&gt;...]
             [REGISTRY_VIEW {64|32|64_32|32_64|HOST|TARGET|BOTH}]
             [GLOBAL]
             [NO_POLICY_SCOPE]
             [BYPASS_PROVIDER]
             [UNWIND_INCLUDE])
</pre>
<p>The basic signature is supported by both Module and Config modes. The <b>MODULE</b> keyword implies that only Module mode can be used to find the package, with no fallback to Config mode.</p>
<p>Regardless of the mode used, a <b>&lt;PackageName&gt;_FOUND</b> variable will be set to indicate whether the package was found. When the package is found, package-specific information may be provided through other variables and Imported Targets &lt;#imported-targets&gt; documented by the package itself. The <b>QUIET</b> option disables informational messages, including those indicating that the package cannot be found if it is not <b>REQUIRED</b>. The <b>REQUIRED</b> option stops processing with an error message if the package cannot be found.</p>
<p>A package-specific list of required components may be listed after the <b>COMPONENTS</b> keyword. If any of these components are not able to be satisfied, the package overall is considered to be not found. If the <b>REQUIRED</b> option is also present, this is treated as a fatal error, otherwise execution still continues. As a form of shorthand, if the <b>REQUIRED</b> option is present, the <b>COMPONENTS</b> keyword can be omitted and the required components can be listed directly after <b>REQUIRED</b>.</p>
<p>The <b>CMAKE_FIND_REQUIRED</b> &lt;#variable:CMAKE_FIND_REQUIRED&gt; variable can be enabled to make this call <b>REQUIRED</b> by default. This behavior can be overridden by providing the <b>OPTIONAL</b> keyword. As with the <b>REQUIRED</b> option, a list of components can be listed directly after <b>OPTIONAL</b>, which is equivalent to listing them after the <b>COMPONENTS</b> keyword. When the <b>OPTIONAL</b> keyword is given, the warning output when a package is not found is suppressed.</p>
<p>Additional optional components may be listed after <b>OPTIONAL_COMPONENTS</b>. If these cannot be satisfied, the package overall can still be considered found, as long as all required components are satisfied.</p>
<p>The set of available components and their meaning are defined by the target package:</p> <ul> <li>For CMake-script package configuration files, it is formally up to the target package how to interpret the component information given to it, but it should follow the expectations stated above. For calls where no components are specified, there is no single expected behavior and target packages should clearly define what occurs in such cases. Common arrangements include assuming it should find all components, no components or some well-defined subset of the available components.</li> <li>Common Package Specification packages consist of a root configuration file and zero or more appendices, each of which provide components and may have dependencies. CMake always attempts to load the root configuration file. Appendices are only loaded if their dependencies can be satisfied, and if they either provide requested components, or if no components were requested. If the dependencies of an appendix providing a required component cannot be satisfied, the package is considered not found. Otherwise, that appendix is ignored.</li>
</ul><p>Added in version 3.24: The <b>REGISTRY_VIEW</b> keyword specifies which registry views should be queried. This keyword is only meaningful on <b>Windows</b> platforms and will be ignored on all others. Formally, it is up to the target package how to interpret the registry view information given to it.</p>

<p>Added in version 3.24: Specifying the <b>GLOBAL</b> keyword will promote all imported targets to a global scope in the importing project. Alternatively, this functionality can be enabled by setting the <b>CMAKE_FIND_PACKAGE_TARGETS_GLOBAL</b> &lt;#variable:CMAKE_FIND_PACKAGE_TARGETS_GLOBAL&gt; variable.</p>

<p>The <b>&lt;version&gt;</b> argument requests a version with which the package found should be compatible. There are two possible forms in which it may be specified:</p> <ul> <li>A single version with the format <b>major[.minor[.patch[.tweak]]]</b>, where each component is a numeric value.</li> <li>A version range with the format <b>versionMin...[&lt;]versionMax</b> where <b>versionMin</b> and <b>versionMax</b> have the same format and constraints on components being integers as the single version. By default, both end points are included. By specifying <b>&lt;</b>, the upper end point will be excluded. Version ranges are only supported with CMake 3.19 or later.</li>
</ul><p><b>Note:</b></p> <p>With the exception of CPS packages, version support is currently provided only on a package-by-package basis. When a version range is specified but the package is only designed to expect a single version, the package will ignore the upper end point of the range and only take the single version at the lower end of the range into account. Non-CPS packages that do support version ranges do so in a manner that is determined by the individual package. See the Version Selection section below for details and important caveats.</p><p>The <b>EXACT</b> option requests that the version be matched exactly. This option is incompatible with the specification of a version range.</p>
<p>If no <b>&lt;version&gt;</b> and/or component list is given to a recursive invocation inside a find-module, the corresponding arguments are forwarded automatically from the outer call (including the <b>EXACT</b> flag for <b>&lt;version&gt;</b>).</p>
<p>See the <b>cmake_policy()</b> &lt;#command:cmake_policy&gt; command documentation for discussion of the <b>NO_POLICY_SCOPE</b> option.</p>
<p>Added in version 3.24: The <b>BYPASS_PROVIDER</b> keyword is only allowed when <b>find_package()</b> is being called by a dependency provider &lt;#dependency-providers&gt;. It can be used by providers to call the built-in <b>find_package()</b> implementation directly and prevent that call from being re-routed back to itself. Future versions of CMake may detect attempts to use this keyword from places other than a dependency provider and halt with a fatal error.</p>

<p>Added in version 4.2: The <b>UNWIND_INCLUDE</b> keyword is only allowed when <b>find_package()</b> is being called within a parent call to <b>find_package()</b>. When a call to <b>find_package(UNWIND_INCLUDE)</b> fails to find the desired package, it begins an &quot;unwind&quot; state. In this state further calls to <b>find_package()</b> and <b>include()</b> &lt;#command:include&gt; are forbidden, and all parent <b>include()</b> &lt;#command:include&gt; commands will immediately invoke <b>return()</b> &lt;#command:return&gt; when their scope is reached. This &quot;unwinding&quot; will continue until the parent <b>find_package()</b> is returned to.</p>
<p><b>UNWIND_INCLUDE</b> is only intended to be used by calls to <b>find_package()</b> generated by <b>install(EXPORT_PACKAGE_DEPENDENCIES)</b> &lt;#command:install&gt;, but may be useful to those who wish to manually manage their dependencies in a similar manner.</p>
 <h3>Full Signature</h3> 
<pre>find_package(&lt;PackageName&gt; [version] [EXACT] [QUIET]
             [REQUIRED|OPTIONAL] [[COMPONENTS] &lt;component&gt;...]
             [OPTIONAL_COMPONENTS &lt;component&gt;...]
             [CONFIG|NO_MODULE]
             [GLOBAL]
             [NO_POLICY_SCOPE]
             [BYPASS_PROVIDER]
             [NAMES &lt;name&gt;...]
             [CONFIGS &lt;config&gt;...]
             [HINTS &lt;path&gt;...]
             [PATHS &lt;path&gt;...]
             [REGISTRY_VIEW {64|32|64_32|32_64|HOST|TARGET|BOTH}]
             [PATH_SUFFIXES &lt;suffix&gt;...]
             [NO_DEFAULT_PATH]
             [NO_PACKAGE_ROOT_PATH]
             [NO_CMAKE_PATH]
             [NO_CMAKE_ENVIRONMENT_PATH]
             [NO_SYSTEM_ENVIRONMENT_PATH]
             [NO_CMAKE_PACKAGE_REGISTRY]
             [NO_CMAKE_BUILDS_PATH] # Deprecated; does nothing.
             [NO_CMAKE_SYSTEM_PATH]
             [NO_CMAKE_INSTALL_PREFIX]
             [NO_CMAKE_SYSTEM_PACKAGE_REGISTRY]
             [CMAKE_FIND_ROOT_PATH_BOTH |
              ONLY_CMAKE_FIND_ROOT_PATH |
              NO_CMAKE_FIND_ROOT_PATH])
</pre>
<p>The <b>CONFIG</b> option, the synonymous <b>NO_MODULE</b> option, or the use of options not specified in the basic signature all enforce pure Config mode. In pure Config mode, the command skips Module mode search and proceeds at once with Config mode search.</p>
<p>Config mode search attempts to locate a configuration file provided by the package to be found. A cache entry called <b>&lt;PackageName&gt;_DIR</b> is created to hold the directory containing the file. By default, the command searches for a package with the name <b>&lt;PackageName&gt;</b>. If the <b>NAMES</b> option is given, the names following it are used instead of <b>&lt;PackageName&gt;</b>. The names are also considered when determining whether to redirect the call to a package provided by <b>FetchContent</b> &lt;#module:FetchContent&gt;.</p>
<p>The command searches for a file whose name, for each package name specified, matches any of:</p> <ul> <li><b>&lt;PackageName&gt;Config.cmake</b></li> <li><b>&lt;lowercasePackageName&gt;-config.cmake</b></li> <li><b>&lt;PackageName&gt;.cps</b></li> <li><b>&lt;lowercasePackageName&gt;.cps</b></li>
</ul><p>A replacement set of possible configuration file names may be given using the <b>CONFIGS</b> option. The Config Mode Search Procedure is specified below. Once found, any version constraint is checked, and if satisfied, the configuration file is read and processed by CMake. Since the file is provided by the package it already knows the location of package contents. The full path to the configuration file is stored in the CMake variable <b>&lt;PackageName&gt;_CONFIG</b>.</p>
<p><b>Note:</b></p> <p>Because CPS files are not permitted to have names that do <i>not</i> match the package name, specifying <b>CONFIGS</b> will suppress searcing for CPS files.</p><p>All configuration files which have been considered by CMake while searching for the package with an appropriate version are stored in the <b>&lt;PackageName&gt;_CONSIDERED_CONFIGS</b> variable, and the associated versions in the <b>&lt;PackageName&gt;_CONSIDERED_VERSIONS</b> variable.</p>
<p>If the package configuration file cannot be found, CMake will generate an error describing the problem unless the <b>QUIET</b> argument is specified. If <b>REQUIRED</b> is specified and the package is not found, a fatal error is generated and the configure step stops executing. If <b>&lt;PackageName&gt;_DIR</b> has been set to a directory not containing a configuration file, or if the requested version is not compatible with the package found in that directory (see Config Mode Version Selection), CMake will ignore it and search from scratch.</p>
<p>Package maintainers providing package configuration files are encouraged to name and install them such that the Config Mode Search Procedure outlined below will find them without requiring use of additional options.</p> <h3>Config Mode Search Procedure</h3>
<p><b>Note:</b></p> <p>When Config mode is used, this search procedure is applied regardless of whether the full or basic signature was given.</p><p>Added in version 3.24: All calls to <b>find_package()</b> (even in Module mode) first look for a config package file in the <b>CMAKE_FIND_PACKAGE_REDIRECTS_DIR</b> &lt;#variable:CMAKE_FIND_PACKAGE_REDIRECTS_DIR&gt; directory. The <b>FetchContent</b> &lt;#module:FetchContent&gt; module, or even the project itself, may write files to that location to redirect <b>find_package()</b> calls to content already provided by the project. If no config package file is found in that location, the search proceeds with the logic described below.</p>

<p>CMake constructs a set of possible installation prefixes for the package. Under each prefix several directories are searched for a configuration file. The tables below show the directories searched. Each entry is meant for installation trees following Windows (<b>W</b>), UNIX (<b>U</b>), or Apple (<b>A</b>) conventions:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Entry</td> <td>Convention</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;/cps/</b> [2]</td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;/*/cps/</b> [2]</td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/cps/&lt;name&gt;/</b> [2]</td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/cps/&lt;name&gt;/*/</b> [2]</td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/cps/</b> [2]</td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/</b></td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/(cmake|CMake)/</b></td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;*/</b></td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;*/(cmake|CMake)/</b></td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;*/(cmake|CMake)/&lt;name&gt;*/</b> [1]</td> <td>W</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/(lib/&lt;arch&gt;|lib*|share)/cps/&lt;name&gt;/</b> [2]</td> <td>U</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/(lib/&lt;arch&gt;|lib*|share)/cps/&lt;name&gt;/*/</b> [2]</td> <td>U</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/(lib/&lt;arch&gt;|lib*|share)/cps/</b> [2]</td> <td>U</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/(lib/&lt;arch&gt;|lib*|share)/cmake/&lt;name&gt;*/</b></td> <td>U</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/(lib/&lt;arch&gt;|lib*|share)/&lt;name&gt;*/</b></td> <td>U</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/(lib/&lt;arch&gt;|lib*|share)/&lt;name&gt;*/(cmake|CMake)/</b></td> <td>U</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;*/(lib/&lt;arch&gt;|lib*|share)/cmake/&lt;name&gt;*/</b></td> <td>W/U</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;*/(lib/&lt;arch&gt;|lib*|share)/&lt;name&gt;*/</b></td> <td>W/U</td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;*/(lib/&lt;arch&gt;|lib*|share)/&lt;name&gt;*/(cmake|CMake)/</b></td> <td>W/U</td> </tr>
</table>
<dl> 
<dt>[1]</dt> 
<dd>Added in version 3.25.  </dd> 
<dt>[2]</dt> 
<dd>Added in version 4.3.  <p>On systems supporting macOS <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; and <b>BUNDLE</b> &lt;#prop_tgt:BUNDLE&gt;, the following directories are searched for Frameworks or Application Bundles containing a configuration file:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Entry</td> <td>Convention</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;.framework/Versions/*/Resources/CPS/</b> [3]</td> <td>A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;.framework/Resources/CPS/</b> [3]</td> <td>A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;.framework/Resources/</b></td> <td>A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;.framework/Resources/CMake/</b></td> <td>A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;.framework/Versions/*/Resources/</b></td> <td>A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;.framework/Versions/*/Resources/CMake/</b></td> <td>A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;.app/Contents/Resources/CPS/</b> [3]</td> <td>A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;.app/Contents/Resources/</b></td> <td>A</td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;prefix&gt;/&lt;name&gt;.app/Contents/Resources/CMake/</b></td> <td>A</td> </tr> </table> </dd> 
<dt>[3]</dt> 
<dd>Added in version 4.3.  <p>When searching the above paths, <b>find_package</b> will only look for <b>.cps</b> files in search paths which contain <b>/cps/</b>, and will only look for <b>.cmake</b> files otherwise. (This only applies to the paths as specified and does not consider the contents of <b>&lt;prefix&gt;</b> or <b>&lt;name&gt;</b>.)</p> <p>In all cases the <b>&lt;name&gt;</b> is treated as case-insensitive and corresponds to any of the names specified (<b>&lt;PackageName&gt;</b> or names given by <b>NAMES</b>).</p> <p>If at least one compiled language has been enabled, the architecture-specific <b>lib/&lt;arch&gt;</b> and <b>lib*</b> directories may be searched based on the compiler's target architecture, in the following order:</p> </dd>
</dl> <dl> 
<dt><b><b>lib/&lt;arch&gt;</b></b></dt> 
<dd>Searched if the <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; variable is set.</dd> 
<dt><b><b>lib64</b></b></dt> 
<dd>Searched on 64 bit platforms (<b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; is 8) and the <b>FIND_LIBRARY_USE_LIB64_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIB64_PATHS&gt; property is set to <b>TRUE</b>.</dd> 
<dt><b><b>lib32</b></b></dt> 
<dd>Searched on 32 bit platforms (<b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; is 4) and the <b>FIND_LIBRARY_USE_LIB32_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIB32_PATHS&gt; property is set to <b>TRUE</b>.</dd> 
<dt><b><b>libx32</b></b></dt> 
<dd>Searched on platforms using the x32 ABI if the <b>FIND_LIBRARY_USE_LIBX32_PATHS</b> &lt;#prop_gbl:FIND_LIBRARY_USE_LIBX32_PATHS&gt; property is set to <b>TRUE</b>.</dd> 
<dt><b><b>lib</b></b></dt> 
<dd>Always searched.</dd>
</dl><p>Changed in version 3.24: On <b>Windows</b> platform, it is possible to include registry queries as part of the directories specified through <b>HINTS</b> and <b>PATHS</b> keywords, using a dedicated syntax &lt;#find-using-windows-registry&gt;. Such specifications will be ignored on all other platforms.</p>

<p>Added in version 3.24: <b>REGISTRY_VIEW</b> can be specified to manage <b>Windows</b> registry queries specified as part of <b>PATHS</b> and <b>HINTS</b>.</p>
<p>Specify which registry views must be queried. This option is only meaningful on <b>Windows</b> platforms and will be ignored on other ones. When not specified, the <b>TARGET</b> view is used when the <b>CMP0134</b> &lt;#policy:CMP0134&gt; policy is <b>NEW</b>. Refer to <b>CMP0134</b> &lt;#policy:CMP0134&gt; for the default view when the policy is <b>OLD</b>.</p> <dl> 
<dt><b><b>64</b></b></dt> 
<dd>Query the 64-bit registry. On 32-bit Windows, it always returns the string <b>/REGISTRY-NOTFOUND</b>.</dd> 
<dt><b><b>32</b></b></dt> 
<dd>Query the 32-bit registry.</dd> 
<dt><b><b>64_32</b></b></dt> 
<dd>Query both views (<b>64</b> and <b>32</b>) and generate a path for each.</dd> 
<dt><b><b>32_64</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>) and generate a path for each.</dd> 
<dt><b><b>HOST</b></b></dt> 
<dd>Query the registry matching the architecture of the host: <b>64</b> on 64-bit Windows and <b>32</b> on 32-bit Windows.</dd> 
<dt><b><b>TARGET</b></b></dt> 
<dd>Query the registry matching the architecture specified by the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable. If not defined, fall back to <b>HOST</b> view.</dd> 
<dt><b><b>BOTH</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>). The order depends on the following rules: If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is defined, use the following view depending on the content of this variable:</dd>
</dl> <ul> <li><b>8</b>: <b>64_32</b></li> <li><b>4</b>: <b>32_64</b></li>
</ul>
<p>If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is not defined, rely on the architecture of the host:</p> <ul> <li>64-bit: <b>64_32</b></li> <li>32-bit: <b>32</b></li>
</ul>

<p>If <b>PATH_SUFFIXES</b> is specified, the suffixes are appended to each (<b>W</b>) or (<b>U</b>) directory entry one-by-one.</p>
<p>This set of directories is intended to work in cooperation with projects that provide configuration files in their installation trees. Directories above marked with (<b>W</b>) are intended for installations on Windows where the prefix may point at the top of an application's installation directory. Those marked with (<b>U</b>) are intended for installations on UNIX platforms where the prefix is shared by multiple packages. This is merely a convention, so all (<b>W</b>) and (<b>U</b>) directories are still searched on all platforms. Directories marked with (<b>A</b>) are intended for installations on Apple platforms. The <b>CMAKE_FIND_FRAMEWORK</b> &lt;#variable:CMAKE_FIND_FRAMEWORK&gt; and <b>CMAKE_FIND_APPBUNDLE</b> &lt;#variable:CMAKE_FIND_APPBUNDLE&gt; variables determine the order of preference.</p>
<p><b>Warning:</b></p> <p>Setting <b>CMAKE_FIND_FRAMEWORK</b> &lt;#variable:CMAKE_FIND_FRAMEWORK&gt; or <b>CMAKE_FIND_APPBUNDLE</b> &lt;#variable:CMAKE_FIND_APPBUNDLE&gt; to values other than <b>FIRST</b> (the default) will cause CMake to search for Common Package Specification files in an order that is different from the order set forth in the specification.</p><p>The set of installation prefixes is constructed using the following steps. If <b>NO_DEFAULT_PATH</b> is specified all <b>NO_*</b> options are enabled.</p> <dl> 
<dt>1.</dt> 
<dd>Search prefixes unique to the current <b>&lt;PackageName&gt;</b> being found. See policy <b>CMP0074</b> &lt;#policy:CMP0074&gt;. <p>Added in version 3.12.</p>  <p>Specifically, search prefixes specified by the following variables, in order:</p> </dd>
</dl> <dl> 
<dt>a.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>b.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#variable:&lt;PACKAGENAME&gt;_ROOT&gt; CMake variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd> 
<dt>c.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>d.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#envvar:&lt;PACKAGENAME&gt;_ROOT&gt; environment variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd>
</dl>
<p>The package root variables are maintained as a stack so if called from within a find module, root paths from the parent's find module will also be searched after paths for the current package. This can be skipped if <b>NO_PACKAGE_ROOT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; to <b>FALSE</b>.</p>
<dl> 
<dt>2.</dt> 
<dd>Search paths specified in CMake-specific cache variables. These are intended to be used on the command line with a <b>-DVAR=VALUE</b> &lt;#cmdoption-cmake-D&gt;. The values are interpreted as semicolon-separated lists &lt;#cmake-language-lists&gt;. This can be skipped if <b>NO_CMAKE_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt; to <b>FALSE</b>:</dd>
</dl> <ul> <li><b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_FRAMEWORK_PATH&gt;</li> <li><b>CMAKE_APPBUNDLE_PATH</b> &lt;#variable:CMAKE_APPBUNDLE_PATH&gt;</li>
</ul>
<dl> 
<dt>3.</dt> 
<dd>Search paths specified in CMake-specific environment variables. These are intended to be set in the user's shell configuration, and therefore use the host's native path separator (<b>;</b> on Windows and <b>:</b> on UNIX). This can be skipped if <b>NO_CMAKE_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt; to <b>FALSE</b>:</dd>
</dl> <ul> <li><b>&lt;PackageName&gt;_DIR</b></li> <li><b>CMAKE_PREFIX_PATH</b> &lt;#envvar:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_FRAMEWORK_PATH</b> &lt;#envvar:CMAKE_FRAMEWORK_PATH&gt;</li> <li><b>CMAKE_APPBUNDLE_PATH</b> &lt;#envvar:CMAKE_APPBUNDLE_PATH&gt;</li>
</ul>
<dl> 
<dt>4.</dt> 
<dd>Search paths specified by the <b>HINTS</b> option. These should be paths computed by system introspection, such as a hint provided by the location of another item already found. Hard-coded guesses should be specified with the <b>PATHS</b> option.</dd> 
<dt>5.</dt> 
<dd>Search the standard system environment variables. This can be skipped if <b>NO_SYSTEM_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt; to <b>FALSE</b>. Path entries ending in <b>/bin</b> or <b>/sbin</b> are automatically converted to their parent directories:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>PATH</b></dd>
</dl>
<dl> 
<dt>6.</dt> 
<dd>Search paths stored in the CMake User Package Registry &lt;#user-package-registry&gt;. This can be skipped if <b>NO_CMAKE_PACKAGE_REGISTRY</b> is passed or by setting the variable <b>CMAKE_FIND_USE_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_REGISTRY&gt; to <b>FALSE</b> or the deprecated variable <b>CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_PACKAGE_NO_PACKAGE_REGISTRY&gt; to <b>TRUE</b>. <p>See the <b><a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)&gt; manual for details on the user package registry.</p> </dd> 
<dt>7.</dt> 
<dd>Search CMake variables defined in the Platform files for the current system. The searching of <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; and <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt; can be skipped if <b>NO_CMAKE_INSTALL_PREFIX</b> is passed or by setting the <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt; to <b>FALSE</b>. All these locations can be skipped if <b>NO_CMAKE_SYSTEM_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt; to <b>FALSE</b>:</dd>
</dl> <ul> <li><b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;</li> <li><b>CMAKE_SYSTEM_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_SYSTEM_FRAMEWORK_PATH&gt;</li> <li><b>CMAKE_SYSTEM_APPBUNDLE_PATH</b> &lt;#variable:CMAKE_SYSTEM_APPBUNDLE_PATH&gt;</li>
</ul>
<p>The platform paths that these variables contain are locations that typically include installed software. An example being <b>/usr/local</b> for UNIX based platforms.</p>
<dl> 
<dt>8.</dt> 
<dd>Search paths stored in the CMake System Package Registry &lt;#system-package-registry&gt;. This can be skipped if <b>NO_CMAKE_SYSTEM_PACKAGE_REGISTRY</b> is passed or by setting the <b>CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY&gt; variable to <b>FALSE</b> or the deprecated variable <b>CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_FIND_PACKAGE_NO_SYSTEM_PACKAGE_REGISTRY&gt; to <b>TRUE</b>. <p>See the <b><a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)&gt; manual for details on the system package registry.</p> </dd> 
<dt>9.</dt> 
<dd>Search paths specified by the <b>PATHS</b> option. These are typically hard-coded guesses.</dd>
</dl><p>The <b>CMAKE_IGNORE_PATH</b> &lt;#variable:CMAKE_IGNORE_PATH&gt;, <b>CMAKE_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_IGNORE_PREFIX_PATH&gt;, <b>CMAKE_SYSTEM_IGNORE_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PATH&gt; and <b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PREFIX_PATH&gt; variables can also cause some of the above locations to be ignored.</p>
<p>Paths are searched in the order described above. The first viable package configuration file found is used, even if a newer version of the package resides later in the list of search paths.</p>
<p>For search paths which contain glob expressions (<b>*</b>), directories matching the glob are searched in natural, descending order by default. This behavior can be overridden by setting variables <b>CMAKE_FIND_PACKAGE_SORT_ORDER</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_ORDER&gt; and <b>CMAKE_FIND_PACKAGE_SORT_DIRECTION</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_DIRECTION&gt; accordingly. Those variables determine the order in which CMake considers glob matches. For example, if the file system contains the package configuration files</p> 
<pre>&lt;prefix&gt;/example-1.2/example-config.cmake
&lt;prefix&gt;/example-1.10/example-config.cmake
&lt;prefix&gt;/share/example-2.0/example-config.cmake
</pre>
<p>then <b>find_package(example)</b> will (when the aforementioned variables are unset) pick <b>example-1.10</b> (assuming both <b>example-1.2</b> and <b>example-1.10</b> are viable). Note however that <b>find_package</b> will <i>not</i> find <b>example-2.0</b>, because one of the other two will be found first.</p>
<p>To control the order in which <b>find_package</b> searches directories that match a glob expression, use <b>CMAKE_FIND_PACKAGE_SORT_ORDER</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_ORDER&gt; and <b>CMAKE_FIND_PACKAGE_SORT_DIRECTION</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_DIRECTION&gt;. For instance, to cause the above example to select <b>example-1.2</b>, one can set</p> 
<pre>set(CMAKE_FIND_PACKAGE_SORT_ORDER NATURAL)
set(CMAKE_FIND_PACKAGE_SORT_DIRECTION ASC)
</pre>
<p>before calling <b>find_package</b>.</p>
<p>Added in version 3.16: Added the <b>CMAKE_FIND_USE_&lt;CATEGORY&gt;</b> variables to globally disable various search locations.</p>

<p>Changed in version 4.0: The variables <b>CMAKE_FIND_PACKAGE_SORT_ORDER</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_ORDER&gt; and <b>CMAKE_FIND_PACKAGE_SORT_DIRECTION</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_DIRECTION&gt; now also control the order in which <b>find_package</b> searches directories matching the glob expression in the search paths <b>&lt;prefix&gt;/&lt;name&gt;.framework/Versions/*/Resources/</b> and <b>&lt;prefix&gt;/&lt;name&gt;.framework/Versions/*/Resources/CMake</b>. In previous versions of CMake, this order was unspecified.</p>

<p>Changed in version 4.2: When encountering multiple viable matches, <b>find_package</b> now picks the one with the most recent version by default. In previous versions of CMake, the result was unspecified. Accordingly, the default of <b>CMAKE_FIND_PACKAGE_SORT_ORDER</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_ORDER&gt; has changed from <b>NONE</b> to <b>NATURAL</b> and <b>CMAKE_FIND_PACKAGE_SORT_DIRECTION</b> &lt;#variable:CMAKE_FIND_PACKAGE_SORT_DIRECTION&gt; now defaults to <b>DEC</b> (descending) instead of <b>ASC</b> (ascending).</p>

<p>The CMake variable <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; specifies one or more directories to be prepended to all other search directories. This effectively &quot;re-roots&quot; the entire search under given locations. Paths which are descendants of the <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt; are excluded from this re-rooting, because that variable is always a path on the host system. By default the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; is empty.</p>
<p>The <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable can also be used to specify exactly one directory to use as a prefix. Setting <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; also has other effects. See the documentation for that variable for more.</p>
<p>These variables are especially useful when cross-compiling to point to the root directory of the target environment and CMake will search there too. By default at first the directories listed in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; are searched, then the <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; directory is searched, and then the non-rooted directories will be searched. The default behavior can be adjusted by setting <b>CMAKE_FIND_ROOT_PATH_MODE_PACKAGE</b> &lt;#variable:CMAKE_FIND_ROOT_PATH_MODE_PACKAGE&gt;. This behavior can be manually overridden on a per-call basis using options:</p> <dl> 
<dt><b><b>CMAKE_FIND_ROOT_PATH_BOTH</b></b></dt> 
<dd>Search in the order described above.</dd> 
<dt><b><b>NO_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Do not use the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; variable.</dd> 
<dt><b><b>ONLY_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Search only the re-rooted directories and directories below <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt;.</dd>
</dl><p>The default search order is designed to be most-specific to least-specific for common use cases. Projects may override the order by simply calling the command multiple times and using the <b>NO_*</b> options:</p> 
<pre>find_package (&lt;PackageName&gt; PATHS &lt;paths&gt;... NO_DEFAULT_PATH)
find_package (&lt;PackageName&gt;)
</pre>
<p>Once one of the calls succeeds the result variable will be set and stored in the cache so that no call will search again.</p>
<p>By default the value stored in the result variable will be the path at which the file is found. The <b>CMAKE_FIND_PACKAGE_RESOLVE_SYMLINKS</b> &lt;#variable:CMAKE_FIND_PACKAGE_RESOLVE_SYMLINKS&gt; variable may be set to <b>TRUE</b> before calling <b>find_package</b> in order to resolve symbolic links and store the real path to the file.</p>
<p>Every non-REQUIRED <b>find_package</b> call can be disabled or made REQUIRED:</p> <ul> <li>Setting the <b>CMAKE_DISABLE_FIND_PACKAGE_&lt;PackageName&gt;</b> &lt;#variable:CMAKE_DISABLE_FIND_PACKAGE_&lt;PackageName&gt;&gt; variable to <b>TRUE</b> disables the package. This also disables redirection to a package provided by <b>FetchContent</b> &lt;#module:FetchContent&gt;.</li> <li>Setting the <b>CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;</b> &lt;#variable:CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;&gt; variable to <b>TRUE</b> makes the package REQUIRED.</li>
</ul><p>Setting both variables to <b>TRUE</b> simultaneously is an error.</p>
<p>The <b>CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;</b> &lt;#variable:CMAKE_REQUIRE_FIND_PACKAGE_&lt;PackageName&gt;&gt; variable takes priority over the <b>OPTIONAL</b> keyword in determining whether a package is required.</p> <h3>Config Mode Version Selection</h3>
<p><b>Note:</b></p> <p>When Config mode is used, this version selection process is applied regardless of whether the full or basic signature was given.</p><p>When the <b>&lt;version&gt;</b> argument is given, Config mode will only find a version of the package that claims compatibility with the requested version (see format specification). If the <b>EXACT</b> option is given, only a version of the package claiming an exact match of the requested version may be found. CMake does not establish any convention for the meaning of version numbers.</p> <h3>CMake-script</h3>
<p>For CMake-script package configuration files, package version numbers are checked by &quot;version&quot; files provided by the packages themselves or by <b>FetchContent</b> &lt;#module:FetchContent&gt;. For a candidate package configuration file <b>&lt;config-file&gt;.cmake</b> the corresponding version file is located next to it and named either <b>&lt;config-file&gt;-version.cmake</b> or <b>&lt;config-file&gt;Version.cmake</b>. If no such version file is available then the configuration file is assumed to not be compatible with any requested version. A basic version file containing generic version matching code can be created using the <b>CMakePackageConfigHelpers</b> &lt;#module:CMakePackageConfigHelpers&gt; module. When a version file is found it is loaded to check the requested version number. The version file is loaded in a nested scope in which the following variables have been defined:</p> <dl> 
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
</dl><p>When a version range is specified, the above version variables will hold values based on the lower end of the version range. This is to preserve compatibility with packages that have not been implemented to expect version ranges. In addition, the version range will be described by the following variables:</p> <dl> 
<dt><b><b>PACKAGE_FIND_VERSION_RANGE</b></b></dt> 
<dd>Full requested version range string</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_RANGE_MIN</b></b></dt> 
<dd>This specifies whether the lower end point of the version range should be included or excluded. Currently, the only supported value for this variable is <b>INCLUDE</b>.</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_RANGE_MAX</b></b></dt> 
<dd>This specifies whether the upper end point of the version range should be included or excluded. The supported values for this variable are <b>INCLUDE</b> and <b>EXCLUDE</b>.</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MIN</b></b></dt> 
<dd>Full requested version string of the lower end point of the range</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MIN_MAJOR</b></b></dt> 
<dd>Major version of the lower end point if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MIN_MINOR</b></b></dt> 
<dd>Minor version of the lower end point if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MIN_PATCH</b></b></dt> 
<dd>Patch version of the lower end point if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MIN_TWEAK</b></b></dt> 
<dd>Tweak version of the lower end point if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MIN_COUNT</b></b></dt> 
<dd>Number of version components of the lower end point, 0 to 4</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MAX</b></b></dt> 
<dd>Full requested version string of the upper end point of the range</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MAX_MAJOR</b></b></dt> 
<dd>Major version of the upper end point if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MAX_MINOR</b></b></dt> 
<dd>Minor version of the upper end point if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MAX_PATCH</b></b></dt> 
<dd>Patch version of the upper end point if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MAX_TWEAK</b></b></dt> 
<dd>Tweak version of the upper end point if requested, else 0</dd> 
<dt><b><b>PACKAGE_FIND_VERSION_MAX_COUNT</b></b></dt> 
<dd>Number of version components of the upper end point, 0 to 4</dd>
</dl><p>Regardless of whether a single version or a version range is specified, the variable <b>PACKAGE_FIND_VERSION_COMPLETE</b> will be defined and will hold the full requested version string as specified.</p>
<p>The version file checks whether it satisfies the requested version and sets these variables:</p> <dl> 
<dt><b><b>PACKAGE_VERSION</b></b></dt> 
<dd>Full provided version string</dd> 
<dt><b><b>PACKAGE_VERSION_EXACT</b></b></dt> 
<dd>True if version is exact match</dd> 
<dt><b><b>PACKAGE_VERSION_COMPATIBLE</b></b></dt> 
<dd>True if version is compatible</dd> 
<dt><b><b>PACKAGE_VERSION_UNSUITABLE</b></b></dt> 
<dd>True if unsuitable as any version</dd>
</dl><p>These variables are checked by the <b>find_package</b> command to determine whether the configuration file provides an acceptable version. They are not available after the <b>find_package</b> call returns. If the version is acceptable, the following variables are set:</p> <dl> 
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
</dl><p>and the corresponding package configuration file is loaded.</p>
<p><b>Note:</b></p> <p>While the exact behavior of version matching is determined by the individual package, many packages use <b>write_basic_package_version_file()</b> &lt;#command:write_basic_package_version_file&gt; to supply this logic. The version check scripts this produces have some notable caveats with respect to version ranges:</p>
<ul> <li>The upper end of a version range acts as a hard limit on what versions will be accepted. Thus, while a request for version <b>1.4.0</b> might be satisfied by a package whose version is <b>1.6.0</b> and which advertises 'same major version' compatibility, the same package will be rejected if the requested version range is <b>1.4.0...1.5.0</b>.</li> <li>Both ends of the version range must match the package's advertised compatibility level. For example, if a package advertises 'same major and minor version' compatibility, requesting the version range <b>1.4.0...&lt;1.5.5</b> or <b>1.4.0...1.5.0</b> will result in that package being rejected, even if the package version is <b>1.4.1</b>.</li>
</ul>
<p>As a result, it is not possible to use a version range to extend the range of compatible package versions that will be accepted.</p>
<h3>Common Package Specification</h3>
<p>For Common Package Specification package configuration files, package version numbers are checked by CMake according to the set of recognized version schemas. At present, the following schemas are recognized:</p> <dl> 
<dt><b><b>simple</b></b></dt> 
<dd>Version numbers are a tuple of integers followed by an optional trailing segment which is ignored with respect to version comparisons.</dd> 
<dt><b><b>custom</b></b></dt> 
<dd>The mechanism for interpreting version numbers is unspecified. The version strings must match exactly for the package to be accepted.</dd>
</dl>
<p>Refer to <b>version_schema</b> &lt;https://cps-org.github.io/cps/schema.html#version-schema&gt; for a more detailed explanation of each schema and how comparisons for each are performed. Note that the specification may include schemas that are not supported by CMake.</p>
<p>In addition to the package's <b>version</b>, CPS allows packages to optionally specify a <b>compat_version</b> &lt;https://cps-org.github.io/cps/schema.html#compat-version&gt;, which is the oldest version for which the package provides compatibility. That is, the package warrants that a consumer expecting the <b>compat_version</b> should be able to use the package, even if the package's actual version is newer. If not specified, the <b>compat_version</b> is implicitly equal to the package version, i.e. no backwards compatibility is provided.</p>
<p>When a package uses a recognized schema, CMake will determine the package's acceptability according to the following rules:</p> <ul> <li>If <b>EXACT</b> was specified, or if the package does not supply a <b>compat_version</b>, the package's <b>version</b> must equal the requested version.</li> <li>Otherwise:</li>
</ul> <ul> <li>The package's <b>version</b> must be greater than or equal to the requested (minimum) version, and</li> <li>the package's <b>compat_version</b> must be less than or equal to the requested (minimum) version, and</li> <li>if a requested maximum version was given, it must be greater than (or equal to, depending on whether the maximum version is specified as inclusive or exclusive) the package's <b>version</b>.</li>
</ul>
<p><b>Note:</b></p> <p>This implementation of range matching was chosen in order to most closely match the behavior of <b>write_basic_package_version_file()</b> &lt;#command:write_basic_package_version_file&gt;, albeit without the case where an overly broad range matches nothing.</p><p>For packages using the <b>simple</b> version schema, if the version is acceptable, the following variables are set:</p> <dl> 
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
<dd>Number of version components, non-negative</dd>
</dl><h3>Package File Interface Variables</h3>
<p>When loading a find module or CMake-script package configuration file, <b>find_package</b> defines variables to provide information about the call arguments (and restores their original state before returning):</p> <dl> 
<dt><b><b>CMAKE_FIND_PACKAGE_NAME</b></b></dt> 
<dd>The <b>&lt;PackageName&gt;</b> which is searched for</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_REQUIRED</b></b></dt> 
<dd>True if <b>REQUIRED</b> option was given</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_QUIETLY</b></b></dt> 
<dd>True if <b>QUIET</b> option was given</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_REGISTRY_VIEW</b></b></dt> 
<dd>The requested view if <b>REGISTRY_VIEW</b> option was given</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION</b></b></dt> 
<dd>Full requested version string</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MAJOR</b></b></dt> 
<dd>Major version if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MINOR</b></b></dt> 
<dd>Minor version if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_PATCH</b></b></dt> 
<dd>Patch version if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_TWEAK</b></b></dt> 
<dd>Tweak version if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_COUNT</b></b></dt> 
<dd>Number of version components, 0 to 4</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_EXACT</b></b></dt> 
<dd>True if <b>EXACT</b> option was given</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_COMPONENTS</b></b></dt> 
<dd>List of specified components (required and optional)</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_REQUIRED_&lt;c&gt;</b></b></dt> 
<dd>True if component <b>&lt;c&gt;</b> is required, false if component <b>&lt;c&gt;</b> is optional</dd>
</dl><p>When a version range is specified, the above version variables will hold values based on the lower end of the version range. This is to preserve compatibility with packages that have not been implemented to expect version ranges. In addition, the version range will be described by the following variables:</p> <dl> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_RANGE</b></b></dt> 
<dd>Full requested version range string</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_RANGE_MIN</b></b></dt> 
<dd>This specifies whether the lower end point of the version range is included or excluded. Currently, <b>INCLUDE</b> is the only supported value.</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_RANGE_MAX</b></b></dt> 
<dd>This specifies whether the upper end point of the version range is included or excluded. The possible values for this variable are <b>INCLUDE</b> or <b>EXCLUDE</b>.</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MIN</b></b></dt> 
<dd>Full requested version string of the lower end point of the range</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MIN_MAJOR</b></b></dt> 
<dd>Major version of the lower end point if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MIN_MINOR</b></b></dt> 
<dd>Minor version of the lower end point if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MIN_PATCH</b></b></dt> 
<dd>Patch version of the lower end point if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MIN_TWEAK</b></b></dt> 
<dd>Tweak version of the lower end point if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MIN_COUNT</b></b></dt> 
<dd>Number of version components of the lower end point, 0 to 4</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MAX</b></b></dt> 
<dd>Full requested version string of the upper end point of the range</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MAX_MAJOR</b></b></dt> 
<dd>Major version of the upper end point if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MAX_MINOR</b></b></dt> 
<dd>Minor version of the upper end point if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MAX_PATCH</b></b></dt> 
<dd>Patch version of the upper end point if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MAX_TWEAK</b></b></dt> 
<dd>Tweak version of the upper end point if requested, else 0</dd> 
<dt><b><b>&lt;PackageName&gt;_FIND_VERSION_MAX_COUNT</b></b></dt> 
<dd>Number of version components of the upper end point, 0 to 4</dd>
</dl><p>Regardless of whether a single version or a version range is specified, the variable <b>&lt;PackageName&gt;_FIND_VERSION_COMPLETE</b> will be defined and will hold the full requested version string as specified.</p>
<p>In Module mode the loaded find module is responsible to honor the request detailed by these variables; see the find module for details. In Config mode <b>find_package</b> handles <b>REQUIRED</b>, <b>QUIET</b>, and <b>&lt;version&gt;</b> options automatically but leaves it to the package configuration file to handle components in a way that makes sense for the package. The package configuration file may set <b>&lt;PackageName&gt;_FOUND</b> to false to tell <b>find_package</b> that component requirements are not satisfied.</p> <h3>CPS Transitive Requirements</h3>
<p>A Common Package Specification package description consists of one or more components which may in turn depend on other components either internal or external to the package. When external components are required, the providing package is noted as a package-level requirement of the package. Additionally, the set of required components is typically noted in said external package requirement.</p>
<p>Where a CMake-script package description would use the <b>find_dependency()</b> &lt;#command:find_dependency&gt; command to handle transitive dependencies, CMake handles transitive dependencies for CPS itself using an internally nested <b>find_package</b> call. This call can resolve CPS package dependencies via <i>either</i> another CPS package, or via a CMake-script package. The manner in which the CPS component dependencies are handled is subject to some caveats.</p>
<p>When the candidate for resolving a transitive dependency is another CPS package, things are simple; <b>COMPONENTS</b> and CPS &quot;components&quot; are directly comparable (and are effectively synonymous with CMake &quot;imported targets&quot;). CMake-script packages, however, are encouraged to (and often do) check that required components were found, whether or not the package describes separate components. Additionally, even those that do describe components typically do not have the same correlation to imported targets that is normal for CPS. As a result, passing the set of required components declared by a CPS package to <b>COMPONENTS</b> would result in spurious failures to resolve dependencies.</p>
<p>To address this, if a candidate for resolving a CPS transitive dependency is a CMake-script package, CMake passes the required components as declared by the consuming CPS package as <b>OPTIONAL_COMPONENTS</b> and performs a separate, internal check that the candidate package supplied the required imported targets. Those targets must be named <b>&lt;PackageName&gt;::&lt;ComponentName&gt;</b>, in conformance with CPS convention, or the check will consider the package not found.</p> <h3>find_path</h3>
<p>A short-hand signature is:</p> 
<pre>find_path (&lt;VAR&gt; &lt;name&gt; [&lt;path&gt;...])
</pre>
<p>The general signature is:</p> 
<pre>find_path (
          &lt;VAR&gt;
          {&lt;name&gt; | NAMES &lt;name&gt;...}
          [HINTS {&lt;path&gt; | ENV &lt;var&gt;}...]
          [PATHS {&lt;path&gt; | ENV &lt;var&gt;}...]
          [REGISTRY_VIEW {64|32|64_32|32_64|HOST|TARGET|BOTH}]
          [PATH_SUFFIXES &lt;suffix&gt;...]
          [VALIDATOR &lt;function&gt;]
          [DOC &quot;cache documentation string&quot;]
          [NO_CACHE]
          [REQUIRED|OPTIONAL]
          [NO_DEFAULT_PATH]
          [NO_PACKAGE_ROOT_PATH]
          [NO_CMAKE_PATH]
          [NO_CMAKE_ENVIRONMENT_PATH]
          [NO_SYSTEM_ENVIRONMENT_PATH]
          [NO_CMAKE_SYSTEM_PATH]
          [NO_CMAKE_INSTALL_PREFIX]
          [CMAKE_FIND_ROOT_PATH_BOTH |
           ONLY_CMAKE_FIND_ROOT_PATH |
           NO_CMAKE_FIND_ROOT_PATH]
         )
</pre>
<p>This command is used to find a directory containing the named file.</p>
<p>Prior to searching, find_path checks if variable <b>&lt;VAR&gt;</b> is defined. If the variable is not defined, the search will be performed. If the variable is defined and its value is <b>NOTFOUND</b>, or ends in <b>-NOTFOUND</b>, the search will be performed. If the variable contains any other value the search is not performed.</p> <p><b>Note:</b></p> <p><b>VAR</b> is considered defined if it is available in the current scope. See the <a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7) variables &lt;#cmake-language-variables&gt; documentation for details on scopes, and the interaction of normal variables and cache entries.</p><p>The results of the search will be stored in a cache entry named <b>&lt;VAR&gt;</b>. Future calls to find_path will inspect this cache entry when specifying the same <b>&lt;VAR&gt;</b>. This optimization ensures successful searches will not be repeated unless the cache entry is <b>unset()</b> &lt;#command:unset&gt;.</p>
<p>If the file in a directory is found the recorded value in cache entry <b>&lt;VAR&gt;</b> will be the result of the search. If nothing is found, the recorded value will be <b>&lt;VAR&gt;-NOTFOUND</b>.</p>
<p>Options include:</p> <dl> 
<dt><b><b>NAMES</b></b></dt> 
<dd>Specify one or more possible names for the file in a directory. <p>When using this to specify names with and without a version suffix, we recommend specifying the unversioned name first so that locally-built packages can be found before those provided by distributions.</p> </dd> 
<dt><b><b>HINTS</b>, <b>PATHS</b></b></dt> 
<dd>Specify directories to search in addition to the default locations. The <b>ENV var</b> sub-option reads paths from a system environment variable. <p>Changed in version 3.24: On <b>Windows</b> platform, it is possible to include registry queries as part of the directories, using a dedicated syntax &lt;#find-using-windows-registry&gt;. Such specifications will be ignored on all other platforms.</p>  </dd> 
<dt><b><b>REGISTRY_VIEW</b></b></dt> 
<dd>Added in version 3.24.  <p>Specify which registry views must be queried. This option is only meaningful on <b>Windows</b> platforms and will be ignored on other ones. When not specified, the <b>TARGET</b> view is used when the <b>CMP0134</b> &lt;#policy:CMP0134&gt; policy is <b>NEW</b>. Refer to <b>CMP0134</b> &lt;#policy:CMP0134&gt; for the default view when the policy is <b>OLD</b>.</p> </dd>
</dl> <dl> 
<dt><b><b>64</b></b></dt> 
<dd>Query the 64-bit registry. On 32-bit Windows, it always returns the string <b>/REGISTRY-NOTFOUND</b>.</dd> 
<dt><b><b>32</b></b></dt> 
<dd>Query the 32-bit registry.</dd> 
<dt><b><b>64_32</b></b></dt> 
<dd>Query both views (<b>64</b> and <b>32</b>) and generate a path for each.</dd> 
<dt><b><b>32_64</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>) and generate a path for each.</dd> 
<dt><b><b>HOST</b></b></dt> 
<dd>Query the registry matching the architecture of the host: <b>64</b> on 64-bit Windows and <b>32</b> on 32-bit Windows.</dd> 
<dt><b><b>TARGET</b></b></dt> 
<dd>Query the registry matching the architecture specified by the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable. If not defined, fall back to <b>HOST</b> view.</dd> 
<dt><b><b>BOTH</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>). The order depends on the following rules: If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is defined, use the following view depending on the content of this variable:</dd>
</dl> <ul> <li><b>8</b>: <b>64_32</b></li> <li><b>4</b>: <b>32_64</b></li>
</ul>
<p>If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is not defined, rely on the architecture of the host:</p> <ul> <li>64-bit: <b>64_32</b></li> <li>32-bit: <b>32</b></li>
</ul>
<dl> 
<dt><b><b>PATH_SUFFIXES</b></b></dt> 
<dd>Specify additional subdirectories to check below each directory location otherwise considered.</dd> 
<dt><b><b>VALIDATOR</b></b></dt> 
<dd>Added in version 3.25.  <p>Specify a <b>function()</b> &lt;#command:function&gt; to be called for each candidate item found (a <b>macro()</b> &lt;#command:macro&gt; cannot be provided, that will result in an error). Two arguments will be passed to the validator function: the name of a result variable, and the absolute path to the candidate item. The item will be accepted and the search will end unless the function sets the value in the result variable to false in the calling scope. The result variable will hold a true value when the validator function is entered.</p> </dd>
</dl> 
<pre>function(my_check validator_result_var item)
  if(NOT item MATCHES ...)
    set(${validator_result_var} FALSE PARENT_SCOPE)
  endif()
endfunction()
find_path (result NAMES ... VALIDATOR my_check)
</pre>
<p>Note that if a cached result is used, the search is skipped and any <b>VALIDATOR</b> is ignored. The cached result is not required to pass the validation function.</p>
<dl> 
<dt><b><b>DOC</b></b></dt> 
<dd>Specify the documentation string for the <b>&lt;VAR&gt;</b> cache entry.</dd> 
<dt><b><b>NO_CACHE</b></b></dt> 
<dd>Added in version 3.21.  <p>The result of the search will be stored in a normal variable rather than a cache entry.</p> <p><b>Note:</b></p> </dd>
</dl> <p>find_path will still check for <b>&lt;VAR&gt;</b> as usual, checking first for a variable, and then a cache entry. If either indicate a previous successful search, the search will not be performed.</p><p><b>Warning:</b></p> <p>This option should be used with caution because it can greatly increase the cost of repeated configure steps.</p><dl> 
<dt><b><b>REQUIRED</b></b></dt> 
<dd>Added in version 3.18.  <p>Stop processing with an error message if nothing is found, otherwise the search will be attempted again the next time find_path is invoked with the same variable.</p> <p>Added in version 4.1: Every find_path command will be treated as <b>REQUIRED</b> when the <b>CMAKE_FIND_REQUIRED</b> &lt;#variable:CMAKE_FIND_REQUIRED&gt; variable is enabled.</p>  </dd> 
<dt><b><b>OPTIONAL</b></b></dt> 
<dd>Added in version 4.1.  <p>Ignore the value of <b>CMAKE_FIND_REQUIRED</b> &lt;#variable:CMAKE_FIND_REQUIRED&gt; and continue without an error message if nothing is found. Incompatible with <b>REQUIRED</b>.</p> </dd>
</dl><p>If <b>NO_DEFAULT_PATH</b> is specified, then no additional paths are added to the search. If <b>NO_DEFAULT_PATH</b> is not specified, the search process is as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If called from within a find module or any other script loaded by a call to <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt;, search prefixes unique to the current package being found. See policy <b>CMP0074</b> &lt;#policy:CMP0074&gt;. <p>Added in version 3.12.</p>  <p>Specifically, search paths specified by the following variables, in order:</p> </dd>
</dl> <dl> 
<dt>a.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>b.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#variable:&lt;PACKAGENAME&gt;_ROOT&gt; CMake variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd> 
<dt>c.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>d.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#envvar:&lt;PACKAGENAME&gt;_ROOT&gt; environment variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd>
</dl>
<p>The package root variables are maintained as a stack, so if called from nested find modules or config packages, root paths from the parent's find module or config package will be searched after paths from the current module or package. In other words, the search order would be <b>&lt;CurrentPackage&gt;_ROOT</b>, <b>ENV{&lt;CurrentPackage&gt;_ROOT}</b>, <b>&lt;ParentPackage&gt;_ROOT</b>, <b>ENV{&lt;ParentPackage&gt;_ROOT}</b>, etc. This can be skipped if <b>NO_PACKAGE_ROOT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; to <b>FALSE</b>.</p> <dl> 
<dt>•</dt> 
<dd><b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;</b> in the <b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable and the <b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable if called from within a find module loaded by <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt;</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>Search paths specified in cmake-specific cache variables. These are intended to be used on the command line with a <b>-DVAR=value</b>. The values are interpreted as semicolon-separated lists &lt;#cmake-language-lists&gt;. This can be skipped if <b>NO_CMAKE_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_INCLUDE_PATH</b> &lt;#variable:CMAKE_INCLUDE_PATH&gt;</li> <li><b>CMAKE_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_FRAMEWORK_PATH&gt;</li>
</ul>
<dl> 
<dt>3.</dt> 
<dd>Search paths specified in cmake-specific environment variables. These are intended to be set in the user's shell configuration, and therefore use the host's native path separator (<b>;</b> on Windows and <b>:</b> on UNIX). This can be skipped if <b>NO_CMAKE_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_PREFIX_PATH</b> &lt;#envvar:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_INCLUDE_PATH</b> &lt;#envvar:CMAKE_INCLUDE_PATH&gt;</li> <li><b>CMAKE_FRAMEWORK_PATH</b> &lt;#envvar:CMAKE_FRAMEWORK_PATH&gt;</li>
</ul>
<dl> 
<dt>4.</dt> 
<dd>Search the paths specified by the <b>HINTS</b> option. These should be paths computed by system introspection, such as a hint provided by the location of another item already found. Hard-coded guesses should be specified with the <b>PATHS</b> option.</dd> 
<dt>5.</dt> 
<dd>Search the standard system environment variables. This can be skipped if <b>NO_SYSTEM_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The directories in <b>INCLUDE</b> and <b>PATH</b>.</dd>
</dl>
<p>On Windows hosts, CMake 3.3 through 3.27 searched additional paths: <b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;/[s]bin</b> in <b>PATH</b>, and <b>&lt;entry&gt;/include</b> for other entries in <b>PATH</b>. This behavior was removed by CMake 3.28.</p>
<dl> 
<dt>6.</dt> 
<dd>Search cmake variables defined in the Platform files for the current system. The searching of <b>CMAKE_INSTALL_PREFIX</b> and <b>CMAKE_STAGING_PREFIX</b> can be skipped if <b>NO_CMAKE_INSTALL_PREFIX</b> is passed or by setting the <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt; to <b>FALSE</b>. All these locations can be skipped if <b>NO_CMAKE_SYSTEM_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/include/&lt;arch&gt;</b> if <b>CMAKE_LIBRARY_ARCHITECTURE</b> &lt;#variable:CMAKE_LIBRARY_ARCHITECTURE&gt; is set, and <b>&lt;prefix&gt;/include</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;</li> <li><b>CMAKE_SYSTEM_INCLUDE_PATH</b> &lt;#variable:CMAKE_SYSTEM_INCLUDE_PATH&gt;</li> <li><b>CMAKE_SYSTEM_FRAMEWORK_PATH</b> &lt;#variable:CMAKE_SYSTEM_FRAMEWORK_PATH&gt;</li>
</ul>
<p>The platform paths that these variables contain are locations that typically include installed software. An example being <b>/usr/local</b> for UNIX based platforms.</p>
<dl> 
<dt>7.</dt> 
<dd>Search the paths specified by the PATHS option or in the short-hand version of the command. These are typically hard-coded guesses.</dd>
</dl><p>The <b>CMAKE_IGNORE_PATH</b> &lt;#variable:CMAKE_IGNORE_PATH&gt;, <b>CMAKE_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_IGNORE_PREFIX_PATH&gt;, <b>CMAKE_SYSTEM_IGNORE_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PATH&gt; and <b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PREFIX_PATH&gt; variables can also cause some of the above locations to be ignored.</p>
<p>Added in version 3.16: Added <b>CMAKE_FIND_USE_&lt;CATEGORY&gt;_PATH</b> variables to globally disable various search locations.</p>

<p>On macOS the <b>CMAKE_FIND_FRAMEWORK</b> &lt;#variable:CMAKE_FIND_FRAMEWORK&gt; and <b>CMAKE_FIND_APPBUNDLE</b> &lt;#variable:CMAKE_FIND_APPBUNDLE&gt; variables determine the order of preference between Apple-style and unix-style package components.</p>
<p>The CMake variable <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; specifies one or more directories to be prepended to all other search directories. This effectively &quot;re-roots&quot; the entire search under given locations. Paths which are descendants of the <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt; are excluded from this re-rooting, because that variable is always a path on the host system. By default the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; is empty.</p>
<p>The <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable can also be used to specify exactly one directory to use as a prefix. Setting <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; also has other effects. See the documentation for that variable for more.</p>
<p>These variables are especially useful when cross-compiling to point to the root directory of the target environment and CMake will search there too. By default at first the directories listed in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; are searched, then the <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; directory is searched, and then the non-rooted directories will be searched. The default behavior can be adjusted by setting <b>CMAKE_FIND_ROOT_PATH_MODE_INCLUDE</b> &lt;#variable:CMAKE_FIND_ROOT_PATH_MODE_INCLUDE&gt;. This behavior can be manually overridden on a per-call basis using options:</p> <dl> 
<dt><b><b>CMAKE_FIND_ROOT_PATH_BOTH</b></b></dt> 
<dd>Search in the order described above.</dd> 
<dt><b><b>NO_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Do not use the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; variable.</dd> 
<dt><b><b>ONLY_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Search only the re-rooted directories and directories below <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt;.</dd>
</dl><p>The default search order is designed to be most-specific to least-specific for common use cases. Projects may override the order by simply calling the command multiple times and using the <b>NO_*</b> options:</p> 
<pre>find_path (&lt;VAR&gt; NAMES name PATHS &lt;paths&gt;... NO_DEFAULT_PATH)
find_path (&lt;VAR&gt; NAMES name)
</pre>
<p>Once one of the calls succeeds the result variable will be set and stored in the cache so that no call will search again.</p>
<p>When searching for frameworks, if the file is specified as <b>A/b.h</b>, then the framework search will look for <b>A.framework/Headers/b.h</b>. If that is found the path will be set to the path to the framework. CMake will convert this to the correct <b>-F</b> option to include the file.</p> <h3>find_program</h3>
<p>A short-hand signature is:</p> 
<pre>find_program (&lt;VAR&gt; &lt;name&gt; [&lt;path&gt;...])
</pre>
<p>The general signature is:</p> 
<pre>find_program (
          &lt;VAR&gt;
          {&lt;name&gt; | NAMES &lt;name&gt;... [NAMES_PER_DIR]}
          [HINTS {&lt;path&gt; | ENV &lt;var&gt;}...]
          [PATHS {&lt;path&gt; | ENV &lt;var&gt;}...]
          [REGISTRY_VIEW {64|32|64_32|32_64|HOST|TARGET|BOTH}]
          [PATH_SUFFIXES &lt;suffix&gt;...]
          [VALIDATOR &lt;function&gt;]
          [DOC &quot;cache documentation string&quot;]
          [NO_CACHE]
          [REQUIRED|OPTIONAL]
          [NO_DEFAULT_PATH]
          [NO_PACKAGE_ROOT_PATH]
          [NO_CMAKE_PATH]
          [NO_CMAKE_ENVIRONMENT_PATH]
          [NO_SYSTEM_ENVIRONMENT_PATH]
          [NO_CMAKE_SYSTEM_PATH]
          [NO_CMAKE_INSTALL_PREFIX]
          [CMAKE_FIND_ROOT_PATH_BOTH |
           ONLY_CMAKE_FIND_ROOT_PATH |
           NO_CMAKE_FIND_ROOT_PATH]
         )
</pre>
<p>This command is used to find a program.</p>
<p>Prior to searching, find_program checks if variable <b>&lt;VAR&gt;</b> is defined. If the variable is not defined, the search will be performed. If the variable is defined and its value is <b>NOTFOUND</b>, or ends in <b>-NOTFOUND</b>, the search will be performed. If the variable contains any other value the search is not performed.</p> <p><b>Note:</b></p> <p><b>VAR</b> is considered defined if it is available in the current scope. See the <a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7) variables &lt;#cmake-language-variables&gt; documentation for details on scopes, and the interaction of normal variables and cache entries.</p><p>The results of the search will be stored in a cache entry named <b>&lt;VAR&gt;</b>. Future calls to find_program will inspect this cache entry when specifying the same <b>&lt;VAR&gt;</b>. This optimization ensures successful searches will not be repeated unless the cache entry is <b>unset()</b> &lt;#command:unset&gt;.</p>
<p>If the program is found the recorded value in cache entry <b>&lt;VAR&gt;</b> will be the result of the search. If nothing is found, the recorded value will be <b>&lt;VAR&gt;-NOTFOUND</b>.</p>
<p>Options include:</p> <dl> 
<dt><b><b>NAMES</b></b></dt> 
<dd>Specify one or more possible names for the program. <p>When using this to specify names with and without a version suffix, we recommend specifying the unversioned name first so that locally-built packages can be found before those provided by distributions.</p> </dd> 
<dt><b><b>HINTS</b>, <b>PATHS</b></b></dt> 
<dd>Specify directories to search in addition to the default locations. The <b>ENV var</b> sub-option reads paths from a system environment variable. <p>Changed in version 3.24: On <b>Windows</b> platform, it is possible to include registry queries as part of the directories, using a dedicated syntax &lt;#find-using-windows-registry&gt;. Such specifications will be ignored on all other platforms.</p>  </dd> 
<dt><b><b>REGISTRY_VIEW</b></b></dt> 
<dd>Added in version 3.24.  <p>Specify which registry views must be queried. This option is only meaningful on <b>Windows</b> platforms and will be ignored on other ones. When not specified, the <b>BOTH</b> view is used when the <b>CMP0134</b> &lt;#policy:CMP0134&gt; policy is <b>NEW</b>. Refer to <b>CMP0134</b> &lt;#policy:CMP0134&gt; for the default view when the policy is <b>OLD</b>.</p> </dd>
</dl> <dl> 
<dt><b><b>64</b></b></dt> 
<dd>Query the 64-bit registry. On 32-bit Windows, it always returns the string <b>/REGISTRY-NOTFOUND</b>.</dd> 
<dt><b><b>32</b></b></dt> 
<dd>Query the 32-bit registry.</dd> 
<dt><b><b>64_32</b></b></dt> 
<dd>Query both views (<b>64</b> and <b>32</b>) and generate a path for each.</dd> 
<dt><b><b>32_64</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>) and generate a path for each.</dd> 
<dt><b><b>HOST</b></b></dt> 
<dd>Query the registry matching the architecture of the host: <b>64</b> on 64-bit Windows and <b>32</b> on 32-bit Windows.</dd> 
<dt><b><b>TARGET</b></b></dt> 
<dd>Query the registry matching the architecture specified by the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable. If not defined, fall back to <b>HOST</b> view.</dd> 
<dt><b><b>BOTH</b></b></dt> 
<dd>Query both views (<b>32</b> and <b>64</b>). The order depends on the following rules: If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is defined, use the following view depending on the content of this variable:</dd>
</dl> <ul> <li><b>8</b>: <b>64_32</b></li> <li><b>4</b>: <b>32_64</b></li>
</ul>
<p>If the <b>CMAKE_SIZEOF_VOID_P</b> &lt;#variable:CMAKE_SIZEOF_VOID_P&gt; variable is not defined, rely on the architecture of the host:</p> <ul> <li>64-bit: <b>64_32</b></li> <li>32-bit: <b>32</b></li>
</ul>
<dl> 
<dt><b><b>PATH_SUFFIXES</b></b></dt> 
<dd>Specify additional subdirectories to check below each directory location otherwise considered.</dd> 
<dt><b><b>VALIDATOR</b></b></dt> 
<dd>Added in version 3.25.  <p>Specify a <b>function()</b> &lt;#command:function&gt; to be called for each candidate item found (a <b>macro()</b> &lt;#command:macro&gt; cannot be provided, that will result in an error). Two arguments will be passed to the validator function: the name of a result variable, and the absolute path to the candidate item. The item will be accepted and the search will end unless the function sets the value in the result variable to false in the calling scope. The result variable will hold a true value when the validator function is entered.</p> </dd>
</dl> 
<pre>function(my_check validator_result_var item)
  if(NOT item MATCHES ...)
    set(${validator_result_var} FALSE PARENT_SCOPE)
  endif()
endfunction()
find_program (result NAMES ... VALIDATOR my_check)
</pre>
<p>Note that if a cached result is used, the search is skipped and any <b>VALIDATOR</b> is ignored. The cached result is not required to pass the validation function.</p>
<dl> 
<dt><b><b>DOC</b></b></dt> 
<dd>Specify the documentation string for the <b>&lt;VAR&gt;</b> cache entry.</dd> 
<dt><b><b>NO_CACHE</b></b></dt> 
<dd>Added in version 3.21.  <p>The result of the search will be stored in a normal variable rather than a cache entry.</p> <p><b>Note:</b></p> </dd>
</dl> <p>find_program will still check for <b>&lt;VAR&gt;</b> as usual, checking first for a variable, and then a cache entry. If either indicate a previous successful search, the search will not be performed.</p><p><b>Warning:</b></p> <p>This option should be used with caution because it can greatly increase the cost of repeated configure steps.</p><dl> 
<dt><b><b>REQUIRED</b></b></dt> 
<dd>Added in version 3.18.  <p>Stop processing with an error message if nothing is found, otherwise the search will be attempted again the next time find_program is invoked with the same variable.</p> <p>Added in version 4.1: Every find_program command will be treated as <b>REQUIRED</b> when the <b>CMAKE_FIND_REQUIRED</b> &lt;#variable:CMAKE_FIND_REQUIRED&gt; variable is enabled.</p>  </dd> 
<dt><b><b>OPTIONAL</b></b></dt> 
<dd>Added in version 4.1.  <p>Ignore the value of <b>CMAKE_FIND_REQUIRED</b> &lt;#variable:CMAKE_FIND_REQUIRED&gt; and continue without an error message if nothing is found. Incompatible with <b>REQUIRED</b>.</p> </dd>
</dl><p>If <b>NO_DEFAULT_PATH</b> is specified, then no additional paths are added to the search. If <b>NO_DEFAULT_PATH</b> is not specified, the search process is as follows:</p> <dl> 
<dt>1.</dt> 
<dd>If called from within a find module or any other script loaded by a call to <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt;, search prefixes unique to the current package being found. See policy <b>CMP0074</b> &lt;#policy:CMP0074&gt;. <p>Added in version 3.12.</p>  <p>Specifically, search paths specified by the following variables, in order:</p> </dd>
</dl> <dl> 
<dt>a.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>b.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#variable:&lt;PACKAGENAME&gt;_ROOT&gt; CMake variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd> 
<dt>c.</dt> 
<dd><b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable, where <b>&lt;PackageName&gt;</b> is the case-preserved package name.</dd> 
<dt>d.</dt> 
<dd><b>&lt;PACKAGENAME&gt;_ROOT</b> &lt;#envvar:&lt;PACKAGENAME&gt;_ROOT&gt; environment variable, where <b>&lt;PACKAGENAME&gt;</b> is the upper-cased package name. See policy <b>CMP0144</b> &lt;#policy:CMP0144&gt;. <p>Added in version 3.27.</p>  </dd>
</dl>
<p>The package root variables are maintained as a stack, so if called from nested find modules or config packages, root paths from the parent's find module or config package will be searched after paths from the current module or package. In other words, the search order would be <b>&lt;CurrentPackage&gt;_ROOT</b>, <b>ENV{&lt;CurrentPackage&gt;_ROOT}</b>, <b>&lt;ParentPackage&gt;_ROOT</b>, <b>ENV{&lt;ParentPackage&gt;_ROOT}</b>, etc. This can be skipped if <b>NO_PACKAGE_ROOT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_PACKAGE_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_USE_PACKAGE_ROOT_PATH&gt; to <b>FALSE</b>.</p> <dl> 
<dt>•</dt> 
<dd><b>&lt;prefix&gt;/[s]bin</b> for each <b>&lt;prefix&gt;</b> in the <b>&lt;PackageName&gt;_ROOT</b> &lt;#variable:&lt;PackageName&gt;_ROOT&gt; CMake variable and the <b>&lt;PackageName&gt;_ROOT</b> &lt;#envvar:&lt;PackageName&gt;_ROOT&gt; environment variable if called from within a find module loaded by <b>find_package(&lt;PackageName&gt;)</b> &lt;#command:find_package&gt;</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>Search paths specified in cmake-specific cache variables. These are intended to be used on the command line with a <b>-DVAR=value</b>. The values are interpreted as semicolon-separated lists &lt;#cmake-language-lists&gt;. This can be skipped if <b>NO_CMAKE_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/[s]bin</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_PREFIX_PATH</b> &lt;#variable:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_PROGRAM_PATH</b> &lt;#variable:CMAKE_PROGRAM_PATH&gt;</li> <li><b>CMAKE_APPBUNDLE_PATH</b> &lt;#variable:CMAKE_APPBUNDLE_PATH&gt;</li>
</ul>
<dl> 
<dt>3.</dt> 
<dd>Search paths specified in cmake-specific environment variables. These are intended to be set in the user's shell configuration, and therefore use the host's native path separator (<b>;</b> on Windows and <b>:</b> on UNIX). This can be skipped if <b>NO_CMAKE_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_ENVIRONMENT_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/[s]bin</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_PREFIX_PATH</b> &lt;#envvar:CMAKE_PREFIX_PATH&gt;</li> <li><b>CMAKE_PROGRAM_PATH</b> &lt;#envvar:CMAKE_PROGRAM_PATH&gt;</li> <li><b>CMAKE_APPBUNDLE_PATH</b> &lt;#envvar:CMAKE_APPBUNDLE_PATH&gt;</li>
</ul>
<dl> 
<dt>4.</dt> 
<dd>Search the paths specified by the <b>HINTS</b> option. These should be paths computed by system introspection, such as a hint provided by the location of another item already found. Hard-coded guesses should be specified with the <b>PATHS</b> option.</dd> 
<dt>5.</dt> 
<dd>Search the standard system environment variables. This can be skipped if <b>NO_SYSTEM_ENVIRONMENT_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH</b> &lt;#variable:CMAKE_FIND_USE_SYSTEM_ENVIRONMENT_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The directories in <b>PATH</b> itself.</dd>
</dl>

<dl> 
<dt>6.</dt> 
<dd>Search cmake variables defined in the Platform files for the current system. The searching of <b>CMAKE_INSTALL_PREFIX</b> and <b>CMAKE_STAGING_PREFIX</b> can be skipped if <b>NO_CMAKE_INSTALL_PREFIX</b> is passed or by setting the <b>CMAKE_FIND_USE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_FIND_USE_INSTALL_PREFIX&gt; to <b>FALSE</b>. All these locations can be skipped if <b>NO_CMAKE_SYSTEM_PATH</b> is passed or by setting the <b>CMAKE_FIND_USE_CMAKE_SYSTEM_PATH</b> &lt;#variable:CMAKE_FIND_USE_CMAKE_SYSTEM_PATH&gt; to <b>FALSE</b>.</dd>
</dl> <ul> <li><b>&lt;prefix&gt;/[s]bin</b> for each <b>&lt;prefix&gt;</b> in <b>CMAKE_SYSTEM_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_PREFIX_PATH&gt;</li> <li><b>CMAKE_SYSTEM_PROGRAM_PATH</b> &lt;#variable:CMAKE_SYSTEM_PROGRAM_PATH&gt;</li> <li><b>CMAKE_SYSTEM_APPBUNDLE_PATH</b> &lt;#variable:CMAKE_SYSTEM_APPBUNDLE_PATH&gt;</li>
</ul>
<p>The platform paths that these variables contain are locations that typically include installed software. An example being <b>/usr/local</b> for UNIX based platforms.</p>
<dl> 
<dt>7.</dt> 
<dd>Search the paths specified by the PATHS option or in the short-hand version of the command. These are typically hard-coded guesses.</dd>
</dl><p>The <b>CMAKE_IGNORE_PATH</b> &lt;#variable:CMAKE_IGNORE_PATH&gt;, <b>CMAKE_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_IGNORE_PREFIX_PATH&gt;, <b>CMAKE_SYSTEM_IGNORE_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PATH&gt; and <b>CMAKE_SYSTEM_IGNORE_PREFIX_PATH</b> &lt;#variable:CMAKE_SYSTEM_IGNORE_PREFIX_PATH&gt; variables can also cause some of the above locations to be ignored.</p>
<p>Added in version 3.16: Added <b>CMAKE_FIND_USE_&lt;CATEGORY&gt;_PATH</b> variables to globally disable various search locations.</p>

<p>On macOS the <b>CMAKE_FIND_FRAMEWORK</b> &lt;#variable:CMAKE_FIND_FRAMEWORK&gt; and <b>CMAKE_FIND_APPBUNDLE</b> &lt;#variable:CMAKE_FIND_APPBUNDLE&gt; variables determine the order of preference between Apple-style and unix-style package components.</p>
<p>The CMake variable <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; specifies one or more directories to be prepended to all other search directories. This effectively &quot;re-roots&quot; the entire search under given locations. Paths which are descendants of the <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt; are excluded from this re-rooting, because that variable is always a path on the host system. By default the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; is empty.</p>
<p>The <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable can also be used to specify exactly one directory to use as a prefix. Setting <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; also has other effects. See the documentation for that variable for more.</p>
<p>These variables are especially useful when cross-compiling to point to the root directory of the target environment and CMake will search there too. By default at first the directories listed in <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; are searched, then the <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; directory is searched, and then the non-rooted directories will be searched. The default behavior can be adjusted by setting <b>CMAKE_FIND_ROOT_PATH_MODE_PROGRAM</b> &lt;#variable:CMAKE_FIND_ROOT_PATH_MODE_PROGRAM&gt;. This behavior can be manually overridden on a per-call basis using options:</p> <dl> 
<dt><b><b>CMAKE_FIND_ROOT_PATH_BOTH</b></b></dt> 
<dd>Search in the order described above.</dd> 
<dt><b><b>NO_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Do not use the <b>CMAKE_FIND_ROOT_PATH</b> &lt;#variable:CMAKE_FIND_ROOT_PATH&gt; variable.</dd> 
<dt><b><b>ONLY_CMAKE_FIND_ROOT_PATH</b></b></dt> 
<dd>Search only the re-rooted directories and directories below <b>CMAKE_STAGING_PREFIX</b> &lt;#variable:CMAKE_STAGING_PREFIX&gt;.</dd>
</dl><p>The default search order is designed to be most-specific to least-specific for common use cases. Projects may override the order by simply calling the command multiple times and using the <b>NO_*</b> options:</p> 
<pre>find_program (&lt;VAR&gt; NAMES name PATHS &lt;paths&gt;... NO_DEFAULT_PATH)
find_program (&lt;VAR&gt; NAMES name)
</pre>
<p>Once one of the calls succeeds the result variable will be set and stored in the cache so that no call will search again.</p>
<p>When more than one value is given to the <b>NAMES</b> option this command by default will consider one name at a time and search every directory for it. The <b>NAMES_PER_DIR</b> option tells this command to consider one directory at a time and search for all names in it.</p>
<p>The set of files considered to be programs is platform-specific:</p> <ul> <li>On Windows, filename suffixes are considered in order <b>.com</b>, <b>.exe</b>, and no suffix.</li> <li>On non-Windows systems, no filename suffix is considered, but files must have execute permission (see policy <b>CMP0109</b> &lt;#policy:CMP0109&gt;).</li>
</ul><p>To search for scripts, specify an extension explicitly:</p> 
<pre>if(WIN32)
  set(_script_suffix .bat)
else()
  set(_script_suffix .sh)
endif()
find_program(MY_SCRIPT NAMES my_script${_script_suffix})
</pre>
<h3>foreach</h3>
<p>Evaluate a group of commands for each value in a list.</p> 
<pre>foreach(&lt;loop_var&gt; &lt;items&gt;)
  &lt;commands&gt;
endforeach()
</pre>
<p>where <b>&lt;items&gt;</b> is a list of items that are separated by semicolon or whitespace. All commands between <b>foreach</b> and the matching <b>endforeach</b> are recorded without being invoked. Once the <b>endforeach</b> is evaluated, the recorded list of commands is invoked once for each item in <b>&lt;items&gt;</b>. At the beginning of each iteration the variable <b>&lt;loop_var&gt;</b> will be set to the value of the current item.</p>
<p>The scope of <b>&lt;loop_var&gt;</b> is restricted to the loop scope. See policy <b>CMP0124</b> &lt;#policy:CMP0124&gt; for details.</p>
<p>The commands <b>break()</b> &lt;#command:break&gt; and <b>continue()</b> &lt;#command:continue&gt; provide means to escape from the normal control flow.</p>
<p>Per legacy, the <b>endforeach()</b> &lt;#command:endforeach&gt; command admits an optional <b>&lt;loop_var&gt;</b> argument. If used, it must be a verbatim repeat of the argument of the opening <b>foreach</b> command.</p> 
<pre>foreach(&lt;loop_var&gt; RANGE &lt;stop&gt;)
</pre>
<p>In this variant, <b>foreach</b> iterates over the numbers 0, 1, ... up to (and including) the nonnegative integer <b>&lt;stop&gt;</b>.</p> 
<pre>foreach(&lt;loop_var&gt; RANGE &lt;start&gt; &lt;stop&gt; [&lt;step&gt;])
</pre>
<p>In this variant, <b>foreach</b> iterates over the numbers from <b>&lt;start&gt;</b> up to at most <b>&lt;stop&gt;</b> in steps of <b>&lt;step&gt;</b>. If <b>&lt;step&gt;</b> is not specified, then the step size is 1. The three arguments <b>&lt;start&gt;</b> <b>&lt;stop&gt;</b> <b>&lt;step&gt;</b> must all be nonnegative integers, and <b>&lt;stop&gt;</b> must not be smaller than <b>&lt;start&gt;</b>; otherwise you enter the danger zone of undocumented behavior that may change in future releases.</p> 
<pre>foreach(&lt;loop_var&gt; IN [LISTS [&lt;lists&gt;]] [ITEMS [&lt;items&gt;]])
</pre>
<p>In this variant, <b>&lt;lists&gt;</b> is a whitespace or semicolon separated list of list-valued variables. The <b>foreach</b> command iterates over each item in each given list. The <b>&lt;items&gt;</b> following the <b>ITEMS</b> keyword are processed as in the first variant of the <b>foreach</b> command. The forms <b>LISTS A</b> and <b>ITEMS ${A}</b> are equivalent. If no <b>&lt;lists&gt;</b> or <b>&lt;items&gt;</b> are given, the body of the loop will never be executed (i.e., it is processed as empty).</p>
<p>The following example shows how the <b>LISTS</b> option is processed:</p> 
<pre>set(A 0;1)
set(B 2 3)
set(C &quot;4 5&quot;)
set(D 6;7 8)
set(E &quot;&quot;)
foreach(X IN LISTS A B C D E)
    message(STATUS &quot;X=${X}&quot;)
endforeach()
</pre>
<p>yields:</p> 
<pre>-- X=0
-- X=1
-- X=2
-- X=3
-- X=4 5
-- X=6
-- X=7
-- X=8
</pre>

<pre>foreach(&lt;loop_var&gt;... IN ZIP_LISTS &lt;lists&gt;)
</pre>
<p>Added in version 3.17.</p>

<p>In this variant, <b>&lt;lists&gt;</b> is a whitespace or semicolon separated list of list-valued variables. The <b>foreach</b> command iterates over each list simultaneously setting the iteration variables as follows:</p> <ul> <li>if a single <b>loop_var</b> is given, then it sets a series of <b>loop_var_N</b> variables to the current item from the corresponding list;</li> <li>if multiple variable names are passed, it sets each variable to the current item from the corresponding list. The number of iteration variables must match the number of list variables.</li>
</ul><p>If no <b>&lt;lists&gt;</b> are given, the body of the loop will never be executed (i.e., it is processed as empty).</p>
<p>The following example shows how the <b>ZIP_LISTS</b> option is processed:</p> 
<pre>list(APPEND English one two three four)
list(APPEND Bahasa satu dua tiga)
foreach(num IN ZIP_LISTS English Bahasa)
    message(STATUS &quot;num_0=${num_0}, num_1=${num_1}&quot;)
endforeach()
foreach(en ba IN ZIP_LISTS English Bahasa)
    message(STATUS &quot;en=${en}, ba=${ba}&quot;)
endforeach()
</pre>
<p>yields:</p> 
<pre>-- num_0=one, num_1=satu
-- num_0=two, num_1=dua
-- num_0=three, num_1=tiga
-- num_0=four, num_1=
-- en=one, ba=satu
-- en=two, ba=dua
-- en=three, ba=tiga
-- en=four, ba=
</pre>
<h3>See Also</h3> <ul> <li><b>break()</b> &lt;#command:break&gt;</li> <li><b>continue()</b> &lt;#command:continue&gt;</li> <li><b>endforeach()</b> &lt;#command:endforeach&gt;</li> <li><b>while()</b> &lt;#command:while&gt;</li>
</ul><h3>function</h3>
<p>Start recording a function for later invocation as a command.</p> 
<pre>function(&lt;name&gt; [&lt;arg1&gt; ...])
  &lt;commands&gt;
endfunction()
</pre>
<p>Defines a function named <b>&lt;name&gt;</b> that takes arguments named <b>&lt;arg1&gt;</b>, ... The <b>&lt;commands&gt;</b> in the function definition are recorded; they are not executed until the function is invoked.</p>
<p>Per legacy, the <b>endfunction()</b> &lt;#command:endfunction&gt; command admits an optional <b>&lt;name&gt;</b> argument. If used, it must be a verbatim repeat of the argument of the opening <b>function</b> command.</p>
<p>A function opens a new scope: see <b>set(var PARENT_SCOPE)</b> &lt;#command:set&gt; for details.</p>
<p>See the <b>cmake_policy()</b> &lt;#command:cmake_policy&gt; command documentation for the behavior of policies inside functions.</p>
<p>See the <b>macro()</b> &lt;#command:macro&gt; command documentation for differences between CMake functions and macros.</p> <h3>Invocation</h3>
<p>The function invocation is case-insensitive. A function defined as</p> 
<pre>function(foo)
  &lt;commands&gt;
endfunction()
</pre>
<p>can be invoked through any of</p> 
<pre>foo()
Foo()
FOO()
cmake_language(CALL foo)
</pre>
<p>and so on. However, it is strongly recommended to stay with the case chosen in the function definition. Typically functions use all-lowercase names.</p>
<p>Added in version 3.18: The <b>cmake_language(CALL ...)</b> &lt;#command:cmake_language&gt; command can also be used to invoke the function.</p>
 <h3>Arguments</h3>
<p>When the function is invoked, the recorded <b>&lt;commands&gt;</b> are first modified by replacing formal parameters (<b>${arg1}</b>, ...) with the arguments passed, and then invoked as normal commands.</p>
<p>In addition to referencing the formal parameters you can reference the <b>ARGC</b> variable which will be set to the number of arguments passed into the function as well as <b>ARGV0</b>, <b>ARGV1</b>, <b>ARGV2</b>, ... which will have the actual values of the arguments passed in. This facilitates creating functions with optional arguments.</p>
<p>Furthermore, <b>ARGV</b> holds the list of all arguments given to the function and <b>ARGN</b> holds the list of arguments past the last expected argument. Referencing to <b>ARGV#</b> arguments beyond <b>ARGC</b> have undefined behavior. Checking that <b>ARGC</b> is greater than <b>#</b> is the only way to ensure that <b>ARGV#</b> was passed to the function as an extra argument.</p> <h3>See Also</h3> <ul> <li><b>cmake_parse_arguments()</b> &lt;#command:cmake_parse_arguments&gt;</li> <li><b>endfunction()</b> &lt;#command:endfunction&gt;</li> <li><b>return()</b> &lt;#command:return&gt;</li>
</ul><h3>get_cmake_property</h3>
<p>Get a global property of the CMake instance.</p> 
<pre>get_cmake_property(&lt;variable&gt; &lt;property&gt;)
</pre>
<p>Gets a global property from the CMake instance. The value of the <b>&lt;property&gt;</b> is stored in the specified <b>&lt;variable&gt;</b>. If the property is not found, <b>&lt;variable&gt;</b> will be set to <b>NOTFOUND</b>. See the <b><a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)&gt; manual for available properties.</p>
<p>In addition to global properties, this command (for historical reasons) also supports the <b>VARIABLES</b> &lt;#prop_dir:VARIABLES&gt; and <b>MACROS</b> &lt;#prop_dir:MACROS&gt; directory properties. It also supports a special <b>COMPONENTS</b> global property that lists the components given to the <b>install()</b> &lt;#command:install&gt; command.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>the <b>get_property()</b> &lt;#command:get_property&gt; command <b>GLOBAL</b> option</dd>
</dl><h3>get_directory_property</h3>
<p>Get a property of <b>DIRECTORY</b> scope.</p> 
<pre>get_directory_property(&lt;variable&gt; [DIRECTORY &lt;dir&gt;] &lt;prop-name&gt;)
</pre>
<p>Stores a property of directory scope in the named <b>&lt;variable&gt;</b>.</p>
<p>The <b>DIRECTORY</b> argument specifies another directory from which to retrieve the property value instead of the current directory. Relative paths are treated as relative to the current source directory. CMake must already know about the directory, either by having added it through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or being the top level directory.</p>
<p>Added in version 3.19: <b>&lt;dir&gt;</b> may reference a binary directory.</p>

<p>If the property is not defined for the nominated directory scope, an empty string is returned. In the case of <b>INHERITED</b> properties, if the property is not found for the nominated directory scope, the search will chain to a parent scope as described for the <b>define_property()</b> &lt;#command:define_property&gt; command.</p> 
<pre>get_directory_property(&lt;variable&gt; [DIRECTORY &lt;dir&gt;]
                       DEFINITION &lt;var-name&gt;)
</pre>
<p>Get a variable definition from a directory. This form is useful to get a variable definition from another directory.</p> <h3>See Also</h3> <ul> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li>the more general <b>get_property()</b> &lt;#command:get_property&gt; command</li>
</ul><h3>get_filename_component</h3>
<p>Get a specific component of a full filename.</p>
<p>Changed in version 3.20: This command has been superseded by the <b>cmake_path()</b> &lt;#command:cmake_path&gt; command, except for <b>REALPATH</b>, which is now offered by <b>file(REAL_PATH)</b> &lt;#real-path&gt;, and <b>PROGRAM</b>, now available in <b>separate_arguments(PROGRAM)</b> &lt;#command:separate_arguments&gt;.</p>

<p>Changed in version 3.24: The undocumented feature offering the capability to query the <b>Windows</b> registry is superseded by the <b>cmake_host_system_information(QUERY WINDOWS_REGISTRY)</b> &lt;#query-windows-registry&gt; command.</p>
 
<pre>get_filename_component(&lt;var&gt; &lt;FileName&gt; &lt;mode&gt; [CACHE])
</pre>
<p>Sets <b>&lt;var&gt;</b> to a component of <b>&lt;FileName&gt;</b>, where <b>&lt;mode&gt;</b> is one of:</p> <ul> <li><b>DIRECTORY</b> - directory without file name.</li> <li><b>NAME</b> - file name without directory.</li> <li><b>EXT</b> - file name longest extension (<b>.b.c</b> from <b>d/a.b.c</b>).</li> <li><b>NAME_WE</b> - file name with neither the directory nor the longest extension.</li> <li><b>LAST_EXT</b> - file name last extension (<b>.c</b> from <b>d/a.b.c</b>).</li> <li><b>NAME_WLE</b> - file name with neither the directory nor the last extension.</li> <li><b>PATH</b> - legacy alias for <b>DIRECTORY</b> (use for CMake &lt;= 2.8.11).</li>
</ul><p>Added in version 3.14: Added the <b>LAST_EXT</b> and <b>NAME_WLE</b> modes.</p>

<p>Paths are returned with forward slashes and have no trailing slashes. If the optional <b>CACHE</b> argument is specified, the result variable is added to the cache.</p> 
<pre>get_filename_component(&lt;var&gt; &lt;FileName&gt; &lt;mode&gt; [BASE_DIR &lt;dir&gt;] [CACHE])
</pre>
<p>Added in version 3.4.</p>

<p>Sets <b>&lt;var&gt;</b> to the absolute path of <b>&lt;FileName&gt;</b>, where <b>&lt;mode&gt;</b> is one of:</p> <ul> <li><b>ABSOLUTE</b> - full path to file.</li> <li><b>REALPATH</b> - full path to existing file with symlinks resolved.</li>
</ul><p>If the provided <b>&lt;FileName&gt;</b> is a relative path, it is evaluated relative to the given base directory <b>&lt;dir&gt;</b>. If no base directory is provided, the default base directory will be <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;.</p>
<p>Paths are returned with forward slashes and have no trailing slashes. If the optional <b>CACHE</b> argument is specified, the result variable is added to the cache.</p> 
<pre>get_filename_component(&lt;var&gt; &lt;FileName&gt; PROGRAM [PROGRAM_ARGS &lt;arg_var&gt;] [CACHE])
</pre>
<p>The program in <b>&lt;FileName&gt;</b> will be found in the system search path or left as a full path. If <b>PROGRAM_ARGS</b> is present with <b>PROGRAM</b>, then any command-line arguments present in the <b>&lt;FileName&gt;</b> string are split from the program name and stored in <b>&lt;arg_var&gt;</b>. This is used to separate a program name from its arguments in a command line string.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>cmake_path()</b> &lt;#command:cmake_path&gt;</dd>
</dl><h3>get_property</h3>
<p>Get a property.</p> 
<pre>get_property(&lt;variable&gt;
             &lt;GLOBAL                                                  |
              DIRECTORY [&lt;dir&gt;]                                       |
              TARGET    &lt;target&gt;                                      |
              FILE_SET  &lt;file_set&gt; TARGET &lt;target&gt;                    |
              SOURCE    &lt;source&gt;
                        [DIRECTORY &lt;dir&gt; | TARGET_DIRECTORY &lt;target&gt;] |
              INSTALL   &lt;file&gt;                                        |
              TEST      &lt;test&gt;
                        [DIRECTORY &lt;dir&gt;]                             |
              CACHE     &lt;entry&gt;                                       |
              VARIABLE&gt;
             PROPERTY &lt;name&gt;
             [SET | DEFINED | BRIEF_DOCS | FULL_DOCS])
</pre>
<p>Gets one property from one object in a scope.</p>
<p>The first argument specifies the variable in which to store the result. The second argument determines the scope from which to get the property. It must be one of the following:</p> <dl> 
<dt><b><b>GLOBAL</b></b></dt> 
<dd>Scope is unique and does not accept a name.</dd> 
<dt><b><b>DIRECTORY</b></b></dt> 
<dd>Scope defaults to the current directory, but another directory (already processed by CMake) may be named by the full or relative path <b>&lt;dir&gt;</b>. Relative paths are treated as relative to the current source directory. See also the <b>get_directory_property()</b> &lt;#command:get_directory_property&gt; command. <p>Added in version 3.19: <b>&lt;dir&gt;</b> may reference a binary directory.</p>  </dd> 
<dt><b><b>TARGET</b></b></dt> 
<dd>Scope must name one existing target. See also the <b>get_target_property()</b> &lt;#command:get_target_property&gt; command.</dd> 
<dt><b><b>FILE_SET</b></b></dt> 
<dd>Added in version 4.3.  <p>Scope must name one existing file set.</p> <p>The following option is required:</p> </dd>
</dl> <dl> 
<dt><b><b>TARGET &lt;target&gt;</b></b></dt> 
<dd>The target to which the file set is attached.</dd>
</dl>
<dl> 
<dt><b><b>SOURCE</b></b></dt> 
<dd>Scope must name one source file. By default, the source file's property will be read from the current source directory's scope. <p>Added in version 3.18: Directory scope can be overridden with one of the following sub-options:</p> </dd>
</dl> <dl> 
<dt><b><b>DIRECTORY &lt;dir&gt;</b></b></dt> 
<dd>The source file property will be read from the <b>&lt;dir&gt;</b> directory's scope. CMake must already know about the directory, either by having added it through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or <b>&lt;dir&gt;</b> being the top level directory. Relative paths are treated as relative to the current source directory. <p>Added in version 3.19: <b>&lt;dir&gt;</b> may reference a binary directory.</p>  </dd> 
<dt><b><b>TARGET_DIRECTORY &lt;target&gt;</b></b></dt> 
<dd>The source file property will be read from the directory scope in which <b>&lt;target&gt;</b> was created (<b>&lt;target&gt;</b> must therefore already exist).</dd>
</dl>

<p>See also the <b>get_source_file_property()</b> &lt;#command:get_source_file_property&gt; command.</p>
<dl> 
<dt><b><b>INSTALL</b></b></dt> 
<dd>Added in version 3.1.  <p>Scope must name one installed file path.</p> </dd> 
<dt><b><b>TEST</b></b></dt> 
<dd>Scope must name one existing test. See also the <b>get_test_property()</b> &lt;#command:get_test_property&gt; command. <p>Added in version 3.28: Directory scope can be overridden with the following sub-option:</p> </dd>
</dl> <dl> 
<dt><b><b>DIRECTORY &lt;dir&gt;</b></b></dt> 
<dd>The test property will be read from the <b>&lt;dir&gt;</b> directory's scope. CMake must already know about the directory, either by having added it through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or <b>&lt;dir&gt;</b> being the top level directory. Relative paths are treated as relative to the current source directory. <b>&lt;dir&gt;</b> may reference a binary directory.</dd>
</dl>

<dl> 
<dt><b><b>CACHE</b></b></dt> 
<dd>Scope must name one cache entry.</dd> 
<dt><b><b>VARIABLE</b></b></dt> 
<dd>Scope is unique and does not accept a name.</dd>
</dl><p>The required <b>PROPERTY</b> option is immediately followed by the name of the property to get. If the property is not set, the named <b>&lt;variable&gt;</b> will be unset in the calling scope upon return, although some properties support inheriting from a parent scope if defined to behave that way (see <b>define_property()</b> &lt;#command:define_property&gt;).</p>
<p>If the <b>SET</b> option is given, the variable is set to a boolean value indicating whether the property has been set. If the <b>DEFINED</b> option is given, the variable is set to a boolean value indicating whether the property has been defined, such as with the <b>define_property()</b> &lt;#command:define_property&gt; command.</p>
<p>If <b>BRIEF_DOCS</b> or <b>FULL_DOCS</b> is given, then the variable is set to a string containing documentation for the requested property. If documentation is requested for a property that has not been defined, <b>NOTFOUND</b> is returned.</p>
<p><b>Note:</b></p> <p>The <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; source file property may be globally visible. See its documentation for details.</p><h3>See Also</h3> <ul> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li><b>set_property()</b> &lt;#command:set_property&gt;</li>
</ul><h3>if</h3>
<p>Conditionally execute a group of commands.</p> <h3>Synopsis</h3> 
<pre>if(&lt;condition&gt;)
  &lt;commands&gt;
elseif(&lt;condition&gt;) # optional block, can be repeated
  &lt;commands&gt;
else()              # optional block
  &lt;commands&gt;
endif()
</pre>
<p>Evaluates the <b>condition</b> argument of the <b>if</b> clause according to the Condition syntax described below. If the result is true, then the <b>commands</b> in the <b>if</b> block are executed. Otherwise, optional <b>elseif</b> blocks are processed in the same way. Finally, if no <b>condition</b> is true, <b>commands</b> in the optional <b>else</b> block are executed.</p>
<p>Per legacy, the <b>else()</b> &lt;#command:else&gt; and <b>endif()</b> &lt;#command:endif&gt; commands admit an optional <b>&lt;condition&gt;</b> argument. If used, it must be a verbatim repeat of the argument of the opening <b>if</b> command.</p> <h3>Condition Syntax</h3>
<p>The following syntax applies to the <b>condition</b> argument of the <b>if</b>, <b>elseif</b> and <b>while()</b> &lt;#command:while&gt; clauses.</p>
<p>Compound conditions are evaluated in the following order of precedence:</p> <dl> 
<dt>1.</dt> 
<dd>Parentheses.</dd> 
<dt>2.</dt> 
<dd>Unary tests such as COMMAND, POLICY, TARGET, TEST, EXISTS, IS_READABLE, IS_WRITABLE, IS_EXECUTABLE, IS_DIRECTORY, IS_SYMLINK, IS_ABSOLUTE, and DEFINED.</dd> 
<dt>3.</dt> 
<dd>Binary tests such as EQUAL, LESS, LESS_EQUAL, GREATER, GREATER_EQUAL, STREQUAL, STRLESS, STRLESS_EQUAL, STRGREATER, STRGREATER_EQUAL, VERSION_EQUAL, VERSION_LESS, VERSION_LESS_EQUAL, VERSION_GREATER, VERSION_GREATER_EQUAL, PATH_EQUAL, IN_LIST, IS_NEWER_THAN, and MATCHES.</dd> 
<dt>4.</dt> 
<dd>Unary logical operator NOT.</dd> 
<dt>5.</dt> 
<dd>Binary logical operators AND and OR, from left to right, without any short-circuit.</dd>
</dl><h3>Basic Expressions</h3> <dl> 
<dt><b>if(&lt;constant&gt;)</b></dt> 
<dd>True if the constant is <b>1</b>, <b>ON</b>, <b>YES</b>, <b>TRUE</b>, <b>Y</b>, or a non-zero number (including floating point numbers). False if the constant is <b>0</b>, <b>OFF</b>, <b>NO</b>, <b>FALSE</b>, <b>N</b>, <b>IGNORE</b>, <b>NOTFOUND</b>, the empty string, or ends in the suffix <b>-NOTFOUND</b>. Named boolean constants are case-insensitive. If the argument is not one of these specific constants, it is treated as a variable or string (see Variable Expansion further below) and one of the following two forms applies.</dd>
</dl><dl> 
<dt><b>if(&lt;variable&gt;)</b></dt> 
<dd>True if given a variable that is defined to a value that is not a false constant. False otherwise, including if the variable is undefined. Note that macro arguments are not variables. Environment Variables &lt;#cmake-language-environment-variables&gt; also cannot be tested this way, e.g. <b>if(ENV{some_var})</b> will always evaluate to false.</dd>
</dl><dl> 
<dt><b>if(&lt;string&gt;)</b></dt> 
<dd>A quoted string always evaluates to false unless:</dd>
</dl> <ul> <li>The string's value is one of the true constants, or</li> <li>in CMake versions prior to 4.0, policy <b>CMP0054</b> &lt;#policy:CMP0054&gt; is not set to <b>NEW</b> and the string's value happens to be a variable name that is affected by <b>CMP0054</b> &lt;#policy:CMP0054&gt;'s behavior.</li>
</ul>
<h3>Logic Operators</h3> <dl> 
<dt><b>if(NOT &lt;condition&gt;)</b></dt> 
<dd>True if the condition is not true.</dd>
</dl><dl> 
<dt><b>if(&lt;cond1&gt; AND &lt;cond2&gt;)</b></dt> 
<dd>True if both conditions would be considered true individually.</dd>
</dl><dl> 
<dt><b>if(&lt;cond1&gt; OR &lt;cond2&gt;)</b></dt> 
<dd>True if either condition would be considered true individually.</dd>
</dl><dl> 
<dt><b>if((condition) AND (condition OR (condition)))</b></dt> 
<dd>The conditions inside the parenthesis are evaluated first and then the remaining condition is evaluated as in the other examples. Where there are nested parenthesis the innermost are evaluated as part of evaluating the condition that contains them.</dd>
</dl><h3>Existence Checks</h3> <dl> 
<dt><b>if(COMMAND &lt;command-name&gt;)</b></dt> 
<dd>True if the given name is a command, macro or function that can be invoked.</dd>
</dl><dl> 
<dt><b>if(POLICY &lt;policy-id&gt;)</b></dt> 
<dd>True if the given name is an existing policy (of the form <b>CMP&lt;NNNN&gt;</b>).</dd>
</dl><dl> 
<dt><b>if(TARGET &lt;target-name&gt;)</b></dt> 
<dd>True if the given name is an existing logical target name created by a call to the <b>add_executable()</b> &lt;#command:add_executable&gt;, <b>add_library()</b> &lt;#command:add_library&gt;, or <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; command that has already been invoked (in any directory).</dd>
</dl><dl> 
<dt><b>if(TEST &lt;test-name&gt;)</b></dt> 
<dd>Added in version 3.3.  <p>True if the given name is an existing test name created by the <b>add_test()</b> &lt;#command:add_test&gt; command.</p> </dd>
</dl><dl> 
<dt><b>if(DEFINED &lt;name&gt;|CACHE{&lt;name&gt;}|ENV{&lt;name&gt;})</b></dt> 

</dl> <p>True if a variable, cache variable or environment variable with given <b>&lt;name&gt;</b> is defined. The value of the variable does not matter. Note the following caveats:</p>
<ul> <li>Macro arguments are not variables.</li> <li>It is not possible to test directly whether a <b>&lt;name&gt;</b> is a non-cache variable. The expression <b>if(DEFINED someName)</b> will evaluate to true if either a cache or non-cache variable <b>someName</b> exists. In comparison, the expression <b>if(DEFINED CACHE{someName})</b> will only evaluate to true if a cache variable <b>someName</b> exists. Both expressions need to be tested if you need to know whether a non-cache variable exists: <b>if(DEFINED someName AND NOT DEFINED CACHE{someName})</b>.</li>
</ul>
<p>Added in version 3.14: Added support for <b>CACHE{&lt;name&gt;}</b> variables.</p>
<dl> 
<dt><b>if(&lt;variable|string&gt; IN_LIST &lt;variable&gt;)</b></dt> 
<dd>Added in version 3.3.  <p>True if the given element is contained in the named list variable.</p> </dd>
</dl><h3>File Operations</h3> <dl> 
<dt><b>if(EXISTS &lt;path-to-file-or-directory&gt;)</b></dt> 
<dd>True if the named file or directory exists and is readable. Behavior is well-defined only for explicit full paths (a leading <b>~/</b> is not expanded as a home directory and is considered a relative path). Resolves symbolic links, i.e. if the named file or directory is a symbolic link, returns true if the target of the symbolic link exists. <p>False if the given path is an empty string.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Prefer <b>if(IS_READABLE)</b> to check file readability. <b>if(EXISTS)</b> may be changed in the future to only check file existence.</p><dl> 
<dt><b>if(IS_READABLE &lt;path-to-file-or-directory&gt;)</b></dt> 
<dd>Added in version 3.29.  <p>True if the named file or directory is readable. Behavior is well-defined only for explicit full paths (a leading <b>~/</b> is not expanded as a home directory and is considered a relative path). Resolves symbolic links, i.e. if the named file or directory is a symbolic link, returns true if the target of the symbolic link is readable.</p> <p>False if the given path is an empty string.</p> </dd>
</dl><dl> 
<dt><b>if(IS_WRITABLE &lt;path-to-file-or-directory&gt;)</b></dt> 
<dd>Added in version 3.29.  <p>True if the named file or directory is writable. Behavior is well-defined only for explicit full paths (a leading <b>~/</b> is not expanded as a home directory and is considered a relative path). Resolves symbolic links, i.e. if the named file or directory is a symbolic link, returns true if the target of the symbolic link is writable.</p> <p>False if the given path is an empty string.</p> </dd>
</dl><dl> 
<dt><b>if(IS_EXECUTABLE &lt;path-to-file-or-directory&gt;)</b></dt> 
<dd>Added in version 3.29.  <p>True if the named file or directory is executable. Behavior is well-defined only for explicit full paths (a leading <b>~/</b> is not expanded as a home directory and is considered a relative path). Resolves symbolic links, i.e. if the named file or directory is a symbolic link, returns true if the target of the symbolic link is executable.</p> <p>False if the given path is an empty string.</p> </dd>
</dl><dl> 
<dt><b>if(&lt;file1&gt; IS_NEWER_THAN &lt;file2&gt;)</b></dt> 
<dd>True if <b>file1</b> is newer than <b>file2</b> or if one of the two files doesn't exist. Behavior is well-defined only for full paths. If the file time stamps are exactly the same, an <b>IS_NEWER_THAN</b> comparison returns true, so that any dependent build operations will occur in the event of a tie. This includes the case of passing the same file name for both file1 and file2.</dd>
</dl><dl> 
<dt><b>if(IS_DIRECTORY &lt;path&gt;)</b></dt> 
<dd>True if <b>path</b> is a directory. Behavior is well-defined only for full paths. <p>False if the given path is an empty string.</p> </dd>
</dl><dl> 
<dt><b>if(IS_SYMLINK &lt;path&gt;)</b></dt> 
<dd>True if the given path is a symbolic link. Behavior is well-defined only for full paths.</dd>
</dl><dl> 
<dt><b>if(IS_ABSOLUTE &lt;path&gt;)</b></dt> 
<dd>True if the given path is an absolute path. Note the following special cases:</dd>
</dl> <ul> <li>An empty <b>path</b> evaluates to false.</li> <li>On Windows hosts, any <b>path</b> that begins with a drive letter and colon (e.g. <b>C:</b>), a forward slash or a backslash will evaluate to true. This means a path like <b>C:no\base\dir</b> will evaluate to true, even though the non-drive part of the path is relative.</li> <li>On non-Windows hosts, any <b>path</b> that begins with a tilde (<b>~</b>) evaluates to true.</li>
</ul>
<h3>Comparisons</h3> <dl> 
<dt><b>if(&lt;variable|string&gt; MATCHES &lt;regex&gt;)</b></dt> 
<dd>True if the given string or variable's value matches the given regular expression. See Regex Specification &lt;#regex-specification&gt; for regex format. <p>Added in version 2.6: <b>()</b> groups are captured in <b>CMAKE_MATCH_&lt;n&gt;</b> &lt;#variable:CMAKE_MATCH_&lt;n&gt;&gt; variables.</p>  </dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; LESS &lt;variable|string&gt;)</b></dt> 
<dd>True if the given string or variable's value parses as a real number (like a C <b>double</b>) and less than that on the right.</dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; GREATER &lt;variable|string&gt;)</b></dt> 
<dd>True if the given string or variable's value parses as a real number (like a C <b>double</b>) and greater than that on the right.</dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; EQUAL &lt;variable|string&gt;)</b></dt> 
<dd>True if the given string or variable's value parses as a real number (like a C <b>double</b>) and equal to that on the right.</dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; LESS_EQUAL &lt;variable|string&gt;)</b></dt> 
<dd>Added in version 3.7.  <p>True if the given string or variable's value parses as a real number (like a C <b>double</b>) and less than or equal to that on the right.</p> </dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; GREATER_EQUAL &lt;variable|string&gt;)</b></dt> 
<dd>Added in version 3.7.  <p>True if the given string or variable's value parses as a real number (like a C <b>double</b>) and greater than or equal to that on the right.</p> </dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; STRLESS &lt;variable|string&gt;)</b></dt> 
<dd>True if the given string or variable's value is lexicographically less than the string or variable on the right.</dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; STRGREATER &lt;variable|string&gt;)</b></dt> 
<dd>True if the given string or variable's value is lexicographically greater than the string or variable on the right.</dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; STREQUAL &lt;variable|string&gt;)</b></dt> 
<dd>True if the given string or variable's value is lexicographically equal to the string or variable on the right.</dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; STRLESS_EQUAL &lt;variable|string&gt;)</b></dt> 
<dd>Added in version 3.7.  <p>True if the given string or variable's value is lexicographically less than or equal to the string or variable on the right.</p> </dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; STRGREATER_EQUAL &lt;variable|string&gt;)</b></dt> 
<dd>Added in version 3.7.  <p>True if the given string or variable's value is lexicographically greater than or equal to the string or variable on the right.</p> </dd>
</dl><h3>Version Comparisons</h3> <dl> 
<dt><b>if(&lt;variable|string&gt; VERSION_LESS &lt;variable|string&gt;)</b></dt> 
<dd>Component-wise integer version number comparison (version format is <b>major[.minor[.patch[.tweak]]]</b>, omitted components are treated as zero). Any non-integer version component or non-integer trailing part of a version component effectively truncates the string at that point.</dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; VERSION_GREATER &lt;variable|string&gt;)</b></dt> 
<dd>Component-wise integer version number comparison (version format is <b>major[.minor[.patch[.tweak]]]</b>, omitted components are treated as zero). Any non-integer version component or non-integer trailing part of a version component effectively truncates the string at that point.</dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; VERSION_EQUAL &lt;variable|string&gt;)</b></dt> 
<dd>Component-wise integer version number comparison (version format is <b>major[.minor[.patch[.tweak]]]</b>, omitted components are treated as zero). Any non-integer version component or non-integer trailing part of a version component effectively truncates the string at that point.</dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; VERSION_LESS_EQUAL &lt;variable|string&gt;)</b></dt> 
<dd>Added in version 3.7.  <p>Component-wise integer version number comparison (version format is <b>major[.minor[.patch[.tweak]]]</b>, omitted components are treated as zero). Any non-integer version component or non-integer trailing part of a version component effectively truncates the string at that point.</p> </dd>
</dl><dl> 
<dt><b>if(&lt;variable|string&gt; VERSION_GREATER_EQUAL &lt;variable|string&gt;)</b></dt> 
<dd>Added in version 3.7.  <p>Component-wise integer version number comparison (version format is <b>major[.minor[.patch[.tweak]]]</b>, omitted components are treated as zero). Any non-integer version component or non-integer trailing part of a version component effectively truncates the string at that point.</p> </dd>
</dl><h3>Path Comparisons</h3> <dl> 
<dt><b>if(&lt;variable|string&gt; PATH_EQUAL &lt;variable|string&gt;)</b></dt> 
<dd>Added in version 3.24.  <p>Lexicographically compares two CMake paths component-by-component without accessing the filesystem. Only if every component of both paths match will the two paths compare equal. Multiple path separators are effectively collapsed into a single separator, but note that backslashes are not converted to forward slashes. No other path normalization &lt;#normalization&gt; is performed. Trailing slashes are preserved, thus <b>/a/b</b> and <b>/a/b/</b> are not equal.</p> <p>Component-wise comparison is superior to string-based comparison due to the handling of multiple path separators. In the following example, the expression evaluates to true using <b>PATH_EQUAL</b>, but false with <b>STREQUAL</b>:</p> </dd>
</dl> 
<pre># comparison is TRUE
if (&quot;/a//b/c&quot; PATH_EQUAL &quot;/a/b/c&quot;)
   ...
endif()
# comparison is FALSE
if (&quot;/a//b/c&quot; STREQUAL &quot;/a/b/c&quot;)
   ...
endif()
</pre>
<p>See cmake_path(COMPARE) &lt;#path-comparison&gt; for more details.</p><h3>Variable Expansion</h3>
<p>The if command was written very early in CMake's history, predating the <b>${}</b> variable evaluation syntax, and for convenience evaluates variables named by its arguments as shown in the above signatures. Note that normal variable evaluation with <b>${}</b> applies before the if command even receives the arguments. Therefore code like</p> 
<pre>set(var1 OFF)
set(var2 &quot;var1&quot;)
if(${var2})
</pre>
<p>appears to the if command as</p> 
<pre>if(var1)
</pre>
<p>and is evaluated according to the <b>if(&lt;variable&gt;)</b> case documented above. The result is <b>OFF</b> which is false. However, if we remove the <b>${}</b> from the example then the command sees</p> 
<pre>if(var2)
</pre>
<p>which is true because <b>var2</b> is defined to <b>var1</b> which is not a false constant.</p>
<p>Automatic evaluation applies in the other cases whenever the above-documented condition syntax accepts <b>&lt;variable|string&gt;</b>:</p> <ul> <li>The left hand argument to MATCHES is first checked to see if it is a defined variable. If so, the variable's value is used, otherwise the original value is used.</li> <li>If the left hand argument to MATCHES is missing it returns false without error</li> <li>Both left and right hand arguments to LESS, GREATER, EQUAL, LESS_EQUAL, and GREATER_EQUAL, are independently tested to see if they are defined variables. If so, their defined values are used otherwise the original value is used.</li> <li>Both left and right hand arguments to STRLESS, STRGREATER, STREQUAL, STRLESS_EQUAL, and STRGREATER_EQUAL are independently tested to see if they are defined variables. If so, their defined values are used otherwise the original value is used.</li> <li>Both left and right hand arguments to VERSION_LESS, VERSION_GREATER, VERSION_EQUAL, VERSION_LESS_EQUAL, and VERSION_GREATER_EQUAL are independently tested to see if they are defined variables. If so, their defined values are used otherwise the original value is used.</li> <li>The left hand argument to IN_LIST is tested to see if it is a defined variable. If so, the variable's value is used, otherwise the original value is used.</li> <li>The right hand argument to NOT is tested to see if it is a boolean constant. If so, the value is used, otherwise it is assumed to be a variable and it is dereferenced.</li> <li>The left and right hand arguments to AND and OR are independently tested to see if they are boolean constants. If so, they are used as such, otherwise they are assumed to be variables and are dereferenced.</li>
</ul><p>Changed in version 3.1: To prevent ambiguity, potential variable or keyword names can be specified in a Quoted Argument &lt;#quoted-argument&gt; or a Bracket Argument &lt;#bracket-argument&gt;. A quoted or bracketed variable or keyword will be interpreted as a string and not dereferenced or interpreted. See policy <b>CMP0054</b> &lt;#policy:CMP0054&gt;.</p>

<p>There is no automatic evaluation for environment or cache Variable References &lt;#variable-references&gt;. Their values must be referenced as <b>$ENV{&lt;name&gt;}</b> or <b>$CACHE{&lt;name&gt;}</b> wherever the above-documented condition syntax accepts <b>&lt;variable|string&gt;</b>.</p> <h3>See also</h3> <ul> <li><b>else()</b> &lt;#command:else&gt;</li> <li><b>elseif()</b> &lt;#command:elseif&gt;</li> <li><b>endif()</b> &lt;#command:endif&gt;</li>
</ul><h3>include</h3>
<p>Load and run CMake code from a file or module.</p> 
<pre>include(&lt;file|module&gt; [OPTIONAL] [RESULT_VARIABLE &lt;var&gt;]
                      [NO_POLICY_SCOPE])
</pre>
<p>Loads and runs CMake code from the file given. Variable reads and writes access the scope of the caller (dynamic scoping). If <b>OPTIONAL</b> is present, then no error is raised if the file does not exist. If <b>RESULT_VARIABLE</b> is given the variable <b>&lt;var&gt;</b> will be set to the full filename which has been included or <b>NOTFOUND</b> if it failed.</p>
<p>If a module is specified instead of a file, the file with name <b>&lt;modulename&gt;.cmake</b> is searched first in <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt;, then in the CMake module directory. There is one exception to this: if the file which calls <b>include()</b> is located itself in the CMake builtin module directory, then first the CMake builtin module directory is searched and <b>CMAKE_MODULE_PATH</b> &lt;#variable:CMAKE_MODULE_PATH&gt; afterwards. See also policy <b>CMP0017</b> &lt;#policy:CMP0017&gt;.</p>
<p>See the <b>cmake_policy()</b> &lt;#command:cmake_policy&gt; command documentation for discussion of the <b>NO_POLICY_SCOPE</b> option.</p> <h3>include_guard</h3>
<p>Added in version 3.10.</p>

<p>Provides an include guard for the file currently being processed by CMake.</p> 
<pre>include_guard([DIRECTORY|GLOBAL])
</pre>
<p>Sets up an include guard for the current CMake file (see the <b>CMAKE_CURRENT_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_LIST_FILE&gt; variable documentation).</p>
<p>CMake will end its processing of the current file at the location of the <b>include_guard</b> command if the current file has already been processed for the applicable scope (see below). This provides functionality similar to the include guards commonly used in source headers or to the <b>#pragma once</b> directive. If the current file has been processed previously for the applicable scope, the effect is as though <b>return()</b> &lt;#command:return&gt; had been called. Do not call this command from inside a function being defined within the current file.</p>
<p>An optional argument specifying the scope of the guard may be provided. Possible values for the option are:</p> <dl> 
<dt><b><b>DIRECTORY</b></b></dt> 
<dd>The include guard applies within the current directory and below. The file will only be included once within this directory scope, but may be included again by other files outside of this directory (i.e. a parent directory or another directory not pulled in by <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or <b>include()</b> &lt;#command:include&gt; from the current file or its children).</dd> 
<dt><b><b>GLOBAL</b></b></dt> 
<dd>The include guard applies globally to the whole build. The current file will only be included once regardless of the scope.</dd>
</dl><p>If no arguments given, <b>include_guard</b> has the same scope as a variable, meaning that the include guard effect is isolated by the most recent function scope or current directory if no inner function scopes exist. In this case the command behavior is the same as:</p> 
<pre>if(__CURRENT_FILE_VAR__)
  return()
endif()
set(__CURRENT_FILE_VAR__ TRUE)
</pre>
<h3>list</h3>
<p>Operations on semicolon-separated lists &lt;#cmake-language-lists&gt;.</p> <h3>Synopsis</h3> 
<pre>Reading
  list(LENGTH &lt;list&gt; &lt;out-var&gt;)
  list(GET &lt;list&gt; &lt;element index&gt; [&lt;index&gt; ...] &lt;out-var&gt;)
  list(JOIN &lt;list&gt; &lt;glue&gt; &lt;out-var&gt;)
  list(SUBLIST &lt;list&gt; &lt;begin&gt; &lt;length&gt; &lt;out-var&gt;)
Search
  list(FIND &lt;list&gt; &lt;value&gt; &lt;out-var&gt;)
Modification
  list(APPEND &lt;list&gt; [&lt;element&gt;...])
  list(FILTER &lt;list&gt; {INCLUDE | EXCLUDE} REGEX &lt;regex&gt;)
  list(INSERT &lt;list&gt; &lt;index&gt; [&lt;element&gt;...])
  list(POP_BACK &lt;list&gt; [&lt;out-var&gt;...])
  list(POP_FRONT &lt;list&gt; [&lt;out-var&gt;...])
  list(PREPEND &lt;list&gt; [&lt;element&gt;...])
  list(REMOVE_ITEM &lt;list&gt; &lt;value&gt;...)
  list(REMOVE_AT &lt;list&gt; &lt;index&gt;...)
  list(REMOVE_DUPLICATES &lt;list&gt;)
  list(TRANSFORM &lt;list&gt; &lt;ACTION&gt; [...])
Ordering
  list(REVERSE &lt;list&gt;)
  list(SORT &lt;list&gt; [...])
</pre>
<h3>Introduction</h3>
<p>The list subcommands <b>APPEND</b>, <b>INSERT</b>, <b>FILTER</b>, <b>PREPEND</b>, <b>POP_BACK</b>, <b>POP_FRONT</b>, <b>REMOVE_AT</b>, <b>REMOVE_ITEM</b>, <b>REMOVE_DUPLICATES</b>, <b>REVERSE</b> and <b>SORT</b> may create new values for the list within the current CMake variable scope. Similar to the <b>set()</b> &lt;#command:set&gt; command, the <b>list</b> command creates new variable values in the current scope, even if the list itself is actually defined in a parent scope. To propagate the results of these operations upwards, use <b>set()</b> &lt;#command:set&gt; with <b>PARENT_SCOPE</b>, <b>set()</b> &lt;#command:set&gt; with <b>CACHE INTERNAL</b>, or some other means of value propagation.</p>
<p><b>Note:</b></p> <p>A list in cmake is a <b>;</b> separated group of strings. To create a list, the <b>set()</b> &lt;#command:set&gt; command can be used. For example, <b>set(var a b c d e)</b> creates a list with <b>a;b;c;d;e</b>, and <b>set(var &quot;a b c d e&quot;)</b> creates a string or a list with one item in it. (Note that macro arguments are not variables, and therefore cannot be used in <b>LIST</b> commands.)</p><p>Individual elements may not contain an unequal number of <b>[</b> and <b>]</b> characters, and may not end in a backslash (<b>\</b>). See semicolon-separated lists &lt;#cmake-language-lists&gt; for details.</p>
<p><b>Note:</b></p> <p>When specifying index values, if <b>&lt;element index&gt;</b> is 0 or greater, it is indexed from the beginning of the list, with 0 representing the first list element. If <b>&lt;element index&gt;</b> is -1 or lesser, it is indexed from the end of the list, with -1 representing the last list element. Be careful when counting with negative indices: they do not start from 0. -0 is equivalent to 0, the first list element.</p><h3>Reading</h3> <dl> 
<dt><b>list(LENGTH &lt;list&gt; &lt;output variable&gt;)</b></dt> 
<dd>Returns the list's length.</dd>
</dl><dl> 
<dt><b>list(GET &lt;list&gt; &lt;element index&gt; [&lt;element index&gt; ...] &lt;output variable&gt;)</b></dt> 
<dd>Returns the list of elements specified by indices from the list.</dd>
</dl><dl> 
<dt><b>list(JOIN &lt;list&gt; &lt;glue&gt; &lt;output variable&gt;)</b></dt> 
<dd>Added in version 3.12.  <p>Returns a string joining all list's elements using the glue string. To join multiple strings, which are not part of a list, use <b>string(JOIN)</b> &lt;#join&gt;.</p> </dd>
</dl><dl> 
<dt><b>list(SUBLIST &lt;list&gt; &lt;begin&gt; &lt;length&gt; &lt;output variable&gt;)</b></dt> 
<dd>Added in version 3.12.  <p>Returns a sublist of the given list. If <b>&lt;length&gt;</b> is 0, an empty list will be returned. If <b>&lt;length&gt;</b> is -1 or the list is smaller than <b>&lt;begin&gt;+&lt;length&gt;</b> then the remaining elements of the list starting at <b>&lt;begin&gt;</b> will be returned.</p> </dd>
</dl><h3>Search</h3> <dl> 
<dt><b>list(FIND &lt;list&gt; &lt;value&gt; &lt;output variable&gt;)</b></dt> 
<dd>Returns the index of the element specified in the list or <b>-1</b> if it wasn't found.</dd>
</dl><h3>Modification</h3> <dl> 
<dt><b>list(APPEND &lt;list&gt; [&lt;element&gt; ...])</b></dt> 
<dd>Appends elements to the list. If no variable named <b>&lt;list&gt;</b> exists in the current scope its value is treated as empty and the elements are appended to that empty list.</dd>
</dl><dl> 
<dt><b>list(FILTER &lt;list&gt; &lt;INCLUDE|EXCLUDE&gt; REGEX &lt;regular_expression&gt;)</b></dt> 

</dl><p>Added in version 3.6.</p>

<p>Includes or removes items from the list that match the mode's pattern. In <b>REGEX</b> mode, items will be matched against the given regular expression.</p>
<p>For more information on regular expressions look under string(REGEX) &lt;#regex-specification&gt;.</p> <dl> 
<dt><b>list(INSERT &lt;list&gt; &lt;element_index&gt; &lt;element&gt; [&lt;element&gt; ...])</b></dt> 
<dd>Inserts elements to the list to the specified index. It is an error to specify an out-of-range index. Valid indexes are <i>0</i> to <i>N</i> where <i>N</i> is the length of the list, inclusive. An empty list has length 0. If no variable named <b>&lt;list&gt;</b> exists in the current scope its value is treated as empty and the elements are inserted in that empty list.</dd>
</dl><dl> 
<dt><b>list(POP_BACK &lt;list&gt; [&lt;out-var&gt;...])</b></dt> 
<dd>Added in version 3.15.  <p>If no variable name is given, removes exactly one element. Otherwise, with <i>N</i> variable names provided, assign the last <i>N</i> elements' values to the given variables and then remove the last <i>N</i> values from <b>&lt;list&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>list(POP_FRONT &lt;list&gt; [&lt;out-var&gt;...])</b></dt> 
<dd>Added in version 3.15.  <p>If no variable name is given, removes exactly one element. Otherwise, with <i>N</i> variable names provided, assign the first <i>N</i> elements' values to the given variables and then remove the first <i>N</i> values from <b>&lt;list&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>list(PREPEND &lt;list&gt; [&lt;element&gt; ...])</b></dt> 
<dd>Added in version 3.15.  <p>Insert elements to the 0th position in the list. If no variable named <b>&lt;list&gt;</b> exists in the current scope its value is treated as empty and the elements are prepended to that empty list.</p> </dd>
</dl><dl> 
<dt><b>list(REMOVE_ITEM &lt;list&gt; &lt;value&gt; [&lt;value&gt; ...])</b></dt> 
<dd>Removes all instances of the given items from the list.</dd>
</dl><dl> 
<dt><b>list(REMOVE_AT &lt;list&gt; &lt;index&gt; [&lt;index&gt; ...])</b></dt> 
<dd>Removes items at given indices from the list.</dd>
</dl><dl> 
<dt><b>list(REMOVE_DUPLICATES &lt;list&gt;)</b></dt> 
<dd>Removes duplicated items in the list. The relative order of items is preserved, but if duplicates are encountered, only the first instance is preserved.</dd>
</dl><dl> 
<dt><b>list(TRANSFORM &lt;list&gt; &lt;ACTION&gt; [&lt;SELECTOR&gt;] [OUTPUT_VARIABLE &lt;output variable&gt;])</b></dt> 
<dd>Added in version 3.12.  <p>Transforms the list by applying an <b>&lt;ACTION&gt;</b> to all or, by specifying a <b>&lt;SELECTOR&gt;</b>, to the selected elements of the list, storing the result in-place or in the specified output variable.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The <b>TRANSFORM</b> sub-command does not change the number of elements in the list. If a <b>&lt;SELECTOR&gt;</b> is specified, only some elements will be changed, the other ones will remain the same as before the transformation.</p><p><b>&lt;ACTION&gt;</b> specifies the action to apply to the elements of the list. The actions have exactly the same semantics as sub-commands of the <b>string()</b> &lt;#command:string&gt; command. <b>&lt;ACTION&gt;</b> must be one of the following:</p> <dl> 
<dt><b><b>APPEND</b> &lt;#append&gt;, <b>PREPEND</b> &lt;#prepend&gt;</b></dt> 
<dd>Append, prepend specified value to each element of the list.</dd>
</dl> <dl> 
<dt><b>list(TRANSFORM &lt;list&gt; (APPEND|PREPEND) &lt;value&gt; ...)</b></dt> 

</dl>
<dl> 
<dt><b><b>TOLOWER</b> &lt;#tolower&gt;, <b>TOUPPER</b> &lt;#toupper&gt;</b></dt> 
<dd>Convert each element of the list to lower, upper characters.</dd>
</dl> <dl> 
<dt><b>list(TRANSFORM &lt;list&gt; (TOLOWER|TOUPPER) ...)</b></dt> 

</dl>
<dl> 
<dt><b><b>STRIP</b> &lt;#strip&gt;</b></dt> 
<dd>Remove leading and trailing spaces from each element of the list.</dd>
</dl> <dl> 
<dt><b>list(TRANSFORM &lt;list&gt; STRIP ...)</b></dt> 

</dl>
<dl> 
<dt><b><b>GENEX_STRIP</b> &lt;#genex-strip&gt;</b></dt> 
<dd>Strip any <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; from each element of the list.</dd>
</dl> <dl> 
<dt><b>list(TRANSFORM &lt;list&gt; GENEX_STRIP ...)</b></dt> 

</dl>
<dl> 
<dt><b><b>REPLACE</b> &lt;#regex-replace&gt;</b></dt> 
<dd>Match the regular expression as many times as possible and substitute the replacement expression for the match for each element of the list (same semantic as <b>string(REGEX REPLACE)</b> &lt;#regex-replace&gt;).</dd>
</dl> <dl> 
<dt><b>list(TRANSFORM &lt;list&gt; REPLACE &lt;regular_expression&gt; &lt;replace_expression&gt; ...)</b></dt> 

</dl>
<p>Changed in version 4.1: The <b>^</b> anchor now matches only at the beginning of the input element instead of the beginning of each repeated search. See policy <b>CMP0186</b> &lt;#policy:CMP0186&gt;.</p>

<p><b>&lt;SELECTOR&gt;</b> determines which elements of the list will be transformed. Only one type of selector can be specified at a time. When given, <b>&lt;SELECTOR&gt;</b> must be one of the following:</p> <dl> 
<dt><b><b>AT</b></b></dt> 
<dd>Specify a list of indexes.</dd>
</dl> 
<pre>list(TRANSFORM &lt;list&gt; &lt;ACTION&gt; AT &lt;index&gt; [&lt;index&gt; ...] ...)
</pre>
<dl> 
<dt><b><b>FOR</b></b></dt> 
<dd>Specify a range with, optionally, an increment used to iterate over the range.</dd>
</dl> 
<pre>list(TRANSFORM &lt;list&gt; &lt;ACTION&gt; FOR &lt;start&gt; &lt;stop&gt; [&lt;step&gt;] ...)
</pre>
<dl> 
<dt><b><b>REGEX</b></b></dt> 
<dd>Specify a regular expression. Only elements matching the regular expression will be transformed.</dd>
</dl> 
<pre>list(TRANSFORM &lt;list&gt; &lt;ACTION&gt; REGEX &lt;regular_expression&gt; ...)
</pre>
<h3>Ordering</h3> <dl> 
<dt><b>list(REVERSE &lt;list&gt;)</b></dt> 
<dd>Reverses the contents of the list in-place.</dd>
</dl><dl> 
<dt><b>list(SORT &lt;list&gt; [COMPARE &lt;compare&gt;] [CASE &lt;case&gt;] [ORDER &lt;order&gt;])</b></dt> 
<dd>Sorts the list in-place alphabetically. <p>Added in version 3.13: Added the <b>COMPARE</b>, <b>CASE</b>, and <b>ORDER</b> options.</p>  <p>Added in version 3.18: Added the <b>COMPARE NATURAL</b> option.</p>  <p>Use the <b>COMPARE</b> keyword to select the comparison method for sorting. The <b>&lt;compare&gt;</b> option should be one of:</p> </dd>
</dl> <dl> 
<dt><b><b>STRING</b></b></dt> 
<dd>Sorts a list of strings alphabetically. This is the default behavior if the <b>COMPARE</b> option is not given.</dd> 
<dt><b><b>FILE_BASENAME</b></b></dt> 
<dd>Sorts a list of pathnames of files by their basenames.</dd> 
<dt><b><b>NATURAL</b></b></dt> 
<dd>Sorts a list of strings using natural order (see <b><a href="/docs/linux/man/3-strverscmp/">strverscmp</a>(3)</b> manual), i.e. such that contiguous digits are compared as whole numbers. For example: the following list <i>10.0 1.1 2.1 8.0 2.0 3.1</i> will be sorted as <i>1.1 2.0 2.1 3.1 8.0 10.0</i> if the <b>NATURAL</b> comparison is selected where it will be sorted as <i>1.1 10.0 2.0 2.1 3.1 8.0</i> with the <b>STRING</b> comparison.</dd>
</dl>
<p>Use the <b>CASE</b> keyword to select a case sensitive or case insensitive sort mode. The <b>&lt;case&gt;</b> option should be one of:</p> <dl> 
<dt><b><b>SENSITIVE</b></b></dt> 
<dd>List items are sorted in a case-sensitive manner. This is the default behavior if the <b>CASE</b> option is not given.</dd> 
<dt><b><b>INSENSITIVE</b></b></dt> 
<dd>List items are sorted case insensitively. The order of items which differ only by upper/lowercase is not specified.</dd>
</dl>
<p>To control the sort order, the <b>ORDER</b> keyword can be given. The <b>&lt;order&gt;</b> option should be one of:</p> <dl> 
<dt><b><b>ASCENDING</b></b></dt> 
<dd>Sorts the list in ascending order. This is the default behavior when the <b>ORDER</b> option is not given.</dd> 
<dt><b><b>DESCENDING</b></b></dt> 
<dd>Sorts the list in descending order.</dd>
</dl>
<h3>load_cache</h3>
<p>Load in the values from another project's <b>CMakeCache.txt</b> cache file. This is useful for projects that depend on another project built in a separate directory tree.</p>
<p>This command has two signatures. The recommended signature is:</p> <dl> 
<dt><b>load_cache(&lt;build-dir&gt; READ_WITH_PREFIX &lt;prefix&gt; &lt;entry&gt;...)</b></dt> 
<dd>Loads the cache file from the specified <b>&lt;build-dir&gt;</b> build directory and retrieves the listed cache entries. The retrieved values are stored in local variables, with their names prefixed by the provided <b>&lt;prefix&gt;</b>. This only reads the cache values; it does not create or modify entries in the local project's cache.</dd>
</dl> <dl> 
<dt><b><b>READ_WITH_PREFIX &lt;prefix&gt;</b></b></dt> 
<dd>For each cache <b>&lt;entry&gt;</b>, a local variable is created using the specified <b>&lt;prefix&gt;</b> followed by the entry name.</dd>
</dl>
<p>This signature can be also used in <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt; script mode.</p><p>The following signature of this command is strongly discouraged, but it is provided for backward compatibility:</p> <dl> 
<dt><b>load_cache(&lt;build-dir&gt; [EXCLUDE &lt;entry&gt;...] [INCLUDE_INTERNALS &lt;entry&gt;...])</b></dt> 
<dd>This form loads the cache file from the specified <b>&lt;build-dir&gt;</b> build directory and imports all its non-internal cache entries into the local project's cache as internal cache variables. By default, only non-internal entries are imported, unless the <b>INCLUDE_INTERNALS</b> option is used. <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>EXCLUDE &lt;entry&gt;...</b></b></dt> 
<dd>This option can be used to exclude a given list of non-internal cache entries when importing values.</dd> 
<dt><b><b>INCLUDE_INTERNALS &lt;entry&gt;...</b></b></dt> 
<dd>This option can be used to provide a list of internal cache entries to include in addition to the non-internal cache entries.</dd>
</dl>
<p>This signature can be used only in CMake projects. Script mode is not supported.</p><p><b>Note:</b></p> <p>Instead of loading the outside project's cache file and manually accessing variables, a more robust and convenient approach is to use the <b>export()</b> &lt;#command:export&gt; command in the outside project, when available. This allows the project to provide its targets, configuration, or features in a structured and maintainable way, making integration simpler and less error-prone.</p><h3>Examples</h3>
<p>Reading specific cache variables from another project and storing them as local variables:</p> 
<pre>load_cache(
  path/to/other-project/build-dir
  READ_WITH_PREFIX prefix_
  OTHER_PROJECT_CACHE_VAR_1
  OTHER_PROJECT_CACHE_VAR_2
)
message(STATUS &quot;${prefix_OTHER_PROJECT_CACHE_VAR_1&quot;)
message(STATUS &quot;${prefix_OTHER_PROJECT_CACHE_VAR_2&quot;)
# Outputs:
# -- some-value...
# -- another-value...
</pre>
<p>Reading all non-internal cache entries from another project and storing them as internal cache variables using the obsolete signature:</p> 
<pre>load_cache(path/to/other-project/build-dir)
message(STATUS &quot;${OTHER_PROJECT_CACHE_VAR_1&quot;)
message(STATUS &quot;${OTHER_PROJECT_CACHE_VAR_2&quot;)
# Outputs:
# -- some-value...
# -- another-value...
</pre>
<p>Excluding specific non-internal cache entries and including internal ones using the obsolete signature:</p> 
<pre>load_cache(
  path/to/other-project/build-dir
  EXCLUDE OTHER_PROJECT_CACHE_VAR_2
  INCLUDE_INTERNALS OTHER_PROJECT_INTERNAL_CACHE_VAR
)
message(STATUS &quot;${OTHER_PROJECT_CACHE_VAR_1&quot;)
message(STATUS &quot;${OTHER_PROJECT_CACHE_VAR_2&quot;)
message(STATUS &quot;${OTHER_PROJECT_INTERNAL_CACHE_VAR}&quot;)
# Outputs:
# -- some-value...
# --
# -- some-internal-value...
</pre>
<h3>macro</h3>
<p>Start recording a macro for later invocation as a command</p> 
<pre>macro(&lt;name&gt; [&lt;arg1&gt; ...])
  &lt;commands&gt;
endmacro()
</pre>
<p>Defines a macro named <b>&lt;name&gt;</b> that takes arguments named <b>&lt;arg1&gt;</b>, ... Commands listed after macro, but before the matching <b>endmacro()</b> &lt;#command:endmacro&gt;, are not executed until the macro is invoked.</p>
<p>Per legacy, the <b>endmacro()</b> &lt;#command:endmacro&gt; command admits an optional <b>&lt;name&gt;</b> argument. If used, it must be a verbatim repeat of the argument of the opening <b>macro</b> command.</p>
<p>See the <b>cmake_policy()</b> &lt;#command:cmake_policy&gt; command documentation for the behavior of policies inside macros.</p>
<p>See the Macro vs Function section below for differences between CMake macros and <b>functions</b> &lt;#command:function&gt;.</p> <h3>Invocation</h3>
<p>The macro invocation is case-insensitive. A macro defined as</p> 
<pre>macro(foo)
  &lt;commands&gt;
endmacro()
</pre>
<p>can be invoked through any of</p> 
<pre>foo()
Foo()
FOO()
cmake_language(CALL foo)
</pre>
<p>and so on. However, it is strongly recommended to stay with the case chosen in the macro definition. Typically macros use all-lowercase names.</p>
<p>Added in version 3.18: The <b>cmake_language(CALL ...)</b> &lt;#command:cmake_language&gt; command can also be used to invoke the macro.</p>
 <h3>Arguments</h3>
<p>When a macro is invoked, first all commands recorded in the macro are modified by replacing formal parameters (<b>${arg1}</b>, ...) with the arguments passed. Then all modified commands are invoked as normal commands.</p>
<p>In addition to referencing the formal parameters you can reference the values <b>${ARGC}</b> which will be set to the number of arguments passed into the macro as well as <b>${ARGV0}</b>, <b>${ARGV1}</b>, <b>${ARGV2}</b>, ... which will have the actual values of the arguments passed in. This facilitates creating macros with optional arguments.</p>
<p>Furthermore, <b>${ARGV}</b> holds the list of all arguments given to the macro and <b>${ARGN}</b> holds the list of arguments past the last expected argument. Referencing to <b>${ARGV#}</b> arguments beyond <b>${ARGC}</b> have undefined behavior. Checking that <b>${ARGC}</b> is greater than <b>#</b> is the only way to ensure that <b>${ARGV#}</b> was passed to the function as an extra argument.</p> <h3>Macro vs Function</h3>
<p>The <b>macro</b> command is very similar to the <b>function()</b> &lt;#command:function&gt; command. Nonetheless, there are a few important differences.</p>
<p>In a function, <b>ARGN</b>, <b>ARGC</b>, <b>ARGV</b> and <b>ARGV0</b>, <b>ARGV1</b>, ... are true variables in the usual CMake sense. In a macro, they are not, they are string replacements much like the C preprocessor would do with a macro. This has a number of consequences, as explained in the Argument Caveats section below.</p>
<p>Another difference between macros and functions is the control flow. A function is executed by transferring control from the calling statement to the function body. A macro is executed as if the macro body were pasted in place of the calling statement. This has the consequence that a <b>return()</b> &lt;#command:return&gt; in a macro body does not just terminate execution of the macro; rather, control is returned from the scope of the macro call. To avoid confusion, it is recommended to avoid <b>return()</b> &lt;#command:return&gt; in macros altogether.</p>
<p>Unlike a function, the <b>CMAKE_CURRENT_FUNCTION</b> &lt;#variable:CMAKE_CURRENT_FUNCTION&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_DIR</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_DIR&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_FILE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_FILE&gt;, <b>CMAKE_CURRENT_FUNCTION_LIST_LINE</b> &lt;#variable:CMAKE_CURRENT_FUNCTION_LIST_LINE&gt; variables are not set for a macro.</p> <h3>Argument Caveats</h3>
<p>Since <b>ARGN</b>, <b>ARGC</b>, <b>ARGV</b>, <b>ARGV0</b> etc. are not variables, you will NOT be able to use commands like</p> 
<pre>if(ARGV1) # ARGV1 is not a variable
if(DEFINED ARGV2) # ARGV2 is not a variable
if(ARGC GREATER 2) # ARGC is not a variable
foreach(loop_var IN LISTS ARGN) # ARGN is not a variable
</pre>
<p>In the first case, you can use <b>if(${ARGV1})</b>. In the second and third case, the proper way to check if an optional variable was passed to the macro is to use <b>if(${ARGC} GREATER 2)</b>. In the last case, you can use <b>foreach(loop_var ${ARGN})</b> but this will skip empty arguments. If you need to include them, you can use</p> 
<pre>set(list_var &quot;${ARGN}&quot;)
foreach(loop_var IN LISTS list_var)
</pre>
<p>Note that if you have a variable with the same name in the scope from which the macro is called, using unreferenced names will use the existing variable instead of the arguments. For example:</p> 
<pre>macro(bar)
  foreach(arg IN LISTS ARGN)
    &lt;commands&gt;
  endforeach()
endmacro()
function(foo)
  bar(x y z)
endfunction()
foo(a b c)
</pre>
<p>Will loop over <b>a;b;c</b> and not over <b>x;y;z</b> as one might have expected. If you want true CMake variables and/or better CMake scope control you should look at the function command.</p> <h3>See Also</h3> <ul> <li><b>cmake_parse_arguments()</b> &lt;#command:cmake_parse_arguments&gt;</li> <li><b>endmacro()</b> &lt;#command:endmacro&gt;</li>
</ul><h3>mark_as_advanced</h3>
<p>Mark cmake cached variables as advanced.</p> 
<pre>mark_as_advanced([CLEAR|FORCE] &lt;var1&gt; ...)
</pre>
<p>Sets the advanced/non-advanced state of the named cached variables.</p>
<p>An advanced variable will not be displayed in any of the cmake GUIs unless the <b>show advanced</b> option is on. In script mode, the advanced/non-advanced state has no effect.</p>
<p>If the keyword <b>CLEAR</b> is given then advanced variables are changed back to unadvanced. If the keyword <b>FORCE</b> is given then the variables are made advanced. If neither <b>FORCE</b> nor <b>CLEAR</b> is specified, new values will be marked as advanced, but if a variable already has an advanced/non-advanced state, it will not be changed.</p>
<p>Changed in version 3.17: Variables passed to this command which are not already in the cache are ignored. See policy <b>CMP0102</b> &lt;#policy:CMP0102&gt;.</p>
 <h3>math</h3>
<p>Evaluate a mathematical expression.</p> 
<pre>math(EXPR &lt;variable&gt; &quot;&lt;expression&gt;&quot; [OUTPUT_FORMAT &lt;format&gt;])
</pre>
<p>Evaluates a mathematical <b>&lt;expression&gt;</b> and sets <b>&lt;variable&gt;</b> to the resulting value. The result of the expression must be representable as a 64-bit signed integer. Floating point inputs are invalid e.g. <b>1.1 * 10</b>. Non-integer results e.g. <b>3 / 2</b> are truncated.</p>
<p>The mathematical expression must be given as a string (i.e. enclosed in double quotation marks). An example is <b>&quot;5 * (10 + 13)&quot;</b>. Supported operators are <b>+</b>, <b>-</b>, <b>*</b>, <b>/</b>, <b>%</b>, <b>|</b>, <b>&amp;</b>, <b>^</b>, <b>~</b>, <b>&lt;&lt;</b>, <b>&gt;&gt;</b>, and <b>(...)</b>; they have the same meaning as in C code.</p>
<p>Added in version 3.13: Hexadecimal numbers are recognized when prefixed with <b>0x</b>, as in C code.</p>

<p>Added in version 3.13: The result is formatted according to the option <b>OUTPUT_FORMAT</b>, where <b>&lt;format&gt;</b> is one of</p> <dl> 
<dt><b><b>HEXADECIMAL</b></b></dt> 
<dd>Hexadecimal notation as in C code, i. e. starting with &quot;0x&quot;.</dd> 
<dt><b><b>DECIMAL</b></b></dt> 
<dd>Decimal notation. Which is also used if no <b>OUTPUT_FORMAT</b> option is specified.</dd>
</dl>
<p>For example</p> 
<pre>math(EXPR value &quot;100 * 0xA&quot; OUTPUT_FORMAT DECIMAL)      # value is set to &quot;1000&quot;
math(EXPR value &quot;100 * 0xA&quot; OUTPUT_FORMAT HEXADECIMAL)  # value is set to &quot;0x3e8&quot;
</pre>
<h3>message</h3>
<p>Log a message.</p> <h3>Synopsis</h3> 
<pre>General messages
  message([&lt;mode&gt;] &quot;message text&quot; ...)
Reporting checks
  message(&lt;checkState&gt; &quot;message text&quot; ...)
Configure Log
  message(CONFIGURE_LOG &lt;text&gt;...)
</pre>
<h3>General messages</h3> 
<pre>message([&lt;mode&gt;] &quot;message text&quot; ...)
</pre>
<p>Record the specified message text in the log. If more than one message string is given, they are concatenated into a single message with no separator between the strings.</p>
<p>The optional <b>&lt;mode&gt;</b> keyword determines the type of message, which influences the way the message is handled:</p> <dl> 
<dt><b><b>FATAL_ERROR</b></b></dt> 
<dd>CMake Error, stop processing and generation. <p>The <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; executable will return a non-zero exit code &lt;#cmake-exit-code&gt;.</p> </dd> 
<dt><b><b>SEND_ERROR</b></b></dt> 
<dd>CMake Error, continue processing, but skip generation.</dd> 
<dt><b><b>WARNING</b></b></dt> 
<dd>CMake Warning, continue processing.</dd> 
<dt><b><b>AUTHOR_WARNING</b></b></dt> 
<dd>CMake Warning (dev), continue processing.</dd> 
<dt><b><b>DEPRECATION</b></b></dt> 
<dd>CMake Deprecation Error or Warning if variable <b>CMAKE_ERROR_DEPRECATED</b> &lt;#variable:CMAKE_ERROR_DEPRECATED&gt; or <b>CMAKE_WARN_DEPRECATED</b> &lt;#variable:CMAKE_WARN_DEPRECATED&gt; is enabled, respectively, else no message.</dd> 
<dt><b>(none) or <b>NOTICE</b></b></dt> 
<dd>Important message printed to stderr to attract user's attention.</dd> 
<dt><b><b>STATUS</b></b></dt> 
<dd>The main interesting messages that project users might be interested in. Ideally these should be concise, no more than a single line, but still informative.</dd> 
<dt><b><b>VERBOSE</b></b></dt> 
<dd>Detailed informational messages intended for project users. These messages should provide additional details that won't be of interest in most cases, but which may be useful to those building the project when they want deeper insight into what's happening.</dd> 
<dt><b><b>DEBUG</b></b></dt> 
<dd>Detailed informational messages intended for developers working on the project itself as opposed to users who just want to build it. These messages will not typically be of interest to other users building the project and will often be closely related to internal implementation details.</dd> 
<dt><b><b>TRACE</b></b></dt> 
<dd>Fine-grained messages with very low-level implementation details. Messages using this log level would normally only be temporary and would expect to be removed before releasing the project, packaging up the files, etc.</dd>
</dl><p>Added in version 3.15: Added the <b>NOTICE</b>, <b>VERBOSE</b>, <b>DEBUG</b>, and <b>TRACE</b> levels.</p>

<p>The CMake command-line tool displays <b>STATUS</b> to <b>TRACE</b> messages on stdout with the message preceded by two hyphens and a space. All other message types are sent to stderr and are not prefixed with hyphens. The <b>CMake GUI</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; displays all messages in its log area. The <b>curses interface</b> &lt;#manual:<a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)&gt; shows <b>STATUS</b> to <b>TRACE</b> messages one at a time on a status line and other messages in an interactive pop-up box. The <b>--log-level</b> &lt;#cmdoption-cmake-log-level&gt; command-line option to each of these tools can be used to control which messages will be shown.</p>
<p>Added in version 3.17: To make a log level persist between CMake runs, the <b>CMAKE_MESSAGE_LOG_LEVEL</b> &lt;#variable:CMAKE_MESSAGE_LOG_LEVEL&gt; variable can be set instead. Note that the command line option takes precedence over the cache variable.</p>

<p>Added in version 3.16: Messages of log levels <b>NOTICE</b> and below will have each line preceded by the content of the <b>CMAKE_MESSAGE_INDENT</b> &lt;#variable:CMAKE_MESSAGE_INDENT&gt; variable (converted to a single string by concatenating its list items). For <b>STATUS</b> to <b>TRACE</b> messages, this indenting content will be inserted after the hyphens.</p>

<p>Added in version 3.17: Messages of log levels <b>NOTICE</b> and below can also have each line preceded with context of the form <b>[some.context.example]</b>. The content between the square brackets is obtained by converting the <b>CMAKE_MESSAGE_CONTEXT</b> &lt;#variable:CMAKE_MESSAGE_CONTEXT&gt; list variable to a dot-separated string. The message context will always appear before any indenting content but after any automatically added leading hyphens. By default, message context is not shown, it has to be explicitly enabled by giving the <b>cmake --log-context</b> &lt;#cmdoption-cmake-log-context&gt; command-line option or by setting the <b>CMAKE_MESSAGE_CONTEXT_SHOW</b> &lt;#variable:CMAKE_MESSAGE_CONTEXT_SHOW&gt; variable to true. See the <b>CMAKE_MESSAGE_CONTEXT</b> &lt;#variable:CMAKE_MESSAGE_CONTEXT&gt; documentation for usage examples.</p>

<p>CMake Warning and Error message text displays using a simple markup language. Non-indented text is formatted in line-wrapped paragraphs delimited by newlines. Indented text is considered pre-formatted.</p> <h3>Reporting checks</h3>
<p>Added in version 3.17.</p>

<p>A common pattern in CMake output is a message indicating the start of some sort of check, followed by another message reporting the result of that check. For example:</p> 
<pre>message(STATUS &quot;Looking for someheader.h&quot;)
#... do the checks, set checkSuccess with the result
if(checkSuccess)
  message(STATUS &quot;Looking for someheader.h - found&quot;)
else()
  message(STATUS &quot;Looking for someheader.h - not found&quot;)
endif()
</pre>
<p>This can be more robustly and conveniently expressed using the <b>CHECK_...</b> keyword form of the <b>message()</b> command:</p> 
<pre>message(&lt;checkState&gt; &quot;message&quot; ...)
</pre>
<p>where <b>&lt;checkState&gt;</b> must be one of the following:</p> <dl> 
<dt><b><b>CHECK_START</b></b></dt> 
<dd>Record a concise message about the check about to be performed.</dd> 
<dt><b><b>CHECK_PASS</b></b></dt> 
<dd>Record a successful result for a check.</dd> 
<dt><b><b>CHECK_FAIL</b></b></dt> 
<dd>Record an unsuccessful result for a check.</dd>
</dl>
<p>When recording a check result, the command repeats the message from the most recently started check for which no result has yet been reported, then some separator characters and then the message text provided after the <b>CHECK_PASS</b> or <b>CHECK_FAIL</b> keyword. Check messages are always reported at <b>STATUS</b> log level.</p>
<p>Checks may be nested and every <b>CHECK_START</b> should have exactly one matching <b>CHECK_PASS</b> or <b>CHECK_FAIL</b>. The <b>CMAKE_MESSAGE_INDENT</b> &lt;#variable:CMAKE_MESSAGE_INDENT&gt; variable can also be used to add indenting to nested checks if desired. For example:</p> 
<pre>message(CHECK_START &quot;Finding my things&quot;)
list(APPEND CMAKE_MESSAGE_INDENT &quot;  &quot;)
unset(missingComponents)
message(CHECK_START &quot;Finding partA&quot;)
# ... do check, assume we find A
message(CHECK_PASS &quot;found&quot;)
message(CHECK_START &quot;Finding partB&quot;)
# ... do check, assume we don't find B
list(APPEND missingComponents B)
message(CHECK_FAIL &quot;not found&quot;)
list(POP_BACK CMAKE_MESSAGE_INDENT)
if(missingComponents)
  message(CHECK_FAIL &quot;missing components: ${missingComponents}&quot;)
else()
  message(CHECK_PASS &quot;all components found&quot;)
endif()
</pre>
<p>Output from the above would appear something like the following:</p> 
<pre>-- Finding my things
--   Finding partA
--   Finding partA - found
--   Finding partB
--   Finding partB - not found
-- Finding my things - missing components: B
</pre>
<h3>Configure Log</h3>
<p>Added in version 3.26.</p>
 
<pre>message(CONFIGURE_LOG &lt;text&gt;...)
</pre>
<p>Record a configure-log message event &lt;#message-configure-log-event&gt; with the specified <b>&lt;text&gt;</b>. By convention, if the text contains more than one line, the first line should be a summary of the event.</p>
<p>This mode is intended to record the details of a system inspection check or other one-time operation guarded by a cache entry, but that is not performed using <b>try_compile()</b> &lt;#command:try_compile&gt; or <b>try_run()</b> &lt;#command:try_run&gt;, which automatically log their details. Projects should avoid calling it every time CMake runs. For example:</p> 
<pre>if (NOT DEFINED MY_CHECK_RESULT)
  # Print check summary in configure output.
  message(CHECK_START &quot;My Check&quot;)
  # ... perform system inspection, e.g., with execute_process ...
  # Cache the result so we do not run the check again.
  set(MY_CHECK_RESULT &quot;${MY_CHECK_RESULT}&quot; CACHE INTERNAL &quot;My Check&quot;)
  # Record the check details in the cmake-configure-log.
  message(CONFIGURE_LOG
    &quot;My Check Result: ${MY_CHECK_RESULT}\n&quot;
    &quot;${details}&quot;
  )
  # Print check result in configure output.
  if(MY_CHECK_RESULT)
    message(CHECK_PASS &quot;passed&quot;)
  else()
    message(CHECK_FAIL &quot;failed&quot;)
  endif()
endif()
</pre>
<p>If no project is currently being configured, such as in cmake -P &lt;#script-processing-mode&gt; script mode, this command does nothing.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>cmake_language(GET_MESSAGE_LOG_LEVEL)</b> &lt;#get-message-log-level&gt;</dd>
</dl><h3>option</h3>
<p>Provide a boolean option that the user can optionally select.</p> 
<pre>option(&lt;variable&gt; &quot;&lt;help_text&gt;&quot; [value])
</pre>
<p>If no initial <b>&lt;value&gt;</b> is provided, boolean <b>OFF</b> is the default value. If <b>&lt;variable&gt;</b> is already set as a normal or cache variable, then the command does nothing (see policy <b>CMP0077</b> &lt;#policy:CMP0077&gt;).</p>
<p>In CMake project mode, a boolean cache variable is created with the option value. In CMake script mode, a boolean variable is set with the option value.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>CMakeDependentOption</b> &lt;#module:CMakeDependentOption&gt; module to specify boolean options that depend on the values of other options or a set of conditions.</dd>
</dl><h3>return</h3>
<p>Return from a file, directory or function.</p> 
<pre>return([PROPAGATE &lt;var-name&gt;...])
</pre>
<p>When this command is encountered in an included file (via <b>include()</b> &lt;#command:include&gt; or <b>find_package()</b> &lt;#command:find_package&gt;), it causes processing of the current file to stop and control is returned to the including file. If it is encountered in a file which is not included by another file, e.g. a <b>CMakeLists.txt</b>, deferred calls scheduled by <b>cmake_language(DEFER)</b> &lt;#defer&gt; are invoked and control is returned to the parent directory if there is one.</p>
<p>If <b>return()</b> is called in a function, control is returned to the caller of that function. Note that a <b>macro()</b> &lt;#command:macro&gt;, unlike a <b>function()</b> &lt;#command:function&gt;, is expanded in place and therefore cannot handle <b>return()</b>.</p>
<p>Policy <b>CMP0140</b> &lt;#policy:CMP0140&gt; controls the behavior regarding the arguments of the command. All arguments are ignored unless that policy is set to <b>NEW</b>.</p> <dl> 
<dt><b><b>PROPAGATE</b></b></dt> 
<dd>Added in version 3.25.  <p>This option sets or unsets the specified variables in the parent directory or function caller scope. This is equivalent to <b>set(PARENT_SCOPE)</b> &lt;#command:set&gt; or <b>unset(PARENT_SCOPE)</b> &lt;#command:unset&gt; commands, except for the way it interacts with the <b>block()</b> &lt;#command:block&gt; command, as described below.</p> <p>The <b>PROPAGATE</b> option can be very useful in conjunction with the <b>block()</b> &lt;#command:block&gt; command. A <b>return</b> will propagate the specified variables through any enclosing block scopes created by the <b>block()</b> &lt;#command:block&gt; commands. Inside a function, this ensures the variables are propagated to the function's caller, regardless of any blocks within the function. If not inside a function, it ensures the variables are propagated to the parent file or directory scope. For example:</p> <p>CMakeLists.txt</p> </dd>
</dl> 
<pre>cmake_minimum_required(VERSION 3.25)
project(example)
set(var1 &quot;top-value&quot;)
block(SCOPE_FOR VARIABLES)
  add_subdirectory(subDir)
  # var1 has the value &quot;block-nested&quot;
endblock()
# var1 has the value &quot;top-value&quot;
</pre>
<p>subDir/CMakeLists.txt</p> 
<pre>function(multi_scopes result_var1 result_var2)
  block(SCOPE_FOR VARIABLES)
    # This would only propagate out of the immediate block, not to
    # the caller of the function.
    #set(${result_var1} &quot;new-value&quot; PARENT_SCOPE)
    #unset(${result_var2} PARENT_SCOPE)
    # This propagates the variables through the enclosing block and
    # out to the caller of the function.
    set(${result_var1} &quot;new-value&quot;)
    unset(${result_var2})
    return(PROPAGATE ${result_var1} ${result_var2})
  endblock()
endfunction()
set(var1 &quot;some-value&quot;)
set(var2 &quot;another-value&quot;)
multi_scopes(var1 var2)
# Now var1 will hold &quot;new-value&quot; and var2 will be unset
block(SCOPE_FOR VARIABLES)
  # This return() will set var1 in the directory scope that included us
  # via add_subdirectory(). The surrounding block() here does not limit
  # propagation to the current file, but the block() in the parent
  # directory scope does prevent propagation going any further.
  set(var1 &quot;block-nested&quot;)
  return(PROPAGATE var1)
endblock()
</pre>
<h3>See Also</h3> <ul> <li><b>block()</b> &lt;#command:block&gt;</li> <li><b>function()</b> &lt;#command:function&gt;</li>
</ul><h3>separate_arguments</h3>
<p>Parse command-line arguments into a semicolon-separated list.</p> 
<pre>separate_arguments(&lt;variable&gt; &lt;mode&gt; [PROGRAM [SEPARATE_ARGS]] &lt;args&gt;)
</pre>
<p>Parses a space-separated string <b>&lt;args&gt;</b> into a list of items, and stores this list in semicolon-separated standard form in <b>&lt;variable&gt;</b>.</p>
<p>This function is intended for parsing command-line arguments. The entire command line must be passed as one string in the argument <b>&lt;args&gt;</b>.</p>
<p>The exact parsing rules depend on the operating system. They are specified by the <b>&lt;mode&gt;</b> argument which must be one of the following keywords:</p> <dl> 
<dt><b><b>UNIX_COMMAND</b></b></dt> 
<dd>Arguments are separated by unquoted whitespace. Both single-quote and double-quote pairs are respected. A backslash escapes the next literal character (<b>\&quot;</b> is <b>&quot;</b>); there are no special escapes (<b>\n</b> is just <b>n</b>).</dd> 
<dt><b><b>WINDOWS_COMMAND</b></b></dt> 
<dd>A Windows command-line is parsed using the same syntax the runtime library uses to construct argv at startup. It separates arguments by whitespace that is not double-quoted. Backslashes are literal unless they precede double-quotes. See the MSDN article Parsing C Command-Line Arguments &lt;https://learn.microsoft.com/en-us/cpp/c-language/parsing-c-command-line-arguments&gt; for details.</dd> 
<dt><b><b>NATIVE_COMMAND</b></b></dt> 
<dd>Added in version 3.9.  <p>Proceeds as in <b>WINDOWS_COMMAND</b> mode if the host system is Windows. Otherwise proceeds as in <b>UNIX_COMMAND</b> mode.</p> </dd> 
<dt><b><b>PROGRAM</b></b></dt> 
<dd>Added in version 3.19.  <p>The first item in <b>&lt;args&gt;</b> is assumed to be an executable and will be searched in the system search path or left as a full path. If not found, <b>&lt;variable&gt;</b> will be empty. Otherwise, <b>&lt;variable&gt;</b> is a list of 2 elements:</p> </dd>
</dl> <dl> 
<dt>0.</dt> 
<dd>Absolute path of the program</dd> 
<dt>1.</dt> 
<dd>Any command-line arguments present in <b>&lt;args&gt;</b> as a string</dd>
</dl>
<p>For example:</p> 
<pre>separate_arguments (out UNIX_COMMAND PROGRAM &quot;cc -c main.c&quot;)
</pre>

<ul> <li>First element of the list: <b>/path/to/cc</b></li> <li>Second element of the list: <b>&quot; -c main.c&quot;</b></li>
</ul>
<dl> 
<dt><b><b>SEPARATE_ARGS</b></b></dt> 
<dd>When this sub-option of <b>PROGRAM</b> option is specified, command-line arguments will be split as well and stored in <b>&lt;variable&gt;</b>. <p>For example:</p> </dd>
</dl> 
<pre>separate_arguments (out UNIX_COMMAND PROGRAM SEPARATE_ARGS &quot;cc -c main.c&quot;)
</pre>
<p>The contents of <b>out</b> will be: <b>/path/to/cc;-c;main.c</b></p>
<pre>separate_arguments(&lt;var&gt;)
</pre>
<p>Convert the value of <b>&lt;var&gt;</b> to a semi-colon separated list. All spaces are replaced with ';'. This helps with generating command lines.</p> <h3>set</h3>
<p>Set a normal, cache, or environment variable to a given value. See the <a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7) variables &lt;#cmake-language-variables&gt; documentation for the scopes and interaction of normal variables and cache entries.</p>
<p>Signatures of this command that specify a <b>&lt;value&gt;...</b> placeholder expect zero or more arguments. Multiple arguments will be joined as a semicolon-separated list &lt;#cmake-language-lists&gt; to form the actual variable value to be set.</p> <h3>Set Normal Variable</h3> <dl> 
<dt><b>set(&lt;variable&gt; &lt;value&gt;... [PARENT_SCOPE])</b></dt> 
<dd>Set or unset <b>&lt;variable&gt;</b> in the current function or directory scope:</dd>
</dl> <ul> <li>If at least one <b>&lt;value&gt;...</b> is given, set the variable to that value.</li> <li>If no value is given, unset the variable. This is equivalent to <b>unset(&lt;variable&gt;)</b> &lt;#command:unset&gt;.</li>
</ul>
<p>If the <b>PARENT_SCOPE</b> option is given the variable will be set in the scope above the current scope. Each new directory or <b>function()</b> &lt;#command:function&gt; command creates a new scope. A scope can also be created with the <b>block()</b> &lt;#command:block&gt; command. <b>set(PARENT_SCOPE)</b> will set the value of a variable into the parent directory, calling function, or encompassing scope (whichever is applicable to the case at hand). The previous state of the variable's value stays the same in the current scope (e.g., if it was undefined before, it is still undefined and if it had a value, it is still that value).</p>
<p>The <b>block(PROPAGATE)</b> &lt;#command:block&gt; and <b>return(PROPAGATE)</b> &lt;#command:return&gt; commands can be used as an alternate method to the <b>set(PARENT_SCOPE)</b> and <b>unset(PARENT_SCOPE)</b> &lt;#command:unset&gt; commands to update the parent scope.</p><p><b>Note:</b></p> <p>When evaluating Variable References &lt;#variable-references&gt; of the form <b>${VAR}</b>, CMake first searches for a normal variable with that name. If no such normal variable exists, CMake will then search for a cache entry with that name. Because of this, <b>unsetting a normal variable can expose a cache variable</b> <b>that was previously hidden</b>. To force a variable reference of the form <b>${VAR}</b> to return an empty string, use <b>set(&lt;variable&gt; &quot;&quot;)</b>, which clears the normal variable but leaves it defined.</p><h3>Set Cache Entry</h3> <dl> 
<dt><b>set(CACHE{&lt;variable&gt;} [TYPE &lt;type&gt;] [HELP &lt;helpstring&gt;...] [FORCE] VALUE [&lt;value&gt;...])</b></dt> 
<dd>Added in version 4.2.  <p>Sets the given cache <b>&lt;variable&gt;</b> (cache entry). The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>TYPE &lt;type&gt;</b></b></dt> 
<dd>Specify the type of the cache entry. The <b>&lt;type&gt;</b> must be one of:</dd>
</dl> <dl> 
<dt><b><b>BOOL</b></b></dt> 
<dd>Boolean <b>ON/OFF</b> value. <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; offers a checkbox.</dd> 
<dt><b><b>FILEPATH</b></b></dt> 
<dd>Path to a file on disk. <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; offers a file dialog.</dd> 
<dt><b><b>PATH</b></b></dt> 
<dd>Path to a directory on disk. <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; offers a file dialog.</dd> 
<dt><b><b>STRING</b></b></dt> 
<dd>A line of text. <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; offers a text field or a drop-down selection if the <b>STRINGS</b> &lt;#prop_cache:STRINGS&gt; cache entry property is set.</dd> 
<dt><b><b>INTERNAL</b></b></dt> 
<dd>A line of text. <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; does not show internal entries. They may be used to store variables persistently across runs. Use of this type implies <b>FORCE</b>.</dd>
</dl>
<p>If <b>TYPE</b> is not specified, if the cache variable already exist and its type is not <b>UNINITIALIZED</b>, the type previously specified will be kept otherwise, <b>STRING</b> will be used.</p>
<dl> 
<dt><b><b>HELP &lt;helpstring&gt;...</b></b></dt> 
<dd>The <b>&lt;helpstring&gt;</b> must be specified as a line of text providing a quick summary of the option for presentation to <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; users. If more than one string is given, they are concatenated into a single string with no separator between them. <p>If <b>HELP</b> is not specified, an empty string will be used.</p> </dd> 
<dt><b><b>FORCE</b></b></dt> 
<dd>Since cache entries are meant to provide user-settable values this does not overwrite existing cache entries by default. Use the <b>FORCE</b> option to overwrite existing entries.</dd> 
<dt><b><b>VALUE &lt;value&gt;...</b></b></dt> 
<dd>List of values to be set to the cache <b>&lt;variable&gt;</b>. This argument must be always the last one.</dd>
</dl>
<p>If the cache entry does not exist prior to the call or the <b>FORCE</b> option is given then the cache entry will be set to the given value.</p>
<p><b>Note:</b></p> <p>The content of the cache variable will not be directly accessible if a normal variable of the same name already exists (see rules of variable evaluation &lt;#cmake-language-variables&gt;). If policy <b>CMP0126</b> &lt;#policy:CMP0126&gt; is set to <b>OLD</b>, any normal variable binding in the current scope will be removed.</p><p>It is possible for the cache entry to exist prior to the call but have no type set if it was created on the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command line by a user through the <b>-D&lt;var&gt;=&lt;value&gt;</b> &lt;#cmdoption-cmake-D&gt; option without specifying a type. In this case the <b>set</b> command will add the type. Furthermore, if the <b>&lt;type&gt;</b> is <b>PATH</b> or <b>FILEPATH</b> and the <b>&lt;value&gt;</b> provided on the command line is a relative path, then the <b>set</b> command will treat the path as relative to the current working directory and convert it to an absolute path.</p><dl> 
<dt><b>set(&lt;variable&gt; &lt;value&gt;... CACHE &lt;type&gt; &lt;docstring&gt; [FORCE])</b></dt> 
<dd>This signature is supported for compatibility purpose. Use preferably the other one.</dd>
</dl><h3>Set Environment Variable</h3> <dl> 
<dt><b>set(ENV{&lt;variable&gt;} [&lt;value&gt;])</b></dt> 
<dd>Sets an <b>Environment Variable</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-env-variables/">cmake-env-variables</a>(7)&gt; to the given value. Subsequent calls of <b>$ENV{&lt;variable&gt;}</b> will return this new value. <p>This command affects only the current CMake process, not the process from which CMake was called, nor the system environment at large, nor the environment of subsequent build or test processes.</p> <p>If no argument is given after <b>ENV{&lt;variable&gt;}</b> or if <b>&lt;value&gt;</b> is an empty string, then this command will clear any existing value of the environment variable.</p> <p>Arguments after <b>&lt;value&gt;</b> are ignored. If extra arguments are found, then an author warning is issued.</p> </dd>
</dl><h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>unset()</b> &lt;#command:unset&gt;</dd>
</dl><h3>set_directory_properties</h3>
<p>Set properties of the current directory and subdirectories.</p> 
<pre>set_directory_properties(PROPERTIES &lt;prop1&gt; &lt;value1&gt; [&lt;prop2&gt; &lt;value2&gt;] ...)
</pre>
<p>Sets properties of the current directory and its subdirectories in key-value pairs.</p>
<p>See also the <b>set_property(DIRECTORY)</b> &lt;#command:set_property&gt; command.</p>
<p>See Properties on Directories &lt;#directory-properties&gt; for the list of properties known to CMake and their individual documentation for the behavior of each property.</p> <h3>See Also</h3> <ul> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li><b>get_directory_property()</b> &lt;#command:get_directory_property&gt;</li> <li>the more general <b>set_property()</b> &lt;#command:set_property&gt; command</li>
</ul><h3>set_property</h3>
<p>Set a named property in a given scope.</p> 
<pre>set_property({GLOBAL                                    |
              DIRECTORY [&lt;dir&gt;]                         |
              TARGET    &lt;target&gt;...                     |
              FILE_SET  &lt;file_set&gt;... TARGET &lt;target&gt;   |
              SOURCE    &lt;source&gt;...
                        [DIRECTORY &lt;dirs&gt; ...]
                        [TARGET_DIRECTORY &lt;targets&gt;...] |
              INSTALL   &lt;file&gt;...                       |
              TEST      &lt;test&gt;...
                        [DIRECTORY &lt;dir&gt;]               |
              CACHE     &lt;entry&gt;...}
             [APPEND] [APPEND_STRING]
             PROPERTY &lt;name&gt; [&lt;value&gt;...])
</pre>
<p>Sets one property on zero or more objects of a scope.</p>
<p>The first argument determines the scope in which the property is set. It must be one of the following:</p> <dl> 
<dt><b><b>GLOBAL</b></b></dt> 
<dd>Scope is unique and does not accept a name.</dd> 
<dt><b><b>DIRECTORY</b></b></dt> 
<dd>Scope defaults to the current directory but other directories (already processed by CMake) may be named by full or relative path. Relative paths are treated as relative to the current source directory. See also the <b>set_directory_properties()</b> &lt;#command:set_directory_properties&gt; command. <p>Added in version 3.19: <b>&lt;dir&gt;</b> may reference a binary directory.</p>  </dd> 
<dt><b><b>TARGET</b></b></dt> 
<dd>Scope may name zero or more existing targets. See also the <b>set_target_properties()</b> &lt;#command:set_target_properties&gt; command. <p>Alias Targets &lt;#alias-targets&gt; do not support setting target properties.</p> </dd> 
<dt><b><b>FILE_SET</b></b></dt> 
<dd>Added in version 4.3.  <p>Scope may name zero or more existing file sets.</p> <p>The following option is required:</p> </dd>
</dl> <dl> 
<dt><b><b>TARGET &lt;target&gt;</b></b></dt> 
<dd>The target to which the file set is attached.</dd>
</dl>
<dl> 
<dt><b><b>SOURCE</b></b></dt> 
<dd>Scope may name zero or more source files. By default, source file properties are only visible to targets added in the same directory (<b>CMakeLists.txt</b>). <p>Added in version 3.18: Visibility can be set in other directory scopes using one or both of the following sub-options:</p> </dd>
</dl> <dl> 
<dt><b><b>DIRECTORY &lt;dirs&gt;...</b></b></dt> 
<dd>The source file property will be set in each of the <b>&lt;dirs&gt;</b> directories' scopes. CMake must already know about each of these directories, either by having added them through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or it being the top level source directory. Relative paths are treated as relative to the current source directory. <p>Added in version 3.19: <b>&lt;dirs&gt;</b> may reference a binary directory.</p>  </dd> 
<dt><b><b>TARGET_DIRECTORY &lt;targets&gt;...</b></b></dt> 
<dd>The source file property will be set in each of the directory scopes where any of the specified <b>&lt;targets&gt;</b> were created (the <b>&lt;targets&gt;</b> must therefore already exist).</dd>
</dl>

<p>See also the <b>set_source_files_properties()</b> &lt;#command:set_source_files_properties&gt; command.</p>
<dl> 
<dt><b><b>INSTALL</b></b></dt> 
<dd>Added in version 3.1.  <p>Scope may name zero or more installed file paths. These are made available to CPack to influence deployment.</p> <p>Both the property key and value may use generator expressions. Specific properties may apply to installed files and/or directories.</p> <p>Path components have to be separated by forward slashes, must be normalized and are case sensitive.</p> <p>To reference the installation prefix itself with a relative path use <b>.</b>.</p> <p>Currently installed file properties are only defined for the WIX generator where the given paths are relative to the installation prefix.</p> </dd> 
<dt><b><b>TEST</b></b></dt> 
<dd>Scope is limited to the directory the command is called in. It may name zero or more existing tests. See also command <b>set_tests_properties()</b> &lt;#command:set_tests_properties&gt;. <p>Test property values may be specified using <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; for tests created by the <b>add_test(NAME)</b> &lt;#command:add_test&gt; signature.</p> <p>Added in version 3.28: Visibility can be set in other directory scopes using the following sub-option:</p> </dd>
</dl> <dl> 
<dt><b><b>DIRECTORY &lt;dir&gt;</b></b></dt> 
<dd>The test property will be set in the <b>&lt;dir&gt;</b> directory's scope. CMake must already know about this directory, either by having added it through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or it being the top level source directory. Relative paths are treated as relative to the current source directory. <b>&lt;dir&gt;</b> may reference a binary directory.</dd>
</dl>

<dl> 
<dt><b><b>CACHE</b></b></dt> 
<dd>Scope must name zero or more existing cache entries.</dd>
</dl><p>The required <b>PROPERTY</b> option is immediately followed by the name of the property to set. Remaining arguments are used to compose the property value in the form of a semicolon-separated list.</p>
<p>If the <b>APPEND</b> option is given the list is appended to any existing property value (except that empty values are ignored and not appended). If the <b>APPEND_STRING</b> option is given the string is appended to any existing property value as string, i.e. it results in a longer string and not a list of strings. When using <b>APPEND</b> or <b>APPEND_STRING</b> with a property defined to support <b>INHERITED</b> behavior (see <b>define_property()</b> &lt;#command:define_property&gt;), no inheriting occurs when finding the initial value to append to. If the property is not already directly set in the nominated scope, the command will behave as though <b>APPEND</b> or <b>APPEND_STRING</b> had not been given.</p>
<p><b>Note:</b></p> <p>The <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; source file property may be globally visible. See its documentation for details.</p><h3>See Also</h3> <ul> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li><b>get_property()</b> &lt;#command:get_property&gt;</li> <li>The <b><a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)&gt; manual for a list of properties in each scope.</li>
</ul><h3>site_name</h3>
<p>Set the given variable to the name of the computer.</p> 
<pre>site_name(variable)
</pre>
<p>On UNIX-like platforms, if the variable <b>HOSTNAME</b> is set, its value will be executed as a command expected to print out the host name, much like the <b>hostname</b> command-line tool.</p> <h3>string</h3>
<p>String operations.</p> <h3>Synopsis</h3> 
<pre>Search and Replace
  string(FIND &lt;string&gt; &lt;substring&gt; &lt;out-var&gt; [...])
  string(REPLACE &lt;match-string&gt; &lt;replace-string&gt; &lt;out-var&gt; &lt;input&gt;...)
  string(REGEX MATCH &lt;match-regex&gt; &lt;out-var&gt; &lt;input&gt;...)
  string(REGEX MATCHALL &lt;match-regex&gt; &lt;out-var&gt; &lt;input&gt;...)
  string(REGEX REPLACE &lt;match-regex&gt; &lt;replace-expr&gt; &lt;out-var&gt; &lt;input&gt;...)
Manipulation
  string(APPEND &lt;string-var&gt; [&lt;input&gt;...])
  string(PREPEND &lt;string-var&gt; [&lt;input&gt;...])
  string(CONCAT &lt;out-var&gt; [&lt;input&gt;...])
  string(JOIN &lt;glue&gt; &lt;out-var&gt; [&lt;input&gt;...])
  string(TOLOWER &lt;string&gt; &lt;out-var&gt;)
  string(TOUPPER &lt;string&gt; &lt;out-var&gt;)
  string(LENGTH &lt;string&gt; &lt;out-var&gt;)
  string(SUBSTRING &lt;string&gt; &lt;begin&gt; &lt;length&gt; &lt;out-var&gt;)
  string(STRIP &lt;string&gt; &lt;out-var&gt;)
  string(GENEX_STRIP &lt;string&gt; &lt;out-var&gt;)
  string(REPEAT &lt;string&gt; &lt;count&gt; &lt;out-var&gt;)
  string(REGEX QUOTE &lt;out-var&gt; &lt;input&gt;...)
Comparison
  string(COMPARE &lt;op&gt; &lt;string1&gt; &lt;string2&gt; &lt;out-var&gt;)
Hashing
  string(&lt;HASH&gt; &lt;out-var&gt; &lt;input&gt;)
Generation
  string(ASCII &lt;number&gt;... &lt;out-var&gt;)
  string(HEX &lt;string&gt; &lt;out-var&gt;)
  string(CONFIGURE &lt;string&gt; &lt;out-var&gt; [...])
  string(MAKE_C_IDENTIFIER &lt;string&gt; &lt;out-var&gt;)
  string(RANDOM [&lt;option&gt;...] &lt;out-var&gt;)
  string(TIMESTAMP &lt;out-var&gt; [&lt;format string&gt;] [UTC])
  string(UUID &lt;out-var&gt; ...)
JSON
  string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-var&gt;]
         {GET | GET_RAW | TYPE | LENGTH}
         &lt;json-string&gt; [&lt;member|index&gt; ...])
  string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-var&gt;]
         REMOVE
         &lt;json-string&gt; &lt;member|index&gt; [&lt;member|index&gt; ...])
  string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-var&gt;]
         MEMBER &lt;json-string&gt;
         [&lt;member|index&gt; ...] &lt;index&gt;)
  string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-var&gt;]
         SET &lt;json-string&gt;
         &lt;member|index&gt; [&lt;member|index&gt; ...] &lt;value&gt;)
  string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-var&gt;]
         EQUAL &lt;json-string1&gt; &lt;json-string2&gt;)
  string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-var&gt;]
         STRING_ENCODE &lt;string&gt;)
</pre>
<h3>Search and Replace</h3> <h3>Search and Replace With Plain Strings</h3> <dl> 
<dt><b>string(FIND &lt;string&gt; &lt;substring&gt; &lt;output_variable&gt; [REVERSE])</b></dt> 
<dd>Return the position where the given <b>&lt;substring&gt;</b> was found in the supplied <b>&lt;string&gt;</b>. If the <b>REVERSE</b> flag was used, the command will search for the position of the last occurrence of the specified <b>&lt;substring&gt;</b>. If the <b>&lt;substring&gt;</b> is not found, a position of -1 is returned. <p>The <b>string(FIND)</b> subcommand treats all strings as ASCII-only characters. The index stored in <b>&lt;output_variable&gt;</b> will also be counted in bytes, so strings containing multi-byte characters may lead to unexpected results.</p> </dd>
</dl><dl> 
<dt><b>string(REPLACE &lt;match_string&gt; &lt;replace_string&gt; &lt;output_variable&gt; &lt;input&gt; [&lt;input&gt;...])</b></dt> 
<dd>Replace all occurrences of <b>&lt;match_string&gt;</b> in the <b>&lt;input&gt;</b> with <b>&lt;replace_string&gt;</b> and store the result in the <b>&lt;output_variable&gt;</b>.</dd>
</dl><h3>Search and Replace With Regular Expressions</h3> <dl> 
<dt><b>string(REGEX MATCH &lt;regular_expression&gt; &lt;output_variable&gt; &lt;input&gt; [&lt;input&gt;...])</b></dt> 
<dd>Match the <b>&lt;regular_expression&gt;</b> once and store the match in the <b>&lt;output_variable&gt;</b>. All <b>&lt;input&gt;</b> arguments are concatenated before matching. Regular expressions are specified in the subsection just below.</dd>
</dl><dl> 
<dt><b>string(REGEX MATCHALL &lt;regular_expression&gt; &lt;output_variable&gt; &lt;input&gt; [&lt;input&gt;...])</b></dt> 
<dd>Match the <b>&lt;regular_expression&gt;</b> as many times as possible and store the matches in the <b>&lt;output_variable&gt;</b> as a list. All <b>&lt;input&gt;</b> arguments are concatenated before matching.</dd>
</dl><dl> 
<dt><b>string(REGEX REPLACE &lt;regular_expression&gt; &lt;replacement_expression&gt; &lt;output_variable&gt; &lt;input&gt; [&lt;input&gt;...])</b></dt> 
<dd>Match the <b>&lt;regular_expression&gt;</b> as many times as possible and substitute the <b>&lt;replacement_expression&gt;</b> for the match in the output. All <b>&lt;input&gt;</b> arguments are concatenated before matching. <p>The <b>&lt;replacement_expression&gt;</b> may refer to parenthesis-delimited subexpressions of the match using <b>\1</b>, <b>\2</b>, ..., <b>\9</b>. Note that two backslashes (<b>\\1</b>) are required in CMake code to get a backslash through argument parsing.</p> </dd>
</dl><p>Changed in version 4.1: The <b>^</b> anchor now matches only at the beginning of the input string instead of the beginning of each repeated search. See policy <b>CMP0186</b> &lt;#policy:CMP0186&gt;.</p>
<p>Zero-length matches are allowed in <b>MATCHALL</b> and <b>REPLACE</b>. Previously, they triggered an error.</p>
<p>The replacement expression may contain references to subexpressions that didn't match anything. Previously, such references triggered an error.</p>
 <h3>Regex Specification</h3>
<p>The following characters have special meaning in regular expressions:</p> <dl> 
<dt><b><b>^</b></b></dt> 
<dd>Matches at beginning of input</dd> 
<dt><b><b>$</b></b></dt> 
<dd>Matches at end of input</dd> 
<dt><b><b>.</b></b></dt> 
<dd>Matches any single character</dd> 
<dt><b><b>\&lt;char&gt;</b></b></dt> 
<dd>Matches the single character specified by <b>&lt;char&gt;</b>. Use this to match special regex characters, e.g. <b>\.</b> for a literal <b>.</b> or <b>\\</b> for a literal backslash <b>\</b>. Escaping a non-special character is unnecessary but allowed, e.g. <b>\a</b> matches <b>a</b>.</dd> 
<dt><b><b>[ ]</b></b></dt> 
<dd>Matches any character(s) inside the brackets. To match a literal <b>]</b>, make it the first character, e.g., <b>[]ab]</b>.</dd> 
<dt><b><b>[^ ]</b></b></dt> 
<dd>Matches any character(s) not inside the brackets. To not match a literal <b>]</b>, make it the first character, e.g., <b>[^]ab]</b>.</dd> 
<dt><b><b>-</b></b></dt> 
<dd>Inside brackets, specifies an inclusive range between characters on either side, e.g., <b>[a-f]</b> is <b>[abcdef]</b>. To match a literal <b>-</b> using brackets, make it the first or the last character, e.g., <b>[+*/-]</b> matches basic mathematical operators.</dd> 
<dt><b><b>*</b></b></dt> 
<dd>Matches preceding pattern zero or more times</dd> 
<dt><b><b>+</b></b></dt> 
<dd>Matches preceding pattern one or more times</dd> 
<dt><b><b>?</b></b></dt> 
<dd>Matches preceding pattern zero or once only</dd> 
<dt><b><b>|</b></b></dt> 
<dd>Matches a pattern on either side of the <b>|</b></dd> 
<dt><b><b>()</b></b></dt> 
<dd>Saves a matched subexpression, which can be referenced in the <b>REGEX REPLACE</b> operation. <p>Added in version 3.9: All regular expression-related commands, including e.g. <b>if(MATCHES)</b> &lt;#matches&gt;, save subgroup matches in the variables <b>CMAKE_MATCH_&lt;n&gt;</b> &lt;#variable:CMAKE_MATCH_&lt;n&gt;&gt; for <b>&lt;n&gt;</b> 0..9.</p>  </dd>
</dl><p><b>*</b>, <b>+</b> and <b>?</b> have higher precedence than concatenation. <b>|</b> has lower precedence than concatenation. This means that the regular expression <b>^ab+d$</b> matches <b>abbd</b> but not <b>ababd</b>, and the regular expression <b>^(ab|cd)$</b> matches <b>ab</b> but not <b>abd</b>.</p>
<p>CMake language Escape Sequences &lt;#escape-sequences&gt; such as <b>\t</b>, <b>\r</b>, <b>\n</b>, and <b>\\</b> may be used to construct literal tabs, carriage returns, newlines, and backslashes (respectively) to pass in a regex. For example:</p> <ul> <li>The quoted argument <b>&quot;[ \t\r\n]&quot;</b> specifies a regex that matches any single whitespace character.</li> <li>The quoted argument <b>&quot;[/\\]&quot;</b> specifies a regex that matches a single forward slash <b>/</b> or backslash <b>\</b>.</li> <li>The quoted argument <b>&quot;[A-Za-z0-9_]&quot;</b> specifies a regex that matches any single &quot;word&quot; character in the C locale.</li> <li>The quoted argument <b>&quot;\\(\\a\\+b\\)&quot;</b> specifies a regex that matches the exact string <b>(a+b)</b>. Each <b>\\</b> is parsed in a quoted argument as just <b>\</b>, so the regex itself is actually <b>\(\a\+\b\)</b>. This can alternatively be specified in a Bracket Argument &lt;#bracket-argument&gt; without having to escape the backslashes, e.g. <b>[[\(\a\+\b\)]]</b>.</li>
</ul><h3>Manipulation</h3> <dl> 
<dt><b>string(APPEND &lt;string_variable&gt; [&lt;input&gt;...])</b></dt> 
<dd>Added in version 3.4.  <p>Append all the <b>&lt;input&gt;</b> arguments to the string.</p> </dd>
</dl><dl> 
<dt><b>string(PREPEND &lt;string_variable&gt; [&lt;input&gt;...])</b></dt> 
<dd>Added in version 3.10.  <p>Prepend all the <b>&lt;input&gt;</b> arguments to the string.</p> </dd>
</dl><dl> 
<dt><b>string(CONCAT &lt;output_variable&gt; [&lt;input&gt;...])</b></dt> 
<dd>Concatenate all the <b>&lt;input&gt;</b> arguments together and store the result in the named <b>&lt;output_variable&gt;</b>.</dd>
</dl><dl> 
<dt><b>string(JOIN &lt;glue&gt; &lt;output_variable&gt; [&lt;input&gt;...])</b></dt> 
<dd>Added in version 3.12.  <p>Join all the <b>&lt;input&gt;</b> arguments together using the <b>&lt;glue&gt;</b> string and store the result in the named <b>&lt;output_variable&gt;</b>.</p> <p>To join a list's elements, prefer to use the <b>JOIN</b> operator from the <b>list()</b> &lt;#command:list&gt; command. This allows for the elements to have special characters like <b>;</b> in them.</p> </dd>
</dl><dl> 
<dt><b>string(TOLOWER &lt;string&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Convert <b>&lt;string&gt;</b> to lower characters.</dd>
</dl><dl> 
<dt><b>string(TOUPPER &lt;string&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Convert <b>&lt;string&gt;</b> to upper characters.</dd>
</dl><dl> 
<dt><b>string(LENGTH &lt;string&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Store in an <b>&lt;output_variable&gt;</b> a given string's length in bytes. Note that this means if <b>&lt;string&gt;</b> contains multi-byte characters, the result stored in <b>&lt;output_variable&gt;</b> will <i>not</i> be the number of characters.</dd>
</dl><dl> 
<dt><b>string(SUBSTRING &lt;string&gt; &lt;begin&gt; &lt;length&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Store in an <b>&lt;output_variable&gt;</b> a substring of a given <b>&lt;string&gt;</b>. If <b>&lt;length&gt;</b> is <b>-1</b> the remainder of the string starting at <b>&lt;begin&gt;</b> will be returned. <p>Changed in version 3.2: If <b>&lt;string&gt;</b> is shorter than <b>&lt;length&gt;</b> then the end of the string is used instead. Previous versions of CMake reported an error in this case.</p>  <p>Both <b>&lt;begin&gt;</b> and <b>&lt;length&gt;</b> are counted in bytes, so care must be exercised if <b>&lt;string&gt;</b> could contain multi-byte characters.</p> </dd>
</dl><dl> 
<dt><b>string(STRIP &lt;string&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Store in an <b>&lt;output_variable&gt;</b> a substring of a given <b>&lt;string&gt;</b> with leading and trailing spaces removed.</dd>
</dl><dl> 
<dt><b>string(GENEX_STRIP &lt;string&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Added in version 3.1.  <p>Strip any <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; from the input <b>&lt;string&gt;</b> and store the result in the <b>&lt;output_variable&gt;</b>.</p> </dd>
</dl><dl> 
<dt><b>string(REPEAT &lt;string&gt; &lt;count&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Added in version 3.15.  <p>Produce the output string as the input <b>&lt;string&gt;</b> repeated <b>&lt;count&gt;</b> times.</p> </dd>
</dl><dl> 
<dt><b>string(REGEX QUOTE &lt;out-var&gt; &lt;input&gt;...)</b></dt> 
<dd>Added in version 4.2.  <p>Store in an <b>&lt;out-var&gt;</b> a regular expression matching the <b>&lt;input&gt;</b>. All characters that have special meaning in a regular expression are escaped, such that the output string can be used as part of a regular expression to match the input literally.</p> </dd>
</dl><h3>Comparison</h3> <dl> 
<dt><b>string(COMPARE LESS &lt;string1&gt; &lt;string2&gt; &lt;output_variable&gt;)</b></dt> 
 
<dt><b>string(COMPARE GREATER &lt;string1&gt; &lt;string2&gt; &lt;output_variable&gt;)</b></dt> 
 
<dt><b>string(COMPARE EQUAL &lt;string1&gt; &lt;string2&gt; &lt;output_variable&gt;)</b></dt> 
 
<dt><b>string(COMPARE NOTEQUAL &lt;string1&gt; &lt;string2&gt; &lt;output_variable&gt;)</b></dt> 
 
<dt><b>string(COMPARE LESS_EQUAL &lt;string1&gt; &lt;string2&gt; &lt;output_variable&gt;)</b></dt> 
 
<dt><b>string(COMPARE GREATER_EQUAL &lt;string1&gt; &lt;string2&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Compare the strings and store true or false in the <b>&lt;output_variable&gt;</b>. <p>Added in version 3.7: Added the <b>LESS_EQUAL</b> and <b>GREATER_EQUAL</b> options.</p>  </dd>
</dl><h3>Hashing</h3> <dl> 
<dt><b>string(&lt;HASH&gt; &lt;output_variable&gt; &lt;input&gt;)</b></dt> 
<dd>Compute a cryptographic hash of the <b>&lt;input&gt;</b> string. The supported <b>&lt;HASH&gt;</b> algorithm names are:</dd>
</dl> <dl> 
<dt><b><b>MD5</b></b></dt> 
<dd>Message-Digest Algorithm 5, RFC 1321.</dd> 
<dt><b><b>SHA1</b></b></dt> 
<dd>US Secure Hash Algorithm 1, RFC 3174.</dd> 
<dt><b><b>SHA224</b></b></dt> 
<dd>US Secure Hash Algorithms, RFC 4634.</dd> 
<dt><b><b>SHA256</b></b></dt> 
<dd>US Secure Hash Algorithms, RFC 4634.</dd> 
<dt><b><b>SHA384</b></b></dt> 
<dd>US Secure Hash Algorithms, RFC 4634.</dd> 
<dt><b><b>SHA512</b></b></dt> 
<dd>US Secure Hash Algorithms, RFC 4634.</dd> 
<dt><b><b>SHA3_224</b></b></dt> 
<dd>Keccak SHA-3.</dd> 
<dt><b><b>SHA3_256</b></b></dt> 
<dd>Keccak SHA-3.</dd> 
<dt><b><b>SHA3_384</b></b></dt> 
<dd>Keccak SHA-3.</dd> 
<dt><b><b>SHA3_512</b></b></dt> 
<dd>Keccak SHA-3.</dd>
</dl>
<p>Added in version 3.8: Added the <b>SHA3_*</b> hash algorithms.</p>
<h3>Generation</h3> <dl> 
<dt><b>string(ASCII &lt;number&gt; [&lt;number&gt; ...] &lt;output_variable&gt;)</b></dt> 
<dd>Convert all numbers into corresponding ASCII characters.</dd>
</dl><dl> 
<dt><b>string(HEX &lt;string&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Added in version 3.18.  <p>Convert each byte in the input <b>&lt;string&gt;</b> to its hexadecimal representation and store the concatenated hex digits in the <b>&lt;output_variable&gt;</b>. Letters in the output (<b>a</b> through <b>f</b>) are in lowercase.</p> </dd>
</dl><dl> 
<dt><b>string(CONFIGURE &lt;string&gt; &lt;output_variable&gt; [@ONLY] [ESCAPE_QUOTES])</b></dt> 
<dd>Transform a <b>&lt;string&gt;</b> like <b>configure_file()</b> &lt;#command:configure_file&gt; transforms a file.</dd>
</dl><dl> 
<dt><b>string(MAKE_C_IDENTIFIER &lt;string&gt; &lt;output_variable&gt;)</b></dt> 
<dd>Convert each non-alphanumeric character in the input <b>&lt;string&gt;</b> to an underscore and store the result in the <b>&lt;output_variable&gt;</b>. If the first character of the <b>&lt;string&gt;</b> is a digit, an underscore will also be prepended to the result.</dd>
</dl><dl> 
<dt><b>string(RANDOM [LENGTH &lt;length&gt;] [ALPHABET &lt;alphabet&gt;] [RANDOM_SEED &lt;seed&gt;] &lt;output_variable&gt;)</b></dt> 
<dd>Return a random string of given <b>&lt;length&gt;</b> consisting of characters from the given <b>&lt;alphabet&gt;</b>. Default length is 5 characters and default alphabet is all numbers and upper and lower case letters. If an integer <b>RANDOM_SEED</b> is given, its value will be used to seed the random number generator.</dd>
</dl><dl> 
<dt><b>string(TIMESTAMP &lt;output_variable&gt; [&lt;format_string&gt;] [UTC])</b></dt> 
<dd>Write a string representation of the current date and/or time to the <b>&lt;output_variable&gt;</b>. <p>If the command is unable to obtain a timestamp, the <b>&lt;output_variable&gt;</b> will be set to the empty string <b>&quot;&quot;</b>.</p> <p>The optional <b>UTC</b> flag requests the current date/time representation to be in Coordinated Universal Time (UTC) rather than local time.</p> <p>The optional <b>&lt;format_string&gt;</b> may contain the following format specifiers:</p> </dd>
</dl> <dl> 
<dt><b><b>%%</b></b></dt> 
<dd>Added in version 3.8.  <p>A literal percent sign (%).</p> </dd> 
<dt><b><b>%d</b></b></dt> 
<dd>The day of the current month (01-31).</dd> 
<dt><b><b>%H</b></b></dt> 
<dd>The hour on a 24-hour clock (00-23).</dd> 
<dt><b><b>%I</b></b></dt> 
<dd>The hour on a 12-hour clock (01-12).</dd> 
<dt><b><b>%j</b></b></dt> 
<dd>The day of the current year (001-366).</dd> 
<dt><b><b>%m</b></b></dt> 
<dd>The month of the current year (01-12).</dd> 
<dt><b><b>%b</b></b></dt> 
<dd>Added in version 3.7.  <p>Abbreviated month name (e.g. Oct).</p> </dd> 
<dt><b><b>%B</b></b></dt> 
<dd>Added in version 3.10.  <p>Full month name (e.g. October).</p> </dd> 
<dt><b><b>%M</b></b></dt> 
<dd>The minute of the current hour (00-59).</dd> 
<dt><b><b>%s</b></b></dt> 
<dd>Added in version 3.6.  <p>Seconds since midnight (UTC) 1-Jan-1970 (UNIX time).</p> </dd> 
<dt><b><b>%S</b></b></dt> 
<dd>The second of the current minute. 60 represents a leap second. (00-60)</dd> 
<dt><b><b>%f</b></b></dt> 
<dd>Added in version 3.23.  <p>The microsecond of the current second (000000-999999).</p> </dd> 
<dt><b><b>%U</b></b></dt> 
<dd>The week number of the current year (00-53).</dd> 
<dt><b><b>%V</b></b></dt> 
<dd>Added in version 3.22.  <p>The ISO 8601 week number of the current year (01-53).</p> </dd> 
<dt><b><b>%w</b></b></dt> 
<dd>The day of the current week. 0 is Sunday. (0-6)</dd> 
<dt><b><b>%a</b></b></dt> 
<dd>Added in version 3.7.  <p>Abbreviated weekday name (e.g. Fri).</p> </dd> 
<dt><b><b>%A</b></b></dt> 
<dd>Added in version 3.10.  <p>Full weekday name (e.g. Friday).</p> </dd> 
<dt><b><b>%y</b></b></dt> 
<dd>The last two digits of the current year (00-99).</dd> 
<dt><b><b>%Y</b></b></dt> 
<dd>The current year.</dd> 
<dt><b><b>%z</b></b></dt> 
<dd>Added in version 3.26.  <p>The offset of the time zone from UTC, in hours and minutes, with format <b>+hhmm</b> or <b>-hhmm</b>.</p> </dd> 
<dt><b><b>%Z</b></b></dt> 
<dd>Added in version 3.26.  <p>The time zone name.</p> </dd>
</dl>
<p>Unknown format specifiers will be ignored and copied to the output as-is.</p>
<p>If no explicit <b>&lt;format_string&gt;</b> is given, it will default to:</p> <ul> <li><b>%Y-%m-%dT%H:%M:%S</b> for local time.</li> <li><b>%Y-%m-%dT%H:%M:%SZ</b> for UTC.</li>
</ul>
<p>Added in version 3.8: If the <b>SOURCE_DATE_EPOCH</b> environment variable is set, its value will be used instead of the current time. See &lt;https://reproducible-builds.org/specs/source-date-epoch/&gt; for details.</p>
<dl> 
<dt><b>string(UUID &lt;output_variable&gt; NAMESPACE &lt;namespace&gt; NAME &lt;name&gt; TYPE &lt;MD5|SHA1&gt; [UPPER])</b></dt> 
<dd>Added in version 3.1.  <p>Create a universally unique identifier (aka GUID) as per RFC4122 based on the hash of the combined values of <b>&lt;namespace&gt;</b> (which itself has to be a valid UUID) and <b>&lt;name&gt;</b>. The hash algorithm can be either <b>MD5</b> (Version 3 UUID) or <b>SHA1</b> (Version 5 UUID). A UUID has the format <b>xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx</b> where each <b>x</b> represents a lower case hexadecimal character. Where required, an uppercase representation can be requested with the optional <b>UPPER</b> flag.</p> </dd>
</dl><h3>JSON</h3>
<p>Added in version 3.19.</p>

<p>Functionality for querying a JSON string.</p>
<p><b>Note:</b></p> <p>In each of the following JSON-related subcommands, if the optional <b>ERROR_VARIABLE</b> argument is given, errors will be reported in <b>&lt;error-variable&gt;</b> and the <b>&lt;out-var&gt;</b> will be set to <b>&lt;member|index&gt;-[&lt;member|index&gt;...]-NOTFOUND</b> with the path elements up to the point where the error occurred, or just <b>NOTFOUND</b> if there is no relevant path. If an error occurs but the <b>ERROR_VARIABLE</b> option is not present, a fatal error message is generated. If no error occurs, the <b>&lt;error-variable&gt;</b> will be set to <b>NOTFOUND</b>.</p><p>In the following subcommands, the <b>&lt;json-string&gt;</b> argument should be written as a Quoted Argument &lt;#quoted-argument&gt; to ensure the entire JSON string is passed as a single argument even if it contains semicolons.</p> <dl> 
<dt><b>string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-variable&gt;] GET &lt;json-string&gt; [&lt;member|index&gt; ...])</b></dt> 
<dd>Get an element from <b>&lt;json-string&gt;</b> at the location given by the list of <b>&lt;member|index&gt;</b> arguments. Array and object elements will be returned as a JSON string. Boolean elements will be returned as <b>ON</b> or <b>OFF</b>. Null elements will be returned as an empty string. Number and string types will be returned as strings.</dd>
</dl><dl> 
<dt><b>string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-variable&gt;] GET_RAW &lt;json-string&gt; [&lt;member|index&gt; ...])</b></dt> 
<dd>Added in version 4.3.  <p>Get an element from <b>&lt;json-string&gt;</b> at the location given by the list of <b>&lt;member|index&gt;</b> arguments. Similar to <b>GET</b>, but does not convert number, string, boolean, or null elements.</p> </dd>
</dl><dl> 
<dt><b>string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-variable&gt;] TYPE &lt;json-string&gt; [&lt;member|index&gt; ...])</b></dt> 
<dd>Get the type of an element in <b>&lt;json-string&gt;</b> at the location given by the list of <b>&lt;member|index&gt;</b> arguments. The <b>&lt;out-var&gt;</b> will be set to one of <b>NULL</b>, <b>NUMBER</b>, <b>STRING</b>, <b>BOOLEAN</b>, <b>ARRAY</b>, or <b>OBJECT</b>.</dd>
</dl><dl> 
<dt><b>string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-var&gt;] MEMBER &lt;json-string&gt; [&lt;member|index&gt; ...] &lt;index&gt;)</b></dt> 
<dd>Get the name of the <b>&lt;index&gt;</b>-th member in <b>&lt;json-string&gt;</b> at the location given by the list of <b>&lt;member|index&gt;</b> arguments. Requires an element of object type.</dd>
</dl><dl> 
<dt><b>string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-variable&gt;] LENGTH &lt;json-string&gt; [&lt;member|index&gt; ...])</b></dt> 
<dd>Get the length of an element in <b>&lt;json-string&gt;</b> at the location given by the list of <b>&lt;member|index&gt;</b> arguments. Requires an element of array or object type.</dd>
</dl><dl> 
<dt><b>string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-variable&gt;] REMOVE &lt;json-string&gt; &lt;member|index&gt; [&lt;member|index&gt; ...])</b></dt> 
<dd>Remove an element from <b>&lt;json-string&gt;</b> at the location given by the list of <b>&lt;member|index&gt;</b> arguments. The JSON string without the removed element will be stored in <b>&lt;out-var&gt;</b>.</dd>
</dl><dl> 
<dt><b>string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-variable&gt;] SET &lt;json-string&gt; &lt;member|index&gt; [&lt;member|index&gt; ...] &lt;value&gt;)</b></dt> 
<dd>Set an element in <b>&lt;json-string&gt;</b> at the location given by the list of <b>&lt;member|index&gt;</b> arguments to <b>&lt;value&gt;</b>. The contents of <b>&lt;value&gt;</b> should be valid JSON. If <b>&lt;json-string&gt;</b> is an array, <b>&lt;value&gt;</b> can be appended to the end of the array by using a number greater or equal to the array length as the <b>&lt;member|index&gt;</b> argument.</dd>
</dl><dl> 
<dt><b>string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-var&gt;] EQUAL &lt;json-string1&gt; &lt;json-string2&gt;)</b></dt> 
<dd>Compare the two JSON objects given by <b>&lt;json-string1&gt;</b> and <b>&lt;json-string2&gt;</b> for equality. The contents of <b>&lt;json-string1&gt;</b> and <b>&lt;json-string2&gt;</b> should be valid JSON. The <b>&lt;out-var&gt;</b> will be set to a true value if the JSON objects are considered equal, or a false value otherwise.</dd>
</dl><dl> 
<dt><b>string(JSON &lt;out-var&gt; [ERROR_VARIABLE &lt;error-var&gt;] STRING_ENCODE &lt;string&gt;)</b></dt> 
<dd>Added in version 4.3.  <p>Turn a raw string into a JSON string surrounded by quotes. Special characters will be properly escaped inside the JSON string.</p> </dd>
</dl><h3>unset</h3>
<p>Unset a variable, cache variable, or environment variable.</p> <h3>Unset Normal Variable</h3> <dl> 
<dt><b>unset(&lt;variable&gt; [PARENT_SCOPE])</b></dt> 
<dd>Removes a normal variable from the current scope, causing it to become undefined. <p>If <b>PARENT_SCOPE</b> is present then the variable is removed from the scope above the current scope. See the same option in the <b>set()</b> &lt;#command:set&gt; command for further details.</p> </dd>
</dl><p><b>Note:</b></p> <p>When evaluating Variable References &lt;#variable-references&gt; of the form <b>${VAR}</b>, CMake first searches for a normal variable with that name. If no such normal variable exists, CMake will then search for a cache entry with that name. Because of this, <b>unsetting a normal variable can expose a cache variable</b> <b>that was previously hidden</b>. To force a variable reference of the form <b>${VAR}</b> to return an empty string, use <b>set(&lt;variable&gt; &quot;&quot;)</b>, which clears the normal variable but leaves it defined.</p><h3>Unset Cache Entry</h3> <dl> 
<dt><b>unset(CACHE{&lt;variable&gt;})</b></dt> 
<dd>Added in version 4.2.  <p>Removes <b>&lt;variable&gt;</b> from the cache, causing it to become undefined.</p> </dd>
</dl><dl> 
<dt><b>unset(&lt;variable&gt; CACHE)</b></dt> 
<dd>This signature is supported for compatibility purpose. Use preferably the other one.</dd>
</dl><h3>Unset Environment Variable</h3> <dl> 
<dt><b>unset(ENV{&lt;variable&gt;})</b></dt> 
<dd>Removes <b>&lt;variable&gt;</b> from the currently available <b>Environment Variables</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-env-variables/">cmake-env-variables</a>(7)&gt;. Subsequent calls of <b>$ENV{&lt;variable&gt;}</b> will return the empty string. <p>This command affects only the current CMake process, not the process from which CMake was called, nor the system environment at large, nor the environment of subsequent build or test processes.</p> </dd>
</dl><h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>set()</b> &lt;#command:set&gt;</dd>
</dl><h3>variable_watch</h3>
<p>Watch the CMake variable for change.</p> 
<pre>variable_watch(&lt;variable&gt; [&lt;command&gt;])
</pre>
<p>If the specified <b>&lt;variable&gt;</b> changes and no <b>&lt;command&gt;</b> is given, a message will be printed to inform about the change.</p>
<p>If <b>&lt;command&gt;</b> is given, this command will be executed instead. The command will receive the following arguments: <b>COMMAND(&lt;variable&gt; &lt;access&gt; &lt;value&gt; &lt;current_list_file&gt; &lt;stack&gt;)</b></p> <dl> 
<dt><b><b>&lt;variable&gt;</b></b></dt> 
<dd>Name of the variable being accessed.</dd> 
<dt><b><b>&lt;access&gt;</b></b></dt> 
<dd>One of <b>READ_ACCESS</b>, <b>UNKNOWN_READ_ACCESS</b>, <b>MODIFIED_ACCESS</b>, <b>UNKNOWN_MODIFIED_ACCESS</b>, or <b>REMOVED_ACCESS</b>. The <b>UNKNOWN_</b> values are only used when the variable has never been set. Once set, they are never used again during the same CMake run, even if the variable is later unset.</dd> 
<dt><b><b>&lt;value&gt;</b></b></dt> 
<dd>The value of the variable. On a modification, this is the new (modified) value of the variable. On removal, the value is empty.</dd> 
<dt><b><b>&lt;current_list_file&gt;</b></b></dt> 
<dd>Full path to the file doing the access.</dd> 
<dt><b><b>&lt;stack&gt;</b></b></dt> 
<dd>List of absolute paths of all files currently on the stack of file inclusion, with the bottom-most file first and the currently processed file (that is, <b>current_list_file</b>) last.</dd>
</dl><p>Note that for some accesses such as <b>list(APPEND)</b> &lt;#append&gt;, the watcher is executed twice, first with a read access and then with a write one. Also note that an <b>if(DEFINED)</b> &lt;#defined&gt; query on the variable does not register as an access and the watcher is not executed.</p>
<p>Only non-cache variables can be watched using this command. Access to cache variables is never watched. However, the existence of a cache variable <b>var</b> causes accesses to the non-cache variable <b>var</b> to not use the <b>UNKNOWN_</b> prefix, even if a non-cache variable <b>var</b> has never existed.</p> <h3>while</h3>
<p>Evaluate a group of commands while a condition is true</p> 
<pre>while(&lt;condition&gt;)
  &lt;commands&gt;
endwhile()
</pre>
<p>All commands between while and the matching <b>endwhile()</b> &lt;#command:endwhile&gt; are recorded without being invoked. Once the <b>endwhile()</b> &lt;#command:endwhile&gt; is evaluated, the recorded list of commands is invoked as long as the <b>&lt;condition&gt;</b> is true.</p>
<p>The <b>&lt;condition&gt;</b> has the same syntax and is evaluated using the same logic as described at length for the <b>if()</b> &lt;#command:if&gt; command.</p>
<p>The commands <b>break()</b> &lt;#command:break&gt; and <b>continue()</b> &lt;#command:continue&gt; provide means to escape from the normal control flow.</p>
<p>Per legacy, the <b>endwhile()</b> &lt;#command:endwhile&gt; command admits an optional <b>&lt;condition&gt;</b> argument. If used, it must be a verbatim repeat of the argument of the opening <b>while</b> command.</p> <h3>See Also</h3> <ul> <li><b>break()</b> &lt;#command:break&gt;</li> <li><b>continue()</b> &lt;#command:continue&gt;</li> <li><b>foreach()</b> &lt;#command:foreach&gt;</li> <li><b>endwhile()</b> &lt;#command:endwhile&gt;</li>
</ul><h2>PROJECT COMMANDS</h2>
<p>These commands are available only in CMake projects.</p> <h3>add_compile_definitions</h3>
<p>Added in version 3.12.</p>

<p>Add preprocessor definitions to the compilation of source files.</p> 
<pre>add_compile_definitions(&lt;definition&gt; ...)
</pre>
<p>Adds preprocessor definitions to the compiler command line.</p>
<p>The preprocessor definitions are added to the <b>COMPILE_DEFINITIONS</b> &lt;#prop_dir:COMPILE_DEFINITIONS&gt; directory property for the current <b>CMakeLists</b> file. They are also added to the <b>COMPILE_DEFINITIONS</b> &lt;#prop_tgt:COMPILE_DEFINITIONS&gt; target property for each target in the current <b>CMakeLists</b> file.</p>
<p>Definitions are specified using the syntax <b>VAR</b> or <b>VAR=value</b>. Function-style definitions are not supported. CMake will automatically escape the value correctly for the native build system (note that CMake language syntax may require escapes to specify some values).</p>
<p>Added in version 3.26: Any leading <b>-D</b> on an item will be removed.</p>

<p>Arguments to <b>add_compile_definitions</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The command <b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt; adds target-specific definitions.</dd>
</dl><h3>add_compile_options</h3>
<p>Add options to the compilation of source files.</p> 
<pre>add_compile_options(&lt;option&gt; ...)
</pre>
<p>Adds options to the <b>COMPILE_OPTIONS</b> &lt;#prop_dir:COMPILE_OPTIONS&gt; directory property. These options are used when compiling targets from the current directory and below.</p>
<p><b>Note:</b></p> <p>These options are not used when linking. See the <b>add_link_options()</b> &lt;#command:add_link_options&gt; command for that.</p><h3>Arguments</h3>
<p>Arguments to <b>add_compile_options</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p> <h3>Option De-duplication</h3>
<p>The final set of options used for a target is constructed by accumulating options from the current target and the usage requirements of its dependencies. The set of options is de-duplicated to avoid repetition.</p>
<p>Added in version 3.12: While beneficial for individual options, the de-duplication step can break up option groups. For example, <b>-option A -option B</b> becomes <b>-option A B</b>. One may specify a group of options using shell-like quoting along with a <b>SHELL:</b> prefix. The <b>SHELL:</b> prefix is dropped, and the rest of the option string is parsed using the <b>separate_arguments()</b> &lt;#command:separate_arguments&gt; <b>UNIX_COMMAND</b> mode. For example, <b>&quot;SHELL:-option A&quot; &quot;SHELL:-option B&quot;</b> becomes <b>-option A -option B</b>.</p>
 <h3>Example</h3>
<p>Since different compilers support different options, a typical use of this command is in a compiler-specific conditional clause:</p> 
<pre>if (MSVC)
    # warning level 4
    add_compile_options(/W4)
else()
    # additional warnings
    add_compile_options(-Wall -Wextra -Wpedantic)
endif()
</pre>
<p>To set per-language options, use the <b>$&lt;COMPILE_LANGUAGE&gt;</b> &lt;#genex:COMPILE_LANGUAGE&gt; or <b>$&lt;COMPILE_LANGUAGE:languages&gt;</b> &lt;#genex:COMPILE_LANGUAGE:languages&gt; generator expressions.</p> <h3>See Also</h3> <ul> <li>This command can be used to add any options. However, for adding preprocessor definitions and include directories it is recommended to use the more specific commands <b>add_compile_definitions()</b> &lt;#command:add_compile_definitions&gt; and <b>include_directories()</b> &lt;#command:include_directories&gt;.</li> <li>The command <b>target_compile_options()</b> &lt;#command:target_compile_options&gt; adds target-specific options.</li> <li>This command adds compile options for all languages. Use the <b>COMPILE_LANGUAGE</b> &lt;#genex:COMPILE_LANGUAGE&gt; generator expression to specify per-language compile options.</li> <li>The source file property <b>COMPILE_OPTIONS</b> &lt;#prop_sf:COMPILE_OPTIONS&gt; adds options to one source file.</li> <li><b>add_link_options()</b> &lt;#command:add_link_options&gt; adds options for linking.</li> <li><b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; and <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; add language-wide flags passed to all invocations of the compiler. This includes invocations that drive compiling and those that drive linking.</li>
</ul><h3>add_custom_command</h3>
<p>Add a custom build rule to the generated build system.</p> <h3>Synopsis</h3> 
<pre>Generating Files
  add_custom_command(OUTPUT &lt;output1&gt; [&lt;output2&gt; ...]
                     COMMAND &lt;command1&gt; [ARGS] [&lt;args1&gt;...]
                     [...])
Build Events
  add_custom_command(TARGET &lt;target&gt;
                     PRE_BUILD | PRE_LINK | POST_BUILD
                     [...])
</pre>
<h3>Generating Files</h3> <dl> 
<dt><b>add_custom_command(OUTPUT &lt;output1&gt; [&lt;output2&gt; ...] COMMAND &lt;command1&gt; [ARGS] [&lt;args1&gt;...] [...])</b></dt> 
<dd>Add a custom command to produce an output:</dd>
</dl> 
<pre>add_custom_command(OUTPUT &lt;output1&gt; [&lt;output2&gt; ...]
                   COMMAND &lt;command1&gt; [ARGS] [&lt;args1&gt;...]
                   [COMMAND &lt;command2&gt; [ARGS] [&lt;args2&gt;...]] ...
                   [MAIN_DEPENDENCY depend]
                   [DEPENDS &lt;depends&gt;...]
                   [BYPRODUCTS &lt;files&gt;...]
                   [IMPLICIT_DEPENDS &lt;lang1&gt; &lt;depend1&gt;
                                    [&lt;lang2&gt; &lt;depend2&gt;] ...]
                   [WORKING_DIRECTORY &lt;dir&gt;]
                   [COMMENT &lt;comment&gt;]
                   [DEPFILE &lt;depfile&gt;]
                   [JOB_POOL &lt;job_pool&gt;]
                   [JOB_SERVER_AWARE &lt;bool&gt;]
                   [VERBATIM] [APPEND] [USES_TERMINAL]
                   [CODEGEN]
                   [COMMAND_EXPAND_LISTS]
                   [DEPENDS_EXPLICIT_ONLY])
</pre>
<p>This defines a command to generate specified <b>OUTPUT</b> file(s). A target created in the same directory (<b>CMakeLists.txt</b> file) that specifies any output of the custom command as a source file is given a rule to generate the file using the command at build time.</p>
<p>Do not list the output in more than one independent target that may build in parallel or the instances of the rule may conflict. Instead, use the <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; command to drive the command and make the other targets depend on that one. See the Example: Generating Files for Multiple Targets below.</p>
<p>The options are:</p> <dl> 
<dt><b><b>APPEND</b></b></dt> 
<dd>Append the <b>COMMAND</b> and <b>DEPENDS</b> option values to the custom command for the first output specified. There must have already been a previous call to this command with the same output. <p>If the previous call specified the output via a generator expression, the output specified by the current call must match in at least one configuration after evaluating generator expressions. In this case, the appended commands and dependencies apply to all configurations.</p> <p>The <b>COMMENT</b>, <b>MAIN_DEPENDENCY</b>, and <b>WORKING_DIRECTORY</b> options are currently ignored when <b>APPEND</b> is given, but may be used in the future.</p> </dd> 
<dt><b><b>BYPRODUCTS</b></b></dt> 
<dd>Added in version 3.2.  <p>Specify the files the command is expected to produce but whose modification time may or may not be newer than the dependencies. If a byproduct name is a relative path it will be interpreted relative to the build tree directory corresponding to the current source directory. Each byproduct file will be marked with the <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; source file property automatically.</p> <p><i>See policy</i> <b>CMP0058</b> &lt;#policy:CMP0058&gt; <i>for the motivation behind this feature.</i></p> <p>Explicit specification of byproducts is supported by the <b>Ninja</b> &lt;#generator:Ninja&gt; generator to tell the <b>ninja</b> build tool how to regenerate byproducts when they are missing. It is also useful when other build rules (e.g. custom commands) depend on the byproducts. Ninja requires a build rule for any generated file on which another rule depends even if there are order-only dependencies to ensure the byproducts will be available before their dependents build.</p> <p>The Makefile Generators &lt;#makefile-generators&gt; will remove <b>BYPRODUCTS</b> and other <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; files during <b>make clean</b>.</p> <p>This keyword cannot be used with <b>APPEND</b> (see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;). All byproducts must be set in the first call to <b>add_custom_command(OUTPUT...)</b> for the output files.</p> <p>Added in version 3.20: Arguments to <b>BYPRODUCTS</b> may use a restricted set of <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;. Target-dependent expressions &lt;#target-dependent-expressions&gt; are not permitted.</p>  <p>Changed in version 3.28: In targets using File Sets &lt;#file-sets&gt;, custom command byproducts are now considered private unless they are listed in a non-private file set. See policy <b>CMP0154</b> &lt;#policy:CMP0154&gt;.</p>  </dd> 
<dt><b><b>COMMAND</b></b></dt> 
<dd>Specify the command-line(s) to execute at build time. At least one <b>COMMAND</b> would normally be given, but certain patterns may omit it, such as adding commands in separate calls using <b>APPEND</b>. <p>If more than one <b>COMMAND</b> is specified, they will be executed in order, but <i>not</i> necessarily composed into a stateful shell or batch script. To run a full script, use the <b>configure_file()</b> &lt;#command:configure_file&gt; command or the <b>file(GENERATE)</b> &lt;#generate&gt; command to create it, and then specify a <b>COMMAND</b> to launch it.</p> <p>The optional <b>ARGS</b> argument is for backward compatibility and will be ignored.</p> <p>If <b>COMMAND</b> specifies an executable target name (created by the <b>add_executable()</b> &lt;#command:add_executable&gt; command), it will automatically be replaced by the location of the executable created at build time if either of the following is true:</p> </dd>
</dl> <ul> <li>The target is not being cross-compiled (i.e. the <b>CMAKE_CROSSCOMPILING</b> &lt;#variable:CMAKE_CROSSCOMPILING&gt; variable is not set to true).</li> <li>Added in version 3.6: The target is being cross-compiled and an emulator is provided (i.e. its <b>CROSSCOMPILING_EMULATOR</b> &lt;#prop_tgt:CROSSCOMPILING_EMULATOR&gt; target property is set). In this case, the contents of <b>CROSSCOMPILING_EMULATOR</b> &lt;#prop_tgt:CROSSCOMPILING_EMULATOR&gt; will be prepended to the command before the location of the target executable.  </li>
</ul>
<p>If neither of the above conditions are met, it is assumed that the command name is a program to be found on the <b>PATH</b> at build time.</p>
<p>Arguments to <b>COMMAND</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;. Use the <b>TARGET_FILE</b> &lt;#genex:TARGET_FILE&gt; generator expression to refer to the location of a target later in the command line (i.e. as a command argument rather than as the command to execute).</p>
<p>Whenever one of the following target based generator expressions are used as a command to execute or is mentioned in a command argument, a target-level dependency will be added automatically so that the mentioned target will be built before any target using this custom command (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> <ul> <li><b>TARGET_FILE</b></li> <li><b>TARGET_LINKER_FILE</b></li> <li><b>TARGET_SONAME_FILE</b></li> <li><b>TARGET_PDB_FILE</b></li>
</ul>
<p>This target-level dependency does NOT add a file-level dependency that would cause the custom command to re-run whenever the executable is recompiled. List target names with the <b>DEPENDS</b> option to add such file-level dependencies.</p>
<dl> 
<dt><b><b>COMMENT</b></b></dt> 
<dd>Display the given message before the commands are executed at build time. This will be ignored if <b>APPEND</b> is given, although a future version may use it. <p>Added in version 3.26: Arguments to <b>COMMENT</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p>  </dd> 
<dt><b><b>DEPENDS</b></b></dt> 
<dd>Specify files on which the command depends. Each argument is converted to a dependency as follows:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>If the argument is the name of a target (created by the <b>add_custom_target()</b> &lt;#command:add_custom_target&gt;, <b>add_executable()</b> &lt;#command:add_executable&gt;, or <b>add_library()</b> &lt;#command:add_library&gt; command) a target-level dependency is created to make sure the target is built before any target using this custom command. Additionally, if the target is an executable or library, a file-level dependency is created to cause the custom command to re-run whenever the target is recompiled.</dd> 
<dt>2.</dt> 
<dd>If the argument is an absolute path, a file-level dependency is created on that path.</dd> 
<dt>3.</dt> 
<dd>If the argument is the name of a source file that has been added to a target or on which a source file property has been set, a file-level dependency is created on that source file.</dd> 
<dt>4.</dt> 
<dd>If the argument is a relative path and it exists in the current source directory, a file-level dependency is created on that file in the current source directory.</dd> 
<dt>5.</dt> 
<dd>Otherwise, a file-level dependency is created on that path relative to the current binary directory.</dd>
</dl>
<p>If any dependency is an <b>OUTPUT</b> of another custom command in the same directory (<b>CMakeLists.txt</b> file), CMake automatically brings the other custom command into the target in which this command is built.</p>
<p>Added in version 3.16: A target-level dependency is added if any dependency is listed as <b>BYPRODUCTS</b> of a target or any of its build events in the same directory to ensure the byproducts will be available.</p>

<p>If <b>DEPENDS</b> is not specified, the command will run whenever the <b>OUTPUT</b> is missing; if the command does not actually create the <b>OUTPUT</b>, the rule will always run.</p>
<p>Added in version 3.1: Arguments to <b>DEPENDS</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p>

<dl> 
<dt><b><b>COMMAND_EXPAND_LISTS</b></b></dt> 
<dd>Added in version 3.8.  <p>Lists in <b>COMMAND</b> arguments will be expanded, including those created with <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;, allowing <b>COMMAND</b> arguments such as <b>${CC} &quot;-I$&lt;JOIN:$&lt;TARGET_PROPERTY:foo,INCLUDE_DIRECTORIES&gt;,;-I&gt;&quot; foo.cc</b> to be properly expanded.</p> <p>This keyword cannot be used with <b>APPEND</b> (see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;). If the appended commands need this option to be set, it must be set on the first call to <b>add_custom_command(OUTPUT...)</b> for the output files.</p> </dd> 
<dt><b><b>CODEGEN</b></b></dt> 
<dd>Added in version 3.31.  <p>Adds the custom command to a global <b>codegen</b> target that can be used to execute the custom command while avoiding the majority of the build graph.</p> <p>This option is supported only by Ninja Generators &lt;#ninja-generators&gt; and Makefile Generators &lt;#makefile-generators&gt;, and is ignored by other generators. Furthermore, this option is allowed only if policy <b>CMP0171</b> &lt;#policy:CMP0171&gt; is set to <b>NEW</b>.</p> <p>This keyword cannot be used with <b>APPEND</b> (see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;). It can only be set on the first call to <b>add_custom_command(OUTPUT...)</b> for the output files.</p> </dd> 
<dt><b><b>IMPLICIT_DEPENDS</b></b></dt> 
<dd>Request scanning of implicit dependencies of an input file. The language given specifies the programming language whose corresponding dependency scanner should be used. Currently only <b>C</b> and <b>CXX</b> language scanners are supported. The language has to be specified for every file in the <b>IMPLICIT_DEPENDS</b> list. Dependencies discovered from the scanning are added to those of the custom command at build time. Note that the <b>IMPLICIT_DEPENDS</b> option is currently supported only for Makefile generators and will be ignored by other generators. <p><b>Note:</b></p> </dd>
</dl> <p>This option cannot be specified at the same time as <b>DEPFILE</b> option.</p><dl> 
<dt><b><b>JOB_POOL</b></b></dt> 
<dd>Added in version 3.15.  <p>Specify a <b>pool</b> &lt;#prop_gbl:JOB_POOLS&gt; for the <b>Ninja</b> &lt;#generator:Ninja&gt; generator. Incompatible with <b>USES_TERMINAL</b>, which implies the <b>console</b> pool. Using a pool that is not defined by <b>JOB_POOLS</b> &lt;#prop_gbl:JOB_POOLS&gt; causes an error by ninja at build time.</p> <p>This keyword cannot be used with <b>APPEND</b> (see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;). Job pools can only be specified in the first call to <b>add_custom_command(OUTPUT...)</b> for the output files.</p> </dd> 
<dt><b><b>JOB_SERVER_AWARE</b></b></dt> 
<dd>Added in version 3.28.  <p>Specify that the command is GNU Make job server aware.</p> <p>For the <b>Unix Makefiles</b> &lt;#generator:Unix Makefiles&gt;, <b>MSYS Makefiles</b> &lt;#generator:MSYS Makefiles&gt;, and <b>MinGW Makefiles</b> &lt;#generator:MinGW Makefiles&gt; generators this will add the <b>+</b> prefix to the recipe line. See the GNU Make Documentation &lt;https://www.gnu.org/software/make/manual/html_node/MAKE-Variable.html&gt; for more information.</p> <p>This option is silently ignored by other generators.</p> <p>This keyword cannot be used with <b>APPEND</b> (see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;). Job server awareness can only be specified in the first call to <b>add_custom_command(OUTPUT...)</b> for the output files.</p> </dd>
</dl>

<dl> 
<dt><b><b>MAIN_DEPENDENCY</b></b></dt> 
<dd>Specify the primary input source file to the command. This is treated just like any value given to the <b>DEPENDS</b> option but also suggests to Visual Studio Generators &lt;#visual-studio-generators&gt; where to hang the custom command. Each source file may have at most one command specifying it as its main dependency. A compile command (i.e. for a library or an executable) counts as an implicit main dependency which gets silently overwritten by a custom command specification. <p>This option is currently ignored if <b>APPEND</b> is given, but a future version may use it.</p> </dd> 
<dt><b><b>OUTPUT</b></b></dt> 
<dd>Specify the output files the command is expected to produce. Each output file will be marked with the <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; source file property automatically. If the output of the custom command is not actually created as a file on disk it should be marked with the <b>SYMBOLIC</b> &lt;#prop_sf:SYMBOLIC&gt; source file property. <p>If an output file name is a relative path, its absolute path is determined by interpreting it relative to:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>the build directory corresponding to the current source directory (<b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt;), or</dd> 
<dt>2.</dt> 
<dd>the current source directory (<b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;).</dd>
</dl>
<p>The path in the build directory is preferred unless the path in the source tree is mentioned as an absolute source file path elsewhere in the current directory.</p>
<p>The output file path may not contain <b>&lt;</b> or <b>&gt;</b> characters.</p>
<p>Added in version 3.20: Arguments to <b>OUTPUT</b> may use a restricted set of <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;. Target-dependent expressions &lt;#target-dependent-expressions&gt; are not permitted.</p>

<p>Changed in version 3.28: In targets using File Sets &lt;#file-sets&gt;, custom command outputs are now considered private unless they are listed in a non-private file set. See policy <b>CMP0154</b> &lt;#policy:CMP0154&gt;.</p>

<p>Changed in version 3.30: The output file path may now use <b>#</b> characters, except when using the <b>Borland Makefiles</b> &lt;#generator:Borland Makefiles&gt; generator.</p>

<dl> 
<dt><b><b>USES_TERMINAL</b></b></dt> 
<dd>Added in version 3.2.  <p>The command will be given direct access to the terminal if possible. With the <b>Ninja</b> &lt;#generator:Ninja&gt; generator, this places the command in the <b>console</b> <b>pool</b> &lt;#prop_gbl:JOB_POOLS&gt;.</p> <p>This keyword cannot be used with <b>APPEND</b> (see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;). If the appended commands need access to the terminal, it must be set on the first call to <b>add_custom_command(OUTPUT...)</b> for the output files.</p> </dd> 
<dt><b><b>VERBATIM</b></b></dt> 
<dd>All arguments to the commands will be escaped properly for the build tool so that the invoked command receives each argument unchanged. Note that one level of escapes is still used by the CMake language processor before add_custom_command even sees the arguments. Use of <b>VERBATIM</b> is recommended as it enables correct behavior. When <b>VERBATIM</b> is not given the behavior is platform specific because there is no protection of tool-specific special characters. <p>This keyword cannot be used with <b>APPEND</b> (see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;). If the appended commands need to be treated as <b>VERBATIM</b>, it must be set on the first call to <b>add_custom_command(OUTPUT...)</b> for the output files.</p> </dd> 
<dt><b><b>WORKING_DIRECTORY</b></b></dt> 
<dd>Execute the command with the given current working directory. If it is a relative path, it will be interpreted relative to the build tree directory corresponding to the current source directory. If not specified, set to <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt;. <p>This option is currently ignored if <b>APPEND</b> is given, but a future version may use it.</p> <p>Added in version 3.13: Arguments to <b>WORKING_DIRECTORY</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p>  </dd> 
<dt><b><b>DEPFILE</b></b></dt> 
<dd>Added in version 3.7.  <p>Specify a depfile which holds dependencies for the custom command. It is usually emitted by the custom command itself. This keyword may only be used if the generator supports it, as detailed below.</p> <p>The expected format, compatible with what is generated by <b>gcc</b> with the option <b>-M</b>, is independent of the generator or platform.</p> <p>The formal syntax, as specified using BNF &lt;https://en.wikipedia.org/wiki/Backus%E2%80%93Naur_form&gt; notation with the regular extensions, is the following:</p>  <pre><b>depfile</b>       ::= <b>rule</b> &lt;#grammar-token-depfile-rule&gt;*
<b>rule</b>          ::= <b>targets</b> &lt;#grammar-token-depfile-targets&gt; (':' (<b>separator</b> &lt;#grammar-token-depfile-separator&gt; <b>dependencies</b> &lt;#grammar-token-depfile-dependencies&gt;?)?)? <b>eol</b> &lt;#grammar-token-depfile-eol&gt;
<b>targets</b>       ::= <b>target</b> &lt;#grammar-token-depfile-target&gt; (<b>separator</b> &lt;#grammar-token-depfile-separator&gt; <b>target</b> &lt;#grammar-token-depfile-target&gt;)* <b>separator</b> &lt;#grammar-token-depfile-separator&gt;*
<b>target</b>        ::= <b>pathname</b> &lt;#grammar-token-depfile-pathname&gt;
<b>dependencies</b>  ::= <b>dependency</b> &lt;#grammar-token-depfile-dependency&gt; (<b>separator</b> &lt;#grammar-token-depfile-separator&gt; <b>dependency</b> &lt;#grammar-token-depfile-dependency&gt;)* <b>separator</b> &lt;#grammar-token-depfile-separator&gt;*
<b>dependency</b>    ::= <b>pathname</b> &lt;#grammar-token-depfile-pathname&gt;
<b>separator</b>     ::= (<b>space</b> &lt;#grammar-token-depfile-space&gt; | <b>line_continue</b> &lt;#grammar-token-depfile-line_continue&gt;)+
<b>line_continue</b> ::= '\' <b>eol</b> &lt;#grammar-token-depfile-eol&gt;
<b>space</b>         ::= ' ' | '\t'
<b>pathname</b>      ::= <b>character</b> &lt;#grammar-token-depfile-character&gt;+
<b>character</b>     ::= <b>std_character</b> &lt;#grammar-token-depfile-std_character&gt; | <b>dollar</b> &lt;#grammar-token-depfile-dollar&gt; | <b>hash</b> &lt;#grammar-token-depfile-hash&gt; | <b>whitespace</b> &lt;#grammar-token-depfile-whitespace&gt;
<b>std_character</b> ::= &lt;any character except '$', '#' or ' '&gt;
<b>dollar</b>        ::= '$$'
<b>hash</b>          ::= '\#'
<b>whitespace</b>    ::= '\ '
<b>eol</b>           ::= '\r'? '\n'
    </pre> <p><b>Note:</b></p> </dd>
</dl> <p>As part of <b>pathname</b>, any slash and backslash is interpreted as a directory separator.</p><p>Added in version 3.7: The <b>Ninja</b> &lt;#generator:Ninja&gt; generator supports <b>DEPFILE</b> since the keyword was first added.</p>

<p>Added in version 3.17: Added the <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator, which included support for the <b>DEPFILE</b> keyword.</p>

<p>Added in version 3.20: Added support for Makefile Generators &lt;#makefile-generators&gt;.</p>
<p><b>Note:</b></p> <p><b>DEPFILE</b> cannot be specified at the same time as the <b>IMPLICIT_DEPENDS</b> option for Makefile Generators &lt;#makefile-generators&gt;.</p>
<p>Added in version 3.21: Added support for Visual Studio Generators &lt;#visual-studio-generators&gt; with VS 2012 and above, and for the <b>Xcode</b> &lt;#generator:Xcode&gt; generator. Support for <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; was also added.</p>

<p>Added in version 3.29: The Ninja Generators &lt;#ninja-generators&gt; will now incorporate the dependencies into its &quot;deps log&quot; database if the file is not listed in <b>OUTPUTS</b> or <b>BYPRODUCTS</b>.</p>

<p>Using <b>DEPFILE</b> with generators other than those listed above is an error.</p>
<p>If the <b>DEPFILE</b> argument is relative, it should be relative to <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt;, and any relative paths inside the <b>DEPFILE</b> should also be relative to <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt;. See policy <b>CMP0116</b> &lt;#policy:CMP0116&gt;, which is always <b>NEW</b> for Makefile Generators &lt;#makefile-generators&gt;, Visual Studio Generators &lt;#visual-studio-generators&gt;, and the <b>Xcode</b> &lt;#generator:Xcode&gt; generator.</p>
<p>This keyword cannot be used with <b>APPEND</b> (see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;). Depfiles can only be set on the first call to <b>add_custom_command(OUTPUT...)</b> for the output files.</p>
<p><b>DEPENDS_EXPLICIT_ONLY</b></p> <p>Added in version 3.27.</p>
<p>Indicates that the command's <b>DEPENDS</b> argument represents all files required by the command and implicit dependencies are not required.</p>
<p>Without this option, if any target uses the output of the custom command, CMake will consider that target's dependencies as implicit dependencies for the custom command in case this custom command requires files implicitly created by those targets.</p>
<p>This option can be enabled on all custom commands by setting <b>CMAKE_ADD_CUSTOM_COMMAND_DEPENDS_EXPLICIT_ONLY</b> &lt;#variable:CMAKE_ADD_CUSTOM_COMMAND_DEPENDS_EXPLICIT_ONLY&gt; to <b>ON</b>.</p>
<p>This keyword cannot be used with <b>APPEND</b> (see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;). It can only be set on the first call to <b>add_custom_command(OUTPUT...)</b> for the output files.</p>
<p>Only the Ninja Generators &lt;#ninja-generators&gt; actually use this information to remove unnecessary implicit dependencies.</p>
<p>See also the <b>OPTIMIZE_DEPENDENCIES</b> &lt;#prop_tgt:OPTIMIZE_DEPENDENCIES&gt; target property, which may provide another way for reducing the impact of target dependencies in some scenarios.</p>
<h3>Examples: Generating Files</h3>
<p>Custom commands may be used to generate source files. For example, the code:</p> 
<pre>add_custom_command(
  OUTPUT out.c
  COMMAND someTool -i ${CMAKE_CURRENT_SOURCE_DIR}/in.txt
                   -o out.c
  DEPENDS ${CMAKE_CURRENT_SOURCE_DIR}/in.txt
  VERBATIM)
add_library(myLib out.c)
</pre>
<p>adds a custom command to run <b>someTool</b> to generate <b>out.c</b> and then compile the generated source as part of a library. The generation rule will re-run whenever <b>in.txt</b> changes.</p>
<p>Added in version 3.20: One may use generator expressions to specify per-configuration outputs. For example, the code:</p> 
<pre>add_custom_command(
  OUTPUT &quot;out-$&lt;CONFIG&gt;.c&quot;
  COMMAND someTool -i ${CMAKE_CURRENT_SOURCE_DIR}/in.txt
                   -o &quot;out-$&lt;CONFIG&gt;.c&quot;
                   -c &quot;$&lt;CONFIG&gt;&quot;
  DEPENDS ${CMAKE_CURRENT_SOURCE_DIR}/in.txt
  VERBATIM)
add_library(myLib &quot;out-$&lt;CONFIG&gt;.c&quot;)
</pre>
<p>adds a custom command to run <b>someTool</b> to generate <b>out-&lt;config&gt;.c</b>, where <b>&lt;config&gt;</b> is the build configuration, and then compile the generated source as part of a library.</p>

<p>Added in version 3.31: Use the <b>CODEGEN</b> option to add a custom command's outputs to the builtin <b>codegen</b> target. This is useful to make generated code available for <br/> static analysis without building the entire project. For example:</p> 
<pre>add_executable(someTool someTool.c)
add_custom_command(
  OUTPUT out.c
  COMMAND someTool -o out.c
  CODEGEN)
add_library(myLib out.c)
</pre>
<p>A user may build the <b>codegen</b> target to generate <b>out.c</b>. <b>someTool</b> is built as dependency, but <b>myLib</b> is not built at all.</p>
 <h3>Example: Generating Files for Multiple Targets</h3>
<p>If multiple independent targets need the same custom command output, it must be attached to a single custom target on which they all depend. Consider the following example:</p> 
<pre>add_custom_command(
  OUTPUT table.csv
  COMMAND makeTable -i ${CMAKE_CURRENT_SOURCE_DIR}/input.dat
                    -o table.csv
  DEPENDS ${CMAKE_CURRENT_SOURCE_DIR}/input.dat
  VERBATIM)
add_custom_target(generate_table_csv DEPENDS table.csv)
add_custom_command(
  OUTPUT foo.cxx
  COMMAND genFromTable -i table.csv -case foo -o foo.cxx
  DEPENDS table.csv           # file-level dependency
          generate_table_csv  # target-level dependency
  VERBATIM)
add_library(foo foo.cxx)
add_custom_command(
  OUTPUT bar.cxx
  COMMAND genFromTable -i table.csv -case bar -o bar.cxx
  DEPENDS table.csv           # file-level dependency
          generate_table_csv  # target-level dependency
  VERBATIM)
add_library(bar bar.cxx)
</pre>
<p>Output <b>foo.cxx</b> is needed only by target <b>foo</b> and output <b>bar.cxx</b> is needed only by target <b>bar</b>, but <i>both</i> targets need <b>table.csv</b>, transitively. Since <b>foo</b> and <b>bar</b> are independent targets that may build concurrently, we prevent them from racing to generate <b>table.csv</b> by placing its custom command in a separate target, <b>generate_table_csv</b>. The custom commands generating <b>foo.cxx</b> and <b>bar.cxx</b> each specify a target-level dependency on <b>generate_table_csv</b>, so the targets using them, <b>foo</b> and <b>bar</b>, will not build until after target <b>generate_table_csv</b> is built.</p> <h3>Build Events</h3> <dl> 
<dt><b>add_custom_command(TARGET &lt;target&gt; PRE_BUILD | PRE_LINK | POST_BUILD [...])</b></dt> 
<dd>Add a build event to a target such as a library or executable. This is useful for performing an operation before or after building the target. The command becomes part of the target and will only execute when the target itself is built. If the target is already built, the command will not execute.</dd>
</dl> 
<pre>add_custom_command(TARGET &lt;target&gt;
                   PRE_BUILD | PRE_LINK | POST_BUILD
                   COMMAND &lt;command1&gt; [ARGS] [&lt;args1&gt;...]
                   [COMMAND &lt;command2&gt; [ARGS] [&lt;args2&gt;...]] ...
                   [BYPRODUCTS &lt;files&gt;...]
                   [WORKING_DIRECTORY &lt;dir&gt;]
                   [COMMENT &lt;comment&gt;]
                   [VERBATIM]
                   [COMMAND_EXPAND_LISTS]
                   [USES_TERMINAL])
</pre>
<p>This defines a new command that will be associated with building the specified <b>&lt;target&gt;</b>. The <b>&lt;target&gt;</b> must be defined in the current directory; targets defined in other directories may not be specified.</p>
<p>When the command will happen is determined by which of the following is specified:</p> <dl> 
<dt><b><b>PRE_BUILD</b></b></dt> 
<dd>This option has unique behavior for the Visual Studio Generators &lt;#visual-studio-generators&gt;. When using one of the Visual Studio generators, the command will run before any other rules are executed within the target. With all other generators, this option behaves the same as <b>PRE_LINK</b> instead. Because of this, it is recommended to avoid using <b>PRE_BUILD</b> except when it is known that a Visual Studio generator is being used.</dd> 
<dt><b><b>PRE_LINK</b></b></dt> 
<dd>Run after sources have been compiled but before linking the binary or running the librarian or archiver tool of a static library. This is not defined for targets created by the <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; command.</dd> 
<dt><b><b>POST_BUILD</b></b></dt> 
<dd>Run after all other rules within the target have been executed.</dd>
</dl>
<p>Projects should always specify one of the above three keywords when using the <b>TARGET</b> form. See policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;.</p>
<p>All other keywords shown in the signature above have the same meaning as they do for the <b>add_custom_command(OUTPUT)</b> form of the command. At least one <b>COMMAND</b> must be given, see policy <b>CMP0175</b> &lt;#policy:CMP0175&gt;.</p><p><b>Note:</b></p> <p>Because generator expressions can be used in custom commands, it is possible to define <b>COMMAND</b> lines or whole custom commands which evaluate to empty strings for certain configurations. For Visual Studio Generators &lt;#visual-studio-generators&gt; these command lines or custom commands will be omitted for the specific configuration and no &quot;empty-string-command&quot; will be added.</p><p>This allows adding individual build events for every configuration.</p>
<p>Added in version 3.21: Support for target-dependent generator expressions.</p>

<p>Added in version 3.29: The <b>&lt;target&gt;</b> may be an ALIAS target &lt;#alias-targets&gt;.</p>
 <h3>Examples: Build Events</h3>
<p>A <b>POST_BUILD</b> event may be used to post-process a binary after linking. For example, the code:</p> 
<pre>add_executable(myExe myExe.c)
add_custom_command(
  TARGET myExe POST_BUILD
  COMMAND someHasher -i &quot;$&lt;TARGET_FILE:myExe&gt;&quot;
                     -o &quot;$&lt;TARGET_FILE:myExe&gt;.hash&quot;
  VERBATIM)
</pre>
<p>will run <b>someHasher</b> to produce a <b>.hash</b> file next to the executable after linking.</p>
<p>Added in version 3.20: One may use generator expressions to specify per-configuration byproducts. For example, the code:</p> 
<pre>add_library(myPlugin MODULE myPlugin.c)
add_custom_command(
  TARGET myPlugin POST_BUILD
  COMMAND someHasher -i &quot;$&lt;TARGET_FILE:myPlugin&gt;&quot;
                     --as-code &quot;myPlugin-hash-$&lt;CONFIG&gt;.c&quot;
  BYPRODUCTS &quot;myPlugin-hash-$&lt;CONFIG&gt;.c&quot;
  VERBATIM)
add_executable(myExe myExe.c &quot;myPlugin-hash-$&lt;CONFIG&gt;.c&quot;)
</pre>
<p>will run <b>someHasher</b> after linking <b>myPlugin</b>, e.g. to produce a <b>.c</b> file containing code to check the hash of <b>myPlugin</b> that the <b>myExe</b> executable can use to verify it before loading.</p>
 <h3>Ninja Multi-Config</h3>
<p>Added in version 3.20: <b>add_custom_command</b> supports the <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator's cross-config capabilities. See the generator documentation for more information.</p>
 <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>add_custom_target()</b> &lt;#command:add_custom_target&gt;</dd>
</dl><h3>add_custom_target</h3>
<p>Add a target with no output so it will always be built.</p> 
<pre>add_custom_target(Name [ALL] [command1 [&lt;args1&gt;...]]
                  [COMMAND command2 [&lt;args2&gt;...]] ...
                  [DEPENDS &lt;depend&gt;...]
                  [BYPRODUCTS &lt;file&gt;...]
                  [WORKING_DIRECTORY &lt;dir&gt;]
                  [COMMENT &lt;comment&gt;]
                  [JOB_POOL &lt;job_pool&gt;]
                  [JOB_SERVER_AWARE &lt;bool&gt;]
                  [VERBATIM] [USES_TERMINAL]
                  [COMMAND_EXPAND_LISTS]
                  [SOURCES &lt;source&gt;...])
</pre>
<p>Adds a target with the given name that executes the given commands. The target has no output file and is <i>always considered out of date</i> even if the commands try to create a file with the name of the target. Use the <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; command to generate a file with dependencies. By default nothing depends on the custom target. Use the <b>add_dependencies()</b> &lt;#command:add_dependencies&gt; command to add dependencies to or from other targets.</p>
<p>The options are:</p> <dl> 
<dt><b><b>ALL</b></b></dt> 
<dd>Indicate that this target should be added to the default build target so that it will be run every time (the command cannot be called <b>ALL</b>).</dd> 
<dt><b><b>BYPRODUCTS</b></b></dt> 
<dd>Added in version 3.2.  <p>Specify the files the command is expected to produce but whose modification time may or may not be updated on subsequent builds. If a byproduct name is a relative path it will be interpreted relative to the build tree directory corresponding to the current source directory. Each byproduct file will be marked with the <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; source file property automatically.</p> <p><i>See policy</i> <b>CMP0058</b> &lt;#policy:CMP0058&gt; <i>for the motivation behind this feature.</i></p> <p>Explicit specification of byproducts is supported by the <b>Ninja</b> &lt;#generator:Ninja&gt; generator to tell the <b>ninja</b> build tool how to regenerate byproducts when they are missing. It is also useful when other build rules (e.g. custom commands) depend on the byproducts. Ninja requires a build rule for any generated file on which another rule depends even if there are order-only dependencies to ensure the byproducts will be available before their dependents build.</p> <p>The Makefile Generators &lt;#makefile-generators&gt; will remove <b>BYPRODUCTS</b> and other <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; files during <b>make clean</b>.</p> <p>Added in version 3.20: Arguments to <b>BYPRODUCTS</b> may use a restricted set of <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;. Target-dependent expressions &lt;#target-dependent-expressions&gt; are not permitted.</p>  <p>Changed in version 3.28: In custom targets using File Sets &lt;#file-sets&gt;, byproducts are now considered private unless they are listed in a non-private file set. See policy <b>CMP0154</b> &lt;#policy:CMP0154&gt;.</p>  </dd> 
<dt><b><b>COMMAND</b></b></dt> 
<dd>Specify the command-line(s) to execute at build time. If more than one <b>COMMAND</b> is specified they will be executed in order, but <i>not</i> necessarily composed into a stateful shell or batch script. (To run a full script, use the <b>configure_file()</b> &lt;#command:configure_file&gt; command or the <b>file(GENERATE)</b> &lt;#generate&gt; command to create it, and then specify a <b>COMMAND</b> to launch it.) <p>If <b>COMMAND</b> specifies an executable target name (created by the <b>add_executable()</b> &lt;#command:add_executable&gt; command), it will automatically be replaced by the location of the executable created at build time if either of the following is true:</p> </dd>
</dl> <ul> <li>The target is not being cross-compiled (i.e. the <b>CMAKE_CROSSCOMPILING</b> &lt;#variable:CMAKE_CROSSCOMPILING&gt; variable is not set to true).</li> <li>Added in version 3.6: The target is being cross-compiled and an emulator is provided (i.e. its <b>CROSSCOMPILING_EMULATOR</b> &lt;#prop_tgt:CROSSCOMPILING_EMULATOR&gt; target property is set). In this case, the contents of <b>CROSSCOMPILING_EMULATOR</b> &lt;#prop_tgt:CROSSCOMPILING_EMULATOR&gt; will be prepended to the command before the location of the target executable.  </li>
</ul>
<p>If neither of the above conditions are met, it is assumed that the command name is a program to be found on the <b>PATH</b> at build time.</p>
<p>Arguments to <b>COMMAND</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;. Use the <b>TARGET_FILE</b> &lt;#genex:TARGET_FILE&gt; generator expression to refer to the location of a target later in the command line (i.e. as a command argument rather than as the command to execute).</p>
<p>Whenever one of the following target based generator expressions are used as a command to execute or is mentioned in a command argument, a target-level dependency will be added automatically so that the mentioned target will be built before this custom target (see policy <b>CMP0112</b> &lt;#policy:CMP0112&gt;).</p> <ul> <li><b>TARGET_FILE</b></li> <li><b>TARGET_LINKER_FILE</b></li> <li><b>TARGET_SONAME_FILE</b></li> <li><b>TARGET_PDB_FILE</b></li>
</ul>
<p>The command and arguments are optional and if not specified an empty target will be created.</p>
<dl> 
<dt><b><b>COMMENT</b></b></dt> 
<dd>Display the given message before the commands are executed at build time. <p>Added in version 3.26: Arguments to <b>COMMENT</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p>  </dd> 
<dt><b><b>DEPENDS</b></b></dt> 
<dd>Reference files and outputs of custom commands created with <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; command calls in the same directory (<b>CMakeLists.txt</b> file). They will be brought up to date when the target is built. <p>Changed in version 3.16: A target-level dependency is added if any dependency is a byproduct of a target or any of its build events in the same directory to ensure the byproducts will be available before this target is built.</p>  <p>Use the <b>add_dependencies()</b> &lt;#command:add_dependencies&gt; command to add dependencies on other targets.</p> </dd> 
<dt><b><b>COMMAND_EXPAND_LISTS</b></b></dt> 
<dd>Added in version 3.8.  <p>Lists in <b>COMMAND</b> arguments will be expanded, including those created with <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;, allowing <b>COMMAND</b> arguments such as <b>${CC} &quot;-I$&lt;JOIN:$&lt;TARGET_PROPERTY:foo,INCLUDE_DIRECTORIES&gt;,;-I&gt;&quot; foo.cc</b> to be properly expanded.</p> </dd> 
<dt><b><b>JOB_POOL</b></b></dt> 
<dd>Added in version 3.15.  <p>Specify a <b>pool</b> &lt;#prop_gbl:JOB_POOLS&gt; for the <b>Ninja</b> &lt;#generator:Ninja&gt; generator. Incompatible with <b>USES_TERMINAL</b>, which implies the <b>console</b> pool. Using a pool that is not defined by <b>JOB_POOLS</b> &lt;#prop_gbl:JOB_POOLS&gt; causes an error by ninja at build time.</p> </dd> 
<dt><b><b>JOB_SERVER_AWARE</b></b></dt> 
<dd>Added in version 3.28.  <p>Specify that the command is GNU Make job server aware.</p> <p>For the <b>Unix Makefiles</b> &lt;#generator:Unix Makefiles&gt;, <b>MSYS Makefiles</b> &lt;#generator:MSYS Makefiles&gt;, and <b>MinGW Makefiles</b> &lt;#generator:MinGW Makefiles&gt; generators this will add the <b>+</b> prefix to the recipe line. See the GNU Make Documentation &lt;https://www.gnu.org/software/make/manual/html_node/MAKE-Variable.html&gt; for more information.</p> <p>This option is silently ignored by other generators.</p> </dd>
</dl><dl> 
<dt><b><b>SOURCES</b></b></dt> 
<dd>Specify additional source files to be included in the custom target. Specified source files will be added to IDE project files for convenience in editing even if they have no build rules.</dd> 
<dt><b><b>VERBATIM</b></b></dt> 
<dd>All arguments to the commands will be escaped properly for the build tool so that the invoked command receives each argument unchanged. Note that one level of escapes is still used by the CMake language processor before <b>add_custom_target</b> even sees the arguments. Use of <b>VERBATIM</b> is recommended as it enables correct behavior. When <b>VERBATIM</b> is not given the behavior is platform specific because there is no protection of tool-specific special characters.</dd> 
<dt><b><b>USES_TERMINAL</b></b></dt> 
<dd>Added in version 3.2.  <p>The command will be given direct access to the terminal if possible. With the <b>Ninja</b> &lt;#generator:Ninja&gt; generator, this places the command in the <b>console</b> <b>pool</b> &lt;#prop_gbl:JOB_POOLS&gt;.</p> </dd> 
<dt><b><b>WORKING_DIRECTORY</b></b></dt> 
<dd>Execute the command with the given current working directory. If it is a relative path it will be interpreted relative to the build tree directory corresponding to the current source directory. If not specified, set to <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt;. <p>Added in version 3.13: Arguments to <b>WORKING_DIRECTORY</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p>  </dd>
</dl><h3>Ninja Multi-Config</h3>
<p>Added in version 3.20: <b>add_custom_target</b> supports the <b>Ninja Multi-Config</b> &lt;#generator:Ninja Multi-Config&gt; generator's cross-config capabilities. See the generator documentation for more information.</p>
 <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>add_custom_command()</b> &lt;#command:add_custom_command&gt;</dd>
</dl><h3>add_definitions</h3>
<p>Add <b>-D</b> define flags to the compilation of source files.</p> 
<pre>add_definitions(-DFOO -DBAR ...)
</pre>
<p>Adds definitions to the compiler command line for targets in the current directory, whether added before or after this command is invoked, and for the ones in sub-directories added after. This command can be used to add any flags, but it is intended to add preprocessor definitions.</p>
<p><b>Note:</b></p> <p>This command has been superseded by alternatives:</p>
<ul> <li>Use <b>add_compile_definitions()</b> &lt;#command:add_compile_definitions&gt; to add preprocessor definitions.</li> <li>Use <b>include_directories()</b> &lt;#command:include_directories&gt; to add include directories.</li> <li>Use <b>add_compile_options()</b> &lt;#command:add_compile_options&gt; to add other options.</li>
</ul>
<p>Flags beginning in <b>-D</b> or <b>/D</b> that look like preprocessor definitions are automatically added to the <b>COMPILE_DEFINITIONS</b> &lt;#prop_dir:COMPILE_DEFINITIONS&gt; directory property for the current directory. Definitions with non-trivial values may be left in the set of flags instead of being converted for reasons of backwards compatibility. See documentation of the <b>directory</b> &lt;#prop_dir:COMPILE_DEFINITIONS&gt;, <b>target</b> &lt;#prop_tgt:COMPILE_DEFINITIONS&gt;, <b>source file</b> &lt;#prop_sf:COMPILE_DEFINITIONS&gt; <b>COMPILE_DEFINITIONS</b> properties for details on adding preprocessor definitions to specific scopes and configurations.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</dd>
</dl><h3>add_dependencies</h3>
<p>Add a dependency between top-level targets.</p> 
<pre>add_dependencies(&lt;target&gt; &lt;target-dependency&gt;...)
</pre>
<p>Makes a top-level <b>&lt;target&gt;</b> depend on other top-level targets to ensure that they build before <b>&lt;target&gt;</b> does. A top-level target is one created by one of the <b>add_executable()</b> &lt;#command:add_executable&gt;, <b>add_library()</b> &lt;#command:add_library&gt;, or <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; commands (but not targets generated by CMake like <b>install</b>).</p>
<p>Dependencies added to an imported target &lt;#imported-targets&gt; or an interface library &lt;#interface-libraries&gt; are followed transitively in its place since the target itself does not build.</p>
<p>Added in version 3.3: Allow adding dependencies to interface libraries.</p>

<p>Added in version 3.8: Dependencies will populate the <b>MANUALLY_ADDED_DEPENDENCIES</b> &lt;#prop_tgt:MANUALLY_ADDED_DEPENDENCIES&gt; property of <b>&lt;target&gt;</b>.</p>

<p>Changed in version 3.9: The Ninja Generators &lt;#ninja-generators&gt; use weaker ordering than other generators in order to improve available concurrency. They only guarantee that the dependencies' custom commands are finished before sources in <b>&lt;target&gt;</b> start compiling; this ensures generated sources are available.</p>

<p>Changed in version 4.1: The command may be called with no dependencies. Previously, at least one dependency was required.</p>
 <h3>See Also</h3> <ul> <li>The <b>DEPENDS</b> option of <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; and <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; commands for adding file-level dependencies in custom rules.</li> <li>The <b>OBJECT_DEPENDS</b> &lt;#prop_sf:OBJECT_DEPENDS&gt; source file property to add file-level dependencies to object files.</li>
</ul><h3>add_executable</h3>
<p>Add an executable to the project using the specified source files.</p> <h3>Normal Executables</h3> <dl> 
<dt><b>add_executable(&lt;name&gt; &lt;options&gt;... &lt;sources&gt;...)</b></dt> 
<dd>Add an executable &lt;#executables&gt; target called <b>&lt;name&gt;</b> to be built from the source files listed in the command invocation. <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>WIN32</b></b></dt> 
<dd>Set the <b>WIN32_EXECUTABLE</b> &lt;#prop_tgt:WIN32_EXECUTABLE&gt; target property automatically. See documentation of that target property for details.</dd> 
<dt><b><b>MACOSX_BUNDLE</b></b></dt> 
<dd>Set the <b>MACOSX_BUNDLE</b> &lt;#prop_tgt:MACOSX_BUNDLE&gt; target property automatically. See documentation of that target property for details.</dd> 
<dt><b><b>EXCLUDE_FROM_ALL</b></b></dt> 
<dd>Set the <b>EXCLUDE_FROM_ALL</b> &lt;#prop_tgt:EXCLUDE_FROM_ALL&gt; target property automatically. See documentation of that target property for details.</dd>
</dl>
<p>The <b>&lt;name&gt;</b> corresponds to the logical target name and must be globally unique within a project. The actual file name of the executable built is constructed based on conventions of the native platform (such as <b>&lt;name&gt;.exe</b> or just <b>&lt;name&gt;</b>).</p>
<p>Added in version 3.1: Source arguments to <b>add_executable</b> may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions.</p>

<p>Added in version 3.11: The source files can be omitted if they are added later using <b>target_sources()</b> &lt;#command:target_sources&gt;.</p>

<p>By default the executable file will be created in the build tree directory corresponding to the source tree directory in which the command was invoked. See documentation of the <b>RUNTIME_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:RUNTIME_OUTPUT_DIRECTORY&gt; target property to change this location. See documentation of the <b>OUTPUT_NAME</b> &lt;#prop_tgt:OUTPUT_NAME&gt; target property to change the <b>&lt;name&gt;</b> part of the final file name.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p>
<p>See also <b>HEADER_FILE_ONLY</b> &lt;#prop_sf:HEADER_FILE_ONLY&gt; on what to do if some sources are pre-processed, and you want to have the original sources reachable from within IDE.</p> <h3>Imported Executables</h3> <dl> 
<dt><b>add_executable(&lt;name&gt; IMPORTED [GLOBAL])</b></dt> 
<dd>Add an IMPORTED executable target &lt;#imported-targets&gt; to reference an executable file located outside the project. The target name may be referenced like any target built within the project, except that by default it is visible only in the directory in which it is created, and below. <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>GLOBAL</b></b></dt> 
<dd>Make the target name globally visible.</dd>
</dl>
<p>No rules are generated to build imported targets, and the <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target property is <b>True</b>. Imported executables are useful for convenient reference from commands like <b>add_custom_command()</b> &lt;#command:add_custom_command&gt;.</p>
<p>Details about the imported executable are specified by setting properties whose names begin in <b>IMPORTED_</b>. The most important such property is <b>IMPORTED_LOCATION</b> &lt;#prop_tgt:IMPORTED_LOCATION&gt; (and its per-configuration version <b>IMPORTED_LOCATION_&lt;CONFIG&gt;</b> &lt;#prop_tgt:IMPORTED_LOCATION_&lt;CONFIG&gt;&gt;) which specifies the location of the main executable file on disk. See documentation of the <b>IMPORTED_*</b> properties for more information.</p> <h3>Alias Executables</h3> <dl> 
<dt><b>add_executable(&lt;name&gt; ALIAS &lt;target&gt;)</b></dt> 
<dd>Creates an Alias Target &lt;#alias-targets&gt;, such that <b>&lt;name&gt;</b> can be used to refer to <b>&lt;target&gt;</b> in subsequent commands. The <b>&lt;name&gt;</b> does not appear in the generated buildsystem as a make target. The <b>&lt;target&gt;</b> may not be an <b>ALIAS</b>.</dd>
</dl><p>Added in version 3.11: An <b>ALIAS</b> can target a <b>GLOBAL</b> Imported Target &lt;#imported-targets&gt;</p>

<p>Added in version 3.18: An <b>ALIAS</b> can target a non-<b>GLOBAL</b> Imported Target. Such alias is scoped to the directory in which it is created and subdirectories. The <b>ALIAS_GLOBAL</b> &lt;#prop_tgt:ALIAS_GLOBAL&gt; target property can be used to check if the alias is global or not.</p>

<p><b>ALIAS</b> targets can be used as targets to read properties from, executables for custom commands and custom targets. They can also be tested for existence with the regular <b>if(TARGET)</b> &lt;#target&gt; subcommand. The <b>&lt;name&gt;</b> may not be used to modify properties of <b>&lt;target&gt;</b>, that is, it may not be used as the operand of <b>set_property()</b> &lt;#command:set_property&gt;, <b>set_target_properties()</b> &lt;#command:set_target_properties&gt;, <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; etc. An <b>ALIAS</b> target may not be installed or exported.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>add_library()</b> &lt;#command:add_library&gt;</dd>
</dl><h3>add_library</h3>
<p>Add a library to the project using the specified source files.</p> <h3>Normal Libraries</h3> <dl> 
<dt><b>add_library(&lt;name&gt; [&lt;type&gt;] [EXCLUDE_FROM_ALL] &lt;sources&gt;...)</b></dt> 
<dd>Add a library target called <b>&lt;name&gt;</b> to be built from the source files listed in the command invocation. <p>The optional <b>&lt;type&gt;</b> specifies the type of library to be created:</p> </dd>
</dl> <dl> 
<dt><b><b>STATIC</b></b></dt> 
<dd>A Static Library &lt;#static-libraries&gt;: an archive of object files for use when linking other targets.</dd> 
<dt><b><b>SHARED</b></b></dt> 
<dd>A Shared Library &lt;#shared-libraries&gt;: a dynamic library that may be linked by other targets and loaded at runtime.</dd> 
<dt><b><b>MODULE</b></b></dt> 
<dd>A Module Library &lt;#module-libraries&gt;: a plugin that may not be linked by other targets, but may be dynamically loaded at runtime using dlopen-like functionality.</dd>
</dl>
<p>If no <b>&lt;type&gt;</b> is given the default is <b>STATIC</b> or <b>SHARED</b> based on the value of the <b>BUILD_SHARED_LIBS</b> &lt;#variable:BUILD_SHARED_LIBS&gt; variable.</p>
<p>The options are:</p> <dl> 
<dt><b><b>EXCLUDE_FROM_ALL</b></b></dt> 
<dd>Set the <b>EXCLUDE_FROM_ALL</b> &lt;#prop_tgt:EXCLUDE_FROM_ALL&gt; target property automatically. See documentation of that target property for details.</dd>
</dl>
<p>The <b>&lt;name&gt;</b> corresponds to the logical target name and must be globally unique within a project. The actual file name of the library built is constructed based on conventions of the native platform (such as <b>lib&lt;name&gt;.a</b> or <b>&lt;name&gt;.lib</b>).</p>
<p>Added in version 3.1: Source arguments to <b>add_library</b> may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions.</p>

<p>Added in version 3.11: The source files can be omitted if they are added later using <b>target_sources()</b> &lt;#command:target_sources&gt;.</p>

<p>For <b>SHARED</b> and <b>MODULE</b> libraries the <b>POSITION_INDEPENDENT_CODE</b> &lt;#prop_tgt:POSITION_INDEPENDENT_CODE&gt; target property is set to <b>ON</b> automatically. A <b>SHARED</b> library may be marked with the <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; target property to create an macOS Framework.</p>
<p>Added in version 3.8: A <b>STATIC</b> library may be marked with the <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; target property to create a static Framework.</p>

<p>If a library does not export any symbols, it must not be declared as a <b>SHARED</b> library. For example, a Windows resource DLL or a managed C++/CLI DLL that exports no unmanaged symbols would need to be a <b>MODULE</b> library. This is because CMake expects a <b>SHARED</b> library to always have an associated import library on Windows.</p>
<p>By default the library file will be created in the build tree directory corresponding to the source tree directory in which the command was invoked. See documentation of the <b>ARCHIVE_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:ARCHIVE_OUTPUT_DIRECTORY&gt;, <b>LIBRARY_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:LIBRARY_OUTPUT_DIRECTORY&gt;, and <b>RUNTIME_OUTPUT_DIRECTORY</b> &lt;#prop_tgt:RUNTIME_OUTPUT_DIRECTORY&gt; target properties to change this location. See documentation of the <b>OUTPUT_NAME</b> &lt;#prop_tgt:OUTPUT_NAME&gt; target property to change the <b>&lt;name&gt;</b> part of the final file name.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p>
<p>See also <b>HEADER_FILE_ONLY</b> &lt;#prop_sf:HEADER_FILE_ONLY&gt; on what to do if some sources are pre-processed, and you want to have the original sources reachable from within IDE.</p>
<p>Changed in version 3.30: On platforms that do not support shared libraries, <b>add_library</b> now fails on calls creating <b>SHARED</b> libraries instead of automatically converting them to <b>STATIC</b> libraries as before. See policy <b>CMP0164</b> &lt;#policy:CMP0164&gt;.</p>
 <h3>Object Libraries</h3> <dl> 
<dt><b>add_library(&lt;name&gt; OBJECT &lt;sources&gt;...)</b></dt> 
<dd>Add an Object Library &lt;#object-libraries&gt; to compile source files without archiving or linking their object files into a library.</dd>
</dl><p>Other targets created by <b>add_library</b> or <b>add_executable()</b> &lt;#command:add_executable&gt; may reference the objects using an expression of the form <b>$&lt;TARGET_OBJECTS:objlib&gt;</b> &lt;#genex:TARGET_OBJECTS&gt; as a source, where <b>objlib</b> is the object library name. For example:</p> 
<pre>add_library(... $&lt;TARGET_OBJECTS:objlib&gt; ...)
add_executable(... $&lt;TARGET_OBJECTS:objlib&gt; ...)
</pre>
<p>will include objlib's object files in a library and an executable along with those compiled from their own sources. Object libraries may contain only sources that compile, header files, and other files that would not affect linking of a normal library (e.g. <b>.txt</b>). They may contain custom commands generating such sources, but not <b>PRE_BUILD</b>, <b>PRE_LINK</b>, or <b>POST_BUILD</b> commands. Some native build systems (such as <b>Xcode</b> &lt;#generator:Xcode&gt;) may not like targets that have only object files, so consider adding at least one real source file to any target that references <b>$&lt;TARGET_OBJECTS:objlib&gt;</b> &lt;#genex:TARGET_OBJECTS&gt;.</p>
<p>Added in version 3.12: Object libraries can be linked to with <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;.</p>
 <h3>Interface Libraries</h3> <dl> 
<dt><b>add_library(&lt;name&gt; INTERFACE)</b></dt> 
<dd>Add an Interface Library &lt;#interface-libraries&gt; target that may specify usage requirements for dependents but does not compile sources and does not produce a library artifact on disk. <p>An interface library with no source files is not included as a target in the generated buildsystem. However, it may have properties set on it and it may be installed and exported. Typically, <b>INTERFACE_*</b> properties are populated on an interface target using the commands:</p> </dd>
</dl> <ul> <li><b>set_property()</b> &lt;#command:set_property&gt;,</li> <li><b>target_link_libraries(INTERFACE)</b> &lt;#command:target_link_libraries&gt;,</li> <li><b>target_link_options(INTERFACE)</b> &lt;#command:target_link_options&gt;,</li> <li><b>target_include_directories(INTERFACE)</b> &lt;#command:target_include_directories&gt;,</li> <li><b>target_compile_options(INTERFACE)</b> &lt;#command:target_compile_options&gt;,</li> <li><b>target_compile_definitions(INTERFACE)</b> &lt;#command:target_compile_definitions&gt;, and</li> <li><b>target_sources(INTERFACE)</b> &lt;#command:target_sources&gt;,</li>
</ul>
<p>and then it is used as an argument to <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; like any other target.</p>
<p>Added in version 3.15: An interface library can have <b>PUBLIC_HEADER</b> &lt;#prop_tgt:PUBLIC_HEADER&gt; and <b>PRIVATE_HEADER</b> &lt;#prop_tgt:PRIVATE_HEADER&gt; properties. The headers specified by those properties can be installed using the <b>install(TARGETS)</b> &lt;#targets&gt; command.</p>
<dl> 
<dt><b>add_library(&lt;name&gt; INTERFACE [EXCLUDE_FROM_ALL] &lt;sources&gt;...)</b></dt> 
<dd>Added in version 3.19.  <p>Add an Interface Library &lt;#interface-libraries&gt; target with source files (in addition to usage requirements and properties as documented by the <b>above signature</b>). Source files may be listed directly in the <b>add_library</b> call or added later by calls to <b>target_sources()</b> &lt;#command:target_sources&gt; with the <b>PRIVATE</b> or <b>PUBLIC</b> keywords.</p> <p>If an interface library has source files (i.e. the <b>SOURCES</b> &lt;#prop_tgt:SOURCES&gt; target property is set), or header sets (i.e. the <b>HEADER_SETS</b> &lt;#prop_tgt:HEADER_SETS&gt; target property is set), it will appear in the generated buildsystem as a build target much like a target defined by the <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; command. It does not compile any sources, but does contain build rules for custom commands created by the <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; command.</p> <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>EXCLUDE_FROM_ALL</b></b></dt> 
<dd>Set the <b>EXCLUDE_FROM_ALL</b> &lt;#prop_tgt:EXCLUDE_FROM_ALL&gt; target property automatically. See documentation of that target property for details.</dd>
</dl>
<p><b>Note:</b></p> <p>In most command signatures where the <b>INTERFACE</b> keyword appears, the items listed after it only become part of that target's usage requirements and are not part of the target's own settings. However, in this signature of <b>add_library</b>, the <b>INTERFACE</b> keyword refers to the library type only. Sources listed after it in the <b>add_library</b> call are <b>PRIVATE</b> to the interface library and do not appear in its <b>INTERFACE_SOURCES</b> &lt;#prop_tgt:INTERFACE_SOURCES&gt; target property.</p><dl> 
<dt><b>add_library(&lt;name&gt; INTERFACE SYMBOLIC)</b></dt> 
<dd>Added in version 4.2.  <p>Add a symbolic Interface Library &lt;#interface-libraries&gt; target. Symbolic interface libraries are useful for representing optional components or features in a package. They have no usage requirements, do not compile sources, and do not produce a library artifact on disk, but they may be exported and installed. They can also be tested for existence with the regular <b>if(TARGET)</b> &lt;#target&gt; subcommand.</p> <p>A symbolic interface library may be used as a linkable target to enforce the presence of optional components in a dependency. For example, if a library <b>libgui</b> may or may not provide a feature <b>widget</b>, a consumer package can link against <b>widget</b> to express that it requires this component to be available. This allows <b>find_package()</b> &lt;#command:find_package&gt; calls that declare required components to be validated by linking against the corresponding symbolic targets.</p> <p>A symbolic interface library has the <b>SYMBOLIC</b> &lt;#prop_tgt:SYMBOLIC&gt; target property set to true.</p> </dd>
</dl><h3>Imported Libraries</h3> <dl> 
<dt><b>add_library(&lt;name&gt; &lt;type&gt; IMPORTED [GLOBAL])</b></dt> 
<dd>Add an IMPORTED library target &lt;#imported-targets&gt; called <b>&lt;name&gt;</b>. The target name may be referenced like any target built within the project, except that by default it is visible only in the directory in which it is created, and below. <p>The <b>&lt;type&gt;</b> must be one of:</p> </dd>
</dl> <dl> 
<dt><b><b>STATIC</b>, <b>SHARED</b>, <b>MODULE</b>, <b>UNKNOWN</b></b></dt> 
<dd>References a library file located outside the project. The <b>IMPORTED_LOCATION</b> &lt;#prop_tgt:IMPORTED_LOCATION&gt; target property (or its per-configuration variant <b>IMPORTED_LOCATION_&lt;CONFIG&gt;</b> &lt;#prop_tgt:IMPORTED_LOCATION_&lt;CONFIG&gt;&gt;) specifies the location of the main library file on disk:</dd>
</dl> <ul> <li>For a <b>SHARED</b> library on most non-Windows platforms, the main library file is the <b>.so</b> or <b>.dylib</b> file used by both linkers and dynamic loaders. If the referenced library file has a <b>SONAME</b> (or on macOS, has a <b>LC_ID_DYLIB</b> starting in <b>@rpath/</b>), the value of that field should be set in the <b>IMPORTED_SONAME</b> &lt;#prop_tgt:IMPORTED_SONAME&gt; target property. If the referenced library file does not have a <b>SONAME</b>, but the platform supports it, then the <b>IMPORTED_NO_SONAME</b> &lt;#prop_tgt:IMPORTED_NO_SONAME&gt; target property should be set.</li> <li>For a <b>SHARED</b> library on Windows, the <b>IMPORTED_IMPLIB</b> &lt;#prop_tgt:IMPORTED_IMPLIB&gt; target property (or its per-configuration variant <b>IMPORTED_IMPLIB_&lt;CONFIG&gt;</b> &lt;#prop_tgt:IMPORTED_IMPLIB_&lt;CONFIG&gt;&gt;) specifies the location of the DLL import library file (<b>.lib</b> or <b>.dll.a</b>) on disk, and the <b>IMPORTED_LOCATION</b> is the location of the <b>.dll</b> runtime library (and is optional, but needed by the <b>TARGET_RUNTIME_DLLS</b> &lt;#genex:TARGET_RUNTIME_DLLS&gt; generator expression).</li>
</ul>
<p>Additional usage requirements may be specified in <b>INTERFACE_*</b> properties.</p>
<p>An <b>UNKNOWN</b> library type is typically only used in the implementation of Find Modules &lt;#find-modules&gt;. It allows the path to an imported library (often found using the <b>find_library()</b> &lt;#command:find_library&gt; command) to be used without having to know what type of library it is. This is especially useful on Windows where a static library and a DLL's import library both have the same file extension.</p>
<dl> 
<dt><b><b>OBJECT</b></b></dt> 
<dd>References a set of object files located outside the project. The <b>IMPORTED_OBJECTS</b> &lt;#prop_tgt:IMPORTED_OBJECTS&gt; target property (or its per-configuration variant <b>IMPORTED_OBJECTS_&lt;CONFIG&gt;</b> &lt;#prop_tgt:IMPORTED_OBJECTS_&lt;CONFIG&gt;&gt;) specifies the locations of object files on disk. Additional usage requirements may be specified in <b>INTERFACE_*</b> properties.</dd> 
<dt><b><b>INTERFACE</b></b></dt> 
<dd>Does not reference any library or object files on disk, but may specify usage requirements in <b>INTERFACE_*</b> properties.</dd>
</dl>
<p>The options are:</p> <dl> 
<dt><b><b>GLOBAL</b></b></dt> 
<dd>Make the target name globally visible.</dd>
</dl>
<p>No rules are generated to build imported targets, and the <b>IMPORTED</b> &lt;#prop_tgt:IMPORTED&gt; target property is <b>True</b>. Imported libraries are useful for convenient reference from commands like <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;.</p>
<p>Details about the imported library are specified by setting properties whose names begin in <b>IMPORTED_</b> and <b>INTERFACE_</b>. See documentation of such properties for more information.</p> <h3>Alias Libraries</h3> <dl> 
<dt><b>add_library(&lt;name&gt; ALIAS &lt;target&gt;)</b></dt> 
<dd>Creates an Alias Target &lt;#alias-targets&gt;, such that <b>&lt;name&gt;</b> can be used to refer to <b>&lt;target&gt;</b> in subsequent commands. The <b>&lt;name&gt;</b> does not appear in the generated buildsystem as a make target. The <b>&lt;target&gt;</b> may not be an <b>ALIAS</b>.</dd>
</dl><p>Added in version 3.11: An <b>ALIAS</b> can target a <b>GLOBAL</b> Imported Target &lt;#imported-targets&gt;</p>

<p>Added in version 3.18: An <b>ALIAS</b> can target a non-<b>GLOBAL</b> Imported Target. Such alias is scoped to the directory in which it is created and below. The <b>ALIAS_GLOBAL</b> &lt;#prop_tgt:ALIAS_GLOBAL&gt; target property can be used to check if the alias is global or not.</p>

<p><b>ALIAS</b> targets can be used as linkable targets and as targets to read properties from. They can also be tested for existence with the regular <b>if(TARGET)</b> &lt;#target&gt; subcommand. The <b>&lt;name&gt;</b> may not be used to modify properties of <b>&lt;target&gt;</b>, that is, it may not be used as the operand of <b>set_property()</b> &lt;#command:set_property&gt;, <b>set_target_properties()</b> &lt;#command:set_target_properties&gt;, <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; etc. An <b>ALIAS</b> target may not be installed or exported.</p> <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>add_executable()</b> &lt;#command:add_executable&gt;</dd>
</dl><h3>add_link_options</h3>
<p>Added in version 3.13.</p>

<p>Add options to the link step for executable, shared library or module library targets in the current directory and below that are added after this command is invoked.</p> 
<pre>add_link_options(&lt;option&gt; ...)
</pre>
<p>This command can be used to add any link options, but alternative commands exist to add libraries (<b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; or <b>link_libraries()</b> &lt;#command:link_libraries&gt;). See documentation of the <b>directory</b> &lt;#prop_dir:LINK_OPTIONS&gt; and <b>target</b> &lt;#prop_tgt:LINK_OPTIONS&gt; <b>LINK_OPTIONS</b> properties.</p>
<p><b>Note:</b></p> <p>This command cannot be used to add options for static library targets, since they do not use a linker. To add archiver or MSVC librarian flags, see the <b>STATIC_LIBRARY_OPTIONS</b> &lt;#prop_tgt:STATIC_LIBRARY_OPTIONS&gt; target property.</p><p>Arguments to <b>add_link_options</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p> <h3>Host And Device Specific Link Options</h3>
<p>Added in version 3.18: When a device link step is involved, which is controlled by <b>CUDA_SEPARABLE_COMPILATION</b> &lt;#prop_tgt:CUDA_SEPARABLE_COMPILATION&gt; and <b>CUDA_RESOLVE_DEVICE_SYMBOLS</b> &lt;#prop_tgt:CUDA_RESOLVE_DEVICE_SYMBOLS&gt; properties and policy <b>CMP0105</b> &lt;#policy:CMP0105&gt;, the raw options will be delivered to the host and device link steps (wrapped in <b>-Xcompiler</b> or equivalent for device link). Options wrapped with <b>$&lt;DEVICE_LINK:...&gt;</b> &lt;#genex:DEVICE_LINK&gt; generator expression will be used only for the device link step. Options wrapped with <b>$&lt;HOST_LINK:...&gt;</b> &lt;#genex:HOST_LINK&gt; generator expression will be used only for the host link step.</p>
 <h3>Option De-duplication</h3>
<p>The final set of options used for a target is constructed by accumulating options from the current target and the usage requirements of its dependencies. The set of options is de-duplicated to avoid repetition.</p>
<p>Added in version 3.12: While beneficial for individual options, the de-duplication step can break up option groups. For example, <b>-option A -option B</b> becomes <b>-option A B</b>. One may specify a group of options using shell-like quoting along with a <b>SHELL:</b> prefix. The <b>SHELL:</b> prefix is dropped, and the rest of the option string is parsed using the <b>separate_arguments()</b> &lt;#command:separate_arguments&gt; <b>UNIX_COMMAND</b> mode. For example, <b>&quot;SHELL:-option A&quot; &quot;SHELL:-option B&quot;</b> becomes <b>-option A -option B</b>.</p>
 <h3>Handling Compiler Driver Differences</h3>
<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix can be specified as part of a <b>SHELL:</b> prefix expression.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><h3>See Also</h3> <ul> <li><b>link_libraries()</b> &lt;#command:link_libraries&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li> <li><b>target_link_options()</b> &lt;#command:target_link_options&gt;</li> <li><b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; and <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; add language-wide flags passed to all invocations of the compiler. This includes invocations that drive compiling and those that drive linking.</li> <li>Added in version 4.3: <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS&gt; and <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;&gt; add language-wide flags passed to all invocations of the compiler which drive linking.  </li>
</ul><h3>add_subdirectory</h3>
<p>Add a subdirectory to the build.</p> 
<pre>add_subdirectory(source_dir [binary_dir] [EXCLUDE_FROM_ALL] [SYSTEM])
</pre>
<p>Adds a subdirectory to the build. The <b>source_dir</b> specifies the directory in which the source <b>CMakeLists.txt</b> and code files are located. If it is a relative path, it will be evaluated with respect to the current directory (the typical usage), but it may also be an absolute path. The <b>binary_dir</b> specifies the directory in which to place the output files. If it is a relative path, it will be evaluated with respect to the current output directory, but it may also be an absolute path. If <b>binary_dir</b> is not specified, the value of <b>source_dir</b>, before expanding any relative path, will be used (the typical usage). The <b>CMakeLists.txt</b> file in the specified source directory will be processed immediately by CMake before processing in the current input file continues beyond this command.</p>
<p>If the <b>EXCLUDE_FROM_ALL</b> argument is provided then the <b>EXCLUDE_FROM_ALL</b> &lt;#prop_dir:EXCLUDE_FROM_ALL&gt; property will be set on the added directory. This will exclude the directory from a default build. See the directory property <b>EXCLUDE_FROM_ALL</b> &lt;#prop_dir:EXCLUDE_FROM_ALL&gt; for full details.</p>
<p>Added in version 3.25: If the <b>SYSTEM</b> argument is provided, the <b>SYSTEM</b> &lt;#prop_dir:SYSTEM&gt; directory property of the subdirectory will be set to true. This property is used to initialize the <b>SYSTEM</b> &lt;#prop_tgt:SYSTEM&gt; property of each non-imported target created in that subdirectory.</p>
 <h3>add_test</h3>
<p>Add a test to the project to be run by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;.</p> 
<pre>add_test(NAME &lt;name&gt; COMMAND &lt;command&gt; [&lt;arg&gt;...]
         [CONFIGURATIONS &lt;config&gt;...]
         [WORKING_DIRECTORY &lt;dir&gt;]
         [COMMAND_EXPAND_LISTS])
</pre>
<p>Adds a test called <b>&lt;name&gt;</b>. The test name may contain arbitrary characters, expressed as a Quoted Argument &lt;#quoted-argument&gt; or Bracket Argument &lt;#bracket-argument&gt; if necessary. See policy <b>CMP0110</b> &lt;#policy:CMP0110&gt;.</p>
<p>CMake only generates tests if the <b>enable_testing()</b> &lt;#command:enable_testing&gt; command has been invoked. The <b>CTest</b> &lt;#module:CTest&gt; module invokes <b>enable_testing</b> automatically unless <b>BUILD_TESTING</b> &lt;#variable:BUILD_TESTING&gt; is set to <b>OFF</b>.</p>
<p>Tests added with the <b>add_test(NAME)</b> signature support using <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; in test properties set by <b>set_property(TEST)</b> &lt;#command:set_property&gt; or <b>set_tests_properties()</b> &lt;#command:set_tests_properties&gt;. Test properties may only be set in the directory the test is created in.</p>
<p><b>add_test</b> options are:</p> <dl> 
<dt><b><b>COMMAND</b></b></dt> 
<dd>Specify the test command-line. <p>If <b>&lt;command&gt;</b> specifies an executable target created by <b>add_executable()</b> &lt;#command:add_executable&gt;:</p> </dd>
</dl> <ul> <li>It will automatically be replaced by the location of the executable created at build time.</li> <li>Added in version 3.3: The target's <b>CROSSCOMPILING_EMULATOR</b> &lt;#prop_tgt:CROSSCOMPILING_EMULATOR&gt;, if set, will be used to run the command on the host:</li>
</ul> 
<pre>&lt;emulator&gt; &lt;command&gt;
</pre>
<p>Changed in version 3.29: The emulator is used only when <b>cross-compiling</b> &lt;#variable:CMAKE_CROSSCOMPILING&gt;. See policy <b>CMP0158</b> &lt;#policy:CMP0158&gt;.</p>

<dl> 
<dt>•</dt> 
<dd>Added in version 3.29: The target's <b>TEST_LAUNCHER</b> &lt;#prop_tgt:TEST_LAUNCHER&gt;, if set, will be used to launch the command:</dd>
</dl> 
<pre>&lt;launcher&gt; &lt;command&gt;
</pre>
<p>If the <b>CROSSCOMPILING_EMULATOR</b> &lt;#prop_tgt:CROSSCOMPILING_EMULATOR&gt; is also set, both are used:</p> 
<pre>&lt;launcher&gt; &lt;emulator&gt; &lt;command&gt;
</pre>

<p>The command may be specified using <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p>
<dl> 
<dt><b><b>CONFIGURATIONS</b></b></dt> 
<dd>Restrict execution of the test only to the named configurations.</dd> 
<dt><b><b>WORKING_DIRECTORY</b></b></dt> 
<dd>Set the test property <b>WORKING_DIRECTORY</b> &lt;#prop_test:WORKING_DIRECTORY&gt; in which to execute the test. If not specified, the test will be run in <b>CMAKE_CURRENT_BINARY_DIR</b> &lt;#variable:CMAKE_CURRENT_BINARY_DIR&gt;. The working directory may be specified using <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</dd> 
<dt><b><b>COMMAND_EXPAND_LISTS</b></b></dt> 
<dd>Added in version 3.16.  <p>Lists in <b>COMMAND</b> arguments will be expanded, including those created with <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p> </dd>
</dl><p>If the test command exits with code <b>0</b> the test passes. Non-zero exit code is a &quot;failed&quot; test. The test property <b>WILL_FAIL</b> &lt;#prop_test:WILL_FAIL&gt; inverts this logic. Note that system-level test failures such as segmentation faults or heap errors will still fail the test even if <b>WILL_FAIL</b> is true. Output written to stdout or stderr is captured by <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; and only affects the pass/fail status via the <b>PASS_REGULAR_EXPRESSION</b> &lt;#prop_test:PASS_REGULAR_EXPRESSION&gt;, <b>FAIL_REGULAR_EXPRESSION</b> &lt;#prop_test:FAIL_REGULAR_EXPRESSION&gt;, or <b>SKIP_REGULAR_EXPRESSION</b> &lt;#prop_test:SKIP_REGULAR_EXPRESSION&gt; test properties.</p>
<p>Added in version 3.16: Added <b>SKIP_REGULAR_EXPRESSION</b> &lt;#prop_test:SKIP_REGULAR_EXPRESSION&gt; property.</p>

<p>Example usage:</p> 
<pre>add_test(NAME mytest
         COMMAND testDriver --config $&lt;CONFIG&gt;
                            --exe $&lt;TARGET_FILE:myexe&gt;)
</pre>
<p>This creates a test <b>mytest</b> whose command runs a <b>testDriver</b> tool passing the configuration name and the full path to the executable file produced by target <b>myexe</b>.</p>

<p> <br/> ----</p>

<p>The command syntax above is recommended over the older, less flexible form:</p> 
<pre>add_test(&lt;name&gt; &lt;command&gt; [&lt;arg&gt;...])
</pre>
<p>Add a test called <b>&lt;name&gt;</b> with the given command-line.</p>
<p>Unlike the above <b>NAME</b> signature, target names are not supported in the command-line. Furthermore, tests added with this signature do not support <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; in the command-line or test properties, and the <b>TEST_LAUNCHER</b> &lt;#prop_tgt:TEST_LAUNCHER&gt; and <b>CROSSCOMPILING_EMULATOR</b> &lt;#prop_tgt:CROSSCOMPILING_EMULATOR&gt; target properties are not supported.</p> <h3>aux_source_directory</h3>
<p>Find all source files in a directory.</p> 
<pre>aux_source_directory(&lt;dir&gt; &lt;variable&gt;)
</pre>
<p>Collects the names of all the source files in the specified directory and stores the list in the <b>&lt;variable&gt;</b> provided. This command is intended to be used by projects that use explicit template instantiation. Template instantiation files can be stored in a <b>Templates</b> subdirectory and collected automatically using this command to avoid manually listing all instantiations.</p>
<p>It is tempting to use this command to avoid writing the list of source files for a library or executable target. While this seems to work, there is no way for CMake to generate a build system that knows when a new source file has been added. Normally the generated build system knows when it needs to rerun CMake because the <b>CMakeLists.txt</b> file is modified to add a new source. When the source is just added to the directory without modifying this file, one would have to manually rerun CMake to generate a build system incorporating the new file.</p> <h3>build_command</h3>
<p>Get a command line to build the current project. This is mainly intended for internal use by the <b>CTest</b> &lt;#module:CTest&gt; module.</p> 
<pre>build_command(&lt;variable&gt;
              [CONFIGURATION &lt;config&gt;]
              [PARALLEL_LEVEL &lt;parallel&gt;]
              [TARGET &lt;target&gt;]
              [PROJECT_NAME &lt;projname&gt;] # legacy, causes warning
             )
</pre>
<p>Sets the given <b>&lt;variable&gt;</b> to a command-line string of the form:</p> 
<pre>&lt;cmake&gt; --build . [--config &lt;config&gt;] [--parallel &lt;parallel&gt;] [--target &lt;target&gt;...]
</pre>
<p>where <b>&lt;cmake&gt;</b> is the location of the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command-line tool, and <b>&lt;config&gt;</b>, <b>&lt;parallel&gt;</b> and <b>&lt;target&gt;</b> are the values provided to the <b>CONFIGURATION</b>, <b>PARALLEL_LEVEL</b> and <b>TARGET</b> options, if any. In CMake versions prior to 4.0, a trailing <b>-- -i</b> option was added for Makefile Generators &lt;#makefile-generators&gt; if policy <b>CMP0061</b> &lt;#policy:CMP0061&gt; was not set to <b>NEW</b>.</p>
<p>When invoked, this <b>cmake --build</b> &lt;#cmdoption-cmake-build&gt; command line will launch the underlying build system tool.</p>
<p>Added in version 3.21: The <b>PARALLEL_LEVEL</b> argument can be used to set the <b>--parallel</b> &lt;#cmdoption-cmake-build-j&gt; flag.</p>
 
<pre>build_command(&lt;cachevariable&gt; &lt;makecommand&gt;)
</pre>
<p>This second signature is deprecated, but still available for backwards compatibility. Use the first signature instead.</p>
<p>It sets the given <b>&lt;cachevariable&gt;</b> to a command-line string as above but without the <b>--target</b> &lt;#cmdoption-cmake-build-t&gt; option. The <b>&lt;makecommand&gt;</b> is ignored but should be the full path to devenv, nmake, make or one of the end user build tools for legacy invocations.</p>
<p><b>Note:</b></p> <p>In CMake versions prior to 3.0 this command returned a command line that directly invokes the native build tool for the current generator. Their implementation of the <b>PROJECT_NAME</b> option had no useful effects, so CMake now warns on use of the option.</p><h3>cmake_file_api</h3>
<p>Added in version 3.27.</p>

<p>Enables interacting with the <b>CMake file API</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-file-api/">cmake-file-api</a>(7)&gt;.</p> <dl> 
<dt><b>cmake_file_api(QUERY ...)</b></dt> 
<dd>The <b>QUERY</b> subcommand adds a file API query for the current CMake invocation.</dd>
</dl> 
<pre>cmake_file_api(
  QUERY
  API_VERSION &lt;version&gt;
  [CODEMODEL &lt;versions&gt;...]
  [CACHE &lt;versions&gt;...]
  [CMAKEFILES &lt;versions&gt;...]
  [TOOLCHAINS &lt;versions&gt;...]
)
</pre>
<p>The <b>API_VERSION</b> must always be given. Currently, the only supported value for <b>&lt;version&gt;</b> is 1. See API v1 &lt;#file-api-v1&gt; for details of the reply content and location.</p>
<p>Each of the optional keywords <b>CODEMODEL</b>, <b>CACHE</b>, <b>CMAKEFILES</b> and <b>TOOLCHAINS</b> correspond to one of the object kinds that can be requested by the project. The <b>configureLog</b> object kind cannot be set with this command, since it must be set before CMake starts reading the top level <b>CMakeLists.txt</b> file.</p>
<p>For each of the optional keywords, the <b>&lt;versions&gt;</b> list must contain one or more version values of the form <b>major</b> or <b>major.minor</b>, where <b>major</b> and <b>minor</b> are integers. Projects should list the versions they accept in their preferred order, as only the first supported value from the list will be selected. The command will ignore versions with a <b>major</b> version higher than any major version it supports for that object kind. It will raise an error if it encounters an invalid version number, or if none of the requested versions is supported.</p>
<p>For each type of object kind requested, a query equivalent to a shared, stateless query will be added internally. No query file will be created in the file system. The reply <i>will</i> be written to the file system at generation time.</p>
<p>It is not an error to add a query for the same thing more than once, whether from query files or from multiple calls to <b>cmake_file_api(QUERY)</b>. The final set of queries will be a merged combination of all queries specified on disk and queries submitted by the project.</p><h3>Example</h3>
<p>A project may want to use replies from the file API at build time to implement some form of verification task. Instead of relying on something outside of CMake to create a query file, the project can use <b>cmake_file_api(QUERY)</b> to request the required information for the current run. It can then create a custom command to run at build time, knowing that the requested information should always be available.</p> 
<pre>cmake_file_api(
  QUERY
  API_VERSION 1
  CODEMODEL 2.3
  TOOLCHAINS 1
)
add_custom_target(verify_project
  COMMAND ${CMAKE_COMMAND}
    -D BUILD_DIR=${CMAKE_BINARY_DIR}
    -D CONFIG=$&lt;CONFIG&gt;
    -P ${CMAKE_CURRENT_SOURCE_DIR}/verify_project.cmake
)
</pre>
<h3>cmake_instrumentation</h3>
<p>Added in version 4.3.</p>

<p>Enables interacting with the <b>CMake Instrumentation API</b> &lt;#manual:cmake-instrumentation(7)&gt;.</p>
<p>This allows for configuring instrumentation at the project-level.</p> 
<pre>cmake_instrumentation(
  API_VERSION &lt;version&gt;
  DATA_VERSION &lt;version&gt;
  [HOOKS &lt;hooks&gt;...]
  [OPTIONS &lt;options&gt;...]
  [CALLBACK &lt;callback&gt;]
  [CUSTOM_CONTENT &lt;name&gt; &lt;type&gt; &lt;content&gt;]
)
</pre>
<p>The <b>API_VERSION</b> and <b>DATA_VERSION</b> must always be given.</p>
<p><b>API_VERSION</b> is an integer. Currently, the only supported value is <b>1</b>. See API v1 &lt;#cmake-instrumentation-api-v1&gt; for details.</p>
<p><b>DATA_VERSION</b> is a version value of the form <b>major</b> or <b>major.minor</b>. Currently, the only supported version is <b>1.0</b>. See Data Version &lt;#cmake-instrumentation-data-version&gt; for details.</p>
<p>Each of the optional keywords <b>HOOKS</b>, <b>OPTIONS</b>, and <b>CALLBACK</b> correspond to one of the parameters to the v1 Query Files &lt;#cmake-instrumentation-v1-query-files&gt;. The <b>CALLBACK</b> keyword can be provided multiple times to create multiple callbacks.</p>
<p>Whenever <b>cmake_instrumentation</b> is invoked, a query file is generated in <b>&lt;build&gt;/.cmake/instrumentation/v1/query/generated</b> to enable instrumentation with the provided arguments.</p> <h3>Custom CMake Content</h3>
<p>The <b>CUSTOM_CONTENT</b> argument specifies certain data from configure time to include in each v1 CMake Content File &lt;#cmake-instrumentation-v1-cmake-content-file&gt;. This may be used to associate instrumentation data with certain information about its configuration, such as the optimization level or whether it is part of a coverage build.</p>
<p><b>CUSTOM_CONTENT</b> expects <b>name</b>, <b>type</b> and <b>content</b> arguments.</p>
<p><b>name</b> is a specifier to identify the content being reported.</p> <dl> 
<dt><b><b>type</b> specifies how the content should be interpreted. Supported values are:</b></dt> 

</dl> <ul> <li><b>STRING</b> the content is a string.</li> <li><b>BOOL</b> the content should be interpreted as a boolean. It will be <b>true</b> under the same conditions that <b>if()</b> would be true for the given value.</li> <li><b>LIST</b> the content is a CMake <b>;</b> separated list that should be parsed.</li> <li><b>JSON</b> the content should be parsed as a JSON string. This can be a number such as <b>1</b> or <b>5.0</b>, a quoted string such as <b>\&quot;string\&quot;</b>, a boolean value <b>true</b>/<b>false</b>, or a JSON object such as <b>{ \&quot;key\&quot; : \&quot;value\&quot; }</b> that may be constructed using <b>string(JSON ...)</b> commands.</li>
</ul>
<p><b>content</b> is the actual content to report.</p> <h3>Example</h3>
<p>The following example shows an invocation of the command and its equivalent JSON query file.</p> 
<pre>cmake_instrumentation(
  API_VERSION 1
  DATA_VERSION 1.0
  HOOKS postGenerate preCMakeBuild postCMakeBuild
  OPTIONS staticSystemInformation dynamicSystemInformation trace
  CALLBACK ${CMAKE_COMMAND} -P /path/to/handle_data.cmake
  CALLBACK ${CMAKE_COMMAND} -P /path/to/handle_data_2.cmake
  CUSTOM_CONTENT myString STRING string
  CUSTOM_CONTENT myList   LIST   &quot;item1;item2&quot;
  CUSTOM_CONTENT myObject JSON   &quot;{ \&quot;key\&quot; : \&quot;value\&quot; }&quot;
)
</pre>

<pre>{
  &quot;version&quot;: 1,
  &quot;hooks&quot;: [
    &quot;postGenerate&quot;, &quot;preCMakeBuild&quot;, &quot;postCMakeBuild&quot;
  ],
  &quot;options&quot;: [
    &quot;staticSystemInformation&quot;, &quot;dynamicSystemInformation&quot;, &quot;trace&quot;
  ],
  &quot;callbacks&quot;: [
    &quot;/path/to/cmake -P /path/to/handle_data.cmake&quot;,
    &quot;/path/to/cmake -P /path/to/handle_data_2.cmake&quot;
  ]
}
</pre>
<p>This will also result in the following content included in each v1 CMake Content File &lt;#cmake-instrumentation-v1-cmake-content-file&gt;:</p> 
<pre>&quot;custom&quot;: {
  &quot;myString&quot;: &quot;string&quot;,
  &quot;myList&quot;: [
    &quot;item1&quot;, &quot;item2&quot;
  ],
  &quot;myObject&quot;: {
    &quot;key&quot;: &quot;value&quot;
  }
}
</pre>
<h3>create_test_sourcelist</h3>
<p>Create a test driver program that links together many small tests into a single executable. This is useful when building static executables with large libraries to shrink the total required size.</p> <dl> 
<dt><b>create_test_sourcelist(&lt;sourceListName&gt; &lt;driverName&gt; &lt;test&gt;... &lt;options&gt;...)</b></dt> 
<dd>Generate a test driver source file from a list of individual test sources and provide a combined list of sources that can be built as an executable. <p>The options are:</p> </dd>
</dl> <dl> 
<dt><b><b>&lt;sourceListName&gt;</b></b></dt> 
<dd>The name of a variable in which to store the list of source files needed to build the test driver. The list will contain the <b>&lt;test&gt;...</b> sources and the generated <b>&lt;driverName&gt;</b> source. <p>Changed in version 3.29: The test driver source is listed by absolute path in the build tree. Previously it was listed only as <b>&lt;driverName&gt;</b>.</p>  </dd> 
<dt><b><b>&lt;driverName&gt;</b></b></dt> 
<dd>Name of the test driver source file to be generated into the build tree. The source file will contain a <b>main()</b> program entry point that dispatches to whatever test is named on the command line.</dd> 
<dt><b><b>&lt;test&gt;...</b></b></dt> 
<dd>Test source files to be added to the driver binary. Each test source file must have a function in it that is the same name as the file with the extension removed. For example, a <b>foo.cxx</b> test source might contain:</dd>
</dl> 
<pre>int foo(int argc, char** argv)
</pre>
<dl> 
<dt><b><b>EXTRA_INCLUDE &lt;header&gt;</b></b></dt> 
<dd>Specify a header file to <b>#include</b> in the generated test driver source.</dd> 
<dt><b><b>FUNCTION &lt;function&gt;</b></b></dt> 
<dd>Specify a function to be called with pointers to <b>argc</b> and <b>argv</b>. The function may be provided in the <b>EXTRA_INCLUDE</b> header:</dd>
</dl> 
<pre>void function(int* pargc, char*** pargv)
</pre>
<p>This can be used to add extra command line processing to each test.</p>
<p>Additionally, some CMake variables affect test driver generation:</p> <dl> 
<dt><b>CMAKE_TESTDRIVER_BEFORE_TESTMAIN</b></dt> 
<dd>Code to be placed directly before calling each test's function.</dd>
</dl><dl> 
<dt><b>CMAKE_TESTDRIVER_AFTER_TESTMAIN</b></dt> 
<dd>Code to be placed directly after the call to each test's function.</dd>
</dl><h3>define_property</h3>
<p>Define and document custom properties.</p> 
<pre>define_property(&lt;GLOBAL | DIRECTORY | TARGET | SOURCE |
                 TEST | VARIABLE | CACHED_VARIABLE&gt;
                 PROPERTY &lt;name&gt; [INHERITED]
                 [BRIEF_DOCS &lt;brief-doc&gt; [&lt;docs&gt;...]]
                 [FULL_DOCS &lt;full-doc&gt; [&lt;docs&gt;...]]
                 [INITIALIZE_FROM_VARIABLE &lt;variable&gt;])
</pre>
<p>Defines one property in a scope for use with the <b>set_property()</b> &lt;#command:set_property&gt; and <b>get_property()</b> &lt;#command:get_property&gt; commands. It is mainly useful for defining the way a property is initialized or inherited. Historically, the command also associated documentation with a property, but that is no longer considered a primary use case.</p>
<p>The first argument determines the kind of scope in which the property should be used. It must be one of the following:</p> <ul> <li><b>GLOBAL</b> - associated with the global namespace.</li> <li><b>DIRECTORY</b> - associated with one directory.</li> <li><b>TARGET</b> - associated with one target.</li> <li><b>SOURCE</b> - associated with one source file.</li> <li><b>TEST</b> - associated with a test named with <b>add_test()</b> &lt;#command:add_test&gt;.</li> <li><b>VARIABLE</b> - documents a CMake language variable.</li> <li><b>CACHED_VARIABLE</b> - documents a CMake cache variable.</li>
</ul><p>Note that unlike <b>set_property()</b> &lt;#command:set_property&gt; and <b>get_property()</b> &lt;#command:get_property&gt; no actual scope needs to be given; only the kind of scope is important.</p>
<p>The required <b>PROPERTY</b> option is immediately followed by the name of the property being defined.</p>
<p>If the <b>INHERITED</b> option is given, then the <b>get_property()</b> &lt;#command:get_property&gt; command will chain up to the next higher scope when the requested property is not set in the scope given to the command.</p> <ul> <li><b>DIRECTORY</b> scope chains to its parent directory's scope, continuing the walk up parent directories until a directory has the property set or there are no more parents. If still not found at the top level directory, it chains to the <b>GLOBAL</b> scope.</li> <li><b>TARGET</b>, <b>SOURCE</b> and <b>TEST</b> properties chain to <b>DIRECTORY</b> scope, including further chaining up the directories, etc. as needed.</li>
</ul><p>Note that this scope chaining behavior only applies to calls to <b>get_property()</b> &lt;#command:get_property&gt;, <b>get_directory_property()</b> &lt;#command:get_directory_property&gt;, <b>get_target_property()</b> &lt;#command:get_target_property&gt;, <b>get_source_file_property()</b> &lt;#command:get_source_file_property&gt; and <b>get_test_property()</b> &lt;#command:get_test_property&gt;. There is no inheriting behavior when <i>setting</i> properties, so using <b>APPEND</b> or <b>APPEND_STRING</b> with the <b>set_property()</b> &lt;#command:set_property&gt; command will not consider inherited values when working out the contents to append to.</p>
<p>The <b>BRIEF_DOCS</b> and <b>FULL_DOCS</b> options are followed by strings to be associated with the property as its brief and full documentation. CMake does not use this documentation other than making it available to the project via corresponding options to the <b>get_property()</b> &lt;#command:get_property&gt; command.</p>
<p>Changed in version 3.23: The <b>BRIEF_DOCS</b> and <b>FULL_DOCS</b> options are optional.</p>

<p>Added in version 3.23: The <b>INITIALIZE_FROM_VARIABLE</b> option specifies a variable from which the property should be initialized. It can only be used with target properties. The <b>&lt;variable&gt;</b> name must end with the property name and must not begin with <b>CMAKE_</b> or <b>_CMAKE_</b>. The property name must contain at least one underscore. It is recommended that the property name have a prefix specific to the project.</p>
 <h3>Property Redefinition</h3>
<p>Once a property is defined for a particular type of scope, it cannot be redefined. Attempts to redefine an existing property by calling <b>define_property()</b> with the same scope type and property name will be silently ignored. Defining the same property name for two different kinds of scope is valid.</p>
<p><b>get_property()</b> &lt;#command:get_property&gt; can be used to determine whether a property is already defined for a particular kind of scope, and if so, to examine its definition. For example:</p> 
<pre># Initial definition
define_property(TARGET PROPERTY MY_NEW_PROP
  BRIEF_DOCS &quot;My new custom property&quot;
)
# Later examination
get_property(my_new_prop_exists
  TARGET NONE
  PROPERTY MY_NEW_PROP
  DEFINED
)
if(my_new_prop_exists)
  get_property(my_new_prop_docs
    TARGET NONE
    PROPERTY MY_NEW_PROP
    BRIEF_DOCS
  )
  # ${my_new_prop_docs} is now set to &quot;My new custom property&quot;
endif()
</pre>
<h3>See Also</h3> <ul> <li><b>get_property()</b> &lt;#command:get_property&gt;</li> <li><b>set_property()</b> &lt;#command:set_property&gt;</li>
</ul><h3>enable_language</h3>
<p>Enable languages (CXX/C/OBJC/OBJCXX/Fortran/etc)</p> 
<pre>enable_language(&lt;lang&gt;... [OPTIONAL])
</pre>
<p>Enables support for the named languages in CMake. This is the same as the <b>project()</b> &lt;#command:project&gt; command but does not create any of the extra variables that are created by the <b>project()</b> &lt;#command:project&gt; command.</p>
<p>Supported languages are <b>C</b>, <b>CXX</b> (i.e. C++), <b>CSharp</b> (i.e. C#), <b>CUDA</b>, <b>OBJC</b> (i.e. Objective-C), <b>OBJCXX</b> (i.e. Objective-C++), <b>Fortran</b>, <b>HIP</b>, <b>ISPC</b>, <b>Swift</b>, <b>ASM</b>, <b>ASM_NASM</b>, <b>ASM_MARMASM</b>, <b>ASM_MASM</b>, and <b>ASM-ATT</b>.</p> <p>Added in version 3.8: Added <b>CSharp</b> and <b>CUDA</b> support.</p>
<p>Added in version 3.15: Added <b>Swift</b> support.</p>

<p>Added in version 3.16: Added <b>OBJC</b> and <b>OBJCXX</b> support.</p>

<p>Added in version 3.18: Added <b>ISPC</b> support.</p>

<p>Added in version 3.21: Added <b>HIP</b> support.</p>

<p>Added in version 3.26: Added <b>ASM_MARMASM</b> support.</p>

<p>If enabling <b>ASM</b>, list it last so that CMake can check whether compilers for other languages like <b>C</b> work for assembly too.</p>
<p>The following restrictions apply to where <b>enable_language()</b> may be called:</p> <ul> <li>It must be called in file scope, not in a <b>function()</b> &lt;#command:function&gt; call nor inside a <b>block()</b> &lt;#command:block&gt;.</li> <li>It must not be called before the first call to <b>project()</b> &lt;#command:project&gt;. See policy <b>CMP0165</b> &lt;#policy:CMP0165&gt;.</li> <li>It must be called in the highest directory common to all targets using the named language directly for compiling sources or indirectly through link dependencies. It is simplest to enable all needed languages in the top-level directory of a project.</li>
</ul><p>The <b>OPTIONAL</b> keyword is a placeholder for future implementation and does not currently work. Instead you can use the <b>CheckLanguage</b> &lt;#module:CheckLanguage&gt; module to verify support before enabling.</p> <h3>enable_testing</h3>
<p>Enables testing for the current directory and below:</p> 
<pre>enable_testing()
</pre>
<p>This command should be invoked in the top-level source directory because <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; expects to find a test file in the top-level build directory.</p>
<p>This command is also automatically invoked when the <b>CTest</b> &lt;#module:CTest&gt; module is included, except if the <b>BUILD_TESTING</b> &lt;#variable:BUILD_TESTING&gt; option is turned off.</p>
<p>The following restrictions apply to where <b>enable_testing()</b> may be called:</p> <dl> 
<dt>•</dt> 
<dd>It must be called in file scope, not in a <b>function()</b> &lt;#command:function&gt; call nor inside a <b>block()</b> &lt;#command:block&gt;.</dd>
</dl><h3>Examples</h3>
<p>In the following example, this command is conditionally called depending on how the project is used. For instance, when the Example project is added via the <b>FetchContent</b> &lt;#module:FetchContent&gt; module as a subdirectory of a parent project that defines its own tests, testing for the Example project is disabled.</p>
<p><b>CMakeLists.txt</b></p> 
<pre>project(Example)
option(Example_ENABLE_TESTING &quot;Enable testing&quot; ${PROJECT_IS_TOP_LEVEL})
if(Example_ENABLE_TESTING)
  enable_testing()
endif()
# ...
if(Example_ENABLE_TESTING)
  add_test(...)
endif()
</pre>
<h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd>The <b>add_test()</b> &lt;#command:add_test&gt; command.</dd>
</dl><h3>export</h3>
<p>Export targets or packages for outside projects to use them directly from the current project's build tree, without installation.</p>
<p>See the <b>install(EXPORT)</b> &lt;#export&gt; command to export targets from an install tree.</p> <h3>Synopsis</h3> 
<pre>export(TARGETS &lt;target&gt;... [...])
export(EXPORT &lt;export-name&gt; [...])
export(PACKAGE &lt;PackageName&gt;)
export(SETUP &lt;export-name&gt; [...])
export(PACKAGE_INFO &lt;package-name&gt; [...])
export(SBOM &lt;sbom-name&gt; [...])
</pre>
<h3>Exporting Targets</h3> <dl> 
<dt><b>export(TARGETS &lt;target&gt;... [...])</b></dt> 

</dl>
<pre>export(TARGETS &lt;target&gt;... [NAMESPACE &lt;namespace&gt;]
       [APPEND] FILE &lt;filename&gt; [EXPORT_LINK_INTERFACE_LIBRARIES]
       [CXX_MODULES_DIRECTORY &lt;directory&gt;])
</pre>
<p>Creates a file <b>&lt;filename&gt;</b> that may be included by outside projects to import targets named by <b>&lt;target&gt;...</b> from the current project's build tree. This is useful during cross-compiling to build utility executables that can run on the host platform in one project and then import them into another project being compiled for the target platform.</p>
<p>The file created by this command is specific to the build tree and should never be installed. See the <b>install(EXPORT)</b> &lt;#export&gt; command to export targets from an install tree.</p>
<p>The options are:</p> <dl> 
<dt><b><b>NAMESPACE &lt;namespace&gt;</b></b></dt> 
<dd>Prepend the <b>&lt;namespace&gt;</b> string to all target names written to the file.</dd> 
<dt><b><b>APPEND</b></b></dt> 
<dd>Append to the file instead of overwriting it. This can be used to incrementally export multiple targets to the same file.</dd> 
<dt><b><b>EXPORT_LINK_INTERFACE_LIBRARIES</b></b></dt> 
<dd>Include the contents of the properties named with the pattern <b>(IMPORTED_)?LINK_INTERFACE_LIBRARIES(_&lt;CONFIG&gt;)?</b> in the export, even when policy <b>CMP0022</b> &lt;#policy:CMP0022&gt; is NEW. This is useful to support consumers using CMake versions older than 2.8.12.</dd> 
<dt><b><b>CXX_MODULES_DIRECTORY &lt;directory&gt;</b></b></dt> 
<dd>Added in version 3.28.  <p>Export C++ module properties to files under the given directory. Each file will be named according to the target's export name (without any namespace). These files will automatically be included from the export file.</p> </dd>
</dl><p>This signature requires all targets to be listed explicitly. If a library target is included in the export, but a target to which it links is not included, the behavior is unspecified. See the <b>export(EXPORT)</b> signature to automatically export the same targets from the build tree as <b>install(EXPORT)</b> &lt;#export&gt; would from an install tree.</p>
<p><b>Note:</b></p> <p>Object Libraries &lt;#object-libraries&gt; under <b>Xcode</b> &lt;#generator:Xcode&gt; have special handling if multiple architectures are listed in <b>CMAKE_OSX_ARCHITECTURES</b> &lt;#variable:CMAKE_OSX_ARCHITECTURES&gt;. In this case they will be exported as Interface Libraries &lt;#interface-libraries&gt; with no object files available to clients. This is sufficient to satisfy transitive usage requirements of other targets that link to the object libraries in their implementation.</p><p>This command exports all Build Configurations &lt;#build-configurations&gt; from the build tree. See the <b>CMAKE_MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;&gt; variable to map configurations of dependent projects to the exported configurations.</p> <h3>Exporting Targets to Android.mk</h3> 
<pre>export(TARGETS &lt;target&gt;... ANDROID_MK &lt;filename&gt;)
</pre>
<p>Added in version 3.7.</p>

<p>This signature exports CMake built targets to the android ndk build system by creating an <b>Android.mk</b> file that references the prebuilt targets. The Android NDK supports the use of prebuilt libraries, both static and shared. This allows CMake to build the libraries of a project and make them available to an ndk build system complete with transitive dependencies, include flags and defines required to use the libraries. The signature takes a list of targets and puts them in the <b>Android.mk</b> file specified by the <b>&lt;filename&gt;</b> given. This signature can only be used if policy <b>CMP0022</b> &lt;#policy:CMP0022&gt; is NEW for all targets given. A error will be issued if that policy is set to OLD for one of the targets.</p> <h3>Exporting Targets matching install(EXPORT)</h3> <dl> 
<dt><b>export(EXPORT &lt;export-name&gt; [...])</b></dt> 

</dl>
<pre>export(EXPORT &lt;export-name&gt; [NAMESPACE &lt;namespace&gt;] [FILE &lt;filename&gt;]
       [CXX_MODULES_DIRECTORY &lt;directory&gt;] [EXPORT_PACKAGE_DEPENDENCIES])
</pre>
<p>Creates a file <b>&lt;filename&gt;</b> that may be included by outside projects to import targets from the current project's build tree. This is the same as the <b>export(TARGETS)</b> signature, except that the targets are not explicitly listed. Instead, it exports the targets associated with the installation export <b>&lt;export-name&gt;</b>. Target installations may be associated with the export <b>&lt;export-name&gt;</b> using the <b>EXPORT</b> option of the <b>install(TARGETS)</b> &lt;#targets&gt; command.</p> <dl> 
<dt><b><b>EXPORT_PACKAGE_DEPENDENCIES</b></b></dt> 
<dd> <p><b>Note:</b></p> </dd>
</dl> <p>Experimental. Gated by <b>CMAKE_EXPERIMENTAL_EXPORT_PACKAGE_DEPENDENCIES</b>.</p><p>Specify that <b>find_dependency()</b> &lt;#command:find_dependency&gt; calls should be exported. See <b>install(EXPORT)</b> &lt;#export&gt; for details on how this works.</p><h3>Exporting Targets to the Common Package Specification</h3> <dl> 
<dt><b>export(PACKAGE_INFO &lt;package-name&gt; [...])</b></dt> 

</dl>
<pre>export(PACKAGE_INFO &lt;package-name&gt; EXPORT &lt;export-name&gt;
       [PROJECT &lt;project-name&gt;|NO_PROJECT_METADATA]
       [APPENDIX &lt;appendix-name&gt;]
       [LOWER_CASE_FILE]
       [VERSION &lt;version&gt;
        [COMPAT_VERSION &lt;version&gt;]
        [VERSION_SCHEMA &lt;string&gt;]]
       [DEFAULT_TARGETS &lt;target&gt;...]
       [DEFAULT_CONFIGURATIONS &lt;config&gt;...]
       [LICENSE &lt;license-string&gt;]
       [DEFAULT_LICENSE &lt;license-string&gt;]
       [DESCRIPTION &lt;description-string&gt;]
       [HOMEPAGE_URL &lt;url-string&gt;]
       [CXX_MODULES_DIRECTORY &lt;directory&gt;])
</pre>
<p>Added in version 4.3.</p>

<p>Creates a file in the Common Package Specification &lt;https://cps-org.github.io/cps/&gt; that may be included by outside projects to import targets named by <b>&lt;target&gt;...</b> from the current project's build tree. See the <b>install(PACKAGE_INFO)</b> &lt;#package-info&gt; command to export targets from an install tree. The imported targets are implicitly in the namespace <b>&lt;package-name&gt;</b>.</p>
<p>The default file name is <b>&lt;package-name&gt;[-&lt;appendix-name&gt;].cps</b>. If the <b>LOWER_CASE_FILE</b> option is given, the file name will use the package name converted to lower case. Files are written to the <b>cps/&lt;package-name&gt;</b> subdirectory of the current build directory.</p>
<p>See <b>install(PACKAGE_INFO)</b> &lt;#package-info&gt; for a description of the other options.</p> <h3>Exporting Software Bill of Materials (SBOM) Documents</h3> <dl> 
<dt><b>export(SBOM &lt;sbom-name&gt; [...])</b></dt> 

</dl>
<pre>export(SBOM &lt;sbom-name&gt; EXPORT &lt;export-name&gt;
       [FORMAT &lt;string&gt;]
       [PROJECT &lt;project-name&gt;|NO_PROJECT_METADATA]
       [VERSION &lt;major&gt;[.&lt;minor&gt;[.&lt;patch&gt;[.&lt;tweak&gt;]]]]
       [LICENSE &lt;license-string&gt;]
       [DESCRIPTION &lt;description-string&gt;]
       [HOMEPAGE_URL &lt;url-string&gt;]
       [PACKAGE_URL &lt;url-string&gt;])
</pre>
<p>Added in version 4.3.</p>

<p><b>Note:</b></p> <p>Experimental. Gated by <b>CMAKE_EXPERIMENTAL_GENERATE_SBOM</b>.</p><p>Generates a software bill of materials (SBOM) document describing the targets in the export <b>&lt;export-name&gt;</b> and their dependencies in the build tree. Files are written to the <b>sbom/&lt;sbom-name&gt;</b> subdirectory of the current build directory.</p>
<p>See <b>install(SBOM)</b> &lt;#sbom&gt; for details about the supported SBOM formats and a description of the other options.</p> <h3>Exporting Packages</h3> <dl> 
<dt><b>export(PACKAGE &lt;PackageName&gt;)</b></dt> 

</dl>
<pre>export(PACKAGE &lt;PackageName&gt;)
</pre>
<p>Store the current build directory in the CMake user package registry for package <b>&lt;PackageName&gt;</b>. The <b>find_package()</b> &lt;#command:find_package&gt; command may consider the directory while searching for package <b>&lt;PackageName&gt;</b>. This helps dependent projects find and use a package from the current project's build tree without help from the user. Note that the entry in the package registry that this command creates works only in conjunction with a package configuration file (<b>&lt;PackageName&gt;Config.cmake</b>) that works with the build tree. In some cases, for example for packaging and for system wide installations, it is not desirable to write the user package registry.</p>
<p>Changed in version 3.1: If the <b>CMAKE_EXPORT_NO_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_EXPORT_NO_PACKAGE_REGISTRY&gt; variable is enabled, the <b>export(PACKAGE)</b> command will do nothing.</p>

<p>Changed in version 3.15: By default the <b>export(PACKAGE)</b> command does nothing (see policy <b>CMP0090</b> &lt;#policy:CMP0090&gt;) because populating the user package registry has effects outside the source and build trees. Set the <b>CMAKE_EXPORT_PACKAGE_REGISTRY</b> &lt;#variable:CMAKE_EXPORT_PACKAGE_REGISTRY&gt; variable to add build directories to the CMake user package registry.</p>
 <h3>Configuring Exports</h3> <dl> 
<dt><b>export(SETUP &lt;export-name&gt; [...])</b></dt> 

</dl>
<pre>export(SETUP &lt;export-name&gt;
       [PACKAGE_DEPENDENCY &lt;dep&gt;
        [ENABLED (&lt;bool-true&gt;|&lt;bool-false&gt;|AUTO)]
        [EXTRA_ARGS &lt;args&gt;...]
       ] [...]
       [TARGET &lt;target&gt;
        [XCFRAMEWORK_LOCATION &lt;location&gt;]
       ] [...]
       )
</pre>
<p>Added in version 3.29.</p>

<p>Configure the parameters of an export. The arguments are as follows:</p> <dl> 
<dt><b><b>PACKAGE_DEPENDENCY &lt;dep&gt;</b></b></dt> 
<dd> <p><b>Note:</b></p> </dd>
</dl> <p>Experimental. Gated by <b>CMAKE_EXPERIMENTAL_EXPORT_PACKAGE_DEPENDENCIES</b>.</p><p>Specify a package dependency to configure. This changes how <b>find_dependency()</b> &lt;#command:find_dependency&gt; calls are written during <b>export(EXPORT)</b> and <b>install(EXPORT)</b> &lt;#export&gt;. <b>&lt;dep&gt;</b> is the name of a package to export. This argument accepts the following additional arguments:</p> <dl> 
<dt><b><b>ENABLED</b></b></dt> 
<dd>Manually control whether or not the dependency is exported. This accepts the following values:</dd>
</dl> <dl> 
<dt><b><b>&lt;bool-true&gt;</b></b></dt> 
<dd>Any value that CMake recognizes as &quot;true&quot;. Always export the dependency, even if no exported targets depend on it. This can be used to manually add <b>find_dependency()</b> &lt;#command:find_dependency&gt; calls to the export.</dd> 
<dt><b><b>&lt;bool-false&gt;</b></b></dt> 
<dd>Any value that CMake recognizes as &quot;false&quot;. Never export the dependency, even if an exported target depends on it.</dd> 
<dt><b><b>AUTO</b></b></dt> 
<dd>Only export the dependency if an exported target depends on it.</dd>
</dl>
<dl> 
<dt><b><b>EXTRA_ARGS &lt;args&gt;</b></b></dt> 
<dd>Specify additional arguments to pass to <b>find_dependency()</b> &lt;#command:find_dependency&gt; after the <b>REQUIRED</b> argument.</dd>
</dl>
<dl> 
<dt><b><b>TARGET &lt;target&gt;</b></b></dt> 
<dd>Specify a target to configure in this export. This argument accepts the following additional arguments:</dd>
</dl> <dl> 
<dt><b><b>XCFRAMEWORK_LOCATION</b></b></dt> 
<dd>Specify the location of an <b>.xcframework</b> which contains the library from this target. If specified, the generated code will check to see if the <b>.xcframework</b> exists, and if it does, it will use the <b>.xcframework</b> as its imported location instead of the installed library.</dd>
</dl>
<h3>fltk_wrap_ui</h3>
<p>Create FLTK user interfaces Wrappers.</p> 
<pre>fltk_wrap_ui(resultingLibraryName source1
             source2 ... sourceN)
</pre>
<p>Produce .h and .cxx files for all the .fl and .fld files listed. The resulting .h and .cxx files will be added to a variable named <b>resultingLibraryName_FLTK_UI_SRCS</b> which should be added to your library.</p> <h3>get_source_file_property</h3>
<p>Get a property for a source file.</p> 
<pre>get_source_file_property(&lt;variable&gt; &lt;file&gt;
                         [DIRECTORY &lt;dir&gt; | TARGET_DIRECTORY &lt;target&gt;]
                         &lt;property&gt;)
</pre>
<p>Gets a property from a source file. The value of the property is stored in the specified <b>&lt;variable&gt;</b>. If the <b>&lt;file&gt;</b> is not a source file, or the source property is not found, <b>&lt;variable&gt;</b> will be set to <b>NOTFOUND</b>. If the source property was defined to be an <b>INHERITED</b> property (see <b>define_property()</b> &lt;#command:define_property&gt;), the search will include the relevant parent scopes, as described for the <b>define_property()</b> &lt;#command:define_property&gt; command.</p>
<p>By default, the source file's property will be read from the current source directory's scope.</p>
<p>Added in version 3.18: Directory scope can be overridden with one of the following sub-options:</p> <dl> 
<dt><b><b>DIRECTORY &lt;dir&gt;</b></b></dt> 
<dd>The source file property will be read from the <b>&lt;dir&gt;</b> directory's scope. CMake must already know about that source directory, either by having added it through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or <b>&lt;dir&gt;</b> being the top level source directory. Relative paths are treated as relative to the current source directory.</dd> 
<dt><b><b>TARGET_DIRECTORY &lt;target&gt;</b></b></dt> 
<dd>The source file property will be read from the directory scope in which <b>&lt;target&gt;</b> was created (<b>&lt;target&gt;</b> must therefore already exist).</dd>
</dl>
<p>Use <b>set_source_files_properties()</b> &lt;#command:set_source_files_properties&gt; to set property values. Source file properties usually control how the file is built. One property that is always there is <b>LOCATION</b> &lt;#prop_sf:LOCATION&gt;.</p>
<p><b>Note:</b></p> <p>The <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; source file property may be globally visible. See its documentation for details.</p><h3>See Also</h3> <ul> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li>the more general <b>get_property()</b> &lt;#command:get_property&gt; command</li> <li><b>set_source_files_properties()</b> &lt;#command:set_source_files_properties&gt;</li>
</ul><h3>get_target_property</h3>
<p>Get a property from a target.</p> 
<pre>get_target_property(&lt;variable&gt; &lt;target&gt; &lt;property&gt;)
</pre>
<p>Get a property from a target. The value of the property is stored in the specified <b>&lt;variable&gt;</b>. If the target property is not found, <b>&lt;variable&gt;</b> will be set to <b>&lt;variable&gt;-NOTFOUND</b>. If the target property was defined to be an <b>INHERITED</b> property (see <b>define_property()</b> &lt;#command:define_property&gt;), the search will include the relevant parent scopes, as described for the <b>define_property()</b> &lt;#command:define_property&gt; command.</p>
<p>Use <b>set_target_properties()</b> &lt;#command:set_target_properties&gt; to set target property values. Properties are usually used to control how a target is built, but some query the target instead. This command can get properties for any target so far created. The targets do not need to be in the current <b>CMakeLists.txt</b> file.</p> <h3>See Also</h3> <ul> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li>the more general <b>get_property()</b> &lt;#command:get_property&gt; command</li> <li><b>set_target_properties()</b> &lt;#command:set_target_properties&gt;</li> <li>Properties on Targets &lt;#target-properties&gt; for the list of properties known to CMake</li>
</ul><h3>get_test_property</h3>
<p>Get a property of the test.</p> 
<pre>get_test_property(&lt;test&gt; &lt;property&gt; [DIRECTORY &lt;dir&gt;] &lt;variable&gt;)
</pre>
<p>Get a property from the test. The value of the property is stored in the specified <b>&lt;variable&gt;</b>. If the <b>&lt;test&gt;</b> is not defined, or the test property is not found, <b>&lt;variable&gt;</b> will be set to <b>NOTFOUND</b>. If the test property was defined to be an <b>INHERITED</b> property (see <b>define_property()</b> &lt;#command:define_property&gt;), the search will include the relevant parent scopes, as described for the <b>define_property()</b> &lt;#command:define_property&gt; command.</p>
<p>For a list of standard properties you can type <b>cmake --help-property-list</b> &lt;#cmdoption-cmake-help-property-list&gt;.</p>
<p>Added in version 3.28: Directory scope can be overridden with the following sub-option:</p> <dl> 
<dt><b><b>DIRECTORY &lt;dir&gt;</b></b></dt> 
<dd>The test property will be read from the <b>&lt;dir&gt;</b> directory's scope. CMake must already know about that source directory, either by having added it through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or <b>&lt;dir&gt;</b> being the top level source directory. Relative paths are treated as relative to the current source directory. <b>&lt;dir&gt;</b> may reference a binary directory.</dd>
</dl> <h3>See Also</h3> <ul> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li>the more general <b>get_property()</b> &lt;#command:get_property&gt; command</li>
</ul><h3>include_directories</h3>
<p>Add include directories to the build.</p> 
<pre>include_directories([AFTER|BEFORE] [SYSTEM] dir1 [dir2 ...])
</pre>
<p>Add the given directories to those the compiler uses to search for include files. Relative paths are interpreted as relative to the current source directory.</p>
<p>The include directories are added to the <b>INCLUDE_DIRECTORIES</b> &lt;#prop_dir:INCLUDE_DIRECTORIES&gt; directory property for the current <b>CMakeLists</b> file. They are also added to the <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt; target property for each target in the current <b>CMakeLists</b> file. The target property values are the ones used by the generators.</p>
<p>By default the directories specified are appended onto the current list of directories. This default behavior can be changed by setting <b>CMAKE_INCLUDE_DIRECTORIES_BEFORE</b> &lt;#variable:CMAKE_INCLUDE_DIRECTORIES_BEFORE&gt; to <b>ON</b>. By using <b>AFTER</b> or <b>BEFORE</b> explicitly, you can select between appending and prepending, independent of the default.</p>
<p>If the <b>SYSTEM</b> option is given, the compiler will be told the directories are meant as system include directories on some platforms. Signaling this setting might achieve effects such as the compiler skipping warnings, or these fixed-install system files not being considered in dependency calculations - see compiler docs.</p>
<p>Arguments to <b>include_directories</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p>
<p><b>Note:</b></p> <p>Prefer the <b>target_include_directories()</b> &lt;#command:target_include_directories&gt; command to add include directories to individual targets and optionally propagate/export them to dependents.</p><h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>target_include_directories()</b> &lt;#command:target_include_directories&gt;</dd>
</dl><h3>include_external_msproject</h3>
<p>Include an external Microsoft project file in the solution file produced by Visual Studio Generators &lt;#visual-studio-generators&gt;. Ignored on other generators.</p> 
<pre>include_external_msproject(projectname location
                           [TYPE projectTypeGUID]
                           [GUID projectGUID]
                           [PLATFORM platformName]
                           dep1 dep2 ...)
</pre>
<p>Includes an external Microsoft project in the generated solution file. This will create a target named <b>[projectname]</b>. This can be used in the <b>add_dependencies()</b> &lt;#command:add_dependencies&gt; command to make things depend on the external project.</p>
<p><b>TYPE</b>, <b>GUID</b> and <b>PLATFORM</b> are optional parameters that allow one to specify the type of project, id (<b>GUID</b>) of the project and the name of the target platform. This is useful for projects requiring values other than the default (e.g. WIX projects).</p>
<p>Added in version 3.9: If the imported project has different configuration names than the current project, set the <b>MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;</b> &lt;#prop_tgt:MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;&gt; target property to specify the mapping.</p>
 <h3>include_regular_expression</h3>
<p>Set the regular expression used for dependency checking.</p> 
<pre>include_regular_expression(regex_match [regex_complain])
</pre>
<p>Sets the regular expressions used in dependency checking. Only files matching <b>regex_match</b> will be traced as dependencies. Only files matching <b>regex_complain</b> will generate warnings if they cannot be found (standard header paths are not searched).</p>
<p>The default for <b>regex_match</b> is <b>&quot;^.*$&quot;</b> (match everything). The default for <b>regex_complain</b> is <b>&quot;^$&quot;</b> (match empty string only).</p> <h3>install</h3>
<p>Specify rules to run at install time.</p> <h3>Synopsis</h3> 
<pre>install(TARGETS &lt;target&gt;... [...])
install(IMPORTED_RUNTIME_ARTIFACTS &lt;target&gt;... [...])
install({FILES | PROGRAMS} &lt;file&gt;... [...])
install(DIRECTORY &lt;dir&gt;... [...])
install(SCRIPT &lt;file&gt; [...])
install(CODE &lt;code&gt; [...])
install(EXPORT &lt;export-name&gt; [...])
install(PACKAGE_INFO &lt;package-name&gt; [...])
install(RUNTIME_DEPENDENCY_SET &lt;set-name&gt; [...])
install(SBOM &lt;sbom-name&gt; [...])
</pre>
<h3>Introduction</h3>
<p>This command generates installation rules for a project. Install rules specified by calls to the <b>install()</b> command within a source directory are executed in order during installation.</p>
<p>Changed in version 3.14: Install rules in subdirectories added by calls to the <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; command are interleaved with those in the parent directory to run in the order declared (see policy <b>CMP0082</b> &lt;#policy:CMP0082&gt;).</p>

<p>Changed in version 3.22: The environment variable <b>CMAKE_INSTALL_MODE</b> &lt;#envvar:CMAKE_INSTALL_MODE&gt; can override the default copying behavior of <b>install()</b>.</p>

<p>Changed in version 3.31: Projects can enable <b>INSTALL_PARALLEL</b> &lt;#prop_gbl:INSTALL_PARALLEL&gt; to enable a parallel installation. When using the parallel install, subdirectories added by calls to the <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; command are installed independently and the order that install rules added in different subdirectories will run is not guaranteed.</p>
 <h3>Common Options</h3>
<p>There are multiple signatures for this command. Some of them define installation options for files and targets. Options common to multiple signatures are covered here but they are valid only for signatures that specify them. The common options are:</p> <dl> 
<dt><b><b>DESTINATION &lt;dir&gt;</b></b></dt> 
<dd>Specify the directory on disk to which a file will be installed. <b>&lt;dir&gt;</b> should be a relative path. An absolute path is allowed, but not recommended. <p>When a relative path is given, it is interpreted relative to the value of the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; variable. The prefix can be relocated at install time using the <b>DESTDIR</b> mechanism explained in the <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt; variable documentation.</p> <p>As absolute paths do not work with the <b>cmake --install</b> command's <b>--prefix</b> &lt;#cmdoption-cmake--install-0&gt; option, or with the <b>cpack</b> &lt;#manual:<a href="/docs/linux/man/1-cpack/">cpack</a>(1)&gt; installer generators, it is strongly recommended to use relative paths throughout for best support by package maintainers. In particular, there is no need to make paths absolute by prepending <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;; this prefix is used by default if the DESTINATION is a relative path.</p> <p>If an absolute path (with a leading slash or drive letter) is given it is used verbatim.</p> <p>Changed in version 3.31: <b>&lt;dir&gt;</b> will be normalized according to the same normalization rules &lt;#normalization&gt; as the <b>cmake_path()</b> &lt;#command:cmake_path&gt; command.</p>  </dd> 
<dt><b><b>PERMISSIONS &lt;permission&gt;...</b></b></dt> 
<dd>Specify permissions for installed files. Valid permissions are <b>OWNER_READ</b>, <b>OWNER_WRITE</b>, <b>OWNER_EXECUTE</b>, <b>GROUP_READ</b>, <b>GROUP_WRITE</b>, <b>GROUP_EXECUTE</b>, <b>WORLD_READ</b>, <b>WORLD_WRITE</b>, <b>WORLD_EXECUTE</b>, <b>SETUID</b>, and <b>SETGID</b>. Permissions that do not make sense on certain platforms are ignored on those platforms. <p>If this option is used multiple times in a single call, its list of permissions accumulates. If an <b>install(TARGETS)</b> call uses &lt;artifact-kind&gt; arguments, a separate list of permissions is accumulated for each kind of artifact.</p> </dd> 
<dt><b><b>CONFIGURATIONS &lt;config&gt;...</b></b></dt> 
<dd>Specify a list of build configurations for which the install rule applies (Debug, Release, etc.). <p>If this option is used multiple times in a single call, its list of configurations accumulates. If an <b>install(TARGETS)</b> call uses &lt;artifact-kind&gt; arguments, a separate list of configurations is accumulated for each kind of artifact.</p> </dd> 
<dt><b><b>COMPONENT &lt;component&gt;</b></b></dt> 
<dd>Specify an installation component name with which the install rule is associated, such as <b>Runtime</b> or <b>Development</b>. During component-specific installation only install rules associated with the given component name will be executed. During a full installation all components are installed unless marked with <b>EXCLUDE_FROM_ALL</b>. If <b>COMPONENT</b> is not provided a default component &quot;Unspecified&quot; is created. The default component name may be controlled with the <b>CMAKE_INSTALL_DEFAULT_COMPONENT_NAME</b> &lt;#variable:CMAKE_INSTALL_DEFAULT_COMPONENT_NAME&gt; variable. <p>Installation components can be then used by the <b>cmake --install</b> command's <b>--component</b> &lt;#cmdoption-cmake-install-component&gt; option and the <b>CPackComponent</b> &lt;#module:CPackComponent&gt; module. Global target <b>list_install_components</b> lists all available components.</p> </dd> 
<dt><b><b>EXCLUDE_FROM_ALL</b></b></dt> 
<dd>Added in version 3.6.  <p>Specify that the file is excluded from a full installation and only installed as part of a component-specific installation</p> </dd> 
<dt><b><b>OPTIONAL</b></b></dt> 
<dd>Specify that it is not an error if the file to be installed does not exist.</dd>
</dl><p>Added in version 3.1: Command signatures that install files may print messages during installation. Use the <b>CMAKE_INSTALL_MESSAGE</b> &lt;#variable:CMAKE_INSTALL_MESSAGE&gt; variable to control which messages are printed.</p>

<p>Added in version 3.11: Many of the <b>install()</b> variants implicitly create the directories containing the installed files. If <b>CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS</b> &lt;#variable:CMAKE_INSTALL_DEFAULT_DIRECTORY_PERMISSIONS&gt; is set, these directories will be created with the permissions specified. Otherwise, they will be created according to the uname rules on Unix-like platforms. Windows platforms are unaffected.</p>
 <h3>Signatures</h3> <dl> 
<dt><b>install(TARGETS &lt;target&gt;... [...])</b></dt> 
<dd>Install target Output Artifacts &lt;#output-artifacts&gt; and associated files:</dd>
</dl> 
<pre>install(TARGETS &lt;target&gt;... [EXPORT &lt;export-name&gt;]
        [RUNTIME_DEPENDENCIES &lt;arg&gt;...|RUNTIME_DEPENDENCY_SET &lt;set-name&gt;]
        [&lt;artifact-option&gt;...]
        [&lt;artifact-kind&gt; &lt;artifact-option&gt;...]...
        [INCLUDES DESTINATION [&lt;dir&gt; ...]]
        )
</pre>
<p>where <b>&lt;artifact-option&gt;...</b> group may contain:</p> 
<pre>[DESTINATION &lt;dir&gt;]
[PERMISSIONS &lt;permission&gt;...]
[CONFIGURATIONS &lt;config&gt;...]
[COMPONENT &lt;component&gt;]
[NAMELINK_COMPONENT &lt;component&gt;]
[OPTIONAL] [EXCLUDE_FROM_ALL]
[NAMELINK_ONLY|NAMELINK_SKIP]
</pre>
<p>The first <b>&lt;artifact-option&gt;...</b> group applies to target Output Artifacts &lt;#output-artifacts&gt; that do not have a dedicated group specified later in the same call.</p>
<p>Each <b>&lt;artifact-kind&gt; &lt;artifact-option&gt;...</b> group applies to Output Artifacts &lt;#output-artifacts&gt; of the specified artifact kind:</p> <dl> 
<dt><b><b>ARCHIVE</b></b></dt> 
<dd>Target artifacts of this kind include:</dd>
</dl> <ul> <li><i>Static libraries</i> (except on macOS when marked as <b>FRAMEWORK</b>, see below);</li> <li><i>DLL import libraries</i> (on all Windows-based systems including Cygwin; they have extension <b>.lib</b>, in contrast to the <b>.dll</b> libraries that go to <b>RUNTIME</b>);</li> <li>On AIX, the <i>linker import file</i> created for executables with <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; enabled.</li> <li>On macOS, the <i>linker import file</i> created for shared libraries with <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; enabled (except when marked as <b>FRAMEWORK</b>, see below).</li>
</ul>
<dl> 
<dt><b><b>LIBRARY</b></b></dt> 
<dd>Target artifacts of this kind include:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>Shared libraries</i>, except</dd>
</dl> <ul> <li>DLLs (these go to <b>RUNTIME</b>, see below),</li> <li>on macOS when marked as <b>FRAMEWORK</b> (see below).</li>
</ul>
<dl> 
<dt><b><b>RUNTIME</b></b></dt> 
<dd>Target artifacts of this kind include:</dd>
</dl> <ul> <li><i>Executables</i> (except on macOS when marked as <b>MACOSX_BUNDLE</b>, see <b>BUNDLE</b> below);</li> <li>DLLs (on all Windows-based systems including Cygwin; note that the accompanying import libraries are of kind <b>ARCHIVE</b>).</li>
</ul>
<dl> 
<dt><b><b>OBJECTS</b></b></dt> 
<dd>Added in version 3.9.  <p>Object files associated with <i>object libraries</i>.</p> </dd> 
<dt><b><b>FRAMEWORK</b></b></dt> 
<dd>Both static and shared libraries marked with the <b>FRAMEWORK</b> property are treated as <b>FRAMEWORK</b> targets on macOS.</dd> 
<dt><b><b>BUNDLE</b></b></dt> 
<dd>Executables marked with the <b>MACOSX_BUNDLE</b> &lt;#prop_tgt:MACOSX_BUNDLE&gt; property are treated as <b>BUNDLE</b> targets on macOS.</dd> 
<dt><b><b>PUBLIC_HEADER</b></b></dt> 
<dd>Any <b>PUBLIC_HEADER</b> &lt;#prop_tgt:PUBLIC_HEADER&gt; files associated with a library are installed in the destination specified by the <b>PUBLIC_HEADER</b> argument on non-Apple platforms. Rules defined by this argument are ignored for <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; libraries on Apple platforms because the associated files are installed into the appropriate locations inside the framework folder. See <b>PUBLIC_HEADER</b> &lt;#prop_tgt:PUBLIC_HEADER&gt; for details.</dd> 
<dt><b><b>PRIVATE_HEADER</b></b></dt> 
<dd>Similar to <b>PUBLIC_HEADER</b>, but for <b>PRIVATE_HEADER</b> files. See <b>PRIVATE_HEADER</b> &lt;#prop_tgt:PRIVATE_HEADER&gt; for details.</dd> 
<dt><b><b>RESOURCE</b></b></dt> 
<dd>Similar to <b>PUBLIC_HEADER</b> and <b>PRIVATE_HEADER</b>, but for <b>RESOURCE</b> files. See <b>RESOURCE</b> &lt;#prop_tgt:RESOURCE&gt; for details.</dd> 
<dt><b><b>FILE_SET &lt;set-name&gt;</b></b></dt> 
<dd>Added in version 3.23.  <p>File sets are defined by the <b>target_sources(FILE_SET)</b> &lt;#command:target_sources&gt; command. If the file set <b>&lt;set-name&gt;</b> exists and is <b>PUBLIC</b> or <b>INTERFACE</b>, any files in the set are installed under the destination (see below). The directory structure relative to the file set's base directories is preserved. For example, a file added to the file set as <b>/blah/include/myproj/here.h</b> with a base directory <b>/blah/include</b> would be installed to <b>myproj/here.h</b> below the destination.</p> </dd> 
<dt><b><b>CXX_MODULES_BMI</b></b></dt> 
<dd>Added in version 3.28.  <p>Any module files from C++ modules from <b>PUBLIC</b> sources in a file set of type <b>CXX_MODULES</b> will be installed to the given <b>DESTINATION</b>. All modules are placed directly in the destination as no directory structure is derived from the names of the modules. An empty <b>DESTINATION</b> may be used to suppress installing these files (for use in generic code).</p> </dd>
</dl>
<p>For regular executables, static libraries and shared libraries, the <b>DESTINATION</b> argument is not required. For these target types, when <b>DESTINATION</b> is omitted, a default destination will be taken from the appropriate variable from <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt;, or set to a built-in default value if that variable is not defined. The same is true for file sets, and the public and private headers associated with the installed targets through the <b>PUBLIC_HEADER</b> &lt;#prop_tgt:PUBLIC_HEADER&gt; and <b>PRIVATE_HEADER</b> &lt;#prop_tgt:PRIVATE_HEADER&gt; target properties. A destination must always be provided for module libraries, Apple bundles and frameworks. A destination can be omitted for interface and object libraries, but they are handled differently (see the discussion of this topic toward the end of this section).</p>
<p>For shared libraries on DLL platforms, if neither <b>RUNTIME</b> nor <b>ARCHIVE</b> destinations are specified, both the <b>RUNTIME</b> and <b>ARCHIVE</b> components are installed to their default destinations. If either a <b>RUNTIME</b> or <b>ARCHIVE</b> destination is specified, the component is installed to that destination, and the other component is not installed. If both <b>RUNTIME</b> and <b>ARCHIVE</b> destinations are specified, then both components are installed to their respective destinations.</p>
<p>The following table shows the target types with their associated variables and built-in defaults that apply when no destination is given:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Target Type</td> <td style="border-right-style: solid;">GNUInstallDirs Variable</td> <td>Built-In Default</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>RUNTIME</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_BINDIR}</b></td> <td><b>bin</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LIBRARY</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LIBDIR}</b></td> <td><b>lib</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ARCHIVE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LIBDIR}</b></td> <td><b>lib</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>PRIVATE_HEADER</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_INCLUDEDIR}</b></td> <td><b>include</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>PUBLIC_HEADER</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_INCLUDEDIR}</b></td> <td><b>include</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>FILE_SET</b> (type <b>HEADERS</b>)</td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_INCLUDEDIR}</b></td> <td><b>include</b></td> </tr>
</table>
<p>Projects wishing to follow the common practice of installing headers into a project-specific subdirectory may prefer using file sets with appropriate paths and base directories. Otherwise, they must provide a <b>DESTINATION</b> instead of being able to rely on the above (see next example below).</p>
<p>To make packages compliant with distribution filesystem layout policies, if projects must specify a <b>DESTINATION</b>, it is strongly recommended that they use a path that begins with the appropriate relative <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt; variable. This allows package maintainers to control the install destination by setting the appropriate cache variables. The following example shows a static library being installed to the default destination provided by <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt;, but with its headers installed to a project-specific subdirectory without using file sets:</p> 
<pre>add_library(mylib STATIC ...)
set_target_properties(mylib PROPERTIES PUBLIC_HEADER mylib.h)
include(GNUInstallDirs)
install(TARGETS mylib
        PUBLIC_HEADER
          DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}/myproj
)
</pre>
<p>In addition to the common options listed above, each target can accept the following additional arguments:</p> <dl> 
<dt><b><b>NAMELINK_COMPONENT</b></b></dt> 
<dd>Added in version 3.12.  <p>On some platforms a versioned shared library has a symbolic link such as:</p> </dd>
</dl> 
<pre>lib&lt;name&gt;.so -&gt; lib&lt;name&gt;.so.1
</pre>
<p>where <b>lib&lt;name&gt;.so.1</b> is the soname of the library and <b>lib&lt;name&gt;.so</b> is a &quot;namelink&quot; allowing linkers to find the library when given <b>-l&lt;name&gt;</b>. The <b>NAMELINK_COMPONENT</b> option is similar to the <b>COMPONENT</b> option, but it changes the installation component of a shared library namelink if one is generated. If not specified, this defaults to the value of <b>COMPONENT</b>. It is an error to use this parameter outside of a <b>LIBRARY</b> block.</p>
<p>Changed in version 3.27: This parameter is also usable for an <b>ARCHIVE</b> block to manage the linker import file created, on macOS, for shared libraries with <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; enabled.</p>

<p>See the Example: Install Targets with Per-Artifact Components for an example using <b>NAMELINK_COMPONENT</b>.</p>
<p>This option is typically used for package managers that have separate runtime and development packages. For example, on Debian systems, the library is expected to be in the runtime package, and the headers and namelink are expected to be in the development package.</p>
<p>See the <b>VERSION</b> &lt;#prop_tgt:VERSION&gt; and <b>SOVERSION</b> &lt;#prop_tgt:SOVERSION&gt; target properties for details on creating versioned shared libraries.</p>
<dl> 
<dt><b><b>NAMELINK_ONLY</b></b></dt> 
<dd>This option causes the installation of only the namelink when a library target is installed. On platforms where versioned shared libraries do not have namelinks or when a library is not versioned, the <b>NAMELINK_ONLY</b> option installs nothing. It is an error to use this parameter outside of a <b>LIBRARY</b> block. <p>Changed in version 3.27: This parameter is also usable for an <b>ARCHIVE</b> block to manage the linker import file created, on macOS, for shared libraries with <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; enabled.</p>  <p>When <b>NAMELINK_ONLY</b> is given, either <b>NAMELINK_COMPONENT</b> or <b>COMPONENT</b> may be used to specify the installation component of the namelink, but <b>COMPONENT</b> should generally be preferred.</p> </dd> 
<dt><b><b>NAMELINK_SKIP</b></b></dt> 
<dd>Similar to <b>NAMELINK_ONLY</b>, but it has the opposite effect: it causes the installation of library files other than the namelink when a library target is installed. When neither <b>NAMELINK_ONLY</b> or <b>NAMELINK_SKIP</b> are given, both portions are installed. On platforms where versioned shared libraries do not have symlinks or when a library is not versioned, <b>NAMELINK_SKIP</b> installs the library. It is an error to use this parameter outside of a <b>LIBRARY</b> block. <p>Changed in version 3.27: This parameter is also usable for an <b>ARCHIVE</b> block to manage the linker import file created, on macOS, for shared libraries with <b>ENABLE_EXPORTS</b> &lt;#prop_tgt:ENABLE_EXPORTS&gt; enabled.</p>  <p>If <b>NAMELINK_SKIP</b> is specified, <b>NAMELINK_COMPONENT</b> has no effect. It is not recommended to use <b>NAMELINK_SKIP</b> in conjunction with <b>NAMELINK_COMPONENT</b>.</p> </dd>
</dl>
<p>The <b>install(TARGETS)</b> command can also accept the following options at the top level:</p> <dl> 
<dt><b><b>EXPORT</b></b></dt> 
<dd>This option associates the installed target files with an export called <b>&lt;export-name&gt;</b>. It must appear before any target options. To actually install the export file itself, call <b>install(EXPORT)</b>, documented below. See documentation of the <b>EXPORT_NAME</b> &lt;#prop_tgt:EXPORT_NAME&gt; target property to change the name of the exported target. <p>If <b>EXPORT</b> is used and the targets include <b>PUBLIC</b> or <b>INTERFACE</b> file sets, all of them must be specified with <b>FILE_SET</b> arguments. All <b>PUBLIC</b> or <b>INTERFACE</b> file sets associated with a target are included in the export.</p> </dd> 
<dt><b><b>INCLUDES DESTINATION</b></b></dt> 
<dd>This option specifies a list of directories which will be added to the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; target property of the <b>&lt;targets&gt;</b> when exported by the <b>install(EXPORT)</b> command. If a relative path is specified, it is treated as relative to the <b>$&lt;INSTALL_PREFIX&gt;</b> &lt;#genex:INSTALL_PREFIX&gt;. <p>Unlike other <b>DESTINATION</b> arguments for the various <b>install()</b> subcommands, paths given after <b>INCLUDES DESTINATION</b> are used as given. They are not normalized, nor assumed to be normalized, although it is recommended that they are given in normalized form (see Normalization &lt;#normalization&gt;).</p> </dd> 
<dt><b><b>RUNTIME_DEPENDENCY_SET &lt;set-name&gt;</b></b></dt> 
<dd>Added in version 3.21.  <p>This option causes all runtime dependencies of installed executable, shared library, and module targets to be added to the specified runtime dependency set. This set can then be installed with an <b>install(RUNTIME_DEPENDENCY_SET)</b> command.</p> <p>This keyword and the <b>RUNTIME_DEPENDENCIES</b> keyword are mutually exclusive.</p> </dd> 
<dt><b><b>RUNTIME_DEPENDENCIES &lt;arg&gt;...</b></b></dt> 
<dd>Added in version 3.21.  <p>This option causes all runtime dependencies of installed executable, shared library, and module targets to be installed along with the targets themselves. The <b>RUNTIME</b>, <b>LIBRARY</b>, <b>FRAMEWORK</b>, and generic arguments are used to determine the properties (<b>DESTINATION</b>, <b>COMPONENT</b>, etc.) of the installation of these dependencies.</p> <p><b>RUNTIME_DEPENDENCIES</b> is semantically equivalent to the following pair of calls:</p> </dd>
</dl> 
<pre>install(TARGETS ... RUNTIME_DEPENDENCY_SET &lt;set-name&gt;)
install(RUNTIME_DEPENDENCY_SET &lt;set-name&gt; &lt;arg&gt;...)
</pre>
<p>where <b>&lt;set-name&gt;</b> will be a randomly generated set name. <b>&lt;arg&gt;...</b> may include any of the following keywords supported by the <b>install(RUNTIME_DEPENDENCY_SET)</b> command:</p> <ul> <li><b>DIRECTORIES</b></li> <li><b>PRE_INCLUDE_REGEXES</b></li> <li><b>PRE_EXCLUDE_REGEXES</b></li> <li><b>POST_INCLUDE_REGEXES</b></li> <li><b>POST_EXCLUDE_REGEXES</b></li> <li><b>POST_INCLUDE_FILES</b></li> <li><b>POST_EXCLUDE_FILES</b></li>
</ul>
<p>The <b>RUNTIME_DEPENDENCIES</b> and <b>RUNTIME_DEPENDENCY_SET</b> keywords are mutually exclusive.</p>
<p>Interface Libraries &lt;#interface-libraries&gt; may be listed among the targets to install. They install no artifacts but will be included in an associated <b>EXPORT</b>. If Object Libraries &lt;#object-libraries&gt; are listed but given no destination for their object files, they will be exported as Interface Libraries &lt;#interface-libraries&gt;. This is sufficient to satisfy transitive usage requirements of other targets that link to the object libraries in their implementation.</p>
<p>Installing a target with the <b>EXCLUDE_FROM_ALL</b> &lt;#prop_tgt:EXCLUDE_FROM_ALL&gt; target property set to <b>TRUE</b> has undefined behavior.</p>
<p>Added in version 3.3: An install destination given as a <b>DESTINATION</b> argument may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions.</p>

<p>Added in version 3.13: <b>install(TARGETS)</b> can install targets that were created in other directories. When using such cross-directory install rules, running <b>make install</b> (or similar) from a subdirectory will not guarantee that targets from other directories are up-to-date. You can use <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; or <b>add_dependencies()</b> &lt;#command:add_dependencies&gt; to ensure that such out-of-directory targets are built before the subdirectory-specific install rules are run.</p>
<dl> 
<dt><b>install(IMPORTED_RUNTIME_ARTIFACTS &lt;target&gt;... [...])</b></dt> 
<dd>Added in version 3.21.  <p>Install runtime artifacts of imported targets:</p> </dd>
</dl> 
<pre>install(IMPORTED_RUNTIME_ARTIFACTS &lt;target&gt;...
        [RUNTIME_DEPENDENCY_SET &lt;set-name&gt;]
        [[LIBRARY|RUNTIME|FRAMEWORK|BUNDLE]
         [DESTINATION &lt;dir&gt;]
         [PERMISSIONS &lt;permission&gt;...]
         [CONFIGURATIONS &lt;config&gt;...]
         [COMPONENT &lt;component&gt;]
         [OPTIONAL] [EXCLUDE_FROM_ALL]
        ]...
        )
</pre>
<p>The <b>IMPORTED_RUNTIME_ARTIFACTS</b> form specifies rules for installing the runtime artifacts of imported targets. Projects may do this if they want to bundle outside executables or modules inside their installation. The <b>LIBRARY</b>, <b>RUNTIME</b>, <b>FRAMEWORK</b>, and <b>BUNDLE</b> arguments have the same semantics that they do in the TARGETS mode. Only the runtime artifacts of imported targets are installed (except in the case of <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; libraries, <b>MACOSX_BUNDLE</b> &lt;#prop_tgt:MACOSX_BUNDLE&gt; executables, and <b>BUNDLE</b> &lt;#prop_tgt:BUNDLE&gt; CFBundles.) For example, headers and import libraries associated with DLLs are not installed. In the case of <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; libraries, <b>MACOSX_BUNDLE</b> &lt;#prop_tgt:MACOSX_BUNDLE&gt; executables, and <b>BUNDLE</b> &lt;#prop_tgt:BUNDLE&gt; CFBundles, the entire directory is installed.</p>
<p>The <b>RUNTIME_DEPENDENCY_SET</b> option causes the runtime artifacts of the imported executable, shared library, and module library <b>targets</b> to be added to the <b>&lt;set-name&gt;</b> runtime dependency set. This set can then be installed with an <b>install(RUNTIME_DEPENDENCY_SET)</b> command.</p><dl> 
<dt><b>install(FILES &lt;file&gt;... [...])</b></dt> 
 
<dt><b>install(PROGRAMS &lt;program&gt;... [...])</b></dt> 
<dd> <p><b>Note:</b></p> </dd>
</dl> <p>If installing header files, consider using file sets defined by <b>target_sources(FILE_SET)</b> &lt;#command:target_sources&gt; instead. File sets associate headers with a target and they install as part of the target.</p><p>Install files or programs:</p> 
<pre>install(&lt;FILES|PROGRAMS&gt; &lt;file&gt;...
        TYPE &lt;type&gt; | DESTINATION &lt;dir&gt;
        [PERMISSIONS &lt;permission&gt;...]
        [CONFIGURATIONS &lt;config&gt;...]
        [COMPONENT &lt;component&gt;]
        [RENAME &lt;name&gt;] [OPTIONAL] [EXCLUDE_FROM_ALL])
</pre>
<p>The <b>FILES</b> form specifies rules for installing files for a project. File names given as relative paths are interpreted with respect to the current source directory. Files installed by this form are by default given permissions <b>OWNER_WRITE</b>, <b>OWNER_READ</b>, <b>GROUP_READ</b>, and <b>WORLD_READ</b> if no <b>PERMISSIONS</b> argument is given.</p>
<p>The <b>PROGRAMS</b> form is identical to the <b>FILES</b> form except that the default permissions for the installed file also include <b>OWNER_EXECUTE</b>, <b>GROUP_EXECUTE</b>, and <b>WORLD_EXECUTE</b>. This form is intended to install programs that are not targets, such as shell scripts. Use the <b>TARGETS</b> form to install targets built within the project.</p>
<p>The list of files given to <b>FILES</b> or <b>PROGRAMS</b> may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. However, if any item begins in a generator expression it must evaluate to a full path.</p>
<p>The optional <b>RENAME &lt;name&gt;</b> argument is used to specify a name for the installed file that is different from the original file name. Renaming is allowed only when a single file is installed by the command.</p>
<p>Either a <b>TYPE</b> or a <b>DESTINATION</b> must be provided, but not both. A <b>TYPE</b> argument specifies the generic file type of the files being installed. A destination will then be set automatically by taking the corresponding variable from <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt;, or by using a built-in default if that variable is not defined. See the table below for the supported file types and their corresponding variables and built-in defaults. Projects can provide a <b>DESTINATION</b> argument instead of a file type if they wish to explicitly define the install destination.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TYPE</b> Argument</td> <td style="border-right-style: solid;">GNUInstallDirs Variable</td> <td>Built-In Default</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BIN</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_BINDIR}</b></td> <td><b>bin</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SBIN</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_SBINDIR}</b></td> <td><b>sbin</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LIB</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LIBDIR}</b></td> <td><b>lib</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>INCLUDE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_INCLUDEDIR}</b></td> <td><b>include</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SYSCONF</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_SYSCONFDIR}</b></td> <td><b>etc</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SHAREDSTATE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_SHARESTATEDIR}</b></td> <td><b>com</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LOCALSTATE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LOCALSTATEDIR}</b></td> <td><b>var</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>RUNSTATE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_RUNSTATEDIR}</b></td> <td><b>&lt;LOCALSTATE dir&gt;/run</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DATA</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_DATADIR}</b></td> <td><b>&lt;DATAROOT dir&gt;</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>INFO</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_INFODIR}</b></td> <td><b>&lt;DATAROOT dir&gt;/info</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LOCALE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LOCALEDIR}</b></td> <td><b>&lt;DATAROOT dir&gt;/locale</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MAN</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_MANDIR}</b></td> <td><b>&lt;DATAROOT dir&gt;/man</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DOC</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_DOCDIR}</b></td> <td><b>&lt;DATAROOT dir&gt;/doc</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>LIBEXEC</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LIBEXECDIR}</b></td> <td><b>libexec</b></td> </tr>
</table>
<p>Projects wishing to follow the common practice of installing headers into a project-specific subdirectory will need to provide a destination rather than rely on the above. Using file sets for headers instead of <b>install(FILES)</b> would be even better (see <b>target_sources(FILE_SET)</b> &lt;#command:target_sources&gt;).</p>
<p>Note that some of the types' built-in defaults use the <b>DATAROOT</b> directory as a prefix. The <b>DATAROOT</b> prefix is calculated similarly to the types, with <b>CMAKE_INSTALL_DATAROOTDIR</b> as the variable and <b>share</b> as the built-in default. You cannot use <b>DATAROOT</b> as a <b>TYPE</b> parameter; please use <b>DATA</b> instead.</p>
<p>To make packages compliant with distribution filesystem layout policies, if projects must specify a <b>DESTINATION</b>, it is strongly recommended that they use a path that begins with the appropriate relative <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt; variable. This allows package maintainers to control the install destination by setting the appropriate cache variables. The following example shows how to follow this advice while installing an image to a project-specific documentation subdirectory:</p> 
<pre>include(GNUInstallDirs)
install(FILES logo.png
        DESTINATION ${CMAKE_INSTALL_DOCDIR}/myproj
)
</pre>
<p>Added in version 3.4: An install destination given as a <b>DESTINATION</b> argument may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions.</p>

<p>Added in version 3.20: An install rename given as a <b>RENAME</b> argument may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions.</p>

<p>Added in version 3.31: The <b>TYPE</b> argument now supports type <b>LIBEXEC</b>.</p>
<dl> 
<dt><b>install(DIRECTORY &lt;dir&gt;... [...])</b></dt> 
<dd> <p><b>Note:</b></p> </dd>
</dl> <p>To install a directory sub-tree of headers, consider using file sets defined by <b>target_sources(FILE_SET)</b> &lt;#command:target_sources&gt; instead. File sets not only preserve directory structure, they also associate headers with a target and install as part of the target.</p><p>Install the contents of one or more directories:</p> 
<pre>install(DIRECTORY &lt;dir&gt;...
        TYPE &lt;type&gt; | DESTINATION &lt;dir&gt;
        [FILE_PERMISSIONS &lt;permission&gt;...]
        [DIRECTORY_PERMISSIONS &lt;permission&gt;...]
        [USE_SOURCE_PERMISSIONS] [OPTIONAL] [MESSAGE_NEVER]
        [CONFIGURATIONS &lt;config&gt;...]
        [COMPONENT &lt;component&gt;] [EXCLUDE_FROM_ALL]
        [FILES_MATCHING]
        [&lt;match-rule&gt; &lt;match-option&gt;...]...
        )
</pre>
<p>The <b>DIRECTORY</b> form installs contents of one or more directories to a given destination. The directory structure is copied verbatim to the destination.</p>
<p>Either a <b>TYPE</b> or a <b>DESTINATION</b> must be provided, but not both. If no permissions is given, files will be given the default permissions specified in the FILES form of the command, and the directories will be given the default permissions specified in the PROGRAMS form of the command.</p>
<p>The options are:</p> <dl> 
<dt><b><b>&lt;dir&gt;...</b></b></dt> 
<dd>The list of directories to be installed. <p>The last component of each directory name is appended to the destination directory but a trailing slash may be used to avoid this because it leaves the last component empty. Directory names given as relative paths are interpreted with respect to the current source directory. If no input directory names are given the destination directory will be created but nothing will be installed into it.</p> <p>Added in version 3.5: The source <b>&lt;dir&gt;...</b> list may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions.</p>  </dd> 
<dt><b><b>TYPE &lt;type&gt;</b></b></dt> 
<dd>Specifies the generic file type of the files within the listed directories being installed. A destination will then be set automatically by taking the corresponding variable from <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt;, or by using a built-in default if that variable is not defined. See the table below for the supported file types and their corresponding variables and built-in defaults. Projects can provide a <b>DESTINATION</b> argument instead of a file type if they wish to explicitly define the install destination. <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TYPE</b> Argument</td> <td style="border-right-style: solid;">GNUInstallDirs Variable</td> <td>Built-In Default</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BIN</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_BINDIR}</b></td> <td><b>bin</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SBIN</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_SBINDIR}</b></td> <td><b>sbin</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LIB</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LIBDIR}</b></td> <td><b>lib</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>INCLUDE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_INCLUDEDIR}</b></td> <td><b>include</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SYSCONF</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_SYSCONFDIR}</b></td> <td><b>etc</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SHAREDSTATE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_SHARESTATEDIR}</b></td> <td><b>com</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LOCALSTATE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LOCALSTATEDIR}</b></td> <td><b>var</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>RUNSTATE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_RUNSTATEDIR}</b></td> <td><b>&lt;LOCALSTATE dir&gt;/run</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DATA</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_DATADIR}</b></td> <td><b>&lt;DATAROOT dir&gt;</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>INFO</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_INFODIR}</b></td> <td><b>&lt;DATAROOT dir&gt;/info</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LOCALE</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LOCALEDIR}</b></td> <td><b>&lt;DATAROOT dir&gt;/locale</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>MAN</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_MANDIR}</b></td> <td><b>&lt;DATAROOT dir&gt;/man</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DOC</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_DOCDIR}</b></td> <td><b>&lt;DATAROOT dir&gt;/doc</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>LIBEXEC</b></td> <td style="border-right-style: solid;"><b>${CMAKE_INSTALL_LIBEXECDIR}</b></td> <td><b>libexec</b></td> </tr> </table> <p>Note that some of the types' built-in defaults use the <b>DATAROOT</b> directory as a prefix. The <b>DATAROOT</b> prefix is calculated similarly to the types, with <b>CMAKE_INSTALL_DATAROOTDIR</b> as the variable and <b>share</b> as the built-in default. You cannot use <b>DATAROOT</b> as a <b>TYPE</b> parameter; please use <b>DATA</b> instead.</p> <p>Added in version 3.31: The <b>LIBEXEC</b> type.</p>  </dd> 
<dt><b><b>DESTINATION &lt;dir&gt;</b></b></dt> 
<dd>The destination directory, as documented among the common options. <p>To make packages compliant with distribution filesystem layout policies, if projects must specify a <b>DESTINATION</b>, it is strongly recommended that they use a path that begins with the appropriate relative <b>GNUInstallDirs</b> &lt;#module:GNUInstallDirs&gt; variable. This allows package maintainers to control the install destination by setting the appropriate cache variables.</p> <p>Added in version 3.4: The destination <b>&lt;dir&gt;</b> may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions.</p>  </dd> 
<dt><b><b>FILE_PERMISSIONS &lt;permission&gt;...</b></b></dt> 
<dd>Specify permissions given to files in the destination, where the <b>&lt;permission&gt;</b> names are documented among the common options.</dd> 
<dt><b><b>DIRECTORY_PERMISSIONS &lt;permission&gt;...</b></b></dt> 
<dd>Specify permissions given to directories in the destination, where the <b>&lt;permission&gt;</b> names are documented among the common options.</dd> 
<dt><b><b>USE_SOURCE_PERMISSIONS</b></b></dt> 
<dd>If specified, and <b>FILE_PERMISSIONS</b> is not, file permissions will be copied from the source directory structure.</dd> 
<dt><b><b>MESSAGE_NEVER</b></b></dt> 
<dd>Added in version 3.1.  <p>Disable file installation status output.</p> </dd> 
<dt><b><b>FILES_MATCHING</b></b></dt> 
<dd>This option may be given before the first <b>&lt;match-rule&gt;</b> to disable installation of files (but not directories) not matched by any expression. For example, the code</dd>
</dl> 
<pre>install(DIRECTORY src/ DESTINATION doc/myproj
        FILES_MATCHING PATTERN &quot;*.png&quot;)
</pre>
<p>will extract and install images from a source tree.</p>
<dl> 
<dt><b><b>&lt;match-rule&gt; &lt;match-option&gt;...</b></b></dt> 
<dd>Installation of directories may be controlled with fine granularity using rules that match directories or files encountered within input directories. They may be used to apply certain options (see below) to a subset of the files and directories encountered. All files and directories are installed whether or not they are matched, unless the above <b>FILES_MATCHING</b> option is given. <p>The full path to each input file or directory, with forward slashes, may be matched by a <b>&lt;match-rule&gt;</b>:</p> </dd>
</dl> <dl> 
<dt><b><b>PATTERN &lt;pattern&gt;</b></b></dt> 
<dd>Match complete file names using a globbing pattern. The portion of the full path matching the pattern must occur at the end of the file name and be preceded by a slash (which is not part of the pattern).</dd> 
<dt><b><b>REGEX &lt;regex&gt;</b></b></dt> 
<dd>Match any portion of the full path of a file with a regular expression &lt;#regex-specification&gt;. One may use <b>/</b> and <b>$</b> to limit matching to the end of a path.</dd>
</dl>
<p>Each <b>&lt;match-rule&gt;</b> may be followed by <b>&lt;match-option&gt;</b> arguments. The match options apply to the files or directories matched by the rule. The match options are:</p> <dl> 
<dt><b><b>EXCLUDE</b></b></dt> 
<dd>Exclude the matched file or directory from installation.</dd> 
<dt><b><b>PERMISSIONS &lt;permission&gt;...</b></b></dt> 
<dd>Override the permissions setting for the matched file or directory.</dd>
</dl>
<p>For example, the code</p> 
<pre>install(DIRECTORY icons scripts/ DESTINATION share/myproj
        PATTERN &quot;CVS&quot; EXCLUDE
        PATTERN &quot;scripts/*&quot;
        PERMISSIONS OWNER_EXECUTE OWNER_WRITE OWNER_READ
                    GROUP_EXECUTE GROUP_READ)
</pre>
<p>will install the <b>icons</b> directory to <b>share/myproj/icons</b> and the <b>scripts</b> directory to <b>share/myproj</b>. The icons will get default file permissions, the scripts will be given specific permissions, and any <b>CVS</b> directories will be excluded.</p>
<dl> 
<dt><b>install(SCRIPT &lt;file&gt; [...])</b></dt> 
 
<dt><b>install(CODE &lt;code&gt; [...])</b></dt> 
<dd>Invoke CMake scripts or code during installation:</dd>
</dl> 
<pre>install([[SCRIPT &lt;file&gt;] [CODE &lt;code&gt;]]
        [ALL_COMPONENTS | COMPONENT &lt;component&gt;]
        [EXCLUDE_FROM_ALL])
</pre>
<p>The <b>SCRIPT</b> form will invoke the given CMake script files during installation. If the script file name is a relative path it will be interpreted with respect to the current source directory. The <b>CODE</b> form will invoke the given CMake code during installation. Code is specified as a single argument inside a double-quoted string. For example, the code</p> 
<pre>install(CODE &quot;message(\&quot;Sample install message.\&quot;)&quot;)
</pre>
<p>will print a message during installation.</p>
<p>Added in version 3.21: When the <b>ALL_COMPONENTS</b> option is given, the custom installation script code will be executed for every component of a component-specific installation. This option is mutually exclusive with the <b>COMPONENT</b> option.</p>

<p>Added in version 3.14: <b>&lt;file&gt;</b> or <b>&lt;code&gt;</b> may use &quot;generator expressions&quot; with the syntax <b>$&lt;...&gt;</b> (in the case of <b>&lt;file&gt;</b>, this refers to their use in the file name, not the file's contents). See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions.</p>
<dl> 
<dt><b>install(EXPORT &lt;export-name&gt; [...])</b></dt> 
<dd>Install a CMake file exporting targets for dependent projects:</dd>
</dl> 
<pre>install(EXPORT &lt;export-name&gt; DESTINATION &lt;dir&gt;
        [NAMESPACE &lt;namespace&gt;] [FILE &lt;name&gt;.cmake]
        [PERMISSIONS &lt;permission&gt;...]
        [CONFIGURATIONS &lt;config&gt;...]
        [CXX_MODULES_DIRECTORY &lt;directory&gt;]
        [EXPORT_LINK_INTERFACE_LIBRARIES]
        [COMPONENT &lt;component&gt;]
        [EXCLUDE_FROM_ALL]
        [EXPORT_PACKAGE_DEPENDENCIES])
install(EXPORT_ANDROID_MK &lt;export-name&gt; DESTINATION &lt;dir&gt; [...])
</pre>
<p>The <b>EXPORT</b> form generates and installs a CMake file containing code to import targets from the installation tree into another project. Target installations are associated with the export <b>&lt;export-name&gt;</b> using the <b>EXPORT</b> option of the <b>install(TARGETS)</b> signature documented above. The <b>NAMESPACE</b> option will prepend <b>&lt;namespace&gt;</b> to the target names as they are written to the import file. By default the generated file will be called <b>&lt;export-name&gt;.cmake</b> but the <b>FILE</b> option may be used to specify a different name. The value given to the <b>FILE</b> option must be a file name with the <b>.cmake</b> extension.</p>
<p>If a <b>CONFIGURATIONS</b> option is given then the file will only be installed when one of the named configurations is installed. Additionally, the generated import file will reference only the matching target configurations. See the <b>CMAKE_MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_MAP_IMPORTED_CONFIG_&lt;CONFIG&gt;&gt; variable to map configurations of dependent projects to the installed configurations. The <b>EXPORT_LINK_INTERFACE_LIBRARIES</b> keyword, if present, causes the contents of the properties matching <b>(IMPORTED_)?LINK_INTERFACE_LIBRARIES(_&lt;CONFIG&gt;)?</b> to be exported, when policy <b>CMP0022</b> &lt;#policy:CMP0022&gt; is <b>NEW</b>.</p>
<p><b>Note:</b></p> <p>The installed <b>&lt;export-name&gt;.cmake</b> file may come with additional per-configuration <b>&lt;export-name&gt;-*.cmake</b> files to be loaded by globbing. Do not use an export name that is the same as the package name in combination with installing a <b>&lt;package-name&gt;-config.cmake</b> file or the latter may be incorrectly matched by the glob and loaded.</p><p>When a <b>COMPONENT</b> option is given, the listed <b>&lt;component&gt;</b> implicitly depends on all components mentioned in the export set. The exported <b>&lt;name&gt;.cmake</b> file will require each of the exported components to be present in order for dependent projects to build properly. For example, a project may define components <b>Runtime</b> and <b>Development</b>, with shared libraries going into the <b>Runtime</b> component and static libraries and headers going into the <b>Development</b> component. The export set would also typically be part of the <b>Development</b> component, but it would export targets from both the <b>Runtime</b> and <b>Development</b> components. Therefore, the <b>Runtime</b> component would need to be installed if the <b>Development</b> component was installed, but not vice versa. If the <b>Development</b> component was installed without the <b>Runtime</b> component, dependent projects that try to link against it would have build errors. Package managers, such as APT and RPM, typically handle this by listing the <b>Runtime</b> component as a dependency of the <b>Development</b> component in the package metadata, ensuring that the library is always installed if the headers and CMake export file are present.</p>
<p>Added in version 3.7: In addition to cmake language files, the <b>EXPORT_ANDROID_MK</b> mode may be used to specify an export to the android ndk build system. This mode accepts the same options as the normal export mode. The Android NDK supports the use of prebuilt libraries, both static and shared. This allows cmake to build the libraries of a project and make them available to an ndk build system complete with transitive dependencies, include flags and defines required to use the libraries.</p>
 <dl> 
<dt><b><b>CXX_MODULES_DIRECTORY</b></b></dt> 
<dd>Added in version 3.28.  <p>Specify a subdirectory to store C++ module information for targets in the export set. This directory will be populated with files which add the necessary target property information to the relevant targets. Note that without this information, none of the C++ modules which are part of the targets in the export set will support being imported in consuming targets.</p> </dd> 
<dt><b><b>EXPORT_PACKAGE_DEPENDENCIES</b></b></dt> 
<dd> <p><b>Note:</b></p> </dd>
</dl> <p>Experimental. Gated by <b>CMAKE_EXPERIMENTAL_EXPORT_PACKAGE_DEPENDENCIES</b>.</p><p>Specify that <b>find_dependency()</b> &lt;#command:find_dependency&gt; calls should be exported. If this argument is specified, CMake examines all targets in the export set and gathers their <b>INTERFACE</b> link targets. If any such targets either were found with <b>find_package()</b> &lt;#command:find_package&gt; or have the <b>EXPORT_FIND_PACKAGE_NAME</b> &lt;#prop_tgt:EXPORT_FIND_PACKAGE_NAME&gt; property set, and such package dependency was not disabled by passing <b>ENABLED OFF</b> to <b>export(SETUP)</b> &lt;#setup&gt;, then a <b>find_dependency()</b> &lt;#command:find_dependency&gt; call is written with the target's corresponding package name, a <b>REQUIRED</b> argument, and any additional arguments specified by the <b>EXTRA_ARGS</b> argument of <b>export(SETUP)</b> &lt;#setup&gt;. Any package dependencies that were manually specified by passing <b>ENABLED ON</b> to <b>export(SETUP)</b> &lt;#setup&gt; are also added, even if the exported targets don't depend on any targets from them.</p>
<p>The <b>find_dependency()</b> &lt;#command:find_dependency&gt; calls are written in the following order:</p> <dl> 
<dt>1.</dt> 
<dd>Any package dependencies that were listed in <b>export(SETUP)</b> &lt;#setup&gt; are written in the order they were first specified, regardless of whether or not they contain <b>INTERFACE</b> dependencies of the exported targets.</dd> 
<dt>2.</dt> 
<dd>Any package dependencies that contain <b>INTERFACE</b> link dependencies of the exported targets and that were never specified in <b>export(SETUP)</b> &lt;#setup&gt; are written in the order they were first found.</dd>
</dl>
<p>The <b>EXPORT</b> form is useful to help outside projects use targets built and installed by the current project. For example, the code</p> 
<pre>install(TARGETS myexe EXPORT myproj DESTINATION bin)
install(EXPORT myproj NAMESPACE mp_ DESTINATION lib/myproj)
install(EXPORT_ANDROID_MK myproj DESTINATION share/ndk-modules)
</pre>
<p>will install the executable <b>myexe</b> to <b>&lt;prefix&gt;/bin</b> and code to import it in the file <b>&lt;prefix&gt;/lib/myproj/myproj.cmake</b> and <b>&lt;prefix&gt;/share/ndk-modules/Android.mk</b>. An outside project may load this file with the include command and reference the <b>myexe</b> executable from the installation tree using the imported target name <b>mp_myexe</b> as if the target were built in its own tree.</p><dl> 
<dt><b>install(PACKAGE_INFO &lt;package-name&gt; [...])</b></dt> 
<dd>Added in version 4.3.  <p>Installs a Common Package Specification &lt;https://cps-org.github.io/cps/&gt; (&quot;CPS&quot;) file exporting targets for dependent projects:</p> </dd>
</dl> 
<pre>install(PACKAGE_INFO &lt;package-name&gt; EXPORT &lt;export-name&gt;
        [PROJECT &lt;project-name&gt;|NO_PROJECT_METADATA]
        [APPENDIX &lt;appendix-name&gt;]
        [DESTINATION &lt;dir&gt;]
        [LOWER_CASE_FILE]
        [VERSION &lt;version&gt;
         [COMPAT_VERSION &lt;version&gt;]
         [VERSION_SCHEMA &lt;string&gt;]]
        [DEFAULT_TARGETS &lt;target&gt;...]
        [DEFAULT_CONFIGURATIONS &lt;config&gt;...]
        [LICENSE &lt;license-string&gt;]
        [DEFAULT_LICENSE &lt;license-string&gt;]
        [DESCRIPTION &lt;description-string&gt;]
        [HOMEPAGE_URL &lt;url-string&gt;]
        [PERMISSIONS &lt;permission&gt;...]
        [CONFIGURATIONS &lt;config&gt;...]
        [CXX_MODULES_DIRECTORY &lt;directory&gt;]
        [COMPONENT &lt;component&gt;]
        [EXCLUDE_FROM_ALL])
</pre>
<p>The <b>PACKAGE_INFO</b> form generates and installs a Common Package Specification file which describes installed targets such that they can be consumed by another project. Target installations are associated with the export <b>&lt;export-name&gt;</b> using the <b>EXPORT</b> option of the <b>install(TARGETS)</b> signature documented above. Unlike <b>install(EXPORT)</b>, this information is not expressed in CMake code, and can be consumed by tools other than CMake. When imported into another CMake project, the imported targets will be prefixed with <b>&lt;package-name&gt;::</b>. By default, the generated file will be called <b>&lt;package-name&gt;[-&lt;appendix-name&gt;].cps</b>. If <b>LOWER_CASE_FILE</b> is given, the package name as it appears on disk (in both the file name and install destination) will be first converted to lower case.</p>
<p>If <b>DESTINATION</b> is not specified, a platform-specific default is used.</p>
<p>Several options may be used to specify package metadata:</p> <dl> 
<dt><b><b>VERSION &lt;version&gt;</b></b></dt> 
<dd>Version of the package. The <b>&lt;version&gt;</b> shall conform to the specified schema. Refer to Version Selection (CPS) &lt;#cps-version-selection&gt; for more information on how the package version is used when consumers request a package.</dd> 
<dt><b><b>COMPAT_VERSION &lt;version&gt;</b></b></dt> 
<dd>Oldest version for which the package provides compatibility. <p>If not specified, <b>COMPAT_VERSION</b> is implicitly taken to equal the package's <b>VERSION</b>, which is to say that no backwards compatibility is provided.</p> </dd> 
<dt><b><b>VERSION_SCHEMA &lt;schema&gt;</b></b></dt> 
<dd>The schema that the package's version number(s) (both <b>VERSION</b> and <b>COMPAT_VERSION</b>) follow. While no schema will be written to the <b>.cps</b> file if this option is not provided, CPS specifies that the schema is assumed to be <b>simple</b> in such cases. Refer to <b>version_schema</b> &lt;https://cps-org.github.io/cps/schema.html#version-schema&gt; for more details and a list of officially supported schemas, but be aware that the specification may include schemas that are not supported by CMake. See Version Selection (CPS) &lt;#cps-version-selection&gt; for the list of schemas supported by <b>find_package()</b> &lt;#command:find_package&gt;.</dd>
</dl>
<p><b>DEFAULT_TARGETS &lt;target&gt;...</b></p> <p>Targets to be used if a consumer requests linking to the package name, rather than to specific components.</p><p><b>DEFAULT_CONFIGURATIONS &lt;config&gt;...</b></p> <p>Ordered list of configurations consumers should prefer if no exact match or mapping of the consumer's configuration to the package's available configurations exists. If not specified, CMake will fall back to the package's available configurations in an unspecified order.</p>
<dl> 
<dt><b><b>LICENSE &lt;license-string&gt;</b></b></dt> 
<dd>Added in version 4.2.  <p>A System Package Data Exchange &lt;https://spdx.dev/&gt; (SPDX) License Expression &lt;https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/&gt; that describes the license(s) of the project as a whole, including documentation, resources, or other materials distributed with the project, in addition to software artifacts. See the SPDX License List &lt;https://spdx.org/licenses/&gt; for a list of commonly used licenses and their identifiers.</p> <p>The license of individual components is taken from the <b>SPDX_LICENSE</b> &lt;#prop_tgt:SPDX_LICENSE&gt; property of their respective targets.</p> </dd> 
<dt><b><b>DEFAULT_LICENSE &lt;license-string&gt;</b></b></dt> 
<dd>Added in version 4.2.  <p>A System Package Data Exchange &lt;https://spdx.dev/&gt; (SPDX) License Expression &lt;https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/&gt; that describes the license(s) of any components which do not otherwise specify their license(s).</p> </dd> 
<dt><b><b>DESCRIPTION &lt;description-string&gt;</b></b></dt> 
<dd>Added in version 4.1.  <p>An informational description of the project. It is recommended that this description is a relatively short string, usually no more than a few words.</p> </dd> 
<dt><b><b>HOMEPAGE_URL &lt;url-string&gt;</b></b></dt> 
<dd>Added in version 4.1.  <p>An informational canonical home URL for the project.</p> </dd>
</dl>
<p>By default, if the specified <b>&lt;package-name&gt;</b> matches the current CMake <b>PROJECT_NAME</b> &lt;#variable:PROJECT_NAME&gt;, package metadata will be inherited from the project. The <b>PROJECT &lt;project-name&gt;</b> option may be used to specify a different project from which to inherit metadata. If <b>NO_PROJECT_METADATA</b> is specified, automatic inheritance of package metadata will be disabled. In any case, any metadata values specified in the <b>install</b> command will take precedence.</p>
<p>If <b>APPENDIX</b> is specified, rather than generating a top level package specification, the specified targets will be exported as an appendix to the named package. Appendices may be used to separate less commonly used targets (along with their external dependencies) from the rest of a package. This enables consumers to ignore transitive dependencies for targets that they don't use, and also allows a single logical &quot;package&quot; to be composed of artifacts produced by multiple build trees.</p>
<p>Appendices are not permitted to change basic package metadata; therefore, none of <b>PROJECT</b>, <b>VERSION</b>, <b>COMPAT_VERSION</b>, <b>VERSION_SCHEMA</b>, <b>DEFAULT_TARGETS</b> or <b>DEFAULT_CONFIGURATIONS</b> may be specified in combination with <b>APPENDIX</b>. Additionally, it is strongly recommended that use of <b>LOWER_CASE_FILE</b> should be consistent between the main package and any appendices.</p>
<p><b>Note:</b></p> <p>Because it is intended to be portable across multiple build tools, CPS may not support all features that are allowed in CMake-script exports. In particular, support for generator expressions in interface properties is limited at this time to configuration-dependent expressions.</p><p><b>Note:</b></p> <p>This is the recommended way to generate Common Package Specification package information for a project. For distributors whose users may require CPS package information when making changes to the project's build files is not practical, the <b>CMAKE_INSTALL_EXPORTS_AS_PACKAGE_INFO</b> &lt;#variable:CMAKE_INSTALL_EXPORTS_AS_PACKAGE_INFO&gt; variable may be used to generate <b>.cps</b> files from <b>install(EXPORT)</b> calls. Refer to the variable's documentation for usage and caveats.</p><dl> 
<dt><b>install(RUNTIME_DEPENDENCY_SET &lt;set-name&gt; [...])</b></dt> 
<dd>Added in version 3.21.  <p>Installs a runtime dependency set:</p> </dd>
</dl> 
<pre>install(RUNTIME_DEPENDENCY_SET &lt;set-name&gt;
        [[LIBRARY|RUNTIME|FRAMEWORK]
         [DESTINATION &lt;dir&gt;]
         [PERMISSIONS &lt;permission&gt;...]
         [CONFIGURATIONS &lt;config&gt;...]
         [COMPONENT &lt;component&gt;]
         [NAMELINK_COMPONENT &lt;component&gt;]
         [OPTIONAL] [EXCLUDE_FROM_ALL]
        ]...
        [PRE_INCLUDE_REGEXES &lt;regex&gt;...]
        [PRE_EXCLUDE_REGEXES &lt;regex&gt;...]
        [POST_INCLUDE_REGEXES &lt;regex&gt;...]
        [POST_EXCLUDE_REGEXES &lt;regex&gt;...]
        [POST_INCLUDE_FILES &lt;file&gt;...]
        [POST_EXCLUDE_FILES &lt;file&gt;...]
        [DIRECTORIES &lt;dir&gt;...]
        )
</pre>
<p>Installs a runtime dependency set previously created by one or more <b>install(TARGETS)</b> or <b>install(IMPORTED_RUNTIME_ARTIFACTS)</b> commands. The dependencies of targets belonging to a runtime dependency set are installed in the <b>RUNTIME</b> destination and component on DLL platforms, and in the <b>LIBRARY</b> destination and component on non-DLL platforms. macOS frameworks are installed in the <b>FRAMEWORK</b> destination and component. Targets built within the build tree will never be installed as runtime dependencies, nor will their own dependencies, unless the targets themselves are installed with <b>install(TARGETS)</b>.</p>
<p>The generated install script calls <b>file(GET_RUNTIME_DEPENDENCIES)</b> &lt;#get-runtime-dependencies&gt; on the build-tree files to calculate the runtime dependencies. The build-tree executable files are passed as the <b>EXECUTABLES</b> argument, the build-tree shared libraries as the <b>LIBRARIES</b> argument, and the build-tree modules as the <b>MODULES</b> argument. On macOS, if one of the executables is a <b>MACOSX_BUNDLE</b> &lt;#prop_tgt:MACOSX_BUNDLE&gt;, that executable is passed as the <b>BUNDLE_EXECUTABLE</b> argument. At most one such bundle executable may be in the runtime dependency set on macOS. The <b>MACOSX_BUNDLE</b> &lt;#prop_tgt:MACOSX_BUNDLE&gt; property has no effect on other platforms. Note that <b>file(GET_RUNTIME_DEPENDENCIES)</b> &lt;#get-runtime-dependencies&gt; only supports collecting the runtime dependencies for Windows, Linux and macOS platforms, so <b>install(RUNTIME_DEPENDENCY_SET)</b> has the same limitation.</p>
<p>The following sub-arguments are forwarded through as the corresponding arguments to <b>file(GET_RUNTIME_DEPENDENCIES)</b> &lt;#get-runtime-dependencies&gt; (for those that provide a non-empty list of directories, regular expressions or files). They all support <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p> <ul> <li><b>DIRECTORIES &lt;dir&gt;...</b></li> <li><b>PRE_INCLUDE_REGEXES &lt;regex&gt;...</b></li> <li><b>PRE_EXCLUDE_REGEXES &lt;regex&gt;...</b></li> <li><b>POST_INCLUDE_REGEXES &lt;regex&gt;...</b></li> <li><b>POST_EXCLUDE_REGEXES &lt;regex&gt;...</b></li> <li><b>POST_INCLUDE_FILES &lt;file&gt;...</b></li> <li><b>POST_EXCLUDE_FILES &lt;file&gt;...</b></li>
</ul>
<p><b>Note:</b></p> <p>This command supersedes the <b>install_targets()</b> &lt;#command:install_targets&gt; command and the <b>PRE_INSTALL_SCRIPT</b> &lt;#prop_tgt:PRE_INSTALL_SCRIPT&gt; and <b>POST_INSTALL_SCRIPT</b> &lt;#prop_tgt:POST_INSTALL_SCRIPT&gt; target properties. It also replaces the <b>FILES</b> forms of the <b>install_files()</b> &lt;#command:install_files&gt; and <b>install_programs()</b> &lt;#command:install_programs&gt; commands. The processing order of these install rules relative to those generated by <b>install_targets()</b> &lt;#command:install_targets&gt;, <b>install_files()</b> &lt;#command:install_files&gt;, and <b>install_programs()</b> &lt;#command:install_programs&gt; commands is not defined.</p><dl> 
<dt><b>install(SBOM &lt;sbom-name&gt; [...])</b></dt> 
<dd>Added in version 4.3.  <p><b>Note:</b></p> </dd>
</dl> <p>Experimental. Gated by <b>CMAKE_EXPERIMENTAL_GENERATE_SBOM</b>.</p><p>Installs a Software Bill of Material or &quot;SBOM&quot; which describes the project:</p> 
<pre>install(SBOM &lt;sbom-name&gt; EXPORT &lt;export-name&gt;
        [PROJECT &lt;project-name&gt;|NO_PROJECT_METADATA]
        [DESTINATION &lt;dir&gt;]
        [VERSION &lt;major&gt;[.&lt;minor&gt;[.&lt;patch&gt;[.&lt;tweak&gt;]]]]
        [LICENSE &lt;license-string&gt;]
        [DESCRIPTION &lt;description-string&gt;]
        [HOMEPAGE_URL &lt;url-string&gt;]
        [PACKAGE_URL &lt;url-string&gt;]
        [FORMAT &lt;string&gt;])
</pre>
<p>The <b>SBOM</b> form generates a Software Bill of Material or &quot;SBOM&quot; file for a given project and installs it as part of the project installation. A Software Bill of Material is a machine-readable description of the project's targets, linked libraries, and related metadata, such as versions and license information. CMake currently generates SBOM files using the System Package Data Exchange &lt;https://spdx.dev/&gt; 3.0 specification in its JSON-LD representation, as selected by the <b>FORMAT</b> option, but the interface is designed to allow additional SBOM formats or schema versions to be supported in future CMake releases.</p>
<p>Target installations are associated with the export <b>&lt;export-name&gt;</b> using the <b>EXPORT</b> option of the <b>install(TARGETS)</b> signature documented above. If <b>DESTINATION</b> is not specified, a platform-specific default is used.</p>
<p>Several options may be used to specify package metadata:</p> <dl> 
<dt><b><b>VERSION &lt;version&gt;</b></b></dt> 
<dd>The package version, specified as a series of non-negative integer components, i.e. &lt;major&gt;[.&lt;minor&gt;[.&lt;patch&gt;[.&lt;tweak&gt;]]]. See <b>project(VERSION)</b> &lt;#command:project&gt; for more information.</dd> 
<dt><b><b>FORMAT &lt;string&gt;</b></b></dt> 
<dd>The format in which the SBOM should be exported, which must be an expression of the form <b>&lt;format&gt;[-&lt;version&gt;][+&lt;representation&gt;]</b>. CMake currently supports the JSON-LD serialization of System Package Data Exchange &lt;https://spdx.dev/&gt; v3.0.1 (<b>spdx</b> or <b>spdx-3.0.1+json</b>), which is also the default if <b>FORMAT</b> is not specified.</dd>
</dl>
<p><b>HOMEPAGE_URL &lt;url-string&gt;</b></p> <p>An informational canonical home URL for the project.</p><p><b>PACKAGE_URL &lt;url-string&gt;</b></p> <p>An informational canonical package URL for the project.</p><p><b>LICENSE &lt;license-string&gt;</b></p> <p>A System Package Data Exchange &lt;https://spdx.dev/&gt; (SPDX) License Expression &lt;https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/&gt; that describes the license(s) of the project as a whole, including documentation, resources, or other materials distributed with the project, in addition to software artifacts. See the SPDX License List &lt;https://spdx.org/licenses/&gt; for a list of commonly used licenses and their identifiers.</p><p>The license of individual components is taken from the <b>SPDX_LICENSE</b> &lt;#prop_tgt:SPDX_LICENSE&gt; property of their respective targets.</p>
<p><b>DESCRIPTION &lt;description-string&gt;</b></p> <p>An informational description of the project. It is recommended that this description is a relatively short string, usually no more than a few words.</p><p>By default, if the specified <b>&lt;sbom-name&gt;</b> matches the current CMake <b>PROJECT_NAME</b> &lt;#variable:PROJECT_NAME&gt;, sbom metadata will be inherited from the project. The <b>PROJECT &lt;project-name&gt;</b> option may be used to specify a different project from which to inherit metadata. If <b>NO_PROJECT_METADATA</b> is specified, automatic inheritance of sbom metadata will be disabled. In any case, any metadata values specified in the <b>install</b> command will take precedence.</p>
<p>Note that an SBOM file cannot be generated for targets with generator expressions contained in their <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt; or <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; properties, unless the generator expressions are guarded by <b>LINK_ONLY</b> &lt;#genex:LINK_ONLY&gt;.</p><h3>Examples</h3> <h3>Example: Install Targets with Per-Artifact Components</h3>
<p>Consider a project that defines targets with different artifact kinds:</p> 
<pre>add_executable(myExe myExe.c)
add_library(myStaticLib STATIC myStaticLib.c)
target_sources(myStaticLib PUBLIC FILE_SET HEADERS FILES myStaticLib.h)
add_library(mySharedLib SHARED mySharedLib.c)
target_sources(mySharedLib PUBLIC FILE_SET HEADERS FILES mySharedLib.h)
set_property(TARGET mySharedLib PROPERTY SOVERSION 1)
</pre>
<p>We may call <b>install(TARGETS)</b> with &lt;artifact-kind&gt; arguments to specify different options for each kind of artifact:</p> 
<pre>install(TARGETS
          myExe
          mySharedLib
          myStaticLib
        RUNTIME           # Following options apply to runtime artifacts.
          COMPONENT Runtime
        LIBRARY           # Following options apply to library artifacts.
          COMPONENT Runtime
          NAMELINK_COMPONENT Development
        ARCHIVE           # Following options apply to archive artifacts.
          COMPONENT Development
          DESTINATION lib/static
        FILE_SET HEADERS  # Following options apply to file set HEADERS.
          COMPONENT Development
        )
</pre>
<p>This will:</p> <ul> <li>Install <b>myExe</b> to <b>&lt;prefix&gt;/bin</b>, the default RUNTIME artifact destination, as part of the <b>Runtime</b> component.</li> <li>On non-DLL platforms:</li>
</ul> <ul> <li>Install <b>libmySharedLib.so.1</b> to <b>&lt;prefix&gt;/lib</b>, the default LIBRARY artifact destination, as part of the <b>Runtime</b> component.</li> <li>Install the <b>libmySharedLib.so</b> &quot;namelink&quot; (symbolic link) to <b>&lt;prefix&gt;/lib</b>, the default LIBRARY artifact destination, as part of the <b>Development</b> component.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>On DLL platforms:</dd>
</dl> <ul> <li>Install <b>mySharedLib.dll</b> to <b>&lt;prefix&gt;/bin</b>, the default RUNTIME artifact destination, as part of the <b>Runtime</b> component.</li> <li>Install <b>mySharedLib.lib</b> to <b>&lt;prefix&gt;/lib/static</b>, the specified ARCHIVE artifact destination, as part of the <b>Development</b> component.</li>
</ul>
<ul> <li>Install <b>myStaticLib</b> to <b>&lt;prefix&gt;/lib/static</b>, the specified ARCHIVE artifact destination, as part of the <b>Development</b> component.</li> <li>Install <b>mySharedLib.h</b> and <b>myStaticLib.h</b> to <b>&lt;prefix&gt;/include</b>, the default destination for a file set of type HEADERS, as part of the <b>Development</b> component.</li>
</ul><h3>Example: Install Targets to Per-Config Destinations</h3>
<p>Each <b>install(TARGETS)</b> call installs a given target output artifact &lt;#output-artifacts&gt; to at most one <b>DESTINATION</b>, but the install rule itself may be filtered by the <b>CONFIGURATIONS</b> option. In order to install to a different destination for each configuration, one call per configuration is needed. For example, the code:</p> 
<pre>install(TARGETS myExe
        CONFIGURATIONS Debug
        RUNTIME
          DESTINATION Debug/bin
        )
install(TARGETS myExe
        CONFIGURATIONS Release
        RUNTIME
          DESTINATION Release/bin
        )
</pre>
<p>will install <b>myExe</b> to <b>&lt;prefix&gt;/Debug/bin</b> in the Debug configuration, and to <b>&lt;prefix&gt;/Release/bin</b> in the Release configuration.</p> <h3>Generated Installation Script</h3>
<p><b>Note:</b></p> <p>Use of this feature is not recommended. Please consider using the <b>cmake --install</b> &lt;#cmdoption-cmake-install&gt; instead.</p><p>The <b>install()</b> command generates a file, <b>cmake_install.cmake</b>, inside the build directory, which is used internally by the generated install target and by CPack. You can also invoke this script manually with <b>cmake -P</b> &lt;#cmdoption-cmake-P&gt;. This script accepts several variables:</p> <dl> 
<dt><b><b>COMPONENT</b></b></dt> 
<dd>Set this variable to install only a single CPack component as opposed to all of them. For example, if you only want to install the <b>Development</b> component, run <b>cmake -DCOMPONENT=Development -P cmake_install.cmake</b>.</dd> 
<dt><b><b>BUILD_TYPE</b></b></dt> 
<dd>Set this variable to change the build type if you are using a multi-config generator. For example, to install with the <b>Debug</b> configuration, run <b>cmake -DBUILD_TYPE=Debug -P cmake_install.cmake</b>.</dd> 
<dt><b><b>DESTDIR</b></b></dt> 
<dd>This is an environment variable rather than a CMake variable. It allows you to change the installation prefix on UNIX systems. See <b>DESTDIR</b> &lt;#envvar:DESTDIR&gt; for details.</dd>
</dl><h3>link_directories</h3>
<p>Add directories in which the linker will look for libraries.</p> 
<pre>link_directories([AFTER|BEFORE] directory1 [directory2 ...])
</pre>
<p>Adds the paths in which the linker should search for libraries. Relative paths given to this command are interpreted as relative to the current source directory, see <b>CMP0015</b> &lt;#policy:CMP0015&gt;.</p>
<p>The command will apply only to targets created after it is called.</p>
<p>Added in version 3.13: The directories are added to the <b>LINK_DIRECTORIES</b> &lt;#prop_dir:LINK_DIRECTORIES&gt; directory property for the current <b>CMakeLists.txt</b> file, converting relative paths to absolute as needed. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p>

<p>Added in version 3.13: By default the directories specified are appended onto the current list of directories. This default behavior can be changed by setting <b>CMAKE_LINK_DIRECTORIES_BEFORE</b> &lt;#variable:CMAKE_LINK_DIRECTORIES_BEFORE&gt; to <b>ON</b>. By using <b>AFTER</b> or <b>BEFORE</b> explicitly, you can select between appending and prepending, independent of the default.</p>

<p>Added in version 3.13: Arguments to <b>link_directories</b> may use &quot;generator expressions&quot; with the syntax &quot;$&lt;...&gt;&quot;. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions.</p>

<p><b>Note:</b></p> <p>This command is rarely necessary and should be avoided where there are other choices. Prefer to pass full absolute paths to libraries where possible, since this ensures the correct library will always be linked. The <b>find_library()</b> &lt;#command:find_library&gt; command provides the full path, which can generally be used directly in calls to <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;. Situations where a library search path may be needed include:</p>
<ul> <li>Project generators like <b>Xcode</b> &lt;#generator:Xcode&gt; where the user can switch target architecture at build time, but a full path to a library cannot be used because it only provides one architecture (i.e. it is not a universal binary).</li> <li>Libraries may themselves have other private library dependencies that expect to be found via <b>RPATH</b> mechanisms, but some linkers are not able to fully decode those paths (e.g. due to the presence of things like <b>$ORIGIN</b>).</li>
</ul>
<p>If a library search path must be provided, prefer to localize the effect where possible by using the <b>target_link_directories()</b> &lt;#command:target_link_directories&gt; command rather than <b>link_directories()</b>. The target-specific command can also control how the search directories propagate to other dependent targets.</p>
<h3>See Also</h3> <ul> <li><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li>
</ul><h3>link_libraries</h3>
<p>Link libraries to all targets added later.</p> 
<pre>link_libraries([item1 [item2 [...]]]
               [[debug|optimized|general] &lt;item&gt;] ...)
</pre>
<p>Specify libraries or flags to use when linking any targets created later in the current directory or below by commands such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt;. See the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command for meaning of arguments.</p>
<p><b>Note:</b></p> <p>The <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; command should be preferred whenever possible. Library dependencies are chained automatically, so directory-wide specification of link libraries is rarely needed.</p><h3>project</h3>
<p>Set the name of the project.</p> <h3>Synopsis</h3> 
<pre>project(&lt;PROJECT-NAME&gt; [&lt;language-name&gt;...])
project(&lt;PROJECT-NAME&gt;
        [VERSION &lt;major&gt;[.&lt;minor&gt;[.&lt;patch&gt;[.&lt;tweak&gt;]]]]
        [COMPAT_VERSION &lt;major&gt;[.&lt;minor&gt;[.&lt;patch&gt;[.&lt;tweak&gt;]]]]
        [SPDX_LICENSE &lt;license-string&gt;]
        [DESCRIPTION &lt;description-string&gt;]
        [HOMEPAGE_URL &lt;url-string&gt;]
        [LANGUAGES &lt;language-name&gt;...])
</pre>
<p>Sets the name of the project, and stores it in the variable <b>PROJECT_NAME</b> &lt;#variable:PROJECT_NAME&gt;. When called from the top-level <b>CMakeLists.txt</b> also stores the project name in the variable <b>CMAKE_PROJECT_NAME</b> &lt;#variable:CMAKE_PROJECT_NAME&gt;.</p>
<p>Also sets the variables:</p> <dl> 
<dt><b><b>PROJECT_SOURCE_DIR</b> &lt;#variable:PROJECT_SOURCE_DIR&gt;, <b>&lt;PROJECT-NAME&gt;_SOURCE_DIR</b> &lt;#variable:&lt;PROJECT-NAME&gt;_SOURCE_DIR&gt;</b></dt> 
<dd>Absolute path to the source directory for the project.</dd> 
<dt><b><b>PROJECT_BINARY_DIR</b> &lt;#variable:PROJECT_BINARY_DIR&gt;, <b>&lt;PROJECT-NAME&gt;_BINARY_DIR</b> &lt;#variable:&lt;PROJECT-NAME&gt;_BINARY_DIR&gt;</b></dt> 
<dd>Absolute path to the binary directory for the project.</dd> 
<dt><b><b>PROJECT_IS_TOP_LEVEL</b> &lt;#variable:PROJECT_IS_TOP_LEVEL&gt;, <b>&lt;PROJECT-NAME&gt;_IS_TOP_LEVEL</b> &lt;#variable:&lt;PROJECT-NAME&gt;_IS_TOP_LEVEL&gt;</b></dt> 
<dd>Added in version 3.21.  <p>Boolean value indicating whether the project is top-level.</p> </dd>
</dl><p>Further variables are set by the optional arguments described in Options further below. Where an option is not given, its corresponding variable is set to the empty string.</p>
<p>Note that variables of the form <b>&lt;name&gt;_SOURCE_DIR</b> and <b>&lt;name&gt;_BINARY_DIR</b> may also be set by other commands before <b>project()</b> is called (see the <b>FetchContent_MakeAvailable()</b> &lt;#command:fetchcontent_makeavailable&gt; command for one example). Projects should not rely on <b>&lt;PROJECT-NAME&gt;_SOURCE_DIR</b> or <b>&lt;PROJECT-NAME&gt;_BINARY_DIR</b> holding a particular value outside of the scope of the call to <b>project()</b> or one of its child scopes.</p>
<p>Changed in version 3.30: <b>&lt;PROJECT-NAME&gt;_SOURCE_DIR</b>, <b>&lt;PROJECT-NAME&gt;_BINARY_DIR</b>, and <b>&lt;PROJECT-NAME&gt;_IS_TOP_LEVEL</b>, if already set as normal variables when <b>project(&lt;PROJECT-NAME&gt; ...)</b> is called, are updated by the call. Cache entries by the same names are always set as before. See release notes for 3.30.3, 3.30.4, and 3.30.5 for details.</p>

<p>Changed in version 3.31: <b>&lt;PROJECT-NAME&gt;_SOURCE_DIR</b>, <b>&lt;PROJECT-NAME&gt;_BINARY_DIR</b>, and <b>&lt;PROJECT-NAME&gt;_IS_TOP_LEVEL</b> are always set as normal variables by <b>project(&lt;PROJECT-NAME&gt; ...)</b>. See policy <b>CMP0180</b> &lt;#policy:CMP0180&gt;. Cache entries by the same names are always set as before.</p>
 <h3>Options</h3>
<p>The options are:</p> <dl> 
<dt><b><b>VERSION &lt;version&gt;</b></b></dt> 
<dd>Optional; may not be used unless policy <b>CMP0048</b> &lt;#policy:CMP0048&gt; is set to <b>NEW</b>. <p>Takes a <b>&lt;version&gt;</b> argument composed of non-negative integer components, i.e. <b>&lt;major&gt;[.&lt;minor&gt;[.&lt;patch&gt;[.&lt;tweak&gt;]]]</b>, and sets the variables</p> </dd>
</dl> <ul> <li><b>PROJECT_VERSION</b> &lt;#variable:PROJECT_VERSION&gt;, <b>&lt;PROJECT-NAME&gt;_VERSION</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION&gt;</li> <li><b>PROJECT_VERSION_MAJOR</b> &lt;#variable:PROJECT_VERSION_MAJOR&gt;, <b>&lt;PROJECT-NAME&gt;_VERSION_MAJOR</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION_MAJOR&gt;</li> <li><b>PROJECT_VERSION_MINOR</b> &lt;#variable:PROJECT_VERSION_MINOR&gt;, <b>&lt;PROJECT-NAME&gt;_VERSION_MINOR</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION_MINOR&gt;</li> <li><b>PROJECT_VERSION_PATCH</b> &lt;#variable:PROJECT_VERSION_PATCH&gt;, <b>&lt;PROJECT-NAME&gt;_VERSION_PATCH</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION_PATCH&gt;</li> <li><b>PROJECT_VERSION_TWEAK</b> &lt;#variable:PROJECT_VERSION_TWEAK&gt;, <b>&lt;PROJECT-NAME&gt;_VERSION_TWEAK</b> &lt;#variable:&lt;PROJECT-NAME&gt;_VERSION_TWEAK&gt;.</li>
</ul>
<p>Added in version 3.12: When the <b>project()</b> command is called from the top-level <b>CMakeLists.txt</b>, then the version is also stored in the variable <b>CMAKE_PROJECT_VERSION</b> &lt;#variable:CMAKE_PROJECT_VERSION&gt;.</p>

<dl> 
<dt><b><b>COMPAT_VERSION &lt;version&gt;</b></b></dt> 
<dd>Added in version 4.3.  <p>Optional; requires <b>VERSION</b> also be set.</p> <p>Takes a <b>&lt;version&gt;</b> argument composed of non-negative integer components, i.e. <b>&lt;major&gt;[.&lt;minor&gt;[.&lt;patch&gt;[.&lt;tweak&gt;]]]</b>, and sets the variables</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>PROJECT_COMPAT_VERSION</b> &lt;#variable:PROJECT_COMPAT_VERSION&gt;, <b>&lt;PROJECT-NAME&gt;_COMPAT_VERSION</b> &lt;#variable:&lt;PROJECT-NAME&gt;_COMPAT_VERSION&gt;.</dd>
</dl>
<p>When the <b>project()</b> command is called from the top-level <b>CMakeLists.txt</b>, then the compatibility version is also stored in the variable <b>CMAKE_PROJECT_COMPAT_VERSION</b> &lt;#variable:CMAKE_PROJECT_COMPAT_VERSION&gt;.</p>
<dl> 
<dt><b><b>SPDX_LICENSE &lt;license-string&gt;</b></b></dt> 
<dd>Added in version 4.3.  <p>Optional. Sets the variables</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>PROJECT_SPDX_LICENSE</b> &lt;#variable:PROJECT_SPDX_LICENSE&gt;, <b>&lt;PROJECT-NAME&gt;_SPDX_LICENSE</b> &lt;#variable:&lt;PROJECT-NAME&gt;_SPDX_LICENSE&gt;</dd>
</dl>
<p>to <b>&lt;license-string&gt;</b>, which shall be a System Package Data Exchange &lt;https://spdx.dev/&gt; (SPDX) License Expression &lt;https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/&gt; that describes the license(s) of the project as a whole, including documentation, resources, or other materials distributed with the project, in addition to software artifacts. See the SPDX License List &lt;https://spdx.org/licenses/&gt; for a list of commonly used licenses and their identifiers. See the <b>SPDX_LICENSE</b> &lt;#prop_tgt:SPDX_LICENSE&gt; property for specifying the license(s) on individual software artifacts.</p>
<p><b>Note:</b></p> <p>The project license is <i>not</i> used to initialize the <b>SPDX_LICENSE</b> &lt;#prop_tgt:SPDX_LICENSE&gt; property of individual targets. This allows the package license and default component license, which are specified when exporting package information, to be meaningful. Only Common Package Specification exports make use of this information.</p><p>The project license <i>is</i> inherited as the package license in some cases. Refer to the <b>PROJECT</b> option and related documentation of the <b>export()</b> &lt;#command:export&gt; and <b>install()</b> &lt;#command:install&gt; commands for more information.</p>
<dl> 
<dt><b><b>DESCRIPTION &lt;description-string&gt;</b></b></dt> 
<dd>Added in version 3.9.  <p>Optional. Sets the variables</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>PROJECT_DESCRIPTION</b> &lt;#variable:PROJECT_DESCRIPTION&gt;, <b>&lt;PROJECT-NAME&gt;_DESCRIPTION</b> &lt;#variable:&lt;PROJECT-NAME&gt;_DESCRIPTION&gt;</dd>
</dl>
<p>to <b>&lt;description-string&gt;</b>. It is recommended that this description is a relatively short string, usually no more than a few words.</p>
<p>When the <b>project()</b> command is called from the top-level <b>CMakeLists.txt</b>, then the description is also stored in the variable <b>CMAKE_PROJECT_DESCRIPTION</b> &lt;#variable:CMAKE_PROJECT_DESCRIPTION&gt;.</p>
<p>Added in version 3.12: Added the <b>&lt;PROJECT-NAME&gt;_DESCRIPTION</b> variable.</p>

<dl> 
<dt><b><b>HOMEPAGE_URL &lt;url-string&gt;</b></b></dt> 
<dd>Added in version 3.12.  <p>Optional. Sets the variables</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>PROJECT_HOMEPAGE_URL</b> &lt;#variable:PROJECT_HOMEPAGE_URL&gt;, <b>&lt;PROJECT-NAME&gt;_HOMEPAGE_URL</b> &lt;#variable:&lt;PROJECT-NAME&gt;_HOMEPAGE_URL&gt;</dd>
</dl>
<p>to <b>&lt;url-string&gt;</b>, which should be the canonical home URL for the project.</p>
<p>When the <b>project()</b> command is called from the top-level <b>CMakeLists.txt</b>, then the URL also is stored in the variable <b>CMAKE_PROJECT_HOMEPAGE_URL</b> &lt;#variable:CMAKE_PROJECT_HOMEPAGE_URL&gt;.</p>
<dl> 
<dt><b><b>LANGUAGES &lt;language-name&gt;...</b></b></dt> 
<dd>Optional. Can also be specified without <b>LANGUAGES</b> keyword per the first, short signature. <p>Selects which programming languages are needed to build the project.</p> </dd>
</dl><p>Supported languages are <b>C</b>, <b>CXX</b> (i.e. C++), <b>CSharp</b> (i.e. C#), <b>CUDA</b>, <b>OBJC</b> (i.e. Objective-C), <b>OBJCXX</b> (i.e. Objective-C++), <b>Fortran</b>, <b>HIP</b>, <b>ISPC</b>, <b>Swift</b>, <b>ASM</b>, <b>ASM_NASM</b>, <b>ASM_MARMASM</b>, <b>ASM_MASM</b>, and <b>ASM-ATT</b>.</p> <p>Added in version 3.8: Added <b>CSharp</b> and <b>CUDA</b> support.</p>
<p>Added in version 3.15: Added <b>Swift</b> support.</p>

<p>Added in version 3.16: Added <b>OBJC</b> and <b>OBJCXX</b> support.</p>

<p>Added in version 3.18: Added <b>ISPC</b> support.</p>

<p>Added in version 3.21: Added <b>HIP</b> support.</p>

<p>Added in version 3.26: Added <b>ASM_MARMASM</b> support.</p>

<p>If enabling <b>ASM</b>, list it last so that CMake can check whether compilers for other languages like <b>C</b> work for assembly too.</p>
<p>By default <b>C</b> and <b>CXX</b> are enabled if no language options are given. Specify language <b>NONE</b>, or use the <b>LANGUAGES</b> keyword and list no languages, to skip enabling any languages.</p>
<p>The variables set through the <b>VERSION</b>, <b>COMPAT_VERSION</b>, <b>SPDX_LICENSE</b>, <b>DESCRIPTION</b> and <b>HOMEPAGE_URL</b> options are intended for use as default values in package metadata and documentation. The <b>export()</b> &lt;#command:export&gt; and <b>install()</b> &lt;#command:install&gt; commands use these accordingly when generating Common Package Specification package descriptions.</p> <h3>Code Injection</h3>
<p>A number of variables can be defined by the user to specify files to include at different points during the execution of the <b>project()</b> command. The following outlines the steps performed during a <b>project()</b> call:</p> <ul> <li>Added in version 3.15: For every <b>project()</b> call regardless of the project name, include the file(s) and module(s) named by <b>CMAKE_PROJECT_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE_BEFORE&gt;, if set.  </li> <li>Added in version 3.17: If the <b>project()</b> command specifies <b>&lt;PROJECT-NAME&gt;</b> as its project name, include the file(s) and module(s) named by <b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE_BEFORE&gt;, if set.  </li> <li>Set the various project-specific variables detailed in the Synopsis and Options sections above.</li> <li>For the very first <b>project()</b> call only:</li>
</ul> <ul> <li>If <b>CMAKE_TOOLCHAIN_FILE</b> &lt;#variable:CMAKE_TOOLCHAIN_FILE&gt; is set, read it at least once. It may be read multiple times and it may also be read again when enabling languages later (see below).</li> <li>Set the variables describing the host and target platforms. Language-specific variables might or might not be set at this point. On the first run, the only language-specific variables that might be defined are those a toolchain file may have set. On subsequent runs, language-specific variables cached from a previous run may be set.</li> <li>Added in version 3.24: Include each file listed in <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt;, if set. The variable is ignored by CMake thereafter.  </li>
</ul>
<ul> <li>Enable any languages specified in the call, or the default languages if none were provided. The toolchain file may be re-read when enabling a language for the first time.</li> <li>Added in version 3.15: For every <b>project()</b> call regardless of the project name, include the file(s) and module(s) named by <b>CMAKE_PROJECT_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_INCLUDE&gt;, if set.  </li> <li>If the <b>project()</b> command specifies <b>&lt;PROJECT-NAME&gt;</b> as its project name, include the file(s) and module(s) named by <b>CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE</b> &lt;#variable:CMAKE_PROJECT_&lt;PROJECT-NAME&gt;_INCLUDE&gt;, if set.</li>
</ul><h3>Usage</h3>
<p>The top-level <b>CMakeLists.txt</b> file for a project must contain a literal, direct call to the <b>project()</b> command; loading one through the <b>include()</b> &lt;#command:include&gt; command is not sufficient. If no such call exists, CMake will issue a warning and pretend there is a <b>project(Project)</b> at the top to enable the default languages (<b>C</b> and <b>CXX</b>).</p>
<p><b>Note:</b></p> <p>Call the <b>project()</b> command near the top of the top-level <b>CMakeLists.txt</b>, but <i>after</i> calling <b>cmake_minimum_required()</b> &lt;#command:cmake_minimum_required&gt;. It is important to establish version and policy settings before invoking other commands whose behavior they may affect and for this reason the <b>project()</b> command will issue a warning if this order is not kept. See also policy <b>CMP0000</b> &lt;#policy:CMP0000&gt;.</p><h3>remove_definitions</h3>
<p>Removes compile definitions added by <b>add_compile_definitions()</b> &lt;#command:add_compile_definitions&gt;, or <b>add_definitions()</b> &lt;#command:add_definitions&gt;:</p> 
<pre>remove_definitions([&lt;definitions&gt;...])
</pre>
<p>The arguments are:</p> <dl> 
<dt><b><b>&lt;definitions&gt;...</b></b></dt> 
<dd>Zero or more compile definitions.</dd>
</dl><p>This command can be also used to remove any flags added by <b>add_definitions()</b> &lt;#command:add_definitions&gt;, but it is intended to remove preprocessor definitions passed with <b>-D</b>, or <b>/D</b>.</p> <h3>Examples</h3>
<p>In the following example targets of the current directory scope will have only <b>BAZ</b> and <b>QUUX</b> compile definitions:</p> 
<pre>add_compile_definitions(FOO BAR BAZ -DQUUX)
# ...
remove_definitions(-DFOO -DBAR)
</pre>
<h3>set_source_files_properties</h3>
<p>Source files can have properties that affect how they are built.</p> 
<pre>set_source_files_properties(&lt;files&gt; ...
                            [DIRECTORY &lt;dirs&gt; ...]
                            [TARGET_DIRECTORY &lt;targets&gt; ...]
                            PROPERTIES &lt;prop1&gt; &lt;value1&gt;
                            [&lt;prop2&gt; &lt;value2&gt;] ...)
</pre>
<p>Sets properties associated with source files using a key/value paired list.</p>
<p>Added in version 3.18: By default, source file properties are only visible to targets added in the same directory (<b>CMakeLists.txt</b>). Visibility can be set in other directory scopes using one or both of the following options:</p> <dl> 
<dt><b><b>DIRECTORY &lt;dirs&gt;...</b></b></dt> 
<dd>The source file properties will be set in each of the <b>&lt;dirs&gt;</b> directories' scopes. CMake must already know about each of these source directories, either by having added them through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or it being the top level source directory. Relative paths are treated as relative to the current source directory.</dd> 
<dt><b><b>TARGET_DIRECTORY &lt;targets&gt;...</b></b></dt> 
<dd>The source file properties will be set in each of the directory scopes where any of the specified <b>&lt;targets&gt;</b> were created (the <b>&lt;targets&gt;</b> must therefore already exist).</dd>
</dl>
<p>Use <b>get_source_file_property()</b> &lt;#command:get_source_file_property&gt; to get property values. See also the <b>set_property(SOURCE)</b> &lt;#command:set_property&gt; command.</p>
<p><b>Note:</b></p> <p>The <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt; source file property may be globally visible. See its documentation for details.</p><h3>See Also</h3> <ul> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li><b>get_source_file_property()</b> &lt;#command:get_source_file_property&gt;</li> <li>Properties on Source Files &lt;#source-file-properties&gt; for the list of properties known to CMake</li>
</ul><h3>set_target_properties</h3>
<p>Targets can have properties that affect how they are built.</p> 
<pre>set_target_properties(&lt;targets&gt; ...
                      PROPERTIES &lt;prop1&gt; &lt;value1&gt;
                      [&lt;prop2&gt; &lt;value2&gt;] ...)
</pre>
<p>Sets properties on targets. The syntax for the command is to list all the targets you want to change, and then provide the values you want to set next. You can use any prop value pair you want and extract it later with the <b>get_property()</b> &lt;#command:get_property&gt; or <b>get_target_property()</b> &lt;#command:get_target_property&gt; command.</p>
<p>Alias Targets &lt;#alias-targets&gt; do not support setting target properties.</p> <h3>See Also</h3> <ul> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li><b>get_target_property()</b> &lt;#command:get_target_property&gt;</li> <li>the more general <b>set_property()</b> &lt;#command:set_property&gt; command</li> <li>Properties on Targets &lt;#target-properties&gt; for the list of properties known to CMake</li>
</ul><h3>set_tests_properties</h3>
<p>Set a property of the tests.</p> 
<pre>set_tests_properties(&lt;tests&gt;...
                     [DIRECTORY &lt;dir&gt;]
                     PROPERTIES &lt;prop1&gt; &lt;value1&gt;
                     [&lt;prop2&gt; &lt;value2&gt;]...)
</pre>
<p>Sets a property for the tests. If the test is not found, CMake will report an error.</p>
<p>Test property values may be specified using <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; for tests created by the <b>add_test(NAME)</b> &lt;#command:add_test&gt; signature.</p>
<p>Added in version 3.28: Visibility can be set in other directory scopes using the following option:</p> <dl> 
<dt><b><b>DIRECTORY &lt;dir&gt;</b></b></dt> 
<dd>The test properties will be set in the <b>&lt;dir&gt;</b> directory's scope. CMake must already know about this directory, either by having added it through a call to <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or it being the top level source directory. Relative paths are treated as relative to the current source directory. <b>&lt;dir&gt;</b> may reference a binary directory.</dd>
</dl> <h3>See Also</h3> <ul> <li><b>add_test()</b> &lt;#command:add_test&gt;</li> <li><b>define_property()</b> &lt;#command:define_property&gt;</li> <li>the more general <b>set_property()</b> &lt;#command:set_property&gt; command</li> <li>Properties on Tests &lt;#test-properties&gt; for the list of properties known to CMake</li>
</ul><h3>source_group</h3>
<p>Define a grouping for source files in IDE project generation. There are two different signatures to create source groups.</p> 
<pre>source_group(&lt;name&gt; [FILES &lt;src&gt;...] [REGULAR_EXPRESSION &lt;regex&gt;])
source_group(TREE &lt;root&gt; [PREFIX &lt;prefix&gt;] [FILES &lt;src&gt;...])
</pre>
<p>Defines a group into which sources will be placed in project files. This is intended to set up file tabs in Visual Studio. The group is scoped in the directory where the command is called, and applies to sources in targets created in that directory.</p>
<p>The options are:</p> <dl> 
<dt><b><b>TREE</b></b></dt> 
<dd>Added in version 3.8.  <p>CMake will automatically detect, from <b>&lt;src&gt;</b> files paths, source groups it needs to create, to keep structure of source groups analogically to the actual files and directories structure in the project. Paths of <b>&lt;src&gt;</b> files will be cut to be relative to <b>&lt;root&gt;</b>. The command fails if the paths within <b>src</b> do not start with <b>root</b>.</p> </dd> 
<dt><b><b>PREFIX</b></b></dt> 
<dd>Added in version 3.8.  <p>Source group and files located directly in <b>&lt;root&gt;</b> path, will be placed in <b>&lt;prefix&gt;</b> source groups.</p> </dd> 
<dt><b><b>FILES</b></b></dt> 
<dd>Any source file specified explicitly will be placed in group <b>&lt;name&gt;</b>. Relative paths are interpreted with respect to the current source directory. <p>Added in version 4.3: Arguments to <b>FILES</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p>  </dd> 
<dt><b><b>REGULAR_EXPRESSION</b></b></dt> 
<dd>Any source file whose name matches the regular expression will be placed in group <b>&lt;name&gt;</b>.</dd>
</dl><p>If a source file matches multiple groups, the <i>last</i> group that explicitly lists the file with <b>FILES</b> will be favored, if any. If no group explicitly lists the file, the <i>last</i> group whose regular expression matches the file will be favored.</p>
<p>The <b>&lt;name&gt;</b> of the group and <b>&lt;prefix&gt;</b> argument may contain forward slashes or backslashes to specify subgroups. Backslashes need to be escaped appropriately:</p> 
<pre>source_group(base/subdir ...)
source_group(outer\\inner ...)
source_group(TREE &lt;root&gt; PREFIX sources\\inc ...)
</pre>
<p>Added in version 3.18: Allow using forward slashes (<b>/</b>) to specify subgroups.</p>

<p>For backwards compatibility, the short-hand signature</p> 
<pre>source_group(&lt;name&gt; &lt;regex&gt;)
</pre>
<p>is equivalent to</p> 
<pre>source_group(&lt;name&gt; REGULAR_EXPRESSION &lt;regex&gt;)
</pre>
<h3>target_compile_definitions</h3>
<p>Add compile definitions to a target.</p> 
<pre>target_compile_definitions(&lt;target&gt;
  &lt;INTERFACE|PUBLIC|PRIVATE&gt; &lt;definition&gt;...
  [&lt;INTERFACE|PUBLIC|PRIVATE&gt; &lt;definition&gt;... ...])
</pre>
<p>Specifies compile definitions to use when compiling a given <b>&lt;target&gt;</b>. The named <b>&lt;target&gt;</b> must have been created by a command such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt; and must not be an ALIAS target &lt;#alias-targets&gt;.</p>
<p>The <b>INTERFACE</b>, <b>PUBLIC</b> and <b>PRIVATE</b> keywords are required to specify the scope &lt;#target-command-scope&gt; of the following arguments. <b>PRIVATE</b> and <b>PUBLIC</b> items will populate the <b>COMPILE_DEFINITIONS</b> &lt;#prop_tgt:COMPILE_DEFINITIONS&gt; property of <b>&lt;target&gt;</b>. <b>PUBLIC</b> and <b>INTERFACE</b> items will populate the <b>INTERFACE_COMPILE_DEFINITIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_DEFINITIONS&gt; property of <b>&lt;target&gt;</b>. The following arguments specify compile definitions. Repeated calls for the same <b>&lt;target&gt;</b> append items in the order called.</p>
<p>Added in version 3.11: Allow setting <b>INTERFACE</b> items on IMPORTED targets &lt;#imported-targets&gt;.</p>

<p>Arguments to <b>target_compile_definitions</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p>
<p>Any leading <b>-D</b> on an item will be removed. Empty items are ignored. For example, the following are all equivalent:</p> 
<pre>target_compile_definitions(foo PUBLIC FOO)
target_compile_definitions(foo PUBLIC -DFOO)  # -D removed
target_compile_definitions(foo PUBLIC &quot;&quot; FOO) # &quot;&quot; ignored
target_compile_definitions(foo PUBLIC -D FOO) # -D becomes &quot;&quot;, then ignored
</pre>
<p>Definitions may optionally have values:</p> 
<pre>target_compile_definitions(foo PUBLIC FOO=1)
</pre>
<p>Note that many compilers treat <b>-DFOO</b> as equivalent to <b>-DFOO=1</b>, but other tools may not recognize this in all circumstances (e.g. IntelliSense).</p> <h3>See Also</h3> <ul> <li><b>add_compile_definitions()</b> &lt;#command:add_compile_definitions&gt;</li> <li><b>target_compile_features()</b> &lt;#command:target_compile_features&gt;</li> <li><b>target_compile_options()</b> &lt;#command:target_compile_options&gt;</li> <li><b>target_include_directories()</b> &lt;#command:target_include_directories&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li> <li><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</li> <li><b>target_link_options()</b> &lt;#command:target_link_options&gt;</li> <li><b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt;</li> <li><b>target_sources()</b> &lt;#command:target_sources&gt;</li>
</ul><h3>target_compile_features</h3>
<p>Added in version 3.1.</p>

<p>Add expected compiler features to a target.</p> 
<pre>target_compile_features(&lt;target&gt;
  {INTERFACE|PUBLIC|PRIVATE} &lt;feature&gt;...
  [{INTERFACE|PUBLIC|PRIVATE} &lt;feature&gt;...]...)
</pre>
<p>Specifies compiler features required when compiling a given target. If the feature is not listed in the <b>CMAKE_C_COMPILE_FEATURES</b> &lt;#variable:CMAKE_C_COMPILE_FEATURES&gt;, <b>CMAKE_CUDA_COMPILE_FEATURES</b> &lt;#variable:CMAKE_CUDA_COMPILE_FEATURES&gt;, or <b>CMAKE_CXX_COMPILE_FEATURES</b> &lt;#variable:CMAKE_CXX_COMPILE_FEATURES&gt; variables, then an error will be reported by CMake. If the use of the feature requires an additional compiler flag, such as <b>-std=gnu++11</b>, the flag will be added automatically.</p>
<p>The <b>INTERFACE</b>, <b>PUBLIC</b> and <b>PRIVATE</b> keywords are required to specify the scope of the features. <b>PRIVATE</b> and <b>PUBLIC</b> items will populate the <b>COMPILE_FEATURES</b> &lt;#prop_tgt:COMPILE_FEATURES&gt; property of <b>&lt;target&gt;</b>. <b>PUBLIC</b> and <b>INTERFACE</b> items will populate the <b>INTERFACE_COMPILE_FEATURES</b> &lt;#prop_tgt:INTERFACE_COMPILE_FEATURES&gt; property of <b>&lt;target&gt;</b>. Repeated calls for the same <b>&lt;target&gt;</b> append items.</p>
<p>Added in version 3.11: Allow setting <b>INTERFACE</b> items on IMPORTED targets &lt;#imported-targets&gt;.</p>

<p>The named <b>&lt;target&gt;</b> must have been created by a command such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt; and must not be an ALIAS target &lt;#alias-targets&gt;.</p>
<p>Arguments to <b>target_compile_features</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-compile-features/">cmake-compile-features</a>(7)&gt; manual for information on compile features and a list of supported compilers.</p> <h3>See Also</h3> <ul> <li><b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;</li> <li><b>target_compile_options()</b> &lt;#command:target_compile_options&gt;</li> <li><b>target_include_directories()</b> &lt;#command:target_include_directories&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li> <li><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</li> <li><b>target_link_options()</b> &lt;#command:target_link_options&gt;</li> <li><b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt;</li> <li><b>target_sources()</b> &lt;#command:target_sources&gt;</li>
</ul><h3>target_compile_options</h3>
<p>Add compile options to a target.</p> 
<pre>target_compile_options(&lt;target&gt; [BEFORE]
  {INTERFACE|PUBLIC|PRIVATE} &lt;item&gt;...
  [{INTERFACE|PUBLIC|PRIVATE} &lt;item&gt;...]...)
</pre>
<p>Adds options to the <b>COMPILE_OPTIONS</b> &lt;#prop_tgt:COMPILE_OPTIONS&gt; or <b>INTERFACE_COMPILE_OPTIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_OPTIONS&gt; target properties. These options are used when compiling the given <b>&lt;target&gt;</b>, which must have been created by a command such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt; and must not be an ALIAS target &lt;#alias-targets&gt;.</p>
<p><b>Note:</b></p> <p>These options are not used when linking the target. See the <b>target_link_options()</b> &lt;#command:target_link_options&gt; command for that.</p><h3>Arguments</h3>
<p>If <b>BEFORE</b> is specified, the content will be prepended to the property instead of being appended. See policy <b>CMP0101</b> &lt;#policy:CMP0101&gt; which affects whether <b>BEFORE</b> will be ignored in certain cases.</p>
<p>The <b>INTERFACE</b>, <b>PUBLIC</b> and <b>PRIVATE</b> keywords are required to specify the scope &lt;#target-command-scope&gt; of the following arguments. <b>PRIVATE</b> and <b>PUBLIC</b> items will populate the <b>COMPILE_OPTIONS</b> &lt;#prop_tgt:COMPILE_OPTIONS&gt; property of <b>&lt;target&gt;</b>. <b>PUBLIC</b> and <b>INTERFACE</b> items will populate the <b>INTERFACE_COMPILE_OPTIONS</b> &lt;#prop_tgt:INTERFACE_COMPILE_OPTIONS&gt; property of <b>&lt;target&gt;</b>. The following arguments specify compile options. Repeated calls for the same <b>&lt;target&gt;</b> append items in the order called.</p>
<p>Added in version 3.11: Allow setting <b>INTERFACE</b> items on IMPORTED targets &lt;#imported-targets&gt;.</p>

<p>Arguments to <b>target_compile_options</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p> <h3>Option De-duplication</h3>
<p>The final set of options used for a target is constructed by accumulating options from the current target and the usage requirements of its dependencies. The set of options is de-duplicated to avoid repetition.</p>
<p>Added in version 3.12: While beneficial for individual options, the de-duplication step can break up option groups. For example, <b>-option A -option B</b> becomes <b>-option A B</b>. One may specify a group of options using shell-like quoting along with a <b>SHELL:</b> prefix. The <b>SHELL:</b> prefix is dropped, and the rest of the option string is parsed using the <b>separate_arguments()</b> &lt;#command:separate_arguments&gt; <b>UNIX_COMMAND</b> mode. For example, <b>&quot;SHELL:-option A&quot; &quot;SHELL:-option B&quot;</b> becomes <b>-option A -option B</b>.</p>
 <h3>See Also</h3> <ul> <li>This command can be used to add any options. However, for adding preprocessor definitions and include directories it is recommended to use the more specific commands <b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt; and <b>target_include_directories()</b> &lt;#command:target_include_directories&gt;.</li> <li>For directory-wide settings, there is the command <b>add_compile_options()</b> &lt;#command:add_compile_options&gt;.</li> <li>For file-specific settings, there is the source file property <b>COMPILE_OPTIONS</b> &lt;#prop_sf:COMPILE_OPTIONS&gt;.</li> <li>This command adds compile options for all languages in a target. Use the <b>COMPILE_LANGUAGE</b> &lt;#genex:COMPILE_LANGUAGE&gt; generator expression to specify per-language compile options.</li> <li><b>target_compile_features()</b> &lt;#command:target_compile_features&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li> <li><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</li> <li><b>target_link_options()</b> &lt;#command:target_link_options&gt;</li> <li><b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt;</li> <li><b>target_sources()</b> &lt;#command:target_sources&gt;</li> <li><b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; and <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; add language-wide flags passed to all invocations of the compiler. This includes invocations that drive compiling and those that drive linking.</li> <li>The <b>CheckCompilerFlag</b> &lt;#module:CheckCompilerFlag&gt; module to check whether the compiler supports a given flag.</li>
</ul><h3>target_include_directories</h3>
<p>Add include directories to a target.</p> 
<pre>target_include_directories(&lt;target&gt; [SYSTEM] [AFTER|BEFORE]
  {INTERFACE|PUBLIC|PRIVATE} &lt;dir...
  [{INTERFACE|PUBLIC|PRIVATE} &lt;dir&gt;...]...)
</pre>
<p>Specifies include directories to use when compiling a given target. The named <b>&lt;target&gt;</b> must have been created by a command such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt; and must not be an ALIAS target &lt;#alias-targets&gt;.</p>
<p>By using <b>AFTER</b> or <b>BEFORE</b> explicitly, you can select between appending and prepending, independent of the default.</p>
<p>The <b>INTERFACE</b>, <b>PUBLIC</b> and <b>PRIVATE</b> keywords are required to specify the scope &lt;#target-command-scope&gt; of the following arguments. <b>PRIVATE</b> and <b>PUBLIC</b> items will populate the <b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt; property of <b>&lt;target&gt;</b>. <b>PUBLIC</b> and <b>INTERFACE</b> items will populate the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; property of <b>&lt;target&gt;</b>. The following arguments specify include directories.</p>
<p>Added in version 3.11: Allow setting <b>INTERFACE</b> items on IMPORTED targets &lt;#imported-targets&gt;.</p>

<p>Repeated calls for the same <b>&lt;target&gt;</b> append items in the order called.</p>
<p>If <b>SYSTEM</b> is specified, the compiler will be told the directories are meant as system include directories on some platforms. This may have effects such as suppressing warnings or skipping the contained headers in dependency calculations (see compiler documentation). Additionally, system include directories are searched after normal include directories regardless of the order specified.</p>
<p>If <b>SYSTEM</b> is used together with <b>PUBLIC</b> or <b>INTERFACE</b>, the <b>INTERFACE_SYSTEM_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_SYSTEM_INCLUDE_DIRECTORIES&gt; target property will be populated with the specified directories.</p>
<p>Arguments to <b>target_include_directories</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p>
<p>Specified include directories may be absolute paths or relative paths. A relative path will be interpreted as relative to the current source directory (i.e. <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;) and converted to an absolute path before storing it in the associated target property. If the path starts with a generator expression, it will always be assumed to be an absolute path (with one exception noted below) and will be used unmodified.</p>
<p>Include directories usage requirements commonly differ between the build-tree and the install-tree. The <b>BUILD_INTERFACE</b> &lt;#genex:BUILD_INTERFACE&gt; and <b>INSTALL_INTERFACE</b> &lt;#genex:INSTALL_INTERFACE&gt; generator expressions can be used to describe separate usage requirements based on the usage location. Relative paths are allowed within the <b>INSTALL_INTERFACE</b> &lt;#genex:INSTALL_INTERFACE&gt; expression and are interpreted as relative to the installation prefix. Relative paths should not be used in <b>BUILD_INTERFACE</b> &lt;#genex:BUILD_INTERFACE&gt; expressions because they will not be converted to absolute. For example:</p> 
<pre>target_include_directories(mylib PUBLIC
  $&lt;BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include/mylib&gt;
  $&lt;INSTALL_INTERFACE:include/mylib&gt;  # &lt;prefix&gt;/include/mylib
)
</pre>
<h3>Creating Relocatable Packages</h3>
<p>Note that it is not advisable to populate the <b>INSTALL_INTERFACE</b> &lt;#genex:INSTALL_INTERFACE&gt; of the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; of a target with absolute paths to the include directories of dependencies. That would hard-code into installed packages the include directory paths for dependencies <b>as found on the machine the package was made on</b>.</p>
<p>The <b>INSTALL_INTERFACE</b> &lt;#genex:INSTALL_INTERFACE&gt; of the <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt; is only suitable for specifying the required include directories for headers provided with the target itself, not those provided by the transitive dependencies listed in its <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; target property. Those dependencies should themselves be targets that specify their own header locations in <b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt;.</p>
<p>See the Creating Relocatable Packages &lt;#creating-relocatable-packages&gt; section of the <b><a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)&gt; manual for discussion of additional care that must be taken when specifying usage requirements while creating packages for redistribution.</p> <h3>See Also</h3> <ul> <li><b>include_directories()</b> &lt;#command:include_directories&gt;</li> <li><b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;</li> <li><b>target_compile_features()</b> &lt;#command:target_compile_features&gt;</li> <li><b>target_compile_options()</b> &lt;#command:target_compile_options&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li> <li><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</li> <li><b>target_link_options()</b> &lt;#command:target_link_options&gt;</li> <li><b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt;</li> <li><b>target_sources()</b> &lt;#command:target_sources&gt;</li>
</ul><h3>target_link_directories</h3>
<p>Added in version 3.13.</p>

<p>Add link directories to a target.</p> 
<pre>target_link_directories(&lt;target&gt; [BEFORE]
  {INTERFACE|PUBLIC|PRIVATE} &lt;dir&gt;...
  [{INTERFACE|PUBLIC|PRIVATE} &lt;dir&gt;...]...)
</pre>
<p>Specifies the paths in which the linker should search for libraries when linking a given target. Each item can be an absolute or relative path, with the latter being interpreted as relative to the current source directory. These items will be added to the link command.</p>
<p>The named <b>&lt;target&gt;</b> must have been created by a command such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt; and must not be an ALIAS target &lt;#alias-targets&gt;.</p>
<p>The <b>INTERFACE</b>, <b>PUBLIC</b> and <b>PRIVATE</b> keywords are required to specify the scope &lt;#target-command-scope&gt; of the items that follow them. <b>PRIVATE</b> and <b>PUBLIC</b> items will populate the <b>LINK_DIRECTORIES</b> &lt;#prop_tgt:LINK_DIRECTORIES&gt; property of <b>&lt;target&gt;</b>. <b>PUBLIC</b> and <b>INTERFACE</b> items will populate the <b>INTERFACE_LINK_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_LINK_DIRECTORIES&gt; property of <b>&lt;target&gt;</b> (IMPORTED targets &lt;#imported-targets&gt; only support <b>INTERFACE</b> items). Each item specifies a link directory and will be converted to an absolute path if necessary before adding it to the relevant property. Repeated calls for the same <b>&lt;target&gt;</b> append items in the order called.</p>
<p>If <b>BEFORE</b> is specified, the content will be prepended to the relevant property instead of being appended.</p>
<p>Arguments to <b>target_link_directories</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p>
<p><b>Note:</b></p> <p>This command is rarely necessary and should be avoided where there are other choices. Prefer to pass full absolute paths to libraries where possible, since this ensures the correct library will always be linked. The <b>find_library()</b> &lt;#command:find_library&gt; command provides the full path, which can generally be used directly in calls to <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;. Situations where a library search path may be needed include:</p>
<ul> <li>Project generators like <b>Xcode</b> &lt;#generator:Xcode&gt; where the user can switch target architecture at build time, but a full path to a library cannot be used because it only provides one architecture (i.e. it is not a universal binary).</li> <li>Libraries may themselves have other private library dependencies that expect to be found via <b>RPATH</b> mechanisms, but some linkers are not able to fully decode those paths (e.g. due to the presence of things like <b>$ORIGIN</b>).</li>
</ul>
<h3>See Also</h3> <ul> <li><b>link_directories()</b> &lt;#command:link_directories&gt;</li> <li><b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;</li> <li><b>target_compile_features()</b> &lt;#command:target_compile_features&gt;</li> <li><b>target_compile_options()</b> &lt;#command:target_compile_options&gt;</li> <li><b>target_include_directories()</b> &lt;#command:target_include_directories&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li> <li><b>target_link_options()</b> &lt;#command:target_link_options&gt;</li> <li><b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt;</li> <li><b>target_sources()</b> &lt;#command:target_sources&gt;</li>
</ul><h3>target_link_libraries</h3>
<p>Specify libraries or flags to use when linking a given target and/or its dependents. Usage requirements &lt;#target-usage-requirements&gt; from linked library targets will be propagated. Usage requirements of a target's dependencies affect compilation of its own sources.</p> <h3>Overview</h3>
<p>This command has several signatures as detailed in subsections below. All of them have the general form</p> 
<pre>target_link_libraries(&lt;target&gt; ... &lt;item&gt;... ...)
</pre>
<p>The named <b>&lt;target&gt;</b> must have been created by a command such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt; and must not be an ALIAS target &lt;#alias-targets&gt;. If policy <b>CMP0079</b> &lt;#policy:CMP0079&gt; is not set to <b>NEW</b> then the target must have been created in the current directory. Repeated calls for the same <b>&lt;target&gt;</b> append items in the order called.</p>
<p>Added in version 3.13: The <b>&lt;target&gt;</b> doesn't have to be defined in the same directory as the <b>target_link_libraries</b> call.</p>

<p>Each <b>&lt;item&gt;</b> may be:</p> <ul> <li><b>A library target name</b>: The generated link line will have the full path to the linkable library file associated with the target. The buildsystem will have a dependency to re-link <b>&lt;target&gt;</b> if the library file changes. <p>The named target must be created by <b>add_library()</b> &lt;#command:add_library&gt; within the project or as an IMPORTED library &lt;#imported-targets&gt;. If it is created within the project an ordering dependency will automatically be added in the build system to make sure the named library target is up-to-date before the <b>&lt;target&gt;</b> links.</p> <p>If an imported library has the <b>IMPORTED_NO_SONAME</b> &lt;#prop_tgt:IMPORTED_NO_SONAME&gt; target property set, CMake may ask the linker to search for the library instead of using the full path (e.g. <b>/usr/lib/libfoo.so</b> becomes <b>-lfoo</b>).</p> <p>The full path to the target's artifact will be quoted/escaped for the shell automatically.</p> </li> <li><b>A full path to a library file</b>: The generated link line will normally preserve the full path to the file. The buildsystem will have a dependency to re-link <b>&lt;target&gt;</b> if the library file changes. <p>There are some cases where CMake may ask the linker to search for the library (e.g. <b>/usr/lib/libfoo.so</b> becomes <b>-lfoo</b>), such as when a shared library is detected to have no <b>SONAME</b> field. In CMake versions prior to 4.0, see policy <b>CMP0060</b> &lt;#policy:CMP0060&gt; for discussion of another case.</p> <p>If the library file is in a macOS framework, the <b>Headers</b> directory of the framework will also be processed as a usage requirement &lt;#target-usage-requirements&gt;. This has the same effect as passing the framework directory as an include directory.</p> <p>Added in version 3.28: The library file may point to a <b>.xcframework</b> folder on Apple platforms. If it does, the target will get the selected library's <b>Headers</b> directory as a usage requirement.</p>  <p>Added in version 3.8: On Visual Studio Generators &lt;#visual-studio-generators&gt; for VS 2010 and above, library files ending in <b>.targets</b> will be treated as MSBuild targets files and imported into generated project files. This is not supported by other generators.</p>  <p>The full path to the library file will be quoted/escaped for the shell automatically.</p> </li> <li><b>A plain library name</b>: The generated link line will ask the linker to search for the library (e.g. <b>foo</b> becomes <b>-lfoo</b> or <b>foo.lib</b>). <p>The library name/flag is treated as a command-line string fragment and will be used with no extra quoting or escaping.</p> </li> <li><b>A link flag</b>: Item names starting with <b>-</b>, but not <b>-l</b> or <b>-framework</b>, are treated as linker flags. Note that such flags will be treated like any other library link item for purposes of transitive dependencies, so they are generally safe to specify only as private link items that will not propagate to dependents. <p>Link flags specified here are inserted into the link command in the same place as the link libraries. This might not be correct, depending on the linker. Use the <b>LINK_OPTIONS</b> &lt;#prop_tgt:LINK_OPTIONS&gt; target property or <b>target_link_options()</b> &lt;#command:target_link_options&gt; command to add link flags explicitly. The flags will then be placed at the toolchain-defined flag position in the link command.</p> <p>Added in version 3.13: <b>LINK_OPTIONS</b> &lt;#prop_tgt:LINK_OPTIONS&gt; target property and <b>target_link_options()</b> &lt;#command:target_link_options&gt; command. For earlier versions of CMake, use <b>LINK_FLAGS</b> &lt;#prop_tgt:LINK_FLAGS&gt; property instead.</p>  <p>The link flag is treated as a command-line string fragment and will be used with no extra quoting or escaping.</p> </li> <li><b>A generator expression</b>: A <b>$&lt;...&gt;</b> <b>generator expression</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; may evaluate to any of the above items or to a semicolon-separated list &lt;#cmake-language-lists&gt; of them. If the <b>...</b> contains any <b>;</b> characters, e.g. after evaluation of a <b>${list}</b> variable, be sure to use an explicitly quoted argument <b>&quot;$&lt;...&gt;&quot;</b> so that this command receives it as a single <b>&lt;item&gt;</b>. <p>Additionally, a generator expression may be used as a fragment of any of the above items, e.g. <b>foo$&lt;1:_d&gt;</b>.</p> </li> <li>A <b>debug</b>, <b>optimized</b>, or <b>general</b> keyword immediately followed by another <b>&lt;item&gt;</b>. The item following such a keyword will be used only for the corresponding build configuration. The <b>debug</b> keyword corresponds to the <b>Debug</b> configuration (or to configurations named in the <b>DEBUG_CONFIGURATIONS</b> &lt;#prop_gbl:DEBUG_CONFIGURATIONS&gt; global property if it is set). The <b>optimized</b> keyword corresponds to all other configurations. The <b>general</b> keyword corresponds to all configurations, and is purely optional. These keywords are interpreted immediately by this command and therefore have no special meaning when produced by a generator expression. <p>Alternatively, generator expressions like <b>$&lt;CONFIG&gt;</b> &lt;#genex:CONFIG&gt; provide finer per-configuration linking of <b>&lt;item&gt;</b>. For a more structured approach, higher granularity can be achieved by creating and linking to IMPORTED library targets &lt;#imported-targets&gt; with the <b>IMPORTED_CONFIGURATIONS</b> &lt;#prop_tgt:IMPORTED_CONFIGURATIONS&gt; property set, particularly in find modules.</p> </li>
</ul><p>Items containing <b>::</b>, such as <b>Foo::Bar</b>, are assumed to be IMPORTED &lt;#imported-targets&gt; or ALIAS &lt;#alias-targets&gt; library target names and will cause an error if no such target exists. See policy <b>CMP0028</b> &lt;#policy:CMP0028&gt;.</p>
<p>See the <b>CMAKE_LINK_LIBRARIES_STRATEGY</b> &lt;#variable:CMAKE_LINK_LIBRARIES_STRATEGY&gt; variable and corresponding <b>LINK_LIBRARIES_STRATEGY</b> &lt;#prop_tgt:LINK_LIBRARIES_STRATEGY&gt; target property for details on how CMake orders direct link dependencies on linker command lines.</p>
<p>See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p> <h3>Handling Compiler Driver Differences</h3>
<p>Added in version 4.0.</p>

<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><h3>Libraries for a Target and/or its Dependents</h3> 
<pre>target_link_libraries(&lt;target&gt;
  {INTERFACE|PUBLIC|PRIVATE} &lt;item&gt;...
  [{INTERFACE|PUBLIC|PRIVATE} &lt;item&gt;...]...)
</pre>
<p>The <b>PUBLIC</b>, <b>PRIVATE</b> and <b>INTERFACE</b> scope &lt;#target-command-scope&gt; keywords can be used to specify both the link dependencies and the link interface in one command.</p>
<p>Libraries and targets following <b>PUBLIC</b> are linked to, and are made part of the link interface. Libraries and targets following <b>PRIVATE</b> are linked to, but are not made part of the link interface. Libraries following <b>INTERFACE</b> are appended to the link interface and are not used for linking <b>&lt;target&gt;</b>.</p> <h3>Libraries for both a Target and its Dependents</h3> 
<pre>target_link_libraries(&lt;target&gt; &lt;item&gt;...)
</pre>
<p>Library dependencies are transitive by default with this signature. When this target is linked into another target then the libraries linked to this target will appear on the link line for the other target too. This transitive &quot;link interface&quot; is stored in the <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; target property and may be overridden by setting the property directly.</p>
<p>In CMake versions prior to 4.0, if <b>CMP0022</b> &lt;#policy:CMP0022&gt; is not set to <b>NEW</b>, transitive linking is built in but may be overridden by the <b>LINK_INTERFACE_LIBRARIES</b> &lt;#prop_tgt:LINK_INTERFACE_LIBRARIES&gt; property. Calls to other signatures of this command may set the property making any libraries linked exclusively by this signature private.</p> <h3>Libraries for a Target and/or its Dependents (Legacy)</h3>
<p>This signature is for compatibility only. Prefer the <b>PUBLIC</b> or <b>PRIVATE</b> keywords instead.</p> 
<pre>target_link_libraries(&lt;target&gt;
                      &lt;LINK_PRIVATE|LINK_PUBLIC&gt; &lt;lib&gt;...
                     [&lt;LINK_PRIVATE|LINK_PUBLIC&gt; &lt;lib&gt;...]...)
</pre>
<p>The <b>LINK_PUBLIC</b> and <b>LINK_PRIVATE</b> modes can be used to specify both the link dependencies and the link interface in one command.</p>
<p>Libraries and targets following <b>LINK_PUBLIC</b> are linked to, and are made part of the <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt;.</p>
<p>In CMake versions prior to 4.0, if policy <b>CMP0022</b> &lt;#policy:CMP0022&gt; is not <b>NEW</b>, they are also made part of the <b>LINK_INTERFACE_LIBRARIES</b> &lt;#prop_tgt:LINK_INTERFACE_LIBRARIES&gt;. Libraries and targets following <b>LINK_PRIVATE</b> are linked to, but are not made part of the <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; (or <b>LINK_INTERFACE_LIBRARIES</b> &lt;#prop_tgt:LINK_INTERFACE_LIBRARIES&gt;).</p> <h3>Libraries for Dependents Only (Legacy)</h3>
<p>This signature is for compatibility only. Prefer the <b>INTERFACE</b> mode instead.</p> 
<pre>target_link_libraries(&lt;target&gt; LINK_INTERFACE_LIBRARIES &lt;item&gt;...)
</pre>
<p>The <b>LINK_INTERFACE_LIBRARIES</b> mode appends the libraries to the <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; target property instead of using them for linking.</p>
<p>In CMake versions prior to 4.0, if policy <b>CMP0022</b> &lt;#policy:CMP0022&gt; is not <b>NEW</b>, then this mode also appends libraries to the <b>LINK_INTERFACE_LIBRARIES</b> &lt;#prop_tgt:LINK_INTERFACE_LIBRARIES&gt; and its per-configuration equivalent.</p> <h3>Linking Object Libraries</h3>
<p>Added in version 3.12.</p>

<p>Object Libraries &lt;#object-libraries&gt; may be used as the <b>&lt;target&gt;</b> (first) argument of <b>target_link_libraries</b> to specify dependencies of their sources on other libraries. For example, the code</p> 
<pre>add_library(A SHARED a.c)
target_compile_definitions(A PUBLIC A)
add_library(obj OBJECT obj.c)
target_compile_definitions(obj PUBLIC OBJ)
target_link_libraries(obj PUBLIC A)
</pre>
<p>compiles <b>obj.c</b> with <b>-DA -DOBJ</b> and establishes usage requirements for <b>obj</b> that propagate to its dependents.</p>
<p>Normal libraries and executables may link to Object Libraries &lt;#object-libraries&gt; to get their objects and usage requirements. Continuing the above example, the code</p> 
<pre>add_library(B SHARED b.c)
target_link_libraries(B PUBLIC obj)
</pre>
<p>compiles <b>b.c</b> with <b>-DA -DOBJ</b>, creates shared library <b>B</b> with object files from <b>b.c</b> and <b>obj.c</b>, and links <b>B</b> to <b>A</b>. Furthermore, the code</p> 
<pre>add_executable(main main.c)
target_link_libraries(main B)
</pre>
<p>compiles <b>main.c</b> with <b>-DA -DOBJ</b> and links executable <b>main</b> to <b>B</b> and <b>A</b>. The object library's usage requirements are propagated transitively through <b>B</b>, but its object files are not.</p>
<p>Object Libraries &lt;#object-libraries&gt; may &quot;link&quot; to other object libraries to get usage requirements, but since they do not have a link step nothing is done with their object files. Continuing from the above example, the code:</p> 
<pre>add_library(obj2 OBJECT obj2.c)
target_link_libraries(obj2 PUBLIC obj)
add_executable(main2 main2.c)
target_link_libraries(main2 obj2)
</pre>
<p>compiles <b>obj2.c</b> with <b>-DA -DOBJ</b>, creates executable <b>main2</b> with object files from <b>main2.c</b> and <b>obj2.c</b>, and links <b>main2</b> to <b>A</b>.</p>
<p>In other words, when Object Libraries &lt;#object-libraries&gt; appear in a target's <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; property they will be treated as Interface Libraries &lt;#interface-libraries&gt;, but when they appear in a target's <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt; property their object files will be included in the link too.</p> <h3>Linking Object Libraries via <b>$&lt;TARGET_OBJECTS&gt;</b></h3>
<p>Added in version 3.21.</p>

<p>The object files associated with an object library may be referenced by the <b>$&lt;TARGET_OBJECTS&gt;</b> &lt;#genex:TARGET_OBJECTS&gt; generator expression. Such object files are placed on the link line <i>before</i> all libraries, regardless of their relative order. Additionally, an ordering dependency will be added to the build system to make sure the object library is up-to-date before the dependent target links. For example, the code</p> 
<pre>add_library(obj3 OBJECT obj3.c)
target_compile_definitions(obj3 PUBLIC OBJ3)
add_executable(main3 main3.c)
target_link_libraries(main3 PRIVATE a3 $&lt;TARGET_OBJECTS:obj3&gt; b3)
</pre>
<p>links executable <b>main3</b> with object files from <b>main3.c</b> and <b>obj3.c</b> followed by the <b>a3</b> and <b>b3</b> libraries. <b>main3.c</b> is <i>not</i> compiled with usage requirements from <b>obj3</b>, such as <b>-DOBJ3</b>.</p>
<p>This approach can be used to achieve transitive inclusion of object files in link lines as usage requirements. Continuing the above example, the code</p> 
<pre>add_library(iface_obj3 INTERFACE)
target_link_libraries(iface_obj3 INTERFACE obj3 $&lt;TARGET_OBJECTS:obj3&gt;)
</pre>
<p>creates an interface library <b>iface_obj3</b> that forwards the <b>obj3</b> usage requirements and adds the <b>obj3</b> object files to dependents' link lines. The code</p> 
<pre>add_executable(use_obj3 use_obj3.c)
target_link_libraries(use_obj3 PRIVATE iface_obj3)
</pre>
<p>compiles <b>use_obj3.c</b> with <b>-DOBJ3</b> and links executable <b>use_obj3</b> with object files from <b>use_obj3.c</b> and <b>obj3.c</b>.</p>
<p>This also works transitively through a static library. Since a static library does not link, it does not consume the object files from object libraries referenced this way. Instead, the object files become transitive link dependencies of the static library. Continuing the above example, the code</p> 
<pre>add_library(static3 STATIC static3.c)
target_link_libraries(static3 PRIVATE iface_obj3)
add_executable(use_static3 use_static3.c)
target_link_libraries(use_static3 PRIVATE static3)
</pre>
<p>compiles <b>static3.c</b> with <b>-DOBJ3</b> and creates <b>libstatic3.a</b> using only its own object file. <b>use_static3.c</b> is compiled <i>without</i> <b>-DOBJ3</b> because the usage requirement is not transitive through the private dependency of <b>static3</b>. However, the link dependencies of <b>static3</b> are propagated, including the <b>iface_obj3</b> reference to <b>$&lt;TARGET_OBJECTS:obj3&gt;</b>. The <b>use_static3</b> executable is created with object files from <b>use_static3.c</b> and <b>obj3.c</b>, and linked to library <b>libstatic3.a</b>.</p>
<p>When using this approach, it is the project's responsibility to avoid linking multiple dependent binaries to <b>iface_obj3</b>, because they will all get the <b>obj3</b> object files on their link lines.</p>
<p><b>Note:</b></p> <p>Referencing <b>$&lt;TARGET_OBJECTS&gt;</b> &lt;#genex:TARGET_OBJECTS&gt; in <b>target_link_libraries</b> calls worked in versions of CMake prior to 3.21 for some cases, but was not fully supported:</p>
<ul> <li>It did not place the object files before libraries on link lines.</li> <li>It did not add an ordering dependency on the object library.</li> <li>It did not work in Xcode with multiple architectures.</li>
</ul>
<h3>Cyclic Dependencies of Static Libraries</h3>
<p>The library dependency graph is normally acyclic (a DAG), but in the case of mutually-dependent <b>STATIC</b> libraries CMake allows the graph to contain cycles (strongly connected components). When another target links to one of the libraries, CMake repeats the entire connected component. For example, the code</p> 
<pre>add_library(A STATIC a.c)
add_library(B STATIC b.c)
target_link_libraries(A B)
target_link_libraries(B A)
add_executable(main main.c)
target_link_libraries(main A)
</pre>
<p>links <b>main</b> to <b>A B A B</b>. While one repetition is usually sufficient, pathological object file and symbol arrangements can require more. One may handle such cases by using the <b>LINK_INTERFACE_MULTIPLICITY</b> &lt;#prop_tgt:LINK_INTERFACE_MULTIPLICITY&gt; target property or by manually repeating the component in the last <b>target_link_libraries</b> call. However, if two archives are really so interdependent they should probably be combined into a single archive, perhaps by using Object Libraries &lt;#object-libraries&gt;.</p> <h3>Creating Relocatable Packages</h3>
<p>Note that it is not advisable to populate the <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; of a target with absolute paths to dependencies. That would hard-code into installed packages the library file paths for dependencies <b>as found on the machine the package was made on</b>.</p>
<p>See the Creating Relocatable Packages &lt;#creating-relocatable-packages&gt; section of the <b><a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-packages/">cmake-packages</a>(7)&gt; manual for discussion of additional care that must be taken when specifying usage requirements while creating packages for redistribution.</p> <h3>See Also</h3> <ul> <li><b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;</li> <li><b>target_compile_features()</b> &lt;#command:target_compile_features&gt;</li> <li><b>target_compile_options()</b> &lt;#command:target_compile_options&gt;</li> <li><b>target_include_directories()</b> &lt;#command:target_include_directories&gt;</li> <li><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</li> <li><b>target_link_options()</b> &lt;#command:target_link_options&gt;</li> <li><b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt;</li> <li><b>target_sources()</b> &lt;#command:target_sources&gt;</li>
</ul><h3>target_link_options</h3>
<p>Added in version 3.13.</p>

<p>Add options to the link step for an executable, shared library or module library target.</p> 
<pre>target_link_options(&lt;target&gt; [BEFORE]
  {INTERFACE|PUBLIC|PRIVATE} &lt;item&gt;...
  [{INTERFACE|PUBLIC|PRIVATE} &lt;item&gt;...]...)
</pre>
<p>The named <b>&lt;target&gt;</b> must have been created by a command such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt; and must not be an ALIAS target &lt;#alias-targets&gt;.</p>
<p>This command can be used to add any link options, but alternative commands exist to add libraries (<b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; or <b>link_libraries()</b> &lt;#command:link_libraries&gt;). See documentation of the <b>directory</b> &lt;#prop_dir:LINK_OPTIONS&gt; and <b>target</b> &lt;#prop_tgt:LINK_OPTIONS&gt; <b>LINK_OPTIONS</b> properties.</p>
<p><b>Note:</b></p> <p>This command cannot be used to add options for static library targets, since they do not use a linker. To add archiver or MSVC librarian flags, see the <b>STATIC_LIBRARY_OPTIONS</b> &lt;#prop_tgt:STATIC_LIBRARY_OPTIONS&gt; target property.</p><p>If <b>BEFORE</b> is specified, the content will be prepended to the property instead of being appended.</p>
<p>The <b>INTERFACE</b>, <b>PUBLIC</b> and <b>PRIVATE</b> keywords are required to specify the scope &lt;#target-command-scope&gt; of the following arguments. <b>PRIVATE</b> and <b>PUBLIC</b> items will populate the <b>LINK_OPTIONS</b> &lt;#prop_tgt:LINK_OPTIONS&gt; property of <b>&lt;target&gt;</b>. <b>PUBLIC</b> and <b>INTERFACE</b> items will populate the <b>INTERFACE_LINK_OPTIONS</b> &lt;#prop_tgt:INTERFACE_LINK_OPTIONS&gt; property of <b>&lt;target&gt;</b>. The following arguments specify link options. Repeated calls for the same <b>&lt;target&gt;</b> append items in the order called.</p>
<p><b>Note:</b></p> <p>IMPORTED targets &lt;#imported-targets&gt; only support <b>INTERFACE</b> items.</p><p>Arguments to <b>target_link_options</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p> <h3>Host And Device Specific Link Options</h3>
<p>Added in version 3.18: When a device link step is involved, which is controlled by <b>CUDA_SEPARABLE_COMPILATION</b> &lt;#prop_tgt:CUDA_SEPARABLE_COMPILATION&gt; and <b>CUDA_RESOLVE_DEVICE_SYMBOLS</b> &lt;#prop_tgt:CUDA_RESOLVE_DEVICE_SYMBOLS&gt; properties and policy <b>CMP0105</b> &lt;#policy:CMP0105&gt;, the raw options will be delivered to the host and device link steps (wrapped in <b>-Xcompiler</b> or equivalent for device link). Options wrapped with <b>$&lt;DEVICE_LINK:...&gt;</b> &lt;#genex:DEVICE_LINK&gt; generator expression will be used only for the device link step. Options wrapped with <b>$&lt;HOST_LINK:...&gt;</b> &lt;#genex:HOST_LINK&gt; generator expression will be used only for the host link step.</p>
 <h3>Option De-duplication</h3>
<p>The final set of options used for a target is constructed by accumulating options from the current target and the usage requirements of its dependencies. The set of options is de-duplicated to avoid repetition.</p>
<p>Added in version 3.12: While beneficial for individual options, the de-duplication step can break up option groups. For example, <b>-option A -option B</b> becomes <b>-option A B</b>. One may specify a group of options using shell-like quoting along with a <b>SHELL:</b> prefix. The <b>SHELL:</b> prefix is dropped, and the rest of the option string is parsed using the <b>separate_arguments()</b> &lt;#command:separate_arguments&gt; <b>UNIX_COMMAND</b> mode. For example, <b>&quot;SHELL:-option A&quot; &quot;SHELL:-option B&quot;</b> becomes <b>-option A -option B</b>.</p>
 <h3>Handling Compiler Driver Differences</h3>
<p>To pass options to the linker tool, each compiler driver has its own syntax. The <b>LINKER:</b> prefix and <b>,</b> separator can be used to specify, in a portable way, options to pass to the linker tool. <b>LINKER:</b> is replaced by the appropriate driver option and <b>,</b> by the appropriate driver separator. The driver prefix and driver separator are given by the values of the <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG&gt; and <b>CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINKER_WRAPPER_FLAG_SEP&gt; variables.</p>
<p>For example, <b>&quot;LINKER:-z,defs&quot;</b> becomes <b>-Xlinker -z -Xlinker defs</b> for <b>Clang</b> and <b>-Wl,-z,defs</b> for <b>GNU GCC</b>.</p>
<p>The <b>LINKER:</b> prefix can be specified as part of a <b>SHELL:</b> prefix expression.</p>
<p>The <b>LINKER:</b> prefix supports, as an alternative syntax, specification of arguments using the <b>SHELL:</b> prefix and space as separator. The previous example then becomes <b>&quot;LINKER:SHELL:-z defs&quot;</b>.</p>
<p><b>Note:</b></p> <p>Specifying the <b>SHELL:</b> prefix anywhere other than at the beginning of the <b>LINKER:</b> prefix is not supported.</p><h3>See Also</h3> <ul> <li><b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;</li> <li><b>target_compile_features()</b> &lt;#command:target_compile_features&gt;</li> <li><b>target_compile_options()</b> &lt;#command:target_compile_options&gt;</li> <li><b>target_include_directories()</b> &lt;#command:target_include_directories&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li> <li><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</li> <li><b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt;</li> <li><b>target_sources()</b> &lt;#command:target_sources&gt;</li> <li><b>CMAKE_&lt;LANG&gt;_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS&gt; and <b>CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_FLAGS_&lt;CONFIG&gt;&gt; add language-wide flags passed to all invocations of the compiler. This includes invocations that drive compiling and those that drive linking.</li> <li>Added in version 4.3: <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS&gt; and <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;&gt; add language-wide flags passed to all invocations of the compiler which drive linking.  </li> <li>The <b>CheckLinkerFlag</b> &lt;#module:CheckLinkerFlag&gt; module to check whether a linker flag is supported by the compiler.</li>
</ul><h3>target_precompile_headers</h3>
<p>Added in version 3.16.</p>

<p>Add a list of header files to precompile.</p>
<p>Precompiling header files can speed up compilation by creating a partially processed version of some header files, and then using that version during compilations rather than repeatedly parsing the original headers.</p> <h3>Main Form</h3> 
<pre>target_precompile_headers(&lt;target&gt;
  {INTERFACE|PUBLIC|PRIVATE} &lt;header&gt;...
  [{INTERFACE|PUBLIC|PRIVATE} &lt;header&gt;...]...)
</pre>
<p>The command adds header files to the <b>PRECOMPILE_HEADERS</b> &lt;#prop_tgt:PRECOMPILE_HEADERS&gt; and/or <b>INTERFACE_PRECOMPILE_HEADERS</b> &lt;#prop_tgt:INTERFACE_PRECOMPILE_HEADERS&gt; target properties of <b>&lt;target&gt;</b>. The named <b>&lt;target&gt;</b> must have been created by a command such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt; and must not be an ALIAS target &lt;#alias-targets&gt;.</p>
<p>The <b>INTERFACE</b>, <b>PUBLIC</b> and <b>PRIVATE</b> keywords are required to specify the scope &lt;#target-command-scope&gt; of the following arguments. <b>PRIVATE</b> and <b>PUBLIC</b> items will populate the <b>PRECOMPILE_HEADERS</b> &lt;#prop_tgt:PRECOMPILE_HEADERS&gt; property of <b>&lt;target&gt;</b>. <b>PUBLIC</b> and <b>INTERFACE</b> items will populate the <b>INTERFACE_PRECOMPILE_HEADERS</b> &lt;#prop_tgt:INTERFACE_PRECOMPILE_HEADERS&gt; property of <b>&lt;target&gt;</b> (IMPORTED targets &lt;#imported-targets&gt; only support <b>INTERFACE</b> items). Repeated calls for the same <b>&lt;target&gt;</b> will append items in the order called.</p>
<p>Projects should generally avoid using <b>PUBLIC</b> or <b>INTERFACE</b> for targets that will be <b>exported</b> &lt;#export&gt;, or they should at least use the <b>$&lt;BUILD_INTERFACE:...&gt;</b> &lt;#genex:BUILD_INTERFACE&gt; generator expression to prevent precompile headers from appearing in an installed exported target. Consumers of a target should typically be in control of what precompile headers they use, not have precompile headers forced on them by the targets being consumed (since precompile headers are not typically usage requirements). A notable exception to this is where an interface library &lt;#interface-libraries&gt; is created to define a commonly used set of precompile headers in one place and then other targets link to that interface library privately. In this case, the interface library exists specifically to propagate the precompile headers to its consumers and the consumer is effectively still in control, since it decides whether to link to the interface library or not.</p>
<p>The list of header files is used to generate a header file named <b>cmake_pch.h|xx</b> which is used to generate the precompiled header file (<b>.pch</b>, <b>.gch</b>, <b>.pchi</b>) artifact. The <b>cmake_pch.h|xx</b> header file will be force included (<b>-include</b> for GCC, <b>/FI</b> for MSVC) to all source files, so sources do not need to have <b>#include &quot;pch.h&quot;</b>.</p>
<p>Header file names specified with angle brackets (e.g. <b>&lt;unordered_map&gt;</b>) or explicit double quotes (escaped for the <b><a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)&gt;, e.g. <b>[[&quot;other_header.h&quot;]]</b>) will be treated as is, and include directories must be available for the compiler to find them. Other header file names (e.g. <b>project_header.h</b>) are interpreted as being relative to the current source directory (e.g. <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;) and will be included by absolute path. For example:</p> 
<pre>target_precompile_headers(myTarget
  PUBLIC
    project_header.h
  PRIVATE
    [[&quot;other_header.h&quot;]]
    &lt;unordered_map&gt;
)
</pre>
<p>Arguments to <b>target_precompile_headers</b> may use generator expressions with the syntax <b>$&lt;...&gt;</b>. See the <b><a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt; manual for available expressions. The <b>$&lt;COMPILE_LANGUAGE:...&gt;</b> &lt;#genex:COMPILE_LANGUAGE:languages&gt; generator expression is particularly useful for specifying a language-specific header to precompile for only one language (e.g. <b>CXX</b> and not <b>C</b>). In this case, header file names that are not explicitly in double quotes or angle brackets must be specified by absolute path. Also, when specifying angle brackets inside a generator expression, be sure to encode the closing <b>&gt;</b> as <b>$&lt;ANGLE-R&gt;</b> &lt;#genex:ANGLE-R&gt;. For example:</p> 
<pre>target_precompile_headers(mylib PRIVATE
  &quot;$&lt;$&lt;COMPILE_LANGUAGE:CXX&gt;:${CMAKE_CURRENT_SOURCE_DIR}/cxx_only.h&gt;&quot;
  &quot;$&lt;$&lt;COMPILE_LANGUAGE:C&gt;:&lt;stddef.h$&lt;ANGLE-R&gt;&gt;&quot;
  &quot;$&lt;$&lt;COMPILE_LANGUAGE:CXX&gt;:&lt;cstddef$&lt;ANGLE-R&gt;&gt;&quot;
)
</pre>
<h3>Reusing Precompile Headers</h3>
<p>The command also supports a second signature which can be used to specify that one target reuses a precompiled header file artifact from another target instead of generating its own:</p> 
<pre>target_precompile_headers(&lt;target&gt; REUSE_FROM &lt;other_target&gt;)
</pre>
<p>This form sets the <b>PRECOMPILE_HEADERS_REUSE_FROM</b> &lt;#prop_tgt:PRECOMPILE_HEADERS_REUSE_FROM&gt; property to <b>&lt;other_target&gt;</b> and adds a dependency such that <b>&lt;target&gt;</b> will depend on <b>&lt;other_target&gt;</b>. CMake will halt with an error if the <b>PRECOMPILE_HEADERS</b> &lt;#prop_tgt:PRECOMPILE_HEADERS&gt; property of <b>&lt;target&gt;</b> is already set when the <b>REUSE_FROM</b> form is used.</p>
<p><b>Note:</b></p> <p>The <b>REUSE_FROM</b> form requires the same set of compiler options, compiler flags and compiler definitions for both <b>&lt;target&gt;</b> and <b>&lt;other_target&gt;</b>. Some compilers (e.g. GCC) may issue a warning if the precompiled header file cannot be used (<b>-Winvalid-pch</b>).</p><h3>See Also</h3> <ul> <li>To disable precompile headers for specific targets, see the <b>DISABLE_PRECOMPILE_HEADERS</b> &lt;#prop_tgt:DISABLE_PRECOMPILE_HEADERS&gt; target property.</li> <li>To prevent precompile headers from being used when compiling a specific source file, see the <b>SKIP_PRECOMPILE_HEADERS</b> &lt;#prop_sf:SKIP_PRECOMPILE_HEADERS&gt; source file property.</li> <li><b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;</li> <li><b>target_compile_features()</b> &lt;#command:target_compile_features&gt;</li> <li><b>target_compile_options()</b> &lt;#command:target_compile_options&gt;</li> <li><b>target_include_directories()</b> &lt;#command:target_include_directories&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li> <li><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</li> <li><b>target_link_options()</b> &lt;#command:target_link_options&gt;</li> <li><b>target_sources()</b> &lt;#command:target_sources&gt;</li>
</ul><h3>target_sources</h3>
<p>Added in version 3.1.</p>

<p>Add sources to a target.</p> 
<pre>target_sources(&lt;target&gt;
  {INTERFACE|PUBLIC|PRIVATE} &lt;source&gt;...
  [{INTERFACE|PUBLIC|PRIVATE} &lt;source&gt;...]...)
</pre>
<p>Specifies sources to use when building a target and/or its dependents. The named <b>&lt;target&gt;</b> must have been created by a command such as <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt; or <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; and must not be an ALIAS target &lt;#alias-targets&gt;. The <b>&lt;items&gt;</b> may use <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p>
<p>Added in version 3.20: <b>&lt;target&gt;</b> can be a custom target.</p>

<p>The <b>INTERFACE</b>, <b>PUBLIC</b> and <b>PRIVATE</b> keywords are required to specify the scope &lt;#target-command-scope&gt; of the source file paths (<b>&lt;items&gt;</b>) that follow them. <b>PRIVATE</b> and <b>PUBLIC</b> items will populate the <b>SOURCES</b> &lt;#prop_tgt:SOURCES&gt; property of <b>&lt;target&gt;</b>, which are used when building the target itself. <b>PUBLIC</b> and <b>INTERFACE</b> items will populate the <b>INTERFACE_SOURCES</b> &lt;#prop_tgt:INTERFACE_SOURCES&gt; property of <b>&lt;target&gt;</b>, which are used when building dependents. A target created by <b>add_custom_target()</b> &lt;#command:add_custom_target&gt; can only have <b>PRIVATE</b> scope.</p>
<p>Repeated calls for the same <b>&lt;target&gt;</b> append items in the order called.</p>
<p>Added in version 3.3: Allow exporting targets with <b>INTERFACE_SOURCES</b> &lt;#prop_tgt:INTERFACE_SOURCES&gt;.</p>

<p>Added in version 3.11: Allow setting <b>INTERFACE</b> items on IMPORTED targets &lt;#imported-targets&gt;.</p>

<p>Changed in version 3.13: Relative source file paths are interpreted as being relative to the current source directory (i.e. <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;). See policy <b>CMP0076</b> &lt;#policy:CMP0076&gt;.</p>

<p>A path that begins with a generator expression is left unmodified. When a target's <b>SOURCE_DIR</b> &lt;#prop_tgt:SOURCE_DIR&gt; property differs from <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;, use absolute paths in generator expressions to ensure the sources are correctly assigned to the target.</p> 
<pre># WRONG: starts with generator expression, but relative path used
target_sources(MyTarget PRIVATE &quot;$&lt;$&lt;CONFIG:Debug&gt;:dbgsrc.cpp&gt;&quot;)
# CORRECT: absolute path used inside the generator expression
target_sources(MyTarget PRIVATE &quot;$&lt;$&lt;CONFIG:Debug&gt;:${CMAKE_CURRENT_SOURCE_DIR}/dbgsrc.cpp&gt;&quot;)
</pre>
<p>See the <b><a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-buildsystem/">cmake-buildsystem</a>(7)&gt; manual for more on defining buildsystem properties.</p> <h3>File Sets</h3>
<p>Added in version 3.23.</p>
 
<pre>target_sources(&lt;target&gt;
  [{INTERFACE|PUBLIC|PRIVATE}
   [FILE_SET &lt;set&gt; [TYPE &lt;type&gt;] [BASE_DIRS &lt;dirs&gt;...] [FILES &lt;files&gt;...]]...
  ]...)
</pre>
<p>Adds a file set to a target, or adds files to an existing file set. Targets have zero or more named file sets. Each file set has a name, a type, a scope of <b>INTERFACE</b>, <b>PUBLIC</b>, or <b>PRIVATE</b>, one or more base directories, and files within those directories. The acceptable types include:</p>
<p><b>HEADERS</b></p> <p>Sources intended to be used via a language's <b>#include</b> mechanism.</p><dl> 
<dt><b><b>CXX_MODULES</b></b></dt> 
<dd>Added in version 3.28.  <p>Sources which contain C++ interface module or partition units (i.e., those using the <b>export</b> keyword). This file set type may not have an <b>INTERFACE</b> scope except on <b>IMPORTED</b> targets.</p> </dd>
</dl><p>The optional default file sets are named after their type. The target may not be a custom target or <b>FRAMEWORK</b> &lt;#prop_tgt:FRAMEWORK&gt; target.</p>
<p>Files in a <b>PRIVATE</b> or <b>PUBLIC</b> file set are marked as source files for the purposes of IDE integration. Additionally, files in <b>HEADERS</b> file sets have their <b>HEADER_FILE_ONLY</b> &lt;#prop_sf:HEADER_FILE_ONLY&gt; property set to <b>TRUE</b>. Files in an <b>INTERFACE</b> or <b>PUBLIC</b> file set can be installed with the <b>install(TARGETS)</b> &lt;#targets&gt; command, and exported with the <b>install(EXPORT)</b> &lt;#export&gt; and <b>export()</b> &lt;#command:export&gt; commands.</p>
<p>Each <b>target_sources(FILE_SET)</b> entry starts with <b>INTERFACE</b>, <b>PUBLIC</b>, or <b>PRIVATE</b> and accepts the following arguments:</p>
<p><b>FILE_SET &lt;set&gt;</b></p> <p>The name of the file set to create or add to. It must contain only letters, numbers and underscores. Names starting with a capital letter are reserved for built-in file sets predefined by CMake. The only predefined set names are those matching the acceptable types. All other set names must not start with a capital letter or underscore.</p><p><b>TYPE &lt;type&gt;</b></p> <p>Every file set is associated with a particular type of file. Only types specified above may be used and it is an error to specify anything else. As a special case, if the name of the file set is one of the types, the type does not need to be specified and the <b>TYPE &lt;type&gt;</b> arguments can be omitted. For all other file set names, <b>TYPE</b> is required.</p><p><b>BASE_DIRS &lt;dirs&gt;...</b></p> <p>An optional list of base directories of the file set. Any relative path is treated as relative to the current source directory (i.e. <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt;). If no <b>BASE_DIRS</b> are specified when the file set is first created, the value of <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt; is added. This argument supports <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p><p>No two base directories for a file set may be sub-directories of each other. This requirement must be met across all base directories added to a file set, not just those within a single call to <b>target_sources()</b>.</p>
<p><b>FILES &lt;files&gt;...</b></p> <p>An optional list of files to add to the file set. Each file must be in one of the base directories, or a subdirectory of one of the base directories. This argument supports <b>generator expressions</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generator-expressions/">cmake-generator-expressions</a>(7)&gt;.</p><p>If relative paths are specified, they are considered relative to <b>CMAKE_CURRENT_SOURCE_DIR</b> &lt;#variable:CMAKE_CURRENT_SOURCE_DIR&gt; at the time <b>target_sources()</b> is called. An exception to this is a path starting with <b>$&lt;</b>. Such paths are treated as relative to the target's source directory after evaluation of generator expressions.</p>
<p>The following target properties are set by <b>target_sources(FILE_SET)</b>, but they should not generally be manipulated directly:</p>
<p>For file sets of type <b>HEADERS</b>:</p> <ul> <li><b>HEADER_SETS</b> &lt;#prop_tgt:HEADER_SETS&gt;</li> <li><b>INTERFACE_HEADER_SETS</b> &lt;#prop_tgt:INTERFACE_HEADER_SETS&gt;</li> <li><b>HEADER_SET</b> &lt;#prop_tgt:HEADER_SET&gt;</li> <li><b>HEADER_SET_&lt;NAME&gt;</b> &lt;#prop_tgt:HEADER_SET_&lt;NAME&gt;&gt;</li> <li><b>HEADER_DIRS</b> &lt;#prop_tgt:HEADER_DIRS&gt;</li> <li><b>HEADER_DIRS_&lt;NAME&gt;</b> &lt;#prop_tgt:HEADER_DIRS_&lt;NAME&gt;&gt;</li>
</ul><p>For file sets of type <b>CXX_MODULES</b>:</p> <ul> <li><b>CXX_MODULE_SETS</b> &lt;#prop_tgt:CXX_MODULE_SETS&gt;</li> <li><b>INTERFACE_CXX_MODULE_SETS</b> &lt;#prop_tgt:INTERFACE_CXX_MODULE_SETS&gt;</li> <li><b>CXX_MODULE_SET</b> &lt;#prop_tgt:CXX_MODULE_SET&gt;</li> <li><b>CXX_MODULE_SET_&lt;NAME&gt;</b> &lt;#prop_tgt:CXX_MODULE_SET_&lt;NAME&gt;&gt;</li> <li><b>CXX_MODULE_DIRS</b> &lt;#prop_tgt:CXX_MODULE_DIRS&gt;</li> <li><b>CXX_MODULE_DIRS_&lt;NAME&gt;</b> &lt;#prop_tgt:CXX_MODULE_DIRS_&lt;NAME&gt;&gt;</li>
</ul><p>Target properties related to include directories are also modified by <b>target_sources(FILE_SET)</b> as follows:</p>
<p><b>INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INCLUDE_DIRECTORIES&gt;</p> <p>If the <b>TYPE</b> is <b>HEADERS</b>, and the scope of the file set is <b>PRIVATE</b> or <b>PUBLIC</b>, all of the <b>BASE_DIRS</b> of the file set are wrapped in <b>$&lt;BUILD_INTERFACE&gt;</b> &lt;#genex:BUILD_INTERFACE&gt; and appended to this property.</p><p><b>INTERFACE_INCLUDE_DIRECTORIES</b> &lt;#prop_tgt:INTERFACE_INCLUDE_DIRECTORIES&gt;</p> <p>If the <b>TYPE</b> is <b>HEADERS</b>, and the scope of the file set is <b>INTERFACE</b> or <b>PUBLIC</b>, all of the <b>BASE_DIRS</b> of the file set are wrapped in <b>$&lt;BUILD_INTERFACE&gt;</b> &lt;#genex:BUILD_INTERFACE&gt; and appended to this property.</p><h3>See Also</h3> <ul> <li><b>add_executable()</b> &lt;#command:add_executable&gt;</li> <li><b>add_library()</b> &lt;#command:add_library&gt;</li> <li><b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt;</li> <li><b>target_compile_features()</b> &lt;#command:target_compile_features&gt;</li> <li><b>target_compile_options()</b> &lt;#command:target_compile_options&gt;</li> <li><b>target_include_directories()</b> &lt;#command:target_include_directories&gt;</li> <li><b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;</li> <li><b>target_link_directories()</b> &lt;#command:target_link_directories&gt;</li> <li><b>target_link_options()</b> &lt;#command:target_link_options&gt;</li> <li><b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt;</li>
</ul><h3>try_compile</h3>
<p>Try building some code.</p> <h3>Try Compiling Whole Projects</h3> 
<pre>try_compile(&lt;compileResultVar&gt; PROJECT &lt;projectName&gt;
            SOURCE_DIR &lt;srcdir&gt;
            [BINARY_DIR &lt;bindir&gt;]
            [TARGET &lt;targetName&gt;]
            [LOG_DESCRIPTION &lt;text&gt;]
            [NO_CACHE]
            [NO_LOG]
            [CMAKE_FLAGS &lt;flags&gt;...]
            [OUTPUT_VARIABLE &lt;var&gt;])
</pre>
<p>Added in version 3.25.</p>

<p>Try building a project. Build success returns <b>TRUE</b> and build failure returns <b>FALSE</b> in <b>&lt;compileResultVar&gt;</b>.</p>
<p>In this form, <b>&lt;srcdir&gt;</b> should contain a complete CMake project with a <b>CMakeLists.txt</b> file and all sources. The <b>&lt;bindir&gt;</b> and <b>&lt;srcdir&gt;</b> will not be deleted after this command is run. Specify <b>&lt;targetName&gt;</b> to build a specific target instead of the <b>all</b> or <b>ALL_BUILD</b> target. See below for the meaning of other options.</p>
<p>Changed in version 3.24: CMake variables describing platform settings, and those listed by the <b>CMAKE_TRY_COMPILE_PLATFORM_VARIABLES</b> &lt;#variable:CMAKE_TRY_COMPILE_PLATFORM_VARIABLES&gt; variable, are propagated into the project's build configuration. See policy <b>CMP0137</b> &lt;#policy:CMP0137&gt;. Previously this was only done by the source file signature.</p>

<p>Added in version 3.26: This command records a configure-log try_compile event &lt;#try-compile-configure-log-event&gt; if the <b>NO_LOG</b> option is not specified.</p>

<p>Added in version 3.30: If the <b>PROPAGATE_TOP_LEVEL_INCLUDES_TO_TRY_COMPILE</b> &lt;#prop_gbl:PROPAGATE_TOP_LEVEL_INCLUDES_TO_TRY_COMPILE&gt; global property is set to true, <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt; is propagated into the project's build configuration.</p>

<p>This command supports an alternate signature for CMake older than 3.25. The signature above is recommended for clarity.</p> 
<pre>try_compile(&lt;compileResultVar&gt; &lt;bindir&gt; &lt;srcdir&gt;
            &lt;projectName&gt; [&lt;targetName&gt;]
            [CMAKE_FLAGS &lt;flags&gt;...]
            [OUTPUT_VARIABLE &lt;var&gt;])
</pre>
<h3>Try Compiling Source Files</h3> 
<pre>try_compile(&lt;compileResultVar&gt;
            [SOURCES_TYPE &lt;type&gt;]
            {SOURCES &lt;srcfile&gt;...                 |
             SOURCE_FROM_CONTENT &lt;name&gt; &lt;content&gt; |
             SOURCE_FROM_VAR &lt;name&gt; &lt;var&gt;         |
             SOURCE_FROM_FILE &lt;name&gt; &lt;path&gt;       }...
            [LOG_DESCRIPTION &lt;text&gt;]
            [NO_CACHE]
            [NO_LOG]
            [CMAKE_FLAGS &lt;flags&gt;...]
            [COMPILE_DEFINITIONS &lt;defs&gt;...]
            [LINK_OPTIONS &lt;options&gt;...]
            [LINK_LIBRARIES &lt;libs&gt;...]
            [LINKER_LANGUAGE &lt;lang&gt;]
            [OUTPUT_VARIABLE &lt;var&gt;]
            [COPY_FILE &lt;fileName&gt; [COPY_FILE_ERROR &lt;var&gt;]]
            [&lt;LANG&gt;_STANDARD &lt;std&gt;]
            [&lt;LANG&gt;_STANDARD_REQUIRED &lt;bool&gt;]
            [&lt;LANG&gt;_EXTENSIONS &lt;bool&gt;]
            )
</pre>
<p>Added in version 3.25.</p>

<p>Try building an executable or static library from one or more source files. The binary type is determined by variable <b>CMAKE_TRY_COMPILE_TARGET_TYPE</b> &lt;#variable:CMAKE_TRY_COMPILE_TARGET_TYPE&gt;. Build success returns boolean <b>true</b> and build failure returns boolean <b>false</b> in <b>&lt;compileResultVar&gt;</b> (cached unless <b>NO_CACHE</b> is specified).</p>
<p>In this form, one or more source files must be provided. Additionally, one of <b>SOURCES</b> and/or <b>SOURCE_FROM_*</b> must precede other keywords.</p>
<p>If <b>CMAKE_TRY_COMPILE_TARGET_TYPE</b> &lt;#variable:CMAKE_TRY_COMPILE_TARGET_TYPE&gt; is unset or is set to <b>EXECUTABLE</b>, the sources must include a definition for <b>main</b> and CMake will create a <b>CMakeLists.txt</b> file to build the source(s) as an executable. If <b>CMAKE_TRY_COMPILE_TARGET_TYPE</b> &lt;#variable:CMAKE_TRY_COMPILE_TARGET_TYPE&gt; is set to <b>STATIC_LIBRARY</b>, a static library will be built instead and no definition for <b>main</b> is required. For an executable, the generated <b>CMakeLists.txt</b> file would contain something like the following:</p> 
<pre>add_definitions(&lt;expanded COMPILE_DEFINITIONS from caller&gt;)
include_directories(${INCLUDE_DIRECTORIES})
link_directories(${LINK_DIRECTORIES})
add_executable(cmTryCompileExec &lt;srcfile&gt;...)
target_link_options(cmTryCompileExec PRIVATE &lt;LINK_OPTIONS from caller&gt;)
target_link_libraries(cmTryCompileExec ${LINK_LIBRARIES})
</pre>
<p>CMake automatically generates, for each <b>try_compile</b> operation, a unique directory under <b>${CMAKE_BINARY_DIR}/CMakeFiles/CMakeScratch</b> with an unspecified name. These directories are cleaned automatically unless <b>--debug-trycompile</b> &lt;#cmdoption-cmake-debug-trycompile&gt; is passed to <b>cmake</b>. Such directories from previous runs are also unconditionally cleaned at the beginning of any <b>cmake</b> execution.</p>
<p>This command supports an alternate signature for CMake older than 3.25. The signature above is recommended for clarity.</p> 
<pre>try_compile(&lt;compileResultVar&gt; &lt;bindir&gt; {&lt;srcfile&gt;|SOURCES &lt;srcfile&gt;...}
            [CMAKE_FLAGS &lt;flags&gt;...]
            [COMPILE_DEFINITIONS &lt;defs&gt;...]
            [LINK_OPTIONS &lt;options&gt;...]
            [LINK_LIBRARIES &lt;libs&gt;...]
            [OUTPUT_VARIABLE &lt;var&gt;]
            [COPY_FILE &lt;fileName&gt; [COPY_FILE_ERROR &lt;var&gt;]]
            [&lt;LANG&gt;_STANDARD &lt;std&gt;]
            [&lt;LANG&gt;_STANDARD_REQUIRED &lt;bool&gt;]
            [&lt;LANG&gt;_EXTENSIONS &lt;bool&gt;]
            )
</pre>
<p>In this version, <b>try_compile</b> will use <b>&lt;bindir&gt;/CMakeFiles/CMakeTmp</b> for its operation, and all such files will be cleaned automatically. For debugging, <b>--debug-trycompile</b> &lt;#cmdoption-cmake-debug-trycompile&gt; can be passed to <b>cmake</b> to avoid this clean. However, multiple sequential <b>try_compile</b> operations, if given the same <b>&lt;bindir&gt;</b>, will reuse this single output directory, such that you can only debug one such <b>try_compile</b> call at a time. Use of the newer signature is recommended to simplify debugging of multiple <b>try_compile</b> operations.</p> <h3>Options</h3>
<p>The options for the above signatures are:</p> <dl> 
<dt><b><b>CMAKE_FLAGS &lt;flags&gt;...</b></b></dt> 
<dd>Specify flags of the form <b>-DVAR:TYPE=VALUE</b> &lt;#cmdoption-cmake-D&gt; to be passed to the <b><a href="/docs/linux/man/1-cmake/">cmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake/">cmake</a>(1)&gt; command-line used to drive the test build. The above example shows how values for variables <b>COMPILE_DEFINITIONS</b>, <b>INCLUDE_DIRECTORIES</b>, <b>LINK_DIRECTORIES</b>, <b>LINK_LIBRARIES</b>, and <b>LINK_OPTIONS</b> are used. Compiler options can be passed in like <b>CMAKE_FLAGS -DCOMPILE_DEFINITIONS=-Werror</b>.</dd> 
<dt><b><b>COMPILE_DEFINITIONS &lt;defs&gt;...</b></b></dt> 
<dd>Specify <b>-Ddefinition</b> arguments to pass to <b>add_definitions()</b> &lt;#command:add_definitions&gt; in the generated test project.</dd> 
<dt><b><b>COPY_FILE &lt;fileName&gt;</b></b></dt> 
<dd>Copy the built executable or static library to the given <b>&lt;fileName&gt;</b>.</dd> 
<dt><b><b>COPY_FILE_ERROR &lt;var&gt;</b></b></dt> 
<dd>Use after <b>COPY_FILE</b> to capture into variable <b>&lt;var&gt;</b> any error message encountered while trying to copy the file.</dd> 
<dt><b><b>LINK_LIBRARIES &lt;libs&gt;...</b></b></dt> 
<dd>Specify libraries to be linked in the generated project. The list of libraries may refer to system libraries and to Imported Targets &lt;#imported-targets&gt; from the calling project. <p>If this option is specified, any <b>-DLINK_LIBRARIES=...</b> value given to the <b>CMAKE_FLAGS</b> option will be ignored.</p> <p>Added in version 3.29: Alias targets to imported libraries are also supported.</p>  </dd> 
<dt><b><b>LINK_OPTIONS &lt;options&gt;...</b></b></dt> 
<dd>Added in version 3.14.  <p>Specify link step options to pass to <b>target_link_options()</b> &lt;#command:target_link_options&gt; or to set the <b>STATIC_LIBRARY_OPTIONS</b> &lt;#prop_tgt:STATIC_LIBRARY_OPTIONS&gt; target property in the generated project, depending on the <b>CMAKE_TRY_COMPILE_TARGET_TYPE</b> &lt;#variable:CMAKE_TRY_COMPILE_TARGET_TYPE&gt; variable.</p> </dd> 
<dt><b><b>LINKER_LANGUAGE &lt;lang&gt;</b></b></dt> 
<dd>Added in version 3.29.  <p>Specify the <b>LINKER_LANGUAGE</b> &lt;#prop_tgt:LINKER_LANGUAGE&gt; target property of the generated project. When using multiple source files with different languages, set this to the language of the source file containing the program entry point, e.g., <b>main</b>.</p> </dd> 
<dt><b><b>LOG_DESCRIPTION &lt;text&gt;</b></b></dt> 
<dd>Added in version 3.26.  <p>Specify a non-empty text description of the purpose of the check. This is recorded in the <b>cmake-configure-log(7)</b> &lt;#manual:cmake-configure-log(7)&gt; entry.</p> </dd> 
<dt><b><b>NO_CACHE</b></b></dt> 
<dd>Added in version 3.25.  <p><b>&lt;compileResultVar&gt;</b> will be stored in a normal variable rather than a cache entry.</p> <p><b>&lt;compileResultVar&gt;</b> is normally cached so that a simple pattern can be used to avoid repeating the test on subsequent executions of CMake:</p> </dd>
</dl> 
<pre>if(NOT DEFINED RESULTVAR)
  # ...(check-specific setup code)...
  try_compile(RESULTVAR ...)
  # ...(check-specific logging and cleanup code)...
endif()
</pre>
<p>If the guard variable and result variable are not the same (for example, if the test is part of a larger inspection), <b>NO_CACHE</b> may be useful to avoid leaking the intermediate result variable into the cache.</p>
<dl> 
<dt><b><b>NO_LOG</b></b></dt> 
<dd>Added in version 3.26.  <p>Do not record a <b>cmake-configure-log(7)</b> &lt;#manual:cmake-configure-log(7)&gt; entry for this call.</p> </dd> 
<dt><b><b>OUTPUT_VARIABLE &lt;var&gt;</b></b></dt> 
<dd>Store the output from the build process in the given variable.</dd> 
<dt><b><b>SOURCE_FROM_CONTENT &lt;name&gt; &lt;content&gt;</b></b></dt> 
<dd>Added in version 3.25.  <p>Write <b>&lt;content&gt;</b> to a file named <b>&lt;name&gt;</b> in the operation directory. This can be used to bypass the need to separately write a source file when the contents of the file are dynamically specified. The specified <b>&lt;name&gt;</b> is not allowed to contain path components.</p> <p><b>SOURCE_FROM_CONTENT</b> may be specified multiple times.</p> </dd> 
<dt><b><b>SOURCE_FROM_FILE &lt;name&gt; &lt;path&gt;</b></b></dt> 
<dd>Added in version 3.25.  <p>Copy <b>&lt;path&gt;</b> to a file named <b>&lt;name&gt;</b> in the operation directory. This can be used to consolidate files into the operation directory, which may be useful if a source which already exists (i.e. as a stand-alone file in a project's source repository) needs to refer to other file(s) created by <b>SOURCE_FROM_*</b>. (Otherwise, <b>SOURCES</b> is usually more convenient.) The specified <b>&lt;name&gt;</b> is not allowed to contain path components.</p> </dd> 
<dt><b><b>SOURCE_FROM_VAR &lt;name&gt; &lt;var&gt;</b></b></dt> 
<dd>Added in version 3.25.  <p>Write the contents of <b>&lt;var&gt;</b> to a file named <b>&lt;name&gt;</b> in the operation directory. This is the same as <b>SOURCE_FROM_CONTENT</b>, but takes the contents from the specified CMake variable, rather than directly, which may be useful when passing arguments through a function which wraps <b>try_compile</b>. The specified <b>&lt;name&gt;</b> is not allowed to contain path components.</p> <p><b>SOURCE_FROM_VAR</b> may be specified multiple times.</p> </dd> 
<dt><b><b>SOURCES_TYPE &lt;type&gt;</b></b></dt> 
<dd>Added in version 3.28.  <p>Sources may be classified using the <b>SOURCES_TYPE</b> argument. Once specified, all subsequent sources specified will be treated as that type until another <b>SOURCES_TYPE</b> is given. Available types are:</p> </dd>
</dl> <dl> 
<dt><b><b>NORMAL</b></b></dt> 
<dd>Sources are not added to any <b>FILE_SET</b> in the generated project.</dd> 
<dt><b><b>CXX_MODULE</b></b></dt> 
<dd>Added in version 3.28.  <p>Sources are added to a <b>FILE_SET</b> of type <b>CXX_MODULES</b> in the generated project.</p> </dd>
</dl>
<p>The default type of sources is <b>NORMAL</b>.</p>
<dl> 
<dt><b><b>&lt;LANG&gt;_STANDARD &lt;std&gt;</b></b></dt> 
<dd>Added in version 3.8.  <p>Specify the <b>C_STANDARD</b> &lt;#prop_tgt:C_STANDARD&gt;, <b>CXX_STANDARD</b> &lt;#prop_tgt:CXX_STANDARD&gt;, <b>OBJC_STANDARD</b> &lt;#prop_tgt:OBJC_STANDARD&gt;, <b>OBJCXX_STANDARD</b> &lt;#prop_tgt:OBJCXX_STANDARD&gt;, or <b>CUDA_STANDARD</b> &lt;#prop_tgt:CUDA_STANDARD&gt; target property of the generated project.</p> </dd> 
<dt><b><b>&lt;LANG&gt;_STANDARD_REQUIRED &lt;bool&gt;</b></b></dt> 
<dd>Added in version 3.8.  <p>Specify the <b>C_STANDARD_REQUIRED</b> &lt;#prop_tgt:C_STANDARD_REQUIRED&gt;, <b>CXX_STANDARD_REQUIRED</b> &lt;#prop_tgt:CXX_STANDARD_REQUIRED&gt;, <b>OBJC_STANDARD_REQUIRED</b> &lt;#prop_tgt:OBJC_STANDARD_REQUIRED&gt;, <b>OBJCXX_STANDARD_REQUIRED</b> &lt;#prop_tgt:OBJCXX_STANDARD_REQUIRED&gt;,or <b>CUDA_STANDARD_REQUIRED</b> &lt;#prop_tgt:CUDA_STANDARD_REQUIRED&gt; target property of the generated project.</p> </dd> 
<dt><b><b>&lt;LANG&gt;_EXTENSIONS &lt;bool&gt;</b></b></dt> 
<dd>Added in version 3.8.  <p>Specify the <b>C_EXTENSIONS</b> &lt;#prop_tgt:C_EXTENSIONS&gt;, <b>CXX_EXTENSIONS</b> &lt;#prop_tgt:CXX_EXTENSIONS&gt;, <b>OBJC_EXTENSIONS</b> &lt;#prop_tgt:OBJC_EXTENSIONS&gt;, <b>OBJCXX_EXTENSIONS</b> &lt;#prop_tgt:OBJCXX_EXTENSIONS&gt;, or <b>CUDA_EXTENSIONS</b> &lt;#prop_tgt:CUDA_EXTENSIONS&gt; target property of the generated project.</p> </dd>
</dl><h3>Other Behavior Settings</h3>
<p>Added in version 3.4: If set, the following variables are passed in to the generated try_compile CMakeLists.txt to initialize compile target properties with default values:</p> <ul> <li><b>CMAKE_CUDA_RUNTIME_LIBRARY</b> &lt;#variable:CMAKE_CUDA_RUNTIME_LIBRARY&gt;</li> <li><b>CMAKE_ENABLE_EXPORTS</b> &lt;#variable:CMAKE_ENABLE_EXPORTS&gt;</li> <li><b>CMAKE_EXECUTABLE_ENABLE_EXPORTS</b> &lt;#variable:CMAKE_EXECUTABLE_ENABLE_EXPORTS&gt;</li> <li><b>CMAKE_SHARED_LIBRARY_ENABLE_EXPORTS</b> &lt;#variable:CMAKE_SHARED_LIBRARY_ENABLE_EXPORTS&gt;</li> <li><b>CMAKE_EXE_LINKER_FLAGS</b> &lt;#variable:CMAKE_EXE_LINKER_FLAGS&gt;, unless using CMake versions prior to 4.0 without policy <b>CMP0056</b> &lt;#policy:CMP0056&gt; set to <b>NEW</b></li> <li><b>CMAKE_&lt;LANG&gt;_LINK_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS&gt;, unless using CMake versions prior to 4.3 without policy <b>CMP0210</b> &lt;#policy:CMP0210&gt; set to <b>NEW</b></li> <li><b>CMAKE_LINK_SEARCH_START_STATIC</b> &lt;#variable:CMAKE_LINK_SEARCH_START_STATIC&gt;</li> <li><b>CMAKE_LINK_SEARCH_END_STATIC</b> &lt;#variable:CMAKE_LINK_SEARCH_END_STATIC&gt;</li> <li><b>CMAKE_MSVC_RUNTIME_LIBRARY</b> &lt;#variable:CMAKE_MSVC_RUNTIME_LIBRARY&gt;</li> <li><b>CMAKE_POSITION_INDEPENDENT_CODE</b> &lt;#variable:CMAKE_POSITION_INDEPENDENT_CODE&gt;</li> <li><b>CMAKE_WATCOM_RUNTIME_LIBRARY</b> &lt;#variable:CMAKE_WATCOM_RUNTIME_LIBRARY&gt;</li>
</ul>
<p>Changed in version 3.14: If <b>CMP0083</b> &lt;#policy:CMP0083&gt; is set to <b>NEW</b>, then in order to obtain correct behavior at link time, the <b>check_pie_supported()</b> command from the <b>CheckPIESupported</b> &lt;#module:CheckPIESupported&gt; module must be called before using the <b>try_compile</b> command.</p>

<p>Some policies are set automatically in the generated test project as needed to honor the state of the calling project:</p> <ul> <li><b>CMP0065</b> &lt;#policy:CMP0065&gt; (in CMake versions prior to 4.0)</li> <li><b>CMP0083</b> &lt;#policy:CMP0083&gt;</li> <li><b>CMP0091</b> &lt;#policy:CMP0091&gt;</li> <li><b>CMP0104</b> &lt;#policy:CMP0104&gt;</li> <li><b>CMP0123</b> &lt;#policy:CMP0123&gt;</li> <li><b>CMP0126</b> &lt;#policy:CMP0126&gt;</li> <li><b>CMP0128</b> &lt;#policy:CMP0128&gt;</li> <li><b>CMP0136</b> &lt;#policy:CMP0136&gt;</li> <li><b>CMP0141</b> &lt;#policy:CMP0141&gt;</li> <li><b>CMP0155</b> &lt;#policy:CMP0155&gt;</li> <li><b>CMP0157</b> &lt;#policy:CMP0157&gt;</li> <li><b>CMP0181</b> &lt;#policy:CMP0181&gt;</li> <li><b>CMP0184</b> &lt;#policy:CMP0184&gt;</li> <li><b>CMP0210</b> &lt;#policy:CMP0210&gt;</li>
</ul><p>Set variable <b>CMAKE_TRY_COMPILE_CONFIGURATION</b> &lt;#variable:CMAKE_TRY_COMPILE_CONFIGURATION&gt; to choose a build configuration:</p> <ul> <li>For multi-config generators, this selects which configuration to build.</li> <li>For single-config generators, this sets <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; in the test project.</li>
</ul><p>Added in version 3.6: Set the <b>CMAKE_TRY_COMPILE_TARGET_TYPE</b> &lt;#variable:CMAKE_TRY_COMPILE_TARGET_TYPE&gt; variable to specify the type of target used for the source file signature.</p>

<p>Added in version 3.6: Set the <b>CMAKE_TRY_COMPILE_PLATFORM_VARIABLES</b> &lt;#variable:CMAKE_TRY_COMPILE_PLATFORM_VARIABLES&gt; variable to specify variables that must be propagated into the test project. This variable is meant for use only in toolchain files and is only honored by the <b>try_compile()</b> command for the source files form, not when given a whole project.</p>

<p>Changed in version 3.8: If <b>CMP0067</b> &lt;#policy:CMP0067&gt; is set to <b>NEW</b>, or any of the <b>&lt;LANG&gt;_STANDARD</b>, <b>&lt;LANG&gt;_STANDARD_REQUIRED</b>, or <b>&lt;LANG&gt;_EXTENSIONS</b> options are used, then the language standard variables are honored:</p> <ul> <li><b>CMAKE_C_STANDARD</b> &lt;#variable:CMAKE_C_STANDARD&gt;</li> <li><b>CMAKE_C_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_C_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_C_EXTENSIONS</b> &lt;#variable:CMAKE_C_EXTENSIONS&gt;</li> <li><b>CMAKE_CXX_STANDARD</b> &lt;#variable:CMAKE_CXX_STANDARD&gt;</li> <li><b>CMAKE_CXX_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_CXX_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_CXX_EXTENSIONS</b> &lt;#variable:CMAKE_CXX_EXTENSIONS&gt;</li> <li><b>CMAKE_OBJC_STANDARD</b> &lt;#variable:CMAKE_OBJC_STANDARD&gt;</li> <li><b>CMAKE_OBJC_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_OBJC_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_OBJC_EXTENSIONS</b> &lt;#variable:CMAKE_OBJC_EXTENSIONS&gt;</li> <li><b>CMAKE_OBJCXX_STANDARD</b> &lt;#variable:CMAKE_OBJCXX_STANDARD&gt;</li> <li><b>CMAKE_OBJCXX_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_OBJCXX_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_OBJCXX_EXTENSIONS</b> &lt;#variable:CMAKE_OBJCXX_EXTENSIONS&gt;</li> <li><b>CMAKE_CUDA_STANDARD</b> &lt;#variable:CMAKE_CUDA_STANDARD&gt;</li> <li><b>CMAKE_CUDA_STANDARD_REQUIRED</b> &lt;#variable:CMAKE_CUDA_STANDARD_REQUIRED&gt;</li> <li><b>CMAKE_CUDA_EXTENSIONS</b> &lt;#variable:CMAKE_CUDA_EXTENSIONS&gt;</li>
</ul><p>Their values are used to set the corresponding target properties in the generated project (unless overridden by an explicit option).</p>

<p>Changed in version 3.14: For the <b>Green Hills MULTI</b> &lt;#generator:Green Hills MULTI&gt; generator, the GHS toolset and target system customization cache variables are also propagated into the test project.</p>

<p>Added in version 3.24: The <b>CMAKE_TRY_COMPILE_NO_PLATFORM_VARIABLES</b> &lt;#variable:CMAKE_TRY_COMPILE_NO_PLATFORM_VARIABLES&gt; variable may be set to disable passing platform variables into the test project.</p>

<p>Added in version 3.25: If <b>CMP0141</b> &lt;#policy:CMP0141&gt; is set to <b>NEW</b>, one can use <b>CMAKE_MSVC_DEBUG_INFORMATION_FORMAT</b> &lt;#variable:CMAKE_MSVC_DEBUG_INFORMATION_FORMAT&gt; to specify the MSVC debug information format.</p>

<p>Added in version 3.30: If the <b>PROPAGATE_TOP_LEVEL_INCLUDES_TO_TRY_COMPILE</b> &lt;#prop_gbl:PROPAGATE_TOP_LEVEL_INCLUDES_TO_TRY_COMPILE&gt; global property is set to true, <b>CMAKE_PROJECT_TOP_LEVEL_INCLUDES</b> &lt;#variable:CMAKE_PROJECT_TOP_LEVEL_INCLUDES&gt; is propagated into the test project's build configuration when using the whole-project signature.</p>

<p>Added in version 4.0: If <b>CMP0184</b> &lt;#policy:CMP0184&gt; is set to <b>NEW</b>, one can use <b>CMAKE_MSVC_RUNTIME_CHECKS</b> &lt;#variable:CMAKE_MSVC_RUNTIME_CHECKS&gt; to specify the enabled MSVC runtime checks.</p>

<p>Added in version 4.3: If <b>CMP0210</b> &lt;#policy:CMP0210&gt; is set to <b>NEW</b>, <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS&gt; and <b>CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;</b> &lt;#variable:CMAKE_&lt;LANG&gt;_LINK_FLAGS_&lt;CONFIG&gt;&gt; are propagated into the test project's build configuration.</p>
 <h3>See Also</h3> <dl> 
<dt>•</dt> 
<dd><b>try_run()</b> &lt;#command:try_run&gt;</dd>
</dl><h3>try_run</h3>
<p>Try compiling and then running some code.</p> <h3>Try Compiling and Running Source Files</h3> 
<pre>try_run(&lt;runResultVar&gt; &lt;compileResultVar&gt;
        [SOURCES_TYPE &lt;type&gt;]
        {SOURCES &lt;srcfile&gt;...                 |
         SOURCE_FROM_CONTENT &lt;name&gt; &lt;content&gt; |
         SOURCE_FROM_VAR &lt;name&gt; &lt;var&gt;         |
         SOURCE_FROM_FILE &lt;name&gt; &lt;path&gt;       }...
        [LOG_DESCRIPTION &lt;text&gt;]
        [NO_CACHE]
        [NO_LOG]
        [CMAKE_FLAGS &lt;flags&gt;...]
        [COMPILE_DEFINITIONS &lt;defs&gt;...]
        [LINK_OPTIONS &lt;options&gt;...]
        [LINK_LIBRARIES &lt;libs&gt;...]
        [COMPILE_OUTPUT_VARIABLE &lt;var&gt;]
        [COPY_FILE &lt;fileName&gt; [COPY_FILE_ERROR &lt;var&gt;]]
        [&lt;LANG&gt;_STANDARD &lt;std&gt;]
        [&lt;LANG&gt;_STANDARD_REQUIRED &lt;bool&gt;]
        [&lt;LANG&gt;_EXTENSIONS &lt;bool&gt;]
        [RUN_OUTPUT_VARIABLE &lt;var&gt;]
        [RUN_OUTPUT_STDOUT_VARIABLE &lt;var&gt;]
        [RUN_OUTPUT_STDERR_VARIABLE &lt;var&gt;]
        [WORKING_DIRECTORY &lt;var&gt;]
        [ARGS &lt;args&gt;...]
        )
</pre>
<p>Added in version 3.25.</p>

<p>Try building an executable from one or more source files. Build success returns boolean <b>true</b> and build failure returns boolean <b>false</b> in <b>&lt;compileResultVar&gt;</b> (cached unless <b>NO_CACHE</b> is specified). If the build succeeds, this runs the executable and stores the exit code in <b>&lt;runResultVar&gt;</b> (cached unless <b>NO_CACHE</b> is specified). If the executable was built, but failed to run, then <b>&lt;runResultVar&gt;</b> will be set to <b>FAILED_TO_RUN</b>. See command <b>try_compile()</b> &lt;#command:try_compile&gt; for documentation of options common to both commands, and for information on how the test project is constructed to build the source file.</p>
<p>One or more source files must be provided. Additionally, one of <b>SOURCES</b> and/or <b>SOURCE_FROM_*</b> must precede other keywords.</p>
<p>Added in version 3.26: This command records a configure-log try_run event &lt;#try-run-configure-log-event&gt; if the <b>NO_LOG</b> option is not specified.</p>

<p>This command supports an alternate signature for CMake older than 3.25. The signature above is recommended for clarity.</p> 
<pre>try_run(&lt;runResultVar&gt; &lt;compileResultVar&gt;
        &lt;bindir&gt; {&lt;srcfile&gt;|SOURCES &lt;srcfile&gt;...}
        [CMAKE_FLAGS &lt;flags&gt;...]
        [COMPILE_DEFINITIONS &lt;defs&gt;...]
        [LINK_OPTIONS &lt;options&gt;...]
        [LINK_LIBRARIES &lt;libs&gt;...]
        [LINKER_LANGUAGE &lt;lang&gt;]
        [COMPILE_OUTPUT_VARIABLE &lt;var&gt;]
        [COPY_FILE &lt;fileName&gt; [COPY_FILE_ERROR &lt;var&gt;]]
        [&lt;LANG&gt;_STANDARD &lt;std&gt;]
        [&lt;LANG&gt;_STANDARD_REQUIRED &lt;bool&gt;]
        [&lt;LANG&gt;_EXTENSIONS &lt;bool&gt;]
        [RUN_OUTPUT_VARIABLE &lt;var&gt;]
        [OUTPUT_VARIABLE &lt;var&gt;]
        [WORKING_DIRECTORY &lt;var&gt;]
        [ARGS &lt;args&gt;...]
        )
</pre>
<h3>Options</h3>
<p>The options specific to <b>try_run</b> are:</p> <dl> 
<dt><b><b>COMPILE_OUTPUT_VARIABLE &lt;var&gt;</b></b></dt> 
<dd>Report the compile step build output in a given variable.</dd> 
<dt><b><b>OUTPUT_VARIABLE &lt;var&gt;</b></b></dt> 
<dd>Report the compile build output and the output from running the executable in the given variable. This option exists for legacy reasons and is only supported by the old <b>try_run</b> signature. Prefer <b>COMPILE_OUTPUT_VARIABLE</b> and <b>RUN_OUTPUT_VARIABLE</b> instead.</dd> 
<dt><b><b>RUN_OUTPUT_VARIABLE &lt;var&gt;</b></b></dt> 
<dd>Report the output from running the executable in a given variable.</dd> 
<dt><b><b>RUN_OUTPUT_STDOUT_VARIABLE &lt;var&gt;</b></b></dt> 
<dd>Added in version 3.25.  <p>Report the output of stdout from running the executable in a given variable.</p> </dd> 
<dt><b><b>RUN_OUTPUT_STDERR_VARIABLE &lt;var&gt;</b></b></dt> 
<dd>Added in version 3.25.  <p>Report the output of stderr from running the executable in a given variable.</p> </dd> 
<dt><b><b>WORKING_DIRECTORY &lt;var&gt;</b></b></dt> 
<dd>Added in version 3.20.  <p>Run the executable in the given directory. If no <b>WORKING_DIRECTORY</b> is specified, the executable will run in <b>&lt;bindir&gt;</b> or the current build directory.</p> </dd> 
<dt><b><b>ARGS &lt;args&gt;...</b></b></dt> 
<dd>Additional arguments to pass to the executable when running it.</dd>
</dl><h3>Other Behavior Settings</h3>
<p>Set variable <b>CMAKE_TRY_COMPILE_CONFIGURATION</b> &lt;#variable:CMAKE_TRY_COMPILE_CONFIGURATION&gt; to choose a build configuration:</p> <ul> <li>For multi-config generators, this selects which configuration to build.</li> <li>For single-config generators, this sets <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; in the test project.</li>
</ul><h3>Behavior when Cross Compiling</h3>
<p>Added in version 3.3: Use <b>CMAKE_CROSSCOMPILING_EMULATOR</b> when running cross-compiled binaries.</p>

<p>When cross compiling, the executable compiled in the first step usually cannot be run on the build host. The <b>try_run</b> command checks the <b>CMAKE_CROSSCOMPILING</b> &lt;#variable:CMAKE_CROSSCOMPILING&gt; variable to detect whether CMake is in cross-compiling mode. If that is the case, it will still try to compile the executable, but it will not try to run the executable unless the <b>CMAKE_CROSSCOMPILING_EMULATOR</b> &lt;#variable:CMAKE_CROSSCOMPILING_EMULATOR&gt; variable is set. Instead it will create cache variables which must be filled by the user or by presetting them in some CMake script file to the values the executable would have produced if it had been run on its actual target platform. These cache entries are:</p> <dl> 
<dt><b><b>&lt;runResultVar&gt;</b></b></dt> 
<dd>Exit code if the executable were to be run on the target platform.</dd> 
<dt><b><b>&lt;runResultVar&gt;__TRYRUN_OUTPUT</b></b></dt> 
<dd>Output from stdout and stderr if the executable were to be run on the target platform. This is created only if the <b>RUN_OUTPUT_VARIABLE</b> or <b>OUTPUT_VARIABLE</b> option was used.</dd> 
<dt><b><b>&lt;runResultVar&gt;__TRYRUN_OUTPUT_STDOUT</b></b></dt> 
<dd>Added in version 3.25.  <p>Output from stdout if the executable were to be run on the target platform. This is created only if the <b>RUN_OUTPUT_STDOUT_VARIABLE</b> or <b>RUN_OUTPUT_STDERR_VARIABLE</b> option was used.</p> </dd> 
<dt><b><b>&lt;runResultVar&gt;__TRYRUN_OUTPUT_STDERR</b></b></dt> 
<dd>Added in version 3.25.  <p>Output from stderr if the executable were to be run on the target platform. This is created only if the <b>RUN_OUTPUT_STDOUT_VARIABLE</b> or <b>RUN_OUTPUT_STDERR_VARIABLE</b> option was used.</p> </dd>
</dl><p>In order to make cross compiling your project easier, use <b>try_run</b> only if really required. If you use <b>try_run</b>, use the <b>RUN_OUTPUT_STDOUT_VARIABLE</b>, <b>RUN_OUTPUT_STDERR_VARIABLE</b>, <b>RUN_OUTPUT_VARIABLE</b> or <b>OUTPUT_VARIABLE</b> options only if really required. Using them will require that when cross-compiling, the cache variables will have to be set manually to the output of the executable. You can also &quot;guard&quot; the calls to <b>try_run</b> with an <b>if()</b> &lt;#command:if&gt; block checking the <b>CMAKE_CROSSCOMPILING</b> &lt;#variable:CMAKE_CROSSCOMPILING&gt; variable and provide an easy-to-preset alternative for this case.</p> <h2>CTEST COMMANDS</h2>
<p>These commands are available only in CTest scripts.</p> <h3>ctest_build</h3>
<p>Perform the CTest Build Step &lt;#ctest-build-step&gt; as a Dashboard Client &lt;#dashboard-client&gt;.</p> 
<pre>ctest_build([BUILD &lt;build-dir&gt;] [APPEND]
            [CONFIGURATION &lt;config&gt;]
            [PARALLEL_LEVEL &lt;parallel&gt;]
            [FLAGS &lt;flags&gt;]
            [PROJECT_NAME &lt;project-name&gt;]
            [TARGET &lt;target-name&gt;]
            [NUMBER_ERRORS &lt;num-err-var&gt;]
            [NUMBER_WARNINGS &lt;num-warn-var&gt;]
            [RETURN_VALUE &lt;result-var&gt;]
            [CAPTURE_CMAKE_ERROR &lt;result-var&gt;]
            )
</pre>
<p>Build the project and store results in <b>Build.xml</b> for submission with the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; command.</p>
<p>The <b>CTEST_BUILD_COMMAND</b> &lt;#variable:CTEST_BUILD_COMMAND&gt; variable may be set to explicitly specify the build command line. Otherwise the build command line is computed automatically based on the options given.</p>
<p>The options are:</p> <dl> 
<dt><b><b>BUILD &lt;build-dir&gt;</b></b></dt> 
<dd>Specify the top-level build directory. If not given, the <b>CTEST_BINARY_DIRECTORY</b> &lt;#variable:CTEST_BINARY_DIRECTORY&gt; variable is used.</dd> 
<dt><b><b>APPEND</b></b></dt> 
<dd>Mark <b>Build.xml</b> for append to results previously submitted to a dashboard server since the last <b>ctest_start()</b> &lt;#command:ctest_start&gt; call. Append semantics are defined by the dashboard server in use. This does <i>not</i> cause results to be appended to a <b>.xml</b> file produced by a previous call to this command.</dd> 
<dt><b><b>CONFIGURATION &lt;config&gt;</b></b></dt> 
<dd>Specify the build configuration (e.g. <b>Debug</b>). If not specified the <b>CTEST_BUILD_CONFIGURATION</b> variable will be checked. Otherwise the <b>-C &lt;cfg&gt;</b> &lt;#cmdoption-ctest-C&gt; option given to the <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; command will be used, if any.</dd> 
<dt><b><b>PARALLEL_LEVEL &lt;parallel&gt;</b></b></dt> 
<dd>Added in version 3.21.  <p>Specify the parallel level of the underlying build system. If not specified, the <b>CMAKE_BUILD_PARALLEL_LEVEL</b> &lt;#envvar:CMAKE_BUILD_PARALLEL_LEVEL&gt; environment variable will be checked.</p> </dd> 
<dt><b><b>FLAGS &lt;flags&gt;</b></b></dt> 
<dd>Pass additional arguments to the underlying build command. If not specified the <b>CTEST_BUILD_FLAGS</b> variable will be checked. This can, e.g., be used to trigger a parallel build using the <b>-j</b> option of <b>make</b>. See the <b>ProcessorCount</b> &lt;#module:ProcessorCount&gt; module for an example.</dd> 
<dt><b><b>PROJECT_NAME &lt;project-name&gt;</b></b></dt> 
<dd>Ignored since CMake 3.0. <p>Changed in version 3.14: This value is no longer required.</p>  </dd> 
<dt><b><b>TARGET &lt;target-name&gt;</b></b></dt> 
<dd>Specify the name of a target to build. If not specified the <b>CTEST_BUILD_TARGET</b> variable will be checked. Otherwise the default target will be built. This is the &quot;all&quot; target (called <b>ALL_BUILD</b> in Visual Studio Generators &lt;#visual-studio-generators&gt;).</dd> 
<dt><b><b>NUMBER_ERRORS &lt;num-err-var&gt;</b></b></dt> 
<dd>Store the number of build errors detected in the given variable.</dd> 
<dt><b><b>NUMBER_WARNINGS &lt;num-warn-var&gt;</b></b></dt> 
<dd>Store the number of build warnings detected in the given variable.</dd> 
<dt><b><b>RETURN_VALUE &lt;result-var&gt;</b></b></dt> 
<dd>Store the return value of the native build tool in the given variable.</dd> 
<dt><b><b>CAPTURE_CMAKE_ERROR &lt;result-var&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>Store in the <b>&lt;result-var&gt;</b> variable -1 if there are any errors running the command and prevent ctest from returning non-zero if an error occurs.</p> </dd> 
<dt><b><b>QUIET</b></b></dt> 
<dd>Added in version 3.3.  <p>Suppress any CTest-specific non-error output that would have been printed to the console otherwise. The summary of warnings / errors, as well as the output from the native build tool is unaffected by this option.</p> </dd>
</dl><h3>ctest_configure</h3>
<p>Perform the CTest Configure Step &lt;#ctest-configure-step&gt; as a Dashboard Client &lt;#dashboard-client&gt;.</p> 
<pre>ctest_configure([BUILD &lt;build-dir&gt;] [SOURCE &lt;source-dir&gt;] [APPEND]
                [OPTIONS &lt;options&gt;] [RETURN_VALUE &lt;result-var&gt;] [QUIET]
                [CAPTURE_CMAKE_ERROR &lt;result-var&gt;])
</pre>
<p>Configure the project build tree and record results in <b>Configure.xml</b> for submission with the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; command.</p>
<p>The options are:</p> <dl> 
<dt><b><b>BUILD &lt;build-dir&gt;</b></b></dt> 
<dd>Specify the top-level build directory. If not given, the <b>CTEST_BINARY_DIRECTORY</b> &lt;#variable:CTEST_BINARY_DIRECTORY&gt; variable is used.</dd> 
<dt><b><b>SOURCE &lt;source-dir&gt;</b></b></dt> 
<dd>Specify the source directory. If not given, the <b>CTEST_SOURCE_DIRECTORY</b> &lt;#variable:CTEST_SOURCE_DIRECTORY&gt; variable is used.</dd> 
<dt><b><b>APPEND</b></b></dt> 
<dd>Mark <b>Configure.xml</b> for append to results previously submitted to a dashboard server since the last <b>ctest_start()</b> &lt;#command:ctest_start&gt; call. Append semantics are defined by the dashboard server in use. This does <i>not</i> cause results to be appended to a <b>.xml</b> file produced by a previous call to this command.</dd> 
<dt><b><b>OPTIONS &lt;options&gt;</b></b></dt> 
<dd>Specify command-line arguments to pass to the configuration tool.</dd> 
<dt><b><b>RETURN_VALUE &lt;result-var&gt;</b></b></dt> 
<dd>Store in the <b>&lt;result-var&gt;</b> variable the return value of the native configuration tool.</dd> 
<dt><b><b>CAPTURE_CMAKE_ERROR &lt;result-var&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>Store in the <b>&lt;result-var&gt;</b> variable -1 if there are any errors running the command and prevent ctest from returning non-zero if an error occurs.</p> </dd> 
<dt><b><b>QUIET</b></b></dt> 
<dd>Added in version 3.3.  <p>Suppress any CTest-specific non-error messages that would have otherwise been printed to the console. Output from the underlying configure command is not affected.</p> </dd>
</dl><h3>ctest_coverage</h3>
<p>Perform the CTest Coverage Step &lt;#ctest-coverage-step&gt; as a Dashboard Client &lt;#dashboard-client&gt;.</p> 
<pre>ctest_coverage([BUILD &lt;build-dir&gt;] [APPEND]
               [LABELS &lt;label&gt;...]
               [RETURN_VALUE &lt;result-var&gt;]
               [CAPTURE_CMAKE_ERROR &lt;result-var&gt;]
               [QUIET]
               )
</pre>
<p>Collect coverage tool results and stores them in <b>Coverage.xml</b> for submission with the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; command.</p>
<p>The options are:</p> <dl> 
<dt><b><b>BUILD &lt;build-dir&gt;</b></b></dt> 
<dd>Specify the top-level build directory. If not given, the <b>CTEST_BINARY_DIRECTORY</b> &lt;#variable:CTEST_BINARY_DIRECTORY&gt; variable is used.</dd> 
<dt><b><b>APPEND</b></b></dt> 
<dd>Mark <b>Coverage.xml</b> for append to results previously submitted to a dashboard server since the last <b>ctest_start()</b> &lt;#command:ctest_start&gt; call. Append semantics are defined by the dashboard server in use. This does <i>not</i> cause results to be appended to a <b>.xml</b> file produced by a previous call to this command.</dd> 
<dt><b><b>LABELS</b></b></dt> 
<dd>Filter the coverage report to include only source files labeled with at least one of the labels specified.</dd> 
<dt><b><b>RETURN_VALUE &lt;result-var&gt;</b></b></dt> 
<dd>Store in the <b>&lt;result-var&gt;</b> variable <b>0</b> if coverage tools ran without error and non-zero otherwise.</dd> 
<dt><b><b>CAPTURE_CMAKE_ERROR &lt;result-var&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>Store in the <b>&lt;result-var&gt;</b> variable -1 if there are any errors running the command and prevent ctest from returning non-zero if an error occurs.</p> </dd> 
<dt><b><b>QUIET</b></b></dt> 
<dd>Added in version 3.3.  <p>Suppress any CTest-specific non-error output that would have been printed to the console otherwise. The summary indicating how many lines of code were covered is unaffected by this option.</p> </dd>
</dl><h3>ctest_empty_binary_directory</h3>
<p>empties the binary directory</p> 
<pre>ctest_empty_binary_directory(&lt;directory&gt;)
</pre>
<p>Removes a binary directory. This command will perform some checks prior to deleting the directory in an attempt to avoid malicious or accidental directory deletion.</p> <h3>ctest_memcheck</h3>
<p>Perform the CTest MemCheck Step &lt;#ctest-memcheck-step&gt; as a Dashboard Client &lt;#dashboard-client&gt;.</p> 
<pre>ctest_memcheck([BUILD &lt;build-dir&gt;] [APPEND]
               [START &lt;start-number&gt;]
               [END &lt;end-number&gt;]
               [STRIDE &lt;stride-number&gt;]
               [EXCLUDE &lt;exclude-regex&gt;]
               [INCLUDE &lt;include-regex&gt;]
               [EXCLUDE_LABEL &lt;label-exclude-regex&gt;]
               [INCLUDE_LABEL &lt;label-include-regex&gt;]
               [EXCLUDE_FIXTURE &lt;regex&gt;]
               [EXCLUDE_FIXTURE_SETUP &lt;regex&gt;]
               [EXCLUDE_FIXTURE_CLEANUP &lt;regex&gt;]
               [PARALLEL_LEVEL &lt;level&gt;]
               [RESOURCE_SPEC_FILE &lt;file&gt;]
               [TEST_LOAD &lt;threshold&gt;]
               [SCHEDULE_RANDOM &lt;ON|OFF&gt;]
               [STOP_ON_FAILURE]
               [STOP_TIME &lt;time-of-day&gt;]
               [RETURN_VALUE &lt;result-var&gt;]
               [CAPTURE_CMAKE_ERROR &lt;result-var&gt;]
               [REPEAT &lt;mode&gt;:&lt;n&gt;]
               [OUTPUT_JUNIT &lt;file&gt;]
               [DEFECT_COUNT &lt;defect-count-var&gt;]
               [QUIET]
               )
</pre>
<p>Run tests with a dynamic analysis tool and store results in <b>MemCheck.xml</b> for submission with the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; command.</p>
<p>Most options are the same as those for the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command.</p>
<p>The options unique to this command are:</p> <dl> 
<dt><b><b>DEFECT_COUNT &lt;defect-count-var&gt;</b></b></dt> 
<dd>Added in version 3.8.  <p>Store in the <b>&lt;defect-count-var&gt;</b> the number of defects found.</p> </dd>
</dl><h3>ctest_read_custom_files</h3>
<p>read CTestCustom files.</p> 
<pre>ctest_read_custom_files(&lt;directory&gt;...)
</pre>
<p>Read all the CTestCustom.ctest or CTestCustom.cmake files from the given directory.</p>
<p>By default, invoking <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; without a script will read custom files from the binary directory.</p> <h3>ctest_run_script</h3>
<p>runs a <b>ctest -S</b> &lt;#cmdoption-ctest-S&gt; script</p> 
<pre>ctest_run_script([NEW_PROCESS] script_file_name script_file_name1
            script_file_name2 ... [RETURN_VALUE var])
</pre>
<p>Runs a script or scripts much like if it was run from <b>ctest -S</b> &lt;#cmdoption-ctest-S&gt;. If <b>NEW_PROCESS</b> is specified then each script will be run in a separate process. If <b>RETURN_VALUE</b> is specified the return value of the last script run will be put into <b>var</b>.</p> <h3>ctest_sleep</h3>
<p>sleeps for some amount of time</p> 
<pre>ctest_sleep(&lt;seconds&gt;)
</pre>
<p>Sleep for given number of seconds.</p> 
<pre>ctest_sleep(&lt;time1&gt; &lt;duration&gt; &lt;time2&gt;)
</pre>
<p>Sleep for t=(time1 + duration - time2) seconds if t &gt; 0.</p> <h3>ctest_start</h3>
<p>Starts the testing for a given model</p> 
<pre>ctest_start(&lt;model&gt; [&lt;source&gt; [&lt;binary&gt;]] [GROUP &lt;group&gt;] [QUIET])
ctest_start([&lt;model&gt; [&lt;source&gt; [&lt;binary&gt;]]] [GROUP &lt;group&gt;] APPEND [QUIET])
</pre>
<p>Starts the testing for a given model. The command should be called after the binary directory is initialized.</p>
<p>The parameters are as follows:</p> <dl> 
<dt><b><b>&lt;model&gt;</b></b></dt> 
<dd>Set the dashboard model. Must be one of <b>Experimental</b>, <b>Continuous</b>, or <b>Nightly</b>. This parameter is required unless <b>APPEND</b> is specified.</dd> 
<dt><b><b>&lt;source&gt;</b></b></dt> 
<dd>Set the source directory. If not specified, the value of <b>CTEST_SOURCE_DIRECTORY</b> &lt;#variable:CTEST_SOURCE_DIRECTORY&gt; is used instead.</dd> 
<dt><b><b>&lt;binary&gt;</b></b></dt> 
<dd>Set the binary directory. If not specified, the value of <b>CTEST_BINARY_DIRECTORY</b> &lt;#variable:CTEST_BINARY_DIRECTORY&gt; is used instead.</dd> 
<dt><b><b>GROUP &lt;group&gt;</b></b></dt> 
<dd>If <b>GROUP</b> is used, the submissions will go to the specified group on the CDash server. If no <b>GROUP</b> is specified, the name of the model is used by default. <p>Changed in version 3.16: This replaces the deprecated option <b>TRACK</b>. Despite the name change its behavior is unchanged.</p>  </dd> 
<dt><b><b>APPEND</b></b></dt> 
<dd>If <b>APPEND</b> is used, the existing <b>TAG</b> is used rather than creating a new one based on the current time stamp. If you use <b>APPEND</b>, you can omit the <b>&lt;model&gt;</b> and <b>GROUP &lt;group&gt;</b> parameters, because they will be read from the generated <b>TAG</b> file. For example:</dd>
</dl> 
<pre>ctest_start(Experimental GROUP GroupExperimental)
</pre>
<p>Later, in another <b>ctest -S</b> &lt;#cmdoption-ctest-S&gt; script:</p> 
<pre>ctest_start(APPEND)
</pre>
<p>When the second script runs <b>ctest_start(APPEND)</b>, it will read the <b>Experimental</b> model and <b>GroupExperimental</b> group from the <b>TAG</b> file generated by the first <b>ctest_start()</b> command. Please note that if you call <b>ctest_start(APPEND)</b> and specify a different model or group than in the first <b>ctest_start()</b> command, a warning will be issued, and the new model and group will be used.</p>
<dl> 
<dt><b><b>QUIET</b></b></dt> 
<dd>Added in version 3.3.  <p>If <b>QUIET</b> is used, CTest will suppress any non-error messages that it otherwise would have printed to the console.</p> </dd>
</dl><p>The parameters for <b>ctest_start()</b> can be issued in any order, with the exception that <b>&lt;model&gt;</b>, <b>&lt;source&gt;</b>, and <b>&lt;binary&gt;</b> have to appear in that order with respect to each other. The following are all valid and equivalent:</p> 
<pre>ctest_start(Experimental path/to/source path/to/binary GROUP SomeGroup QUIET APPEND)
ctest_start(GROUP SomeGroup Experimental QUIET path/to/source APPEND path/to/binary)
ctest_start(APPEND QUIET Experimental path/to/source GROUP SomeGroup path/to/binary)
</pre>
<p>However, for the sake of readability, it is recommended that you order your parameters in the order listed at the top of this page.</p>
<p>If the <b>CTEST_CHECKOUT_COMMAND</b> &lt;#variable:CTEST_CHECKOUT_COMMAND&gt; variable is set, its content is treated as command-line. The command is invoked with the current working directory set to the parent of the source directory, even if the source directory already exists. This can be used to create the source tree from a version control repository.</p> <h3>ctest_submit</h3>
<p>Perform the CTest Submit Step &lt;#ctest-submit-step&gt; as a Dashboard Client &lt;#dashboard-client&gt;.</p> 
<pre>ctest_submit([PARTS &lt;part&gt;...] [FILES &lt;file&gt;...]
             [SUBMIT_URL &lt;url&gt;]
             [BUILD_ID &lt;result-var&gt;]
             [HTTPHEADER &lt;header&gt;]
             [RETRY_COUNT &lt;count&gt;]
             [RETRY_DELAY &lt;delay&gt;]
             [RETURN_VALUE &lt;result-var&gt;]
             [CAPTURE_CMAKE_ERROR &lt;result-var&gt;]
             [QUIET]
             )
</pre>
<p>Submit results to a dashboard server. By default all available parts are submitted.</p>
<p>The options are:</p> <dl> 
<dt><b><b>PARTS &lt;part&gt;...</b></b></dt> 
<dd>Specify a subset of parts to submit. Valid part names are:</dd>
</dl> <ul> <li><b>Start</b> - nothing.</li> <li><b>Update</b> - <b>ctest_update()</b> &lt;#command:ctest_update&gt; results, in <b>Update.xml</b>.</li> <li><b>Configure</b> - <b>ctest_configure()</b> &lt;#command:ctest_configure&gt; results, in <b>Configure.xml</b>.</li> <li><b>Build</b> - <b>ctest_build()</b> &lt;#command:ctest_build&gt; results, in <b>Build.xml</b>.</li> <li><b>Test</b> - <b>ctest_test()</b> &lt;#command:ctest_test&gt; results, in <b>Test.xml</b>.</li> <li><b>Coverage</b> - <b>ctest_coverage()</b> &lt;#command:ctest_coverage&gt; results, in <b>Coverage.xml</b>.</li> <li><b>MemCheck</b> - <b>ctest_memcheck()</b> &lt;#command:ctest_memcheck&gt; results, in <b>DynamicAnalysis.xml</b> and <b>DynamicAnalysis-Test.xml</b>.</li> <li><b>Notes</b> - Files listed by <b>CTEST_NOTES_FILES</b> &lt;#variable:CTEST_NOTES_FILES&gt;, in <b>Notes.xml</b>.</li> <li><b>ExtraFiles</b> - Files listed by <b>CTEST_EXTRA_SUBMIT_FILES</b> &lt;#variable:CTEST_EXTRA_SUBMIT_FILES&gt;.</li> <li><b>Upload</b> - Files prepared for upload by <b>ctest_upload()</b> &lt;#command:ctest_upload&gt;, in <b>Upload.xml</b>.</li> <li><b>Submit</b> - nothing.</li> <li><b>Done</b> - Build is complete, in <b>Done.xml</b>.</li>
</ul>
<dl> 
<dt><b><b>FILES &lt;file&gt;...</b></b></dt> 
<dd>Specify an explicit list of specific files to be submitted. Each individual file must exist at the time of the call.</dd> 
<dt><b><b>SUBMIT_URL &lt;url&gt;</b></b></dt> 
<dd>Added in version 3.14.  <p>The <b>http</b> or <b>https</b> URL of the dashboard server to send the submission to. If not given, the <b>CTEST_SUBMIT_URL</b> &lt;#variable:CTEST_SUBMIT_URL&gt; variable is used.</p> </dd> 
<dt><b><b>BUILD_ID &lt;result-var&gt;</b></b></dt> 
<dd>Added in version 3.15.  <p>Store in the <b>&lt;result-var&gt;</b> variable the ID assigned to this build by CDash.</p> </dd> 
<dt><b><b>HTTPHEADER &lt;HTTP-header&gt;</b></b></dt> 
<dd>Added in version 3.9.  <p>Specify HTTP header to be included in the request to CDash during submission. For example, CDash can be configured to only accept submissions from authenticated clients. In this case, you should provide a bearer token in your header:</p> </dd>
</dl> 
<pre>ctest_submit(HTTPHEADER &quot;Authorization: Bearer &lt;auth-token&gt;&quot;)
</pre>
<p>This suboption can be repeated several times for multiple headers.</p>
<dl> 
<dt><b><b>RETRY_COUNT &lt;count&gt;</b></b></dt> 
<dd>Specify how many times to retry a timed-out submission.</dd> 
<dt><b><b>RETRY_DELAY &lt;delay&gt;</b></b></dt> 
<dd>Specify how long (in seconds) to wait after a timed-out submission before attempting to re-submit.</dd> 
<dt><b><b>RETURN_VALUE &lt;result-var&gt;</b></b></dt> 
<dd>Store in the <b>&lt;result-var&gt;</b> variable <b>0</b> for success and non-zero on failure.</dd> 
<dt><b><b>CAPTURE_CMAKE_ERROR &lt;result-var&gt;</b></b></dt> 
<dd>Added in version 3.13.  <p>Store in the <b>&lt;result-var&gt;</b> variable -1 if there are any errors running the command and prevent ctest from returning non-zero if an error occurs.</p> </dd> 
<dt><b><b>QUIET</b></b></dt> 
<dd>Added in version 3.3.  <p>Suppress all non-error messages that would have otherwise been printed to the console.</p> </dd>
</dl><h3>Submit to CDash Upload API</h3>
<p>Added in version 3.2.</p>
 
<pre>ctest_submit(CDASH_UPLOAD &lt;file&gt; [CDASH_UPLOAD_TYPE &lt;type&gt;]
             [SUBMIT_URL &lt;url&gt;]
             [BUILD_ID &lt;result-var&gt;]
             [HTTPHEADER &lt;header&gt;]
             [RETRY_COUNT &lt;count&gt;]
             [RETRY_DELAY &lt;delay&gt;]
             [RETURN_VALUE &lt;result-var&gt;]
             [QUIET])
</pre>
<p>This second signature is used to upload files to CDash via the CDash file upload API. The API first sends a request to upload to CDash along with a content hash of the file. If CDash does not already have the file, then it is uploaded. Along with the file, a CDash type string is specified to tell CDash which handler to use to process the data.</p>
<p>This signature interprets options in the same way as the first one.</p>
<p>Added in version 3.8: Added the <b>RETRY_COUNT</b>, <b>RETRY_DELAY</b>, <b>QUIET</b> options.</p>

<p>Added in version 3.9: Added the <b>HTTPHEADER</b> option.</p>

<p>Added in version 3.13: Added the <b>RETURN_VALUE</b> option.</p>

<p>Added in version 3.14: Added the <b>SUBMIT_URL</b> option.</p>

<p>Added in version 3.15: Added the <b>BUILD_ID</b> option.</p>
 <h3>ctest_test</h3>
<p>Perform the CTest Test Step &lt;#ctest-test-step&gt; as a Dashboard Client &lt;#dashboard-client&gt;.</p> 
<pre>ctest_test([BUILD &lt;build-dir&gt;] [APPEND]
           [START &lt;start-number&gt;]
           [END &lt;end-number&gt;]
           [STRIDE &lt;stride-number&gt;]
           [EXCLUDE &lt;exclude-regex&gt;]
           [INCLUDE &lt;include-regex&gt;]
           [EXCLUDE_LABEL &lt;label-exclude-regex&gt;]
           [INCLUDE_LABEL &lt;label-include-regex&gt;]
           [EXCLUDE_FROM_FILE &lt;filename&gt;]
           [INCLUDE_FROM_FILE &lt;filename&gt;]
           [EXCLUDE_FIXTURE &lt;regex&gt;]
           [EXCLUDE_FIXTURE_SETUP &lt;regex&gt;]
           [EXCLUDE_FIXTURE_CLEANUP &lt;regex&gt;]
           [PARALLEL_LEVEL [&lt;level&gt;]]
           [RESOURCE_SPEC_FILE &lt;file&gt;]
           [TEST_LOAD &lt;threshold&gt;]
           [SCHEDULE_RANDOM &lt;ON|OFF&gt;]
           [STOP_ON_FAILURE]
           [STOP_TIME &lt;time-of-day&gt;]
           [RETURN_VALUE &lt;result-var&gt;]
           [CAPTURE_CMAKE_ERROR &lt;result-var&gt;]
           [REPEAT &lt;mode&gt;:&lt;n&gt;]
           [OUTPUT_JUNIT &lt;file&gt;]
           [QUIET]
           )
</pre>
<p>Run tests in the project build tree and store results in <b>Test.xml</b> for submission with the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; command.</p>
<p>The options are:</p> <dl> 
<dt><b><b>BUILD &lt;build-dir&gt;</b></b></dt> 
<dd>Specify the top-level build directory. If not given, the <b>CTEST_BINARY_DIRECTORY</b> &lt;#variable:CTEST_BINARY_DIRECTORY&gt; variable is used.</dd> 
<dt><b><b>APPEND</b></b></dt> 
<dd>Mark <b>Test.xml</b> for append to results previously submitted to a dashboard server since the last <b>ctest_start()</b> &lt;#command:ctest_start&gt; call. Append semantics are defined by the dashboard server in use. This does <i>not</i> cause results to be appended to a <b>.xml</b> file produced by a previous call to this command.</dd> 
<dt><b><b>START &lt;start-number&gt;</b></b></dt> 
<dd>Specify the beginning of a range of test numbers.</dd> 
<dt><b><b>END &lt;end-number&gt;</b></b></dt> 
<dd>Specify the end of a range of test numbers.</dd> 
<dt><b><b>STRIDE &lt;stride-number&gt;</b></b></dt> 
<dd>Specify the stride by which to step across a range of test numbers.</dd> 
<dt><b><b>EXCLUDE &lt;exclude-regex&gt;</b></b></dt> 
<dd>Specify a regular expression matching test names to exclude.</dd> 
<dt><b><b>INCLUDE &lt;include-regex&gt;</b></b></dt> 
<dd>Specify a regular expression matching test names to include. Tests not matching this expression are excluded.</dd> 
<dt><b><b>EXCLUDE_LABEL &lt;label-exclude-regex&gt;</b></b></dt> 
<dd>Specify a regular expression matching test labels to exclude.</dd> 
<dt><b><b>INCLUDE_LABEL &lt;label-include-regex&gt;</b></b></dt> 
<dd>Specify a regular expression matching test labels to include. Tests not matching this expression are excluded.</dd> 
<dt><b><b>EXCLUDE_FROM_FILE &lt;filename&gt;</b></b></dt> 
<dd>Added in version 3.29.  <p>Do NOT run tests listed with their exact name in the given file.</p> </dd> 
<dt><b><b>INCLUDE_FROM_FILE &lt;filename&gt;</b></b></dt> 
<dd>Added in version 3.29.  <p>Only run the tests listed with their exact name in the given file.</p> </dd> 
<dt><b><b>EXCLUDE_FIXTURE &lt;regex&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>If a test in the set of tests to be executed requires a particular fixture, that fixture's setup and cleanup tests would normally be added to the test set automatically. This option prevents adding setup or cleanup tests for fixtures matching the <b>&lt;regex&gt;</b>. Note that all other fixture behavior is retained, including test dependencies and skipping tests that have fixture setup tests that fail.</p> </dd> 
<dt><b><b>EXCLUDE_FIXTURE_SETUP &lt;regex&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>Same as <b>EXCLUDE_FIXTURE</b> except only matching setup tests are excluded.</p> </dd> 
<dt><b><b>EXCLUDE_FIXTURE_CLEANUP &lt;regex&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>Same as <b>EXCLUDE_FIXTURE</b> except only matching cleanup tests are excluded.</p> </dd> 
<dt><b><b>PARALLEL_LEVEL [&lt;level&gt;]</b></b></dt> 
<dd>Run tests in parallel, limited to a given level of parallelism. <p>Added in version 3.29: The <b>&lt;level&gt;</b> may be omitted, or <b>0</b>, to let ctest use a default level of parallelism, or unbounded parallelism, respectively, as documented by the <b>ctest --parallel</b> &lt;#cmdoption-ctest-j&gt; option.</p>  </dd> 
<dt><b><b>RESOURCE_SPEC_FILE &lt;file&gt;</b></b></dt> 
<dd>Added in version 3.16.  <p>Specify a resource specification file &lt;#ctest-resource-specification-file&gt;. See Resource Allocation &lt;#ctest-resource-allocation&gt; for more information.</p> </dd> 
<dt><b><b>TEST_LOAD &lt;threshold&gt;</b></b></dt> 
<dd>Added in version 3.4.  <p>While running tests in parallel, try not to start tests when they may cause the CPU load to pass above a given threshold. If not specified the <b>CTEST_TEST_LOAD</b> &lt;#variable:CTEST_TEST_LOAD&gt; variable will be checked, and then the <b>--test-load</b> &lt;#cmdoption-ctest-test-load&gt; command-line argument to <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;. See also the <b>TestLoad</b> setting in the CTest Test Step &lt;#ctest-test-step&gt;.</p> </dd> 
<dt><b><b>REPEAT &lt;mode&gt;:&lt;n&gt;</b></b></dt> 
<dd>Added in version 3.17.  <p>Run tests repeatedly based on the given <b>&lt;mode&gt;</b> up to <b>&lt;n&gt;</b> times. The modes are:</p> </dd>
</dl> <dl> 
<dt><b><b>UNTIL_FAIL</b></b></dt> 
<dd>Require each test to run <b>&lt;n&gt;</b> times without failing in order to pass. This is useful in finding sporadic failures in test cases.</dd> 
<dt><b><b>UNTIL_PASS</b></b></dt> 
<dd>Allow each test to run up to <b>&lt;n&gt;</b> times in order to pass. Repeats tests if they fail for any reason. This is useful in tolerating sporadic failures in test cases.</dd> 
<dt><b><b>AFTER_TIMEOUT</b></b></dt> 
<dd>Allow each test to run up to <b>&lt;n&gt;</b> times in order to pass. Repeats tests only if they timeout. This is useful in tolerating sporadic timeouts in test cases on busy machines.</dd>
</dl>
<dl> 
<dt><b><b>SCHEDULE_RANDOM &lt;ON|OFF&gt;</b></b></dt> 
<dd>Launch tests in a random order. This may be useful for detecting implicit test dependencies.</dd> 
<dt><b><b>STOP_ON_FAILURE</b></b></dt> 
<dd>Added in version 3.18.  <p>Stop the execution of the tests once one has failed.</p> </dd> 
<dt><b><b>STOP_TIME &lt;time-of-day&gt;</b></b></dt> 
<dd>Specify a time of day at which the tests should all stop running.</dd> 
<dt><b><b>RETURN_VALUE &lt;result-var&gt;</b></b></dt> 
<dd>Store in the <b>&lt;result-var&gt;</b> variable <b>0</b> if all tests passed. Store non-zero if anything went wrong.</dd> 
<dt><b><b>CAPTURE_CMAKE_ERROR &lt;result-var&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>Store in the <b>&lt;result-var&gt;</b> variable -1 if there are any errors running the command and prevent ctest from returning non-zero if an error occurs.</p> </dd> 
<dt><b><b>OUTPUT_JUNIT &lt;file&gt;</b></b></dt> 
<dd>Added in version 3.21.  <p>Write test results to <b>&lt;file&gt;</b> in JUnit XML format. If <b>&lt;file&gt;</b> is a relative path, it will be placed in the build directory. If <b>&lt;file&gt;</b> already exists, it will be overwritten. Note that the resulting JUnit XML file is <b>not</b> uploaded to CDash because it would be redundant with CTest's <b>Test.xml</b> file.</p> </dd> 
<dt><b><b>QUIET</b></b></dt> 
<dd>Added in version 3.3.  <p>Suppress any CTest-specific non-error messages that would have otherwise been printed to the console. Output from the underlying test command is not affected. Summary info detailing the percentage of passing tests is also unaffected by the <b>QUIET</b> option.</p> </dd>
</dl><p>See also the <b>CTEST_CUSTOM_MAXIMUM_PASSED_TEST_OUTPUT_SIZE</b> &lt;#variable:CTEST_CUSTOM_MAXIMUM_PASSED_TEST_OUTPUT_SIZE&gt;, <b>CTEST_CUSTOM_MAXIMUM_FAILED_TEST_OUTPUT_SIZE</b> &lt;#variable:CTEST_CUSTOM_MAXIMUM_FAILED_TEST_OUTPUT_SIZE&gt; and <b>CTEST_CUSTOM_TEST_OUTPUT_TRUNCATION</b> &lt;#variable:CTEST_CUSTOM_TEST_OUTPUT_TRUNCATION&gt; variables, along with their corresponding <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; command line options <b>--test-output-size-passed</b> &lt;#cmdoption-ctest-test-output-size-passed&gt;, <b>--test-output-size-failed</b> &lt;#cmdoption-ctest-test-output-size-failed&gt;, and <b>--test-output-truncation</b> &lt;#cmdoption-ctest-test-output-truncation&gt;.</p> <h3>Additional Test Measurements</h3>
<p>CTest can parse the output of your tests for extra measurements to report to CDash.</p>
<p>When run as a Dashboard Client &lt;#dashboard-client&gt;, CTest will include these custom measurements in the <b>Test.xml</b> file that gets uploaded to CDash.</p>
<p>Check the CDash test measurement documentation &lt;https://github.com/Kitware/CDash/blob/master/docs/test_measurements.md&gt; for more information on the types of test measurements that CDash recognizes.</p>
<p>Added in version 3.22: CTest can parse custom measurements from tags named <b>&lt;CTestMeasurement&gt;</b> or <b>&lt;CTestMeasurementFile&gt;</b>. The older names <b>&lt;DartMeasurement&gt;</b> and <b>&lt;DartMeasurementFile&gt;</b> are still supported.</p>

<p>The following example demonstrates how to output a variety of custom test measurements.</p> 
<pre>std::cout &lt;&lt;
  &quot;&lt;CTestMeasurement type=\&quot;numeric/double\&quot; name=\&quot;score\&quot;&gt;28.3&lt;/CTestMeasurement&gt;&quot;
  &lt;&lt; std::endl;
std::cout &lt;&lt;
  &quot;&lt;CTestMeasurement type=\&quot;text/string\&quot; name=\&quot;color\&quot;&gt;red&lt;/CTestMeasurement&gt;&quot;
  &lt;&lt; std::endl;
std::cout &lt;&lt;
  &quot;&lt;CTestMeasurement type=\&quot;text/link\&quot; name=\&quot;CMake URL\&quot;&gt;https://cmake.org&lt;/CTestMeasurement&gt;&quot;
  &lt;&lt; std::endl;
std::cout &lt;&lt;
  &quot;&lt;CTestMeasurement type=\&quot;text/preformatted\&quot; name=\&quot;Console Output\&quot;&gt;&quot; &lt;&lt;
  &quot;line 1.\n&quot; &lt;&lt;
  &quot;  \033[31;1m line 2. Bold red, and indented!\033[0;0ml\n&quot; &lt;&lt;
  &quot;line 3. Not bold or indented...\n&quot; &lt;&lt;
  &quot;&lt;/CTestMeasurement&gt;&quot; &lt;&lt; std::endl;
</pre>
<h3>Image Measurements</h3>
<p>The following example demonstrates how to upload test images to CDash.</p> 
<pre>std::cout &lt;&lt;
  &quot;&lt;CTestMeasurementFile type=\&quot;image/jpg\&quot; name=\&quot;TestImage\&quot;&gt;&quot; &lt;&lt;
  &quot;/dir/to/test_img.jpg&lt;/CTestMeasurementFile&gt;&quot; &lt;&lt; std::endl;
std::cout &lt;&lt;
  &quot;&lt;CTestMeasurementFile type=\&quot;image/gif\&quot; name=\&quot;ValidImage\&quot;&gt;&quot; &lt;&lt;
  &quot;/dir/to/valid_img.gif&lt;/CTestMeasurementFile&gt;&quot; &lt;&lt; std::endl;
std::cout &lt;&lt;
  &quot;&lt;CTestMeasurementFile type=\&quot;image/png\&quot; name=\&quot;AlgoResult\&quot;&gt;&quot; &lt;&lt;
  &quot;/dir/to/img.png&lt;/CTestMeasurementFile&gt;&quot;
  &lt;&lt; std::endl;
</pre>
<p>Images will be displayed together in an interactive comparison mode on CDash if they are provided with two or more of the following names.</p> <ul> <li><b>TestImage</b></li> <li><b>ValidImage</b></li> <li><b>BaselineImage</b></li> <li><b>DifferenceImage2</b></li>
</ul><p>By convention, <b>TestImage</b> is the image generated by your test, and <b>ValidImage</b> (or <b>BaselineImage</b>) is basis of comparison used to determine if the test passed or failed.</p>
<p>If another image name is used it will be displayed by CDash as a static image separate from the interactive comparison UI.</p> <h3>Attached Files</h3>
<p>Added in version 3.21.</p>

<p>The following example demonstrates how to upload non-image files to CDash.</p> 
<pre>std::cout &lt;&lt;
  &quot;&lt;CTestMeasurementFile type=\&quot;file\&quot; name=\&quot;TestInputData1\&quot;&gt;&quot; &lt;&lt;
  &quot;/dir/to/data1.csv&lt;/CTestMeasurementFile&gt;\n&quot;                   &lt;&lt;
  &quot;&lt;CTestMeasurementFile type=\&quot;file\&quot; name=\&quot;TestInputData2\&quot;&gt;&quot; &lt;&lt;
  &quot;/dir/to/data2.csv&lt;/CTestMeasurementFile&gt;&quot;                     &lt;&lt; std::endl;
</pre>
<p>If the name of the file to upload is known at configure time, you can use the <b>ATTACHED_FILES</b> &lt;#prop_test:ATTACHED_FILES&gt; or <b>ATTACHED_FILES_ON_FAIL</b> &lt;#prop_test:ATTACHED_FILES_ON_FAIL&gt; test properties instead.</p> <h3>Custom Details</h3>
<p>Added in version 3.21.</p>

<p>The following example demonstrates how to specify a custom value for the <b>Test Details</b> field displayed on CDash.</p> 
<pre>std::cout &lt;&lt;
  &quot;&lt;CTestDetails&gt;My Custom Details Value&lt;/CTestDetails&gt;&quot; &lt;&lt; std::endl;
</pre>
<h3>Additional Labels</h3>
<p>Added in version 3.22.</p>

<p>The following example demonstrates how to add additional labels to a test at runtime.</p> 
<pre>std::cout &lt;&lt;
  &quot;&lt;CTestLabel&gt;Custom Label 1&lt;/CTestLabel&gt;\n&quot; &lt;&lt;
  &quot;&lt;CTestLabel&gt;Custom Label 2&lt;/CTestLabel&gt;&quot;   &lt;&lt; std::endl;
</pre>
<p>Use the <b>LABELS</b> &lt;#prop_test:LABELS&gt; test property instead for labels that can be determined at configure time.</p> <h3>ctest_update</h3>
<p>Perform the CTest Update Step &lt;#ctest-update-step&gt; as a Dashboard Client &lt;#dashboard-client&gt;.</p> 
<pre>ctest_update([SOURCE &lt;source-dir&gt;]
             [RETURN_VALUE &lt;result-var&gt;]
             [CAPTURE_CMAKE_ERROR &lt;result-var&gt;]
             [QUIET])
</pre>
<p>Update the source tree from version control and record results in <b>Update.xml</b> for submission with the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; command.</p>
<p>The options are:</p> <dl> 
<dt><b><b>SOURCE &lt;source-dir&gt;</b></b></dt> 
<dd>Specify the source directory. If not given, the <b>CTEST_SOURCE_DIRECTORY</b> &lt;#variable:CTEST_SOURCE_DIRECTORY&gt; variable is used.</dd> 
<dt><b><b>RETURN_VALUE &lt;result-var&gt;</b></b></dt> 
<dd>Store in the <b>&lt;result-var&gt;</b> variable the number of files updated or <b>-1</b> on error.</dd> 
<dt><b><b>CAPTURE_CMAKE_ERROR &lt;result-var&gt;</b></b></dt> 
<dd>Added in version 3.13.  <p>Store in the <b>&lt;result-var&gt;</b> variable -1 if there are any errors running the command and prevent ctest from returning non-zero if an error occurs.</p> </dd> 
<dt><b><b>QUIET</b></b></dt> 
<dd>Added in version 3.3.  <p>Tell CTest to suppress most non-error messages that it would have otherwise printed to the console. CTest will still report the new revision of the repository and any conflicting files that were found.</p> </dd>
</dl><p>The update always follows the version control branch currently checked out in the source directory. See the CTest Update Step &lt;#ctest-update-step&gt; documentation for information about variables that change the behavior of <b>ctest_update()</b>.</p> <h3>ctest_upload</h3>
<p>Upload files to a dashboard server as a Dashboard Client &lt;#dashboard-client&gt;.</p> 
<pre>ctest_upload(FILES &lt;file&gt;... [QUIET] [CAPTURE_CMAKE_ERROR &lt;result-var&gt;])
</pre>
<p>The options are:</p> <dl> 
<dt><b><b>FILES &lt;file&gt;...</b></b></dt> 
<dd>Specify a list of files to be sent along with the build results to the dashboard server.</dd> 
<dt><b><b>QUIET</b></b></dt> 
<dd>Added in version 3.3.  <p>Suppress any CTest-specific non-error output that would have been printed to the console otherwise.</p> </dd> 
<dt><b><b>CAPTURE_CMAKE_ERROR &lt;result-var&gt;</b></b></dt> 
<dd>Added in version 3.7.  <p>Store in the <b>&lt;result-var&gt;</b> variable -1 if there are any errors running the command and prevent ctest from returning non-zero if an error occurs.</p> </dd>
</dl><h2>DEPRECATED COMMANDS</h2>
<p>These commands are deprecated and are only made available to maintain backward compatibility. The documentation of each command states the CMake version in which it was deprecated. Do not use these commands in new code.</p> <h3>build_name</h3>
<p>Disallowed since version 3.0. See CMake Policy <b>CMP0036</b> &lt;#policy:CMP0036&gt;.</p>
<p>Use <b>${CMAKE_SYSTEM}</b> and <b>${CMAKE_CXX_COMPILER}</b> instead.</p> 
<pre>build_name(variable)
</pre>
<p>Sets the specified variable to a string representing the platform and compiler settings. These values are now available through the <b>CMAKE_SYSTEM</b> &lt;#variable:CMAKE_SYSTEM&gt; and <b>CMAKE_CXX_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variables.</p> <h3>exec_program</h3>
<p>Changed in version 3.28: This command is available only if policy <b>CMP0153</b> &lt;#policy:CMP0153&gt; is not set to <b>NEW</b>. Port projects to the <b>execute_process()</b> &lt;#command:execute_process&gt; command.</p>

<p>Deprecated since version 3.0: Use the <b>execute_process()</b> &lt;#command:execute_process&gt; command instead.</p>

<p>Runs an executable program during the processing of a CMake file or script:</p> 
<pre>exec_program(
  &lt;executable&gt;
  [&lt;working-dir&gt;]
  [ARGS &lt;arguments-to-executable&gt;...]
  [OUTPUT_VARIABLE &lt;var&gt;]
  [RETURN_VALUE &lt;var&gt;]
)
</pre>
<p>The <b>&lt;executable&gt;</b> is run in the optionally specified directory <b>&lt;working-dir&gt;</b>. The executable can include arguments if it is double quoted, but it is better to use the optional <b>ARGS</b> argument to specify arguments to the executable program. This is because CMake will then be able to escape spaces in the executable path. An optional argument <b>OUTPUT_VARIABLE</b> specifies a variable in which to store the output. To capture the return value of the execution, provide a <b>RETURN_VALUE</b>. If <b>OUTPUT_VARIABLE</b> is specified, then no output will go to the stdout/stderr of the console running CMake.</p> <h3>Examples</h3>
<p>Example of the legacy <b>exec_program()</b> command used in earlier versions of CMake:</p> 
<pre>exec_program(
  some_command
  ${dir}
  ARGS arg_1 arg_2 args &quot;\&quot;&lt;quoted-arg&gt;\&quot;&quot;
  OUTPUT_VARIABLE output
  RETURN_VALUE result
)
</pre>
<p>A direct equivalent replacement of the previous example using the <b>execute_process()</b> &lt;#command:execute_process&gt; command in new code:</p> 
<pre>execute_process(
  COMMAND some_command arg_1 arg_2 args &quot;&lt;quoted-arg&gt;&quot;
  WORKING_DIRECTORY ${dir}
  RESULT_VARIABLE result
  OUTPUT_VARIABLE output
  ERROR_VARIABLE output
  OUTPUT_STRIP_TRAILING_WHITESPACE
)
</pre>
<h3>export_library_dependencies</h3>
<p>Disallowed since version 3.0. See CMake Policy <b>CMP0033</b> &lt;#policy:CMP0033&gt;.</p>
<p>Use <b>install(EXPORT)</b> &lt;#export&gt; or <b>export()</b> &lt;#command:export&gt; command.</p>
<p>This command generates an old-style library dependencies file. Projects requiring CMake 2.6 or later should not use the command. Use instead the <b>install(EXPORT)</b> &lt;#export&gt; command to help export targets from an installation tree and the <b>export()</b> &lt;#command:export&gt; command to export targets from a build tree.</p>
<p>The old-style library dependencies file does not take into account per-configuration names of libraries or the <b>LINK_INTERFACE_LIBRARIES</b> &lt;#prop_tgt:LINK_INTERFACE_LIBRARIES&gt; target property.</p> 
<pre>export_library_dependencies(&lt;file&gt; [APPEND])
</pre>
<p>Create a file named <b>&lt;file&gt;</b> that can be included into a CMake listfile with the INCLUDE command. The file will contain a number of SET commands that will set all the variables needed for library dependency information. This should be the last command in the top level CMakeLists.txt file of the project. If the <b>APPEND</b> option is specified, the SET commands will be appended to the given file instead of replacing it.</p> <h3>install_files</h3>
<p>Deprecated since version 3.0: Use the <b>install(FILES)</b> &lt;#files&gt; command instead.</p>

<p>This command has been superseded by the <b>install()</b> &lt;#command:install&gt; command. It is provided for compatibility with older CMake code. The <b>FILES</b> form is directly replaced by the <b>FILES</b> form of the <b>install()</b> &lt;#command:install&gt; command. The regexp form can be expressed more clearly using the <b>GLOB</b> form of the <b>file()</b> &lt;#command:file&gt; command.</p> 
<pre>install_files(&lt;dir&gt; extension file file ...)
</pre>
<p>Create rules to install the listed files with the given extension into the given directory. Only files existing in the current source tree or its corresponding location in the binary tree may be listed. If a file specified already has an extension, that extension will be removed first. This is useful for providing lists of source files such as foo.cxx when you want the corresponding foo.h to be installed. A typical extension is <b>.h</b>.</p> 
<pre>install_files(&lt;dir&gt; regexp)
</pre>
<p>Any files in the current source directory that match the regular expression will be installed.</p> 
<pre>install_files(&lt;dir&gt; FILES file file ...)
</pre>
<p>Any files listed after the <b>FILES</b> keyword will be installed explicitly from the names given. Full paths are allowed in this form.</p>
<p>The directory <b>&lt;dir&gt;</b> is relative to the installation prefix, which is stored in the variable <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;.</p> <h3>install_programs</h3>
<p>Deprecated since version 3.0: Use the <b>install(PROGRAMS)</b> &lt;#programs&gt; command instead.</p>

<p>This command has been superseded by the <b>install()</b> &lt;#command:install&gt; command. It is provided for compatibility with older CMake code. The <b>FILES</b> form is directly replaced by the <b>PROGRAMS</b> form of the <b>install()</b> &lt;#command:install&gt; command. The regexp form can be expressed more clearly using the <b>GLOB</b> form of the <b>file()</b> &lt;#command:file&gt; command.</p> 
<pre>install_programs(&lt;dir&gt; file1 file2 [file3 ...])
install_programs(&lt;dir&gt; FILES file1 [file2 ...])
</pre>
<p>Create rules to install the listed programs into the given directory. Use the <b>FILES</b> argument to guarantee that the file list version of the command will be used even when there is only one argument.</p> 
<pre>install_programs(&lt;dir&gt; regexp)
</pre>
<p>In the second form any program in the current source directory that matches the regular expression will be installed.</p>
<p>This command is intended to install programs that are not built by cmake, such as shell scripts. See the <b>TARGETS</b> form of the <b>install()</b> &lt;#command:install&gt; command to create installation rules for targets built by cmake.</p>
<p>The directory <b>&lt;dir&gt;</b> is relative to the installation prefix, which is stored in the variable <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;.</p> <h3>install_targets</h3>
<p>Deprecated since version 3.0: Use the <b>install(TARGETS)</b> &lt;#targets&gt; command instead.</p>

<p>This command has been superseded by the <b>install()</b> &lt;#command:install&gt; command. It is provided for compatibility with older CMake code.</p> 
<pre>install_targets(&lt;dir&gt; [RUNTIME_DIRECTORY dir] target target)
</pre>
<p>Create rules to install the listed targets into the given directory. The directory <b>&lt;dir&gt;</b> is relative to the installation prefix, which is stored in the variable <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;. If <b>RUNTIME_DIRECTORY</b> is specified, then on systems with special runtime files (Windows DLL), the files will be copied to that directory.</p> <h3>load_command</h3>
<p>Disallowed since version 3.0. See CMake Policy <b>CMP0031</b> &lt;#policy:CMP0031&gt;.</p>
<p>Load a command into a running CMake.</p> 
<pre>load_command(COMMAND_NAME &lt;loc1&gt; [loc2 ...])
</pre>
<p>The given locations are searched for a library whose name is cmCOMMAND_NAME. If found, it is loaded as a module and the command is added to the set of available CMake commands. Usually, <b>try_compile()</b> &lt;#command:try_compile&gt; is used before this command to compile the module. If the command is successfully loaded a variable named <b>CMAKE_LOADED_COMMAND_&lt;COMMAND_NAME&gt;</b> will be set to the full path of the module that was loaded. Otherwise the variable will not be set.</p> <h3>make_directory</h3>
<p>Deprecated since version 3.0: Use the <b>file(MAKE_DIRECTORY)</b> &lt;#make-directory&gt; command instead.</p>
 
<pre>make_directory(directory)
</pre>
<p>Creates the specified directory. Full paths should be given. Any parent directories that do not exist will also be created. Use with care.</p> <h3>output_required_files</h3>
<p>Disallowed since version 3.0. See CMake Policy <b>CMP0032</b> &lt;#policy:CMP0032&gt;.</p>
<p>Approximate C preprocessor dependency scanning.</p>
<p>This command exists only because ancient CMake versions provided it. CMake handles preprocessor dependency scanning automatically using a more advanced scanner.</p> 
<pre>output_required_files(srcfile outputfile)
</pre>
<p>Outputs a list of all the source files that are required by the specified <b>srcfile</b>. This list is written into <b>outputfile</b>. This is similar to writing out the dependencies for <b>srcfile</b> except that it jumps from <b>.h</b> files into <b>.cxx</b>, <b>.c</b> and <b>.cpp</b> files if possible.</p> <h3>qt_wrap_cpp</h3>
<p>Deprecated since version 3.14: This command was originally added to support Qt 3 before the <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; command was sufficiently mature. The <b>FindQt4</b> &lt;#module:FindQt4&gt; module provides the <b>qt4_wrap_cpp()</b> macro, which should be used instead for Qt 4 projects. For projects using Qt 5 or later, use the equivalent macro provided by Qt itself (e.g. Qt 5 provides qt5_wrap_cpp() &lt;https://doc.qt.io/archives/qt-5.15/qtcore-cmake-qt5-wrap-cpp.html&gt;).</p>

<p>Manually create Qt Wrappers.</p> 
<pre>qt_wrap_cpp(resultingLibraryName DestName SourceLists ...)
</pre>
<p>Produces moc files for all the .h files listed in the SourceLists. The moc files will be added to the library using the <b>DestName</b> source list.</p>
<p>Consider updating the project to use the <b>AUTOMOC</b> &lt;#prop_tgt:AUTOMOC&gt; target property instead for a more automated way of invoking the <b>moc</b> tool.</p> <h3>qt_wrap_ui</h3>
<p>Deprecated since version 3.14: This command was originally added to support Qt 3 before the <b>add_custom_command()</b> &lt;#command:add_custom_command&gt; command was sufficiently mature. The <b>FindQt4</b> &lt;#module:FindQt4&gt; module provides the <b>qt4_wrap_ui()</b> macro, which should be used instead for Qt 4 projects. For projects using Qt 5 or later, use the equivalent macro provided by Qt itself (e.g. Qt 5 provides <b>qt5_wrap_ui()</b>).</p>

<p>Manually create Qt user interfaces Wrappers.</p> 
<pre>qt_wrap_ui(resultingLibraryName HeadersDestName
           SourcesDestName SourceLists ...)
</pre>
<p>Produces .h and .cxx files for all the .ui files listed in the <b>SourceLists</b>. The .h files will be added to the library using the <b>HeadersDestNamesource</b> list. The .cxx files will be added to the library using the <b>SourcesDestNamesource</b> list.</p>
<p>Consider updating the project to use the <b>AUTOUIC</b> &lt;#prop_tgt:AUTOUIC&gt; target property instead for a more automated way of invoking the <b>uic</b> tool.</p> <h3>remove</h3>
<p>Deprecated since version 3.0: Use the <b>list(REMOVE_ITEM)</b> &lt;#remove-item&gt; command instead.</p>
 
<pre>remove(VAR VALUE VALUE ...)
</pre>
<p>Removes <b>VALUE</b> from the variable <b>VAR</b>. This is typically used to remove entries from a vector (e.g. semicolon separated list). <b>VALUE</b> is expanded.</p> <h3>subdir_depends</h3>
<p>Disallowed since version 3.0. See CMake Policy <b>CMP0029</b> &lt;#policy:CMP0029&gt;.</p>
<p>Does nothing.</p> 
<pre>subdir_depends(subdir dep1 dep2 ...)
</pre>
<p>Does not do anything. This command used to help projects order parallel builds correctly. This functionality is now automatic.</p> <h3>subdirs</h3>
<p>Deprecated since version 3.0: Use the <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; command instead.</p>

<p>Add a list of subdirectories to the build.</p> 
<pre>subdirs(dir1 dir2 ...[EXCLUDE_FROM_ALL exclude_dir1 exclude_dir2 ...]
        [PREORDER])
</pre>
<p>Add a list of subdirectories to the build. The <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; command should be used instead of <b>subdirs</b> although <b>subdirs</b> will still work. This will cause any CMakeLists.txt files in the sub directories to be processed by CMake. Any directories after the <b>PREORDER</b> flag are traversed first by makefile builds, the <b>PREORDER</b> flag has no effect on IDE projects. Any directories after the <b>EXCLUDE_FROM_ALL</b> marker will not be included in the top level makefile or project file. This is useful for having CMake create makefiles or projects for a set of examples in a project. You would want CMake to generate makefiles or project files for all the examples at the same time, but you would not want them to show up in the top level project or be built each time make is run from the top.</p> <h3>use_mangled_mesa</h3>
<p>Disallowed since version 3.0. See CMake Policy <b>CMP0030</b> &lt;#policy:CMP0030&gt;.</p>
<p>Copy mesa headers for use in combination with system GL.</p> 
<pre>use_mangled_mesa(PATH_TO_MESA OUTPUT_DIRECTORY)
</pre>
<p>The path to mesa includes, should contain <b>gl_mangle.h</b>. The mesa headers are copied to the specified output directory. This allows mangled mesa headers to override other GL headers by being added to the include directory path earlier.</p> <h3>utility_source</h3>
<p>Disallowed since version 3.0. See CMake Policy <b>CMP0034</b> &lt;#policy:CMP0034&gt;.</p>
<p>Specify the source tree of a third-party utility.</p> 
<pre>utility_source(cache_entry executable_name
               path_to_source [file1 file2 ...])
</pre>
<p>When a third-party utility's source is included in the distribution, this command specifies its location and name. The cache entry will not be set unless the <b>path_to_source</b> and all listed files exist. It is assumed that the source tree of the utility will have been built before it is needed.</p>
<p>When cross compiling CMake will print a warning if a <b>utility_source()</b> command is executed, because in many cases it is used to build an executable which is executed later on. This doesn't work when cross compiling, since the executable can run only on their target platform. So in this case the cache entry has to be adjusted manually so it points to an executable which is runnable on the build host.</p> <h3>variable_requires</h3>
<p>Disallowed since version 3.0. See CMake Policy <b>CMP0035</b> &lt;#policy:CMP0035&gt;.</p>
<p>Use the <b>if()</b> &lt;#command:if&gt; command instead.</p>
<p>Assert satisfaction of an option's required variables.</p> 
<pre>variable_requires(TEST_VARIABLE RESULT_VARIABLE
                  REQUIRED_VARIABLE1
                  REQUIRED_VARIABLE2 ...)
</pre>
<p>The first argument (<b>TEST_VARIABLE</b>) is the name of the variable to be tested, if that variable is false nothing else is done. If <b>TEST_VARIABLE</b> is true, then the next argument (<b>RESULT_VARIABLE</b>) is a variable that is set to true if all the required variables are set. The rest of the arguments are variables that must be true or not set to <b>NOTFOUND</b> to avoid an error. If any are not true, an error is reported.</p> <h3>write_file</h3>
<p>Deprecated since version 3.0: Use the <b>file(WRITE)</b> &lt;#write&gt; command instead.</p>
 
<pre>write_file(filename &quot;message to write&quot;... [APPEND])
</pre>
<p>The first argument is the file name, the rest of the arguments are messages to write. If the argument <b>APPEND</b> is specified, then the message will be appended.</p>
<p>NOTE 1: <b>file(WRITE)</b> &lt;#write&gt; and <b>file(APPEND)</b> &lt;#append&gt; do exactly the same as this one but add some more functionality.</p>
<p>NOTE 2: When using <b>write_file</b> the produced file cannot be used as an input to CMake (CONFIGURE_FILE, source file ...) because it will lead to an infinite loop. Use <b>configure_file()</b> &lt;#command:configure_file&gt; if you want to generate input files to CMake.</p> <h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
