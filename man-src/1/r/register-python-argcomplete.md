---
title: "register-python-argcomplete(1)"
name: "register-python-argcomplete"
section: "1"
letter: "r"
url: "/docs/linux/man/1-register-python-argcomplete/"
description: "register-python-argcomplete – register-python-argcomplete - argcomplete utility script"
---

<p>register-python-argcomplete – register-python-argcomplete - argcomplete utility script</p> <h2>DESCRIPTION</h2>
<p>usage: register-python-argcomplete [-h] [--no-defaults]</p>
<dl> 
<dt>[--complete-arguments ...]</dt> 
<dd>[-s {bash,zsh,tcsh,fish,powershell}] [-e EXTERNAL_ARGCOMPLETE_SCRIPT] executable [executable ...]</dd>
</dl>
<p>Register a Python executable for use with the argcomplete module.</p>
<p>To perform the registration, source the output of this script in your bash shell (quote the output to avoid interpolation).</p>
<p>Example:</p>
<dl> 
 
<dd>$ eval &quot;$(register-python-argcomplete my-favorite-script.py)&quot;</dd>
</dl>
<p>For Tcsh</p>
<dl> 
 
<dd>$ eval `register-python-argcomplete --shell tcsh my-favorite-script.py`</dd>
</dl>
<p>For Fish</p>
<dl> 
 
<dd>$ register-python-argcomplete --shell fish my-favourite-script.py &gt; ~/.config/fish/my-favourite-script.py.fish</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>executable</dt> 
<dd>executable to completed (when invoked by exactly this name)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--no-defaults</b></dt> 
<dd>when no matches are generated, do not fallback to readline's default completion (affects bash only)</dd> 
<dt><b>--complete-arguments</b> ...</dt> 
<dd>arguments to call complete with; use of this option discards default options (affects bash only)</dd> 
<dt><b>-s</b> {bash,zsh,tcsh,fish,powershell}, <b>--shell</b> {bash,zsh,tcsh,fish,powershell}</dt> 
<dd>output code for the specified shell</dd> 
<dt><b>-e</b> EXTERNAL_ARGCOMPLETE_SCRIPT, <b>--external-argcomplete-script</b> EXTERNAL_ARGCOMPLETE_SCRIPT</dt> 
<dd>external argcomplete script for auto completion of the executable</dd>
</dl> <h2>AUTHORS</h2>
<p><b>argcomplete</b> module was written by Andrey Kislyuk</p> <h2>SEE ALSO</h2>
<p>Full documentation for <b>argccomplete</b> module is stored at https://argcomplete.readthedocs.org/en/latest/</p>
