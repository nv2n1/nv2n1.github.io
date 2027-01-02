---
title: "wx-config(1)"
name: "wx-config"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wx-config/"
description: "wx-config – wxWidgets configuration search and query tool"
---

<p>wx-config – wxWidgets configuration search and query tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>wx-config [ OPTIONS ... ] [ LIB ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>wx-config</i> returns information about the wxWidgets libraries available on your system. It may be used to retrieve the information you require to build applications using these libraries.</p>
<p>Changing the library options you wish to use for an application previously involved managing alternative configurations by a system dependent means. It is now possible to select from any of the configurations installed on your system via this single tool. You can view all available configurations installed in the system default prefix with the command <i>wx-config --list</i> and select from them by using the feature options described below.</p>
<p>Optional LIB arguments (comma or space separated) may be used to specify individually the wxWidgets component libraries that you wish to use, or to specify additional components not usually included by default. The magic token <b>std</b> may be used to import all libraries that would be used by default if none were specified explicitly. <br/> eg. <i>wx-config --libs std,gizmos</i></p>
 <h2>OPTIONS</h2>
<p><i>wx-config</i> accepts the following options with no restrictions on their order as was required in previous releases:</p>
 <h3>Installed root</h3>
<p>These options change or query the filesystem root for the operations listed below.</p>

<dl> 
<dt><b>--prefix[=PREFIX]</b></dt> 
<dd>Without the optional argument, the current default prefix will be output. If the argument is supplied, PREFIX will be searched for matching configs in place of the default. You may use both forms in the same command.</dd> 
<dt><b>--exec-prefix[=EXEC-PREFIX]</b></dt> 
<dd>Similar to --prefix, but acts on the exec-prefix. If not specified will default to the value of prefix.  </dd>
</dl> <h3>Query options</h3>
<p>These options return information about the wxWidgets default version and installed alternatives.</p>
<dl> 
<dt><b>--list</b></dt> 
<dd>List all configs in prefix and show those that match any additional feature options given.</dd> 
<dt><b>--release</b></dt> 
<dd>Output the wxWidgets release number.</dd> 
<dt><b>--version-full</b></dt> 
<dd>Output the wxWidgets version number in all its glory.</dd> 
<dt><b>--basename</b></dt> 
<dd>Output the base name of the wxWidgets libraries.</dd> 
<dt><b>--selected-config</b></dt> 
<dd>Output the signature of the selected wxWidgets library. This is a string of the form &quot;port-unicode-version&quot;.   </dd>
</dl> <h3>Feature options</h3>
<p>These options select features which determine which wxWidgets configuration to use.</p>

<dl> 
<dt><b>--host=HOST</b></dt> 
<dd>Specify a (POSIX extended) regex of host aliases to match for cross compiled configurations. eg. --host=i586-mingw32msvc, --host=.* If unspecified, the default is to match only configurations native to the build machine.</dd> 
<dt><b>--toolkit=TOOLKIT</b></dt> 
<dd>Specify a (POSIX extended) regex of the toolkits to match. The toolkit is responsible for the look and feel of the compiled application. eg. gtk, gtk2, motif, msw. If unspecified the default is to prefer the system default toolkit, but to match any toolkit in the absence of a stricter specification.</dd> 
<dt><b>--version[=VERSION]</b></dt> 
<dd>Without the optional argument, return the wxWidgets version. If the argument is supplied it specifies a (POSIX extended) regex of the versions to match. If unspecified the default is to prefer the system default version, but to match any version in the absence of a stricter specification.</dd> 
<dt><b>--unicode[=yes|no]]</b></dt> 
<dd>Specify the default character type for the application. If unspecified, the system default will be preferred, but any type may match in the absence of a stricter specification.</dd> 
<dt><b>--debug[=yes|no]]</b></dt> 
<dd>Specify whether to create a debug or release build for the application. If unspecified, the system default (release) will be preferred, but any type may match in the absence of a stricter specification. <p>Debug versions are very useful for finding certain common ways of misusing the wxWidgets API, and you are encouraged to use them during active development of applications. They are not binary compatible with release versions, and packages built against wxWidgets debug builds should never be uploaded to Debian.</p> </dd> 
<dt><b>--static[=yes|no]]</b></dt> 
<dd>Specify whether to statically or dynamically link wxWidgets libraries into your application. If unspecified, the system default (dynamic) will be preferred, but any type may match in the absence of a stricter specification. Static linking is mainly useful still for cross ports not natively supported by Debian, and can be hazardous in conjunction with the GTK toolkits. Note that static libraries are no longer included in the wxGTK packages.  </dd>
</dl> <h3>Compiler options</h3>
<p>These options generate output required to build an application using a particular wxWidgets configuration.</p>

<dl> 
<dt><b>--libs</b></dt> 
<dd>Output link flags required for a <i>wxWidgets</i> application.</dd> 
<dt><b>--cppflags</b></dt> 
<dd>Output parameters required by the C preprocessor.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Output parameters required by the C compiler.</dd> 
<dt><b>--cxxflags</b></dt> 
<dd>Output parameters required by the C++ compiler.</dd> 
<dt><b>--cc</b></dt> 
<dd>Output the name of the C compiler <b>$(CC)</b>.</dd> 
<dt><b>--cxx</b></dt> 
<dd>Output the name of the C++ compiler <b>$(CXX)</b>.</dd> 
<dt><b>--ld</b></dt> 
<dd>Output the linker command.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>This manpage was written by Ron Lee &lt;ron@debian.org&gt; for the Debian GNU/Linux distribution of wxWidgets. It may be freely distributed by anyone who finds it useful.</p>
