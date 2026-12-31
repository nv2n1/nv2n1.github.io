---

title: "isympy(1)"
name: "isympy"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isympy/"
description: "isympy – interactive shell for SymPy"
---

<p>isympy – interactive shell for SymPy</p> <h2>SYNOPSIS</h2>
<pre><code>isympy
[-c | --console] [-p ENCODING | --pretty ENCODING] [-t TYPE | --types TYPE] [-o ORDER | --order ORDER] [-q | --quiet] [-d | --doctest] [-C | --no-cache] [-a | --auto] [-D | --debug] [ -- | PYTHONOPTIONS]
isympy
[ {-h | --help} | {-v | --version} ]</code></pre><h2>DESCRIPTION</h2>
<p>isympy is a Python shell for SymPy. It is just a normal python shell (ipython shell if you have the ipython package installed) that executes the following commands so that you don't have to:</p>

<pre>&gt;&gt;&gt; from __future__ import division
&gt;&gt;&gt; from sympy import *
&gt;&gt;&gt; x, y, z = symbols(&quot;x,y,z&quot;)
&gt;&gt;&gt; k, m, n = symbols(&quot;k,m,n&quot;, integer=True)
    </pre>
<p>So starting isympy is equivalent to starting python (or ipython) and executing the above commands by hand. It is intended for easy and quick experimentation with SymPy. For more complicated programs, it is recommended to write a script and import things explicitly (using the &quot;from sympy import sin, log, Symbol, ...&quot; idiom).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>SHELL</i>, <b>--console=</b><i>SHELL</i></dt> 
<dd>Use the specified shell (python or ipython) as console backend instead of the default one (ipython if present or python otherwise). <p>Example: isympy -c python</p> <p><i>SHELL</i> could be either 'ipython' or 'python'</p> </dd> 
<dt><b>-p </b><i>ENCODING</i>, <b>--pretty=</b><i>ENCODING</i></dt> 
<dd>Setup pretty printing in SymPy. By default, the most pretty, unicode printing is enabled (if the terminal supports it). You can use less pretty ASCII printing instead or no pretty printing at all. <p>Example: isympy -p no</p> <p><i>ENCODING</i> must be one of 'unicode', 'ascii' or 'no'.</p> </dd> 
<dt><b>-t </b><i>TYPE</i>, <b>--types=</b><i>TYPE</i></dt> 
<dd>Setup the ground types for the polys. By default, gmpy ground types are used if gmpy2 or gmpy is installed, otherwise it falls back to python ground types, which are a little bit slower. You can manually choose python ground types even if gmpy is installed (e.g., for testing purposes). <p>Note that sympy ground types are not supported, and should be used only for experimental purposes.</p> <p>Note that the gmpy1 ground type is primarily intended for testing; it the use of gmpy even if gmpy2 is available.</p> <p>This is the same as setting the environment variable SYMPY_GROUND_TYPES to the given ground type (e.g., SYMPY_GROUND_TYPES='gmpy')</p> <p>The ground types can be determined interactively from the variable sympy.polys.domains.GROUND_TYPES inside the isympy shell itself.</p> <p>Example: isympy -t python</p> <p><i>TYPE</i> must be one of 'gmpy', 'gmpy1' or 'python'.</p> </dd> 
<dt><b>-o </b><i>ORDER</i>, <b>--order=</b><i>ORDER</i></dt> 
<dd>Setup the ordering of terms for printing. The default is lex, which orders terms lexicographically (e.g., x**2 + x + 1). You can choose other orderings, such as rev-lex, which will use reverse lexicographic ordering (e.g., 1 + x + x**2). <p>Note that for very large expressions, ORDER='none' may speed up printing considerably, with the tradeoff that the order of the terms in the printed expression will have no canonical order</p> <p>Example: isympy -o rev-lax</p> <p><i>ORDER</i> must be one of 'lex', 'rev-lex', 'grlex', 'rev-grlex', 'grevlex', 'rev-grevlex', 'old', or 'none'.</p> </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print only Python's and SymPy's versions to stdout at startup, and nothing else.</dd> 
<dt><b>-d</b>, <b>--doctest</b></dt> 
<dd>Use the same format that should be used for doctests. This is equivalent to '<i>isympy -c python -p no</i>'.</dd> 
<dt><b>-C</b>, <b>--no-cache</b></dt> 
<dd>Disable the caching mechanism. Disabling the cache may slow certain operations down considerably. This is useful for testing the cache, or for benchmarking, as the cache can result in deceptive benchmark timings. <p>This is the same as setting the environment variable SYMPY_USE_CACHE to 'no'.</p> </dd> 
<dt><b>-a</b>, <b>--auto</b></dt> 
<dd>Automatically create missing symbols. Normally, typing a name of a Symbol that has not been instantiated first would raise NameError, but with this option enabled, any undefined name will be automatically created as a Symbol. This only works in IPython 0.11. <p>Note that this is intended only for interactive, calculator style usage. In a script that uses SymPy, Symbols should be instantiated at the top, so that it's clear what they are.</p> <p>This will not override any names that are already defined, which includes the single character letters represented by the mnemonic QCOSINE (see the &quot;Gotchas and Pitfalls&quot; document in the documentation). You can delete existing names by executing &quot;del name&quot; in the shell itself. You can see if a name is defined by typing &quot;'name' in globals()&quot;.</p> <p>The Symbols that are created using this have default assumptions. If you want to place assumptions on symbols, you should create them using symbols() or var().</p> <p>Finally, this only works in the top level namespace. So, for example, if you define a function in isympy with an undefined Symbol, it will not work.</p> </dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Enable debugging output. This is the same as setting the environment variable SYMPY_DEBUG to 'True'. The debug status is set in the variable SYMPY_DEBUG within isympy.</dd> 
<dt>-- <i>PYTHONOPTIONS</i></dt> 
<dd>These options will be passed on to <i>ipython (1)</i> shell. Only supported when ipython is being used (standard python shell not supported). <p>Two dashes (--) are required to separate <i>PYTHONOPTIONS</i> from the other isympy options.</p> <p>For example, to run iSymPy without startup banner and colors:</p> <p>isympy -q -c ipython -- --colors=NoColor</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help output and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print isympy version information and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>${HOME}/.sympy-history</i></dt> 
<dd>Saves the history of commands when using the python shell as backend.</dd>
</dl> <h2>BUGS</h2>
<p>The upstreams BTS can be found at ⟨https://github.com/sympy/sympy/issues⟩ Please report all bugs that you find in there, this will help improve the overall quality of SymPy.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipython/">ipython</a></b>(1), <b><a href="/docs/linux/man/1-python/">python</a></b>(1)</p>
