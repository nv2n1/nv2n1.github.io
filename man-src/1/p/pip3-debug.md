---
title: "pip3-debug(1)"
name: "pip3-debug"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-debug/"
description: "pip3-debug – description of pip3 debug command"
---

<p>pip3-debug – description of pip3 debug command</p> <h2>DESCRIPTION</h2>
<p>Display debug information.</p>
 <h2>USAGE</h2> 
<pre>python -m pip debug &lt;options&gt;
</pre>
<p><b>Warning:</b></p> <p>This command is only meant for debugging. Its options and outputs are provisional and may change without notice.</p><h2>OPTIONS</h2> <dl> 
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
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
