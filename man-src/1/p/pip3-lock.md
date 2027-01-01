---
title: "pip3-lock(1)"
name: "pip3-lock"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-lock/"
description: "pip3-lock – description of pip3 lock command"
---

<p>pip3-lock – description of pip3 lock command</p> <h2>DESCRIPTION</h2>
<p>EXPERIMENTAL - Lock packages and their dependencies from:</p> <ul> <li>PyPI (and other indexes) using requirement specifiers.</li> <li>VCS project urls.</li> <li>Local project directories.</li> <li>Local or remote source archives.</li>
</ul><p>pip also supports locking from &quot;requirements files&quot;, which provide an easy way to specify a whole environment to be installed.</p>
<p>The generated lock file is only guaranteed to be valid for the current python version and platform.</p>
 <h2>USAGE</h2> 
<pre>python -m pip lock [options] [-e] &lt;local project path&gt; ...
python -m pip lock [options] &lt;requirement specifier&gt; [package-index-options] ...
python -m pip lock [options] -r &lt;requirements file&gt; [package-index-options] ...
python -m pip lock [options] &lt;archive url/path&gt; ...
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-o, --output &lt;path&gt;</b></dt> 
<dd>Lock file name (default=pylock.toml). Use - for stdout. <p>(environment variable: <b>PIP_OUTPUT</b>)</p> </dd>
</dl><dl> 
<dt><b>-r, --requirement &lt;file&gt;</b></dt> 
<dd>Install from the given requirements file. The file or URL can be in pip's requirements.txt format, or pylock.toml format. pylock.toml support is experimental. This option can be used multiple times. <p>(environment variable: <b>PIP_REQUIREMENT</b>)</p> </dd>
</dl><dl> 
<dt><b>--requirements-from-script &lt;file&gt;</b></dt> 
<dd>Install dependencies of the given script file as defined by PEP 723 inline metadata. <p>(environment variable: <b>PIP_REQUIREMENTS_FROM_SCRIPT</b>)</p> </dd>
</dl><dl> 
<dt><b>-c, --constraint &lt;file&gt;</b></dt> 
<dd>Constrain versions using the given constraints file. This option can be used multiple times. <p>(environment variable: <b>PIP_CONSTRAINT</b>)</p> </dd>
</dl><dl> 
<dt><b>--build-constraint &lt;file&gt;</b></dt> 
<dd>Constrain build dependencies using the given constraints file. This option can be used multiple times. <p>(environment variable: <b>PIP_BUILD_CONSTRAINT</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-deps</b></dt> 
<dd>Don't install package dependencies. <p>(environment variable: <b>PIP_NO_DEPS</b>, <b>PIP_NO_DEPENDENCIES</b>)</p> </dd>
</dl><dl> 
<dt><b>-e, --editable &lt;path/url&gt;</b></dt> 
<dd>Install a project in editable mode (i.e. setuptools &quot;develop mode&quot;) from a local project path or a VCS url. <p>(environment variable: <b>PIP_EDITABLE</b>)</p> </dd>
</dl><dl> 
<dt><b>--src &lt;dir&gt;</b></dt> 
<dd>Directory to check out editable projects into. The default in a virtualenv is &quot;&lt;venv path&gt;/src&quot;. The default for global installs is &quot;&lt;current dir&gt;/src&quot;. <p>(environment variable: <b>PIP_SRC</b>, <b>PIP_SOURCE</b>, <b>PIP_SOURCE_DIR</b>, <b>PIP_SOURCE_DIRECTORY</b>)</p> </dd>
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
<dt><b>-C, --config-settings &lt;settings&gt;</b></dt> 
<dd>Configuration settings to be passed to the build backend. Settings take the form KEY=VALUE. Use multiple --config-settings options to pass multiple keys to the backend. <p>(environment variable: <b>PIP_CONFIG_SETTINGS</b>)</p> </dd>
</dl><dl> 
<dt><b>--require-hashes</b></dt> 
<dd>Require a hash to check each requirement against, for repeatable installs. This option is implied when any package in a requirements file has a --hash option. <p>(environment variable: <b>PIP_REQUIRE_HASHES</b>)</p> </dd>
</dl><dl> 
<dt><b>--progress-bar &lt;progress_bar&gt;</b></dt> 
<dd>Specify whether the progress bar should be used. In 'auto' mode, --quiet will suppress all progress bars. [auto, on, off, raw] (default: auto) <p>(environment variable: <b>PIP_PROGRESS_BAR</b>)</p> </dd>
</dl><dl> 
<dt><b>--group &lt;[path:]group&gt;</b></dt> 
<dd>Install a named dependency-group from a &quot;pyproject.toml&quot; file. If a path is given, the name of the file must be &quot;pyproject.toml&quot;. Defaults to using &quot;pyproject.toml&quot; in the current directory. <p>(environment variable: <b>PIP_GROUP</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-clean</b></dt> 
<dd>Don't clean up build directories. <p>(environment variable: <b>PIP_NO_CLEAN</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
