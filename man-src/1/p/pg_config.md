---

title: "pg_config(1)"
name: "pg_config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_config/"
description: "pg_config – retrieve information about the installed version of PostgreSQL"
---

<p>pg_config – retrieve information about the installed version of PostgreSQL</p> <h2>SYNOPSIS</h2>
<pre><code>pg_config [option...]</code></pre><h2>DESCRIPTION</h2>
<p>The pg_config utility prints configuration parameters of the currently installed version of PostgreSQL. It is intended, for example, to be used by software packages that want to interface to PostgreSQL to facilitate finding the required header files and libraries.</p> <h2>OPTIONS</h2>
<p>To use pg_config, supply one or more of the following options:</p>
<p><b>--bindir</b></p>
<p>Print the location of user executables. Use this, for example, to find the <b>psql</b> program. This is normally also the location where the pg_config program resides.</p>
<p><b>--docdir</b></p>
<p>Print the location of documentation files.</p>
<p><b>--htmldir</b></p>
<p>Print the location of HTML documentation files.</p>
<p><b>--includedir</b></p>
<p>Print the location of C header files of the client interfaces.</p>
<p><b>--pkgincludedir</b></p>
<p>Print the location of other C header files.</p>
<p><b>--includedir-server</b></p>
<p>Print the location of C header files for server programming.</p>
<p><b>--libdir</b></p>
<p>Print the location of object code libraries.</p>
<p><b>--pkglibdir</b></p>
<p>Print the location of dynamically loadable modules, or where the server would search for them. (Other architecture-dependent data files might also be installed in this directory.)</p>
<p><b>--localedir</b></p>
<p>Print the location of locale support files. (This will be an empty string if locale support was not configured when PostgreSQL was built.)</p>
<p><b>--mandir</b></p>
<p>Print the location of manual pages.</p>
<p><b>--sharedir</b></p>
<p>Print the location of architecture-independent support files.</p>
<p><b>--sysconfdir</b></p>
<p>Print the location of system-wide configuration files.</p>
<p><b>--pgxs</b></p>
<p>Print the location of extension makefiles.</p>
<p><b>--configure</b></p>
<p>Print the options that were given to the configure script when PostgreSQL was configured for building. This can be used to reproduce the identical configuration, or to find out with what options a binary package was built. (Note however that binary packages often contain vendor-specific custom patches.) See also the examples below.</p>
<p><b>--cc</b></p>
<p>Print the value of the <i>CC</i> variable that was used for building PostgreSQL. This shows the C compiler used.</p>
<p><b>--cppflags</b></p>
<p>Print the value of the <i>CPPFLAGS</i> variable that was used for building PostgreSQL. This shows C compiler switches needed at preprocessing time (typically, -I switches).</p>
<p><b>--cflags</b></p>
<p>Print the value of the <i>CFLAGS</i> variable that was used for building PostgreSQL. This shows C compiler switches.</p>
<p><b>--cflags_sl</b></p>
<p>Print the value of the <i>CFLAGS_SL</i> variable that was used for building PostgreSQL. This shows extra C compiler switches used for building shared libraries.</p>
<p><b>--ldflags</b></p>
<p>Print the value of the <i>LDFLAGS</i> variable that was used for building PostgreSQL. This shows linker switches.</p>
<p><b>--ldflags_ex</b></p>
<p>Print the value of the <i>LDFLAGS_EX</i> variable that was used for building PostgreSQL. This shows linker switches used for building executables only.</p>
<p><b>--ldflags_sl</b></p>
<p>Print the value of the <i>LDFLAGS_SL</i> variable that was used for building PostgreSQL. This shows linker switches used for building shared libraries only.</p>
<p><b>--libs</b></p>
<p>Print the value of the <i>LIBS</i> variable that was used for building PostgreSQL. This normally contains -l switches for external libraries linked into PostgreSQL.</p>
<p><b>--version</b></p>
<p>Print the version of PostgreSQL.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about pg_config command line arguments, and exit.</p><p>If more than one option is given, the information is printed in that order, one item per line. If no options are given, all available information is printed, with labels.</p><h2>NOTES</h2>
<p>The options <b>--docdir</b>, <b>--pkgincludedir</b>, <b>--localedir</b>, <b>--mandir</b>, <b>--sharedir</b>, <b>--sysconfdir</b>, <b>--cc</b>, <b>--cppflags</b>, <b>--cflags</b>, <b>--cflags_sl</b>, <b>--ldflags</b>, <b>--ldflags_sl</b>, and <b>--libs</b> were added in PostgreSQL 8.1. The option <b>--htmldir</b> was added in PostgreSQL 8.4. The option <b>--ldflags_ex</b> was added in PostgreSQL 9.0.</p> <h2>EXAMPLE</h2>
<p>To reproduce the build configuration of the current PostgreSQL installation, run the following command:</p>
 <pre>eval ./configure `pg_config --configure`</pre> <p>The output of pg_config --configure contains shell quotation marks so arguments with spaces are represented correctly. Therefore, using eval is required for proper results.</p>
