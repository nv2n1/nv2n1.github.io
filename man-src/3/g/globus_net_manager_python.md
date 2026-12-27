---

title: "globus_net_manager_python(3)"
name: "globus_net_manager_python"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_net_manager_python/"
description: "globus_net_manager_python – Python Module"
---

<p>globus_net_manager_python – Python Module</p>
<p> <br/> - Net Manager Python Module.</p>
  <h2>Detailed Description</h2>
<p>Net Manager Python Module.</p>
<p>The Net Manager Python module is an example module that provides basic Python language bindings to the Network Manager callout functionality. To use this example, define a python module that implements the some subset of the following functions:</p>

<pre>def pre_listen(task_id, transport, attrs):
    # return list of (scope, name, value) tuples or None
def post_listen(task_id, transport, local_contact, attrs):
    # return a tuple containing (local_contact_out, [(scope, name, value),...])
def end_listen(task_id, transport, local_contact, attrs):
    # return a list of (scope, name, value) tuples or None
def pre_accept(task_id, transport, local_contact, attrs):
    # return list of (scope, name, value) tuples or None
def post_accept(task_id, transport, local_contact, remote_contact, attrs):
    # return list of (scope, name, value) tuples or None
def pre_connect(task_id, transport, remote_contact, attrs):
    # return a tuple containing (remote_contact_out, [(scope, name, value),...])
def post_connect(task_id, transport, local_contact, remote_contact, attrs):
    # return list of (scope, name, value) tuples or None
def pre_close(task_id, transport, local_contact, remote_contact, attrs):
    # return None
def post_close(task_id, transport, local_contact, remote_contact, attrs):
    # return None
</pre>
<p> <br/> The <i>task_id</i>, <i>transport</i>, <i>local_contact</i>, and <i>remote_contact</i> parameters to these functions are all string objects. The <i>attrs</i> parameter to these functions are lists of 3-tuples (scope, name, value).</p>

<p>To use this with the GridFTP server, add a file containing the following to the GridFTP configuration directory /etc/gridftp.d:</p>

<pre>$PYTHONPATH PATH
xnetmgr &quot;manager=python;pymod=MODULE_NAME;&quot;
</pre>
<p> <br/> Where 'PATH' is the directory containing your module and 'MODULE_NAME' is the name of the python module that you would use to import it (i.e. without the '.py' extension). So a module '/usr/local/globus/routeman.py' would require</p>

<pre>$PYTHONPATH /usr/local/globus
xnetmgr &quot;manager=python;pymod=routeman;&quot;
</pre>
<p>To use this with the XIO module directly, set the string options manager=python;pymod=routeman;. You'll need to set the PYTHONPATH environment variable elsewhere.</p>

<p>To configure the network manager to use this module directly without XIO, set the &quot;pymod&quot; attribute in the &quot;python&quot; scope to the name of the python module to import and use. For example:</p>

<pre>globus_net_manager_attr_init(
    &amp;attr,
    &quot;python&quot;,
    &quot;pymod&quot;,
    &quot;routeman&quot;);
</pre>
<p> <br/> and pass this to the context functions.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_net_manager from the source code.</p>
