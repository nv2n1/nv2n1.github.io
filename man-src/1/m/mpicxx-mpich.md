---
title: "mpicxx.mpich(1)"
name: "mpicxx-mpich"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpicxx-mpich/"
description: "mpicxx – Compiles and links MPI programs written in C++"
---

<p>mpicxx – Compiles and links MPI programs written in C++</p> <h2>DESCRIPTION</h2>
<p>This command can be used to compile and link MPI programs written in C++. It provides the options and any special libraries that are needed to compile and link MPI programs.</p>
<p>It is important to use this command, particularly when linking programs, as it provides the necessary libraries.</p>
 <h2>COMMAND LINE ARGUMENTS</h2>
<dl> 
<dt><b>-show</b></dt> 
<dd>- Show the commands that would be used without running them</dd> 
<dt><b>-help</b></dt> 
<dd>- Give short help</dd> 
<dt><b>-cxx=name</b></dt> 
<dd>- Use compiler <i>name</i> instead of the default choice. Use this only if the compiler is compatible with the MPICH library (see below)</dd> 
<dt><b>-config=name</b></dt> 
<dd>- Load a configuration file for a particular compiler. This allows a single <i>mpicxx</i> command to be used with multiple compilers.</dd> 
<dt><b>-compile_info</b></dt> 
<dd>- Show the steps for compiling a program. This option can be used to see what options and include paths are used by mpicxx.</dd> 
<dt><b>-link_info</b></dt> 
<dd>- Show the steps for linking a program. This option can be used to see what options and libraries are used by mpicxx.</dd> 
<dt><b>-profile=name</b></dt> 
<dd>- Use the MPI profiling given by name. See below for details</dd> 
<dt><b>-echo</b></dt> 
<dd>- Show exactly what this program is doing. This option should normally not be used.</dd> 
<dt><b>-static</b></dt> 
<dd>- mpi - Use a statically compile MPI library, but shared libraries for all of the other dependencies.</dd> 
<dt><b>-mpi</b></dt> 
<dd>- abi - Compile and link using the standard MPI ABI.</dd> 
<dt><b>others</b></dt> 
<dd>- are passed to the compiler or linker. For example, <i>-c</i> causes files to be compiled, <i>-g</i> selects compilation with debugging on most systems, and <i>-o name</i> causes linking with the output executable given the name <i>name</i> .   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The environment variables <i>MPICH_CXX</i> may be used to select different C++ compiler and linker. Note that since MPICH is built with a particular C and Fortran compiler, changing the compilers used can cause problems. Use this only if you could intermix code compiled with the different compilers.</p>
<p>The environment variable <i>MPICC_PROFILE</i> specifies a profile library and has the same effect as if <i>-profile=$MPICC_PROFILE</i> were used as an argument to <i>mpicc</i> . See the discussion of <i>-profile</i> below for more details.</p>
 <h2>COMPATIBLE COMPILERS</h2>
<p>The MPI library may be used with any compiler that uses the same lengths for basic data objects (such as <i>long double</i> ) and that uses compatible run-time libraries. On many systems, the various compilers are compatible and may be used interchangeably. There are exceptions; if you use the <i>MPICH_CXX</i> environment variable or the <i>-cxx=name</i> command-line argument to override the choice of compiler and encounter problems, try reconfiguring MPICH with the new compiler, and installing MPICH in a separate location. See the installation manual for more details.</p>
 <h2>EXAMPLES</h2>
<p>To compile a single file <i>foo.c</i> , use</p>
<pre>mpicxx -c foo.cxx</pre>

<p>To link the output and make an executable, use</p>
<pre>mpicxx -o foo foo.o</pre>
<p>Combining compilation and linking in a single command</p>
<pre>mpicxx -o foo foo.cxx</pre>
<p>is a convenient way to build simple programs.</p>
 <h2>SELECTING A PROFILING LIBRARY</h2>
<p>The <i>-profile=name</i> argument allows you to specify an MPI profiling library to be used. <i>name</i> can have two forms:</p>
<p>A library in the same directory as the MPI library <br/> The name of a profile configuration file</p>
<p>If <i>name</i> is a library, then this library is included before the MPI library. This allows the simple use of libraries that make use of the MPI profiling interface and that are installed in the same directory as the MPI library.</p>
<p>If <i>name.conf</i> is the name of a file in the sysconfdir directory, then this is read and may define the following variables:</p>
<dl> 
<dt><b>PROFILE_PRELIB</b></dt> 
<dd>- Libraries (and paths) to include before the MPI library</dd> 
<dt><b>PROFILE_POSTLIB</b></dt> 
<dd>- Libraries to include after the MPI library</dd> 
<dt><b>PROFILE_INCPATHS</b></dt> 
<dd>- C preprocessor arguments for any include files For example, to add <i>/usr/local/myprof/include</i> to the include path and the library <i>libmyprof.a</i> in <i>/usr/local/myprof/lib</i> to the link step, you could create the file <i>myprof.conf</i> with the lines  <pre>PROFILE_PRELIB=&quot;-L/usr/local/myprof/lib -lmyprof&quot;
PROFILE_INCPATHS=&quot;-I/usr/local/myprof/include&quot;</pre> <p>and place it in the sysconfdir directory (this directory is set at configure time when MPICH is built). Then using the command-line argument <i>-profile=myprof</i> will cause these definitions to be added to the relevant compile commands.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>mpicc, mpifort, mpiexec</p>
