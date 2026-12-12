---

title: "bakefile(1)"
name: "bakefile"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bakefile/"
description: "bakefile – native makefiles generator"
---

<p> bakefile &#8211; native makefiles generator </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>bakefile</code> [<code>--version</code>] [<code>--help</code>] <code>-f</code><i>FORMAT</i> <code>-o</code><i>OUTFILE</i> [<code>--eol=[format|dos|unix|mac|native]</code>] [<code>--wrap-output=[no|</code><i>LENGTH</i><code>]</code>] [<code>-D</code><i>VAR</i>=<i>VALUE</i>&#8230;] [<code>-I</code><i>PATH</i>&#8230;] [<code>-v</code>] [<code>-q</code>] [<code>--dry-run</code>] [<code>--touch</code>] [<code>--dump</code>] <i>file.bkl</i></dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>bakefile</code></p>
<dd>creates various types of Makefiles and project files from a single project description called a &quot;Bakefile&quot;.</dd>
<h2>COMMAND LINE OPTIONS</h2>
<p> <code>--version</code></p>
<dl>
<dd> Display Bakefile version and exit.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Display usage information and exit.</dd></dl>
<p> <code>-f</code><i>FORMAT</i>, <code>--format</code>=<i>FORMAT</i></p>
<dl>
<dd> Specify output format. Bakefile supports the following formats: </dd>
<table BORDER>
<tr VALIGN=top>
<td><code> Format </code></td>
<td><code> File(s) Generated </code>
</td>
</tr>
<tr VALIGN=top>
<td> autoconf </td>
<td> Makefile.in for GNU Autoconf
</td>
</tr>
<tr VALIGN=top>
<td> borland </td>
<td> Makefile for Borland C++ and Borland<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make
</td>
</tr>
<tr VALIGN=top>
<td> dmars </td>
<td> Generic Makefile for Digital Mars C/C++
</td>
</tr>
<tr VALIGN=top>
<td> dmars_smake </td>
<td> Makefile for Digital Mars C/C++ with<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;SMAKE
</td>
</tr>
<tr VALIGN=top>
<td> gnu </td>
<td> Makefile for GNU toolchain: GNU Make, GCC,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;etc.
</td>
</tr>
<tr VALIGN=top>
<td> mingw </td>
<td> Makefile for MinGW toolchain:<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;mingw32-make, MinGW port of GCC, etc.
</td>
</tr>
<tr VALIGN=top>
<td> msvc </td>
<td> Makefile for Visual C++ with Microsoft<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;nmake
</td>
</tr>
<tr VALIGN=top>
<td> msvc6prj </td>
<td> Microsoft Visual C++ 6.0 project files
</td>
</tr>
<tr VALIGN=top>
<td> msevc4prj </td>
<td> Microsoft Embedded Visual C++ 4 project<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;files
</td>
</tr>
<tr VALIGN=top>
<td> msvs2003prj </td>
<td> MS Visual Studio 2003 project files
</td>
</tr>
<tr VALIGN=top>
<td> msvs2005prj </td>
<td> MS Visual Studio 2005 project files
</td>
</tr>
<tr VALIGN=top>
<td> msvs2008prj </td>
<td> MS Visual Studio 2008 project files
</td>
</tr>
<tr VALIGN=top>
<td> suncc </td>
<td> GNU makefile for SunCC compiler
</td>
</tr>
<tr VALIGN=top>
<td> symbian </td>
<td> Symbian development files
</td>
</tr>
<tr VALIGN=top>
<td> watcom </td>
<td> Makefile for OpenWatcom C/C++
</td>
</tr>
<tr VALIGN=top>
<td> xcode2 </td>
<td> Apple Xcode 2.4 project files
</td>
</tr>
</table>
</dl>
<p> <code>-o</code><i>OUTFILE</i>, <code>--output</code>=<i>OUTFILE</i></p>
<dl>
<dd> File to write generated makefile to. For those backends that generate more than one file, this option specifies the name of the main makefile. </dd>
<p> This option has special meaning for msvs200xprj formats: by default, both the project files (one for each target) and a solution file, containing all the project files, are generated. However if OUTFILE is a file with .vcproj extension, then only the (necessarily unique) project file will be generated.</dl>
<p> <code>-D</code><i>VAR</i>=<i>VALUE</i></p>
<dl>
<dd> Define Bakefile variable. This definition overrides any definition from the ruleset or input makefile. You can use it to customize generated output.</dd></dl>
<p> <code>--eol</code>=<i>[format|dos|unix|mac|native]</i></p>
<dl>
<dd> Change the type of line endings used by general files. dos, unix and mac specify the line endings used by respective platforms. native will use line endings of the platform Bakefile is ran on (doing this is usually a bad idea, but it is useful e.g. when checking generated files into RCS system that can&#8217;t deal with line endings correctly, such as CVS). The default value is format and means that the most appropriate line endings for the output format will be used &#8211; Windows makefiles will use DOS line endings, Autoconf makefiles will use Unix ones and so on.</dd></dl>
<p> <code>--wrap-output</code>=<i>[no|LENGTH]</i></p>
<dl>
<dd> Change line wrappings behavior. By default, Bakefile wraps generated makefiles so that lines don&#8217;t exceed 75 characters. Use this option to either change the limit or to disable wrapping entirely by using no as the value.</dd></dl>
<p> <code>-I</code><i>PATH</i></p>
<dl>
<dd> Add path to the list of directories where Bakefile looks for rules and output templates.</dd></dl>
<p> <code>--dry-run</code></p>
<dl>
<dd> Process the bakefile normally, but instead of creating or modifying files, just print which files would be changed without actually modifying them.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Be verbose.</dd></dl>
<p> <code>-q</code>, <code>--quiet</code></p>
<dl>
<dd> Supress all output except for errors.</dd></dl>
<p> <code>--touch</code></p>
<dl>
<dd> Always touch output files, even if their content doesn&#8217;t change.</dd></dl>
<p> <code>--debug</code></p>
<dl>
<dd> show internal debugging information</dd></dl>
<p> <code>--dump</code></p>
<dl>
<dd> Dump all Bakefile variables and targets to standard output instead of generating output. This is only useful for debugging Bakefile or ill-behaving makefiles.</dd></dl>
<p> <code>--output-deps</code>=<i>FILE</i></p>
<dl>
<dd> Output dependency information needed by <code>bakefile_gen</code> utility</dd></dl>
<p> <code>--output-changes</code>=<i>FILE</i></p>
<dl>
<dd> Store list of changed files to the given file</dd></dl>
<p> <code>--xml-cache</code>=<i>FILE</i></p>
<dl>
<dd> specify cache file where <code>bakefile_gen</code> stores pre-parsed XML files</dd></dl>
<h2>ENVIRONMENT VARIABLES</h2>
<p> BAKEFILE_PATHS</p>
<dl>
<dd> List of directories where ruleset files are looked for (syntax is same as in <i>PATH</i>). Bakefile&#8217;s data directory is always searched in addition to paths listed in <i>BAKEFILE_PATHS</i>, but <i>BAKEFILE_PATHS</i> has higher priority.</dd></dl>
