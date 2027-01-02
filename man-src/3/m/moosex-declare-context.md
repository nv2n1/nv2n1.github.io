---
title: "MooseX::Declare::Context(3)"
name: "moosex-declare-context"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-declare-context/"
description: "MooseX::Declare::Context – Per-keyword declaration context"
---

<p>MooseX::Declare::Context – Per-keyword declaration context</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>This is not a subclass of Devel::Declare::Context::Simple, but it will delegate all default methods and extend it with some attributes and methods of its own.</p>
<p>A context object will be instantiated for every keyword that is handled by MooseX::Declare. If handlers want to communicate with other handlers (for example handlers that will only be setup inside a namespace block) it must do this via the generated code.</p>
<p>In addition to all the methods documented here, all methods from Devel::Declare::Context::Simple are available and will be delegated to an internally stored instance of it.</p> <h2>ATTRIBUTES</h2> <h3>caller_file</h3>
<p>A required &quot;Str&quot; containing the file the keyword was encountered in.</p> <h3>preamble_code_parts</h3>
<p>An &quot;ArrayRef&quot; of &quot;CodePart&quot;s that will be used as preamble. A preamble in this context means the beginning of the generated code.</p> <h3>scope_code_parts</h3>
<p>These parts will come before the actual body and after the &quot;preamble_code_parts&quot;. It is an &quot;ArrayRef&quot; of &quot;CodePart&quot;s.</p> <h3>cleanup_code_parts</h3>
<p>An &quot;ArrayRef&quot; of &quot;CodePart&quot;s that will not be directly inserted into the code, but instead be installed in a handler that will run at the end of the scope so you can do namespace cleanups and such.</p> <h3>stack</h3>
<p>An &quot;ArrayRef&quot; that contains the stack of handlers. A keyword that was only setup inside a scoped block will have the blockhandler be put in the stack.</p> <h2>METHODS</h2> <h3>add_preamble_code_parts(CodePart @parts)</h3>
<pre>  Object-&gt;add_preamble_code_parts (CodeRef @parts)
</pre>
<p>See &quot;add_cleanup_code_parts&quot;.</p> <h3>add_scope_code_parts(CodePart @parts)</h3>
<pre>  Object-&gt;add_scope_code_parts    (CodeRef @parts)
</pre>
<p>See &quot;add_cleanup_code_parts&quot;.</p> <h3>add_cleanup_code_parts(CodePart @parts)</h3>
<pre>  Object-&gt;add_cleanup_code_parts  (CodeRef @parts)
</pre>
<p>For these three methods please look at the corresponding *_code_parts attribute in the list above. These methods are merely convenience methods that allow adding entries to the code part containers.</p> <h3>inject_code_parts_here</h3>
<pre>  True Object-&gt;inject_code_parts_here (CodePart @parts)
</pre>
<p>Will inject the passed &quot;CodePart&quot;s at the current position in the code.</p> <h3>peek_next_char</h3>
<pre>  Str Object-&gt;peek_next_char ()
</pre>
<p>Will return the next char without stripping it from the stream.</p> <h3>inject_code_parts</h3>
<pre>  Object-&gt;inject_code_parts (
      Bool    :$inject_cleanup_code_parts,
      CodeRef :$missing_block_handler
  )
</pre>
<p>This will inject the code parts from the attributes above at the current position. The preamble and scope code parts will be inserted first. Then then call to the cleanup code will be injected, unless the options contain a key named &quot;inject_cleanup_code_parts&quot; with a false value.</p>
<p>The &quot;inject_if_block&quot; method will be called if the next char is a &quot;{&quot; indicating a following block.</p>
<p>If it is not a block, but a semi-colon is found and the options contained a &quot;missing_block_handler&quot; key was passed, it will be called as method on the context object with the code to inject and the options as arguments. All options that are not recognized are passed through to the &quot;missing_block_handler&quot;. You are well advised to prefix option names in your extensions.</p> <h2>TYPES</h2> <h3>BlockCodePart</h3>
<p>An &quot;ArrayRef&quot; with at least one element that stringifies to either &quot;BEGIN&quot; or &quot;END&quot;. The other parts will be stringified and used as the body for the generated block. An example would be this compiletime role composition:</p>

<pre>  ['BEGIN', 'with q{ MyRole }']
</pre> <h3>CodePart</h3>
<p>A part of code represented by either a &quot;Str&quot; or a &quot;BlockCodePart&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Declare</li> <li>Devel::Declare</li> <li>Devel::Declare::Context::Simple</li>
</ul> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
