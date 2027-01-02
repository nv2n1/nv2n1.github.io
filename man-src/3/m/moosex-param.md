---
title: "MooseX::Param(3)"
name: "moosex-param"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-param/"
description: "MooseX::Param – Simple role to provide a standard param method"
---

<p>MooseX::Param – Simple role to provide a standard param method</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Template::System;
  use Moose;
  
  with 'MooseX::Param';
  
  # ...
  
  my $template = My::Template::System-&gt;new(
      params =&gt; { 
          foo =&gt; 10,
          bar =&gt; 20,
          baz =&gt; 30,
      }
  );
  
  # fetching params
  $template-&gt;param('foo'); # 10
  
  # getting list of params
  $template-&gt;param(); # foo, bar, baz
  
  # setting params
  $template-&gt;param(foo =&gt; 30, bar =&gt; 100);</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple Moose role which provides a CGI like &quot;param&quot; method.</p>
<p>I found that I had written this code over and over and over and over again, and each time it was the same. So I thought, why not put it in a role?</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><i>params</i></dt> 
<dd>This role provides a &quot;params&quot; attribute which has a read-only accessor, and a HashRef type constraint. It also adds a builder method (see &quot;init_params&quot; method below) to properly initialize it.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>params</b></dt> 
<dd>Return the HASH ref in which the parameters are stored.</dd> 
<dt><b>param</b></dt> 
<dd>This is your standard CGI style &quot;param&quot; method. If passed no arguments, it will return a list of param names. If passed a single name argument it will return the param associated with that name. If passed a key value pair (or set of key value pairs) it will assign them into the params.</dd> 
<dt><i>init_params</i></dt> 
<dd>This is the <i>params</i> attribute &quot;builder&quot; option, so it is called the params are initialized. <p><b>NOTE:</b> You can override this by defining your own version in your class, because local class methods beat role methods in composition.</p> </dd> 
<dt><b>meta</b></dt> 
<dd>Returns the role metaclass.</dd>
</dl> <h2>SIMILAR MODULES</h2>
<p>The &quot;param&quot; method can be found in several other modules, such as CGI, CGI::Application and HTML::Template to name a few. This is such a common Perl idiom that I felt it really deserved it's own role (if for nothing more than I was sick of re-writing and copy-pasting it all the time).</p>
<p>There are also a few modules which attempt to solve the same problem as this module. Those are:</p>
<dl> 
<dt>Class::Param</dt> 
<dd>This module is much more ambitious than mine, and provides much deeper functionality. For most of my purposes, this module would have been overkill, but if you need really sophisticated param handling and the ability to provide several different APIs (tied, etc), this module is probably the way to go.</dd> 
<dt>Mixin::ExtraFields::Param</dt> 
<dd>This module is very similar to mine, but for a different framework. It works with the Mixin::ExtraFields framework.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
