---
title: "Config::Model::Exception(3)"
name: "config-model-exception"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-exception/"
description: "Config::Model::Exception – Exception mechanism for configuration model"
---

<p>Config::Model::Exception – Exception mechanism for configuration model</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code>  use  Config::Model::Exception;
  # later
  my $kaboom = 1;
  Config::Model::Exception::Model-&gt;throw(
      error  =&gt; "Went kaboom",
      object =&gt; $self
  ) if $kaboom;</code></pre><h2>DESCRIPTION</h2>
<p>This module creates exception classes used by Config::Model.</p>
<p>All exception class name begins with &quot;Config::Model::Exception&quot;</p>
<p>The exception classes are:</p>
<dl> 
<dt>&quot;Config::Model::Exception&quot;</dt> 
<dd>Base class. It accepts an &quot;object&quot; argument. The user must pass the reference of the object where the exception occurred. The object name is used to generate the error message.</dd>
</dl>

<pre>  TODO: list all exception classes and hierarchy.
</pre> <h2>How to get trace</h2>
<p>By default, most of the exceptions do not print out the stack trace. For debug purpose, you can force a stack trace for all exception classes:</p>

<pre>  Config::Model::Exception-&gt;Trace(1) ;
</pre> <h2>AUTHOR</h2>
<p>Dominique Dumont, (ddumont at cpan dot org)</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Instance, Config::Model::Node, Config::Model::Value</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
