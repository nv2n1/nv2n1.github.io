---
title: "critcl_devguide(3)"
name: "critcl_devguide"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_devguide/"
description: "critcl_devguide – Guide To The CriTcl Internals"
---

<p>critcl_devguide – Guide To The CriTcl Internals</p> <h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p> <h2>AUDIENCE</h2>
<p>This document is a guide for developers working on CriTcl, i.e. maintainers fixing bugs, extending the package's functionality, etc.</p>
<p>Please read</p>
<dl> 
<dt>[1]</dt> 
<dd><i>CriTcl - License</i>,</dd> 
<dt>[2]</dt> 
<dd><i>CriTcl - How To Get The Sources</i>, and</dd> 
<dt>[3]</dt> 
<dd><i>CriTcl - The Installer's Guide</i></dd>
</dl>
<p>first, if that was not done already.</p>
<p>Here we assume that the sources are already available in a directory of the readers choice, and that the reader not only know how to build and install them, but also has all the necessary requisites to actually do so. The guide to the sources in particular also explains which source code management system is used, where to find it, how to set it up, etc.</p> <h2>PLAYING WITH CRITCL</h2>
<p><i>Note</i> that the sources of CriTcl, should the reader have gotten them, also contain several examples show-casing various aspects of the system. These demonstration packages can all be found in the sub-directory &quot;<i>examples/</i>&quot; of the sources.</p>
<p>Lots of smaller examples can be found in the document <i>Using CriTcl</i>, an introduction to CriTcl by way of a of examples. These focus more on specific critcl commands than the overall picture shown by the large examples mentioned in the previous paragraph.</p> <h2>DEVELOPING FOR CRITCL</h2> <h3>ARCHITECTURE &amp; CONCEPTS</h3>
<p>The system consists of two main layers, as seen in the figure below, plus a support layer containing general packages the system uses during operation.</p>

<pre>+----------------+
|Applications    |
| critcl         |
| critcl::app    |
+----------------+
+----------------+
|Core Packages   |
| critcl         |
| critcl::util   |
+----------------+
+----------------+
|Support Packages|
| stubs::*       |
| md5, platform  |
|  ...           |
+----------------+
</pre>
<dl> 
<dt>[1]</dt> 
<dd>At the top we have an application built on top of the core packages, providing command line access to the second and third usage modes, i.e. <i>Generate Package</i> and <i>Generate TEA Package</i>.</dd>
</dl> <dl> 
<dt><b>critcl</b></dt> 
 
<dt><b>critcl::app</b></dt> 

</dl> <dl> 
<dt>[2]</dt> 
<dd>Below that is the core package providing the essential functionality of the system, plus various utility packages which make common tasks more convenient.</dd>
</dl> <dl> 
<dt><b>critcl</b></dt> 
 
<dt><b>critcl::util</b></dt> 

</dl> <dl> 
<dt>[3]</dt> 
<dd>Lastly a layer of supporting packages, mostly external to critcl.</dd>
</dl> <dl> 
<dt><b>md5</b></dt> 
<dd>For this pure-Tcl package to be fast users should get one of several possible accelerator packages:</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd><b>tcllibc</b></dd> 
<dt>[2]</dt> 
<dd><b>Trf</b></dd> 
<dt>[3]</dt> 
<dd><b>md5c</b></dd>
</dl> <dl> 
<dt><b>cmdline</b></dt> 
 
<dt><b>platform</b></dt> 
 
<dt><b>stubs::container</b></dt> 
 
<dt><b>stubs::reader</b></dt> 
 
<dt><b>stubs::writer</b></dt> 
 
<dt><b>stubs::gen</b></dt> 
 
<dt><b>stubs::gen::init</b></dt> 
 
<dt><b>stubs::gen::header</b></dt> 
 
<dt><b>stubs::gen::decl</b></dt> 
 
<dt><b>stubs::gen::macro</b></dt> 
 
<dt><b>stubs::gen::slot</b></dt> 
 
<dt><b>stubs::gen::lib</b></dt> 

</dl> <h3>REQUIREMENTS</h3>
<p>To develop for critcl the following packages and applications must be available in the environment. These are all used by the <b>build.tcl</b> helper application.</p>
<dl> 
<dt><b>dtplite</b></dt> 
<dd>A Tcl application provided by Tcllib, for the validation and conversion of <i>doctools</i>-formatted text.</dd> 
<dt><b>dia</b></dt> 
<dd>A Tcl application provided by Tklib, for the validation and conversion of <b>diagram</b>-formatted figures into raster images. <p>Do not confuse this with the Gnome <b>dia</b> application, which is a graphical editor for figures and diagrams, and completely unrelated.</p> </dd> 
<dt><b>fileutil</b></dt> 
<dd>A Tcl package provided by Tcllib, providing file system utilities.</dd> 
<dt><b>vfs::mk4</b>, <b>vfs</b></dt> 
<dd>Tcl packages written in C providing access to Tcl's VFS facilities, required for the generation of critcl starkits and starpacks.</dd>
</dl> <h3>DIRECTORY STRUCTURE</h3>
<dl> 
<dt>Helpers</dt> 

</dl> <dl> 
<dt>&quot;<i>build.tcl</i>&quot;</dt> 
<dd>This helper application provides various operations needed by a developer for critcl, like regenerating the documentation, the figures, building and installing critcl, etc. <p>Running the command like</p> </dd>
</dl> <pre>	./build.tcl help
</pre> <dl> 
 
<dd>will provide more details about the available operations and their arguments.</dd>
</dl> <dl> 
<dt>Documentation</dt> 

</dl> <dl> 
<dt>&quot;<i>doc/</i>&quot;</dt> 
<dd>This directory contains the documentation sources, for both the text, and the figures. The texts are written in <i>doctools</i> format, whereas the figures are written for tklib's <b>dia</b>(gram) package and application.</dd> 
<dt>&quot;<i>embedded/</i>&quot;</dt> 
<dd>This directory contains the documentation converted to regular manpages (nroff) and HTML. It is called embedded because these files, while derived, are part of the git repository, i.e. embedded into it. This enables us to place these files where they are visible when serving the prject's web interface.</dd>
</dl> <dl> 
<dt>Testsuite</dt> 

</dl> <dl> 
<dt>&quot;<i>test/all.tcl</i>&quot;</dt> 
 
<dt>&quot;<i>test/testutilities.tcl</i>&quot;</dt> 
 
<dt>&quot;<i>test/*.test</i>&quot;</dt> 
<dd>These files are a standard testsuite based on Tcl's <b>tcltest</b> package, with some utility code snarfed from <b>Tcllib</b>. <p>This currently tests only some of the <b>stubs::*</b> packages.</p> </dd> 
<dt>&quot;<i>test/*.tcl</i>&quot;</dt> 
<dd>These files (except for &quot;<i>all.tcl</i>&quot; and &quot;<i>testutilities.tcl</i>&quot;) are example files (Tcl with embedded C) which can be run through critcl for testing. <p><i>TODO</i> for a maintainers: These should be converted into a proper test suite.</p> </dd>
</dl> <dl> 
<dt>Package Code, General structure</dt> 

</dl>

<dl> 
<dt>Package Code, Per Package</dt> 

</dl> <dl> 
<dt><b>critcl</b></dt> 

</dl> <dl> 
<dt>&quot;<i>lib/critcl/critcl.tcl</i>&quot;</dt> 
<dd>The Tcl code implementing the package.</dd> 
<dt>&quot;<i>lib/critcl/Config</i>&quot;</dt> 
<dd>The configuration file for the standard targets and their settings.</dd> 
<dt>&quot;<i>lib/critcl/critcl_c/</i>&quot;</dt> 
<dd>Various C code snippets used by the package. This directory also contains the copies of the Tcl header files used to compile the assembled C code, for the major brnaches of Tcl, i.e. 8.4, 8.5, and 8.6.</dd>
</dl> <dl> 
<dt><b>critcl::util</b></dt> 

</dl> <dl> 
<dt>&quot;<i>lib/critcl-util/util.tcl</i>&quot;</dt> 
<dd>The Tcl code implementing the package.</dd>
</dl> <dl> 
<dt><b>critcl::app</b></dt> 

</dl> <dl> 
<dt>&quot;<i>lib/app-critcl/critcl.tcl</i>&quot;</dt> 
<dd>The Tcl code implementing the package.</dd>
</dl> <dl> 
<dt><b>critcl::iassoc</b></dt> 

</dl> <dl> 
<dt>&quot;<i>lib/critcl-iassoc/iassoc.tcl</i>&quot;</dt> 
<dd>The Tcl code implementing the package.</dd> 
<dt>&quot;<i>lib/critcl-iassoc/iassoc.h</i>&quot;</dt> 
<dd>C code template used by the package.</dd>
</dl> <dl> 
<dt><b>critcl::class</b></dt> 

</dl> <dl> 
<dt>&quot;<i>lib/critcl-class/class.tcl</i>&quot;</dt> 
<dd>The Tcl code implementing the package.</dd> 
<dt>&quot;<i>lib/critcl-class/class.h</i>&quot;</dt> 
<dd>C code template used by the package.</dd>
</dl> <dl> 
<dt><b>stubs::*</b></dt> 

</dl> <dl> 
<dt>&quot;<i>lib/stubs/*</i>&quot;</dt> 
<dd>A set of non-public (still) packages which provide read and write access to and represent Tcl stubs tables. These were created by taking the &quot;<i>genStubs.tcl</i>&quot; helper application coming with the Tcl core sources apart along its internal logical lines.</dd>
</dl> <dl> 
<dt><b>critclf</b></dt> 

</dl> <dl> 
<dt>&quot;<i>lib/critclf/</i>&quot;</dt> 
<dd>Arjen Markus' work on a critcl/Fortran. The code is outdated and has not been adapted to the changes in critcl version 3 yet.</dd>
</dl> <dl> 
<dt><b>md5</b></dt> 
 
<dt><b>md5c</b></dt> 
 
<dt><b>platform</b></dt> 
<dd>These are all external packages whose code has been inlined in the repository for easier development (less dependencies to pull), and quicker deployment from the repository (generation of starkit and -pack). <p><i>TODO</i> for maintainers: These should all be checked against their origin for updates and changes since they were inlined.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>
