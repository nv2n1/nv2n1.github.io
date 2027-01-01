---
title: "pip3-install(1)"
name: "pip3-install"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-install/"
description: "pip3-install – description of pip3 install command"
---

<p>pip3-install – description of pip3 install command</p> <h2>DESCRIPTION</h2>
<p>Install packages from:</p> <ul> <li>PyPI (and other indexes) using requirement specifiers.</li> <li>VCS project urls.</li> <li>Local project directories.</li> <li>Local or remote source archives.</li>
</ul><p>pip also supports installing from &quot;requirements files&quot;, which provide an easy way to specify a whole environment to be installed.</p>
 <h2>USAGE</h2> 
<pre>python -m pip install [options] &lt;requirement specifier&gt; [package-index-options] ...
python -m pip install [options] -r &lt;requirements file&gt; [package-index-options] ...
python -m pip install [options] [-e] &lt;vcs project url&gt; ...
python -m pip install [options] [-e] &lt;local project path&gt; ...
python -m pip install [options] &lt;archive url/path&gt; ...
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-r, --requirement &lt;file&gt;</b></dt> 
<dd>Install from the given requirements file. The file or URL can be in pip's requirements.txt format, or pylock.toml format. pylock.toml support is experimental. This option can be used multiple times. <p>(environment variable: <b>PIP_REQUIREMENT</b>)</p> </dd>
</dl><dl> 
<dt><b>-c, --constraint &lt;file&gt;</b></dt> 
<dd>Constrain versions using the given constraints file. This option can be used multiple times. <p>(environment variable: <b>PIP_CONSTRAINT</b>)</p> </dd>
</dl><dl> 
<dt><b>--build-constraint &lt;file&gt;</b></dt> 
<dd>Constrain build dependencies using the given constraints file. This option can be used multiple times. <p>(environment variable: <b>PIP_BUILD_CONSTRAINT</b>)</p> </dd>
</dl><dl> 
<dt><b>--requirements-from-script &lt;file&gt;</b></dt> 
<dd>Install dependencies of the given script file as defined by PEP 723 inline metadata. <p>(environment variable: <b>PIP_REQUIREMENTS_FROM_SCRIPT</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-deps</b></dt> 
<dd>Don't install package dependencies. <p>(environment variable: <b>PIP_NO_DEPS</b>, <b>PIP_NO_DEPENDENCIES</b>)</p> </dd>
</dl><dl> 
<dt><b>-e, --editable &lt;path/url&gt;</b></dt> 
<dd>Install a project in editable mode (i.e. setuptools &quot;develop mode&quot;) from a local project path or a VCS url. <p>(environment variable: <b>PIP_EDITABLE</b>)</p> </dd>
</dl><dl> 
<dt><b>--dry-run</b></dt> 
<dd>Don't actually install anything, just print what would be. Can be used in combination with --ignore-installed to 'resolve' the requirements. <p>(environment variable: <b>PIP_DRY_RUN</b>)</p> </dd>
</dl><dl> 
<dt><b>-t, --target &lt;dir&gt;</b></dt> 
<dd>Install packages into &lt;dir&gt;. By default this will not replace existing files/folders in &lt;dir&gt;. Use --upgrade to replace existing packages in &lt;dir&gt; with new versions. <p>(environment variable: <b>PIP_TARGET</b>)</p> </dd>
</dl><dl> 
<dt><b>--platform &lt;platform&gt;</b></dt> 
<dd>Only use wheels compatible with &lt;platform&gt;. Defaults to the platform of the running system. Use this option multiple times to specify multiple platforms supported by the target interpreter. <p>(environment variable: <b>PIP_PLATFORM</b>)</p> </dd>
</dl><dl> 
<dt><b>--python-version &lt;python_version&gt;</b></dt> 
<dd>The Python interpreter version to use for wheel and &quot;Requires-Python&quot; compatibility checks. Defaults to a version derived from the running interpreter. The version can be specified using up to three dot-separated integers (e.g. &quot;3&quot; for 3.0.0, &quot;3.7&quot; for 3.7.0, or &quot;3.7.3&quot;). A major-minor version can also be given as a string without dots (e.g. &quot;37&quot; for 3.7.0). <p>(environment variable: <b>PIP_PYTHON_VERSION</b>)</p> </dd>
</dl><dl> 
<dt><b>--implementation &lt;implementation&gt;</b></dt> 
<dd>Only use wheels compatible with Python implementation &lt;implementation&gt;, e.g. 'pp', 'jy', 'cp', or 'ip'. If not specified, then the current interpreter implementation is used. Use 'py' to force implementation-agnostic wheels. <p>(environment variable: <b>PIP_IMPLEMENTATION</b>)</p> </dd>
</dl><dl> 
<dt><b>--abi &lt;abi&gt;</b></dt> 
<dd>Only use wheels compatible with Python abi &lt;abi&gt;, e.g. 'pypy_41'. If not specified, then the current interpreter abi tag is used. Use this option multiple times to specify multiple abis supported by the target interpreter. Generally you will need to specify --implementation, --platform, and --python-version when using this option. <p>(environment variable: <b>PIP_ABI</b>)</p> </dd>
</dl><dl> 
<dt><b>--user</b></dt> 
<dd>Install to the Python user install directory for your platform. Typically ~/.local/, or %APPDATA%Python on Windows. (See the Python documentation for site.USER_BASE for full details.) <p>(environment variable: <b>PIP_USER</b>)</p> </dd>
</dl><dl> 
<dt><b>--root &lt;dir&gt;</b></dt> 
<dd>Install everything relative to this alternate root directory. <p>(environment variable: <b>PIP_ROOT</b>)</p> </dd>
</dl><dl> 
<dt><b>--prefix &lt;dir&gt;</b></dt> 
<dd>Installation prefix where lib, bin and other top-level folders are placed. Note that the resulting installation may contain scripts and other resources which reference the Python interpreter of pip, and not that of <b>--prefix</b>. See also the <b>--python</b> option if the intention is to install packages into another (possibly pip-free) environment. <p>(environment variable: <b>PIP_PREFIX</b>)</p> </dd>
</dl><dl> 
<dt><b>--src &lt;dir&gt;</b></dt> 
<dd>Directory to check out editable projects into. The default in a virtualenv is &quot;&lt;venv path&gt;/src&quot;. The default for global installs is &quot;&lt;current dir&gt;/src&quot;. <p>(environment variable: <b>PIP_SRC</b>, <b>PIP_SOURCE</b>, <b>PIP_SOURCE_DIR</b>, <b>PIP_SOURCE_DIRECTORY</b>)</p> </dd>
</dl><dl> 
<dt><b>-U, --upgrade</b></dt> 
<dd>Upgrade all specified packages to the newest available version. The handling of dependencies depends on the upgrade-strategy used. <p>(environment variable: <b>PIP_UPGRADE</b>)</p> </dd>
</dl><dl> 
<dt><b>--upgrade-strategy &lt;upgrade_strategy&gt;</b></dt> 
<dd>Determines how dependency upgrading should be handled [default: only-if-needed]. &quot;eager&quot; - dependencies are upgraded regardless of whether the currently installed version satisfies the requirements of the upgraded package(s). &quot;only-if-needed&quot; - are upgraded only when they do not satisfy the requirements of the upgraded package(s). <p>(environment variable: <b>PIP_UPGRADE_STRATEGY</b>)</p> </dd>
</dl><dl> 
<dt><b>--force-reinstall</b></dt> 
<dd>Reinstall all packages even if they are already up-to-date. <p>(environment variable: <b>PIP_FORCE_REINSTALL</b>)</p> </dd>
</dl><dl> 
<dt><b>-I, --ignore-installed</b></dt> 
<dd>Ignore the installed packages, overwriting them. This can break your system if the existing package is of a different version or was installed with a different package manager! <p>(environment variable: <b>PIP_IGNORE_INSTALLED</b>)</p> </dd>
</dl><dl> 
<dt><b>--ignore-requires-python</b></dt> 
<dd>Ignore the Requires-Python information. <p>(environment variable: <b>PIP_IGNORE_REQUIRES_PYTHON</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-build-isolation</b></dt> 
<dd>Disable isolation when building a modern source distribution. Build dependencies specified by PEP 518 must be already installed if this option is used. <p>(environment variable: <b>PIP_NO_BUILD_ISOLATION</b>)</p> </dd>
</dl><dl> 
<dt><b>--check-build-dependencies</b></dt> 
<dd>Check the build dependencies. <p>(environment variable: <b>PIP_CHECK_BUILD_DEPENDENCIES</b>)</p> </dd>
</dl><dl> 
<dt><b>--break-system-packages</b></dt> 
<dd>Allow pip to modify an EXTERNALLY-MANAGED Python installation <p>(environment variable: <b>PIP_BREAK_SYSTEM_PACKAGES</b>)</p> </dd>
</dl><dl> 
<dt><b>-C, --config-settings &lt;settings&gt;</b></dt> 
<dd>Configuration settings to be passed to the build backend. Settings take the form KEY=VALUE. Use multiple --config-settings options to pass multiple keys to the backend. <p>(environment variable: <b>PIP_CONFIG_SETTINGS</b>)</p> </dd>
</dl><dl> 
<dt><b>--compile</b></dt> 
<dd>Compile Python source files to bytecode <p>(environment variable: <b>PIP_COMPILE</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-compile</b></dt> 
<dd>Do not compile Python source files to bytecode <p>(environment variable: <b>PIP_NO_COMPILE</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-warn-script-location</b></dt> 
<dd>Do not warn when installing scripts outside PATH <p>(environment variable: <b>PIP_NO_WARN_SCRIPT_LOCATION</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-warn-conflicts</b></dt> 
<dd>Do not warn about broken dependencies <p>(environment variable: <b>PIP_NO_WARN_CONFLICTS</b>)</p> </dd>
</dl><dl> 
<dt><b>--require-hashes</b></dt> 
<dd>Require a hash to check each requirement against, for repeatable installs. This option is implied when any package in a requirements file has a --hash option. <p>(environment variable: <b>PIP_REQUIRE_HASHES</b>)</p> </dd>
</dl><dl> 
<dt><b>--progress-bar &lt;progress_bar&gt;</b></dt> 
<dd>Specify whether the progress bar should be used. In 'auto' mode, --quiet will suppress all progress bars. [auto, on, off, raw] (default: auto) <p>(environment variable: <b>PIP_PROGRESS_BAR</b>)</p> </dd>
</dl><dl> 
<dt><b>--root-user-action &lt;root_user_action&gt;</b></dt> 
<dd>Action if pip is run as a root user [warn, ignore] (default: warn) <p>(environment variable: <b>PIP_ROOT_USER_ACTION</b>)</p> </dd>
</dl><dl> 
<dt><b>--report &lt;file&gt;</b></dt> 
<dd>Generate a JSON file describing what pip did to install the provided requirements. Can be used in combination with --dry-run and --ignore-installed to 'resolve' the requirements. When - is used as file name it writes to stdout. When writing to stdout, please combine with the --quiet option to avoid mixing pip logging output with JSON output. <p>(environment variable: <b>PIP_REPORT</b>)</p> </dd>
</dl><dl> 
<dt><b>--group &lt;[path:]group&gt;</b></dt> 
<dd>Install a named dependency-group from a &quot;pyproject.toml&quot; file. If a path is given, the name of the file must be &quot;pyproject.toml&quot;. Defaults to using &quot;pyproject.toml&quot; in the current directory. <p>(environment variable: <b>PIP_GROUP</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-clean</b></dt> 
<dd>Don't clean up build directories. <p>(environment variable: <b>PIP_NO_CLEAN</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
