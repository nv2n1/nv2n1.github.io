---
title: "configure(3)"
name: "configure"
section: "3"
letter: "c"
url: "/docs/linux/man/3-configure/"
description: "nx::configure – Get and set configuration options on the object system"
---

<p>nx::configure – Get and set configuration options on the object system</p> <h2>SYNOPSIS</h2>
<p>configure option ?arg?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>configure</b> <i>option</i> ?<i>arg</i>?</dt> 
<dd>This command sets and retrieves options for the NX object system. Legal configuration options are:</dd>
</dl> <ul> <li><b>defaultMethodCallProtection</b> returns the currently active call-protection level used as default for newly defined method implementations (if not specified explicitly by a method definition), if <i>arg</i> is not provided. If <i>arg</i> is set, this default call-protection level is re-set to any of the available ones: <b>public</b>, <b>private</b>, <b>protected</b>.</li> <li><b>defaultAccessor</b> returns the currently active call-protection level used as the default for newly defined properties (if not specified explicitly by a property definition), if <i>arg</i> is not provided. If <i>arg</i> is set, this default call-protection level is re-set to any of the following values: <b>public</b>, <b>private</b>, <b>protected</b>, or <b>none</b>. <b>none</b> indicates that no accessors (getter/setter methods) will be generated for newly defined properties, if not requested explicitly.</li>
</ul> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2014-16 Stefan Sobernig &lt;stefan.sobernig@wu.ac.at&gt;, Gustaf Neumann &lt;gustaf.neumann@wu.ac.at&gt;; available under the Creative Commons Attribution 3.0 Austria license (CC BY 3.0 AT).
</pre>
