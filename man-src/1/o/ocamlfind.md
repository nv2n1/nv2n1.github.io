---

title: "ocamlfind(1)"
name: "ocamlfind"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamlfind/"
description: "ocamlfind – [Command-line interface of the Package manager]"
---

<p>ocamlfind – [Command-line interface of the Package manager]</p> <h2>SYNOPSIS</h2>
<pre><code>       ocamlfind query [-help | other options] 
package_name
 ...
   or: ocamlfind ocamlc [-help | other options] 
file
 ...
   or: ocamlfind ocamlcp [-help | other options] 
file
 ...
   or: ocamlfind ocamlmktop [-help | other options] 
file
 ...
   or: ocamlfind ocamlopt [-help | other options] 
file
 ...
   or: ocamlfind ocamldoc [-help | other options] 
file
 ...
   or: ocamlfind ocamldep [-help | other options] 
file
 ...
   or: ocamlfind ocamlmklib [-help | other options] 
file
 ...
   or: ocamlfind ocamlbrowser [-help | other options]
   or: ocamlfind install [-help | other options] 
package_name
 
file
 ...
   or: ocamlfind remove [-help | other options] 
package_name
   or: ocamlfind lint 
META
   or: ocamlfind list [-describe]
   or: ocamlfind printppx [-help | other options] 
package_name
 ...
   or: ocamlfind printconf [ variable ]
   or: ocamlfind 
package
/
command
 
arg
 ...
Optional toolchain selection by:
  ocamlfind -toolchain 
name
 ...</code></pre><h2>THE 'query' SUBCOMMAND</h2> <h3>Synopsis</h3>
<pre>ocamlfind query [ -predicates 
<i>p</i>
<b>  | </b>
<b></b>
                  -format 
<i>f</i>
<b> |</b>
<b></b>
                  -long-format | -l |
                  -i-format |
                  -l-format | 
                  -a-format |
                  -o-format | 
                  -p-format |
                  -prefix 
<i>p</i>
<b> |</b>
<b></b>
                  -separator 
<i>s</i>
<b> | </b>
<b></b>
                  -suffix 
<i>s</i>
<b> |</b>
<b></b>
                  -pp |
                  -descendants | -d |
                  -recursive  | -r
                  -qe | -qo] 
<i>package</i>
<b> ...</b>
</pre> <h3>Description</h3>
<p>This command looks packages up, sorts them optionally, and prints attributes of them. If the option -recursive (short: -r) is not specified, exactly the packages given on the command line are looked up; if -recursive is present, the packages and all their ancestors, or if -descendants (short: -d) is present, too, all their descendants are printed.</p>
<p>Package lookup and the selection of the attributes of the packages can be modified by specifying predicates; without a -predicates option the empty set of predicates is used. Note that even the lookup is influenced by the set of actual predicates as the &quot;requires&quot; variables may be conditional.</p>
<p>What is printed about a package depends on the specified format; there are a number of options that modify the format. Some formats denote sets of values (such as -format %a), in which case multiple output records are printed for every package. (It is even possible to specify formats denoting the Cartesian product of sets, such as -format %a%o, but this does not make sense.) Before the first output record the prefix is printed, and the suffix after the last record. Between two records the separator is printed.</p> <h3>Options</h3>
<p>-predicates <i>p</i></p>

<p>Sets the set of actual predicates. The argument <i>p</i> is a list of predicate names separated by commas and/or whitespace. If multiple -predicates options are given, the union of all specified sets is effectively used.</p>

<p>-format <i>f</i></p>

<p>Sets the format to the string <i>f</i>. Characters preceded by a percent sign are interpreted as placeholders; all other characters mean themselves. The defined placeholders are listed below. The default format is &quot;%d&quot;.</p>

<p>-long-format or -l</p>

<p>Sets the format such that all relevant variables are printed.</p>

<p>-i-format</p>

<p>Same as -format &quot;-I %d&quot;, i.e. directory options for ocamlc are printed.</p>

<p>-l-format</p>

<p>Same as -format &quot;-ccopt -L%d&quot;, i.e. directory options for the linker backend are printed.</p>

<p>-a-format</p>

<p>Same as -format &quot;%+a&quot;, i.e. archive file names are printed.</p>

<p>-o-format</p>

<p>Same as -format &quot;%o&quot;, i.e. linker options are printed.</p>

<p>-p-format</p>

<p>Same as -format &quot;%p&quot;, i.e. package names are printed.</p>

<p>-prefix <i>p</i></p>

<p>Sets the prefix that is printed before the first output record to the given string. The default prefix is the empty string.</p>

<p>-suffix <i>s</i></p>

<p>Sets the suffix that is printed after the last output record to the given string. The default suffix is the empty string.</p>

<p>-separator <i>s</i></p>

<p>Sets the separator that is printed between output records to the given string. The default separator is a linefeed character.</p>

<p>-recursive or -r</p>

<p>Not only the packages given on the command line are queried but also all ancestors or descendants. If the option -descendants is specified, too, the descendants are printed, otherwise the ancestors. The packages are topologically sorted.</p>

<p>-descendants -d</p>

<p>Instead of the ancestors the descendants of the given packages are queried. This option implies -recursive.</p>

<p>-pp</p>

<p>Query preprocessor packages (camlp4 syntax extensions). Normally it is not needed to set -predicates, except you need the archives (then add -predicates byte). This option implies -recursive.</p>

<p>-qe</p>

<p>Do not print most errors to stderr, just set the exit code</p>

<p>-qo</p>

<p>Do not print the regular output.</p>
 <h3>Placeholders meaningful in the -format option</h3>
<p>%%</p>

<p>Replaced by a single percent sign</p>

<p>%p</p>

<p>Replaced by the package name</p>

<p>%d</p>

<p>Replaced by the package directory</p>

<p>%m</p>

<p>Replaced by the path to the META file (new since findlib-1.6)</p>

<p>%D</p>

<p>Replaced by the package description</p>

<p>%v</p>

<p>Replaced by the version string</p>

<p>%a</p>

<p>Replaced by the archive filename. If there is more than one archive, a separate output record is printed for every archive.</p>

<p>%+a</p>

<p>Like %a, but the filenames are converted to absolute paths (&quot;+&quot; and &quot;@&quot; notations are resolved)</p>

<p>%A</p>

<p>Replaced by the list of archive filenames.</p>

<p>%+A</p>

<p>Like %A, but the filenames are converted to absolute paths (&quot;+&quot; and &quot;@&quot; notations are resolved)</p>

<p>%o</p>

<p>Replaced by one linker option. If there is more than one option, a separate output record is printed for every option.</p>

<p>%O</p>

<p>Replaced by the list of linker options.</p>

<p>%(<i>property</i>)</p>

<p>Replaced by the value of the property named in parentheses, or the empty string if not defined.</p>
 <h2>THE SUBCOMMANDS 'ocamlc', 'ocamlcp', 'ocamlopt', and 'ocamlmktop'</h2> <h3>Synopsis</h3>
<pre>ocamlfind ( ocamlc | ocamlcp | ocamlopt | ocamlmktop )
          [ -package 
<i>package-name-list</i>
<b> |</b>
<b></b>
            -linkpkg |
            -predicates 
<i>pred-name-list</i>
<b> |</b>
<b></b>
            -dontlink 
<i>package-name-list</i>
<b> |</b>
<b></b>
            -syntax 
<i>pred-name-list</i>
<b> |</b>
<b></b>
            -ppopt 
<i>camlp4-arg</i>
<b> |</b>
<b></b>
            -ppxopt 
<i>package</i>
<b>,</b>
<i>arg</i>
<b> |</b>
<b></b>
            -dllpath-pkg 
<i>package-name-list</i>
<b> |</b>
<b></b>
            -dllpath-all |
            -passopt 
<i>arg</i>
<b> |</b>
<b></b>
            -passrest 
<i>arg...</i>
<b> |</b>
<b></b>
            -only-show |
            
<i>standard-option</i>
<b> ]</b>
<b></b>
          
<i>file</i>
<b> ...</b>
</pre> <h3>Description</h3>
<p>These subcommands are drivers for the compilers with the same names, i.e. &quot;ocamlfind ocamlc&quot; is a driver for &quot;ocamlc&quot;, and so on. The subcommands understand all documented options of the compilers (here called <i>standard-options</i>), but also a few more options. If these subcommands are invoked only with standard options, they behave as if the underlying compiler had been called directly. The extra options modify this.</p>
<p>Internally, these subcommands transform the given list of options and file arguments into an invocation of the driven compiler. This transformation only adds options and files, and the relative order of the options and files passed directly is unchanged.</p>
<p>If there are -package options, additional directory search specifiers will be included (&quot;-I&quot;, and &quot;-ccopt -I&quot;), such that files of all named packages and all ancestors can be found.</p>
<p>The -linkpkg option causes that the packages listed in the -package options and all necessary ancestors are linked in. This means that the archive files implementing the packages are inserted into the list of file arguments.</p>
<p>As the package database is queried a set of predicates is needed. Most predicates are set automatically, see below, but additional predicates can be given by a -predicates option.</p>
<p>If there is a -syntax option, the drivers assume that a preprocessor is to be used. In this case, the preprocessor command is built first in a preprocessor stage, and this command is passed to the compiler using the -pp option. The set of predicates in the preprocessor stage is different from the set in the compiler/linker stage.</p> <h3>Options for compiling and linking</h3>
<p>Here, only the additional options not interpreted by the compiler but by the driver itself, and options with additional effects are explained. Some options are only meaningful for the preprocessor call, and are explained below.</p>

<p>-package <i>package-name-list</i></p>

<p>Adds the listed package names to the set of included packages. The package names may be separated by commas and/or whitespace. In the transformed command, for every package of the set of included packages and for any ancestor a directory search option is inserted after the already given options. This means that &quot;-I&quot; and &quot;-ccopt -I&quot; options are added for every package directory.</p>

<p>-linkpkg</p>

<p>Causes that in the transformed command all archives of the packages specified by -packages and all their ancestors are added to the file arguments. More precisely, these archives are inserted before the first given file argument. Furthermore, &quot;-ccopt -L&quot; options for all package directories, and the linker options of the selected packages are added, too. Note that the archives are inserted in topological order while the linker options are added in reverse toplogical order.</p>

<p>-predicates <i>pred-name-list</i></p>

<p>Adds the given predicates to the set of actual predicates. The predicates must be separated by commas and/or whitespace.</p>

<p>-dontlink <i>package-name-list</i></p>

<p>This option modifies the behaviour of -linkpkg. Packages specified here and all ancestors are not linked in. Again the packages are separated by commas and/or whitespace.</p>

<p>-dllpath-pkg <i>package-name-list</i></p>

<p>For these packages -dllpath options are added to the compiler command. This may be useful when the ld.conf file is not properly configured.</p>

<p>-dllpath-all</p>

<p>For all linked packages -dllpath options are added to the compiler command. This may be useful when the ld.conf file is not properly configured.</p>

<p>-passopt <i>arg</i></p>

<p>The argument <i>arg</i> is passed directly to the underlying compiler. This is needed to specify undocumented compiler options.</p>

<p>-passrest <i>arg...</i></p>

<p>All following arguments <i>arg...</i> are passed directly to the underlying compiler. This is needed to specify undocumented compiler options.</p>

<p>-only-show</p>

<p>Only prints the constructed command (ocamlc/ocamlopt) to stdout, but does not execute the command. (This is for the unlikely event that you need a wrapper around ocamlfind.)</p>

<p>-verbose</p>

<p>This standard option is interpreted by the driver, too.</p>

<p>-thread</p>

<p>This standard option causes that the predicate &quot;mt&quot; is added to the set of actual predicates. If POSIX threads are available, the predicate &quot;mt_posix&quot; is selected, too. If only VM threads are available, the predicate &quot;mt_vm&quot; is included into the set, and the compiler switch is changed into -vmthread.</p><p>Note that the presence of the &quot;mt&quot; predicate triggers special fixup of the dependency graph (see below).</p> 
<p>-vmthread</p>

<p>This standard option causes that the predicates &quot;mt&quot; and &quot;mt_vm&quot; are added to the set of actual predicates.</p><p>Note that the presence of the &quot;mt&quot; predicate triggers special fixup of the dependency graph (see below).</p> 
<p>-p</p>

<p>This standard option of &quot;ocamlopt&quot; causes that the predicate &quot;gprof&quot; is added to the set of actual predicates.</p>
 <h3>Options for preprocessing</h3>
<p>The options relevant for the preprocessor are the following:</p>

<p>-package <i>package-name-list</i></p>

<p>These packages are considered while looking up the preprocessor arguments. (It does not cause problems that the same -package option is used for this purpose, because the set of predicates is different.) It is recommended to mention at least camlp4 here if the preprocessor is going to be used.</p>

<p>-syntax <i>pred-name-list</i></p>

<p>These predicates are assumed to be true in addition to the standard preprocessor predicates. See below for a list.</p>

<p>-ppopt <i>camlp4-arg</i></p>

<p>This argument is passed to the camlp4 call.</p>

<p>-ppxopt <i>package</i>,<i>arg</i></p>

<p>Add <i>arg</i> to the ppx preprocessor invocation specified via the &quot;ppx&quot; property in the META file of <i>package</i>.</p>
 <h3>Predicates for compiling and linking</h3>
<p>byte</p>

<p>The &quot;byte&quot; predicate means that one of the bytecode compilers is used. It is automatically included into the predicate set if the &quot;ocamlc&quot;, &quot;ocamlcp&quot;, or &quot;ocamlmktop&quot; compiler is used.</p>

<p>native</p>

<p>The &quot;native&quot; predicate means that the native compiler is used. It is automatically included into the predicate set if the &quot;ocamlopt&quot; compiler is used.</p>

<p>toploop</p>

<p>The &quot;toploop&quot; predicate means that the toploop is available in the linked program. This predicate is only set when the toploop is actually being executed, not when the toploop is created (this changed in version 1.0.4 of findlib).</p>

<p>create_toploop</p>

<p>This predicate means that a toploop is being created (using ocamlmktop).</p>

<p>mt</p>

<p>The &quot;mt&quot; predicate means that the program is multi-threaded. It is automatically included into the predicate set if the -thread option is given.</p>

<p>mt_posix</p>

<p>The &quot;mt_posix&quot; predicate means that in the case &quot;mt&quot; is set, too, the POSIX libraries are used to implement threads. &quot;mt_posix&quot; is automatically included into the predicate set if the variable &quot;type_of_threads&quot; in the META description of the &quot;threads&quot; package has the value &quot;posix&quot;. This is normally the case if &quot;findlib&quot; is configured for POSIX threads.</p>

<p>mt_vm</p>

<p>The &quot;mt_vm&quot; predicate means that in the case &quot;mt&quot; is set, too, the VM thread emulation is used to implement multi-threading.</p>

<p>gprof</p>

<p>The &quot;gprof&quot; predicate means that in the case &quot;native&quot; is set, too, the program is compiled for profiling. It is automatically included into the predicate set if &quot;ocamlopt&quot; is used and the -p option is in effect.</p>

<p>autolink</p>

<p>The &quot;autolink&quot; predicate means that ocamlc is able to perform automatic linking. It is automatically included into the predicate set if ocamlc knows automatic linking (from version 3.00), but it is not set if the -noautolink option is set.</p>

<p>syntax</p>

<p>This predicate is set if there is a -syntax option. It is set both for the preprocessor and the compiler/linker stage, and it can be used to find out whether the preprocessor is enabled or not.</p>
 <h3>Predicates for preprocessing</h3>
<p>preprocessor</p>

<p>This predicate is always set while looking up the preprocessor arguments. It can be used to distinguish between the preprocessor stage and the compiler/linker stage.</p>

<p>syntax</p>

<p>This predicate is set if there is a -syntax option. It is set both for the preprocessor and the compiler/linker stage, and it can be used to find out whether the preprocessor is enabled or not.</p>

<p>camlp4o</p>

<p>This is the reserved predicate for the standard OCaml syntax. It can be used in the -syntax predicate list.</p>

<p>camlp4r</p>

<p>This is the reserved predicate for the revised OCaml syntax. It can be used in the -syntax predicate list.</p>
 <h3>Special behaviour of 'ocamlmktop'</h3>
<p>As there is a special module Topfind that supports loading of packages in scripts, the &quot;ocamlmktop&quot; subcommand can add initialization code for this module. This extra code is linked into the executable if &quot;findlib&quot; is in the set of effectively linked packages.</p> <h3>Fixup of the dependency graph for multi-threading</h3>
<p>For a number of reasons the presence of the &quot;mt&quot; predicate triggers that (1) the package &quot;threads&quot; is added to the list of required packages and (2) the package &quot;threads&quot; becomes prerequisite of all other packages (except of itself and a few hardcoded exceptions). The effect is that the options -thread and -vmthread automatically select the &quot;threads&quot; package, and that &quot;threads&quot; is inserted at the right position in the package list.</p> <h3>Extended file naming</h3>
<p>At a number of places one can not only refer to files by absolute or relative path names, but also by extended names. These have two major forms: &quot;+<i>name</i>&quot; refers to the subdirectory <i>name</i> of the standard library directory, and &quot;@<i>name</i>&quot; refers to the package directory of the package <i>name</i>. Both forms can be continued by a path, e.g. &quot;@netstring/netstring_top.cma&quot;.</p>
<p>You can use extended names: (1) With -I options, (2) as normal file arguments of the compiler, (3) in the &quot;archive&quot; property of packages.</p> <h3>How to set the names of the compiler executables</h3>
<p>Normally, the OCaml bytecode compiler can be called under the name ocamlc. However, this is not always true; sometimes a different name is chosen.</p>
<p>You can instruct ocamlfind to call executables with other names than ocamlc, ocamlopt, ocamlmktop, and ocamlcp. If present, the environment variable OCAMLFIND_COMMANDS is interpreted as a mapping from the standard names to the actual names of the executables. It must have the following format: </p>

<pre><i>standardname1</i>
<b>=</b>
<i>actualname1</i>
<b> </b>
<i>standardname2</i>
<b>=</b>
<i>actualname2</i>
<b> ...</b>
</pre>
<p>Example: You may set OCAMLFIND_COMMANDS as follows: </p>

<pre>OCAMLFIND_COMMANDS='ocamlc=ocamlc-3.00 ocamlopt=ocamlopt-3.00'
export OCAMLFIND_COMMANDS
</pre>
<p>Alternatively, you can change the configuration file findlib.conf.</p> <h2>THE SUBCOMMAND 'ocamlmklib'</h2> <h3>Synopsis</h3>
<pre>ocamlfind ocamlmklib
          [ -package 
<i>package-name-list</i>
<b> |</b>
<b></b>
            -predicates 
<i>pred-name-list</i>
<b> |</b>
<b></b>
            -dllpath-pkg 
<i>package-name-list</i>
<b> |</b>
<b></b>
            -dllpath-all |
            -passopt 
<i>arg</i>
<b> |</b>
<b></b>
            -passrest 
<i>arg...</i>
<b> |</b>
<b></b>
            
<i>standard-option</i>
<b> ]</b>
<b></b>
            
<i>file</i>
<b> ...</b>
</pre> <h3>Description</h3>
<p>This is a wrapper around ocamlmklib, and creates library archives and DLLs. In addition to the standard options, one can use -package to add the search path of packages. Note that no predicates are set by default - the wrapper does not know whether this is about byte or native code linking.</p>
<p>This wrapper is mostly provided for completeness.</p> <h2>THE 'ocamldep' SUBCOMMAND</h2> <h3>Synopsis</h3>
<pre>ocamlfind ocamldep [-package 
<i>package-name-list</i>
<b> |</b>
<b></b>
                    -syntax 
<i>pred-name-list</i>
<b> |</b>
<b></b>
                    -ppopt 
<i>camlp4-arg</i>
<b> |</b>
<b></b>
                    -passopt 
<i>arg</i>
<b> |</b>
<b></b>
                    -passrest 
<i>arg...</i>
<b> |</b>
<b></b>
                    -verbose |
                    
<i>standard-option</i>
<b>] </b>
<i>file</i>
<b> ...</b>
</pre> <h3>Description</h3>
<p>This command is a driver for the tool ocamldep of the OCaml distribution. This driver is only useful in conjunction with the preprocessor camlp4; otherwise it does not provide more functions than ocamldep itself.</p> <h3>Options</h3>
<p>Here, only the additional options not interpreted by ocamldep but by the driver itself, and options with additional effects are explained.</p>

<p>-package <i>package-name-list</i></p>

<p>The packages named here are only used to look up the preprocessor options. The package camlp4 should be specified anyway, but further packages that add capabilities to the preprocessor can also be passed.</p>

<p>-syntax <i>pred-name-list</i></p>

<p>The predicates that are in effect during the look-up of the preprocessor options. At least, either camlp4o (selecting the normal syntax), or camlp4r (selecting the revised syntax) should be specified.</p>

<p>-ppopt <i>camlp4-arg</i></p>

<p>An option that is passed through to the camlp4 call.</p>

<p>-passopt <i>arg</i></p>

<p>An option that is passed through to the ocamldep call.</p>

<p>-passrest <i>arg...</i></p>

<p>All further arguments are passed down to ocamldep unprocessed</p>

<p>-verbose</p>

<p>Displays the resulting ocamldep command (for debugging)</p>
 <h3>Example</h3>
<p>A typical way of using this driver: </p>

<pre>ocamlfind ocamldep -package camlp4,xstrp4 -syntax camlp4r file1.ml file2.ml
</pre><p>This command outputs the dependencies of file1.ml and file2.ml, although these modules make use of the syntax extensions provided by xstrp4 and are written in revised syntax.</p><h2>THE 'ocamlbrowser' SUBCOMMAND</h2> <h3>Synopsis</h3>
<pre>ocamlfind ocamlbrowser [-package 
<i>package-name-list</i>
<b> |</b>
<b></b>
                        -all |
                        -passopt 
<i>arg</i>
<b> </b>
<b></b>
                        -passrest ]
</pre> <h3>Description</h3>
<p>This driver calls the ocamlbrowser with package options. With -package, the specified packages are included into the search path of the browser, and the modules of these packages become visible (in addition to the standard library). The option -all causes that all packages are selected that are managed by findlib.</p>
<p>As for other drivers, the options -passopt and -passrest can be used to pass arguments directly to the ocamlbrowser program.</p> <h2>THE SUBCOMMAND 'ocamldoc'</h2> <h3>Synopsis</h3>
<pre>ocamlfind ocamldoc
          [ -package 
<i>package-name-list</i>
<b> |</b>
<b></b>
            -predicates 
<i>pred-name-list</i>
<b> |</b>
<b></b>
            -syntax 
<i>pred-name-list</i>
<b> |</b>
<b></b>
            -ppopt 
<i>camlp4-arg</i>
<b> |</b>
<b></b>
            
<i>standard-option</i>
<b> ]</b>
<b></b>
          
<i>file</i>
<b> ...</b>
</pre> <h3>Description</h3>
<p>This subcommand is a driver for ocamldoc. It undestands all options ocamldoc supports plus the mentioned findlib options. Basically, the -package options are translated into -I options, and the selected syntax options are translated into camlp4 options.</p> <h3>Options</h3>
<p>Here, only the additional options not interpreted by ocamldep but by the driver itself, and options with additional effects are explained.</p>

<p>-package <i>package-name-list</i></p>

<p>Adds the listed package names to the set of included packages. The package names may be separated by commas and/or whitespace. In the transformed command, for every package of the set of included packages and for any ancestor a directory search option is inserted after the already given options. This means that &quot;-I&quot; options are added for every package directory.</p>

<p>-predicates <i>pred-name-list</i></p>

<p>Adds the given predicates to the set of actual predicates. The predicates must be separated by commas and/or whitespace.</p>

<p>-syntax <i>pred-name-list</i></p>

<p>The predicates that are in effect during the look-up of the preprocessor options. At least, either camlp4o (selecting the normal syntax), or camlp4r (selecting the revised syntax) should be specified.</p>

<p>-ppopt <i>camlp4-arg</i></p>

<p>An option that is passed through to the camlp4 call.</p>
 <h2>THE 'install' SUBCOMMAND</h2> <h3>Synopsis</h3>
<pre>ocamlfind install [ -destdir 
<i>directory</i>
<b> ]</b>
<b></b>
                  [ -metadir 
<i>directory</i>
<b> ]</b>
<b></b>
                  [ -ldconf 
<i>path</i>
<b> ]</b>
<b></b>
                  [ -dont-add-directory-directive ]
                  [ -patch-version 
<i>string</i>
<b> ]</b>
<b></b>
                  [ -patch-rmpkg 
<i>name</i>
<b> ]</b>
<b></b>
                  [ -patch-archives ]
                  [ -dll ] [ -nodll ] [ -optional ] [ -add ]
                  
<i>package_name</i>
<b> </b>
<i>file</i>
<b> ...</b>
</pre> <h3>Description</h3>
<p>This subcommand installs a new package either at the default location (see the variable destdir of findlib.conf), or in the directory specified by the -destdir option. This means that a new package directory is created and that the files on the command line are copied to this directory. It is required that a META file is one of the files copied to the target directory.</p>
<p>Note that package directories should be flat (no subdirectories). Existing packages are never overwritten.</p>
<p>It is possible to have a separate directory for all the META files. If you want that, you have either to set the variable metadir of findlib.conf, or to specify the -metadir option. In this case, the file called META is copied to the specified directory and renamed to META.p (where p is the package name), while all the other files are copied to the package directory as usual. Furthermore, the META file is modified such that the directory variable contains the path of the package directory.</p>
<p>The option -dont-add-directory-directive prevents the installer from adding a directory variable.</p>
<p>If there are files ending in the suffixes .so or .dll, the package directory will be added to the DLL configuration file ld.conf, such that the dynamic loader can find the DLL. The location of this file can be overridden by the -ldconf option. To turn this feature off, use &quot;-ldconf ignore&quot;; this causes that the ld.conf file is not modified.</p>
<p>However, if there is a stublibs directory in site-lib, the DLLs are not installed in the package directory, but in this directory that is shared by all packages that are installed at the same location. In this case, the configuration file ld.conf is not modified, so you do not need to say &quot;-ldconf ignore&quot; if you prefer this style of installation.</p>
<p>The options -dll and -nodll can be used to control exactly which files are considered as DLLs and which not. By default, the mentioned suffix rule is in effect: files ending in &quot;.so&quot; (Unix) or &quot;.dll&quot; (Windows) are DLLs. The switch -dll changes this, and all following files are considered as DLLs, regardless of their suffix. The switch -nodll expresses that the following files are not DLLs, even if they have a DLL-like suffix. For example, in the following call the files f1 and f2 are handled by the suffix rule; f3 and f4 are DLLs anyway; and f5 and f6 are not DLLs: </p>

<pre>ocamlfind install p f1 f2 -dll f3 f4 -nodll f5 f6
</pre>
<p>The switch -optional declares that all following files are optional, i.e. the command will not fail if files do not exist.</p>
<p>The -patch options may be used to change the contents of the META files while it is being installed. The option -patch-version changes the contents of the top-level &quot;version&quot; variable. The option -patch-rmpkg removes the given subpackage. The option -patch-archives is experimental, in particular it removes all non-existing files from &quot;archive&quot; variables, and even whole subpackages if the archives are missing.</p>
<p>The effect of -add is to add further files to an already installed packages.</p> <h2>THE 'remove' SUBCOMMAND</h2> <h3>Synopsis</h3>
<pre>ocamlfind remove [ -destdir 
<i>directory</i>
<b> ]</b>
<b></b>
                 [ -metadir 
<i>directory</i>
<b> ]</b>
<b></b>
                 [ -ldconf 
<i>path</i>
<b> ]</b>
<b></b>
                 
<i>package_name</i>
</pre> <h3>Description</h3>
<p>The package will removed if it is installed at the default location (see the variable destdir of findlib.conf). If the package resides at a different location, it will not be removed by default; however, you can pass an alternate directory for packages by the -destdir option. (This must be the same directory as specified at installation time.)</p>
<p>Note that package directories should be flat (no subdirectories); this subcommand cannot remove deep package directories.</p>
<p>If you have a separate directory for META files, you must either configure this directory by the metadir variable of findlib.conf, or by specifying the -metadir option.</p>
<p>The command does not fail if the package and/or the META file cannot be located. You will get a warning only in this case.</p>
<p>If the package directory is mentioned in the ld.conf configuration file for DLLs, it will be tried to remove this entry from the file. The location of this file can be overridden by the -ldconf option. To turn this feature off, use &quot;-ldconf ignore&quot;; this causes that the ld.conf file is not modified.</p>
<p>If there is a stublibs directory, it is checked whether the package owns any of the files in this directory, and the owned files will be deleted.</p> <h2>THE 'list' SUBCOMMAND</h2> <h3>Synopsis</h3>
<pre>ocamlfind list [-describe]
</pre> <h3>Description</h3>
<p>This command lists all packages in the search path. The option -describe outputs the package descriptions, too.</p> <h2>THE 'printppx' SUBCOMMAND</h2> <h3>Synopsis</h3>
<pre>ocamlfind printppx
          [ -predicates 
<i>pred-name-list</i>
<b> ]</b>
<b></b>
          [ -ppxopt 
<i>package</i>
<b>,</b>
<i>arg</i>
<b> ]</b>
<b></b>
          
<i>package</i>
<b> ...</b>
</pre> <h3>Description</h3>
<p>This command prints the ppx preprocessor options as they would occur in an OCaml compiler invocation for the packages listed in the command. The output includes one &quot;-ppx&quot; option for each preprocessor. The possible options have the same meaning as for &quot;ocamlfind ocamlc&quot;. The option &quot;-predicates&quot; adds assumed predicates and &quot;-ppxopt <i>package</i>,<i>arg</i>&quot; adds &quot;<i>arg</i>&quot; to the ppx invocation of package <i>package</i>.</p>
<p>The output of &quot;ocamlfind printppx&quot; will contain quotes &quot;&quot;&quot; for ppx commands that contain space-separated arguments. In this case $(ocamlfind printppx ...) won't work as naively expected, because many shells (including bash and dash) perform field splitting on the result of command substitutions without honoring quotes.</p> <h2>THE 'lint' SUBCOMMAND</h2> <h3>Synopsis</h3>
<pre>ocamlfind lint 
<i>file</i>
</pre> <h3>Description</h3>
<p>Checks the META file, and reports possible problems.</p> <h2>THE 'printconf' SUBCOMMAND</h2> <h3>Synopsis</h3>
<pre>ocamlfind printconf [ conf | path | destdir | metadir | metapath | stdlib | ldconf ]
</pre> <h3>Description</h3>
<p>This command prints the effective configuration after reading the configuration file, and after applying the various environment variables overriding settings. When called without arguments, the command prints all configuration options in a human-readable form. When called with an argument, only the value of the requested option is printed without explaining texts:</p>

<p>conf</p>

<p>Prints the location of the configuration file findlib.conf</p>

<p>path</p>

<p>Prints the search path for packages. The members of the path are separated by linefeeds.</p>

<p>destdir</p>

<p>Prints the location where package are installed and removed by default.</p>

<p>metadir</p>

<p>Prints the location where META files are installed and removed (if the alternative layout is used).</p>

<p>metapath</p>

<p>Prints the path where the META file is installed for a fictive package. The name of the package is marked with '%s' in the path. For instance, this command could output &quot;/some/path/%s/META&quot; or &quot;/some/path/META.%s&quot;, depending on the layout.</p>

<p>stdlib</p>

<p>Prints the location of the standard library.</p>

<p>ldconf</p>

<p>Prints the location of the ld.conf file</p>
 <h2>THE SUBCOMMAND CALLING PACKAGE PROGRAMS</h2> <h3>Synopsis</h3>
<pre>ocamlfind 
<i>pkg</i>
<b>/</b>
<i>cmd</i>
<b> </b>
<i>argument</i>
<b> ...</b>
</pre> <h3>Description</h3>
<p>This subcommand is useful to call programs that are installed in package directories. It looks up the directory for <i>pkg</i> and calls the command named <i>cmd</i> in this directory. The remaining arguments are passed to this command.</p>
<p>argv(0) contains the absolute path to the command, and argv(1) and the following argv entries contain the arguments. The working directory is not changed.</p>
<p>Example: To call the program &quot;x&quot; that is installed in package &quot;p&quot;, with arguments &quot;y&quot; and &quot;z&quot;, run:</p>

<pre>ocamlfind p/x y z
</pre> <h2>CONFIGURATION FILE, ENVIRONMENT VARIABLES</h2>
<p>The configuration file and environment variables are documented in the manual page for findlib.conf.</p> <h2>HOW TO SET THE TOOLCHAIN</h2> <h3>Synopsis</h3>
<pre>ocamlfind -toolchain 
<i>name</i>
<b> ...</b>
</pre> <h3>Description</h3>
<p>The -toolchain option can be given before any other command, e.g.</p>

<pre>ocamlfind -toolchain foo ocamlc -c file.ml
</pre><p>compiles file.ml with toolchain &quot;foo&quot;. By selecting toolchains one can switch to different command sets. For instance, the toolchain &quot;foo&quot; may consist of a patched ocamlc compiler. See findlib.conf how to configure toolchains.</p>
