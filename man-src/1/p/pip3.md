---

title: "pip3(1)"
name: "pip3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3/"
description: "pip3 – package manager for Python packages"
---

<p>pip3 – package manager for Python packages</p> <h2>SYNOPSIS</h2>
<pre><code>pip3 &lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>pip3 is the PyPA recommended package manager for Python packages</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help. <p>(environment variable: <b>PIP_HELP</b>)</p> </dd>
</dl><dl> 
<dt><b>--debug</b></dt> 
<dd>Let unhandled exceptions propagate outside the main subroutine, instead of logging them to stderr. <p>(environment variable: <b>PIP_DEBUG</b>)</p> </dd>
</dl><dl> 
<dt><b>--isolated</b></dt> 
<dd>Run pip in an isolated mode, ignoring environment variables and user configuration. <p>(environment variable: <b>PIP_ISOLATED</b>)</p> </dd>
</dl><dl> 
<dt><b>--require-virtualenv</b></dt> 
<dd>Allow pip to only run in a virtual environment; exit with an error otherwise. <p>(environment variable: <b>PIP_REQUIRE_VIRTUALENV</b>, <b>PIP_REQUIRE_VENV</b>)</p> </dd>
</dl><dl> 
<dt><b>--python &lt;python&gt;</b></dt> 
<dd>Run pip with the specified Python interpreter. <p>(environment variable: <b>PIP_PYTHON</b>)</p> </dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Give more output. Option is additive, and can be used up to 3 times. <p>(environment variable: <b>PIP_VERBOSE</b>)</p> </dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Show version and exit. <p>(environment variable: <b>PIP_VERSION</b>)</p> </dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Give less output. Option is additive, and can be used up to 3 times (corresponding to WARNING, ERROR, and CRITICAL logging levels). <p>(environment variable: <b>PIP_QUIET</b>)</p> </dd>
</dl><dl> 
<dt><b>--log &lt;path&gt;</b></dt> 
<dd>Path to a verbose appending log. <p>(environment variable: <b>PIP_LOG</b>, <b>PIP_LOG_FILE</b>, <b>PIP_LOCAL_LOG</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-input</b></dt> 
<dd>Disable prompting for input. <p>(environment variable: <b>PIP_NO_INPUT</b>)</p> </dd>
</dl><dl> 
<dt><b>--keyring-provider &lt;keyring_provider&gt;</b></dt> 
<dd>Enable the credential lookup via the keyring library if user input is allowed. Specify which mechanism to use [auto, disabled, import, subprocess]. (default: auto) <p>(environment variable: <b>PIP_KEYRING_PROVIDER</b>)</p> </dd>
</dl><dl> 
<dt><b>--proxy &lt;proxy&gt;</b></dt> 
<dd>Specify a proxy in the form scheme://[user:passwd@]proxy.server:port. <p>(environment variable: <b>PIP_PROXY</b>)</p> </dd>
</dl><dl> 
<dt><b>--retries &lt;retries&gt;</b></dt> 
<dd>Maximum attempts to establish a new HTTP connection. (default: 5) <p>(environment variable: <b>PIP_RETRIES</b>)</p> </dd>
</dl><dl> 
<dt><b>--timeout &lt;sec&gt;</b></dt> 
<dd>Set the socket timeout (default 15 seconds). <p>(environment variable: <b>PIP_TIMEOUT</b>, <b>PIP_DEFAULT_TIMEOUT</b>)</p> </dd>
</dl><dl> 
<dt><b>--exists-action &lt;action&gt;</b></dt> 
<dd>Default action when a path already exists: (s)witch, (i)gnore, (w)ipe, (b)ackup, (a)bort. <p>(environment variable: <b>PIP_EXISTS_ACTION</b>)</p> </dd>
</dl><dl> 
<dt><b>--trusted-host &lt;hostname&gt;</b></dt> 
<dd>Mark this host or host:port pair as trusted, even though it does not have valid or any HTTPS. <p>(environment variable: <b>PIP_TRUSTED_HOST</b>)</p> </dd>
</dl><dl> 
<dt><b>--cert &lt;path&gt;</b></dt> 
<dd>Path to PEM-encoded CA certificate bundle. If provided, overrides the default. See 'SSL Certificate Verification' in pip documentation for more information. <p>(environment variable: <b>PIP_CERT</b>)</p> </dd>
</dl><dl> 
<dt><b>--client-cert &lt;path&gt;</b></dt> 
<dd>Path to SSL client certificate, a single file containing the private key and the certificate in PEM format. <p>(environment variable: <b>PIP_CLIENT_CERT</b>)</p> </dd>
</dl><dl> 
<dt><b>--cache-dir &lt;dir&gt;</b></dt> 
<dd>Store the cache data in &lt;dir&gt;. <p>(environment variable: <b>PIP_CACHE_DIR</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-cache-dir</b></dt> 
<dd>Disable the cache. <p>(environment variable: <b>PIP_NO_CACHE_DIR</b>)</p> </dd>
</dl><dl> 
<dt><b>--disable-pip-version-check</b></dt> 
<dd>Don't periodically check PyPI to determine whether a new version of pip is available for download. Implied with --no-index. <p>(environment variable: <b>PIP_DISABLE_PIP_VERSION_CHECK</b>)</p> </dd>
</dl><dl> 
<dt><b>--no-color</b></dt> 
<dd>Suppress colored output. <p>(environment variable: <b>PIP_NO_COLOR</b>)</p> </dd>
</dl><dl> 
<dt><b>--use-feature &lt;feature&gt;</b></dt> 
<dd>Enable new functionality, that may be backward incompatible. <p>(environment variable: <b>PIP_USE_FEATURE</b>)</p> </dd>
</dl><dl> 
<dt><b>--use-deprecated &lt;feature&gt;</b></dt> 
<dd>Enable deprecated functionality, that will be removed in the future. <p>(environment variable: <b>PIP_USE_DEPRECATED</b>)</p> </dd>
</dl><dl> 
<dt><b>--resume-retries &lt;resume_retries&gt;</b></dt> 
<dd>Maximum attempts to resume or restart an incomplete download. (default: 5) <p>(environment variable: <b>PIP_RESUME_RETRIES</b>)</p> </dd>
</dl> <h2>COMMANDS</h2> <dl> 
<dt><b>pip3-install(1)</b></dt> 
<dd>Install packages.</dd> 
<dt><b>pip3-download(1)</b></dt> 
<dd>Download packages.</dd> 
<dt><b>pip3-uninstall(1)</b></dt> 
<dd>Uninstall packages.</dd> 
<dt><b>pip3-freeze(1)</b></dt> 
<dd>Output installed packages in requirements format.</dd> 
<dt><b>pip3-lock(1)</b></dt> 
<dd>Generate a lock file for requirements and their dependencies.</dd> 
<dt><b>pip3-list(1)</b></dt> 
<dd>List installed packages.</dd> 
<dt><b>pip3-show(1)</b></dt> 
<dd>Show information about installed packages.</dd> 
<dt><b>pip3-check(1)</b></dt> 
<dd>Verify installed packages have compatible dependencies.</dd> 
<dt><b>pip3-search(1)</b></dt> 
<dd>Search PyPI for packages.</dd> 
<dt><b>pip3-wheel(1)</b></dt> 
<dd>Build wheels from your requirements.</dd> 
<dt><b>pip3-hash(1)</b></dt> 
<dd>Compute hashes of package archives.</dd> 
<dt><b>pip3-help(1)</b></dt> 
<dd>Show help for pip commands.</dd>
</dl><h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
