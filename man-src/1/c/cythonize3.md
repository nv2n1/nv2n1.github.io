---
title: "cythonize3(1)"
name: "cythonize3"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cythonize3/"
description: "cythonize – compile Cython code (.pyx) into C to build a Python extension"
---

<p>cythonize – compile Cython code (.pyx) into C to build a Python extension</p> <h2>DESCRIPTION</h2>
<p>usage: cythonize [-h] [-X NAME=VALUE,...] [-E NAME=VALUE,...] [-s NAME=VALUE]</p>
<dl> 
 
<dd>[-2] [-3] [--3str] [-+] [-a] [--annotate-fullc] [-x PATTERN] [-b] [-i] [--timeit CODESTRING] [--setup CODESTRING] [-j N] [-f] [-q] [--lenient] [-k] [--no-docstrings] [-M] [sources ...]</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
 
<dd>sources</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-X</b>, <b>--directive</b> NAME=VALUE,...</dt> 
<dd>set a compiler directive</dd> 
<dt><b>-E</b>, <b>--compile-time-env</b> NAME=VALUE,...</dt> 
<dd>set a compile time environment variable</dd> 
<dt><b>-s</b>, <b>--option</b> NAME=VALUE</dt> 
<dd>set a cythonize option</dd> 
<dt><b>-2</b></dt> 
<dd>use Python 2 syntax mode by default</dd> 
<dt><b>-3</b></dt> 
<dd>use Python 3 syntax mode by default</dd> 
<dt><b>--3str</b></dt> 
<dd>use Python 3 syntax mode by default (deprecated alias for <b>-3</b>)</dd> 
<dt>-+, <b>--cplus</b></dt> 
<dd>Compile as C++ rather than C</dd> 
<dt><b>-a</b>, <b>--annotate</b></dt> 
<dd>Produce a colorized HTML version of the source.</dd> 
<dt><b>--annotate-fullc</b></dt> 
<dd>Produce a colorized HTML version of the source which includes entire generated C/C++-code.</dd> 
<dt><b>-x</b>, <b>--exclude</b> PATTERN</dt> 
<dd>exclude certain file patterns from the compilation</dd> 
<dt><b>-b</b>, <b>--build</b></dt> 
<dd>build extension modules using distutils/setuptools</dd> 
<dt><b>-i</b>, <b>--inplace</b></dt> 
<dd>build extension modules in place using distutils/setuptools (implies <b>-b</b>)</dd> 
<dt><b>--timeit</b> CODESTRING</dt> 
<dd>build in place, then compile+run CODESTRING as benchmark in first module's namespace (implies <b>-i</b>)</dd> 
<dt><b>--setup</b> CODESTRING</dt> 
<dd>use CODESTRING as pre-benchmark setup code for <b>--bench</b></dd> 
<dt><b>-j</b>, <b>--parallel</b> N</dt> 
<dd>run builds in N parallel jobs (default: 12)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force recompilation</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>be less verbose during compilation</dd> 
<dt><b>--lenient</b></dt> 
<dd>increase Python compatibility by ignoring some compile time errors</dd> 
<dt><b>-k</b>, <b>--keep-going</b></dt> 
<dd>compile as much as possible, ignore compilation failures</dd> 
<dt><b>--no-docstrings</b></dt> 
<dd>strip docstrings</dd> 
<dt><b>-M</b>, <b>--depfile</b></dt> 
<dd>produce depfiles for the sources</dd>
</dl> <h3>Environment variables:</h3>
<dl> 
 
<dd>CYTHON_FORCE_REGEN: if set to 1, forces cythonize to regenerate the output files regardless</dd> 
 
<dd>of modification times and changes.</dd> 
 
<dd>CYTHON_CACHE_DIR: the base directory containing Cython's caches. Environment variables accepted by setuptools are supported to configure the C compiler and build: https://setuptools.pypa.io/en/latest/userguide/ext_modules.html#compiler-and-linker-options</dd>
</dl>
