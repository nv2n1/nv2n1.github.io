---
title: "pip3-uninstall(1)"
name: "pip3-uninstall"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-uninstall/"
description: "pip3-uninstall – description of pip3 uninstall command"
---

<p>pip3-uninstall – description of pip3 uninstall command</p> <h2>DESCRIPTION</h2>
<p>Uninstall packages.</p>
<p>pip is able to uninstall most installed packages. Known exceptions are:</p> <ul> <li>Pure distutils packages installed with <b>python setup.py install</b>, which leave behind no metadata to determine what files were installed.</li> <li>Script wrappers installed by <b>python setup.py develop</b>.</li>
</ul> <h2>USAGE</h2> 
<pre>python -m pip uninstall [options] &lt;package&gt; ...
python -m pip uninstall [options] -r &lt;requirements file&gt; ...
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-r, --requirement &lt;file&gt;</b></dt> 
<dd>Uninstall all the packages listed in the given requirements file. This option can be used multiple times. <p>(environment variable: <b>PIP_REQUIREMENT</b>)</p> </dd>
</dl><dl> 
<dt><b>-y, --yes</b></dt> 
<dd>Don't ask for confirmation of uninstall deletions. <p>(environment variable: <b>PIP_YES</b>)</p> </dd>
</dl><dl> 
<dt><b>--root-user-action &lt;root_user_action&gt;</b></dt> 
<dd>Action if pip is run as a root user [warn, ignore] (default: warn) <p>(environment variable: <b>PIP_ROOT_USER_ACTION</b>)</p> </dd>
</dl><dl> 
<dt><b>--break-system-packages</b></dt> 
<dd>Allow pip to modify an EXTERNALLY-MANAGED Python installation <p>(environment variable: <b>PIP_BREAK_SYSTEM_PACKAGES</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
