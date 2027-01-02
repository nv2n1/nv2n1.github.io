---
title: "Web::Machine(3)"
name: "web-machine"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-machine/"
description: "Web::Machine – A Perl port of Webmachine"
---

<p>Web::Machine – A Perl port of Webmachine</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use warnings;
  use Web::Machine;
  {
      package HelloWorld::Resource;
      use strict;
      use warnings;
      use parent 'Web::Machine::Resource';
      sub content_types_provided { [{ 'text/html' =&gt; 'to_html' }] }
      sub to_html {
          q{&lt;html&gt;
              &lt;head&gt;
                  &lt;title&gt;Hello World Resource&lt;/title&gt;
              &lt;/head&gt;
              &lt;body&gt;
                  &lt;h1&gt;Hello World&lt;/h1&gt;
              &lt;/body&gt;
           &lt;/html&gt;}
      }
  }
  Web::Machine-&gt;new( resource =&gt; 'HelloWorld::Resource' )-&gt;to_app;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Web::Machine&quot; provides a RESTful web framework modeled as a state machine. You define one or more resource classes. Each resource represents a single RESTful URI end point, such as a user, an email, etc. The resource class can also be the target for &quot;POST&quot; requests to create a new user, email, etc.</p>
<p>Each resource is a state machine, and each request for a resource is handled by running the request through that state machine.</p>
<p>&quot;Web::Machine&quot; is built on top of Plack, but it handles the full request and response cycle.</p>
<p>See Web::Machine::Manual for more details on using &quot;Web::Machine&quot; in general, and how &quot;Web::Machine&quot; and Plack interact.</p>
<p>This is a port of Webmachine &lt;https://github.com/basho/webmachine&gt;, actually it is much closer to the Ruby version &lt;https://github.com/seancribbs/webmachine-ruby&gt;, with a little bit of the JavaScript version &lt;https://github.com/tautologistics/nodemachine&gt; and even some of the Python version &lt;https://github.com/benoitc/pywebmachine&gt; thrown in for good measure.</p>
<p>You can learn a bit about Web::Machine's history from the slides for my 2012 YAPC::NA talk &lt;https://speakerdeck.com/stevan_little/rest-from-the-trenches&gt;.</p>
<p>To learn more about Webmachine, take a look at the links in the SEE ALSO section.</p> <h2>METHODS</h2>
<p>NOTE: This module is a Plack::Component subclass and so follows the interface set forward by that module.</p>
<dl> 
<dt>&quot;new( resource =&gt; $resource_classname, ?resource_args =&gt; $arg_list, ?tracing =&gt; 1|0, ?streaming =&gt; 1|0, ?request_class =&gt; $request_class )&quot;</dt> 
<dd>The constructor expects to get a $resource_classname, which it will use to load and create an instance of the resource class. If that class requires any additional arguments, they can be specified with the &quot;resource_args&quot; parameter. The contents of the &quot;resource_args&quot; parameter will be made available to the init() method of &quot;Web::Machine::Resource&quot;. <p>The &quot;new&quot; method can also take an optional &quot;tracing&quot; parameter which it will pass on to Web::Machine::FSM and an optional &quot;streaming&quot; parameter, which if true will run the request in a PSGI &lt;http://plackperl.org/&gt; streaming response. This can be useful if you need to run your content generation asynchronously.</p> <p>The optional &quot;request_class&quot; parameter accepts the name of a module that will be used as the request object. The module must be a class that inherits from Plack::Request. Use this if you have a subclass of Plack::Request that you would like to use in your Web::Machine::Resource.</p> </dd> 
<dt>inflate_request( $env )</dt> 
<dd>This takes a raw PSGI $env and inflates it into a Plack::Request instance. By default this also uses HTTP::Headers::ActionPack to inflate the headers of the request to be complex objects.</dd> 
<dt>&quot;create_fsm&quot;</dt> 
<dd>This will create the Web::Machine::FSM object to run. It will get passed the value of the &quot;tracing&quot; constructor parameter.</dd> 
<dt>create_resource( $request )</dt> 
<dd>This will create the Web::Machine::Resource instance using the class specified in the &quot;resource&quot; constructor parameter. It will pass in the $request object and call &quot;new_response&quot; on the $request object to get a Plack::Response instance.</dd> 
<dt>finalize_response( $response )</dt> 
<dd>Given a $response which is a Plack::Response object, this will finalize it and return a raw PSGI response.</dd> 
<dt>call( $env )</dt> 
<dd>This is the &quot;call&quot; method overridden from the Plack::Component superclass.</dd>
</dl> <h2>DEBUGGING</h2>
<p>If you set the &quot;WM_DEBUG&quot; environment variable to 1 we will print out information about the path taken through the state machine to STDERR.</p>
<p>If you set &quot;WM_DEBUG&quot; to &quot;diag&quot; then debugging information will be printed using Test::More's diag() sub instead.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>The diagram - &lt;https://github.com/Webmachine/webmachine/wiki/Diagram&gt;</dt> 
 
<dt>Original Erlang - &lt;https://github.com/basho/webmachine&gt;</dt> 
 
<dt>Ruby port - &lt;https://github.com/seancribbs/webmachine-ruby&gt;</dt> 
 
<dt>Node JS port - &lt;https://github.com/tautologistics/nodemachine&gt;</dt> 
 
<dt>Python port - &lt;https://github.com/benoitc/pywebmachine&gt;</dt> 
 
<dt>2012 YAPC::NA slides - &lt;https://speakerdeck.com/stevan_little/rest-from-the-trenches&gt;</dt> 
 
<dt>an elaborate machine is indispensable: a blog post by Justin Sheehy - &lt;http://blog.therestfulway.com/2008/09/webmachine-is-resource-server-for-web.html&gt;</dt> 
 
<dt>Resources, For Real This Time (with Webmachine): a video by Sean Cribbs - &lt;http://www.youtube.com/watch?v=odRrLK87s_Y&gt;</dt> 

</dl> <h2>SUPPORT</h2>
<p>bugs may be submitted through &lt;https://github.com/houseabsolute/webmachine-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Andreas Marienborg &lt;andreas.marienborg@gmail.com&gt;</li> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</li> <li>Carlos Fernando Avila Gratz &lt;cafe@q1software.com&gt;</li> <li>Fayland Lam &lt;fayland@gmail.com&gt;</li> <li>George Hartzell &lt;hartzell@alerce.com&gt;</li> <li>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>John SJ Anderson &lt;genehack@genehack.org&gt;</li> <li>Mike Raynham &lt;enquiries@mikeraynham.co.uk&gt;</li> <li>Nathan Cutler &lt;ncutler@suse.cz&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Stevan Little &lt;stevan.little@gmail.com&gt;</li> <li>Thomas Sibley &lt;tsibley@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
