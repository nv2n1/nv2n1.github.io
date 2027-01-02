---
title: "mypy(1)"
name: "mypy"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mypy/"
description: "mypy – Optional static typing for Python"
---

<p>mypy – Optional static typing for Python</p> <h2>SYNOPSIS</h2>
<pre><code>mypy [-h] [-v] [-V] [-m MODULE] [-p PACKAGE] [-c PROGRAM_TEXT] [OPTIONS...] [FILES ...]</code></pre><h2>DESCRIPTION</h2>
<p>Mypy is a static type checker for Python 3 and Python 2.7. If you sprinkle your code with type annotations, mypy can type check your code and find common bugs. As mypy is a static analyzer, or a lint-like tool, the type annotations are just hints for mypy and don’t interfere when running your program. You run your program with a standard Python interpreter, and the annotations are treated effectively as comments.</p>
<p>Using the Python 3 function annotation syntax (using the PEP 484 notation) or a comment-based annotation syntax for Python 2 code, you will be able to efficiently annotate your code and use mypy to check the code for common errors. Mypy has a powerful and easy-to-use type system with modern features such as type inference, generics, callable types, tuple types, union types, and structural subtyping.</p>
<p>Mypy is invoked with the paths the user needs to check:</p> 
<pre>$ mypy foo.py bar.py some_directory
</pre>
<p>The directories are checked recursively to find Python source files.</p> <h2>OPTIONS</h2>
<p>This section documents mypy's command line interface. You can view a quick summary of the available flags by running <b>mypy --help</b>.</p>
<p><b>Note:</b></p> <p>Command line flags are liable to change between releases.</p><h3>Specifying what to type check</h3>
<p>By default, you can specify what code you want mypy to type check by passing in the paths to what you want to have type checked:</p> 
<pre>$ mypy foo.py bar.py some_directory
</pre>
<p>Note that directories are checked recursively.</p>
<p>Mypy also lets you specify what code to type check in several other ways. A short summary of the relevant flags is included below: for full details, see running-mypy.</p> <dl> 
<dt><b>-m MODULE, --module MODULE</b></dt> 
<dd>Asks mypy to type check the provided module. This flag may be repeated multiple times. <p>Mypy <i>will not</i> recursively type check any submodules of the provided module.</p> </dd>
</dl><dl> 
<dt><b>-p PACKAGE, --package PACKAGE</b></dt> 
<dd>Asks mypy to type check the provided package. This flag may be repeated multiple times. <p>Mypy <i>will</i> recursively type check any submodules of the provided package. This flag is identical to <b>--module</b> apart from this behavior.</p> </dd>
</dl><dl> 
<dt><b>-c PROGRAM_TEXT, --command PROGRAM_TEXT</b></dt> 
<dd>Asks mypy to type check the provided string as a program.</dd>
</dl><dl> 
<dt><b>--exclude</b></dt> 
<dd>A regular expression that matches file names, directory names and paths which mypy should ignore while recursively discovering files to check. Use forward slashes on all platforms. <p>For instance, to avoid discovering any files named <i>setup.py</i> you could pass <b>--exclude '/setup\.py$'</b>. Similarly, you can ignore discovering directories with a given name by e.g. <b>--exclude /build/</b> or those matching a subpath with <b>--exclude /project/vendor/</b>. To ignore multiple files / directories / paths, you can provide the --exclude flag more than once, e.g <b>--exclude '/setup\.py$' --exclude '/build/'</b>.</p> <p>Note that this flag only affects recursive directory tree discovery, that is, when mypy is discovering files within a directory tree or submodules of a package to check. If you pass a file or module explicitly it will still be checked. For instance, <b>mypy --exclude '/setup.py$'</b> <b>but_still_check/setup.py</b>.</p> <p>In particular, <b>--exclude</b> does not affect mypy's discovery of files via import following. You can use a per-module <b>ignore_errors</b> config option to silence errors from a given module, or a per-module <b>follow_imports</b> config option to additionally avoid mypy from following imports and checking code you do not wish to be checked.</p> <p>Note that mypy will never recursively discover files and directories named &quot;site-packages&quot;, &quot;node_modules&quot; or &quot;__pycache__&quot;, or those whose name starts with a period, exactly as <b>--exclude</b> <b>'/(site-packages|node_modules|__pycache__|\..*)/$'</b> would. Mypy will also never recursively discover files with extensions other than <b>.py</b> or <b>.pyi</b>.</p> </dd>
</dl><dl> 
<dt><b>--exclude-gitignore</b></dt> 
<dd>This flag will add everything that matches <b>.gitignore</b> file(s) to <b>--exclude</b>.</dd>
</dl><h3>Optional arguments</h3> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message and exit.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>More verbose messages.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Show program's version number and exit.</dd>
</dl><dl> 
<dt><b>-O FORMAT, --output FORMAT {json}</b></dt> 
<dd>Set a custom output format.</dd>
</dl><h3>Config file</h3> <dl> 
<dt><b>--config-file CONFIG_FILE</b></dt> 
<dd>This flag makes mypy read configuration settings from the given file. <p>By default settings are read from <b>mypy.ini</b>, <b>.mypy.ini</b>, <b>pyproject.toml</b>, or <b>setup.cfg</b> in the current directory. Settings override mypy's built-in defaults and command line flags can override settings.</p> <p>Specifying <b>--config-file=</b> (with no filename) will ignore <i>all</i> config files.</p> <p>See config-file for the syntax of configuration files.</p> </dd>
</dl><dl> 
<dt><b>--warn-unused-configs</b></dt> 
<dd>This flag makes mypy warn about unused <b>[mypy-&lt;pattern&gt;]</b> config file sections. (This requires turning off incremental mode using <b>--no-incremental</b>.)</dd>
</dl><h3>Import discovery</h3>
<p>The following flags customize how exactly mypy discovers and follows imports.</p> <dl> 
<dt><b>--explicit-package-bases</b></dt> 
<dd>This flag tells mypy that top-level packages will be based in either the current directory, or a member of the <b>MYPYPATH</b> environment variable or <b>mypy_path</b> config option. This option is only useful in the absence of <i>__init__.py</i>. See Mapping file paths to modules for details.</dd>
</dl><dl> 
<dt><b>--ignore-missing-imports</b></dt> 
<dd>This flag makes mypy ignore all missing imports. It is equivalent to adding <b># type: ignore</b> comments to all unresolved imports within your codebase. <p>Note that this flag does <i>not</i> suppress errors about missing names in successfully resolved modules. For example, if one has the following files:</p> </dd>
</dl> 
<pre>package/__init__.py
package/mod.py
</pre>
<p>Then mypy will generate the following errors with <b>--ignore-missing-imports</b>:</p> 
<pre>import package.unknown      # No error, ignored
x = package.unknown.func()  # OK. 'func' is assumed to be of type 'Any'
from package import unknown          # No error, ignored
from package.mod import NonExisting  # Error: Module has no attribute 'NonExisting'
</pre>
<p>For more details, see ignore-missing-imports.</p><dl> 
<dt><b>--follow-untyped-imports</b></dt> 
<dd>This flag makes mypy analyze imports from installed packages even if missing a py.typed marker or stubs. <p><b>Warning:</b></p> </dd>
</dl> <p>Note that analyzing all unannotated modules might result in issues when analyzing code not designed to be type checked and may significantly increase how long mypy takes to run.</p><dl> 
<dt><b>--follow-imports {normal,silent,skip,error}</b></dt> 
<dd>This flag adjusts how mypy follows imported modules that were not explicitly passed in via the command line. <p>The default option is <b>normal</b>: mypy will follow and type check all modules. For more information on what the other options do, see Following imports.</p> </dd>
</dl><dl> 
<dt><b>--python-executable EXECUTABLE</b></dt> 
<dd>This flag will have mypy collect type information from <b>PEP 561</b> &lt;https://peps.python.org/pep-0561/&gt; compliant packages installed for the Python executable <b>EXECUTABLE</b>. If not provided, mypy will use PEP 561 compliant packages installed for the Python executable running mypy. <p>See installed-packages for more on making PEP 561 compliant packages.</p> </dd>
</dl><dl> 
<dt><b>--no-site-packages</b></dt> 
<dd>This flag will disable searching for <b>PEP 561</b> &lt;https://peps.python.org/pep-0561/&gt; compliant packages. This will also disable searching for a usable Python executable. <p>Use this flag if mypy cannot find a Python executable for the version of Python being checked, and you don't need to use PEP 561 typed packages. Otherwise, use <b>--python-executable</b>.</p> </dd>
</dl><dl> 
<dt><b>--no-silence-site-packages</b></dt> 
<dd>By default, mypy will suppress any error messages generated within <b>PEP 561</b> &lt;https://peps.python.org/pep-0561/&gt; compliant packages. Adding this flag will disable this behavior.</dd>
</dl><dl> 
<dt><b>--fast-module-lookup</b></dt> 
<dd>The default logic used to scan through search paths to resolve imports has a quadratic worse-case behavior in some cases, which is for instance triggered by a large number of folders sharing a top-level namespace as in:</dd>
</dl> 
<pre>foo/
    company/
        foo/
            a.py
bar/
    company/
        bar/
            b.py
baz/
    company/
        baz/
            c.py
...
</pre>
<p>If you are in this situation, you can enable an experimental fast path by setting the <b>--fast-module-lookup</b> option.</p><dl> 
<dt><b>--no-namespace-packages</b></dt> 
<dd>This flag disables import discovery of namespace packages (see <b>PEP 420</b> &lt;https://peps.python.org/pep-0420/&gt;). In particular, this prevents discovery of packages that don't have an <b>__init__.py</b> (or <b>__init__.pyi</b>) file. <p>This flag affects how mypy finds modules and packages explicitly passed on the command line. It also affects how mypy determines fully qualified module names for files passed on the command line. See Mapping file paths to modules for details.</p> </dd>
</dl><h3>Platform configuration</h3>
<p>By default, mypy will assume that you intend to run your code using the same operating system and Python version you are using to run mypy itself. The following flags let you modify this behavior.</p>
<p>For more information on how to use these flags, see version_and_platform_checks.</p> <dl> 
<dt><b>--python-version X.Y</b></dt> 
<dd>This flag will make mypy type check your code as if it were run under Python version X.Y. Without this option, mypy will default to using whatever version of Python is running mypy. <p>This flag will attempt to find a Python executable of the corresponding version to search for <b>PEP 561</b> &lt;https://peps.python.org/pep-0561/&gt; compliant packages. If you'd like to disable this, use the <b>--no-site-packages</b> flag (see Import discovery for more details).</p> </dd>
</dl><dl> 
<dt><b>--platform PLATFORM</b></dt> 
<dd>This flag will make mypy type check your code as if it were run under the given operating system. Without this option, mypy will default to using whatever operating system you are currently using. <p>The <b>PLATFORM</b> parameter may be any string supported by <b>sys.platform</b>.</p> </dd>
</dl><dl> 
<dt><b>--always-true NAME</b></dt> 
<dd>This flag will treat all variables named <b>NAME</b> as compile-time constants that are always true. This flag may be repeated.</dd>
</dl><dl> 
<dt><b>--always-false NAME</b></dt> 
<dd>This flag will treat all variables named <b>NAME</b> as compile-time constants that are always false. This flag may be repeated.</dd>
</dl><h3>Disallow dynamic typing</h3>
<p>The <b>Any</b> type is used to represent a value that has a dynamic type. The <b>--disallow-any</b> family of flags will disallow various uses of the <b>Any</b> type in a module -- this lets us strategically disallow the use of dynamic typing in a controlled way.</p>
<p>The following options are available:</p> <dl> 
<dt><b>--disallow-any-unimported</b></dt> 
<dd>This flag disallows usage of types that come from unfollowed imports (such types become aliases for <b>Any</b>). Unfollowed imports occur either when the imported module does not exist or when <b>--follow-imports=skip</b> is set.</dd>
</dl><dl> 
<dt><b>--disallow-any-expr</b></dt> 
<dd>This flag disallows all expressions in the module that have type <b>Any</b>. If an expression of type <b>Any</b> appears anywhere in the module mypy will output an error unless the expression is immediately used as an argument to <b>cast()</b> or assigned to a variable with an explicit type annotation. <p>In addition, declaring a variable of type <b>Any</b> or casting to type <b>Any</b> is not allowed. Note that calling functions that take parameters of type <b>Any</b> is still allowed.</p> </dd>
</dl><dl> 
<dt><b>--disallow-any-decorated</b></dt> 
<dd>This flag disallows functions that have <b>Any</b> in their signature after decorator transformation.</dd>
</dl><dl> 
<dt><b>--disallow-any-explicit</b></dt> 
<dd>This flag disallows explicit <b>Any</b> in type positions such as type annotations and generic type parameters.</dd>
</dl><dl> 
<dt><b>--disallow-any-generics</b></dt> 
<dd>This flag disallows usage of generic types that do not specify explicit type parameters. For example, you can't use a bare <b>x: list</b>. Instead, you must always write something like <b>x: list[int]</b>.</dd>
</dl><dl> 
<dt><b>--disallow-subclassing-any</b></dt> 
<dd>This flag reports an error whenever a class subclasses a value of type <b>Any</b>. This may occur when the base class is imported from a module that doesn't exist (when using <b>--ignore-missing-imports</b>) or is ignored due to <b>--follow-imports=skip</b> or a <b># type: ignore</b> comment on the <b>import</b> statement. <p>Since the module is silenced, the imported class is given a type of <b>Any</b>. By default mypy will assume that the subclass correctly inherited the base class even though that may not actually be the case. This flag makes mypy raise an error instead.</p> </dd>
</dl><h3>Untyped definitions and calls</h3>
<p>The following flags configure how mypy handles untyped function definitions or calls.</p> <dl> 
<dt><b>--disallow-untyped-calls</b></dt> 
<dd>This flag reports an error whenever a function with type annotations calls a function defined without annotations.</dd>
</dl><dl> 
<dt><b>--untyped-calls-exclude</b></dt> 
<dd>This flag allows one to selectively disable <b>--disallow-untyped-calls</b> for functions and methods defined in specific packages, modules, or classes. Note that each exclude entry acts as a prefix. For example (assuming there are no type annotations for <b>third_party_lib</b> available):</dd>
</dl> 
<pre># mypy --disallow-untyped-calls
#      --untyped-calls-exclude=third_party_lib.module_a
#      --untyped-calls-exclude=foo.A
from third_party_lib.module_a import some_func
from third_party_lib.module_b import other_func
import foo
some_func()  # OK, function comes from module `third_party_lib.module_a`
other_func()  # E: Call to untyped function &quot;other_func&quot; in typed context
foo.A().meth()  # OK, method was defined in class `foo.A`
foo.B().meth()  # E: Call to untyped function &quot;meth&quot; in typed context
# file foo.py
class A:
    def meth(self): pass
class B:
    def meth(self): pass
</pre>
<dl> 
<dt><b>--disallow-untyped-defs</b></dt> 
<dd>This flag reports an error whenever it encounters a function definition without type annotations or with incomplete type annotations. (a superset of <b>--disallow-incomplete-defs</b>). <p>For example, it would report an error for <b>def f(a, b)</b> and <b>def f(a: int, b)</b>.</p> </dd>
</dl><dl> 
<dt><b>--disallow-incomplete-defs</b></dt> 
<dd>This flag reports an error whenever it encounters a partly annotated function definition, while still allowing entirely unannotated definitions. <p>For example, it would report an error for <b>def f(a: int, b)</b> but not <b>def f(a, b)</b>.</p> </dd>
</dl><dl> 
<dt><b>--check-untyped-defs</b></dt> 
<dd>This flag is less severe than the previous two options -- it type checks the body of every function, regardless of whether it has type annotations. (By default the bodies of functions without annotations are not type checked.) <p>It will assume all arguments have type <b>Any</b> and always infer <b>Any</b> as the return type.</p> </dd>
</dl><dl> 
<dt><b>--disallow-untyped-decorators</b></dt> 
<dd>This flag reports an error whenever a function with type annotations is decorated with a decorator without annotations.</dd>
</dl><h3>None and Optional handling</h3>
<p>The following flags adjust how mypy handles values of type <b>None</b>.</p> <dl> 
<dt><b>--implicit-optional</b></dt> 
<dd>This flag causes mypy to treat parameters with a <b>None</b> default value as having an implicit optional type (<b>T | None</b>). <p>For example, if this flag is set, mypy would assume that the <b>x</b> parameter is actually of type <b>int | None</b> in the code snippet below, since the default parameter is <b>None</b>:</p> </dd>
</dl> 
<pre>def foo(x: int = None) -&gt; None:
    print(x)
</pre>
<p><b>Note:</b> This was disabled by default starting in mypy 0.980.</p><dl> 
<dt><b>--no-strict-optional</b></dt> 
<dd>This flag effectively disables checking of optional types and <b>None</b> values. With this option, mypy doesn't generally check the use of <b>None</b> values -- it is treated as compatible with every type. <p><b>Warning:</b></p> </dd>
</dl> <p><b>--no-strict-optional</b> is evil. Avoid using it and definitely do not use it without understanding what it does.</p><h3>Configuring warnings</h3>
<p>The following flags enable warnings for code that is sound but is potentially problematic or redundant in some way.</p> <dl> 
<dt><b>--warn-redundant-casts</b></dt> 
<dd>This flag will make mypy report an error whenever your code uses an unnecessary cast that can safely be removed.</dd>
</dl><dl> 
<dt><b>--warn-unused-ignores</b></dt> 
<dd>This flag will make mypy report an error whenever your code uses a <b># type: ignore</b> comment on a line that is not actually generating an error message. <p>This flag, along with the <b>--warn-redundant-casts</b> flag, are both particularly useful when you are upgrading mypy. Previously, you may have needed to add casts or <b># type: ignore</b> annotations to work around bugs in mypy or missing stubs for 3rd party libraries.</p> <p>These two flags let you discover cases where either workarounds are no longer necessary.</p> </dd>
</dl><dl> 
<dt><b>--no-warn-no-return</b></dt> 
<dd>By default, mypy will generate errors when a function is missing return statements in some execution paths. The only exceptions are when:</dd>
</dl> <ul> <li>The function has a <b>None</b> or <b>Any</b> return type</li> <li>The function has an empty body and is marked as an abstract method, is in a protocol class, or is in a stub file</li> <li></li>
</ul> <dl> 
<dt><b>The execution path can never return; for example, if an exception</b></dt> 
<dd>is always raised</dd>
</dl>
<p>Passing in <b>--no-warn-no-return</b> will disable these error messages in all cases.</p><dl> 
<dt><b>--warn-return-any</b></dt> 
<dd>This flag causes mypy to generate a warning when returning a value with type <b>Any</b> from a function declared with a non-<b>Any</b> return type.</dd>
</dl><dl> 
<dt><b>--warn-unreachable</b></dt> 
<dd>This flag will make mypy report an error whenever it encounters code determined to be unreachable or redundant after performing type analysis. This can be a helpful way of detecting certain kinds of bugs in your code. <p>For example, enabling this flag will make mypy report that the <b>x &gt; 7</b> check is redundant and that the <b>else</b> block below is unreachable.</p> </dd>
</dl> 
<pre>def process(x: int) -&gt; None:
    # Error: Right operand of &quot;or&quot; is never evaluated
    if isinstance(x, int) or x &gt; 7:
        # Error: Unsupported operand types for + (&quot;int&quot; and &quot;str&quot;)
        print(x + &quot;bad&quot;)
    else:
        # Error: 'Statement is unreachable' error
        print(x + &quot;bad&quot;)
</pre>
<p>To help prevent mypy from generating spurious warnings, the &quot;Statement is unreachable&quot; warning will be silenced in exactly three cases:</p> <dl> 
<dt>1.</dt> 
<dd>When the unreachable statement is a <b>raise</b> statement, is an <b>assert False</b> statement, or calls a function that has the <b>NoReturn</b> return type hint. In other words, when the unreachable statement throws an error or terminates the program in some way.</dd> 
<dt>2.</dt> 
<dd>When the unreachable statement is <b>return NotImplemented</b>. This is allowed by mypy due to its use in operator overloading.</dd> 
<dt>3.</dt> 
<dd>When the unreachable statement was <i>intentionally</i> marked as unreachable using version_and_platform_checks.</dd>
</dl>
<p><b>Note:</b></p> <p>Mypy currently cannot detect and report unreachable or redundant code inside any functions using value-constrained type variables.</p><p>This limitation will be removed in future releases of mypy.</p>
<dl> 
<dt><b>--report-deprecated-as-note</b></dt> 
<dd>If error code <b>deprecated</b> is enabled, mypy emits errors if your code imports or uses deprecated features. This flag converts such errors to notes, causing mypy to eventually finish with a zero exit code. Features are considered deprecated when decorated with <b>warnings.deprecated</b>.</dd>
</dl><dl> 
<dt><b>--deprecated-calls-exclude</b></dt> 
<dd>This flag allows one to selectively disable deprecated warnings for functions and methods defined in specific packages, modules, or classes. Note that each exclude entry acts as a prefix. For example (assuming <b>foo.A.func</b> is deprecated):</dd>
</dl> 
<pre># mypy --enable-error-code deprecated
#      --deprecated-calls-exclude=foo.A
import foo
foo.A().func()  # OK, the deprecated warning is ignored
# file foo.py
from typing_extensions import deprecated
class A:
    @deprecated(&quot;Use A.func2 instead&quot;)
    def func(self): pass
</pre>
<h3>Miscellaneous strictness flags</h3>
<p>This section documents any other flags that do not neatly fall under any of the above sections.</p> <dl> 
<dt><b>--allow-untyped-globals</b></dt> 
<dd>This flag causes mypy to suppress errors caused by not being able to fully infer the types of global and class variables.</dd>
</dl><dl> 
<dt><b>--allow-redefinition</b></dt> 
<dd>By default, mypy won't allow a variable to be redefined with an unrelated type. This flag enables the redefinition of <i>unannotated</i> variables with an arbitrary type. This also requires <b>--local-partial-types</b>, which is enabled by default starting from mypy 2.0. Example:</dd>
</dl> 
<pre>def maybe_convert(n: int, b: bool) -&gt; int | str:
    if b:
        x = str(n)  # Assign &quot;str&quot;
    else:
        x = n       # Assign &quot;int&quot;
    # Type of &quot;x&quot; is &quot;int | str&quot; here.
    return x
</pre>
<p>Without this flag, mypy only supports inferring optional types (<b>X | None</b>) from multiple assignments. With this option enabled, mypy can infer arbitrary union types.</p>
<p>This also enables an unannotated variable to have different types in different code locations:</p> 
<pre>if check():
    for x in range(n):
        # Type of &quot;x&quot; is &quot;int&quot; here.
        ...
else:
    for x in ['a', 'b']:
        # Type of &quot;x&quot; is &quot;str&quot; here.
        ...
</pre>
<p>Function arguments are special, changing their type within function body is allowed even if they are annotated, but that annotation is used to infer types of r.h.s. of all subsequent assignments. Such middle-ground semantics provides good balance for majority of common use cases. For example:</p> 
<pre>def process(values: list[float]) -&gt; None:
    if not values:
        values = [0, 0, 0]
    reveal_type(values)  # Revealed type is list[float]
</pre>
<p>Note: We are planning to turn this flag on by default in a future mypy release.</p><dl> 
<dt><b>--allow-redefinition-new</b></dt> 
<dd>Deprecated alias for <b>--allow-redefinition</b>.</dd>
</dl><dl> 
<dt><b>--allow-redefinition-old</b></dt> 
<dd>This is an older, more limited variant of <b>--allow-redefinition</b>. This flag enables redefinition of a variable with an arbitrary type <i>in some contexts</i>: only redefinitions within the same block and nesting depth as the original definition are allowed. <p>We have no plans to remove this flag, but <b>--allow-redefinition</b> is recommended for new use cases.</p> <p>Example where this can be useful:</p> </dd>
</dl> 
<pre>def process(items: list[str]) -&gt; None:
    # 'items' has type list[str]
    items = [item.split() for item in items]
    # 'items' now has type list[list[str]]
</pre>
<p>The variable must be used before it can be redefined:</p> 
<pre>def process(items: list[str]) -&gt; None:
   items = &quot;mypy&quot;  # invalid redefinition to str because the variable hasn't been used yet
   print(items)
   items = &quot;100&quot;  # valid, items now has type str
   items = int(items)  # valid, items now has type int
</pre>
<dl> 
<dt><b>--no-local-partial-types</b></dt> 
<dd>Disable local partial types to enable legacy type inference mode for containers. <p>Local partial types prevent inferring a container type for a variable, when the initial assignment happens at module top level or in a class body, and the container item type is only set in a function. Example:</p> </dd>
</dl> 
<pre>a = []  # Need type annotation unless using --no-local-partial-types
def func() -&gt; None:
    a.append(1)
reveal_type(a)  # &quot;list[int]&quot; if using --no-local-partial-types
</pre>
<p>Local partial types are enabled by default starting from mypy 2.0. The mypy daemon requires local partial types.</p><dl> 
<dt><b>--no-implicit-reexport</b></dt> 
<dd>By default, imported values to a module are treated as exported and mypy allows other modules to import them. This flag changes the behavior to not re-export unless the item is imported using from-as or is included in <b>__all__</b>. Note this is always treated as enabled for stub files. For example:</dd>
</dl> 
<pre># This won't re-export the value
from foo import bar
# Neither will this
from foo import bar as bang
# This will re-export it as bar and allow other modules to import it
from foo import bar as bar
# This will also re-export bar
from foo import bar
__all__ = ['bar']
</pre>
<dl> 
<dt><b>--strict-equality</b></dt> 
<dd>By default, mypy allows always-false comparisons like <b>42 == 'no'</b>. Use this flag to prohibit such comparisons of non-overlapping types, and similar identity and container checks:</dd>
</dl> 
<pre>items: list[int]
if 'some string' in items:  # Error: non-overlapping container check!
    ...
text: str
if text != b'other bytes':  # Error: non-overlapping equality check!
    ...
assert text is not None  # OK, check against None is allowed
</pre>
<dl> 
<dt><b>--strict-equality-for-none</b></dt> 
<dd>This flag extends <b>--strict-equality</b> for checks against <b>None</b>:</dd>
</dl> 
<pre>text: str
assert text is not None  # Error: non-overlapping identity check!
</pre>
<p>Note that <b>--strict-equality-for-none</b> only works in combination with <b>--strict-equality</b>.</p><dl> 
<dt><b>--no-strict-bytes</b></dt> 
<dd>Treat <b>bytearray</b> and <b>memoryview</b> as subtypes of <b>bytes</b>. This is not true at runtime and can lead to unexpected behavior. This was the default behavior prior to mypy 2.0.</dd>
</dl> 
<pre>def f(buf: bytes) -&gt; None:
    assert isinstance(buf, bytes)  # Raises runtime AssertionError with bytearray/memoryview
    with open(&quot;binary_file&quot;, &quot;wb&quot;) as fp:
        fp.write(buf)
# Using --no-strict-bytes disables the following errors
f(bytearray(b&quot;&quot;))  # Argument 1 to &quot;f&quot; has incompatible type &quot;bytearray&quot;; expected &quot;bytes&quot;
f(memoryview(b&quot;&quot;))  # Argument 1 to &quot;f&quot; has incompatible type &quot;memoryview&quot;; expected &quot;bytes&quot;
# If `f` accepts any object that implements the buffer protocol,
# consider using Buffer instead:
from collections.abc import Buffer  # &quot;from typing_extensions&quot; in Python 3.11 and earlier
def f(buf: Buffer) -&gt; None:
    with open(&quot;binary_file&quot;, &quot;wb&quot;) as fp:
        fp.write(buf)
f(b&quot;&quot;)  # Ok
f(bytearray(b&quot;&quot;))  # Ok
f(memoryview(b&quot;&quot;))  # Ok
</pre>
<dl> 
<dt><b>--extra-checks</b></dt> 
<dd>This flag enables additional checks that are technically correct but may be impractical. In particular, it prohibits partial overlap in <b>TypedDict</b> updates, and makes arguments prepended via <b>Concatenate</b> positional-only. For example:</dd>
</dl> 
<pre>from typing import TypedDict
class Foo(TypedDict):
    a: int
class Bar(TypedDict):
    a: int
    b: int
def test(foo: Foo, bar: Bar) -&gt; None:
    # This is technically unsafe since foo can have a subtype of Foo at
    # runtime, where type of key &quot;b&quot; is incompatible with int, see below
    bar.update(foo)
class Bad(Foo):
    b: str
bad: Bad = {&quot;a&quot;: 0, &quot;b&quot;: &quot;no&quot;}
test(bad, bar)
</pre>
<p>In future more checks may be added to this flag if:</p> <ul> <li>The corresponding use cases are rare, thus not justifying a dedicated strictness flag.</li> <li>The new check cannot be supported as an opt-in error code.</li>
</ul>
<dl> 
<dt><b>--strict</b></dt> 
<dd>This flag mode enables a defined subset of optional error-checking flags. This subset primarily includes checks for inadvertent type unsoundness (i.e strict will catch type errors as long as intentional methods like type ignore or casting were not used.) <p>Note: the <b>--warn-unreachable</b> flag is not automatically enabled by the strict flag.</p> <p>The strict flag does not take precedence over other strict-related flags. Directly specifying a flag of alternate behavior will override the behavior of strict, regardless of the order in which they are passed. You can see the list of flags enabled by strict mode in the full <b>mypy --help</b> output.</p> <p>Note: the exact list of flags enabled by running <b>--strict</b> may change over time.</p> </dd>
</dl><dl> 
<dt><b>--disable-error-code</b></dt> 
<dd>This flag allows disabling one or multiple error codes globally. See error-codes for more information.</dd>
</dl> 
<pre># no flag
x = 'a string'
x.trim()  # error: &quot;str&quot; has no attribute &quot;trim&quot;  [attr-defined]
# When using --disable-error-code attr-defined
x = 'a string'
x.trim()
</pre>
<dl> 
<dt><b>--enable-error-code</b></dt> 
<dd>This flag allows enabling one or multiple error codes globally. See error-codes for more information. <p>Note: This flag will override disabled error codes from the <b>--disable-error-code</b> flag.</p> </dd>
</dl> 
<pre># When using --disable-error-code attr-defined
x = 'a string'
x.trim()
# --disable-error-code attr-defined --enable-error-code attr-defined
x = 'a string'
x.trim()  # error: &quot;str&quot; has no attribute &quot;trim&quot;  [attr-defined]
</pre>
<h3>Configuring error messages</h3>
<p>The following flags let you adjust how much detail mypy displays in error messages.</p> <dl> 
<dt><b>--show-error-context</b></dt> 
<dd>This flag will precede all errors with &quot;note&quot; messages explaining the context of the error. For example, consider the following program:</dd>
</dl> 
<pre>class Test:
    def foo(self, x: int) -&gt; int:
        return x + &quot;bar&quot;
</pre>
<p>Mypy normally displays an error message that looks like this:</p> 
<pre>main.py:3: error: Unsupported operand types for + (&quot;int&quot; and &quot;str&quot;)
</pre>
<p>If we enable this flag, the error message now looks like this:</p> 
<pre>main.py: note: In member &quot;foo&quot; of class &quot;Test&quot;:
main.py:3: error: Unsupported operand types for + (&quot;int&quot; and &quot;str&quot;)
</pre>
<dl> 
<dt><b>--show-column-numbers</b></dt> 
<dd>This flag will add column offsets to error messages. For example, the following indicates an error in line 12, column 9 (note that column offsets are 0-based):</dd>
</dl> 
<pre>main.py:12:9: error: Unsupported operand types for / (&quot;int&quot; and &quot;str&quot;)
</pre>
<dl> 
<dt><b>--show-error-code-links</b></dt> 
<dd>This flag will also display a link to error code documentation, anchored to the error code reported by mypy. The corresponding error code will be highlighted within the documentation page. If we enable this flag, the error message now looks like this:</dd>
</dl> 
<pre>main.py:3: error: Unsupported operand types for - (&quot;int&quot; and &quot;str&quot;)  [operator]
main.py:3: note: See 'https://mypy.rtfd.io/en/stable/_refs.html#code-operator' for more info
</pre>
<dl> 
<dt><b>--show-error-end</b></dt> 
<dd>This flag will make mypy show not just that start position where an error was detected, but also the end position of the relevant expression. This way various tools can easily highlight the whole error span. The format is <b>file:line:column:end_line:end_column</b>. This option implies <b>--show-column-numbers</b>.</dd>
</dl><dl> 
<dt><b>--hide-error-codes</b></dt> 
<dd>This flag will hide the error code <b>[&lt;code&gt;]</b> from error messages. By default, the error code is shown after each error message:</dd>
</dl> 
<pre>prog.py:1: error: &quot;str&quot; has no attribute &quot;trim&quot;  [attr-defined]
</pre>
<p>See error-codes for more information.</p><dl> 
<dt><b>--pretty</b></dt> 
<dd>Use visually nicer output in error messages: use soft word wrap, show source code snippets, and show error location markers.</dd>
</dl><dl> 
<dt><b>--no-color-output</b></dt> 
<dd>This flag will disable color output in error messages, enabled by default.</dd>
</dl><dl> 
<dt><b>--no-error-summary</b></dt> 
<dd>This flag will disable error summary. By default mypy shows a summary line including total number of errors, number of files with errors, and number of files checked.</dd>
</dl><dl> 
<dt><b>--show-absolute-path</b></dt> 
<dd>Show absolute paths to files.</dd>
</dl><dl> 
<dt><b>--soft-error-limit N</b></dt> 
<dd>This flag will adjust the limit after which mypy will (sometimes) disable reporting most additional errors. The limit only applies if it seems likely that most of the remaining errors will not be useful or they may be overly noisy. If <b>N</b> is negative, there is no limit. The default limit is -1.</dd>
</dl><h3>Incremental mode</h3>
<p>By default, mypy will store type information into a cache. Mypy will use this information to avoid unnecessary recomputation when it type checks your code again. This can help speed up the type checking process, especially when most parts of your program have not changed since the previous mypy run.</p>
<p>If you want to speed up how long it takes to recheck your code beyond what incremental mode can offer, try running mypy in daemon mode.</p> <dl> 
<dt><b>--no-incremental</b></dt> 
<dd>This flag disables incremental mode: mypy will no longer reference the cache when re-run. <p>Note that mypy will still write out to the cache even when incremental mode is disabled: see the <b>--cache-dir</b> flag below for more details.</p> </dd>
</dl><dl> 
<dt><b>--cache-dir DIR</b></dt> 
<dd>By default, mypy stores all cache data inside of a folder named <b>.mypy_cache</b> in the current directory. This flag lets you change this folder. This flag can also be useful for controlling cache use when using remote caching. <p>This setting will override the <b>MYPY_CACHE_DIR</b> environment variable if it is set.</p> <p>Mypy will also always write to the cache even when incremental mode is disabled so it can &quot;warm up&quot; the cache. To disable writing to the cache, use <b>--cache-dir=/dev/null</b> (UNIX) or <b>--cache-dir=nul</b> (Windows).</p> </dd>
</dl><dl> 
<dt><b>--no-sqlite-cache</b></dt> 
<dd>Avoid using SQLite &lt;https://www.sqlite.org/&gt; database to store the cache, instead write cache data out to individual files.</dd>
</dl><dl> 
<dt><b>--cache-fine-grained</b></dt> 
<dd>Include fine-grained dependency information in the cache for the mypy daemon.</dd>
</dl><dl> 
<dt><b>--skip-version-check</b></dt> 
<dd>By default, mypy will ignore cache data generated by a different version of mypy. This flag disables that behavior.</dd>
</dl><dl> 
<dt><b>--skip-cache-mtime-checks</b></dt> 
<dd>Skip cache internal consistency checks based on mtime.</dd>
</dl><h3>Parallel type-checking</h3>
<p>By default, mypy checks all modules in the same Python process. This can be slow for large code bases. Mypy offers experimental parallel type-checking mode using multiple worker processes. In parallel mode, modules that do not depend om each other are type-checked in parallel. Incremental cache is used to manage most of the shared state. Parallel type-checking also requires <b>--local-partial-types</b>, which is enabled by default starting from mypy 2.0.</p> <dl> 
<dt><b>-n NUMBER, --num-workers NUMBER</b></dt> 
<dd>Use <b>NUMBER</b> parallel worker processes (in addition to the coordinator process) to perform type-checking. Specifying <b>--num-workers 0</b> (default) disables parallel checking. Automatic detection of the optimal number of workers is not supported yet. <p>This setting will override the <b>MYPY_NUM_WORKERS</b> environment variable if it is set.</p> </dd>
</dl><p>Notes:</p> <ul> <li>An import cycle is always processed as a whole by a worker process. Thus, avoiding large import cycles in your code will <i>significantly</i> improve type-checking speed.</li> <li>Specifying a number of workers that is larger than the number of <i>physical</i> CPU cores is not beneficial, since mypy is usually CPU bound. Best way to tune the number of workers on a given machine is to start from 3-4 workers and increase the number while you see a performance improvement.</li> <li>Parallel mode requires and automatically enables <b>--native-parser</b>.</li>
</ul><h3>Advanced options</h3>
<p>The following flags are useful mostly for people who are interested in developing or debugging mypy internals.</p> <dl> 
<dt><b>--pdb</b></dt> 
<dd>This flag will invoke the Python debugger when mypy encounters a fatal error.</dd>
</dl><dl> 
<dt><b>--show-traceback, --tb</b></dt> 
<dd>If set, this flag will display a full traceback when mypy encounters a fatal error.</dd>
</dl><dl> 
<dt><b>--raise-exceptions</b></dt> 
<dd>Raise exception on fatal error.</dd>
</dl><dl> 
<dt><b>--custom-typing-module MODULE</b></dt> 
<dd>This flag lets you use a custom module as a substitute for the <b>typing</b> module.</dd>
</dl><dl> 
<dt><b>--custom-typeshed-dir DIR</b></dt> 
<dd>This flag specifies the directory where mypy looks for standard library typeshed stubs, instead of the typeshed that ships with mypy. This is primarily intended to make it easier to test typeshed changes before submitting them upstream, but also allows you to use a forked version of typeshed. <p>Note that this doesn't affect third-party library stubs. To test third-party stubs, for example try <b>MYPYPATH=stubs/six mypy ...</b>.</p> </dd>
</dl><dl> 
<dt><b>--warn-incomplete-stub</b></dt> 
<dd>This flag modifies both the <b>--disallow-untyped-defs</b> and <b>--disallow-incomplete-defs</b> flags so they also report errors if stubs in typeshed are missing type annotations or has incomplete annotations. If both flags are missing, <b>--warn-incomplete-stub</b> also does nothing. <p>This flag is mainly intended to be used by people who want contribute to typeshed and would like a convenient way to find gaps and omissions.</p> <p>If you want mypy to report an error when your codebase <i>uses</i> an untyped function, whether that function is defined in typeshed or not, use the <b>--disallow-untyped-calls</b> flag. See Untyped definitions and calls for more details.</p> </dd>
</dl><dl> 
<dt><b>--shadow-file SOURCE_FILE SHADOW_FILE</b></dt> 
<dd>When mypy is asked to type check <b>SOURCE_FILE</b>, this flag makes mypy read from and type check the contents of <b>SHADOW_FILE</b> instead. However, diagnostics will continue to refer to <b>SOURCE_FILE</b>. <p>Specifying this argument multiple times (<b>--shadow-file X1 Y1 --shadow-file X2 Y2</b>) will allow mypy to perform multiple substitutions.</p> <p>This allows tooling to create temporary files with helpful modifications without having to change the source file in place. For example, suppose we have a pipeline that adds <b>reveal_type</b> for certain variables. This pipeline is run on <b>original.py</b> to produce <b>temp.py</b>. Running <b>mypy --shadow-file original.py temp.py original.py</b> will then cause mypy to type check the contents of <b>temp.py</b> instead of <b>original.py</b>, but error messages will still reference <b>original.py</b>.</p> </dd>
</dl><dl> 
<dt><b>--native-parser</b></dt> 
<dd>This enables fast Rust-based parser that parses directly to mypy AST. It will become the default parser in one of the next mypy releases.</dd>
</dl><h3>Report generation</h3>
<p>If these flags are set, mypy will generate a report in the specified format into the specified directory.</p> <dl> 
<dt><b>--any-exprs-report DIR</b></dt> 
<dd>Causes mypy to generate a text file report documenting how many expressions of type <b>Any</b> are present within your codebase.</dd>
</dl><dl> 
<dt><b>--cobertura-xml-report DIR</b></dt> 
<dd>Causes mypy to generate a Cobertura XML type checking coverage report. <p>To generate this report, you must either manually install the lxml &lt;https://pypi.org/project/lxml/&gt; library or specify mypy installation with the setuptools extra <b>mypy[reports]</b>.</p> </dd>
</dl><dl> 
<dt><b>--html-report / --xslt-html-report DIR</b></dt> 
<dd>Causes mypy to generate an HTML type checking coverage report. <p>To generate this report, you must either manually install the lxml &lt;https://pypi.org/project/lxml/&gt; library or specify mypy installation with the setuptools extra <b>mypy[reports]</b>.</p> </dd>
</dl><dl> 
<dt><b>--linecount-report DIR</b></dt> 
<dd>Causes mypy to generate a text file report documenting the functions and lines that are typed and untyped within your codebase.</dd>
</dl><dl> 
<dt><b>--linecoverage-report DIR</b></dt> 
<dd>Causes mypy to generate a JSON file that maps each source file's absolute filename to a list of line numbers that belong to typed functions in that file.</dd>
</dl><dl> 
<dt><b>--lineprecision-report DIR</b></dt> 
<dd>Causes mypy to generate a flat text file report with per-module statistics of how many lines are typechecked etc.</dd>
</dl><dl> 
<dt><b>--txt-report / --xslt-txt-report DIR</b></dt> 
<dd>Causes mypy to generate a text file type checking coverage report. <p>To generate this report, you must either manually install the lxml &lt;https://pypi.org/project/lxml/&gt; library or specify mypy installation with the setuptools extra <b>mypy[reports]</b>.</p> </dd>
</dl><dl> 
<dt><b>--xml-report DIR</b></dt> 
<dd>Causes mypy to generate an XML type checking coverage report. <p>To generate this report, you must either manually install the lxml &lt;https://pypi.org/project/lxml/&gt; library or specify mypy installation with the setuptools extra <b>mypy[reports]</b>.</p> </dd>
</dl><h3>Enabling incomplete/experimental features</h3> <dl> 
<dt><b>--enable-incomplete-feature {PreciseTupleTypes,InlineTypedDict}</b></dt> 
<dd>Some features may require several mypy releases to implement, for example due to their complexity, potential for backwards incompatibility, or ambiguous semantics that would benefit from feedback from the community. You can enable such features for early preview using this flag. Note that it is not guaranteed that all features will be ultimately enabled by default. In <i>rare cases</i> we may decide to not go ahead with certain features.</dd>
</dl><p>List of currently incomplete/experimental features:</p> <dl> 
<dt>•</dt> 
<dd><b>PreciseTupleTypes</b>: this feature will infer more precise tuple types in various scenarios. Before variadic types were added to the Python type system by <b>PEP 646</b> &lt;https://peps.python.org/pep-0646/&gt;, it was impossible to express a type like &quot;a tuple with at least two integers&quot;. The best type available was <b>tuple[int, ...]</b>. Therefore, mypy applied very lenient checking for variable-length tuples. Now this type can be expressed as <b>tuple[int, int, *tuple[int, ...]]</b>. For such more precise types (when explicitly <i>defined</i> by a user) mypy, for example, warns about unsafe index access, and generally handles them in a type-safe manner. However, to avoid problems in existing code, mypy does not <i>infer</i> these precise types when it technically can. Here are notable examples where <b>PreciseTupleTypes</b> infers more precise types:</dd>
</dl> 
<pre>numbers: tuple[int, ...]
more_numbers = (1, *numbers, 1)
reveal_type(more_numbers)
# Without PreciseTupleTypes: tuple[int, ...]
# With PreciseTupleTypes: tuple[int, *tuple[int, ...], int]
other_numbers = (1, 1) + numbers
reveal_type(other_numbers)
# Without PreciseTupleTypes: tuple[int, ...]
# With PreciseTupleTypes: tuple[int, int, *tuple[int, ...]]
if len(numbers) &gt; 2:
    reveal_type(numbers)
    # Without PreciseTupleTypes: tuple[int, ...]
    # With PreciseTupleTypes: tuple[int, int, int, *tuple[int, ...]]
else:
    reveal_type(numbers)
    # Without PreciseTupleTypes: tuple[int, ...]
    # With PreciseTupleTypes: tuple[()] | tuple[int] | tuple[int, int]
</pre>
<dl> 
<dt>•</dt> 
<dd><b>InlineTypedDict</b>: this feature enables non-standard syntax for inline TypedDicts, for example:</dd>
</dl> 
<pre>def test_values() -&gt; {&quot;width&quot;: int, &quot;description&quot;: str}:
    return {&quot;width&quot;: 42, &quot;description&quot;: &quot;test&quot;}
</pre>
<h3>Miscellaneous</h3> <dl> 
<dt><b>--install-types</b></dt> 
<dd>This flag causes mypy to install known missing stub packages for third-party libraries using pip. It will display the pip command that will be run, and expects a confirmation before installing anything. For security reasons, these stubs are limited to only a small subset of manually selected packages that have been verified by the typeshed team. These packages include only stub files and no executable code. <p>If you use this option without providing any files or modules to type check, mypy will install stub packages suggested during the previous mypy run. If there are files or modules to type check, mypy first type checks those, and proposes to install missing stubs at the end of the run, but only if any missing modules were detected.</p> <p><b>Note:</b></p> </dd>
</dl> <p>This is new in mypy 0.900. Previous mypy versions included a selection of third-party package stubs, instead of having them installed separately.</p><dl> 
<dt><b>--non-interactive</b></dt> 
<dd>When used together with <b>--install-types</b>, this causes mypy to install all suggested stub packages using pip without asking for confirmation, and then continues to perform type checking using the installed stubs, if some files or modules are provided to type check. <p>This is implemented as up to two mypy runs internally. The first run is used to find missing stub packages, and output is shown from this run only if no missing stub packages were found. If missing stub packages were found, they are installed and then another run is performed.</p> </dd>
</dl><dl> 
<dt><b>--junit-xml JUNIT_XML_OUTPUT_FILE</b></dt> 
<dd>Causes mypy to generate a JUnit XML test result document with type checking results. This can make it easier to integrate mypy with continuous integration (CI) tools.</dd>
</dl><dl> 
<dt><b>--junit-format {global,per_file}</b></dt> 
<dd>If --junit-xml is set, specifies format. global (default): single test with all errors; per_file: one test entry per file with failures.</dd>
</dl><dl> 
<dt><b>--find-occurrences CLASS.MEMBER</b></dt> 
<dd>This flag will make mypy print out all usages of a class member based on static type information. This feature is experimental.</dd>
</dl><dl> 
<dt><b>--scripts-are-modules</b></dt> 
<dd>This flag will give command line arguments that appear to be scripts (i.e. files whose name does not end in <b>.py</b>) a module name derived from the script name rather than the fixed name <b>__main__</b>. <p>This lets you check more than one script in a single mypy invocation. (The default <b>__main__</b> is technically more correct, but if you have many scripts that import a large package, the behavior enabled by this flag is often more convenient.)</p> </dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>MYPYPATH</b></dt> 
<dd>Additional module search path entries. The format is the same as the shell's <i>$PATH</i>: one or more directory pathnames separated by colons.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>dmypy</b>(1)</p>
<p>Full documentation is available online at: &lt;http://mypy.readthedocs.io/en/latest/getting_started.html&gt; or locally at: /usr/share/doc/mypy/html &lt;file:///usr/share/doc/mypy/html&gt; (requires <i>mypy-doc</i> package).</p> <h2>Author</h2>
<p>Jukka Lehtosalo and contributors</p>
