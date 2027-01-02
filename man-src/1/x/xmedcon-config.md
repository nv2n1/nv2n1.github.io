---
title: "xmedcon-config(1)"
name: "xmedcon-config"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmedcon-config/"
description: "xmedcon-config – script to get info about the installed version of (X)MedCon"
---

<p>xmedcon-config – script to get info about the installed version of (X)MedCon</p> <h2>SYNOPSIS</h2>
<pre><code>xmedcon-config [--prefix[=DIR]] [--exec-prefix[=DIR]] [--version] [--libs] [--cflags]</code></pre><h2>DESCRIPTION</h2><p><i>xmedcon-config</i> is a tool that is used to determine the compiler and linker flags that should be used to compile and link programs that use the (X)MedCon library. It is also used internally to the .m4 macro, included for GNU autoconf.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of (X)MedCon on the standard output.  </dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link an (X)MedCon depended program.  </dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile an (X)MedCon depended program.  </dd> 
<dt><b>--prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation prefix that (X)MedCon was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.  </dd> 
<dt><b>--exec-prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation exec prefix that (X)MedCon was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd>
</dl>
 <h2>SEE ALSO</h2><p>medcon(1), xmedcon(1)</p>
<p> <br/> m-acr(4), m-anlz(4), m-gif(4), m-inw(4), m-intf(4), m-ecat(4)</p>
<p> <br/> medcon(3)</p>
 <h2>AUTHOR</h2><p><i>(X)MedCon</i> project was originally written by Erik Nolf (eNlf) for the former PET-Centre at Ghent University (Belgium).</p>

<dl> 
<dt>e-mail: enlf@users.sourceforge.net</dt> 
 
<dt>www: http://xmedcon.sourceforge.net</dt> 

</dl>
