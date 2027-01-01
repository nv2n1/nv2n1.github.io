---
title: "dh_sphinxdoc(1)"
name: "dh_sphinxdoc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_sphinxdoc/"
description: "dh_sphinxdoc – helps with packaging Sphinx-generated documentation"
---

<p>dh_sphinxdoc – helps with packaging Sphinx-generated documentation</p> <h2>SYNOPSIS</h2>
<pre><code>dh_sphinxdoc [debhelper options] [-Xitem] [directory...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_sphinxdoc</b> is a debhelper program that prepares Sphinx-generated documentation for inclusion in a Debian package. More specifically:</p>
<ul> <li>It checks if all the files referenced by <i>searchindex.js</i> exist.</li> <li>It replaces known <i>*.js</i> files with symlinks to <i>/usr/share/javascript/sphinxdoc/</i> and generates <b>${sphinxdoc:Depends}</b> substitution variable.</li> <li>If the Sphinx RTD theme is used, it replaces known files from this theme with symlinks to <i>/usr/share/sphinx_rtd_theme/</i>, and adds <b>sphinx-rtd-theme-common</b> to <b>${sphinxdoc:Depends}</b>.</li> <li>It provides a <b>${sphinxdoc:Built-Using}</b> substitution variable, for tracking files which could not be symlinked. Examples of such files are <i>*.js</i> and <i>*.css</i> files that are generated from corresponding <i>*.js.jinja</i> and <i>*.css.jinja</i> templates, and can vary depending on the used theme options (for instance, <i>basic.css</i> file is generated from <i>basic.css.jinja</i> and is included in almost every Sphinx-generated documentation). Currently, this variable will contain <b>sphinx</b> and, if the default theme is used, <b>alabaster</b>, with their versions (other themes are not supported). <p><b>Note</b>: in most cases you do not need this variable. Use it only if that is required by your license. See &lt;https://bugs.debian.org/1136263&gt; for details.</p> </li> <li>It removes the <i>.doctrees</i> directory.</li> <li>It removes the <i>.buildinfo</i> file.</li> <li>It removes the <i>websupport.js</i> file and <i>*-stemmer.js</i> files.</li>
</ul>
<p>Note that <b>dh_sphinxdoc</b> does not build the documentation, it only performs the above operations when the documentation is already installed into the package build path. To build the docs, please use <b><a href="/docs/linux/man/1-sphinx-build/">sphinx-build</a></b>(1) command or <b>python3 -m sphinx</b> syntax.</p>
<p>You can pass <b>--with sphinxdoc</b> to <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) to make it automatically call <b>dh_sphinxdoc</b> after <b>dh_installdocs</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>directory</i></dt> 
<dd>By default, <b>dh_sphinxdoc</b> scans your package looking for directories looking like they contain Sphinx-generated documentation. However, if you explicitly provide one or more directories, only they will be processed. If documentation is not found at <i>directory</i>, an error is raised.</dd> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being symlinked, removed or checked for existence.</dd>
</dl> <h2>BUGS</h2>
<p>Symlinking translations.js is not supported.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1).</p>
<p>This program is meant to be used together with debhelper.</p> <h2>AUTHOR</h2>
<p>Jakub Wilk &lt;jwilk@debian.org&gt;</p>
