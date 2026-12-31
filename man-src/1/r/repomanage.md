---

title: "repomanage(1)"
name: "repomanage"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repomanage/"
description: "repomanage – redirecting to DNF repomanage Plugin"
---

<p>repomanage – redirecting to DNF repomanage Plugin</p>
<p>Manage a repository or a simple directory of rpm packages.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf repomanage [&lt;optional-options&gt;] [&lt;options&gt;] &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>repomanage</i> prints newest or older packages in a repository specified by &lt;path&gt; for easy piping to xargs or similar programs. In case &lt;path&gt; doesn’t contain a valid repodata, it is searched for rpm packages which are then used instead. If the repodata are present, <i>repomanage</i> uses them as the source of truth, it doesn’t verify that they match the present rpm packages. In fact, <i>repomanage</i> can run with just the repodata, no rpm packages are needed.</p>
<p>In order to work correctly with modular packages, &lt;path&gt; has to contain repodata with modular metadata. If modular content is present, <i>repomanage</i> prints packages from newest or older stream versions in addition to newest or older non-modular packages.</p> <h3>Options</h3>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p>
<p>The following options set what packages are displayed. These options are mutually exclusive, i.e. only one can be specified. If no option is specified, the newest packages are shown.</p> <dl> 
<dt><b><b>--old</b></b></dt> 
<dd>Show older packages (for a package or a stream show all versions except the newest one).</dd> 
<dt><b><b>--oldonly</b></b></dt> 
<dd>Show older packages (same as –old, but exclude the newest packages even when it’s included in the older stream versions).</dd> 
<dt><b><b>--new</b></b></dt> 
<dd>Show newest packages.</dd>
</dl><p>The following options control how packages are displayed in the output:</p> <dl> 
<dt><b><b>-s</b>, <b>--space</b></b></dt> 
<dd>Print resulting set separated by space instead of newline.</dd> 
<dt><b><b>-k &lt;keep-number&gt;</b>, <b>--keep &lt;keep-number&gt;</b></b></dt> 
<dd>Limit the resulting set to newest <b>&lt;keep-number&gt;</b> packages.</dd>
</dl><h2>EXAMPLES</h2>
<p>Display newest packages in current repository (directory):</p> 
<pre>dnf repomanage --new .
</pre>
<p>Display 2 newest versions of each package in “home” directory:</p> 
<pre>dnf repomanage --new --keep 2 ~/
</pre>
<p>Display oldest packages separated by space in current repository (directory):</p> 
<pre>dnf repomanage --old --space .
</pre>
<h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
