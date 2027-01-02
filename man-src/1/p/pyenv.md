---
title: "pyenv(1)"
name: "pyenv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyenv/"
description: "pyenv – Simple Python version management"
---

<p>pyenv – Simple Python version management</p> <h2>SYNOPSIS</h2>
<pre><code>pyenv &lt;command&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>pyenv lets you easily switch between multiple versions of Python. It's simple, unobtrusive, and follows the UNIX tradition of single-purpose tools that do one thing well.</p>
<p> <br/> To start using pyenv</p>
<dl> 
<dt>1.</dt> 
<dd><b>Append</b> the following to <b>$HOME/.bashrc</b></dd>
</dl>
 <pre>if command -v pyenv 1&gt;/dev/null 2&gt;&amp;1; then
    export PYENV_ROOT=&quot;$HOME/.pyenv&quot;
    eval &quot;$(pyenv init - --no-rehash bash)&quot;
fi</pre> <p>Appending this line enables shims. Please make sure this line is placed toward the end of the shell configuration file since it manipulates <b>PATH</b> during the initialization.</p>
<dl> 
<dt><b>Debian note:</b></dt> 
<dd>Modify only your <b>~/.bashrc</b> file instead of creating <br/> <b>~/.bash_profile</b>  </dd> 
<dt><b>Binaries on Debian division</b></dt> 

</dl>
<p>The <b>pyenv-runtime</b> package provides a minimal subset of the full <b>pyenv</b> functionality, suitable for shared environments (e.g., HPC clusters with</p>
<p>NFS-mounted home directories). Unlike the full <b>pyenv</b> package, <b>pyenv-runtime</b> does not support version installation or management</p>
<p>commands (like <b>install</b>, <b>uninstall</b>, <b>global</b>, or <b>local</b>), which are intended for use only on management hosts.</p>

<pre>The following <b>pyenv</b> subcommands are supported in <b>pyenv-runtime</b>:
<b>commands</b>
<b>exec</b>
<b>help</b>
<b>hooks</b>
<b>init</b>
<b>latest</b>
<b>prefix</b>
<b>rehash</b>
<b>shims</b>
<b>version</b>
<b>version-file</b>
<b>version-name</b>
<b>version-origin</b>
<b>versions</b>
<b>whence</b>
<b>which</b></pre><p>These commands correspond directly to the wrappers installed under <b>/usr/lib/pyenv/libexec/</b> and are sufficient to use Python versions already present in the shared <b>$(pyenv root)/versions</b> directory.</p>
<p><b>Zsh note</b>: Modify your <b>~/.zshrc</b> file instead of <b>~/.bashrc</b></p><p><b>Warning</b>: If you configured your system so that <b>BASH_ENV</b> variable points to <b>.bashrc</b>. You should almost certainly put the above mentioned line into <b>.bash_profile</b>, and <b>not</b> into <b>.bashrc</b>. Otherwise you may observe strange behaviour, such as <b>pyenv</b> getting into an infinite loop. See #264 <a href="https://github.com/pyenv/pyenv/issues/264">https://github.com/pyenv/pyenv/issues/264</a> for details.</p> <dl> 
<dt>2.</dt> 
<dd><b>Restart your shell so the path changes take effect.</b> You can now begin using pyenv.</dd>
</dl>

<p>exec &quot;$SHELL&quot;</p>
<dl> 
<dt>3.</dt> 
<dd><b>Install Python versions into </b><b>$(pyenv root)/versions</b>. For example, to download and install Python 3.6.12, run:</dd>
</dl>

<p><b>pyenv install 3.6.12</b></p>
<p><b>NOTE:</b> If you need to pass configure option to build, please use <b>CONFIGURE_OPTS</b> environment variable. If you are having trouble installing a python version, please visit the wiki page about Common Build Problems <a href="https://github.com/pyenv/pyenv/wiki/Common-build-problems">https://github.com/pyenv/pyenv/wiki/Common-build-problems</a></p>
<p><b>Proxy note</b>: If you use a proxy, export <b>HTTP_PROXY</b> and <b>HTTPS_PROXY</b> environment variables.</p> <h3>Stop using pyenv</h3>
<p>The simplicity of pyenv makes it easy to temporarily disable it, or uninstall from the system. To <b>disable</b> pyenv managing your Python versions, simply remove the <b>pyenv init</b> line from your shell startup configuration. This will remove pyenv shims directory from PATH, and future invocations like <b>python</b> will execute the system Python version, as before pyenv.</p>
<dl> 
 

</dl>
<p><b>pyenv</b> will still be accessible on the command line, but your Python apps won't be affected by version switching.</p>
<dl> 
 

</dl> <h2>COMMAND LINE OPTIONS</h2>
<p>Like <b>git</b>, the <b>pyenv</b> command delegates to subcommands based on its first argument.</p> <h3>Some useful pyenv commands are:</h3>
<dl> 
<dt><b>commands</b></dt> 
<dd>List all available pyenv commands</dd> 
<dt><b>exec</b></dt> 
<dd>Run an executable with the selected Python version</dd> 
<dt><b>global</b></dt> 
<dd>Set or show the global Python version(s)</dd> 
<dt><b>help</b></dt> 
<dd>Display help for a command</dd> 
<dt><b>hooks</b></dt> 
<dd>List hook scripts for a given pyenv command</dd> 
<dt><b>init</b></dt> 
<dd>Configure the shell environment for pyenv</dd> 
<dt><b>install</b></dt> 
<dd>Install a Python version using python-build</dd> 
<dt><b>local</b></dt> 
<dd>Set or show the local application-specific Python version(s)</dd> 
<dt><b>prefix</b></dt> 
<dd>Display prefix for a Python version</dd> 
<dt><b>rehash</b></dt> 
<dd>Rehash pyenv shims (run this after installing executables)</dd> 
<dt><b>root</b></dt> 
<dd>Display the root directory where versions and shims are kept</dd> 
<dt><b>shell</b></dt> 
<dd>Set or show the shell-specific Python version</dd> 
<dt><b>shims</b></dt> 
<dd>List existing pyenv shims</dd> 
<dt><b>uninstall</b></dt> 
<dd>Uninstall Python versions</dd> 
<dt><b>version</b></dt> 
<dd>Show the current Python version(s) and its origin</dd> 
<dt><b>version-file</b></dt> 
<dd>Detect the file that sets the current pyenv version</dd> 
<dt><b>version-name</b></dt> 
<dd>Show the current Python version</dd> 
<dt><b>version-origin</b></dt> 
<dd>Explain how the current Python version is set</dd> 
<dt><b>versions</b></dt> 
<dd>List all Python versions available to pyenv</dd> 
<dt><b>whence</b></dt> 
<dd>List all Python versions that contain the given executable</dd> 
<dt><b>which</b></dt> 
<dd>Display the full path to an executable</dd>
</dl>
<p>See `pyenv help &lt;command&gt;' for information on a specific command. For full documentation, see <b>COMMAND REFERENCE</b> section</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>COMPARISON</h2>
<p><b>pyenv does...</b></p>
<ul> <li>Let you <b>change the global Python version</b> on a per-user basis.</li> <li>Provide support for <b>per-project Python versions</b>.</li> <li>Allow you to <b>override the Python version</b> with an environment variable.</li> <li>Search commands from <b>multiple versions of Python at a time</b>. This may be helpful to test across Python versions with tox</li>
</ul>
<dl> 
 

</dl>
<p><b>In contrast with pythonbrew and pythonz, pyenv does not...</b></p>
<ul> <li><b>Depend on Python itself.</b> pyenv was made from pure shell scripts. There is no bootstrap problem of Python.</li> <li><b>Need to be loaded into your shell.</b> Instead, pyenv's shim approach works by adding a directory to your <b>$PATH</b>.</li> <li><b>Manage virtualenv.</b> Of course, you can create virtualenv yourself, or pyenv-virtualenv to automate the process.</li>
</ul> <h2>How It Works</h2>
<p>At a high level, pyenv intercepts Python commands using shim executables injected into your <b>PATH</b>, determines which Python version has been specified by your application, and passes your commands along to the correct Python installation.</p> <h3>Understanding PATH</h3>
<p>When you run a command like <b>python</b> or <b>pip</b>, your operating system searches through a list of directories to find an executable file with that name. This list of directories lives in an environment variable called <b>PATH</b>, with each directory in the list separated by a colon:</p>
<dl> 
 
<dd> <pre>/usr/local/bin:/usr/bin:/bin</pre> </dd> 
 

</dl>
<p>Directories in <b>PATH</b> are searched from left to right, so a matching executable in a directory at the beginning of the list takes precedence over another one at the end. In this example, the <b>/usr/local/bin</b> directory will be searched first, then <b>/usr/bin</b>, then <b>/bin</b>.</p> <h3>Understanding Shims</h3>
<p>pyenv works by inserting a directory of <i>shims</i> at the front of your <b>PATH</b>:</p>
<dl> 
 
<dd> <pre>$(pyenv root)/shims:/usr/local/bin:/usr/bin:/bin</pre> </dd> 
 

</dl>
<p>Through a process called <i>rehashing</i>, pyenv maintains shims in that directory to match every Python command (<b>python</b>,<b>pip</b>,etc...) across every installed version of Python</p>
<p>Shims are lightweight executables that simply pass your command along to pyenv. So with pyenv installed, when you run, say, <b>pip</b>, your operating system will do the following:</p>
<ul> <li>Search your <b>PATH</b> for an executable file named <b>pip</b></li> <li>Find the pyenv shim named <b>pip</b> at the beginning of your <b>PATH</b></li> <li>Run the shim named <b>pip</b>, which in turn passes the command along to pyenv</li>
</ul>
<dl> 
 

</dl> <h3>Choosing the Python Version</h3>
<p>When you execute a shim, pyenv determines which Python version to use by reading it from the following sources, in this order:</p>
<dl> 
<dt>1.</dt> 
<dd>The <b>PYENV_VERSION</b> environment variable (if specified). You can use the <b>pyenv shell</b> command to set this environment variable in your current shell session.</dd> 
<dt>2.</dt> 
<dd>The application-specific <b>.python-version</b> file in the current directory (if present). You can modify the current directory's <b>.python-version</b> file with the <b>pyenv local</b> command.</dd> 
<dt>3.</dt> 
<dd>The first <b>.python-version</b> file found (if any) by searching each parent directory, until reaching the root of your filesystem.</dd> 
<dt>4.</dt> 
<dd>The global <b>$(pyenv root)/version</b> file. You can modify this file using the <b>pyenv global</b> command. If the global version file is not present, pyenv assumes you want to use the &quot;system&quot; Python. (In other words, whatever version would run if pyenv weren't in your <b>PATH</b>.)</dd> 
 

</dl>
<p><b>NOTE:</b> You can activate multiple versions at the same time, including multiple versions of Python2 or Python3 simultaneously. This allows for parallel usage of Python2 and Python3, and is required with tools like <b>tox</b>. For example, to set your path to first use your <b>system</b> Python and Python3 (set to 2.7.9 and 3.4.2 in this example), but also have Python 3.3.6, 3.2, and 2.5 available on your <b>PATH</b>, one would first <b>pyenv install</b> the missing versions, then set <b>pyenv global system 3.3.6 3.2 2.5</b>. At this point, one should be able to find the full executable path to each of these using <b>pyenv which</b>, e.g. <b>pyenv which python2.5</b> (should display <b>$(pyenv root)/versions/2.5/bin/python2.5</b>), or <b>pyenv which python3.4</b> (should display path to system Python3). You can also specify multiple versions in a <b>.python-version</b> file, separated by newlines or any whitespace. hy</p> <h3>Locating the Python Installation</h3>
<p>Once pyenv has determined which version of Python your application has specified, it passes the command along to the corresponding Python installation.</p>
<p>Each Python version is installed into its own directory under</p>
<pre><b>$(pyenv root)/versions</b>.</pre>
<p>For example, you might have these versions installed:</p>
<ul> <li><b>$(pyenv root)/versions/2.7.8/</b></li> <li><b>$(pyenv root)/versions/3.4.2/</b></li> <li><b>$(pyenv root)/versions/pypy-2.4.0/</b></li>
</ul>
<dl> 
 

</dl>
<p>As far as pyenv is concerned, version names are simply the directories in <b>$(pyenv root)/versions</b>.</p> <h3>Managing Virtual Environments</h3>
<p>There is a pyenv plugin named pyenv-virtualenv which comes with various features to help pyenv users to manage virtual environments created by virtualenv or Anaconda. Because the <b>activate</b> script of those virtual environments are relying on mutating <b>$PATH</b> variable of user's interactive shell, it will intercept pyenv's shim style command execution hooks. We'd recommend to install pyenv-virtualenv as well if you have some plan to play with those virtual environments.</p>
 <h2>Advanced Configuration</h2>
<p>Skip this section unless you must know what every line in your shell profile is doing.</p>
<p><b>pyenv init</b> is the only command that crosses the line of loading extra commands into your shell. Coming from rvm, some of you might be opposed to this idea. Here's what <b>pyenv init</b> actually does:</p>
<dl> 
<dt>1.</dt> 
<dd><b>Sets up your shims path.</b> This is the only requirement for pyenv to function properly. You can do this by hand by prepending <b>$(pyenv root)/shims</b> to your <b>$PATH</b>.</dd> 
<dt>2.</dt> 
<dd><b>Rehashes shims.</b> From time to time you'll need to rebuild your shim files. Doing this on init makes sure everything is up to date. You can always run <b>pyenv rehash</b> manually. You can disable this functionality by adding <b>--no-rehash</b> to the end of your <b>pyenv init</b> command line.</dd> 
<dt>3.</dt> 
<dd><b>Installs the sh dispatcher.</b> This bit is also optional, but allows pyenv and plugins to change variables in your current shell, making commands like <b>pyenv shell</b> possible. The sh dispatcher doesn't do anything crazy like override <b>cd</b> or hack your shell prompt, but if for some reason you need <b>pyenv</b> to be a real script rather than a shell function, you can safely skip it.</dd> 
 

</dl>
<p>To see exactly what happens under the hood for yourself, run <b>&quot;pyenv init -&quot;</b>.</p> <h2>Uninstalling Python Versions</h2>
<p>As time goes on, you will accumulate Python versions in your <b>$(pyenv root)/versions</b> directory.</p>
<p>To remove old Python versions, <b>pyenv uninstall</b> command to automate the removal process.</p>
<p>Alternatively, simply <b>rm -rf</b> the directory of the version you want to remove. You can find the directory of a particular Python version with the <b>pyenv prefix</b> command,</p>
<p>e.g. <b>pyenv prefix 2.6.8</b>.</p> <h2>Command Reference</h2>
<p>The most common subcommands are:</p> <h3>pyenv commands</h3>
<p>Lists all available pyenv commands.</p> <h3>pyenv local</h3>
<p>Sets a local application-specific Python version by writing the version name to a <b>.python-version</b> file in the current directory. This version overrides the global version, and can be overridden itself by setting the <b>PYENV_VERSION</b> environment variable or with the <b>pyenv shell</b> command.</p>
<dl> 
 
<dd> <pre>$ pyenv local 2.7.6</pre> </dd> 
 

</dl>
<p>When run without a version number, <b>pyenv local</b> reports the currently configured local version. You can also unset the local version:</p>
<dl> 
 
<dd> <pre>$ pyenv local --unset</pre> </dd> 
 

</dl>
<p>Previous versions of pyenv stored local version specifications in a file named <b>.pyenv-version</b>. For backwards compatibility, pyenv will read a local version specified in an <b>.pyenv-version</b> file, but a <b>.python-version</b> file in the same directory will take precedence.</p>
<p>You can specify multiple versions as local Python at once.</p>
<p>Let's say if you have two versions of 2.7.6 and 3.3.3. If you prefer 2.7.6 over 3.3.3,</p>
<dl> 
 
<dd> <pre>$ pyenv local 2.7.6 3.3.3
$ pyenv versions
  system
* 2.7.6 (set by /Users/yyuu/path/to/project/.python-version)
* 3.3.3 (set by /Users/yyuu/path/to/project/.python-version)
$ python --version
Python 2.7.6
$ python2.7 --version
Python 2.7.6
$ python3.3 --version
Python 3.3.3</pre> </dd> 
 

</dl>
<p>or, if you prefer 3.3.3 over 2.7.6,</p>
<dl> 
 
<dd> <pre>$ pyenv local 3.3.3 2.7.6
$ pyenv versions
  system
* 2.7.6 (set by /Users/yyuu/path/to/project/.python-version)
* 3.3.3 (set by /Users/yyuu/path/to/project/.python-version)
  venv27
$ python --version
Python 3.3.3
$ python2.7 --version
Python 2.7.6
$ python3.3 --version
Python 3.3.3</pre> </dd> 
 

</dl> <h3>pyenv global</h3>
<p>Sets the global version of Python to be used in all shells by writing the version name to the <b>~/.pyenv/version</b> file. This version can be overridden by an application-specific <b>.python-version</b> file, or by setting the <b>PYENV_VERSION</b> environment variable.</p>
<dl> 
 
<dd> <pre>$ pyenv global 2.7.6</pre> </dd> 
 

</dl>
<p>The special version name <b>system</b> tells pyenv to use the system Python (detected by searching your <b>$PATH</b>).</p>
<p>When run without a version number, <b>pyenv global</b> reports the currently configured global version.</p>
<p>You can specify multiple versions as global Python at once.</p>
<p>Let's say if you have two versions of 2.7.6 and 3.3.3. If you prefer 2.7.6 over 3.3.3,</p>
<dl> 
 
<dd> <pre>$ pyenv global 2.7.6 3.3.3
$ pyenv versions
  system
* 2.7.6 (set by /Users/yyuu/.pyenv/version)
* 3.3.3 (set by /Users/yyuu/.pyenv/version)
$ python --version
Python 2.7.6
$ python2.7 --version
Python 2.7.6
$ python3.3 --version
Python 3.3.3</pre> </dd> 
 

</dl>
<p>or, if you prefer 3.3.3 over 2.7.6,</p>
<dl> 
 
<dd> <pre>$ pyenv global 3.3.3 2.7.6
$ pyenv versions
  system
* 2.7.6 (set by /Users/yyuu/.pyenv/version)
* 3.3.3 (set by /Users/yyuu/.pyenv/version)
  venv27
$ python --version
Python 3.3.3
$ python2.7 --version
Python 2.7.6
$ python3.3 --version
Python 3.3.3</pre> </dd> 
 

</dl> <h3>pyenv shell</h3>
<p>Sets a shell-specific Python version by setting the <b>PYENV_VERSION</b> environment variable in your shell. This version overrides application-specific versions and the global version.</p>
<dl> 
 
<dd> <pre>$ pyenv shell pypy-2.2.1</pre> </dd> 
 

</dl>
<p>When run without a version number, <b>pyenv shell</b> reports the current value of <b>PYENV_VERSION</b>. You can also unset the shell version:</p>
<dl> 
 
<dd> <pre>$ pyenv shell --unset</pre> </dd> 
 

</dl>
<p>Note that you'll need pyenv's shell integration enabled (step 3 of the installation instructions) in order to use this command. If you prefer not to use shell integration, you may simply set the <b>PYENV_VERSION</b> variable yourself:</p>
<dl> 
 
<dd> <pre>$ export PYENV_VERSION=pypy-2.2.1</pre> </dd> 
 

</dl>
<p>You can specify multiple versions via <b>PYENV_VERSION</b> at once.</p>
<p>Let's say if you have two versions of 2.7.6 and 3.3.3. If you prefer 2.7.6 over 3.3.3,</p>
<dl> 
 
<dd> <pre>$ pyenv shell 2.7.6 3.3.3
$ pyenv versions
  system
* 2.7.6 (set by PYENV_VERSION environment variable)
* 3.3.3 (set by PYENV_VERSION environment variable)
$ python --version
Python 2.7.6
$ python2.7 --version
Python 2.7.6
$ python3.3 --version
Python 3.3.3</pre> </dd> 
 

</dl>
<p>or, if you prefer 3.3.3 over 2.7.6,</p>
<dl> 
 
<dd> <pre>$ pyenv shell 3.3.3 2.7.6
$ pyenv versions
  system
* 2.7.6 (set by PYENV_VERSION environment variable)
* 3.3.3 (set by PYENV_VERSION environment variable)
  venv27
$ python --version
Python 3.3.3
$ python2.7 --version
Python 2.7.6
$ python3.3 --version
Python 3.3.3</pre> </dd> 
 

</dl> <h3>pyenv install</h3>
<p>Install a Python version</p>
<dl> 
 
<dd> <pre>Usage: pyenv install [-f] [-kvp] &lt;version&gt;
       pyenv install [-f] [-kvp] &lt;definition-file&gt;
       pyenv install -l|--list
  -l, --list             List all available versions
  -f, --force            Install even if the version appears to be installed 
  					already
  -s, --skip-existing    Skip the installation if the version appears to be
  					installed already
  python-build options:
  -k, --keep        Keep source tree in $PYENV_BUILD_ROOT after installation
                    (defaults to $PYENV_ROOT/sources)
  -v, --verbose     Verbose mode: print compilation status to stdout
  -p, --patch       Apply a patch from stdin before building
  -g, --debug       Build a debug version</pre> </dd> 
 

</dl>
<p>To list the all available versions of Python, including Anaconda, Jython, pypy, and stackless, use:</p>
<dl> 
 
<dd> <pre>$ pyenv install --list</pre> </dd> 
 

</dl>
<p>Then install the desired versions:</p>
<dl> 
 
<dd> <pre>$ pyenv install 2.7.6
$ pyenv install 2.6.8
$ pyenv versions
  system
  2.6.8
* 2.7.6 (set by /home/yyuu/.pyenv/version)</pre> </dd> 
 

</dl> <h3>pyenv uninstall</h3>
<p>Uninstall Python versions.</p>
<dl> 
 
<dd> <pre>Usage: pyenv uninstall [-f|--force] &lt;version&gt; ...
   -f  Attempt to remove the specified version without prompting
       for confirmation. If the version does not exist, do not
       display an error message.</pre> </dd> 
 

</dl> <h3>pyenv rehash</h3>
<p>Installs shims for all Python binaries known to pyenv (i.e., <b>~/.pyenv/versions/*/bin/*</b>). Run this command after you install a new version of Python, or install a package that provides binaries.</p>
<dl> 
 
<dd> <pre>$ pyenv rehash</pre> </dd> 
 

</dl> <h3>pyenv version</h3>
<p>Displays the currently active Python version, along with information on how it was set.</p>
<dl> 
 
<dd> <pre>$ pyenv version
2.7.6 (set by /home/yyuu/.pyenv/version)</pre> </dd> 
 

</dl> <h3>pyenv versions</h3>
<p>Lists all Python versions known to pyenv, and shows an asterisk next to the currently active version.</p>
<dl> 
 
<dd> <pre>$ pyenv versions
  2.5.6
  2.6.8
* 2.7.6 (set by /home/yyuu/.pyenv/version)
  3.3.3
  jython-2.5.3
  pypy-2.2.1</pre> </dd> 
 

</dl> <h3>pyenv which</h3>
<p>Displays the full path to the executable that pyenv will invoke when you run the given command.</p>
<dl> 
 
<dd> <pre>$ pyenv which python3.3
/home/yyuu/.pyenv/versions/3.3.3/bin/python3.3</pre> </dd> 
 

</dl> <h3>pyenv whence</h3>
<p>Lists all Python versions with the given command installed.</p>
<dl> 
 
<dd> <pre>$ pyenv whence 2to3
2.6.8
2.7.6
3.3.3</pre> </dd> 
 

</dl> <h2>Environment variables</h2>
<p>You can affect how pyenv operates with the following settings:</p>
<dl> 
<dt><b>name (default)</b></dt> 
<dd><b>description</b></dd> 
<dt><b>PYENV_VERSION</b></dt> 
<dd>Specifies the Python version to be used. Also see <b>pyenv shell</b></dd> 
<dt><b>PYENV_ROOT (<b>~/.pyenv</b>)</b></dt> 
<dd>Defines the directory under which Python versions and shims reside. Also see <b>pyenv root</b></dd> 
<dt><b>PYENV_DEBUG</b></dt> 
<dd>Outputs debug information. <br/> Also as: <b>pyenv --debug &lt;subcommand&gt;</b></dd> 
<dt><b>PYENV_HOOK_PATH</b></dt> 
<dd>Colon-separated list of paths searched for pyenv hooks.</dd> 
<dt><b>PYENV_DIR (<b>$PWD</b>)</b></dt> 
<dd>Directory to start searching for <b>.python-version</b> files.</dd> 
<dt><b>HTTP_PROXY,HTTPS_PROXY</b></dt> 
<dd>Proxy Variables</dd> 
<dt><b>CONFIGURE_OPTS</b></dt> 
<dd>Pass configure options to build.</dd> 
<dt><b>PYTHON_BUILD_ARIA2_OPTS</b></dt> 
<dd>Used to pass additional parameters to <b>aria2</b> <a href="https://aria2.github.io/">https://aria2.github.io/</a> If the <b>aria2c</b> binary is available on PATH, pyenv uses <b>aria2c</b> instead of <b>curl</b> or <b>wget</b> to download the Python Source code. If you have an unstable internet connection, you can use this variable to instruct <b>aria2</b> to accelerate the download. In most cases, you will only need to use <b>-x 10 -k 1M</b> as value to <b>PYTHON_BUILD_ARIA2_OPTS</b> environment variable</dd>
</dl> <h2>License</h2>
<p>The <b>MIT</b> License</p>
