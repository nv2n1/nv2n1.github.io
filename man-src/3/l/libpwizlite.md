---
title: "libpwizlite(3)"
name: "libpwizlite"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpwizlite/"
description: "pwizlite – Custom reduced Proteowizard library"
---

<p>pwizlite - Custom reduced Proteowizard library</p> <h2>SYNOPSIS</h2>
<pre><code>pwizlite is a shared object library (*.so file)</code></pre><h2>DESCRIPTION</h2>
<p>The pwizlite shared object library is a reduced copy of the Proteowizard libpwiz library. The pwizlite library only contains code that allows the user to load XML-based standard mass spectrometry formats: mzXML and mzML and MGF files.</p>
<p>Rationale: The Proteowizard project uses the Boost BJam build system to build their library and binary images. The source tree contains all the libraries that libpwiz depends upon. The configuration of BJam is so complicated that making the build system use the system-based libraries is terribly difficult. The Proteowizard project used to maintain an autotools build system port for GNU/Linux users. But that has been discontinued.</p>
<p>Many projects (and mine also) have resorted to using a reduced set of libpwiz source files only directed at building the XML-based and MGF format file-loading capabilities. In my packaging experience, at least one package makes use of such a subset copy of libpwiz. Having a package like pwizlite in Debian will ease packaging of all the other packages.</p> <h2>EXAMPLES</h2> <ul> <li>To include files from the pwizlite library, write an inclusion statement of this sort: <p>#include &lt;pwizlite/pwiz/&lt;path&gt;/&lt;to&gt;/&lt;file.h&gt;</p> </li> <li>To link to the pwizlite library add a linker flag: -lpwizlite.</li> <li>To CMake-find the package: find_package(PwizLite)</li> <li>To CMake-configure the package: find_package(PwizLiteConfig.cmake)</li> <li>To use the pkgconfig system: pkg-config --help pkg-config --libs pwizlite</li>
</ul><h2>MAN PAGE PRODUCTION</h2>
<p>This man page was written by Filippo Rusconi &lt;&lt;lopippo@debian.org&gt;&gt;.</p> <h2>Author</h2>
<p>Filippo Rusconi &lt;lopippo@debian.org&gt;</p> <h2>Copyright</h2>
<p>Filippo Rusconi</p>
