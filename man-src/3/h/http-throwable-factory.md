---
title: "HTTP::Throwable::Factory(3)"
name: "http-throwable-factory"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable-factory/"
description: "HTTP::Throwable::Factory – a factory that throws HTTP::Throwables for you"
---

<p>HTTP::Throwable::Factory – a factory that throws HTTP::Throwables for you</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>OVERVIEW</h2>
<p>HTTP::Throwable is a role that makes it easy to build exceptions that, once thrown, can be turned into PSGI-style HTTP responses. Because HTTP::Throwable and all its related roles are, well, roles, they can't be instantiated or thrown directly. Instead, they must be built into classes first. HTTP::Throwable::Factory takes care of this job, building classes out of the roles you need for the exception you want to throw.</p>
<p>You can use the factory to either <i>build</i> or <i>throw</i> an exception of either a <i>generic</i> or <i>specific</i> type. Building and throwing are very similar -- the only difference is whether or not the newly built object is thrown or returned. To throw an exception, use the &quot;throw&quot; method on the factory. To return it, use the &quot;new_exception&quot; method. In the examples below, we'll just use &quot;throw&quot;.</p>
<p>To throw a generic exception -- one where you must specify the status code and reason, and any other headers -- you pass &quot;throw&quot; a hashref of arguments that will be passed to the exception class's constructor.</p>

<pre>  HTTP::Throwable::Factory-&gt;throw({
      status_code =&gt; 301,
      reason      =&gt; 'Moved Permanently',
      additional_headers =&gt; [
        Location =&gt; '/new',
      ],
  });
</pre>
<p>To throw a specific type of exception, include an exception type identifier, like this:</p>

<pre>  HTTP::Throwable::Factory-&gt;throw(MovedPermanently =&gt; { location =&gt; '/new' });
</pre>
<p>The type identifier is (by default) the end of a role name in the form &quot;HTTP::Throwable::Role::Status::IDENTIFIER&quot;. The full list of such included roles is given in the HTTP::Throwable docs.</p> <h3>Exports</h3>
<p>You can import routines called &quot;http_throw&quot; and &quot;http_exception&quot; that work like the &quot;throw&quot; and &quot;new_exception&quot; methods, respectively, but are not called as methods. For example:</p>

<pre>  use HTTP::Throwable::Factory 'http_exception';
  builder {
      mount '/old' =&gt; http_exception('Gone'),
  };
</pre> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SUBCLASSING</h2>
<p>One of the big benefits of using HTTP::Throwable::Factory is that you can subclass it to change the kind of exceptions it provides.</p>
<p>If you subclass it, you can change its behavior by overriding the following methods -- provided in the order of likelihood that you'd want to override them, most likely first.</p> <h3>extra_roles</h3>
<p>This method returns a list of role names that will be included in any class built by the factory. By default, it includes only HTTP::Throwable::Role::TextBody to satisfy HTTP::Throwable's requirements for methods needed to build a body.</p>
<p>This is the method you're most likely to override in a subclass.</p> <h3>roles_for_ident</h3> <h3>roles_for_status_code</h3> <h3>roles_for_no_ident</h3>
<p>This methods convert the exception type identifier to a role to apply. For example, if you call:</p>

<pre>  Factory-&gt;throw(NotFound =&gt; { ... })
</pre>
<p>...then &quot;roles_for_ident&quot; is called with &quot;NotFound&quot; as its argument. &quot;roles_for_status_code&quot; is used if the string is three ASCII digits.</p>
<p>If &quot;throw&quot; is called <i>without</i> a type identifier, &quot;roles_for_no_ident&quot; is called.</p>
<p>By default, &quot;roles_for_ident&quot; returns &quot;HTTP::Throwable::Role::Status::$ident&quot; and &quot;roles_for_no_ident&quot; returns HTTP::Throwable::Role::Generic and HTTP::Throwable::Role::BoringText.</p> <h3>base_class</h3>
<p>This is the base class that will be subclassed and into which all the roles will be composed. By default, it is Moo::Object, the universal base Moo class.</p> <h3>core_roles</h3>
<p>This method returns the roles that are expected to be applied to every HTTP::Throwable exception. This method's results might change over time, and you are encouraged <i></i><b><i>not</i></b><i></i> to alter it.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
