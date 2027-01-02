---
title: "icmconf(7)"
name: "icmconf"
section: "7"
letter: "i"
url: "/docs/linux/man/7-icmconf/"
description: "icmconf – Configuration file for the icmbuild(1) program maintenance script"
---

<p>icmconf – Configuration file for the <b>icmbuild</b>(1) program maintenance script</p> <h2>DESCRIPTION</h2>
<p>The <i>icmconf</i> configuration file is used to configure program maintenance performed by <b>icmbuild</b>(1). It uses various directives determining how the program or library maintenance is performed.</p>
<p><i>Icmconf’s</i> directives are biased towards the construction of <b>C++</b> programs, but program maintenance for other languages (e.g., <b>C</b>) can also easily be configured.</p>
<p>The <b>icmbuild</b>(1) script ignores empty lines and lines whose first non-blank characters are two consecutive forward slashes (//) or start with a hash-character (<i>#</i>). Long lines can be split over multiple lines by writing a final backslash character at lines continuing at the next line.</p> <h2>CLASS DEPENDENCIES</h2>
<p>Traditional make-utilities recompile all dependent sources once header files are modified. When developing <b>C++</b> programs this is hardly ever requird, as adding new member functions to classes does not require you to recompile already existing source files. Recompilation <i>is</i> required when the data member organization of classes is altered.</p>
<p>To handle class dependencies in a more sensible way, <b>icmake</b>(1) checks class dependencies using its support programs <i>icm-dep</i>, visiting the classes listed in the <i>CLASSES</i> file if <i>icmconf’s USE_ALL</i> directive was specified. If a directory mentioned in the <i>CLASSES</i> file contains a file having a name equal to the name specified at the <i>USE_ALL</i> parameter, then all sources of classes that depend on that particular class are also recompiled. In practice this means that when you change the data organization of a class you only need to <i>touch</i> it that directory the file whose name was specified by the <i>USE_ALL</i> directive. E.g., if your class is named <i>Data</i>, its sources are in the sub-directory <i>./data</i>, and <i>#define USE_ALL &quot;a&quot;</i> was specified then after modifying the data organization of the class <i>Data</i> you only need to issue the command <i>touch data/a</i>. Subsequently, at the next <i>icmbuild</i> call all sources in <i>./data</i> as well as all sources in directories whose (header) files include <i>data.h</i> are recompiled as well.</p>
<p>Likewise, if <i>#define SPCH</i> or (deprecated) <i>#define PRECOMP</i> was used, a similar action is performed for the precompiled headers: if a local file that’s (directly or indirectly) included by internal header files has changed, then the Single Pre-Compiled Header (SPCH) file is recompiled (or (deprecated), having specified <i>PRECOMP</i> the modified class headers are recompiled).</p>
<p>The <b>icmbuild</b>(1) script itself does not inspect these dependencies, but calls the support programs <i>icm-spch</i> and <i>icm-dep</i> to perform the requird tests. The usage summaries of these programs are written to the standard output stream when calling, respectively <b>icmake</b> <i>-S</i> and <b>icmake</b> <i>-d</i>.</p> <h2>DEFAULT DEFINE SPECIFICATIONS</h2>
<p>The following <i>#defines</i>, except for those that are shown as commented (e.g., <i>//#define REFRESH</i>) are required.</p>
<dl> 
<dt>o</dt> 
<dd><b>//#define ADD_LIBRARIES &quot;&quot;</b> <br/> when a program must be linked against additional libraries (other than the name of the program’s library itself (cf. <i>LIBRARY</i>, below) then those libraries should be specified here. E.g., when a program is linked against <i>libbobcat</i> then the specification is: <pre>    #define ADD_LIBRARIES  &quot;bobcat&quot;
    </pre> If your program is linked against multiple libraries, then use a blank-separated list of libraries (like <i>#define ADD_LIBRARIES &quot;bobcat math&quot;</i>);</dd> 
<dt>o</dt> 
<dd><b>//#define ADD_LIBRARY_PATHS &quot;&quot;</b> <br/> this directtive must be specified if <i>ADD_LIBRARIES</i> is also specified, although it may be specified as an empty string. When additional libraries (specified at <i>ADD_LIBRARIES</i>) are located in non-standard library locations (e.g., not in <i>/lib</i> and <i>/usr/lib</i>) then these additional paths are (blank space separated) specified here. Specify only the paths, not the <i>-L</i> flags.</dd> 
 
<dd>It is stronly advised to specify full pathnames here. Relative path specifications can be used by specifying paths relative to the directory that is specified at the <i>TMP_DIR</i> directive (see below);</dd> 
<dt>o</dt> 
<dd><b>//#define CLS</b> <br/> the <i>clear screen</i> directive. If defined <i>tput clear</i> is called to clear the terminal screen before starting compilations. By default it is not defined. Alternatively the <i>-c</i> option can be passed to <i>icmbuild</i>;</dd> 
<dt>o</dt> 
<dd><b>#define CXX &quot;g++&quot;</b> <br/> the C++ compiler to use. For a <b>C</b> compiler specify, e.g., <i>#define</i> <i>CC &quot;gcc&quot;</i>. Their settings are overruled by identically named environment variables. If only <b>C</b> files are compiled then <i>#define CXX</i> can be omitted.</dd> 
 
<dd>By specifying, e.g., <b>#define CXX &quot;ccache g++&quot;</b> compilations use caching facilities, which may impressively reduce recompilation times. Refer to the <b>cccache</b>(1) man-page for details.</dd> 
<dt>o</dt> 
<dd><b>#define CXXFLAGS &quot;-Werror -Wall -O2&quot;</b> <br/> <b>C++</b> compiler options to use (here showing the default options). When the <b>C</b> compiler is used, use <i>#define CFLAGS</i> rather than <i>CXXFLAGS</i>. Their settings are overruled by identically named environment variables. If only <b>C</b> files are compiled then <i>#define CXXFLAGS</i> can be omitted.</dd> 
 
<dd>Additional options can be defined by adding them to the CXXFLAGS definition. In addition, compilations use the environment variable <i>ICMAKE_CPPSTD</i> to set the <b>C++</b> standard to use. E.g., after defining <pre> 
    ICMAKE_CPPSTD=--std=c++26 
       </pre> the compiler uses the options <pre>    --std=c++26 -Werror -Wall -O2
       </pre>  </dd> 
<dt>o</dt> 
<dd><b>//#define DEFCOM &quot;...&quot;</b> <br/> a <i>DEFCOM</i> directive may be added to the <i>icmconf</i> file (the <b>icmstart</b>(1) script can do this for you). It can be specified as: <pre>    #define DEFCOM  &quot;program&quot;
        </pre> in which case <i>icmbuild</i> does program maintenance, or as <pre>    #define DEFCOM  &quot;library&quot;
       </pre> in which case <i>icmbuild</i> does library maintenance.;</dd> 
<dt>o</dt> 
<dd><b>//#define ICM_DEP &quot;-V go&quot;</b> <br/> the existence and implied existence of <i>USE_ALL</i> files (see the description of the <i>USE_ALL</i> directive). When the (deprecated) <i>PRECOMP</i> directive is specified the recency of precompiled headers is ensured (see also the <i>SPCH</i> description, below). By default <i>icm_dep</i> is called with the shown default arguments. If <i>icm_dep</i> should not be called define <i>ICM_DEP</i> as an empty string (<i>&quot;&quot;</i>). <b>Icmake</b>(1)’s man-page contains a separate section about the <i>icm_dep</i> support program;</dd> 
<dt>o</dt> 
<dd><b>#define IH &quot;.ih&quot;</b> <br/> the extension used for internal header files. See <i>#define SPCH</i> below. If <i>SPCH</i> is specified the ttI#define H) directive must also be specified;</dd> 
<dt>o</dt> 
<dd><b>//#define LDFLAGS &quot;&quot;</b> <br/> linker options to use. By default no options are passed to the linker. Its setting is overruled by an identically named environment variable;</dd> 
<dt>o</dt> 
<dd><b>//#define LIBRARY &quot;ofiles&quot;</b> <br/> by defining this directive a local library (<i>libofiles.a</i>) is constructed. When a binary program is built it is linked against this library rather than to the individual object files.</dd> 
 
<dd>If a library instead of a program must be constructed (see also the <i>DEFCOM</i> directive), then the <i>LIBRARY</i> directive specifies the library’s base name (without the <i>lib</i> prefix and without the <i>.a</i> extension). In that case source files are expected in sub-directories of the project’s main directory (i.e., the directory containing <i>icmconf</i>). In that case avoid having source and header files in the project’s main directory. Instead, move such files to a separate sub-directory;</dd> 
<dt>o</dt> 
<dd><b>//#define MAIN &quot;main.cc&quot;</b> <br/> the source file in which the <i>int main</i> function is defined. This directive is required when doing program (rather than library) maintenance.</dd> 
 
<dd>Note: if source files are located in the project’s main directory but library maintenance is intended (e.g., by specifying <i>#define DEFCOM</i> <i>library</i>) then define <i>MAIN</i> to specify a pseudo main source, whose base name is the base name of the header file in the project’s main directory. This, however, is considered a kludge, and should be avoided by moving those source and header files to a separate sub-directory;</dd> 
<dt>o</dt> 
<dd><b>//#define MULTICOMP &quot;...&quot;</b> <br/> Example: <i>#define MULTICOMP &quot;jobs -q&quot;</i></dd> 
 
<dd>This directive activates threaded compilation of source files. When used its first word specifies the name of a file to contain information about which files must be compiled. This must be a plain filename, not containing directory specifiers (like <i>/</i>). Refer to the <b>icmake</b>(1) man-page’s section <i>ICM-MULTICOMP</i> covering options, arguments, and usage of <b>icm-multicomp</b> which is called when <i>#define MULTICOMP</i> is specified;</dd> 
<dt>o</dt> 
<dd><b>//#define NO_PRECOMP_WARNING&quot;</b> <br/> when <i>#define PRECOMP</i> (now deprecated) is specified (see below) a warning is issued when a class-directory does not contain a <i>IH</i> file. Such warnings are suppressed by defining <i>NO_PRECOMP_WARNING</i>. This option is only considered when <i>#define</i> <i>PRECOMP</i> is specified;</dd> 
<dt>o</dt> 
<dd><b>#define OBJ_EXT &quot;.o&quot;</b> <br/> this directive specifies the extension of object modules created by the compiler;</dd> 
<dt>o</dt> 
<dd><b>//#define PRECOMP &quot;-x c++-header&quot;</b> <br/> (deprecated, consider declaring <i>#define SPCH</i> instead) <br/> define this directive to construct class-specific pre-compiled headers (in which case the <i>IH</i>) directive must also be specified. Dependencies between (precompiled) headers are automatically considered. <br/> Existing precompiled headers are removed by <i>icmbuild cleangch</i> (or <i>icmbuild clean</i>. When source files of other languages are compiled the <i>PRECOMP’s -x</i> argument must be adapted to those languages;</dd> 
<dt>o</dt> 
<dd><b>//#define REFRESH</b> <br/> define <i>REFRESH</i> to relink the binary program when <i>icmbuild</i> <i>program</i> is called, even when no file was (re)compiled. This is useful when the program links to external libraries which were updated separately from the currrent project;</dd> 
<dt>o</dt> 
<dd><b>//#define SHARED</b> <br/> this directive is only interpreted when <i>LIBRARY</i> is also specified. If defined a shared library (extension <i>.so*</i>) is built in addition to a static library (extension <i>.a</i>); <br/> The shared library receives <i>VERSION</i> as its version number while soft links using <i>VERSION</i>’s (see below) major version number an no version number are also made available. E.g., if <i>VERSION</i> is defined as <i>1.02.03</i> and <i>#define LIBRARY &quot;demo&quot;</i> then the shared library becomes <i>libdemo.so.1.02.03</i>, with <i>libdemo.so.1</i> soft-linking to it, and <i>libdemo.so</i> soft-linking to <i>libdemo.so.1</i>;</dd> 
<dt>o</dt> 
<dd><b>//#define SHAREDREQ &quot;&quot;</b> <br/> when creating a shared library <i>SHAREDREQ</i> specifies the names of libraries and library paths that are required by the constructed shared library itself. E.g., if a library is found in <i>/usr/lib/special</i>, assuming that the name of the required library is <i>libspecial.so</i>, then use the specification <i>#define SHAREDREQ</i> <i>&quot;-L/usr/lib/special -lspecial&quot;</i>. The <i>/lib</i> and <i>/usr/lib</i> paths are usually automatically visited by the linker and do not have the be specified. This directive is required (possibly as an empty string) if <i>SHARED</i> is defined;</dd> 
<dt>o</dt> 
<dd><b>#define SOURCES &quot;*.cc&quot;</b> <br/> the pattern to locate sources in directories;</dd> 
<dt>o</dt> 
<dd><b>//#define SPCH &quot;...&quot;</b> <br/> Example: <i>#define SPCH &quot;&quot;</i> <br/> If <i>#define SPCH</i> is specified then <i>#define IH</i> must also be specified. <br/> This directive activates the construction of a Single Pre-Compiled Header (SPCH). Refer to the <b>icmake</b>(1) man-page, section <b>ICM-SPCH</b> for specific details and options when constructing a SPCH. The argument string can be empty, or it can contain specifications which are used when constructing a SPCH. The <i>--internal</i> (or <i>-i</i>) option should not be specified as it is used by default when calling <b>icmake -S</b>. <br/> By default the (<i>g++</i>) command constructing the SPCH is echoed to the standard output stream. This can be suppressed by specifying <i>--quiet</i> (or <i>-q</i>) in the <i>SPCH</i> string (e.g., <i>#define SPCH</i> <i>&quot;-q&quot;</i>). Additional options for the compiler can be specified using <i>--option</i> (or <i>-o</i>) specifications.</dd> 
<dt>o</dt> 
<dd><b>//#define SPCH_ARGS &quot;...&quot;</b> <br/> Example: <i>#define SPCH_ARGS &quot;specs f:compiler&quot;</i> <br/> In practice the <i>#define SPCH_ARGS</i> specification is hardly ever required. It requires the specification of the <i>#define SPCH</i> directive. Refer to the <b>icmake</b>(1) man-page, section <b>ICM-SPCH</b> for specific details about this specification. <br/> The first word (<i>specs</i>) defines the name of the file (used by <b>icmake -S</b>) to contain the names of the headers used when constructing the SPCH. If <i>SPCH_ARGS</i> is not specified then <b>icmake -S</b> by default uses <i>specs</i>. When <i>SPCH_ARGS</i> is used the specified name must be a plain filename, not containing directory specifiers (like <i>/</i>) or an extension. <br/> The second word (here: <i>f:compiler</i>) is optional, but when provided defines the file containing the compiler-command to use when constructing the SPCH. By default the SPCH is constructed using the following command (all on one line): <pre>g++ -c -o $2 ${ICMAKE_CPPSTD} -Wall -Werror -O2 -x c++-header $1
       </pre> To the compiler-command options specified by <i>-o</i> specifications provided in the <i>#define SPCH</i> string are added. It is also possible (but probably less convenient) to specify the command directly as <i>SPCH_ARGS’s</i> second word. In that case surround the command by <i>\\’</i> (two backslashes and a quote) characters to ensure that the multi-word specification is interpreted by <b>icmake -S</b> as a single argument.</dd> 
<dt>o</dt> 
<dd><b>#define TMP_DIR &quot;tmp&quot;</b> <br/> the directory in which intermediate results are stored. To avoid cross-device communications it’s probably best to define <i>TMP_DIR</i> as a sub-directory of the project’s main directory;</dd> 
<dt>o</dt> 
<dd><b>//#define USE_ALL &quot;a&quot;</b> <br/> when defining this directive <b>icmbuild</b> looks for directories containing files having the names defined by the <i>USE_ALL</i> specification. All source files in those directories as well as all source files in directories that (recursively) depend on the set of directories under consideration are recompiled, after which the <i>USE_ALL</i> files are removed;</dd> 
<dt>o</dt> 
<dd><b>//#define USE_ECHO ON</b> <br/> when defined as <i>ON</i> (rather than <i>OFF</i>) (system) commands executed by <i>icmbuild</i> are echoed;</dd> 
<dt>o</dt> 
<dd><b>//#define USE_VERSION</b> <br/> when defined (it is defined by default) a file <i>VERSION</i> is read by <i>icmconf</i> to determine the program’s or library’s version, and the project’s release years. The file <i>VERSION</i> must be available in the project’s main directory containing lines like: <pre>    VERSION=1.02.03
    YEARS=2010-2025
      </pre> )</dd>
</dl> <h2>PARSER MAINTENANCE</h2>
<p>The following directives are available in cases where a program uses a parser generator creating a parser class from a grammar specification. By default they’re all commented out, and can be removed if a parser generator is not used. See also the <b>icmstart.rc</b>(7) man-page (section(FINE-TUNING ICMCONF)) for an alternative way to specify the parser-related <i>#defines</i>.</p>
<dl> 
<dt>o</dt> 
<dd><b>//#define PARSER_DIR &quot;&quot;</b> <br/> the sub-directory containing the parser’s specification file. If the <i>PARSER_DIR</i> directory is specified then all other directives in this section must also be specified;</dd> 
<dt>o</dt> 
<dd><b>//#define PARSFILES &quot;&quot;</b> <br/> if the parser specification file named at <i>PARSSPEC</i> itself includes additional specification files, then patterns matching these additional grammar specification files should be specified here. The pattern is interpreted in the directory specified at <i>PARSER_DIR</i> and could contain a subdirectory name (e.g. <i>specs/*</i>). When files matching the pattern are modified then a new parser is created;</dd> 
<dt>o</dt> 
<dd><b>//#define PARSFLAGS &quot;-V&quot;</b> <br/> the flags that are used when calling the program specified at <i>PARSGEN</i>;</dd> 
<dt>o</dt> 
<dd><b>//#define PARSGEN &quot;bisonc++&quot;</b> <br/> the name of the program generating the parser;</dd> 
<dt>o</dt> 
<dd><b>//#define PARSOUT &quot;parse.cc&quot;</b> <br/> the name of the file generated by the parser generator (used by <i>icmbuild</i> when checking the timestamps of parser specification <b>s</b>);</dd> 
<dt>o</dt> 
<dd><b>//#define PARSSPEC &quot;grammar&quot;</b> <br/> the name of the parser specification file. This file is expected in the directory specified by the <i>PARSER_DIR</i> directive.  </dd>
</dl> <h2>SCANNER MAINTENANCE</h2>
<p>The following directives are available in cases where a program uses a scanner generator creating a lexical scanner class from a set of regular expressions. By default they’re all commented out, and can be removed if a scanner generator is not used. See also the <b>icmstart.rc</b>(7) man-page (section(FINE-TUNING ICMCONF)) for an alternative way to specify the scanner-related <i>#defines</i>.</p>
<dl> 
<dt>o</dt> 
<dd><b>#define SCANNER_DIR &quot;&quot;</b> <br/> the subdirectory containing the scanner’s specification file. If the <i>SCANNER_DIR</i> directory is specified then all other directives in this section must also be specified;</dd> 
<dt>o</dt> 
<dd><b>#define SCANFILES &quot;&quot;</b> <br/> if the lexical scanner specification file named at <i>SCANSPEC</i> itself includes additional specification files, then patterns matching these additional lexer specification files should be specified here. The pattern is interpreted in the directory specified at <i>SCANNER_DIR</i> and could contain a subdirectory name (e.g. <i>specs/*</i>). When files matching the pattern are modified then a new lexical scanner is created. By default no additional specification files are used;</dd> 
<dt>o</dt> 
<dd><b>#define SCANFLAGS &quot;&quot;</b> <br/> the flags that are used when calling the program specified at <i>SCANGEN</i>;</dd> 
<dt>o</dt> 
<dd><b>#define SCANGEN &quot;flexc++&quot;</b> <br/> the name of the program generating the lexical scanner;</dd> 
<dt>o</dt> 
<dd><b>#define SCANOUT &quot;lex.cc&quot;</b> <br/> the name of the file generated by the lexical scanner (which is used by <i>icmbuild</i> when checking the timestamps of scanner specification <b>s</b>).</dd> 
<dt>o</dt> 
<dd><b>#define SCANSPEC &quot;lexer&quot;</b> <br/> the name of the lexical scanner specification file. This file is expected in the directory specified by the <i>SCANNER_DIR</i> directive.  </dd>
</dl> <h2>FILES</h2>
<p>The mentioned paths are sugestive only and may be installation dependent:</p>
<dl> 
<dt>o</dt> 
<dd><b>/usr/share/icmake/CLASSES</b> <br/> : example of an <b>icmconf</b> <i>CLASSES</i> file;</dd> 
<dt>o</dt> 
<dd><b>/usr/share/icmake/icmconf</b> <br/> : default (skeleton) <b>icmbuild</b> resource files, like <i>main.cc,</i> <i>usage.cc</i>, etc.;</dd> 
<dt>o</dt> 
<dd><b>/etc/icmake</b> <br/> : directory containing the default system-wide <b>icmstart</b>(1) configuration file;</dd> 
<dt>o</dt> 
<dd><b>$HOME/.icmake</b> <br/> : optional user-defined directory containing user-defined specifications overruling the system-wide definitions. This directory is the proper location for a file <i>AUTHOR</i> defining the <i>AUTHOR</i> directive with the user’s name. E.g., my <i>.icmake/AUTHOR</i> file contains: <pre>    #define AUTHOR  &quot;Frank B. Brokken (f.b.brokken@rug.nl)&quot;;
       </pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ccache/">ccache</a></b>(1), <b>icmake</b>(1), <b>icmbuild</b>(1), <b>icmstart</b>(1), <b>icmstart.rc</b>(7).</p> <h2>BUGS</h2>
<p>None reported.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
