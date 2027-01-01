---

title: "cppcheck(1)"
name: "cppcheck"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cppcheck/"
description: "cppcheck – Tool for static C/C++ code analysis"
---

<p>cppcheck – Tool for static C/C++ code analysis</p> <h2>SYNOPSIS</h2>
<pre><code>cppcheck [--check-config] [--check-library] [-D&lt;id&gt;] [-U&lt;id&gt;] [--disable=&lt;id&gt;] [--enable=&lt;id&gt;] [--error-exitcode=&lt;n&gt;] [--errorlist] [--exitcode-suppress=&lt;spec&gt;] [--exitcode-suppressions=&lt;file&gt;] [--file-list=&lt;file&gt;] [--filesdir] [--force] [--fsigned-char] [--funsigned-char] [--help] [-I&lt;dir&gt;] [--includes-file=&lt;file&gt;] [--config-exclude=&lt;dir&gt;] [--config-excludes-file=&lt;file&gt;] [--include=&lt;file&gt;] [-i&lt;dir&gt;] [--inconclusive] [--inline-suppr] [-j&lt;jobs&gt;] [-l&lt;load&gt;] [--language=&lt;language&gt;] [--library=&lt;cfg&gt;] [--max-configs=&lt;limit&gt;] [--max-ctu-depth=&lt;limit&gt;] [--platform=&lt;type&gt;] [--quiet] [--relative-paths=&lt;paths&gt;] [--report-progress] [--report-type=&lt;type&gt;] [--rule=&lt;rule&gt;] [--rule-file=&lt;file&gt;] [--showtime=&lt;mode&gt;] [--std=&lt;id&gt;] [--suppress=&lt;spec&gt;] [--suppressions-list=&lt;file&gt;] [--suppress-xml=&lt;.xml file&gt;] [--template='&lt;text&gt;'] [--verbose] [--version] [--xml] [--xml-version=&lt;version&gt;]] [file or path] ...</code></pre><h2>DESCRIPTION</h2>
<p>Cppcheck is a command-line tool that tries to detect bugs that your C/C++ compiler doesn't see. It is versatile, and can check non-standard code including various compiler extensions, inline assembly code, etc. Its internal preprocessor can handle includes, macros, and several preprocessor commands. While Cppcheck is highly configurable, you can start using it just by giving it a path to the source code.</p> <h2>OPTIONS</h2>
<p>Analyze given C/C++ files for common errors.</p>
<p><b>--check-config</b></p>
<p>Check Cppcheck configuration. The normal code analysis is disabled by this flag.</p>
<p><b>--check-library</b></p>
<p>Show information messages when library files have incomplete info.</p>
<p><b>-D&lt;id&gt;</b></p>
<p>By default Cppcheck checks all configurations. Use -D to limit the checking. When -D is used the checking is limited to the given configuration. Example: -DDEBUG=1 -D__cplusplus</p>
<p><b>-U&lt;id&gt;</b></p>
<p>By default Cppcheck checks all configurations. Use '-U' to explicitly hide certain #ifdef &lt;id&gt; code paths from checking. Example: '-UDEBUG'</p>
<p><b>--disable=&lt;id&gt;</b></p>
<p>Disable individual checks. Please refer to the documentation of --enable=&lt;id&gt; for further details.</p>
<p><b>--enable=&lt;id&gt;</b></p>
<p>Enable additional checks. The available ids are:</p><p>all</p>
<p>Enable all checks. It is recommended to only use --enable=all when the whole program is scanned, because this enables unusedFunction.</p>
<p>warning</p>
<p>Enable warning messages</p>
<p>style</p>
<p>Enable all coding style checks. All messages with the severities 'style', 'performance' and 'portability' are enabled.</p>
<p>performance</p>
<p>Enable performance messages</p>
<p>portability</p>
<p>Enable portability messages</p>
<p>information</p>
<p>Enable information messages</p>
<p>unusedFunction</p>
<p>Check for unused functions. It is recommend to only enable this when the whole program is scanned</p>
<p>missingInclude</p>
<p>Warn if there are missing includes</p>
<p>By default none of the additional checks are enabled. Several ids can be given if you separate them with commas, e.g. --enable=style,unusedFunction. See also --std</p> <p><b>--error-exitcode=&lt;n&gt;</b></p>
<p>If errors are found, integer &lt;n&gt; is returned instead of default 0. EXIT_FAILURE is returned if arguments are not valid or if no input files are provided. Note that your operating system can modify this value, e.g. 256 can become 0.</p>
<p><b>--errorlist</b></p>
<p>Print a list of all possible error messages in XML format.</p>
<p><b>--exitcode-suppress=&lt;spec&gt;</b></p>
<p>Used to specify an error ID which should not result in a non-zero exitcode.</p>
<p><b>--exitcode-suppressions=&lt;file&gt;</b></p>
<p>Used when certain messages should be displayed but should not cause a non-zero exitcode.</p>
<p><b>--file-list=&lt;file&gt;</b></p>
<p>Specify the files to check in a text file. One filename per line. When file is -, the file list will be read from standard input.</p>
<p><b>--filesdir</b></p>
<p>Print the built-in FILESDIR.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Force checking of files that have a lot of configurations. Error is printed if such a file is found so there is no reason to use this by default. If used together with --max-configs=, the last option is the one that is effective.</p>
<p><b>--fsigned-char</b></p>
<p>Treat char type as signed. This overrides previous --platform options and is overridden by following ones.</p>
<p><b>--funsigned-char</b></p>
<p>Treat char type as unsigned. This overrides previous --platform options and is overridden by following ones.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print help text.</p>
<p><b>-I &lt;dir&gt;</b></p>
<p>Give path to search for include files. Give several -I parameters to give several paths. First given path is searched for contained header files first. If paths are relative to source files, this is not needed.</p>
<p><b>--includes-file=&lt;file&gt;</b></p>
<p>Specify directory paths to search for included header files in a text file. Add one include path per line. First given path is searched for contained header files first. If paths are relative to source files, this is not needed.</p>
<p><b>--config-exclude=&lt;dir&gt;</b></p>
<p>Path (prefix) to be excluded from configuration checking. Preprocessor configurations defined in headers (but not sources) matching the prefix will not be considered for evaluation of configuration alternatives.</p>
<p><b>--config-exclude-file=&lt;file&gt;</b></p>
<p>A file that contains a list of config-excludes.</p>
<p><b>--include=&lt;file&gt;</b></p>
<p>Force inclusion of a file before the checked file. Can be used for example when checking the Linux kernel, where autoconf.h needs to be included for every file compiled. Works the same way as the GCC -include option.</p>
<p><b>-i &lt;dir&gt;</b></p>
<p>Give path to ignore. Give several -i parameters to ignore several paths. Give directory name or filename with path as parameter. Directory name is matched to all parts of the path.</p>
<p><b>--inconclusive</b></p>
<p>Allow that Cppcheck reports even though the analysis is inconclusive. There are false positives with this option. Each result must be carefully investigated before you know if it is good or bad.</p>
<p><b>--inline-suppr</b></p>
<p>Enable inline suppressions. Use them by placing comments in the form: // cppcheck-suppress memleak before the line to suppress.</p>
<p><b>-j &lt;jobs&gt;</b></p>
<p>Start &lt;jobs&gt; threads to do the checking work.</p>
<p><b>-l &lt;load&gt;</b></p>
<p>Specifies that no new threads should be started if there are other threads running and the load average is at least &lt;load&gt; (ignored on non UNIX-like systems)</p>
<p><b>--language=&lt;language&gt;</b></p>
<p>Forces cppcheck to check all files as the given language. Valid values are: c, c++</p>
<p><b>--library=&lt;cfg&gt;</b></p>
<p>Use library configuration.</p>
<p><b>--max-configs=&lt;limit&gt;</b></p>
<p>Maximum number of configurations to check in a file before skipping it. Default is 12. If used together with --force, the last option is the one that is effective.</p>
<p><b>--max-ctu-depth=&lt;limit&gt;</b></p>
<p>Maximum depth in whole program analysis. Default is 2.</p>
<p><b>--platform=&lt;type&gt;</b></p>
<p>Specifies platform specific types and sizes.The available platforms are:</p><p>unix32</p>
<p>32 bit unix variant</p>
<p>unix64</p>
<p>64 bit unix variant</p>
<p>win32A</p>
<p>32 bit Windows ASCII character encoding</p>
<p>win32W</p>
<p>32 bit Windows UNICODE character encoding</p>
<p>win64</p>
<p>64 bit Windows</p>
<p>By default the platform which was used to compile Cppcheck is used.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Only print something when there is an error.</p>
<p><b>-rp</b>, <b>-rp=&lt;paths&gt;</b>, <b>--relative-paths;</b>, <b>--relative-paths=&lt;paths&gt;</b></p>
<p>Use relative paths in output. When given, &lt;paths&gt; are used as base. You can separate multiple paths by ';'. Otherwise path where source files are searched is used. E.g. if given value is test, when checking test/test.cpp, the path in output will be test.cpp instead of test/test.cpp. The feature uses string comparison to create relative paths, so using e.g. ~ for home folder does not work. It is currently only possible to apply the base paths to files that are on a lower level in the directory tree.</p>
<p><b>--report-progress</b></p>
<p>Report progress when checking a file.</p>
<p><b>--report-type=&lt;type&gt;</b></p>
<p>Add guideline and classification fields for specified coding standard. The available report types are:</p><p>normal</p>
<p>Default, only show cppcheck error ID and severity)</p>
<p>autosar</p>
<p>Autosar</p>
<p>cert-c-2016</p>
<p>Cert C 2016</p>
<p>cert-cpp-2016</p>
<p>Cert C++ 2016</p>
<p>misra-c-2012</p>
<p>Misra C 2012</p>
<p>misra-c-2023</p>
<p>Misra C 2023</p>
<p>misra-c-2025</p>
<p>Misra C 2025</p>
<p>misra-cpp-2008</p>
<p>Misra C++ 2008</p>
<p>misra-cpp-2023</p>
<p>Misra C++ 2023</p>
 <p><b>--rule=&lt;rule&gt;</b></p>
<p>Match regular expression to create your own checks. E.g. rule &quot;/ 0&quot; can be used to check division by zero. This command is only available if cppcheck was compiled with HAVE_RULES=yes.</p>
<p><b>--rule-file=&lt;file&gt;</b></p>
<p>Use given rule XML file. See https://sourceforge.net/projects/cppcheck/files/Articles/ for more info about the syntax. This command is only available if cppcheck was compiled with HAVE_RULES=yes.</p>
<p><b>--showtime=&lt;mode&gt;</b></p>
<p>Show timing information. The available mode are:</p><p>none</p>
<p>Show nothing (default)</p>
<p>file</p>
<p>Show for each processed file</p>
<p>file-total</p>
<p>Show total time only for each processed file</p>
<p>summary</p>
<p>Show a summary at the end</p>
<p>top5_file</p>
<p>Show the top 5 for each processed file</p>
<p>top5_summary</p>
<p>Show the top 5 summary at the end</p>
 <p><b>--std=&lt;id&gt;</b></p>
<p>Set standard. The available options are:</p><p>c89</p>
<p>C code is C89 compatible</p>
<p>c99</p>
<p>C code is C99 compatible</p>
<p>c11</p>
<p>C code is C11 compatible (default)</p>
<p>c++03</p>
<p>C++ code is C++03 compatible</p>
<p>c++11</p>
<p>C++ code is C++11 compatible</p>
<p>c++14</p>
<p>C++ code is C++14 compatible</p>
<p>c++17</p>
<p>C++ code is C++17 compatible</p>
<p>c++20</p>
<p>C++ code is C++20 compatible (default)</p>
 <p><b>--suppress=&lt;spec&gt;</b></p>
<p>Suppress a specific warning. The format of &lt;spec&gt; is: [error id]:[filename]:[line]. The [filename] and [line] are optional. [error id] may be * to suppress all warnings (for a specified file or files). [filename] may contain the wildcard characters * or ?.</p>
<p><b>--suppressions-list=&lt;file&gt;</b></p>
<p>Suppress warnings listed in the file. Each suppression is in the format of &lt;spec&gt; above.</p>
<p><b>--suppress-xml=&lt;.xml file&gt;</b></p>
<p>Use suppressions defined in xml as described in the manual</p>
<p><b>--template='&lt;text&gt;'</b></p>
<p>Format the error messages. E.g. '{file}:{line},{severity},{id},{message}' or '{file}({line}):({severity}) {message}'. Pre-defined templates: gcc, vs</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>More detailed error reports</p>
<p><b>--version</b></p>
<p>Print out version information</p>
<p><b>--xml</b></p>
<p>Write results in XML to error stream</p>
<p><b>--xml-version=&lt;version&gt;</b></p>
<p>Select the XML file version. Also implies --xml. Currently only version 2 is available. The default version is 2.</p> <h2>AUTHOR</h2>
<p>The program was written by Daniel Marjamäki and Cppcheck team. See AUTHORS file for list of team members.</p> <h2>SEE ALSO</h2>
<p>Full list of features: https://sourceforge.net/p/cppcheck/wiki/Home/</p> <h2>AUTHOR</h2>
<p><b>Reijo Tomperi</b> &lt;aggro80@users.sourceforge.net&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 - 2016 Reijo Tomperi <br/>
</p>
<p>This manual page was written for the Debian system (but may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-3.</p>
