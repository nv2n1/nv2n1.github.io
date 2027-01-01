---
title: "pip3-wheel(1)"
name: "pip3-wheel"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-wheel/"
description: "pip3-wheel – description of pip3 wheel command"
---

<p>pip3-wheel – description of pip3 wheel command</p> <h2>DESCRIPTION</h2>
<p>Build Wheel archives for your requirements and dependencies.</p>
<p>Wheel is a built-package format, and offers the advantage of not recompiling your software during every install. For more details, see the wheel docs: &lt;https://wheel.readthedocs.io/en/latest/&gt;</p>
<p>'pip wheel' uses the build system interface as described here: &lt;https://pip.pypa.io/en/stable/reference/build-system/&gt;</p>
 <h2>USAGE</h2> 
<pre>python -m pip wheel [options] &lt;requirement specifier&gt; ...
python -m pip wheel [options] -r &lt;requirements file&gt; ...
python -m pip wheel [options] [-e] &lt;vcs project url&gt; ...
python -m pip wheel [options] [-e] &lt;local project path&gt; ...
python -m pip wheel [options] &lt;archive url/path&gt; ...
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-w, --wheel-dir &lt;dir&gt;</b></dt> 
<dd>Build wheels into &lt;dir&gt;, where the default is the current working directory. <p>(environment variable: <b>PIP_WHEEL_DIR</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-build-isolation</b></dt> 
<dd>Disable isolation when building a modern source distribution. Build dependencies specified by PEP 518 must be already installed if this option is used. <p>(environment variable: <b>PIP_NO_BUILD_ISOLATION</b>)</p> </dd>
</dl><dl> 
<dt><b>--check-build-dependencies</b></dt> 
<dd>Check the build dependencies. <p>(environment variable: <b>PIP_CHECK_BUILD_DEPENDENCIES</b>)</p> </dd>
</dl><dl> 
<dt><b>-c, --constraint &lt;file&gt;</b></dt> 
<dd>Constrain versions using the given constraints file. This option can be used multiple times. <p>(environment variable: <b>PIP_CONSTRAINT</b>)</p> </dd>
</dl><dl> 
<dt><b>--build-constraint &lt;file&gt;</b></dt> 
<dd>Constrain build dependencies using the given constraints file. This option can be used multiple times. <p>(environment variable: <b>PIP_BUILD_CONSTRAINT</b>)</p> </dd>
</dl><dl> 
<dt><b>-e, --editable &lt;path/url&gt;</b></dt> 
<dd>Install a project in editable mode (i.e. setuptools &quot;develop mode&quot;) from a local project path or a VCS url. <p>(environment variable: <b>PIP_EDITABLE</b>)</p> </dd>
</dl><dl> 
<dt><b>-r, --requirement &lt;file&gt;</b></dt> 
<dd>Install from the given requirements file. The file or URL can be in pip's requirements.txt format, or pylock.toml format. pylock.toml support is experimental. This option can be used multiple times. <p>(environment variable: <b>PIP_REQUIREMENT</b>)</p> </dd>
</dl><dl> 
<dt><b>--requirements-from-script &lt;file&gt;</b></dt> 
<dd>Install dependencies of the given script file as defined by PEP 723 inline metadata. <p>(environment variable: <b>PIP_REQUIREMENTS_FROM_SCRIPT</b>)</p> </dd>
</dl><dl> 
<dt><b>--src &lt;dir&gt;</b></dt> 
<dd>Directory to check out editable projects into. The default in a virtualenv is &quot;&lt;venv path&gt;/src&quot;. The default for global installs is &quot;&lt;current dir&gt;/src&quot;. <p>(environment variable: <b>PIP_SRC</b>, <b>PIP_SOURCE</b>, <b>PIP_SOURCE_DIR</b>, <b>PIP_SOURCE_DIRECTORY</b>)</p> </dd>
</dl><dl> 
<dt><b>--ignore-requires-python</b></dt> 
<dd>Ignore the Requires-Python information. <p>(environment variable: <b>PIP_IGNORE_REQUIRES_PYTHON</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-deps</b></dt> 
<dd>Don't install package dependencies. <p>(environment variable: <b>PIP_NO_DEPS</b>, <b>PIP_NO_DEPENDENCIES</b>)</p> </dd>
</dl><dl> 
<dt><b>--progress-bar &lt;progress_bar&gt;</b></dt> 
<dd>Specify whether the progress bar should be used. In 'auto' mode, --quiet will suppress all progress bars. [auto, on, off, raw] (default: auto) <p>(environment variable: <b>PIP_PROGRESS_BAR</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-verify</b></dt> 
<dd>Don't verify if built wheel is valid. <p>(environment variable: <b>PIP_NO_VERIFY</b>)</p> </dd>
</dl><dl> 
<dt><b>-C, --config-settings &lt;settings&gt;</b></dt> 
<dd>Configuration settings to be passed to the build backend. Settings take the form KEY=VALUE. Use multiple --config-settings options to pass multiple keys to the backend. <p>(environment variable: <b>PIP_CONFIG_SETTINGS</b>)</p> </dd>
</dl><dl> 
<dt><b>--require-hashes</b></dt> 
<dd>Require a hash to check each requirement against, for repeatable installs. This option is implied when any package in a requirements file has a --hash option. <p>(environment variable: <b>PIP_REQUIRE_HASHES</b>)</p> </dd>
</dl><dl> 
<dt><b>--group &lt;[path:]group&gt;</b></dt> 
<dd>Install a named dependency-group from a &quot;pyproject.toml&quot; file. If a path is given, the name of the file must be &quot;pyproject.toml&quot;. Defaults to using &quot;pyproject.toml&quot; in the current directory. <p>(environment variable: <b>PIP_GROUP</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-clean</b></dt> 
<dd>Don't clean up build directories. <p>(environment variable: <b>PIP_NO_CLEAN</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
