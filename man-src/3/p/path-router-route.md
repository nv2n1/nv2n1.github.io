---
title: "Path::Router::Route(3)"
name: "path-router-route"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-router-route/"
description: "Path::Router::Route – An object to represent a route"
---

<p>Path::Router::Route – An object to represent a route</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>DESCRIPTION</h2>
<p>This object is created by Path::Router when you call the &quot;add_route&quot; method. In general you won't ever create these objects directly, they will be created for you and you may sometimes introspect them.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (path =</b> $path, ?%options)&gt;</dt> 
 
<dt><b>clone</b></dt> 
 
<dt><b>path</b></dt> 
 
<dt><b>target</b></dt> 
 
<dt><b>has_target</b></dt> 
 
<dt><b>components</b></dt> 
 
<dt><b>length</b></dt> 
 
<dt><b>defaults</b></dt> 
 
<dt><b>has_defaults</b></dt> 
 
<dt><b>validations</b></dt> 
 
<dt><b>has_validations</b></dt> 
 
<dt><b>has_validation_for</b></dt> 
 
<dt><b>create_default_mapping</b></dt> 
 
<dt><b>match</b></dt> 
 
<dt><b>generate_match_code</b></dt> 

</dl> <h3>Component checks</h3>
<dl> 
<dt><b>get_component_name ($component)</b></dt> 
 
<dt><b>is_component_optional ($component)</b></dt> 
 
<dt><b>is_component_variable ($component)</b></dt> 

</dl> <h3>Length methods</h3>
<dl> 
<dt><b>length_without_optionals</b></dt> 

</dl> <h3>Introspection</h3>
<dl> 
<dt><b>meta</b></dt> 

</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2011 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
