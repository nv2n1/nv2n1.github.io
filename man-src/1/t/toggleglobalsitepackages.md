---
title: "toggleglobalsitepackages(1)"
name: "toggleglobalsitepackages"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toggleglobalsitepackages/"
description: "virtualenvwrapper – a set of wrappers to assist with manage your python virtualenvs"
---

<p>virtualenvwrapper – a set of wrappers to assist with manage your python virtualenvs</p>
<p>All of the commands below are to be used on the Terminal command line.</p> <h2>MANAGING ENVIRONMENTS</h2> <h3>mkvirtualenv</h3>
<p>Create a new environment, in the WORKON_HOME.</p>
<p>Syntax:</p> 
<pre>mkvirtualenv [-a project_path] [-i package] [-r requirements_file] [virtualenv options] ENVNAME
</pre>
<p>All command line options except <b>-a</b>, <b>-i</b>, <b>-r</b>, and <b>-h</b> are passed directly to <b>virtualenv</b>. The new environment is automatically activated after being initialized.</p> 
<pre>$ workon
$ mkvirtualenv mynewenv
New python executable in mynewenv/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
(mynewenv)$ workon
mynewenv
(mynewenv)$
</pre>
<p>The <b>-a</b> option can be used to associate an existing project directory with the new environment.</p>
<p>The <b>-i</b> option can be used to install one or more packages (by repeating the option) after the environment is created.</p>
<p>The <b>-r</b> option can be used to specify a text file listing packages to be installed. The argument value is passed to <b>pip -r</b> to be installed.</p>
<p><b>See also:</b></p> <ul> <li>premkvirtualenv</li> <li>postmkvirtualenv</li> <li>requirements file format &lt;https://pip.pypa.io/en/latest/reference/pip_install/#requirements-file-format&gt;</li>
</ul>
<h3>mktmpenv</h3>
<p>Create a new virtualenv in the <b>WORKON_HOME</b> directory.</p>
<p>Syntax:</p> 
<pre>mktmpenv [(-c|--cd)|(-n|--no-cd)] [VIRTUALENV_OPTIONS]
</pre>
<p>A unique virtualenv name is generated.</p>
<p>If <b>-c</b> or <b>--cd</b> is specified the working directory is changed to the virtualenv directory during the post-activate phase, regardless of the value of <b>VIRTUALENVWRAPPER_WORKON_CD</b>.</p>
<p>If <b>-n</b> or <b>--no-cd</b> is specified the working directory is <b>not</b> changed to the virtualenv directory during the post-activate phase, regardless of the value of <b>VIRTUALENVWRAPPER_WORKON_CD</b>.</p> 
<pre>$ mktmpenv
Using real prefix '/Library/Frameworks/Python.framework/Versions/2.7'
New python executable in 1e513ac6-616e-4d56-9aa5-9d0a3b305e20/bin/python
Overwriting 1e513ac6-616e-4d56-9aa5-9d0a3b305e20/lib/python2.7/distutils/__init__.py
with new content
Installing setuptools...............................................
....................................................................
.................................................................done.
This is a temporary environment. It will be deleted when deactivated.
(1e513ac6-616e-4d56-9aa5-9d0a3b305e20) $
</pre>
<h3>lsvirtualenv</h3>
<p>List all of the environments.</p>
<p>Syntax:</p> 
<pre>lsvirtualenv [-b] [-l] [-h]
</pre>
<dl> 
<dt><b>-b</b></dt> 
<dd>Brief mode, disables verbose output.</dd> 
<dt><b>-l</b></dt> 
<dd>Long mode, enables verbose output. Default.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the help for lsvirtualenv.</dd>
</dl><p><b>See also:</b></p> <dl> 
<dt>•</dt> 
<dd>get_env_details</dd>
</dl>
<h3>showvirtualenv</h3>
<p>Show the details for a single virtualenv.</p>
<p>Syntax:</p> 
<pre>showvirtualenv [env]
</pre>
<p><b>See also:</b></p> <dl> 
<dt>•</dt> 
<dd>get_env_details</dd>
</dl>
<h3>rmvirtualenv</h3>
<p>Remove an environment, in the WORKON_HOME.</p>
<p>Syntax:</p> 
<pre>rmvirtualenv ENVNAME
</pre>
<p>You must use deactivate before removing the current environment.</p> 
<pre>(mynewenv)$ deactivate
$ rmvirtualenv mynewenv
$ workon
$
</pre>
<p><b>See also:</b></p> <ul> <li>prermvirtualenv</li> <li>postrmvirtualenv</li>
</ul>
<h3>cpvirtualenv</h3>
<p>Duplicate an existing virtualenv environment. The source can be an environment managed by virtualenvwrapper or an external environment created elsewhere.</p>
<p><b>Warning:</b></p> <p>Copying virtual environments is not well supported. Each virtualenv has path information hard-coded into it, and there may be cases where the copy code does not know it needs to update a particular file. <b>Use with caution.</b></p><p>Syntax:</p> 
<pre>cpvirtualenv ENVNAME [TARGETENVNAME]
</pre>
<p><b>Note:</b></p> <p>Target environment name is required for WORKON_HOME duplications. However, target environment name can be ommited for importing external environments. If omitted, the new environment is given the same name as the original.</p>
<pre>$ workon
$ mkvirtualenv source
New python executable in source/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
(source)$ cpvirtualenv source dest
Making script /Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/easy_install relative
Making script /Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/easy_install-2.6 relative
Making script /Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/pip relative
Script /Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/postactivate cannot be made relative (it's not a normal script that starts with #!/Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/python)
Script /Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/postdeactivate cannot be made relative (it's not a normal script that starts with #!/Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/python)
Script /Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/preactivate cannot be made relative (it's not a normal script that starts with #!/Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/python)
Script /Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/predeactivate cannot be made relative (it's not a normal script that starts with #!/Users/dhellmann/Devel/virtualenvwrapper/tmp/dest/bin/python)
(dest)$ workon
dest
source
(dest)$
</pre>
<p><b>See also:</b></p> <ul> <li>precpvirtualenv</li> <li>postcpvirtualenv</li> <li>premkvirtualenv</li> <li>postmkvirtualenv</li>
</ul>
<h3>allvirtualenv</h3>
<p>Run a command in all virtualenvs under WORKON_HOME.</p>
<p>Syntax:</p> 
<pre>allvirtualenv command with arguments
</pre>
<p>Each virtualenv is activated, bypassing activation hooks, the current working directory is changed to the current virtualenv, and then the command is run. Commands cannot modify the current shell state, but can modify the virtualenv.</p> 
<pre>$ allvirtualenv pip install -U pip
</pre>
<h2>CONTROLLING THE ACTIVE ENVIRONMENT</h2> <h3>workon</h3>
<p>List or change working virtual environments</p>
<p>Syntax:</p> 
<pre>workon [(-c|--cd)|(-n|--no-cd)] [environment_name|&quot;.&quot;]
</pre>
<p>If no <b>environment_name</b> is given the list of available environments is printed to stdout.</p>
<p>If <b>-c</b> or <b>--cd</b> is specified the working directory is changed to the project directory during the post-activate phase, regardless of the value of <b>VIRTUALENVWRAPPER_WORKON_CD</b>.</p>
<p>If <b>-n</b> or <b>--no-cd</b> is specified the working directory is <b>not</b> changed to the project directory during the post-activate phase, regardless of the value of <b>VIRTUALENVWRAPPER_WORKON_CD</b>.</p>
<p>If <b>&quot;.&quot;</b> is passed as the environment name, the name is derived from the base name of the current working directory (contributed by Matias Saguir).</p> 
<pre>$ workon
$ mkvirtualenv env1
  New python executable in env1/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
(env1)$ mkvirtualenv env2
New python executable in env2/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
(env2)$ workon
env1
env2
(env2)$ workon env1
(env1)$ echo $VIRTUAL_ENV
/Users/dhellmann/Devel/virtualenvwrapper/tmp/env1
(env1)$ workon env2
(env2)$ echo $VIRTUAL_ENV
/Users/dhellmann/Devel/virtualenvwrapper/tmp/env2
(env2)$
</pre>
<p><b>See also:</b></p> <ul> <li>predeactivate</li> <li>postdeactivate</li> <li>preactivate</li> <li>postactivate</li> <li>Enable Project Directory Switching</li>
</ul>
<h3>deactivate</h3>
<p>Switch from a virtual environment to the system-installed version of Python.</p>
<p>Syntax:</p> 
<pre>deactivate
</pre>
<p><b>Note:</b></p> <p>This command is actually part of virtualenv, but is wrapped to provide before and after hooks, just as workon does for activate.</p>
<pre>$ workon
$ echo $VIRTUAL_ENV
$ mkvirtualenv env1
New python executable in env1/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
(env1)$ echo $VIRTUAL_ENV
/Users/dhellmann/Devel/virtualenvwrapper/tmp/env1
(env1)$ deactivate
$ echo $VIRTUAL_ENV
$
</pre>
<p><b>See also:</b></p> <ul> <li>predeactivate</li> <li>postdeactivate</li>
</ul>
<h2>QUICKLY NAVIGATING TO A VIRTUALENV</h2>
<p>There are two functions to provide shortcuts to navigate into the currently-active virtualenv.</p> <h3>cdvirtualenv</h3>
<p>Change the current working directory to <b>$VIRTUAL_ENV</b>.</p>
<p>Syntax:</p> 
<pre>cdvirtualenv [subdir]
</pre>
<p>Calling <b>cdvirtualenv</b> changes the current working directory to the top of the virtualenv (<b>$VIRTUAL_ENV</b>). An optional argument is appended to the path, allowing navigation directly into a subdirectory.</p> 
<pre>$ mkvirtualenv env1
New python executable in env1/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
(env1)$ echo $VIRTUAL_ENV
/Users/dhellmann/Devel/virtualenvwrapper/tmp/env1
(env1)$ cdvirtualenv
(env1)$ pwd
/Users/dhellmann/Devel/virtualenvwrapper/tmp/env1
(env1)$ cdvirtualenv bin
(env1)$ pwd
/Users/dhellmann/Devel/virtualenvwrapper/tmp/env1/bin
</pre>
<h3>cdsitepackages</h3>
<p>Change the current working directory to the <b>site-packages</b> for <b>$VIRTUAL_ENV</b>.</p>
<p>Syntax:</p> 
<pre>cdsitepackages [subdir]
</pre>
<p>Because the exact path to the site-packages directory in the virtualenv depends on the version of Python, <b>cdsitepackages</b> is provided as a shortcut for <b>cdvirtualenv</b> <b>lib/python${pyvers}/site-packages</b>. An optional argument is also allowed, to specify a directory hierarchy within the <b>site-packages</b> directory to change into.</p> 
<pre>$ mkvirtualenv env1
New python executable in env1/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
(env1)$ echo $VIRTUAL_ENV
/Users/dhellmann/Devel/virtualenvwrapper/tmp/env1
(env1)$ cdsitepackages PyMOTW/bisect/
(env1)$ pwd
/Users/dhellmann/Devel/virtualenvwrapper/tmp/env1/lib/python2.6/site-packages/PyMOTW/bisect
</pre>
<h3>lssitepackages</h3>
<p>Calling <b>lssitepackages</b> shows the content of the <b>site-packages</b> directory of the currently-active virtualenv.</p>
<p>Syntax:</p> 
<pre>lssitepackages
</pre>

<pre>$ mkvirtualenv env1
New python executable in env1/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
(env1)$ $ workon env1
(env1)$ lssitepackages
setuptools-0.6.10-py2.6.egg     pip-0.6.3-py2.6.egg
easy-install.pth                setuptools.pth
</pre>
<h2>PATH MANAGEMENT</h2> <h3>add2virtualenv</h3>
<p>Adds the specified directories to the Python path for the currently-active virtualenv.</p>
<p>Syntax:</p> 
<pre>add2virtualenv directory1 directory2 ...
</pre>
<p>Sometimes it is desirable to share installed packages that are not in the system <b>site-packages</b> directory and which should not be installed in each virtualenv. One possible solution is to symlink the source into the environment <b>site-packages</b> directory, but it is also easy to add extra directories to the PYTHONPATH by including them in a <b>.pth</b> file inside <b>site-packages</b> using <b>add2virtualenv</b>.</p> <dl> 
<dt>1.</dt> 
<dd>Check out the source for a big project, such as Django.</dd> 
<dt>2.</dt> 
<dd>Run: <b>add2virtualenv path_to_source</b>.</dd> 
<dt>3.</dt> 
<dd>Run: <b>add2virtualenv</b>.</dd> 
<dt>4.</dt> 
<dd>A usage message and list of current &quot;extra&quot; paths is printed.</dd> 
<dt>5.</dt> 
<dd>Use option <b>-d</b> to remove the added path.</dd>
</dl><p>The directory names are added to a path file named <b>_virtualenv_path_extensions.pth</b> inside the site-packages directory for the environment.</p>
<p><i>Based on a contribution from James Bennett and Jannis Leidel.</i></p> <h3>toggleglobalsitepackages</h3>
<p>Controls whether the active virtualenv will access the packages in the global Python <b>site-packages</b> directory.</p>
<p>Syntax:</p> 
<pre>toggleglobalsitepackages [-q]
</pre>
<p>Outputs the new state of the virtualenv. Use the <b>-q</b> switch to turn off all output.</p> 
<pre>$ mkvirtualenv env1
New python executable in env1/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
(env1)$ toggleglobalsitepackages
Disabled global site-packages
(env1)$ toggleglobalsitepackages
Enabled global site-packages
(env1)$ toggleglobalsitepackages -q
(env1)$
</pre>
<h2>PROJECT DIRECTORY MANAGEMENT</h2>
<p><b>See also:</b></p> <p>Project Management</p><h3>mkproject</h3>
<p>Create a new virtualenv in the WORKON_HOME and project directory in PROJECT_HOME.</p>
<p>Syntax:</p> 
<pre>mkproject [-f|--force] [-t template] [virtualenv_options] ENVNAME
</pre>
<dl> 
<dt><b>-f<b>,</b><b> --force</b></b></dt> 
<dd>Create the virtualenv even if the project directory already exists</dd>
</dl><p>The template option may be repeated to have several templates used to create a new project. The templates are applied in the order named on the command line. All other options are passed to <b>mkvirtualenv</b> to create a virtual environment with the same name as the project.</p> 
<pre>$ mkproject myproj
New python executable in myproj/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
Creating /Users/dhellmann/Devel/myproj
(myproj)$ pwd
/Users/dhellmann/Devel/myproj
(myproj)$ echo $VIRTUAL_ENV
/Users/dhellmann/Envs/myproj
(myproj)$
</pre>
<p><b>See also:</b></p> <ul> <li>premkproject</li> <li>postmkproject</li>
</ul>
<h3>setvirtualenvproject</h3>
<p>Bind an existing virtualenv to an existing project.</p>
<p>Syntax:</p> 
<pre>setvirtualenvproject [virtualenv_path project_path]
</pre>
<p>The arguments to <b>setvirtualenvproject</b> are the full paths to the virtualenv and project directory. An association is made so that when <b>workon</b> activates the virtualenv the project is also activated.</p> 
<pre>$ mkproject myproj
New python executable in myproj/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
Creating /Users/dhellmann/Devel/myproj
(myproj)$ mkvirtualenv myproj_new_libs
New python executable in myproj/bin/python
Installing setuptools.............................................
..................................................................
..................................................................
done.
Creating /Users/dhellmann/Devel/myproj
(myproj_new_libs)$ setvirtualenvproject $VIRTUAL_ENV $(pwd)
</pre>
<p>When no arguments are given, the current virtualenv and current directory are assumed.</p>
<p>Any number of virtualenvs can refer to the same project directory, making it easy to switch between versions of Python or other dependencies for testing.</p> <h3>cdproject</h3>
<p>Change the current working directory to the one specified as the project directory for the active virtualenv.</p>
<p>Syntax:</p> 
<pre>cdproject
</pre>
<h2>MANAGING INSTALLED PACKAGES</h2> <h3>wipeenv</h3>
<p>Remove all of the installed third-party packages in the current virtualenv.</p>
<p>Syntax:</p> 
<pre>wipeenv
</pre>
<h2>OTHER COMMANDS</h2> <h3>virtualenvwrapper</h3>
<p>Print a list of commands and their descriptions as basic help output.</p>
<p>Syntax:</p> 
<pre>virtualenvwrapper
</pre>
<h2>Copyright</h2>
<p>2009-2026, Doug Hellmann</p>
