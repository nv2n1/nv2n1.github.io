---
title: "Devel::MAT::Context(3)"
name: "devel-mat-context"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-context/"
description: "\"Devel::MAT::Context\" – represent a single call context state"
---

<p>&quot;Devel::MAT::Context&quot; – represent a single call context state</p> <h2>DESCRIPTION</h2>
<p>Objects in this class represent a single level of state from the call context. These contexts represent function calls between perl functions.</p> <h2>COMMON METHODS</h2> <h3>gimme</h3>
<pre>   $gimme = $ctx-&gt;gimme;
</pre>
<p>Returns the gimme value of the call context.</p> <h3>file</h3> <h3>line</h3> <h3>location</h3>
<pre>   $file = $ctx-&gt;file;
   $line = $ctx-&gt;line;
   $location = $ctx-&gt;location;
</pre>
<p>Returns the file, line or location as (&quot;FILE line LINE&quot;).</p> <h2>Devel::MAT::Context::SUB</h2>
<p>Represents a context which is a subroutine call.</p> <h3>cv</h3>
<pre>   $cv = $ctx-&gt;cv;
</pre>
<p>Returns the CV which this call is to.</p> <h3>args</h3>
<pre>   $args = $ctx-&gt;args;
</pre>
<p>Returns the arguments AV which represents the @_ argument array.</p> <h3>olddepth</h3>
<pre>   $olddepth = $ctx-&gt;olddepth;
</pre>
<p>Returns the old depth of the context (that is, the depth the CV would be at after this context returns).</p> <h3>depth</h3>
<pre>   $depth = $ctx-&gt;depth;
</pre>
<p>Returns the actual depth of the context. This is inferred at load time by considering the &quot;olddepth&quot; of the next inner-nested call to the same CV, or from the actual &quot;depth&quot; of the CV is no other call exists.</p> <h2>Devel::MAT::Context::TRY</h2>
<p>Represents a context which is a block &quot;eval {}&quot; call.</p> <h2>Devel::MAT::Context::EVAL</h2>
<p>Represents a context which is a string &quot;eval EXPR&quot; call.</p> <h3>code</h3>
<pre>   $sv = $ctx-&gt;code;
</pre>
<p>Returns the SV containing the text string being evaluated.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
