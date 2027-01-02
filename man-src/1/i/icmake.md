---
title: "icmake(1)"
name: "icmake"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icmake/"
description: "icmake – A program maintenance (make) utility using a C-like grammar"
---

<p>icmake – A program maintenance (<i>make</i>) utility using a <b>C</b>-like grammar</p> <h2>SYNOPSIS</h2>
<pre><code>icmake option(s) [source [dest]] [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>Icmake</b>(1) is a generic tool for program maintenance which can be used as an alternative for, e.g., <b><a href="/docs/linux/man/1-make/">make</a></b>(1). It’s a generic tool in that <i>icmake</i>-scripts, written in a language closely resembling the <b>C</b> programming language, can perform tasks that are traditionally the domain of scripting languages.</p>
<p>This man-page consists of the following sections:</p>
<dl> 
<dt>o</dt> 
<dd><b>ICMAKE V. 13.00.00</b> covers the changes since <b>icmake</b> version 12.03.00;</dd> 
<dt>o</dt> 
<dd><b>OPTIONS</b> covers <b>icmake</b>’s options;</dd> 
<dt>o</dt> 
<dd><b>EXECUTING ICMAKE SCRIPTS</b> covers how to call <b>icmake</b> scripts;</dd> 
<dt>o</dt> 
<dd><b>ICM-DEP</b> describes the <i>icm-dep</i> support program;</dd> 
<dt>o</dt> 
<dd><b>ICM-MULTICOMP</b> describes the <i>icm-multicomp</i> support program;</dd> 
<dt>o</dt> 
<dd><b>ICM-SPCH</b> describes the <i>icm-spch</i> support program;</dd> 
<dt>o</dt> 
<dd><b>ICM-UN</b> describes the <i>icm-un</i> support program;</dd> 
<dt>o</dt> 
<dd><b>FILES</b> provides an overvieuw of the locations of <b>icmake</b> and its support programs (as used by the Debian Linux distribution);</dd> 
<dt>o</dt> 
<dd><b>EXAMPLES</b> contains references to locations containing some examples;</dd> 
<dt>o</dt> 
<dd><b>SEE ALSO</b> contains references to man-pages of <b>icmake</b> support programs and man-pages of programs related to <b>icmake</b>. In particular</dd>
</dl> <dl> 
<dt>o</dt> 
<dd><b>icmstart</b>(1), describes how to initialize a directory for (<b>C++</b> or <b>C</b>) program development;</dd> 
<dt>o</dt> 
<dd><b>icmbuild</b>(1), covers how to use <b>icmake</b> for the maintenance of such programs.</dd> 
<dt>o</dt> 
<dd><b>icmscript</b>(7) covers the syntax and facilities of <b>icmake</b>’s scripting language, allowing you to write your own <b>icmake</b> scripts.</dd>
</dl> 
<p><b>Icmake</b> allows programmers to use a scripting language (closely resembling the well-known <b>C</b>-programming language) to define the actions that are required for (complex) program maintenance. For this, <b>icmake</b> offers various special operators as well as a set of support functions that have shown their usefulness in program maintenance.</p>
<p><b>Icmake</b> should not be confused with an Integrated Development Environment (IDE). <b>Icmake</b> merely performs tasks for which scripts can be written, and a minimal set of pre-defined scripts (<b>icmstart</b> and <b>icmbuild</b>) that have proven their usefulness when developing and maintaining programs are included in <b>icmake’s</b> distribution.</p>
<p>When using <b>icmbuild</b>(1) for program maintenance the following <b>icmake</b> support programs are used:</p>
<dl> 
<dt>o</dt> 
<dd><i>icm-comp</i> byte-code compiling an <b>icmake</b> script;</dd> 
<dt>o</dt> 
<dd><i>icm-dep</i> handling class-dependencies;</dd> 
<dt>o</dt> 
<dd><i>icm-exec</i> executing a byte-code compiled <b>icmake</b> script;</dd> 
<dt>o</dt> 
<dd><i>icm-multicomp</i> (optionally) using multi-threaded source file compilation;</dd> 
<dt>o</dt> 
<dd><i>icm-pp</i> pre-processing an <b>icmake</b> script;</dd> 
<dt>o</dt> 
<dd><i>icm-spch</i> (optionally) constructing a project-wide Single Pre-Compiled Hbeader file (SPCH).  </dd>
</dl>
<p>In addition to the above programs the <b>icmake</b> project provides</p>
<dl> 
<dt>o</dt> 
<dd>the <b>icmodmap</b> program can be used when developing <i>C++</i> programs using modules (cf. the <b>icmodmap</b>(1) man-page);</dd> 
<dt>o</dt> 
<dd><i>icm-un</i> disassembling compiled <b>icmake</b> byte-code files (`<i>bim-files</i>’). <b>icm-un</b> is primarily used for illustration, education, and debugging and is called by <b>icmake</b> when specifying its option <i>--unassemble</i> or <i>-u</i> (see also section <b>ICMUN</b>).  </dd>
</dl>
<p>Some make-utilities by default recompile sources once header files are modified. When developing <b>C++</b> programs this is often not required, as adding new member functions to classes does not require the recompilatopm of all source files of those classes. Class dependencies are optionally inspected by <b>icmbuld</b>(1) (they are inspected when the <i>USE_ALL, SPCH</i>, and/or (now deprecated) <i>PRECOMP</i> <i>#define</i> directives in the <i>icmconf</i> file are activated (cf. the <b>icmconf</b>(7) man-page for details).</p> <h2>ICMAKE V. 13.00.00</h2>
<p>In <b>icmake</b> version 13.00.00 the following modifications were implemented w.r.t. its version 12.03.00:</p>
<dl> 
<dt>o</dt> 
<dd>option <i>--all</i> (<i>-a</i>) was added to the <b>icm-spch</b> program performing in sequence the actions of its <i>--list, --precompile,</i> and <i>--soft-link</i> options. Several existing options were altered. See the <b>ICM-SPH</b> section for details.</dd> 
<dt>o</dt> 
<dd>the (internal) headers inspected by <i>icmake --spch</i> (or <i>-S</i>) are not modified anymore.</dd> 
<dt>o</dt> 
<dd>to remove the (now obsoleted) <i>#ifndef SPCH_</i> specifications from files listed in existing <i>spch</i> files written by previous versions of <b>icm-spch</b> the program <i>noifndef.cc</i>, available in the <b>icmake</b> source distribution in its <i>support/</i> sub-directory can be used to remove existing <i>#ifnef SPCH_</i> sections from a project’s <i>.ih</i> files;</dd> 
<dt>o</dt> 
<dd><b>icmake</b> <i>--source</i> compiles the <b>icmake</b> script to a temporary <i>.bim</i> file;</dd> 
<dt>o</dt> 
<dd>the support program <i>icmun</i> was renamed to <b>icm-un</b> (called by <b>icmake</b> when specifying the <i>--unassemble</i> (<i>-u</i>) option, so in practice the name change is automatically handled).</dd> 
<dt>o</dt> 
<dd>The <b>icmconf</b>(7) script can use <i>-o</i> in its <i>#define SPCH</i> specification. All (space character delimited) words following <i>-o</i> are passed to <b>icm-spch</b> as separate `<i>-o word</i>’ options;</dd> 
<dt>o</dt> 
<dd>When developing <b>C++</b> programs the environment variable <i>ICMAKE_CXXFLAGS</i> is no longer used. Instead the environment variable <i>ICMAKE_CPPSTD</i> is used. Use this latter environment variable to define one point of maintenance specifying the version of the <b>C++</b> standard used when compiling sources;</dd> 
<dt>o</dt> 
<dd>When using Debian (or a comparable distributions) the script ’rebuild’ can be used to rebuild icmake’s binaries after installing ’libbobcat-dev’, resulting in a reduction of their sizes of about 40%.</dd> 
<dt>o</dt> 
<dd>The <b>icmake</b> program itself was redesigned.  </dd>
</dl> <h2>OPTIONS</h2>
<p>Where available, single letter options are listed between parentheses beyond their associated long-option variants. <b>Icmake</b> defines <i>action</i> options and <i>non-action</i> options. The first action option that is encountered is used.</p>
<p>When using <b>icmbuild</b>(1) for program maintenance <b>icmake</b> is called automatically, and the user doesn’t have to specify any <b>icmake</b> options.</p>
<dl> 
<dt>o</dt> 
<dd><b>--about</b> (<b>-a</b>) <br/> Ends <b>icmake</b> after showing some information about <b>icmake</b>;</dd> 
<dt>o</dt> 
<dd><b>--compile</b> (<b>-c</b>) <i>[options] source [bim-file]</i> <br/> The <b>icmake</b> script is first pre-processed (see option <i>--preprocess</i> below) whereafter the pre-processed file is compiled by <i>icm-comp</i> producing a <i>bim-file</i>. If the <i>bim-file</i> name is not specified then <i>source’s</i> base-name, receiving extension <i>.bim</i>, is used. <br/> If <i>source</i> is a previously pre-processed file then option <i>-P</i> can be specified to suppress its pre-processing. E.g., <pre>    icmake -c -P source dest.bim
       </pre> If the bim-file exists and is younger than <i>source</i> then <i>source</i> is not compiled;</dd> 
<dt>o</dt> 
<dd><b>--dependencies</b> (<b>-d</b>) <i>[options] action</i> <br/> The <b>icm-dep</b> program is called determining the dependencies among classes. All options and arguments following this option are forwarded to <b>icm-dep</b>. Refer to the <b>ICM-DEP</b> section of this man-page for information about <i>icm-dep</i>;</dd> 
<dt>o</dt> 
<dd><b>--execute</b> (<b>-e</b>) <i>[option] bim-file [arguments]</i> <br/> Executes the bim-file, Before specifying <i>bim-file</i> option <i>--no-version-check</i> (see below, or the equivalent short option <i>-n</i>) can be specified to allow mismatches between <b>icmake</b>’s main version and the <b>icmake</b> version that was used to compile the bim-file. <br/> Command-line arguments specified beyond <i>bim-file</i> are forwarded as arguments to the <i>bim-file’s main</i> function (cf. the <b>icmscript</b>(7) man-page for details about writing <b>icmake</b>-scripts);</dd> 
<dt>o</dt> 
<dd><b>--force</b> (<b>-f</b>) <i>[options] source [bim-file]</i> <br/> Acts like option <i>--compile</i>, but compilation is always performed, even if the bim-file is up-to-date;</dd> 
<dt>o</dt> 
<dd><b>--help</b> (<b>-h</b>) <br/> Ends <b>icmake</b> after providing usage info. Usage info is also provided when <b>icmake</b> is started without arguments;</dd> 
<dt>o</dt> 
<dd><b>--multicomp</b> (<b>-m</b>) <i>[options] jobs ’compiler-spec’</i> <br/> The optional <i>options</i> are the options passed to the <i>icm-multicomp</i> program (cf. section <b>ICM-MULTICOMP</b> below). <br/> See also the <b>icomonf</b>(7) man-page’s <i>#define MULTICOMP</i> directive: when specified threaded compilation is automatically used;</dd> 
<dt>o</dt> 
<dd><b>--no-process</b> (<b>-N</b>) <br/> Implies option <i>--verbose</i> (see below). This option is recognized by options <i>--dependencies, --execute, --source</i> and <i>-t</i> (either as two separate options or by `gluing’ both options together, like <i>-Ne</i>). When specified, the support program is not run, but the command(s) that would have been used are shown to the standard output;</dd> 
<dt>o</dt> 
<dd><b>--no-version-check</b> (<b>-n</b>) <br/> This option is available with the action options <i>--execute,</i> <i>--source, --unassemble</i>, and <i>-t</i>. When specified the main versions stored in the specified icm-bim file and <b>icmake</b> itself may differ. This option should normally not be required, but was primarily added for development purposes;</dd> 
<dt>o</dt> 
<dd><b>--preprocess</b> (<b>-p</b>) <i>[options] source [pim-file]</i> <br/> The file specified as first argument is pre-processed, producing a `<i>.pim</i>’ file. If a second filename argument is provided then that file becomes the <i>.pim</i> file. If not specified, then the first filename, using the extension <i>.pim</i>, is used. <br/> With this option pre-processor symbol-defining options can be used: symbols whose values can be used in <i>source</i>. E.g., when issuing the command <pre>    icmake -p -d one --define two source dest.pim
       </pre> <b>icmake</b> pre-processes <i>source</i>, defines the pre-processor symbols <i>one</i> and <i>two</i> (each having value 1), and produces the pim-file <i>dest.pim</i>. Note that instead of using long options <i>--define</i> short options <i>-d</i> can also be used;</dd> 
<dt>o</dt> 
<dd><b>--spch</b> (<b>-S</b>) <i>...</i> <br/> A SPCH is built. All options and arguments following <i>--spch</i> are forwarded to the <i>icm-spch</i> support program. (cf. section <b>ICM-SPCH</b> below). <br/> See also the <b>icomonf</b>(7) man-page’s <i>#define SPCH</i> directive: when specified a SPCH is automatically constructed;</dd> 
<dt>o</dt> 
<dd><b>--source</b> (<b>-s</b>) <i>[options] source [arguments]</i> <br/> <b>Icmake</b> uses <i>--compile</i> to compile the <b>icmake</b> source file specified as first argument (constructing a temporary bim-file) and then uses <i>--execute</i> to execute the bim-file, forwarding any subsequent <i>arguments</i> as arguments to the <i>bim-file’s main</i> function. <br/> Following the <i>--source</i> option options available for <b>icmake</b>’s <i>--compile</i> command can be specified. Following those options options of <b>icmake</b>’s <i>--execute</i> options can be specified. Those latter options must be preceded by <i>--execute</i> or <i>-e</i>. E.g., when issuing the command <pre>    icmake -s -d one -en source 
       </pre> then <b>icmake</b> first compiles <i>source</i> after defining the pre-processor symbol <i>one</i>, and then executes the bim-file, passing <i>--no-version-check</i> to <i>icm-exec</i> <br/> When merely compiling <b>icmake</b> source files (using <b>icmake</b> <i>-c</i>) the compiled file by default receives the extension <i>.bim</i>. But when using <b>icmake</b> <i>-s</i> temporary files are used which are removed after executing the constructed binary file. When compilation errors are encountered the name of the temporary file is reported. It consists of three parts: the directory receiving <b>icmake</b>’s temporary files; the filename of the <b>icmake</b> script which is passed to <b>icmake</b> <i>-s</i>; and a random 6-character extension. E.g., when calling <b>icmake</b> <i>-s script</i> error messages may refer to <i>/tmp/script.2JS49A</i>;</dd> 
<dt>o</dt> 
<dd><b>-t</b> <i>tmpspec</i> <i>[options] source [arguments]</i> <br/> This option is intended for <b>icmake</b>-scripts although it can also be used in a command-line <b>icmake</b> call. The <i>-t</i> option can be used in quite a few different ways which is covered in the next section (<b>EXECUTING ICMAKE SCRIPTS</b>).</dd> 
<dt>o</dt> 
<dd><b>--tmpdir</b>=<i>directory</i> (<b>-T</b>) <br/> By default temporary files are created in the <i>/tmp</i> sub-directory, or in the user’s home (<i>${HOME}</i>) directory if <i>/tmp/</i> cannot be used. To specify another directory to write temporary files in <b>icmake</b>’s option <i>--tmpdir</i> (or <i>-T</i>) can be specified, followed by the name of an (existing) directory to use for temporary files. <br/> E.g., when compiling an <b>icmake</b> file <i>main.im</i>, the output of <b>icmake</b>’s pre-processor is written to a temporary file which is removed after compilation. To write the temporary file to <i>~/.icmake</i> <b>icmake</b> can be called as <pre>    icmake -T ~/.icmake -c main.im
        </pre>  </dd> 
<dt>o</dt> 
<dd><b>--unassemble</b> (<b>-u</b>) <br/> The file specified as first argument is an <b>icmake</b> bim-file, which is unassembled (cf. section <b>ICM-UN</b> below for more information about unassembling <b>icmake</b> bim-files);</dd> 
<dt>o</dt> 
<dd><b>--verbose</b> (<b>-V</b>) <br/> <b>Icmake</b> child processes and their arguments are written to the standard output stream before they are called. This option may precede `action’ options (<i>-c, -d, -e, -s</i> and <i>-u</i>), either as two separate options or by `gluing’ both options together, like <i>-Ve</i>.</dd> 
<dt>o</dt> 
<dd><b>--version</b> (<b>-v</b>) <br/> Ends <b>icmake</b> after displaying its version.  </dd>
</dl> <h2>EXECUTING ICMAKE SCRIPTS</h2>
<p>The <i>-t</i> option is available primarily for being used in executable <b>icmake</b> scripts. The first line of executable <b>icmake</b> scripts consists of the following components:</p>
<dl> 
<dt>o</dt> 
<dd>a <i>shebang</i> (<i>#!</i>) specification followed by <b>icmake</b>’s location;</dd> 
<dt>o</dt> 
<dd>the <i>-t</i> option followed by its argument (see below);  </dd>
</dl>
<p>and optionally:</p>
<dl> 
<dt>o</dt> 
<dd>compilation and execution options (specified as described at the <i>--source</i> option);</dd> 
<dt>o</dt> 
<dd>a non-option component (e.g., <i>:</i>) which will be replaced by the location of the executable <b>icmake</b> script;</dd> 
<dt>o</dt> 
<dd>remaining components on the first line are forwarded as-is to the <b>icmake</b> script’s <i>main</i> function;  </dd>
</dl>
<p>E.g., the following simple <i>icm</i> executable script `<i>args</i>’ could be defined in <i>~/bin</i>:</p>
<pre>    #!/usr/bin/icmake -t. -d one : two --dir three
    void main(int argc, list argv)
    {
        #ifdef one
            printf &lt;&lt; &quot;one is defined\n&quot;;
        #endif
        printf &lt;&lt; argc &lt;&lt; &quot; arguments: &quot; &lt;&lt; argv &lt;&lt; ’\n’;
    }
        </pre><p>When it’s called as <i>~/bin/args four five</i> then the arguments <i>four</i> and <i>five</i> are added to the <i>two --dir three</i> arguments already specified by the script itself. Called this way the script outputs. Its 1st argument is the name of a temporary <i>.bim</i> file whose finale extension is different at each new call (see also this section’s final paragraph):</p><pre>    one is defined
    /tmp/args.F04dgh two --dir three four five
        </pre>

<p>The argument of the <i>-t</i> option is used to specify the location of the files used by <b>icmake</b>’s <i>-t</i> option (<i>/dir</i> can also be specified as multiple directories, like <i>/dir/sub1/sub2</i>):</p>
<dl> 
<dt>o</dt> 
<dd>if it’s a single dot (<i>-t.</i>) the compiled (temporary) bim-file is written in <b>icmake</b>’s directory used for temporary files (e.g., <i>/tmp</i> or <i>$HOME</i>);</dd> 
<dt>o</dt> 
<dd>if it’s <i>~/dir</i> or <i>/dir</i> then <b>icmake</b> writes temporary files in the specified directory, replacing <i>~</i> by the user’s <i>$HOME</i> directory;</dd> 
<dt>o</dt> 
<dd>if it’s <i>~/dir/name</i> or <i>/dir/name</i> then <i>[~]/dir/name</i> specifies the path of the compiled <i>.bim</i> file, writing all other temporary files in the same directory as the <i>.bim</i> file. The <i>.bim</i> file is kept after execution (allowing it to be executed repeatedly using ’<b>icmake</b> <i>-e</i>’). The <b>icmake</b>-script is not compiled if the <i>.bim</i> file is younger than the script.  </dd>
</dl>
<p>When executing <b>icmake</b> scripts (either by using executable <i>#/bin/icmake</i> scripts explicitly calling <b>icmake</b> <i>-t</i>) the preprocessed scripts and usually the compiled script are temporary files are used which are removed after executing the constructed binary file. When errors are encountered the name of the temporary file containing the errors is reported. Those temporary files consist of three parts: the directory receiving <b>icmake</b>’s temporary files; the filename of the <b>icmake</b> script which is passed to <b>icmake</b> <i>-s</i>; and a random 6-character extension. E.g., when executing a script like <i>showfiles</i> (using <i>#!/bin/icmake -t .</i>) and the script contains errors then the error messages may refer to <i>/tmp/showfiles.2JS47P</i>;)</p> <h2>ICM-DEP</h2>
<p><b>Icm-dep</b> is a support program called by <b>icmake</b> <i>--dependencies</i> (or its short alternative <i>-d</i>) to determine source- and precompiled-header file dependencies.</p>
<p>When using <b>icmbuild</b>(1) and an <i>icmconf</i> file contains the <i>#define</i> <i>SPCH</i> directive <b>icmake</b> <i>-d</i> is not used; instead, directories inspected when using a SPCH are automatically inspected (and updated when necessary) by <b>icmake</b> <i>-S</i>.</p>
<p><b>Icmake</b> <i>-d</i>’s synopsis is</p>
<pre>    icmake -d [options] argument</pre><p>Specifications following <i>-d</i> are forwared to <b>icm-dep</b>. The following options can be specified after <i>-d</i>:</p><dl> 
<dt>o</dt> 
<dd><b>--classes</b>=<i>filename</i> (<b>-c</b>) <br/> By default, <b>icm-dep</b> inspects dependencies of the directories mentioned in the file <i>CLASSES</i>. If the <b>icmconf</b>(7) file specifies <i>PARSER_DIR</i> and/or <i>SCANNER_DIR</i> then those directories are also considered. Use this option to specify the file containing the names of directories to be inspected by <b>icm-dep</b>.</dd> 
<dt>o</dt> 
<dd><b>--gch</b> <br/> If an <i>icmconf</i> file specifies the (deprecated) <i>#define PRECOMP</i> directive then <b>icmake</b> <i>-d</i> checks whether precompiled headers must be refreshed. If an <i>icmconf</i> file does not contain a <i>#define</i> <i>PRECOMP</i> diretive, but precompiled headers should nonetheless be inspected, then option <i>--gch</i> can be specified;</dd> 
<dt>o</dt> 
<dd><b>--help</b> (<b>-h</b>) <br/> A summary of <b>icm-dep</b>’s usage is written to the standard output and <b>icmake</b> terminates, returning 0 to the operating system;</dd> 
<dt>o</dt> 
<dd><b>--icmconf</b>=<i>filename</i> (<b>-i</b>) <br/> By default <b>icmake</b> <i>-d</i> inspects the content of <i>icmconf</i> files, This option is used if instead of <i>icmconf</i> another file should be inspected;</dd> 
<dt>o</dt> 
<dd><b>--mainih</b>=<i>mainheader</i> (<b>-m</b>) <br/> In the <i>icmconf</i> file the <i>#define IH</i> directive is used to specify the suffix of class header files that should be precompiled, assuming that their filenames are equal to the names of the directories which are listed in the <i>CLASSES</i> file. But <i>CLASSES</i> does not specify the name of the program’s top-level directory. This option is used to specify the name of the top-level header file to precompile. By default <i>main.ih</i> is used;</dd> 
<dt>o</dt> 
<dd><b>--no-gch</b> <br/> If an <i>icmconf</i> file contains a (deprecated) <i>#define PRECOMP</i> directive but <b>icmake</b> <i>-d</i> should not check whether precompiled headers must be refreshed then specify option <i>--no-gch</i>;</dd> 
<dt>o</dt> 
<dd><b>--no-use-all</b> <br/> If this option is specified then the <i>#define USE_ALL &quot;filename&quot;</i> directive in the <i>icmconf</i> file (cf. <b>icmconf</b>(7)) is ignored;</dd> 
<dt>o</dt> 
<dd><b>--use-all</b>=<i>filename</i> <br/> If this option is specified then all files in directories containing the file <i>filename</i> and source files in directories (recursively) depending on the files in those directories are recompiled;</dd> 
<dt>o</dt> 
<dd><b>--verbose</b> (<b>-V</b>) <br/> This option can be specified multiple times. The number of times it is specified determines the verbosity of <b>icmake</b> <i>-d</i>’s output. If not specified then <b>icmake</b> <i>-d</i> silently performs its duties. If specified once (which is the default specification), then <b>icmake</b> <i>-d</i> writes to the standard output the actions it performs; if specified twice it also reports non-default options and automatically included directories; if specified three times it also reports class dependencies; if specified more often it reports what files it encountered and what decision it would make when <i>go</i> would be specified;</dd> 
<dt>o</dt> 
<dd><b>--version</b> (<b>-v</b>) <br/> <b>Icmake</b> <i>-d</i> writes <b>icm-dep</b>’s version number to the standard output and terminates, returning 0 to the operating system.  </dd>
</dl>
<p>Following the non-terminating options argument <i>go</i> must be specified to allow <b>icmake</b> <i>-d</i> to perform its actions. Specifying another argument results in a `dry run’: it analyzes dependencies, but won’t remove or touch files.</p>
<p><b>Icmake</b> <i>-d</i> can be used for software projects which are developed as described in the C++ Annotations, section <i>Header file organization</i> in chapter <i>Classes</i>. For those projects classes are developed in their own directories, which are direct sub-directories of the project’s main program directory. Their class interfaces are provided in class-header files bearing the names of the class-directories, and all headers that are required by the class’s sources are declared in a separate <i>internal header</i> files, commonly having extensions <i>.ih</i>.</p> <h2>ICM-MULTICOMP</h2>
<p><b>Icmake</b> supports multi-threaded source-file compilation, often significantly reducing the compilation time of the source files of projects. When using <b>icmbuild</b>(1) multi-threaded compilation is automatically used when <i>icmconf</i> files contain the <i>#define MULTICOMP</i> directive (cf. <b>icmconf</b>(7)). It can also be called independently from <i>icmconf</i> using <b>icmake</b>’s <i>--multicomp</i> (or <i>-m</i>) option.</p>
<p><b>Icmake</b> <i>-m</i>’s synopsis is</p>
<pre>    icmake -m [options] arguments</pre>

<p><b>Icmake</b> <i>-m</i> accepts the following options:</p>
<dl> 
<dt>o</dt> 
<dd><b>--help</b> (<b>-h</b>) <br/> <b>Icmake</b> <i>-m</i> writes a summary of its usage to the standard output and terminates, returning 0 to the operating system;</dd> 
<dt>o</dt> 
<dd><b>--nr</b> (<b>-n</b>) <br/> When compiling source files and option <i>--nr</i> is specified then the thread number compiling a source file is written to the standard output stream.</dd> 
<dt>o</dt> 
<dd><b>--quiet</b> (<b>-q</b>) <br/> When this options is not specified then the path names of the compiled object and source files are written to the standard output stream. When it is specified once only the source files’ directories and filenames are written to the standard output stream, and when it is specified more than once no information about the compiled files is written to the standard output stream.</dd> 
<dt>o</dt> 
<dd><b>--threads</b>=<i>nThreads</i> (<b>-t</b>) <br/> By default the computer’s number of cores determines the number of threads being used when compiling the source files. A different number of threads can be requested using this option, e.g., <i>--threads 5</i>.</dd> 
<dt>o</dt> 
<dd><b>--version</b> (<b>-v</b>) <br/> <b>Icmake</b> <i>-m</i> reports its version number to the standard output and terminates, returning 0 to the operating system.  </dd>
</dl>
<p><b>Icmake</b> <i>-m</i> needs one command-line argument and an optional second argument:</p>
<dl> 
<dt>o</dt> 
<dd>the first argument is the name of the file specifying which files must be compiled. Use <b>icmbuild</b>(1) to write this file. It can also be constructed otherwise: <br/> The specified file must contain groups of file specifications where each group starts with a line like <i>: support tmp/o 5</i> where the 2nd element (here: <i>support</i>) specifies the (sub-)directory of the source files (use <i>.</i> to refer to the project’s top-level directory); the 3rd element (here: <i>tmp/o</i>) specifies the destination directory of the compiled files (which is created if not existing); and the 4th element (here: <i>t</i>) specifies the prefix to add in front of the compiled object files. <br/> Following this line the remaining lines of a group specify the names of the source files (located in specified (sub-)directory) to compile. <br/> Once the compilation ends (either because all files were successfully ccompiled, or because a compilation failed) the specification file is removed;</dd> 
<dt>o</dt> 
<dd>the second argument is optional. By default the following specification is used (all on one line) <pre>    g++ -c -o $2 ${ICMAKE_CPPSTD} --Wall -Werror $1
       </pre> Here <i>$1</i> is replaced by the location of the source file to compile and <i>$2</i> is replaced by the location of the compiled object file. If the environment variable <i>ICMAKE_CPPSTD</i> is defined (specifying the <b>C++</b> standard to use, e.g., <i>ICMAKE_CPPSTD=--std=c++26</i>) then its value replaces <i>${ICMAKE_CPPSTD}</i> in the specification. <br/> If the default compiler specification cannot be used the command to compile source files can be provided as <b>icmake</b> <i>-m</i>’s second command-line argument, which should be quoted, like <pre>    ’g++ -c -o $2 ’${ICMAKE_CPPSTD}’ --Wall -Werror $1’
       </pre> or the second command-line argument can be <i>f:file</i>, where <i>file</i> is the name of a file whose first line contains the specification of the command compiling source files (which must specify <i>$1</i> and <i>$2</i> and optionally <i>$ICMAKE_CPPSTD</i>). <br/> The <i>PATH</i> environment variable is used to locate the compiler; the compiler’s absolute path can also be specified.  </dd>
</dl> <h2>ICM-SPCH</h2>
<p>Single Pre-Compiled Headers (SPCH) are available using <b>icmake</b> <i>--spch</i> (or <i>-S</i>).</p>
<p><b>Icmake</b> <i>-S</i>’s synopsis is</p>
<pre>    icmake -S [options] arguments</pre>

<p><b>Icmake</b> <i>-S</i> accepts the following options:</p>
<dl> 
<dt>o</dt> 
<dd><b>--all</b>=<i>file</i> (<b>-a</b>) <br/> Call in sequence <b>icm</b> <i>-S</i>’s options <i>--list, --precompile</i>, and <i>--soft-links</i> (see below), where <i>file</i> is written by option <i>--list</i> and used as option argument for <i>--precompile</i> and <i>--soft-links</i>. <b>Icmake</b> <i>-S --all file</i> may optionally be followed by one or two arguments. When provided the first argument defines the location of the SPCH file; the second argument defines the (file containing the) compiler command used to construct the SPCH. See option <i>--precompile</i> (below) for details.</dd> 
<dt>o</dt> 
<dd><b>--classes</b>=<i>filename</i> (<b>-c</b>) <br/> The file <i>filename</i> is the name of a file containing a list of directories inspected by the <i>--list</i> option (by default CLASSES). The project’s top directory is automatically inspected unless the option <i>--no-topdir</i> is specified;</dd> 
<dt>o</dt> 
<dd><b>--help</b> (<b>-h</b>) <br/> <b>Icmake</b> <i>-S</i> writes a summary of its usage to the standard output and terminates, returning 0 to the operating system;</dd> 
<dt>o</dt> 
<dd><b>--internal</b>=<i>.ext</i> (<b>-i</b>) <br/> <i>.ext</i> is the extension used for the internal headers (including the dot). By default <i>.ih</i> is used;</dd> 
<dt>o</dt> 
<dd><b>--list</b> (<b>-l</b>) <br/> Ignored when option <i>--all</i> is specified. <br/> Write the names of the files to process when constructing an SPCH to the file specified as <b>icmake</b> <i>-S</i>’s first command line argument. The specified filename may not have an extension or directory specifications (e.g., <i>spch</i>);</dd> 
<dt>o</dt> 
<dd><b>--no-topdir</b> (<b>-n</b>) <br/> Ignore the internal header found in the project’s top directory. This option is used when, e.g., merely constructing a library instead of a program;</dd> 
<dt>o</dt> 
<dd><b>--option</b>=<i>opt</i> (<b>-o</b>) <br/> extra option added to the compiler’s options when <i>--precompile</i> is requested. The <i>opt</i> option is inserted before the compiler’s option specification <i>-x</i> (see the next option <i>--precompile</i>). Multiple <i>--option</i> options can be specified.</dd> 
<dt>o</dt> 
<dd><b>--precompile</b>=<i>file</i> (<b>-p</b>) <br/> Precompile <i>file</i> (the name of the file specified at the option <i>--list</i>) to the SPCH file specified as <b>icmake</b> <i>-S</i>’s first command-line argument. If that argument ends in <i>/</i> then the SPCH <i>’argument’file.gch</i> is written. <br/> By default the SPCH is constructed using the following command (all on one line): <pre>g++ -c -o $2 ${ICMAKE_CPPSTD} -Wall -Werror -O2 -x c++-header $1
       </pre> Here, $1 is replaced by ’file’, and $2 is replaced by the name of the SPCH, while <i>$ICMAKE_CPPSTD</i> refers to the value of the <i>ICMAKE_CPPSTD</i> environment variable (specifying the <b>C++</b> standard to use, e.g., ICMAKE_CPPSTD=--std=c++26). <br/> Alternatively, the command constructing the SPCH can be provided as second command-line argument, which should be quoted. E.g., (on one line): <pre>’g++ -c -o $2 ’${ICMAKE_CPPSTD}’ -Wall -Werror -O2 
                                            -x c++-header $1’
       </pre> or the second command-line argument can be <i>f:file</i>, where <i>file</i> is the name of a file whose first line specifies the command constructing the SPCH (which must specify <i>$1</i> and <i>$2</i> and optionally <i>$ICMAKE_CPPSTD</i>). <br/> The <i>PATH</i> environment variable is used to locate the compiler; the compiler’s absolute path can also be used.</dd> 
<dt>o</dt> 
<dd><b>--quiet</b> (<b>-q</b>) <br/> By default the (<i>g++</i>) command constructing the single precompiled header file is echoed to the standard output stream. Specify this option to suppress writing the command to the standard output stream.</dd> 
<dt>o</dt> 
<dd><b>--soft-links</b>=<i>file</i> (<b>-s</b>) <br/> Ignored when option <i>--all</i> is specified. <br/> This option uses the same arguments as used with the <i>--precompile</i> option. This option creates <i>.gch</i> soft-links from the header files listed in <i>file</i> to the generated SPCH-file;</dd> 
<dt>o</dt> 
<dd><b>--unused</b>=<i>regex</i> (<b>-u</b>) <br/> In practice this option is probably not required, but files matching (POSIX extended) <i>regex</i> are not inspected by <b>icmake</b> <i>-S</i>. When used specifications like <i>(...)|(...)</i> can be used to specify multiple regexes. Alternatively <i>f:file</i> can be used as option argument to specify a file whose non-empty lines contain regexes;</dd> 
<dt>o</dt> 
<dd><b>--version</b> (<b>-v</b>) <br/> <b>Icmake</b> <i>-S</i> writes its version number to the standard output and terminates, returning 0 to the operating system;</dd> 
<dt>o</dt> 
<dd><b>--warn</b> (<b>-w</b>) <br/> interactively warn when existing header files are about to be modified, accepting or refusing the modifications. Once refused <b>icm-spch</b> ends.  </dd>
</dl>
<p><b>Icmake</b> <i>-S</i> needs one, and optionally two arguments, which were described at the <i>--list, --precompile</i>, and <i>soft-links</i> option descriptions.</p>
<p>Pre-compiled headers have been available for quite some time, and usually result in a significant reduction of the compilation time. Using single precompiled headers results in a large reduction of required disk-space compared to using precompiled headers for separate directories.</p>
<p>When using SPCHs almost identical precompiled headers for separate directories are avoided: only one precompiled header is constructed which is then used by all components of a project. As identical sections are avoided the sizes (and construction times) of SPCHs are much smaller, usually requiring only 5 to 10 % of the space (and construction time) ccompared to using separately constructed pre-compiled headers.</p>
<p>SPCHs can easily be used in combination with <b>icmbuild</b>(1). Often a specification in a project’s <i>icmconf</i> file like <i>#define SPCH &quot;&quot;</i> is all it takes (cf. <b>icmconf</b>(7)).</p> <h2>ICM-UN</h2>
<p>The support program <b>icm-un</b> is called by <b>icmake</b> <i>-u</i>, expecting one argument, a bim-file. It disassembles the binary file an shows the assembler instructions and the structure of the bim-file.</p>
<p>As an illustration, assume the following script is compiled by <i>icmake -c demo.im</i>):</p>
<pre>    void main()
    {
        printf &lt;&lt; &quot;hello world\n&quot;;
    }
        </pre><p>the resulting <i>demo.bim</i> file is disasembled by <b>icmake</b> <i>-u demo.bim</i> writing the following to the standard output fle:</p><pre>    icm-un by Frank B. Brokken (f.b.brokken@rug.nl)
    icm-un V12.04.00
    Copyright (c) GPL 1992-2024. NO WARRANTY.
    
    Binary file statistics:
        strings      at offset  0x0025
        variables    at offset  0x0033
        filename     at offset  0x0033
        code         at offset  0x0014
        first opcode at offset  0x0021
    
    String constants dump:
        [0025 (0000)] &quot;&quot;
        [0026 (0001)] &quot;hello world.&quot;
    
    Disassembled code:
        [0014] 06 01 00   push string &quot;hello world.&quot;
        [0017] 05 01 00   push int 0001
        [001a] 1b 1d      callrss 1d (printf)
        [001c] 1c 02      add sp, 02
        [001e] 04         push int 0
        [001f] 24         pop reg
        [0020] 23         ret
        [0021] 21 14 00   call [0014]
        [0024] 1d         exit
</pre>

<p>Offsets are shown using the hexadecimal number system and are absolute byte offsets in the bim-file. The string constants dump also shows, between parentheses, the offsets of the individual strings relative to the beginning of the strings section. The output also shows the opcodes of the instructions of the compiled <i>.im</i> source files. If opcodes use arguments then these argument values are shown following their opcodes. Each opcode line ends by showing the opcode’s mnemonic plus (if applicable) the nature of its argument.</p> <h2>FILES</h2>
<p>The mentioned paths are the ones that are used in the source distribution and are used by the Debian Linux distribution. However, they are sugestive only and may have been configured differently:</p>
<p>Binary programs:</p>
<dl> 
<dt>o</dt> 
<dd><b>/usr/bin/icmake</b>: the main <b>icmake</b> program;</dd> 
<dt>o</dt> 
<dd><b>/usr/bin/icmbuild</b>: the wrapper program around the <i>icmbuild</i> script handling standard program maintenance;</dd> 
<dt>o</dt> 
<dd><b>/usr/bin/icmodmap</b>: the module mapper which initializes the maintenance of <b>C++</b> programs using modules;</dd> 
<dt>o</dt> 
<dd><b>/usr/bin/icmstart</b>: an <b>icmake</b>-script that is can be used to create the startup-files of new projects;  </dd>
</dl>
<p>Support programs:</p>
<dl> 
<dt>o</dt> 
<dd><b>/usr/libexec/icmake/icm-comp</b>: the compiler called by <b>icmake</b>;</dd> 
<dt>o</dt> 
<dd><b>/usr/libexec/icmake/icm-dep</b>: the support program handling class-dependencies;</dd> 
<dt>o</dt> 
<dd><b>/usr/libexec/icmake/icm-exec</b>: the byte-code interpreter;</dd> 
<dt>o</dt> 
<dd><b>/usr/libexec/icmake/icm-multicomp</b>: the multi-thread source file compiler;</dd> 
<dt>o</dt> 
<dd><b>/usr/libexec/icmake/icm-pp</b>: the preprocessor called by <b>icmake</b>;</dd> 
<dt>o</dt> 
<dd><b>/usr/libexec/icmake/icm-spch</b>: the program preparing SPCHs;</dd> 
<dt>o</dt> 
<dd><b>/usr/libexec/icmake/icm-un</b>: the <b>icmake</b> unassembler.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The distribution (usually in <i>/usr/share/doc/icmake</i>) contains a directory <i>examples</i> containing additional examples of <b>icmake</b> script. The <i>icmstart</i> script is an <b>icmake</b> script as is <i>/usr/libexec/icmake/icmbuild</i>, which is called by the <i>/usr/bin/icmbuild</i> program. See also the <b>EXAMPLE</b> section in the <b>icmscript</b>(7) man-page.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b>icmbuild</b>(1), <b>icmconf</b>(7), <b>icmodmap</b>(1), <b>icmscript</b>(7), <b>icmstart</b>(1), <b>icmstart.rc</b>(7), <b><a href="/docs/linux/man/1-make/">make</a></b>(1)</p> <h2>BUGS</h2>
<p>None reported.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
