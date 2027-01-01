---
title: "py.test(1)"
name: "py-test"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py-test/"
description: "pytest – pytest usage"
---

<p>pytest – pytest usage</p>
<p><b>See also:</b></p> <p>Complete pytest command-line flags reference</p><p>In general, pytest is invoked with the command <b>pytest</b> (see below for other ways to invoke pytest). This will execute all tests in all files whose names follow the form <b>test_*.py</b> or <b>*_test.py</b> in the current directory and its subdirectories. More generally, pytest follows standard test discovery rules.</p> <h2>SPECIFYING WHICH TESTS TO RUN</h2>
<p>Pytest supports several ways to run and select tests from the command-line or from a file (see below for reading arguments from file).</p>
<p><b>Run tests in a module</b></p> 
<pre>pytest test_mod.py
</pre>
<p><b>Run tests in a directory</b></p> 
<pre>pytest testing/
</pre>
<p><b>Run tests by keyword expressions</b></p> 
<pre>pytest -k 'MyClass and not method'
</pre>
<p>This will run tests which contain names that match the given <i>string expression</i> (case-insensitive), which can include Python operators that use filenames, class names and function names as variables. The example above will run <b>TestMyClass.test_something</b> but not <b>TestMyClass.test_method_simple</b>. Use <b>&quot;&quot;</b> instead of <b>''</b> in expression when running this on Windows</p>
<p><b>Run tests by collection arguments</b></p>
<p>Pass the module filename relative to the working directory, followed by specifiers like the class name and function name separated by <b>::</b> characters, and parameters from parameterization enclosed in <b>[]</b>.</p>
<p>To run a specific test within a module:</p> 
<pre>pytest tests/test_mod.py::test_func
</pre>
<p>To run all tests in a class:</p> 
<pre>pytest tests/test_mod.py::TestClass
</pre>
<p>Specifying a specific test method:</p> 
<pre>pytest tests/test_mod.py::TestClass::test_method
</pre>
<p>Specifying a specific parametrization of a test:</p> 
<pre>pytest tests/test_mod.py::test_func[x1,y2]
</pre>
<p><b>Run tests by marker expressions</b></p>
<p>To run all tests which are decorated with the <b>@pytest.mark.slow</b> decorator:</p> 
<pre>pytest -m slow
</pre>
<p>To run all tests which are decorated with the annotated <b>@pytest.mark.slow(phase=1)</b> decorator, with the <b>phase</b> keyword argument set to <b>1</b>:</p> 
<pre>pytest -m &quot;slow(phase=1)&quot;
</pre>
<p>For more information see marks.</p>
<p><b>Run tests from packages</b></p> 
<pre>pytest --pyargs pkg.testing
</pre>
<p>This will import <b>pkg.testing</b> and use its filesystem location to find and run tests from.</p>
<p><b>Read arguments from file</b></p>
<p>Added in version 8.2.</p>

<p>All of the above can be read from a file using the <b>@</b> prefix:</p> 
<pre>pytest @tests_to_run.txt
</pre>
<p>where <b>tests_to_run.txt</b> contains an entry per line, e.g.:</p> 
<pre>tests/test_file.py
tests/test_mod.py::test_func[x1,y2]
tests/test_mod.py::TestClass
-m slow
</pre>
<p>This file can also be generated using <b>pytest --collect-only -q</b> and modified as needed.</p> <h2>GETTING HELP ON VERSION, OPTION NAMES, ENVIRONMENT VARIABLES</h2> 
<pre>pytest --version   # shows where pytest was imported from
pytest --fixtures  # show available builtin function arguments
pytest -h | --help # show help on command line and config file options
</pre>
<h2>PROFILING TEST EXECUTION DURATION</h2>
<p>Changed in version 6.0.</p>

<p>To get a list of the slowest 10 test durations over 1.0s long:</p> 
<pre>pytest --durations=10 --durations-min=1.0
</pre>
<p>By default, pytest will not show test durations that are too small (&lt;0.005s) unless <b>-vv</b> is passed on the command-line.</p> <h2>MANAGING LOADING OF PLUGINS</h2> <h3>Early loading plugins</h3>
<p>You can early-load plugins (internal and external) explicitly in the command-line with the <b>-p</b> option:</p> 
<pre>pytest -p mypluginmodule
</pre>
<p>The option receives a <b>name</b> parameter, which can be:</p> <ul> <li>A full module dotted name, for example <b>myproject.plugins</b>. This dotted name must be importable.</li> <li>The entry-point name of a plugin. This is the name passed to <b>importlib</b> when the plugin is registered. For example to early-load the pytest-cov &lt;https://pypi.org/project/pytest-cov&gt; plugin you can use:</li>
</ul> 
<pre>pytest -p pytest_cov
</pre>
<h3>Disabling plugins</h3>
<p>To disable loading specific plugins at invocation time, use the <b>-p</b> option together with the prefix <b>no:</b>.</p>
<p>Example: to disable loading the plugin <b>doctest</b>, which is responsible for executing doctest tests from text files, invoke pytest like this:</p> 
<pre>pytest -p no:doctest
</pre>
<h2>OTHER WAYS OF CALLING PYTEST</h2> <h3>Calling pytest through <b>python</b> <b>-m</b> <b>pytest</b></h3>
<p>You can invoke testing through the Python interpreter from the command line:</p> 
<pre>python -m pytest [...]
</pre>
<p>This is almost equivalent to invoking the command line script <b>pytest [...]</b> directly, except that calling via <b>python</b> will also add the current directory to <b>sys.path</b>.</p> <h3>Calling pytest from Python code</h3>
<p>You can invoke <b>pytest</b> from Python code directly:</p> 
<pre>retcode = pytest.main()
</pre>
<p>this acts as if you would call &quot;pytest&quot; from the command line. It will not raise <b>SystemExit</b> &lt;https://docs.python.org/3/library/exceptions.html#SystemExit&gt; but return the exit code instead. If you don't pass it any arguments, <b>main</b> reads the arguments from the command line arguments of the process (<b>sys.argv</b> &lt;https://docs.python.org/3/library/sys.html#sys.argv&gt;), which may be undesirable. You can pass in options and arguments explicitly:</p> 
<pre>retcode = pytest.main([&quot;-x&quot;, &quot;mytestdir&quot;])
</pre>
<p>You can specify additional plugins to <b>pytest.main</b>:</p> 
<pre># content of myinvoke.py
import sys
import pytest
class MyPlugin:
    def pytest_sessionfinish(self):
        print(&quot;*** test run reporting finishing&quot;)
if __name__ == &quot;__main__&quot;:
    sys.exit(pytest.main([&quot;-qq&quot;], plugins=[MyPlugin()]))
</pre>
<p>Running it will show that <b>MyPlugin</b> was added and its hook was invoked:</p> 
<pre>$ python myinvoke.py
*** test run reporting finishing
</pre>
<p><b>Note:</b></p> <p>Calling <b>pytest.main()</b> will result in importing your tests and any modules that they import. Due to the caching mechanism of python's import system, making subsequent calls to <b>pytest.main()</b> from the same process will not reflect changes to those files between the calls. For this reason, making multiple calls to <b>pytest.main()</b> from the same process (in order to re-run tests, for example) is not recommended.</p><h2>Author</h2>
<p>holger krekel at merlinux eu</p> <h2>Copyright</h2>
<p>2015, holger krekel and pytest-dev team</p>
