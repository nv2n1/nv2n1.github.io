---

title: "octave-config(1)"
name: "octave-config"
section: "1"
letter: "o"
url: "/docs/linux/man/1-octave-config/"
description: "octave-config – GNU Octave component and library information retrieval"
---

<p>octave-config – GNU Octave component and library information retrieval</p> <h2>SYNOPSIS</h2>
<pre><code>octave-config [option]...</code></pre><h2>DESCRIPTION</h2>
<p><b>octave-config</b> is a tool to obtain directory information for <b>.oct</b> and <b>.m</b> files for</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--m-site-dir</b></dt> 
<dd>Display the main directory for local, or site-specific, <b>.m</b> script files.</dd> 
<dt><b>--oct-site-dir</b></dt> 
<dd>Display the main directory for local, or site-specific, <b>.oct</b> dynamic-link libraries.</dd> 
<dt><b>-p <i>VAR</i>,<b> --print </b><i>VAR</i><b></b></b></dt> 
<dd>Print the default value of the Octave configuration variable <i>VAR</i>. Recognized variables are:  </dd>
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
<dt><b>-v,<b> --version</b></b></dt> 
<dd>Display the version number of</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message.</dd>
</dl> <h2>AUTHOR</h2>
<p>John W. Eaton and many others. The list of contributors to the Octave project may be shown from within <b>octave</b> by executing &quot;<b>doc Acknowledgements</b>&quot;. The list is also available online at <a href="https://docs.octave.org/latest/Acknowledgements.html">https://docs.octave.org/latest/Acknowledgements.html</a>.</p>
