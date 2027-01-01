---
title: "Params::ValidationCompiler::Exceptions(3)"
name: "params-validationcompiler-exceptions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-validationcompiler-exceptions/"
description: "Params::ValidationCompiler::Exceptions – Defines exceptions thrown by Params::ValidationCompiler"
---

<p>Params::ValidationCompiler::Exceptions – Defines exceptions thrown by Params::ValidationCompiler</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>DESCRIPTION</h2>
<p>This module defines the following exceptions:</p> <h3>Params::ValidationCompiler::Exception::BadArguments</h3>
<p>Exception thrown when @_ does not contain a hash or hashref.</p> <h3>Params::ValidationCompiler::Exception::Named::Extra</h3>
<p>Exception thrown when @_ contains unexpected extra named arguments.</p> <h3>Params::ValidationCompiler::Exception::Named::Required</h3>
<p>Exception thrown when a required named parameter is not passed.</p> <h3>Params::ValidationCompiler::Exception::Positional::Extra</h3>
<p>Exception thrown when @_ contains unexpected extra arguments.</p> <h3>Params::ValidationCompiler::Exception::Positional::Required</h3>
<p>Exception thrown when a required positional parameter is not passed.</p> <h3>Params::ValidationCompiler::Exception::ValidationFailedForMooseTypeConstraint</h3>
<p>Exception thrown when a Moose type constraint check fails. This class provides the following methods:</p>
<p><i></i><i>$e</i><i>-&gt;parameter</i></p>
<p>This returns a string describing the parameter, something like &quot;The 'foo' parameter&quot; or &quot;Parameter #1&quot;.</p>
<p><i></i><i>$e</i><i>-&gt;value</i></p>
<p>This is the value that failed the type constraint check.</p>
<p><i></i><i>$e</i><i>-&gt;type</i></p>
<p>This is the type constraint object that did not accept the value.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Params-ValidationCompiler/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Params-ValidationCompiler can be found at &lt;https://github.com/houseabsolute/Params-ValidationCompiler&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 - 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
