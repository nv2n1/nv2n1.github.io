---
title: "cdist-type__pyvenv(7)"
name: "cdist-type__pyvenv"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__pyvenv/"
description: "cdist-type__pyvenv – Create or remove python virtual environment"
---

<p>cdist-type__pyvenv – Create or remove python virtual environment</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create or remove python virtual environment using pyvenv on python3 -m venv. It assumes pyvenv is already installed. Concrete package depends on concrete OS and/or OS version/distribution. Ensure this for e.g. in your init manifest as in the following example:</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>group</b></dt> 
<dd>Group to chgrp to</dd> 
<dt><b>mode</b></dt> 
<dd>Unix permissions, suitable for chmod</dd> 
<dt><b>owner</b></dt> 
<dd>User to chown to</dd> 
<dt><b>pyvenv</b></dt> 
<dd>Use this specific pyvenv</dd> 
<dt><b>venvparams</b></dt> 
<dd>Specific parameters to pass to pyvenv invocation</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__pyvenv /home/services/djangoenv
# Use specific pyvenv
__pyvenv /home/foo/fooenv --pyvenv /usr/local/bin/pyvenv-3.4
# Create python virtualenv for user foo.
__pyvenv /home/foo/fooenv --group foo --owner foo
# Create python virtualenv with specific parameters.
__pyvenv /home/services/djangoenv --venvparams &quot;--copies --system-site-packages&quot;
</pre>
<h2>AUTHORS</h2>
<p>Darko Poljak &lt;&lt;darko.poljak--@--gmail.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2016 Darko Poljak. Free use of this software is granted under the terms of the GNU General Public License v3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
