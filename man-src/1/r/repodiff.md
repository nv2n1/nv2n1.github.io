---

title: "repodiff(1)"
name: "repodiff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repodiff/"
description: "repodiff – redirecting to DNF repodiff Plugin"
---

<p>repodiff – redirecting to DNF repodiff Plugin</p>
<p>Display a list of differences between two or more repositories</p> <h2>SYNOPSIS</h2>
<pre><code>dnf repodiff [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>repodiff</i> is a program which will list differences between two sets of repositories. Note that by default only source packages are compared.</p> <h3>Options</h3>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--repo-old=&lt;repoid&gt;, -o &lt;repoid&gt;</b></b></dt> 
<dd>Add a <b>&lt;repoid&gt;</b> as an old repository. It is possible to be used in conjunction with <b>--repofrompath</b> option. Can be specified multiple times.</dd> 
<dt><b><b>--repo-new=&lt;repoid&gt;, -n &lt;repoid&gt;</b></b></dt> 
<dd>Add a <b>&lt;repoid&gt;</b> as a new repository. Can be specified multiple times.</dd> 
<dt><b><b>--archlist=&lt;arch&gt;, -a &lt;arch&gt;</b></b></dt> 
<dd>Add architectures to change the default from just comparing source packages. Note that you can use a wildcard “*” for all architectures. Can be specified multiple times.</dd> 
<dt><b><b>--size, -s</b></b></dt> 
<dd>Output additional data about the size of the changes.</dd> 
<dt><b><b>--compare-arch</b></b></dt> 
<dd>Normally packages are just compared based on their name, this flag makes the comparison also use the arch. So foo.noarch and foo.x86_64 are considered to be a different packages.</dd> 
<dt><b><b>--simple</b></b></dt> 
<dd>Output a simple one line message for modified packages.</dd> 
<dt><b><b>--downgrade</b></b></dt> 
<dd>Split the data for modified packages between upgraded and downgraded packages.</dd>
</dl><h2>EXAMPLES</h2>
<p>Compare source pkgs in two local repos:</p> 
<pre>dnf repodiff --repofrompath=o,/tmp/repo-old --repofrompath=n,/tmp/repo-new --repo-old=o --repo-new=n
</pre>
<p>Compare x86_64 compat. binary pkgs in two remote repos, and two local one:</p> 
<pre>dnf repodiff --repofrompath=o,http://example.com/repo-old --repofrompath=n,http://example.com/repo-new --repo-old=o --repo-new=n --archlist=x86_64
</pre>
<p>Compare x86_64 compat. binary pkgs, but also compare architecture:</p> 
<pre>dnf repodiff --repofrompath=o,http://example.com/repo-old --repofrompath=n,http://example.com/repo-new --repo-old=o --repo-new=n --archlist=x86_64 --compare-arch
</pre>
<h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
