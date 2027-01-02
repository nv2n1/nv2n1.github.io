---
title: "apt-cudf.conf(5)"
name: "apt-cudf-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-apt-cudf-conf/"
description: "apt-cudf.conf – Configuration file for apt-cudf"
---

<p>apt-cudf.conf – Configuration file for apt-cudf</p> <h2>DESCRIPTION</h2>
<p>The configuration file allows one to define default optimization criteria for all solvers known by apt-cudf</p> <h2>SYNTAX</h2>
<pre>  solver: &lt;solver list&gt; | '*'
</pre>
<p>A comma-separated list of solvers. The character will make the optimization criteria as default for all solvers without a more specific definition.</p>

<pre>  upgrade: &lt;optimization criteria&gt;
  dist-upgrade: &lt;optimization criteria&gt;
  install: &lt;optimization criteria&gt;
  remove: &lt;optimization criteria&gt;
</pre>
<p>Default optimization criteria associated to apt-get actions. The optimization criteria is solver specific. Specifying a incorrect criteria will result in an error from the underlying cudf solver. Please refere to the solver man page for the correct syntax</p>

<pre>  trendy: &lt;optimization criteria&gt;
  paranoid: &lt;optimization criteria&gt;
  &lt;keyword&gt;: &lt;optimization criteria&gt;
</pre>
<p>Define a shortcut for an optimization criteria. The shortcut can then be used by apt-get to pass a specific optimization criteria for a cudf solver</p>

<pre>  apt-get install gnome --solver aspcud -o &quot;APT::Solver::aspcud::Preferences=trendy&quot;
</pre> <h2>EXAMPLE</h2>
<pre>  solver: mccs-cbc , mccs-lpsolve
  upgrade: -lex[-new,-removed,-notuptodate]
  dist-upgrade: -lex[-notuptodate,-new]
  install: -lex[-removed,-changed]
  remove: -lex[-removed,-changed]
  trendy: -lex[-removed,-notuptodate,-unsat_recommends,-new]
  paranoid: -lex[-removed,-changed]
  solver: *
  upgrade: -new,-removed,-notuptodate
  dist-upgrade: -notuptodate,-new
  install: -removed,-changed
  remove: -removed,-changed
  trendy: -removed,-notuptodate,-unsat_recommends,-new
  paranoid: -removed,-changed
</pre> <h2>SEE ALSO</h2>
<p><b>apt-cudf</b>(8), <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b>update-cudf-solvers</b>(8), README.cudf-solvers &lt;file:///usr/share/doc/apt-cudf/README.cudf-solvers&gt;, README.Debian &lt;file:///usr/share/doc/apt-cudf/README.Debian&gt;</p> <h2>AUTHOR</h2>
<p>Copyright: (C) 2011 Pietro Abate &lt;pietro.abate@pps.jussieu.fr&gt; Copyright: (C) 2011 Stefano Zacchiroli &lt;zack@debian.org&gt;</p>
<p>License: GNU Lesser General Public License (GPL), version 3 or above</p>
