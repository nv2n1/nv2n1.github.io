---
title: "XML::Handler::Subs(3)"
name: "xml-handler-subs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-handler-subs/"
description: "XML::Handler::Subs – a PerlSAX handler base class for calling user-defined subs"
---

<p>XML::Handler::Subs – a PerlSAX handler base class for calling user-defined subs</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Handler::Subs;
 package MyHandlers;
 use vars qw{ @ISA };
 sub s_NAME { my ($self, $element) = @_ };
 sub e_NAME { my ($self, $element) = @_ };
 $self-&gt;{Names};    # an array of names
 $self-&gt;{Nodes};    # an array of $element nodes
 $handler = MyHandlers-&gt;new();
 $self-&gt;in_element($name);
 $self-&gt;within_element($name);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Handler::Subs&quot; is a base class for PerlSAX handlers. &quot;XML::Handler::Subs&quot; is subclassed to implement complete behavior and to add element-specific handling.</p>
<p>Each time an element starts, a method by that name prefixed with `s_' is called with the element to be processed. Each time an element ends, a method with that name prefixed with `e_' is called. Any special characters in the element name are replaced by underscores.</p>
<p>Subclassing XML::Handler::Subs in this way is similar to XML::Parser's Subs style.</p>
<p>XML::Handler::Subs maintains a stack of element names, `&quot;$self-&quot;{Names}', and a stack of element nodes, `&quot;$self-&quot;{Nodes}&gt;' that can be used by subclasses. The current element is pushed on the stacks before calling an element-name start method and popped off the stacks after calling the element-name end method. The `&quot;in_element()&quot;' and `&quot;within_element()&quot;' calls use these stacks.</p>
<p>If the subclass implements `&quot;start_document()&quot;', `&quot;end_document()&quot;', `&quot;start_element()&quot;', and `&quot;end_element()&quot;', be sure to use `&quot;SUPER::&quot;' to call the the superclass methods also. See <b><a href="/docs/linux/man/1-perlobj/">perlobj</a></b>(1) for details on SUPER::. `&quot;SUPER::start_element()&quot;' and `&quot;SUPER::end_element()&quot;' return 1 if an element-name method is called, they return 0 if no method was called.</p>
<p>XML::Handler::Subs does not implement any other PerlSAX handlers.</p>
<p>XML::Handler::Subs supports the following methods:</p>
<dl> 
<dt>new( <i>OPTIONS</i> )</dt> 
<dd>A basic `&quot;new()&quot;' method. `&quot;new()&quot;' takes a list of key, value pairs or a hash and creates and returns a hash with those options; the hash is blessed into the subclass.</dd> 
<dt>in_element($name)</dt> 
<dd>Returns true if `$name' is equal to the name of the innermost currently opened element.</dd> 
<dt>within_element($name)</dt> 
<dd>Returns the number of times the `$name' appears in Names.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>PerlSAX.pod</b>(3)</p>
