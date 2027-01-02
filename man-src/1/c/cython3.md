---
title: "cython3(1)"
name: "cython3"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cython3/"
description: "cython – compile Cython code (.pyx) into C to build a Python extension"
---

<p>cython – compile Cython code (.pyx) into C to build a Python extension</p> <h2>DESCRIPTION</h2>
<p>usage: cython [-h] [-V] [-l] [-I INCLUDE_PATH] [-o OUTPUT_FILE] [-t] [-f] [-v]</p>
<dl> 
 
<dd>[-p] [--cleanup GENERATE_CLEANUP_CODE] [--cache] [-w WORKING_PATH] [--gdb] [--gdb-outdir GDB_OUTDIR] [-D] [-a] [--annotate-fullc] [--annotate-coverage ANNOTATE_COVERAGE_XML] [--line-directives] [-+] [--embed] [-2] [-3] [--3str] [--lenient] [--capi-reexport-cincludes] [--fast-fail] [-Werror] [-Wextra] [-X NAME=VALUE,...] [-E NAME=VALUE,...] [--module-name MODULE_NAME] [-M] [--generate-shared SHARED_C_FILE_PATH] [--shared SHARED_UTILITY_QUALIFIED_NAME] [sources ...]</dd>
</dl>
<p>Cython (https://cython.org/) is a compiler for code written in the Cython language. Cython is based on Pyrex by Greg Ewing.</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>sources</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number of cython compiler</dd> 
<dt><b>-l</b>, <b>--create-listing</b></dt> 
<dd>Write error messages to a listing file</dd> 
<dt><b>-I</b>, <b>--include-dir</b> INCLUDE_PATH</dt> 
<dd>Search for include files in named directory (multiple include directories are allowed).</dd> 
<dt><b>-o</b>, <b>--output-file</b> OUTPUT_FILE</dt> 
<dd>Specify name of generated C file</dd> 
<dt><b>-t</b>, <b>--timestamps</b></dt> 
<dd>Only compile newer source files</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Compile all source files (overrides implied <b>-t</b>)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose, print file names on multiple compilation</dd> 
<dt><b>-p</b>, <b>--embed-positions</b></dt> 
<dd>If specified, the positions in Cython files of each function definition is embedded in its docstring.</dd> 
<dt><b>--cleanup</b> GENERATE_CLEANUP_CODE</dt> 
<dd>Release interned objects on python exit, for memory debugging. Level indicates aggressiveness, default 0 releases nothing.</dd> 
<dt><b>--cache</b></dt> 
<dd>Enables Cython compilation cache.</dd> 
<dt><b>-w</b>, <b>--working</b> WORKING_PATH</dt> 
<dd>Sets the working directory for Cython (the directory modules are searched from)</dd> 
<dt><b>--gdb</b></dt> 
<dd>Output debug information for cygdb</dd> 
<dt><b>--gdb-outdir</b> GDB_OUTDIR</dt> 
<dd>Specify gdb debug information output directory. Implies <b>--gdb</b>.</dd> 
<dt><b>-D</b>, <b>--no-docstrings</b></dt> 
<dd>Strip docstrings from the compiled module.</dd> 
<dt><b>-a</b>, <b>--annotate</b></dt> 
<dd>Produce a colorized HTML version of the source.</dd> 
<dt><b>--annotate-fullc</b></dt> 
<dd>Produce a colorized HTML version of the source which includes entire generated C/C++-code.</dd> 
<dt><b>--annotate-coverage</b> ANNOTATE_COVERAGE_XML</dt> 
<dd>Annotate and include coverage information from cov.xml.</dd> 
<dt><b>--line-directives</b></dt> 
<dd>Produce #line directives pointing to the .pyx source</dd> 
<dt>-+, <b>--cplus</b></dt> 
<dd>Output a C++ rather than C file.</dd> 
<dt><b>--embed</b></dt> 
<dd>Generate a main() function that embeds the Python interpreter. Pass <b>--embed=</b>&lt;method_name&gt; for a name other than main().</dd> 
<dt><b>-2</b></dt> 
<dd>Compile based on Python-2 syntax and code semantics.</dd> 
<dt><b>-3</b></dt> 
<dd>Compile based on Python-3 syntax and code semantics.</dd> 
<dt><b>--3str</b></dt> 
<dd>Compile based on Python-3 syntax and code semantics (same as <b>-3</b> since Cython 3.1).</dd> 
<dt><b>--lenient</b></dt> 
<dd>Change some compile time errors to runtime errors to improve Python compatibility</dd> 
<dt><b>--capi-reexport-cincludes</b></dt> 
<dd>Add cincluded headers to any auto-generated header files.</dd> 
<dt><b>--fast-fail</b></dt> 
<dd>Abort the compilation on the first error</dd> 
<dt><b>-Werror</b>, <b>--warning-errors</b></dt> 
<dd>Make all warnings into errors</dd> 
<dt><b>-Wextra</b>, <b>--warning-extra</b></dt> 
<dd>Enable extra warnings</dd> 
<dt><b>-X</b>, <b>--directive</b> NAME=VALUE,...</dt> 
<dd>Overrides a compiler directive</dd> 
<dt><b>-E</b>, <b>--compile-time-env</b> NAME=VALUE,...</dt> 
<dd>Provides compile time env like DEF would do.</dd> 
<dt><b>--module-name</b> MODULE_NAME</dt> 
<dd>Fully qualified module name. If not given, is deduced from the import path if source file is in a package, or equals the filename otherwise.</dd> 
<dt><b>-M</b>, <b>--depfile</b></dt> 
<dd>produce depfiles for the sources</dd> 
<dt><b>--generate-shared</b> SHARED_C_FILE_PATH</dt> 
<dd>Generates shared module with specified name.</dd> 
<dt><b>--shared</b> SHARED_UTILITY_QUALIFIED_NAME</dt> 
<dd>Imports utility code from shared module specified by fully qualified module name.</dd>
</dl> <h3>Environment variables:</h3>
<dl> 
 
<dd>CYTHON_CACHE_DIR: the base directory containing Cython's caches.</dd>
</dl>
