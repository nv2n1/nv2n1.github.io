---

title: "esd-config(1)"
name: "esd-config"
section: "1"
letter: "e"
url: "/docs/linux/man/1-esd-config/"
description: "esd-config – The Enlightened Sound Daemon"
---

<p> esd-config &#8211; The Enlightened Sound Daemon </p>
<h2>DESCRIPTION</h2>
<p> esd-config is a tool that is used to configure to determine the compiler and linker flags that should be used to compile and link programs that use EsounD. It is also used internally to the .m4 macros for GNU autoconf that are included with EsounD.</p>
<h2>USAGE</h2>
<p> esd-config [--prefix[=DIR]] [--exec-prefix[=DIR]] [--version] [--libs] [--cflags] </p>
<p> <code>&#8212;version</code> Print the currently installed version of EsounD on the standard output. </p>
<p> <code>&#8212;libs</code> Print the linker flags that are necessary to link an EsounD program. </p>
<p> <code>&#8212;cflags</code> Print the compiler flags that are necessary to compile an EsounD program. </p>
<p> <code>&#8212;prefix=PREFIX</code> If specified, use PREFIX instead of the installation prefix that EsounD was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options. </p>
<p> <code>&#8212;exec-prefix=PREFIX</code> If specified, use PREFIX instead of the installation exec prefix that EsounD was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</p>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/1-esd/">esd</a></i>(1), <i><a href="/docs/linux/man/1-esdcat/">esdcat</a></i>(1), <i><a href="/docs/linux/man/1-esddsp/">esddsp</a></i>(1), <i><a href="/docs/linux/man/1-esdloop/">esdloop</a></i>(1), <i><a href="/docs/linux/man/1-esdplay/">esdplay</a></i>(1), <i><a href="/docs/linux/man/1-esdsample/">esdsample</a></i>(1), <i><a href="/docs/linux/man/1-esdctl/">esdctl</a></i>(1), <i><a href="/docs/linux/man/1-esdfilt/">esdfilt</a></i>(1), <i><a href="/docs/linux/man/1-esdmon/">esdmon</a></i>(1), <i><a href="/docs/linux/man/1-esdrec/">esdrec</a></i>(1) </p>
