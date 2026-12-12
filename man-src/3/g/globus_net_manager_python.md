---

title: "globus_net_manager_python(3)"
name: "globus_net_manager_python"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_net_manager_python/"
description: "Python Module - Net Manager Python Module. Net Manager Python Module. The Net Manager Python module is an example module that provides basic Python language..."
---

Python Module - 

 Net Manager Python Module. Net Manager Python Module. 

 The Net Manager Python module is an example module that provides basic Python language bindings to the Network Manager callout functionality. To use this example, define a python module that implements the some subset of the following functions: 

 <pre><code>
1 def pre_listen(task_id, transport, attrs) : 2 #return list of(scope, name, value)
tuples or None 3 def post_listen(task_id, transport, local_contact, attrs) : 4 #return a tuple containing(local_contact_out, [ (scope, name, value), ... ]) 5 def end_listen(task_id, transport, local_contact, attrs) : 6 #return a list of(scope, name, value)
tuples or None 7 def pre_accept(task_id, transport, local_contact, attrs) : 8 #return list of(scope, name, value)
tuples or None 9 def post_accept(task_id, transport, local_contact, remote_contact, attrs) : 10 #return list of(scope, name, value)
tuples or None 11 def pre_connect(task_id, transport, remote_contact, attrs) : 12 #return a tuple containing(remote_contact_out, [ (scope, name, value), ... ]) 13 def post_connect(task_id, transport, local_contact, remote_contact, attrs) : 14 #return list of(scope, name, value)
tuples or None 15 def pre_close(task_id, transport, local_contact, remote_contact, attrs) : 16 #return None
    17 def post_close(task_id, transport, local_contact, remote_contact, attrs) : 18 #return None
</code></pre> 

 
&nbsp;The&nbsp;<i>task_id</i>,&nbsp;<i>transport</i>,&nbsp;<i>local_contact</i>, and&nbsp;<i>remote_contact</i>&nbsp;parameters to these functions are all string objects. The&nbsp;<i>attrs</i>&nbsp;parameter to these functions are lists of 3-tuples&nbsp;(scope, name, value). 

 To use this with the GridFTP server, add a file containing the following to the GridFTP configuration directory /etc/grid

<a HREF="ftp://ftp.d">ftp.d</a>: 

 <pre>
$PYTHONPATH PATH
xnetmgr &quot;manager=python;pymod=MODULE_NAME;&quot;
</pre> 

 
&nbsp;Where&nbsp;'PATH'&nbsp;is the directory containing your module and&nbsp;'MODULE_NAME'&nbsp;is the name of the python module that you would use to import it&nbsp;(i.e. without the&nbsp;'.py'&nbsp;extension). So a module&nbsp;'/usr/local/globus/routeman.py'&nbsp;would require&nbsp; 

 <pre>
$PYTHONPATH /usr/local/globus
xnetmgr &quot;manager=python;pymod=routeman;&quot;
</pre> 

 

 To use this with the XIO module directly, set the string options manager=python;pymod=routeman;. You'll need to set the PYTHONPATH environment variable elsewhere. 

 To configure the network manager to use this module directly without XIO, set the 'pymod' attribute in the 'python' scope to the name of the python module to import and use. For example: 

 <pre>
globus_net_manager_attr_init(
    &amp;attr,
    &quot;python&quot;,
    &quot;pymod&quot;,
    &quot;routeman&quot;);
</pre> 

 
&nbsp;and pass this to the context functions.&nbsp;

<h2>Author</h2>

 

 Generated automatically by Doxygen for globus_net_manager from the source code.
