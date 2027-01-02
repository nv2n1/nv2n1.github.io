---
title: "stubgen(1)"
name: "stubgen"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stubgen/"
description: "stubgen – Generate draft type hint stubs for Python modules"
---

<p>stubgen – Generate draft type hint stubs for Python modules</p> <h2>SYNOPSIS</h2>
<pre><code>stubgen [-h] [-py2] [-m MODULE] [-p PACKAGE] [OPTIONS...] [FILES...]</code></pre><h2>DESCRIPTION</h2>
<p>Mypy is a static type checker for Python 3 and Python 2.7. Mypy includes the <i>stubgen</i> tool that can automatically generate stub files (<i>.pyi</i> files) for Python modules and C extension modules.</p>
<p>A stub file (see PEP 484) contains only type hints for the public interface of a module, with empty function bodies. Mypy can use a stub file instead of the real implementation to provide type information for the module. They are useful for third-party modules whose authors have not yet added type hints (and when no stubs are available in typeshed) and C extension modules (which mypy can’t directly process).</p>
<p>Stubgen generates <i>draft</i> stubs. The auto-generated stub files often require some manual updates, and most types will default to <i>Any</i>. The stubs will be much more useful if you add more precise type annotations, at least for the most commonly used functionality.</p> <h2>OPTIONS</h2>
<p><b>Note:</b></p> <p>The command-line flags may change between releases.</p><h3>Specifying what to stub</h3>
<p>You can give stubgen paths of the source files for which you want to generate stubs:</p> 
<pre>$ stubgen foo.py bar.py
</pre>
<p>This generates stubs <b>out/foo.pyi</b> and <b>out/bar.pyi</b>. The default output directory <b>out</b> can be overridden with <b>-o DIR</b>.</p>
<p>You can also pass directories, and stubgen will recursively search them for any <b>.py</b> files and generate stubs for all of them:</p> 
<pre>$ stubgen my_pkg_dir
</pre>
<p>Alternatively, you can give module or package names using the <b>-m</b> or <b>-p</b> options:</p> 
<pre>$ stubgen -m foo -m bar -p my_pkg_dir
</pre>
<p>Details of the options:</p> <dl> 
<dt><b>-m MODULE, --module MODULE</b></dt> 
<dd>Generate a stub file for the given module. This flag may be repeated multiple times. <p>Stubgen <i>will not</i> recursively generate stubs for any submodules of the provided module.</p> </dd>
</dl><dl> 
<dt><b>-p PACKAGE, --package PACKAGE</b></dt> 
<dd>Generate stubs for the given package. This flag maybe repeated multiple times. <p>Stubgen <i>will</i> recursively generate stubs for all submodules of the provided package. This flag is identical to <b>--module</b> apart from this behavior.</p> </dd>
</dl><p><b>Note:</b></p> <p>You can't mix paths and <b>-m</b>/<b>-p</b> options in the same stubgen invocation.</p><p>Stubgen applies heuristics to avoid generating stubs for submodules that include tests or vendored third-party packages.</p> <h3>Specifying how to generate stubs</h3>
<p>By default stubgen will try to import the target modules and packages. This allows stubgen to use runtime introspection to generate stubs for C extension modules and to improve the quality of the generated stubs. By default, stubgen will also use mypy to perform light-weight semantic analysis of any Python modules. Use the following flags to alter the default behavior:</p> <dl> 
<dt><b>--no-import</b></dt> 
<dd>Don't try to import modules. Instead only use mypy's normal search mechanism to find sources. This does not support C extension modules. This flag also disables runtime introspection functionality, which mypy uses to find the value of <b>__all__</b>. As result the set of exported imported names in stubs may be incomplete. This flag is generally only useful when importing a module causes unwanted side effects, such as the running of tests. Stubgen tries to skip test modules even without this option, but this does not always work.</dd>
</dl><dl> 
<dt><b>--no-analysis</b></dt> 
<dd>Don't perform semantic analysis of source files. This may generate worse stubs -- in particular, some module, class, and function aliases may be represented as variables with the <b>Any</b> type. This is generally only useful if semantic analysis causes a critical mypy error. Does not apply to C extension modules. Incompatible with <b>--inspect-mode</b>.</dd>
</dl><dl> 
<dt><b>--inspect-mode</b></dt> 
<dd>Import and inspect modules instead of parsing source code. This is the default behavior for C modules and pyc-only packages. The flag is useful to force inspection for pure Python modules that make use of dynamically generated members that would otherwise be omitted when using the default behavior of code parsing. Implies <b>--no-analysis</b> as analysis requires source code.</dd>
</dl><dl> 
<dt><b>--doc-dir PATH</b></dt> 
<dd>Try to infer better signatures by parsing .rst documentation in <b>PATH</b>. This may result in better stubs, but currently it only works for C extension modules.</dd>
</dl><h3>Additional flags</h3> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message and exit.</dd>
</dl><dl> 
<dt><b>--ignore-errors</b></dt> 
<dd>If an exception was raised during stub generation, continue to process any remaining modules instead of immediately failing with an error.</dd>
</dl><dl> 
<dt><b>--include-private</b></dt> 
<dd>Include definitions that are considered private in stubs (with names such as <b>_foo</b> with single leading underscore and no trailing underscores).</dd>
</dl><dl> 
<dt><b>--export-less</b></dt> 
<dd>Don't export all names imported from other modules within the same package. Instead, only export imported names that are not referenced in the module that contains the import.</dd>
</dl><dl> 
<dt><b>--include-docstrings</b></dt> 
<dd>Include docstrings in stubs. This will add docstrings to Python function and classes stubs and to C extension function stubs.</dd>
</dl><dl> 
<dt><b>--search-path PATH</b></dt> 
<dd>Specify module search directories, separated by colons (only used if <b>--no-import</b> is given).</dd>
</dl><dl> 
<dt><b>-o PATH, --output PATH</b></dt> 
<dd>Change the output directory. By default the stubs are written in the <b>./out</b> directory. The output directory will be created if it doesn't exist. Existing stubs in the output directory will be overwritten without warning.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Produce more verbose output.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Produce less verbose output.</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>MYPYPATH</b></dt> 
<dd>Additional module search path entries. The format is the same as the shell's <i>$PATH</i>: one or more directory pathnames separated by colons.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>mypy</b>(1)</p>
<p>Full documentation is available online at: &lt;https://mypy.readthedocs.io/en/latest/stubgen.html&gt; or locally at: /usr/share/doc/mypy/html &lt;file:///usr/share/doc/mypy/html&gt; (requires <i>mypy-doc</i> package).</p> <h2>Author</h2>
<p>Jukka Lehtosalo and contributors</p>
