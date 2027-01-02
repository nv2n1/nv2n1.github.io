---
title: "Catalyst::Engine::Apache(3)"
name: "catalyst-engine-apache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-engine-apache/"
description: "Catalyst::Engine::Apache – Catalyst Apache Engines"
---

<p>Catalyst::Engine::Apache – Catalyst Apache Engines</p> <h2>SYNOPSIS</h2>
<p>For example Apache configurations, see the documentation for the engine that corresponds to your Apache version.</p><p>"Catalyst::Engine::Apache::MP13" - mod_perl 1.3x</p><p>"Catalyst::Engine::Apache2::MP19" - mod_perl 1.99x</p><p>"Catalyst::Engine::Apache2::MP20" - mod_perl 2.x</p><h2>DESCRIPTION</h2>
<p>These classes provide mod_perl support for Catalyst.</p> <h2>METHODS</h2> <h3>$c-&gt;engine-&gt;apache</h3>
<p>Returns an &quot;Apache&quot;, &quot;Apache::RequestRec&quot; or &quot;Apache2::RequestRec&quot; object, depending on your mod_perl version. This method is also available as $c-&gt;apache.</p> <h3>$c-&gt;engine-&gt;return</h3>
<p>If you need to return something other than OK from the mod_perl handler, you may set any other Apache constant in this method. You should only use this method if you know what you are doing or bad things may happen! For example, to return DECLINED in mod_perl 2:</p>

<pre>    use Apache2::Const -compile =&gt; qw(DECLINED);
    $c-&gt;engine-&gt;return( Apache2::Const::DECLINED );
</pre> <h3>NOTES ABOUT LOCATIONMATCH</h3>
<p>The Apache engine tries to figure out the correct base path if your app is running within a LocationMatch block. For example:</p>

<pre>    &lt;LocationMatch ^/match/(this|that)*&gt;
        SetHandler          modperl
        PerlResponseHandler MyApp
    &lt;/LocationMatch&gt;
</pre>
<p>This will correctly set the base path to '/match/this/' or '/match/that/' depending on which path was used for the request.</p>
<p>In some cases this may not be what you want, so you can disable this behavior by adding this to your configuration:</p>

<pre>    PerlSetVar CatalystDisableLocationMatch 1
</pre> <h3>NOTES ON NON-STANDARD PORTS</h3>
<p>If you wish to run your site on a non-standard port you will need to use the &quot;Port&quot; Apache config rather than &quot;Listen&quot;. This will result in the correct port being added to urls created using &quot;uri_for&quot;.</p>

<pre>    Port 8080
</pre> <h2>OVERLOADED METHODS</h2>
<p>This class overloads some methods from &quot;Catalyst::Engine&quot;.</p>
<dl> 
<dt>prepare_request($r)</dt> 
 
<dt>prepare_connection</dt> 
 
<dt>prepare_query_parameters</dt> 
 
<dt>prepare_headers</dt> 
 
<dt>prepare_path</dt> 
 
<dt>read_chunk</dt> 
 
<dt>finalize_body</dt> 
 
<dt>finalize_headers</dt> 
 
<dt>write</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catalyst Catalyst::Engine.</p> <h2>AUTHORS</h2>
<ul> <li>Sebastian Riedel &lt;sri@cpan.org&gt;</li> <li>Christian Hansen &lt;ch@ngmedia.com&gt;</li> <li>Andy Grundman &lt;andy@hybridized.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by The &quot;AUTHORS&quot;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
