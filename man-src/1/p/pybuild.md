---

title: "pybuild(1)"
name: "pybuild"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pybuild/"
description: "pybuild – invokes various build systems for requested Python versions in order to build modules and extensions"
---

<p>pybuild - invokes various build systems for requested Python versions in order to build modules and extensions</p> <h2>SYNOPSIS</h2>
<pre><code>pybuild [ACTION] [BUILD SYSTEM ARGUMENTS] [DIRECTORIES] [OPTIONS]</code></pre><h2>DEBHELPER COMMAND SEQUENCER INTEGRATION</h2> <ul> <li>build depend on <i>dh-python</i>,</li> <li>build depend on all supported Python interpreters, pybuild will use it to create a list of interpreters to build for. Recognized dependencies:</li>
</ul> <ul> <li><i>python3-all-dev</i> - for Python extensions that work with Python 3.X interpreters,</li> <li><i>python3-all-dbg</i> - as above, add this one if you're building -dbg packages,</li> <li><i>python3-all</i> - for Python modules that work with Python 3.X interpreters,</li> <li><i>python3-dev</i> - builds an extension for default Python 3.X interpreter (useful for private extensions, use python3-all-dev for public ones),</li> <li><i>python3</i> - as above, used if headers files are not needed to build private module,</li>
</ul>
<ul> <li>add <i>--buildsystem=pybuild</i> to dh's arguments in debian/rules,</li> <li>if more than one binary package is build: add debian/python3-foo.install files, or <i>export PYBUILD_NAME=modulename</i> (modulename will be used to guess binary package prefixes), or <i>export PYBUILD_DESTDIR</i> env. variables in debian/rules</li> <li>add <i>--with=python3</i> to dh's arguments in debian/rules (see proper helper's manpage for more details) or add <i>dh-sequence-python3</i> to Build-Depends</li>
</ul><p>debian/rules file example:</p> 
<pre>#! /usr/bin/make -f
export PYBUILD_NAME=foo
%:
       dh $@ --with python3 --buildsystem=pybuild
</pre>
<h2>OPTIONS</h2> <p>Most options can be set (in addition to command line) via environment variables. PyBuild will check:</p>
<ul> <li>PYBUILD_OPTION_VERSIONED_INTERPRETER (f.e. PYBUILD_CLEAN_ARGS_python3.2)</li> <li>PYBUILD_OPTION_INTERPRETER (f.e. PYBUILD_CONFIGURE_ARGS_python3-dbg)</li> <li>PYBUILD_OPTION (f.e. PYBUILD_INSTALL_ARGS)</li>
</ul>
<h3>optional arguments</h3> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>turn verbose mode on</dd> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>doesn't show external command's output</dd> 
<dt><b>-q<b></b></b><i><b>q</b>,<b></b></i><b><b> --really-quiet</b></b></dt> 
<dd>be quiet</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
<h3>ACTION</h3> <p>The default is to build, install and test the library using detected build system version by version. Selecting one of following actions, will invoke given action for all versions - one by one - which (contrary to the default action) in some build systems can overwrite previous results.</p> <dl> 
<dt><b>--detect</b></dt> 
<dd>return the name of detected build system</dd> 
<dt><b>--clean</b></dt> 
<dd>clean files using auto-detected build system specific methods</dd> 
<dt><b>--configure</b></dt> 
<dd>invoke configure step for all requested Python versions</dd> 
<dt><b>--build</b></dt> 
<dd>invoke build step for all requested Python versions</dd> 
<dt><b>--install</b></dt> 
<dd>invoke install step for all requested Python versions</dd> 
<dt><b>--test</b></dt> 
<dd>invoke tests for auto-detected build system</dd> 
<dt><b>--list-systems</b></dt> 
<dd>list available build systems and exit</dd> 
<dt><b>--print</b></dt> 
<dd>print pybuild's internal parameters</dd>
</dl>
<h3>TESTS</h3> <p>unittest's discover from standard library is used in test step by default. But if no tests are found, this is ignored. Use <i>--test-unittest</i> to require tests to be run.</p>
<dl> 
<dt><b>--test-nose</b></dt> 
<dd>use nose module in test step, remember to add python3-nose to Build-Depends.</dd> 
<dt><b>--test-nose2</b></dt> 
<dd>use nose2 module in test step, remember to add python3-nose2 to Build-Depends.</dd> 
<dt><b>--test-pytest</b></dt> 
<dd>use pytest module in test step, remember to add python3-pytest to Build-Depends.</dd> 
<dt><b>--test-tox</b></dt> 
<dd>use tox command in test step, remember to add tox to Build-Depends.</dd> 
<dt><b>--test-stestr</b></dt> 
<dd>use stestr command in test step, remember to add python3-stestr to Build-Depends.</dd> 
<dt><b>--test-unittest</b></dt> 
<dd>use unittest discover in the test step, requiring at least 1 test to be discovered.</dd> 
<dt><b>--test-custom</b></dt> 
<dd>use a custom command in the test step. The full test command is then specified with <i>--test-args</i> or by setting the <i>PYBUILD_TEST_ARGS</i> environment variable. Remember to add any needed packages to run the tests to Build-Depends.</dd>
</dl>
<h3>testfiles</h3> <p>Tests are invoked from within build directory to make sure newly built files are tested instead of source files. If test suite requires other files in this directory, you can list them in <i>debian/pybuild.testfiles</i> file (you can also use <i>debian/pybuild_pythonX.testfiles</i> or <i>debian/pybuild_pythonX.Y.testfiles</i>) and files listed there will be copied before test step and removed before install step. By default only <i>pyproject.toml</i> and <i>pytest.ini</i> files, and <i>test</i> and <i>tests</i> directories are copied to build directory. If <i>testfiles</i> are provided, it overrides these defaults, if still required they need to be explicitly specified.</p><p>By default, the test files are copied at the root of the build directory. You can optionally specify a destination as second argument in the <i>testfiles</i>. If the destination ends with a <i>/</i> it is treated as a target directory into which the file will be copied.</p>
<h3>BUILD SYSTEM ARGUMENTS</h3> <p>Additional arguments passed to the build system. --system=custom requires complete command in --foo-args parameters.</p> <dl> 
<dt><b>--before-clean</b><i> COMMAND</i></dt> 
<dd>invoked before the clean command</dd> 
<dt><b>--clean-args</b><i> ARGUMENTS</i></dt> 
<dd>arguments added to clean command generated by build system plugin</dd> 
<dt><b>--after-clean</b><i> COMMAND</i></dt> 
<dd>invoked after the clean command</dd> 
<dt><b>--before-configure</b><i> COMMAND</i></dt> 
<dd>invoked before the configure command</dd> 
<dt><b>--configure-args</b><i> ARGUMENTS</i></dt> 
<dd>arguments added to configure command generated by build system plugin</dd> 
<dt><b>--after-configure</b><i> COMMAND</i></dt> 
<dd>invoked after the configure command</dd> 
<dt><b>--before-build</b><i> COMMAND</i></dt> 
<dd>invoked before the build command</dd> 
<dt><b>--build-args</b><i> ARGUMENTS</i></dt> 
<dd>arguments added to build command generated by build system plugin</dd> 
<dt><b>--after-build</b><i> COMMAND</i></dt> 
<dd>invoked after the build command</dd> 
<dt><b>--before-install</b><i> COMMAND</i></dt> 
<dd>invoked before the install command</dd> 
<dt><b>--install-args</b><i> ARGUMENTS</i></dt> 
<dd>arguments added to install command generated by build system plugin</dd> 
<dt><b>--after-install</b><i> COMMAND</i></dt> 
<dd>invoked after the install command</dd> 
<dt><b>--before-test</b><i> COMMAND</i></dt> 
<dd>invoked before the test command</dd> 
<dt><b>--test-args</b><i> ARGUMENTS</i></dt> 
<dd>arguments added to test command generated by build system plugin</dd> 
<dt><b>--after-test</b><i> COMMAND</i></dt> 
<dd>invoked after the test command</dd>
</dl>
<h3>variables that can be used in <i>ARGUMENTS</i> and <i>COMMAND</i></h3> <ul> <li><i>{version}</i> will be replaced with current Python version, you can also use <i>{version.major}</i>, <i>{version.minor}</i>, etc.</li> <li><i>{interpreter}</i> will be replaced with current interpreter, you can also use <i>{interpreter.include_dir}</i></li> <li><i>{dir}</i> will be replaced with sources directory,</li> <li><i>{destdir}</i> will be replaced with destination directory,</li> <li><i>{home_dir}</i> will be replaced with temporary HOME directory, where plugins can keep their data (.pybuild/interpreter_version/ by default),</li> <li><i>{build_dir}</i> will be replaced with build directory</li> <li><i>{install_dir}</i> will be replaced with install directory.</li> <li><i>{package}</i> will be replaced with suggested package name, if --name (or PYBUILD_NAME) is set to <i>foo</i>, this variable will be replaced with <i>python3-foo</i>.</li>
</ul><h3>DIRECTORIES</h3> <dl> 
<dt><b>-d</b><i> DIR,<b></b></i><b><b> --dir</b></b><i><b> DIR</b></i></dt> 
<dd>set source files directory - base for other relative dirs [by default: current working directory]</dd> 
<dt><b>--dest-dir</b><i> DIR</i></dt> 
<dd>set destination directory [default: debian/tmp]</dd> 
<dt><b>--ext-dest-dir</b><i> DIR</i></dt> 
<dd>set destination directory for .so files</dd> 
<dt><b>--ext-pattern</b><i> PATTERN</i></dt> 
<dd>regular expression for files that should be moved if --ext-dest-dir is set [default: <i>.so(.[^/]*)?$</i>]</dd> 
<dt><b>--ext-sub-pattern</b><i> PATTERN</i></dt> 
<dd>regular expression for part of path/filename matched in --ext-pattern that should be removed or replaced with --ext-sub-repl</dd> 
<dt><b>--ext-sub-repl</b><i> PATTERN</i></dt> 
<dd>replacement for matches in --ext-sub-pattern</dd> 
<dt><b>--install-dir</b><i> DIR</i></dt> 
<dd>set installation directory [default: .../dist-packages]</dd> 
<dt><b>--name</b><i> NAME</i></dt> 
<dd>use this name to guess destination directories (<i>foo</i> changes the default <i>--dest-dir</i> setting <i>debian/python3-foo</i>). This name can also be used to keep multiple builds of unrelated python modules separate from each other. Run <i>pybuild</i> once with <i>--name</i> set to a different value, for each module, at each step of the build.</dd>
</dl>
<h3>variables that can be used in <i>DIR</i></h3> <ul> <li><i>{version}</i> will be replaced with current Python version,</li> <li><i>{interpreter}</i> will be replaced with selected interpreter.</li>
</ul><h3>LIMITATIONS</h3> <dl> 
<dt><b>-s</b><i> SYSTEM,<b></b></i><b><b> --system</b></b><i><b> SYSTEM</b></i></dt> 
<dd>select a build system [default: auto-detection]</dd> 
<dt><b>-p</b><i> VERSIONS,<b></b></i><b><b> --pyver</b></b><i><b> VERSIONS</b></i></dt> 
<dd>build for Python VERSIONS. This option can be used multiple times. Versions can be separated by space character. The default is all Python 3.X supported versions.</dd> 
<dt><b>-i</b><i> INTERPRETER,<b></b></i><b><b> --interpreter</b></b><i><b> INTERPRETER</b></i></dt> 
<dd>change interpreter [default: python{version}]</dd> 
<dt><b>--disable</b><i> ITEMS</i></dt> 
<dd>disable action, interpreter, version or any mix of them. Note that f.e. python3 and python3-dbg are two different interpreters, --disable test/python3 doesn't disable python3-dbg's tests.</dd> 
<dt><b>-j</b><i> NUM,<b></b></i><b><b> --parallel</b></b><i><b> NUM</b></i></dt> 
<dd>specify number of parallel jobs [default: 1]</dd>
</dl>
<h3>disable examples</h3> <ul> <li><i>--disable test/python3.9-dbg</i> - disables tests for python3.9-dbg</li> <li><i>--disable '3.8 3.9'</i> - disables all actions for version 3.8 and 3.9</li> <li><i>PYBUILD_DISABLE=python3.9</i> - disables all actions for Python 3.9</li> <li><i>PYBUILD_DISABLE_python3.3=test</i> - disables tests for Python 3.3</li> <li><i>PYBUILD_DISABLE=test/python3.3</i> - same as above</li> <li><i>PYBUILD_DISABLE=configure/python3 3.2</i> - disables configure action for all python3 interpreters, and all actions for version 3.2</li>
</ul><h3>PLUGINS</h3>
<p>pybuild supports multiple build system plugins. By default it is automatically selected. These systems are currently supported:</p> 
<pre>* distutils (most commonly used)
* cmake
* flit (deprecated)
* pyproject
* custom
</pre>
<h3>flit plugin</h3>
<p>The flit plugin is deprecated, please use the pyproject plugin instead.</p>
<p>The flit plugin can be used to build Debian packages based on PEP 517 metadata in <i>pyproject.toml</i> when flit is the upstream build system. These can be identified by the presence of a <i>build-backend = &quot;flit_core.buildapi&quot;</i> element in <i>pyproject.toml</i>. The flit plugin only supports python3. To use this plugin:</p> 
<pre>* build depend on `flit`, and
* add `export PYBUILD_SYSTEM=flit` to debian/rules to manually select
</pre>
<p>debian/rules file example:</p> 
<pre>#! /usr/bin/make -f
export PYBUILD_NAME=foo
export PYBUILD_SYSTEM=flit
%:
    dh $@ --with python3 --buildsystem=pybuild
</pre>
<h3>pyproject</h3>
<p>The pyproject plugin drives the new PEP-517 standard interface for building Python packages, upstream. This is configured via <i>pyproject.toml</i>. This plugin is expected to replace the distutils and flit plugins in the future. The entry points generated by the package are created during the build step (other plugins make the entry points during the install step); the entry points are available in PATH during the test step, permitting them to be called from tests.</p>
<p>To use this plugin:</p> <dl> 
<dt>•</dt> 
<dd>build depend on <i>pybuild-plugin-pyproject</i> as well as any build tools specified by upstream in <i>pyproject.toml</i>.</dd>
</dl><h2>ENVIRONMENT</h2>
<p>As described above in OPTIONS, pybuild can be configured by <i>PYBUILD_</i> prefixed environment variables.</p>
<p>Tests are skipped if <i>nocheck</i> is in the <i>DEB_BUILD_OPTIONS</i> or <i>DEB_BUILD_PROFILES</i> environment variables.</p>
<p><i>DESTDIR</i> provides a default a default value to the <i>--dest-dir</i> option.</p>
<p>Pybuild will export <i>http_proxy=http://127.0.0.1:9/</i>, <i>https_proxy=https://127.0.0.1:9/</i>, and <i>no_proxy=localhost</i> to hopefully block attempts by the package's build-system to access the Internet. If network access to a loopback interface is needed and blocked by this, export empty <i>http_proxy</i> and <i>https_proxy</i> variables before calling pybuild.</p>
<p>If not set, <i>LC_ALL</i>, <i>CCACHE_DIR</i>, <i>DEB_PYTHON_INSTALL_LAYOUT</i>, <i>_PYTHON_HOST_PLATFORM</i>, <i>_PYTHON_SYSCONFIGDATA_NAME</i>, will all be set to appropriate values, before calling the package's build script.</p> <h2>SEE ALSO</h2> <ul> <li><a href="/docs/linux/man/1-dh_python3/">dh_python3</a>(1)</li> <li>&lt;https://wiki.debian.org/Python/Pybuild&gt;</li> <li>&lt;http://deb.li/pybuild&gt; - most recent version of this document</li>
</ul><h2>Author</h2>
<p>Piotr Ożarowski, 2012-2019</p>
