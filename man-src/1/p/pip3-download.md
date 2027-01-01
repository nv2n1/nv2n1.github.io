---
title: "pip3-download(1)"
name: "pip3-download"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-download/"
description: "pip3-download – description of pip3 download command"
---

<p>pip3-download – description of pip3 download command</p> <h2>DESCRIPTION</h2>
<p>Download packages from:</p> <ul> <li>PyPI (and other indexes) using requirement specifiers.</li> <li>VCS project urls.</li> <li>Local project directories.</li> <li>Local or remote source archives.</li>
</ul><p>pip also supports downloading from &quot;requirements files&quot;, which provide an easy way to specify a whole environment to be downloaded.</p>
 <h2>USAGE</h2> 
<pre>python -m pip download [options] &lt;requirement specifier&gt; [package-index-options] ...
python -m pip download [options] -r &lt;requirements file&gt; [package-index-options] ...
python -m pip download [options] &lt;vcs project url&gt; ...
python -m pip download [options] &lt;local project path&gt; ...
python -m pip download [options] &lt;archive url/path&gt; ...
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-c, --constraint &lt;file&gt;</b></dt> 
<dd>Constrain versions using the given constraints file. This option can be used multiple times. <p>(environment variable: <b>PIP_CONSTRAINT</b>)</p> </dd>
</dl><dl> 
<dt><b>--build-constraint &lt;file&gt;</b></dt> 
<dd>Constrain build dependencies using the given constraints file. This option can be used multiple times. <p>(environment variable: <b>PIP_BUILD_CONSTRAINT</b>)</p> </dd>
</dl><dl> 
<dt><b>-r, --requirement &lt;file&gt;</b></dt> 
<dd>Install from the given requirements file. The file or URL can be in pip's requirements.txt format, or pylock.toml format. pylock.toml support is experimental. This option can be used multiple times. <p>(environment variable: <b>PIP_REQUIREMENT</b>)</p> </dd>
</dl><dl> 
<dt><b>--requirements-from-script &lt;file&gt;</b></dt> 
<dd>Install dependencies of the given script file as defined by PEP 723 inline metadata. <p>(environment variable: <b>PIP_REQUIREMENTS_FROM_SCRIPT</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-deps</b></dt> 
<dd>Don't install package dependencies. <p>(environment variable: <b>PIP_NO_DEPS</b>, <b>PIP_NO_DEPENDENCIES</b>)</p> </dd>
</dl><dl> 
<dt><b>--src &lt;dir&gt;</b></dt> 
<dd>Directory to check out editable projects into. The default in a virtualenv is &quot;&lt;venv path&gt;/src&quot;. The default for global installs is &quot;&lt;current dir&gt;/src&quot;. <p>(environment variable: <b>PIP_SRC</b>, <b>PIP_SOURCE</b>, <b>PIP_SOURCE_DIR</b>, <b>PIP_SOURCE_DIRECTORY</b>)</p> </dd>
</dl><dl> 
<dt><b>--require-hashes</b></dt> 
<dd>Require a hash to check each requirement against, for repeatable installs. This option is implied when any package in a requirements file has a --hash option. <p>(environment variable: <b>PIP_REQUIRE_HASHES</b>)</p> </dd>
</dl><dl> 
<dt><b>--progress-bar &lt;progress_bar&gt;</b></dt> 
<dd>Specify whether the progress bar should be used. In 'auto' mode, --quiet will suppress all progress bars. [auto, on, off, raw] (default: auto) <p>(environment variable: <b>PIP_PROGRESS_BAR</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-build-isolation</b></dt> 
<dd>Disable isolation when building a modern source distribution. Build dependencies specified by PEP 518 must be already installed if this option is used. <p>(environment variable: <b>PIP_NO_BUILD_ISOLATION</b>)</p> </dd>
</dl><dl> 
<dt><b>--check-build-dependencies</b></dt> 
<dd>Check the build dependencies. <p>(environment variable: <b>PIP_CHECK_BUILD_DEPENDENCIES</b>)</p> </dd>
</dl><dl> 
<dt><b>--ignore-requires-python</b></dt> 
<dd>Ignore the Requires-Python information. <p>(environment variable: <b>PIP_IGNORE_REQUIRES_PYTHON</b>)</p> </dd>
</dl><dl> 
<dt><b>-d, --dest &lt;dir&gt;</b></dt> 
<dd>Download packages into &lt;dir&gt;. <p>(environment variable: <b>PIP_DEST</b>, <b>PIP_DESTINATION_DIR</b>, <b>PIP_DESTINATION_DIRECTORY</b>)</p> </dd>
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
<dt><b>--group &lt;[path:]group&gt;</b></dt> 
<dd>Install a named dependency-group from a &quot;pyproject.toml&quot; file. If a path is given, the name of the file must be &quot;pyproject.toml&quot;. Defaults to using &quot;pyproject.toml&quot; in the current directory. <p>(environment variable: <b>PIP_GROUP</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-clean</b></dt> 
<dd>Don't clean up build directories. <p>(environment variable: <b>PIP_NO_CLEAN</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
