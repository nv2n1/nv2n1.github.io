---

title: "odbc_config(1)"
name: "odbc_config"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odbc_config/"
description: "odbc_config – get compile options for compiling unixODBC client"
---

<p> odbc_config &#8211; get compile options for compiling unixODBC client</p>
<h2>SYNOPSIS</h2>
<p> [ <code>--prefix</code> ] [ <code>--exec-prefix</code> ] [ <code>--include-prefix</code> ] [ <code>--lib-prefix</code> ] [ <code>--bin-prefix</code> ] [ <code>--version</code> ] [ <code>--libs</code> ] [ <code>--static-libs</code> ] [ <code>--libtool-libs</code> ] [ <code>--cflags</code> ] [ <code>--odbcversion</code> ] [ <code>--odbcini</code> ] [ <code>--odbcinstini</code> ] [ <code>--header</code> ] [ <code>--ulen</code> ] </p>
<h2>DESCRIPTION</h2>
<p> <code>odbc_config</code> provides built-in options, specified at build time of the unixODBC suite, which are useful for building unixODBC clients and similar programs. </p>
<h2>OPTIONS</h2>
<p> <code></p>
<dl>
<dt>--prefix</dt>
<dd> </code> Prefix for architecture-independent file tree. </dd>
<p> <code></p>
<dt>--exec-prefix</dt>
<dd> </code> Prefix for architecture-dependent file tree. </dd>
<p> <code></p>
<dt>--include-prefix</dt>
<dd> </code> Directory with C header files for unixODBC. </dd>
<p> <code></p>
<dt>--lib-prefix</dt>
<dd> </code> Directory with object code (.so) libraries. </dd>
<p> <code></p>
<dt>--bin-prefix</dt>
<dd> </code> Location of user executables. </dd>
<p> <code></p>
<dt>--version</dt>
<dd> </code> unixODBC version. </dd>
<p> <code></p>
<dt>--libs</dt>
<dd> </code> Compiler flags for linking dynamic libraries. </dd>
<p> <code></p>
<dt>--static-libs</dt>
<dd> </code> Absolute file name of static unixODBC library. </dd>
<p> <code></p>
<dt>--libtool-libs</dt>
<dd> </code> Absolute file name of libtool unixODBC library. </dd>
<p> <code></p>
<dt>--cflags</dt>
<dd> </code> Compiler flags to find include files and critical compiler flags and defines used when compiling the libodbc library. </dd>
<p> <code></p>
<dt>--odbcversion</dt>
<dd> </code> Version of the ODBC specification used by the unixODBC. </dd>
<p> <code></p>
<dt>--odbcini</dt>
<dd> </code> Absolute file name of the system-wide DSN configuration file <i>odbc.ini</i>. </dd>
<p> <code></p>
<dt>--odbcinstini</dt>
<dd> </code> Absolute file name of the driver configuration file <i>odbcinst.ini</i>. </dd>
<p> <code></p>
<dt>--header</dt>
<dd> </code> Definitions of used C preprocessor constants. It is suitable to be piped into C header file. </dd>
<p> <code></p>
<dt>--ulen</dt>
<dd> </code> Compiler flag for defining <i>SIZEOF_SQLULEN</i>. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/5-odbcinst-ini/">odbcinst.ini</a></code>(5), <code><a href="/docs/linux/man/5-odbc-ini/">odbc.ini</a></code>(5) </p>
<h2>AUTHORS</h2>
<p> The authors of unixODBC are Peter Harvey and Nick Gorham For the full list of contributors see the <i>AUTHORS</i> file. </p>
<h2>COPYRIGHT</h2>
<p> unixODBC is licensed under the GNU Lesser General Public License. For details about the license, see the <i>COPYING</i> file. </p>
