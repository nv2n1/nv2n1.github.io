---

title: "mkoctfile(1)"
name: "mkoctfile"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkoctfile/"
description: "mkoctfile – Compile dynamic-load modules for GNU Octave"
---

<p>mkoctfile – Compile dynamic-load modules for GNU Octave</p> <h2>SYNOPSIS</h2>
<pre><code>mkoctfile [option]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>mkoctfile</b> is used to compile C, C++, or Fortran source code in to a dynamically loadable <b>.oct</b> file for</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message.</dd> 
<dt><b>-I<i>dir</i></b></dt> 
<dd>Add include directory <i>dir</i> to compile command.</dd> 
<dt><b>-idirafter <i>dir</i></b></dt> 
<dd>Add include directory to second include search path for compilation after '<b>-I</b>'.</dd> 
<dt><b>-D<i>def</i></b></dt> 
<dd>Add definition <i>def</i> to compile command.</dd> 
<dt><b>-l<i>lib</i></b></dt> 
<dd>Add library <i>lib</i> to link command.</dd> 
<dt><b>-L<i>dir</i></b></dt> 
<dd>Add library directory <i>dir</i> to link command.</dd> 
<dt><b>-M,<b> --depend</b></b></dt> 
<dd>Generate dependency files (<b>.d</b>) for C and C++ source files.</dd> 
<dt><b>-pthread</b></dt> 
<dd>Add <b>-pthread</b> to link command.</dd> 
<dt><b>-R<i>dir</i></b></dt> 
<dd>Pass <b>-R</b><i>dir</i> to link command.</dd> 
<dt><b>-Wl,<i>option</i></b></dt> 
<dd>Pass option to the linker such as <b>-Wl,-rpath=...</b></dd> 
<dt><b>-W...</b></dt> 
<dd>Pass flags to the compiler such as <b>-Wa,</b><i>option</i>.</dd> 
<dt><b>-c,<b> --compile</b></b></dt> 
<dd>Compile, but do not link.</dd> 
<dt><b>-o <i>file</i>,<b> --output </b><i>file</i><b></b></b></dt> 
<dd>Output filename. Default extension is &quot;<b>.oct</b>&quot; (or &quot;<b>.mex</b>&quot; if <b>--mex</b> is specified) unless linking a stand-alone executable.</dd> 
<dt><b>-g</b></dt> 
<dd>Enable debugging option for all compilers.</dd> 
<dt><b>-p <i>VAR</i>,<b> --print </b><i>VAR</i><b></b></b></dt> 
<dd>Print configuration variable <i>VAR</i>. There are three categories of variables:</dd>
<dd>Octave configuration variables that users may override with environment variables. These are used in commands that <b>mkoctfile</b> executes.  </dd></dl> <pre>    ALL_CFLAGS                  INCLUDEDIR
    ALL_CXXFLAGS                LAPACK_LIBS
    ALL_FFLAGS                  LDFLAGS
    ALL_LDFLAGS                 LD_STATIC_FLAG
    BLAS_LIBS                   LFLAGS
    CC                          LIBDIR
    CFLAGS                      LIBOCTAVE
    CPICFLAG                    LIBOCTINTERP
    CPPFLAGS                    OCTAVE_LINK_OPTS
    CXX                         OCTINCLUDEDIR
    CXXFLAGS                    OCTAVE_LIBS
    CXXLD                       OCTAVE_LINK_DEPS
    CXXPICFLAG                  OCTLIBDIR
    DL_LDFLAGS                  OCT_LINK_DEPS
    F77                         OCT_LINK_OPTS
    F77_INTEGER8_FLAG           RDYNAMIC_FLAG
    FFLAGS                      SPECIAL_MATH_LIB
    FPICFLAG                    XTRA_CFLAGS
    INCFLAGS                    XTRA_CXXFLAGS
</pre> <dl> 
 
<dd>Octave configuration variables as above, but currently unused by <b>mkoctfile</b>.  </dd>
</dl> <pre>    AR
    DEPEND_EXTRA_SED_PATTERN
    DEPEND_FLAGS
    FFTW3F_LDFLAGS
    FFTW3F_LIBS
    FFTW3_LDFLAGS
    FFTW3_LIBS
    FFTW_LIBS
    FLIBS
    LIBS
    RANLIB
    READLINE_LIBS
</pre> <dl> 
 
<dd>Octave configuration variables that are provided for informational purposes only. Except for <i>OCTAVE_HOME</i> and <i>OCTAVE_EXEC_HOME</i>, users may not override these variables.</dd> 
 
<dd>If <i>OCTAVE_HOME</i> or <i>OCTAVE_EXEC_HOME</i> are set in the environment, then other variables are adjusted accordingly with <i>OCTAVE_HOME</i> or <i>OCTAVE_EXEC_HOME</i> substituted for the original value of the directory specified by the --<i>prefix</i> or --<i>exec-prefix</i> options that were used when Octave was configured.  </dd>
</dl> <pre>    API_VERSION                 LOCALARCHLIBDIR
    ARCHLIBDIR                  LOCALFCNFILEDIR
    BINDIR                      LOCALOCTFILEDIR
    CANONICAL_HOST_TYPE         LOCALSTARTUPFILEDIR
    DATADIR                     LOCALVERARCHLIBDIR
    DATAROOTDIR                 LOCALVERFCNFILEDIR
    DEFAULT_PAGER               LOCALVEROCTFILEDIR
    EXEEXT                      MAN1DIR
    FCNFILEDIR                  MAN1EXT
    IMAGEDIR                    MANDIR
    INCLUDEDIR                  OCTAVE_EXEC_HOME
    INFODIR                     OCTAVE_HOME
    INFOFILE                    OCTDATADIR
    LIBDIR                      OCTDOCDIR
    LIBEXECDIR                  OCTFILEDIR
    LOCALAPIARCHLIBDIR          OCTFONTSDIR
    LOCALAPIFCNFILEDIR          OCTINCLUDEDIR
    LOCALAPIOCTFILEDIR          OCTLIBDIR
    LOCALAPIPKGDIR              STARTUPFILEDIR
                                VERSION
</pre> <dl> 
<dt><b>--link-stand-alone</b></dt> 
<dd>Link a stand-alone executable file.</dd> 
<dt><b>--mex</b></dt> 
<dd>Create a MEX file. Set the default output extension to &quot;<b>.mex</b>&quot;. Link to liboctmex instead of liboctinterp and liboctave.</dd> 
<dt><b>-s,<b> --strip</b></b></dt> 
<dd>Strip output file.</dd> 
<dt><b>-n,<b> --dry-run</b>,<b> --just-print</b></b></dt> 
<dd>Print commands, but do not execute them.</dd> 
<dt><b>-v,<b> --verbose</b></b></dt> 
<dd>Echo commands as they are executed.</dd> 
<dt><b>FILE</b></dt> 
<dd>Compile or link FILE. Recognized file types are:  </dd>
</dl> <pre>   .c    C source
   .cc   C++ source
   .cp   C++ source
   .cpp  C++ source
   .CPP  C++ source
   .cxx  C++ source
   .c++  C++ source
   .C    C++ source
   .f    Fortran source (fixed form)
   .F    Fortran source (fixed form)
   .f90  Fortran source (free form)
   .F90  Fortran source (free form)
   .o    object file
   .a    library file
</pre> <h2>AUTHOR</h2>
<p>John W. Eaton and many others. The list of contributors to the Octave project may be shown from within <b>octave</b> by executing &quot;<b>doc Acknowledgements</b>&quot;. The list is also available online at <a href="https://docs.octave.org/latest/Acknowledgements.html">https://docs.octave.org/latest/Acknowledgements.html</a>.</p>
