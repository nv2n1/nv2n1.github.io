---

title: "mm-common-prepare(1)"
name: "mm-common-prepare"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mm-common-prepare/"
description: "mm-common-prepare – Prepare a C++ binding module to use mm-common and Autotools"
---

<p>mm-common-prepare – Prepare a C++ binding module to use mm-common and Autotools</p> <h2>SYNOPSIS</h2>
<pre><code>mm-common-prepare [OPTION]... [SOURCE-DIR]</code></pre><h2>DESCRIPTION</h2>
<p>Run <b>mm-common-prepare</b> to copy the <i>mm-common</i> build support files into the source tree of a C++ binding module. The exact location these files will be copied to can be influenced through special macros in the <i>configure.ac</i> file.</p>
<dl> 
<dt><b>AC_CONFIG_AUX_DIR(</b><i>[AUX-DIR]</i><b>)</b></dt> 
<dd>The Automake include files are placed into the <i>AUX-DIR</i> subdirectory of the top-level source directory. If <b>AC_CONFIG_AUX_DIR</b> is not specified, the files are placed at the top-level of the module's source tree.</dd> 
<dt><b>MM_CONFIG_DOCTOOL_DIR(</b><i>[DOCTOOL-DIR]</i><b>)</b></dt> 
<dd>If the <b>MM_CONFIG_DOCTOOL_DIR</b> macro is called with an explicit <i>DOCTOOL-DIR</i> argument, the common utilities required for generating and installing the reference documentation of a C++ binding module will be copied to the named subdirectory. If <b>MM_CONFIG_DOCTOOL_DIR</b> is not used or does not specify a <i>DOCTOOL-DIR</i> argument, <b>mm-common-prepare</b> will not copy the documentation utility files into the module's source tree. Instead, it is assumed that the module depends on <i>mm-common</i> and can use the installed documentation utilities that come with it.</dd>
</dl>
<p>If no <i>SOURCE-DIR</i> argument has been specified on the command line, the current working directory will be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--copy</b></dt> 
<dd>copy files instead of creating symbolic links to them</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>forcefully replace existing files or symbolic links</dd> 
<dt><b>--help</b></dt> 
<dd>display a help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show version information and exit</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if OK, or 1 if an error occurred.</p> <h2>FILES</h2>
<p>The build support files currently copied by <b>mm-common-prepare</b> are listed below.</p>
<dl> 
<dt><b>Automake include files copied to </b><i>AUX-DIR</i><b>:</b></dt> 

<dd><i>compile-binding.am</i></dd> 
 
<dd><i>dist-changelog.am</i></dd> 
 
<dd><i>doc-reference.am</i></dd> 
 
<dd><i>generate-binding.am</i></dd></dl>
<dl> 
<dt><b>Documentation utilities copied to </b><i>DOCTOOL-DIR</i><b>:</b></dt> 

<dd><i>doc-install.pl</i></dd> 
 
<dd><i>doc-postprocess.pl</i></dd> 
 
<dd><i>doxygen.css</i></dd> 
 
<dd><i>doxygen-extra.css</i></dd> 
 
<dd><i>tagfile-to-devhelp2.xsl</i></dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b>mm-common-get</b>(1)</p>
<p><i>/usr/share/doc/mm-common/README</i></p>
<p><i>/usr/share/doc/mm-common/skeletonmm.tar.xz or</i></p>
<p><i>/usr/share/doc/mm-common/skeletonmm.tar.gz</i></p>
