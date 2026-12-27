---

title: "globus_callout(3)"
name: "globus_callout"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_callout/"
description: "globus_callout – Globus Callout API"
---

<p>globus_callout – Globus Callout API</p>
<p> <br/> - Globus Callout API.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Activation Callback API Activation. Callout Handle Operations Manage a Globus Callout Handle structure. Callout Configuration Register callouts. Callout Invocation Invoke callouts. Callout Constants Constants.</p><h2>Detailed Description</h2>
<p>Globus Callout API.</p>
<p>This API is intended to ease integration of configurable callouts into the Grid Community Toolkit and to provide a platform independent way of dealing with runtime loadable functions. It (hopefully) achieves this goal by providing the following functionality:</p>

<dl> 
<dt>•</dt> 
<dd>It provides a function for reading callout configuration files. Files are assumed to have the following format:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Anything after a # is assumed to be a comment</dd> 
<dt> •</dt> 
<dd>Blanks lines are ignored</dd> 
<dt> •</dt> 
<dd>Lines specifying callouts have the format</dd>
</dl>

<pre>       abstract type           library         symbol
</pre>
<dl> 
<dt> •</dt> 
<dd>where <i>abstract type</i> denotes the type of callout, e.g. globus_gram_jobmanager_authz, <i>library</i> denotes the library the callout can be found in and <i>symbol</i> denotes the function name of the callout.</dd>
</dl>
<ul> <li>It provides a API function for registering callouts</li> <li>All callouts are assumed to have the function signature globus_result_t callout_func(va_list ap)</li> <li>It provides a function for calling a callout given an abstract type. If multiple callouts are defined for the same abstract type then all callouts for the abstract type will be called. Implementers should not rely on any correlation between the order of configuration and the order of invocation of callouts of the same abstract type.</li>
</ul>
<p>Any program that uses Globus Callout functions must include the <b>globus_callout.h</b> header</p>

<p>Function Categories</p>
<ul> <li><b>Activation</b></li> <li><b>Callout Handle Operations</b></li> <li><b>Callout Configuration</b></li> <li><b>Callout Invocation</b></li> <li><b>Callout Constants</b></li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_callout from the source code.</p>
