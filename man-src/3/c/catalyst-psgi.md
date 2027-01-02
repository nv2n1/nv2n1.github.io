---
title: "Catalyst::PSGI(3)"
name: "catalyst-psgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-psgi/"
description: "Catalyst::PSGI – How Catalyst and PSGI work together"
---

<p>Catalyst::PSGI – How Catalyst and PSGI work together</p> <h2>SYNOPSIS</h2>
<p>The PSGI specification defines an interface between web servers and Perl-based web applications and frameworks. It supports the writing of portable applications that can be run using various methods (as a standalone server, or using mod_perl, FastCGI, etc.). Plack is an implementation of the PSGI specification for running Perl applications.</p><p>Catalyst used to contain an entire set of "Catalyst::Engine::XXXX" classes to handle various web servers and environments (e.g. CGI, FastCGI, mod_perl) etc.</p><p>This has been changed in Catalyst 5.9 so that all of that work is done by Catalyst implementing the PSGI specification, using Plack's adaptors to implement that functionality.</p><p>This means that we can share common code, and share fixes for specific web servers.</p><h2>I already have an application</h2>
<p>If you already have a Catalyst application, then you should be able to upgrade to the latest release with little or no trouble (see the notes in Catalyst::Upgrading for specifics about your web server deployment).</p> <h2>Writing your own PSGI file.</h2> <h3>What is a .psgi file?</h3>
<p>A &quot;.psgi&quot; file lets you control how your application code reference is built. Catalyst will automatically handle this for you, but it's possible to do it manually by creating a &quot;myapp.psgi&quot; file in the root of your application.</p> <h3>Why would I want to write my own .psgi file?</h3>
<p>Writing your own .psgi file allows you to use the alternate plackup command to start your application, and allows you to add classes and extensions that implement Plack::Middleware, such as Plack::Middleware::ErrorDocument or Plack::Middleware::AccessLog.</p>
<p>The simplest &quot;.psgi&quot; file for an application called &quot;TestApp&quot; would be:</p>

<pre>    use strict;
    use warnings;
    use TestApp;
    my $app = TestApp-&gt;psgi_app(@_);
</pre>
<p>Note that Catalyst will apply a number of middleware components for you automatically, and these <b>will not</b> be applied if you manually create a psgi file yourself. Details of these components can be found below.</p>
<p>Additional information about psgi files can be found at: &lt;http://search.cpan.org/dist/Plack/lib/Plack.pm#.psgi_files&gt;</p> <h3>What is in the .psgi file Catalyst generates by default?</h3>
<p>Catalyst generates an application which, if the &quot;using_frontend_proxy&quot; setting is on, is wrapped in Plack::Middleware::ReverseProxy, and contains some engine-specific fixes for uniform behaviour, as contained in:</p>
<dl> 
<dt>Plack::Middleware::LighttpdScriptNameFix</dt> 
 
<dt>Plack::Middleware::IIS6ScriptNameFix</dt> 

</dl>
<p>If you override the default by providing your own &quot;.psgi&quot; file, then none of these things will be done automatically for you by the PSGI application returned when you call &quot;MyApp-&gt;psgi_app&quot;. Thus, if you need any of this functionality, you'll need to implement this in your &quot;.psgi&quot; file yourself.</p>
<p>An apply_default_middlewares method is supplied to wrap your application in the default middlewares if you want this behaviour and you are providing your own .psgi file.</p>
<p>This means that the auto-generated (no .psgi file) code looks something like this:</p>

<pre>    use strict;
    use warnings;
    use TestApp;
    my $app = TestApp-&gt;apply_default_middlewares(TestApp-&gt;psgi_app(@_));
</pre> <h2>SEE ALSO</h2>
<p>Catalyst::Upgrading, Plack, PSGI::FAQ, PSGI.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
