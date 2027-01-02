---
title: "virtualenv(1)"
name: "virtualenv"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virtualenv/"
description: "virtualenv – Python virtual environment creator"
---

<p><b>virtualenv</b> - Python virtual environment creator</p> <h2>SYNOPSIS</h2>
<pre><code>virtualenv [options...] dest</code></pre><h2>DESCRIPTION</h2>
<p>The virtualenv utility creates virtual Python instances, each invokable with its own Python executable. Each instance can have different sets of modules, installable via easy_install. Virtual Python instances can also be created without root access.</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>display the version of the virtualenv package and it's location, then exit</dd> 
<dt><b>--with-traceback</b></dt> 
<dd>on failure also display the stacktrace internals of virtualenv (default: False)</dd> 
<dt><b>--read-only-app-data</b></dt> 
<dd>use app data folder in read-only mode (write operations will fail with error) (default: False)</dd> 
<dt><b>--app-data</b> <i>APP_DATA</i></dt> 
<dd>a data folder used as cache by the virtualenv (default: <i>~/.local/share/virtualenv</i>)</dd> 
<dt><b>--reset-app-data</b></dt> 
<dd>start with empty app data folder (default: False)</dd> 
<dt><b>--upgrade-embed-wheels</b></dt> 
<dd>trigger a manual update of the embedded wheels (default: False)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help and exit</dd>
</dl> <h3>verbosity:</h3>
<dl> 
 
<dd><i>verbosity</i> = <i>verbose</i> - <i>quiet</i>, default <i>INFO</i>, mapping =&gt; <i>CRITICAL</i>=<b>0</b>, <i>ERROR</i>=<b>1</b>, <i>WARNING</i>=<b>2</b>, <i>INFO</i>=<b>3</b>, <i>DEBUG</i>=<b>4</b>, <i>NOTSET</i>=<b>5</b></dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase verbosity (default: 2)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>decrease verbosity (default: 0)</dd>
</dl> <h3>discovery:</h3>
<dl> 
 
<dd>discover and provide a target interpreter</dd>
</dl>
<dl> 
<dt><b>--discovery</b> {<b>builtin</b>}</dt> 
<dd>interpreter discovery method (default: <b>builtin</b>)</dd> 
<dt><b>-p</b> <i>py</i>, <b>--python</b> <i>py</i></dt> 
<dd>target interpreter for which to create a virtual (either absolute path or identifier string) (default: <i>/usr/bin/python3</i>)</dd> 
<dt><b>--try-first-with</b> <i>py_exe</i></dt> 
<dd>try first these interpreters before starting the discovery (default: [])</dd>
</dl> <h3>creator:</h3>
<dl> 
 
<dd>options for creator builtin</dd>
</dl>
<dl> 
<dt><b>--creator</b> {<b>builtin</b>,<b>cpython3-posix</b>,<b>venv</b>}</dt> 
<dd>create environment via (<b>builtin</b> = <b>cpython3-posix</b>) (default: <b>builtin</b>)</dd> 
<dt><b>dest</b></dt> 
<dd>directory to create virtualenv at</dd> 
<dt><b>--clear</b></dt> 
<dd>remove the destination directory if exist before starting (will overwrite files otherwise) (default: False)</dd> 
<dt><b>--no-vcs-ignore</b></dt> 
<dd>don't create VCS ignore directive in the destination directory (default: False)</dd> 
<dt><b>--system-site-packages</b></dt> 
<dd>give the virtual environment access to the system site-packages dir (default: False)</dd> 
<dt><b>--symlinks</b></dt> 
<dd>try to use symlinks rather than copies, when symlinks are not the default for the platform (default: True)</dd> 
<dt><b>--copies</b>, <b>--always-copy</b></dt> 
<dd>try to use copies rather than symlinks, even when symlinks are the default for the platform (default: False)</dd>
</dl> <h3>seeder:</h3>
<dl> 
 
<dd>options for seeder app-data</dd>
</dl>
<dl> 
<dt><b>--seeder</b> {<b>app-data</b>,<b>pip</b>}</dt> 
<dd>seed packages install method (default: <b>app-data</b>)</dd> 
<dt><b>--no-seed</b>, <b>--without-pip</b></dt> 
<dd>do not install seed packages (default: False)</dd> 
<dt><b>--download</b></dt> 
<dd>pass to enable download of the latest pip, setuptools, and wheel from PyPI (default: False)</dd> 
<dt><b>--no-download</b>, <b>--never-download</b></dt> 
<dd>pass to disable download of the latest pip, setuptools, and wheel from PyPI (default: True)</dd> 
<dt><b>--extra-search-dir</b> <i>d</i> [<i>d</i> ...]</dt> 
<dd>a path containing wheels the seeder may also use beside bundled (can be set 1+ times) (default: [])</dd> 
<dt><b>--pip</b> <i>version</i></dt> 
<dd>pip version to install, bundle for bundled (default: latest)</dd> 
<dt><b>--setuptools</b> <i>version</i></dt> 
<dd>setuptools version to install, bundle for bundled (default: latest)</dd> 
<dt><b>--wheel</b> <i>version</i></dt> 
<dd>wheel version to install, bundle for bundled (default: latest)</dd> 
<dt><b>--no-pip</b></dt> 
<dd>do not install pip (default: False)</dd> 
<dt><b>--no-setuptools</b></dt> 
<dd>do not install setuptools (default: False)</dd> 
<dt><b>--no-wheel</b></dt> 
<dd>do not install wheel (default: False)</dd> 
<dt><b>--no-periodic-update</b></dt> 
<dd>disable the periodic (once every 14 days) update of the embedded wheels (default: True)</dd> 
<dt><b>--symlink-app-data</b></dt> 
<dd>symlink the python packages from the app-data folder (requires seed pip&gt;=19.3) (default: False)</dd>
</dl> <h3>activators:</h3>
<dl> 
 
<dd>options for activation scripts</dd>
</dl>
<dl> 
<dt><b>--activators</b> <i>comma_sep_list</i></dt> 
<dd>activators to generate - default is all supported (default: <b>bash,cshell,fish,powershell,python,xonsh</b>)</dd> 
<dt><b>--prompt</b> prompt</dt> 
<dd>provides an alternative prompt prefix for this environment (default: None)</dd>
</dl>
<p>config file <i>$HOME/.config/virtualenv/virtualenv.ini</i> (change via env var <b>VIRTUALENV_CONFIG_FILE</b>)</p> <h2>AUTHORS</h2>
<p>This man-page was created using help2man and then updated by Scott Kitterman &lt;scott@kitterman.com&gt; and is licensed under the same terms as virtualenv.</p>
