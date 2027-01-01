---
title: "sphinx-autogen(1)"
name: "sphinx-autogen"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sphinx-autogen/"
description: "sphinx-autogen – Generate autodoc stub pages"
---

<p>sphinx-autogen – Generate autodoc stub pages</p> <h2>SYNOPSIS</h2>
<pre><code>sphinx-autogen [options] &lt;sourcefile&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p><b>sphinx-autogen</b> is a tool for automatic generation of Sphinx sources that, using the <b>autodoc</b> extension, document items included in <b>autosummary</b> listing(s).</p>
<p><i>sourcefile</i> is the path to one or more reStructuredText documents containing <b>autosummary</b> entries with the <b>:toctree:</b> option set. <i>sourcefile</i> can be an <b>fnmatch</b> &lt;/usr/share/doc/python3-doc/html/library/fnmatch.html#module-fnmatch&gt;-style pattern.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-o &lt;outputdir&gt;</b></dt> 
<dd>Directory to place the output file. If it does not exist, it is created. Defaults to the value passed to the <b>:toctree:</b> option.</dd>
</dl><dl> 
<dt><b>-s &lt;suffix&gt;, --suffix &lt;suffix&gt;</b></dt> 
<dd>Default suffix to use for generated files. Defaults to <b>rst</b>.</dd>
</dl><dl> 
<dt><b>-t &lt;templates&gt;, --templates &lt;templates&gt;</b></dt> 
<dd>Custom template directory. Defaults to <b>None</b>.</dd>
</dl><dl> 
<dt><b>-i, --imported-members</b></dt> 
<dd>Document imported members.</dd>
</dl><dl> 
<dt><b>-a, --respect-module-all</b></dt> 
<dd>Document exactly the members in a module's <b>__all__</b> attribute.</dd>
</dl><dl> 
<dt><b>--remove-old</b></dt> 
<dd>Remove existing files in the output directory that are not generated anymore.</dd>
</dl><h2>EXAMPLE</h2>
<p>Given the following directory structure:</p> 
<pre>docs
├── index.rst
└── ...
foobar
├── foo
│   └── __init__.py
└── bar
    ├── __init__.py
    └── baz
        └── __init__.py
</pre>
<p>and assuming <b>docs/index.rst</b> contained the following:</p> 
<pre>Modules
=======
.. autosummary::
   :toctree: modules
   foobar.foo
   foobar.bar
   foobar.bar.baz
</pre>
<p>If you run the following:</p> 
<pre>$ PYTHONPATH=. sphinx-autogen docs/index.rst
</pre>
<p>then the following stub files will be created in <b>docs</b>:</p> 
<pre>docs
├── index.rst
└── modules
    ├── foobar.bar.rst
    ├── foobar.bar.baz.rst
    └── foobar.foo.rst
</pre>
<p>and each of those files will contain a <b>autodoc</b> directive and some other information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sphinx-build/">sphinx-build</a>(1)</b>, <b><a href="/docs/linux/man/1-sphinx-apidoc/">sphinx-apidoc</a>(1)</b></p> <h2>Copyright</h2>
<p>2007-2026, the Sphinx developers</p>
