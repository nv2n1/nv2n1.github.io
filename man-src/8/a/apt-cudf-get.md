---
title: "apt-cudf-get(8)"
name: "apt-cudf-get"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-cudf-get/"
description: "apt-cudf-get – wrapper for calling apt-get with external solvers"
---

<p>apt-cudf-get – wrapper for calling apt-get with external solvers</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>apt-cudf-get</b> [arguments]</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>apt-cudf-get</b> is a wrapper that allows one to invoke <b>apt-get</b> with external solvers while ignoring apt's pinning.</p>
<p>All options are passed on to apt-get.</p>
<p>Normally, apt uses so-called pinning to select a candidate version of a package in case there are several versions available. This also holds when calling apt-get with external solvers. However, when it is not possible to find a solution under this constraint, it may be useful to relax pinning and to allow the external solver to choose among all available versions of packages in order to satisfy dependencies, not only those that are selected by the pinning. This is precisely what apt-cudf-get does.</p>
<p>Note that, when using an external solver, the proposed solution may contain any available version of the packages that are given as arguments to install on the command line without specifying a version qualifier.</p>
<p>For example</p>

<pre>    apt-cudf-get --solver aspcud install ocaml
</pre>
<p>may propose to install any available version of ocaml, while</p>

<pre>    apt-cudf-get --solver aspcud install ocaml=4.01.0
</pre>
<p>will only propose to install ocaml in version 4.01.0</p> <h2>AUTHOR</h2>
<p>Pietro Abate and Roberto Di Cosmo</p> <h2>BUGS</h2>
<p>Not all types of arguments to apt are correctly treated by this wrapper, in particular not the +<i>pkg</i> and -<i>pkg</i> shorthands for installation and removal requests.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b>apt-cudf</b>(1), <b>apt-cudf.conf</b>(5), <b>update-cudf-solvers</b>(8), README.cudf-solvers &lt;file:///usr/share/doc/apt-cudf/README.cudf-solvers&gt;, README.Debian &lt;file:///usr/share/doc/apt-cudf/README.Debian&gt;</p>
