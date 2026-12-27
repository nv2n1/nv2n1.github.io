---
title: "gpgrt-config(1)"
name: "gpgrt-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgrt-config/"
description: "gpgrt-config – Helper script to get information about the installed version of gpg libraries"
---

<p><b>gpgrt-config</b> - Helper script to get information about the installed version of gpg libraries</p> <h2>SYNOPSIS</h2>
<pre><code>gpgrt-config [options] [ module ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgrt-config</b> is a script tool that is used by the autoconf macros shipped with gnupg software (e.g., AM_PATH_GPG_ERROR and AM_PATH_GPGME) to determine the compiler and linker flags that should be used to compile and link programs that use the specific library (e.g., libgpg-error or libgpgme). <b>gpgrt-config</b> uses pkg-config .pc files as data source.</p>
<p>Apart from options <b>gpgrt-config</b> accepts a single argument <b>module</b> specifying the basename (without the &quot;.pc&quot;-suffix) of the pkg-config file to be used as input. <b>module</b> will default to <b>gpg-error</b> if it is not specified.</p>
 <h2>OPTIONS</h2>
<p><b>gpgrt-config</b> accepts the following options:</p>

<dl> 
<dt><b>--libdir=<i>LIBDIR</i></b></dt> 
<dd>Parent directory path of pkgconfig file search path. e.g., ‘gpgrt-config --libdir=/usr/lib --exists gpgme’ will parse ‘<i>/usr/lib/pkgconfig/gpgme.pc</i>’.  </dd> 
<dt><b>--exists</b></dt> 
<dd>Test whether the pkg-config file ‘<i>module.pc</i>’ exist and exits with success or error accordingly.  </dd> 
<dt><b>--modversion</b></dt> 
<dd>Print the currently installed version of <b>module</b> on the standard output.  </dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a program using the <b>module</b>.  </dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a program using the <b>module</b>.  </dd> 
<dt><b>--static</b></dt> 
<dd>Modifies output if linking statically instead of dynamically.  </dd> 
<dt><b>--variable=<i>VARNAME</i></b></dt> 
<dd>Output variable VARNAME from the module's pkg-config file.  </dd>
</dl> <h2>BUGS</h2>
<p><b>gpgrt-config</b> is tried to be compatible to pkg-config, and to support cross build well, but it is not intended to be a replacement.</p>
