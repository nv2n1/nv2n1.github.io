---
title: "MooseX::Storage::Deferred(3)"
name: "moosex-storage-deferred"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-deferred/"
description: "MooseX::Storage::Deferred – A role for indecisive programmers"
---

<p>MooseX::Storage::Deferred – A role for indecisive programmers</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  use MooseX::Storage;
  with 'MooseX::Storage::Deferred';
  has 'x' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  has 'y' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  1;
  my $p = Point-&gt;new(x =&gt; 10, y =&gt; 10);
  ## methods to freeze/thaw into
  ## a specified serialization format
  ## (in this case JSON)
  # pack the class into a JSON string
  $p-&gt;freeze({ format =&gt; 'JSON' }); # { "__CLASS__" : "Point", "x" : 10, "y" : 10 }
  # pack the class into a JSON string using parameterized JSONpm role
  $p-&gt;freeze({ format =&gt; [ JSONpm =&gt; { json_opts =&gt; { pretty =&gt; 1 } } ] });
  # unpack the JSON string into a class
  my $p2 = Point-&gt;thaw(
      '{ "__CLASS__" : "Point", "x" : 10, "y" : 10 }',
      { format =&gt; 'JSON' }
  );</code></pre><h2>DESCRIPTION</h2>
<p>This role is designed for those times when you need to serialize into many different formats or I/O options.</p>
<p>It basically allows you to choose the format and IO options only when you actually use them (see the SYNOPSIS for more info)</p> <h2>SUPPORTED FORMATS</h2>
<dl> 
<dt><i>JSON</i></dt> 
 
<dt><i>JSONpm</i></dt> 
 
<dt><i>YAML</i></dt> 
 
<dt><i>Storable</i></dt> 

</dl> <h2>SUPPORTED I/O</h2>
<dl> 
<dt><i>File</i></dt> 
 
<dt><i>AtomicFile</i></dt> 

</dl>
<p><b>NOTE:</b> The <b>StorableFile</b> I/O option is not supported, this is because it does not mix well with options who also have a &quot;thaw&quot; and &quot;freeze&quot; methods like this. It is possible to probably work around this issue, but I don't currently have the need for it. If you need this supported, talk to me and I will see what I can do.</p> <h2>METHODS</h2>
<dl> 
<dt><b>freeze ($type_desc)</b></dt> 
 
<dt><b>thaw ($data, </b><b>$type_desc</b><b>)</b></dt> 
 
<dt><b>load ($filename, </b><b>$type_desc</b><b>)</b></dt> 
 
<dt><b>store ($filename, </b><b>$type_desc</b><b>)</b></dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
