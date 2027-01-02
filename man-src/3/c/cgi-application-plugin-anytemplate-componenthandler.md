---
title: "CGI::Application::Plugin::AnyTemplate::ComponentHandler(3)"
name: "cgi-application-plugin-anytemplate-componenthandler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-anytemplate-componenthandler/"
description: "CGI::Application::Plugin::AnyTemplate::ComponentHandler – Embed run modes within a template"
---

<p>CGI::Application::Plugin::AnyTemplate::ComponentHandler – Embed run modes within a template</p> <h2>DESCRIPTION</h2>
<p>This is a little helper module used by CGI::Application::Plugin::AnyTemplate to handle finding and running the run modes for embedded components, and returning their content.</p>
<p>You shouldn't need to use this module directly unless you are adding support for a new template system.</p>
<p>For information on embedded components see the docs of CGI::Application::Plugin::AnyTemplate.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new &quot;CGI::Application::Plugin::AnyTemplate::ComponentHandler&quot; object.  <pre>    my $component_handler = CGI::Application::Plugin::AnyTemplate::ComponentHandler-&gt;new(
        webapp              =&gt; $webapp,
        containing_template =&gt; $template,
    );
    </pre> <p>The &quot;webapp&quot; parameter should be a reference to a &quot;CGI::Application&quot; object.</p> <p>The &quot;containing_template&quot; parameter should be a reference to the template object in which this component is embedded.</p> </dd> 
<dt>embed</dt> 
<dd>Runs the specified &quot;runmode&quot; of the &quot;webapp&quot; object. Returns the results of this call. <p>Parameters passed to embed should be passed on to the run mode.</p> <p>If the results are a scalar reference, then the return value is dereferenced before returning. This is the safest way of calling a run mode since you'll get the output as a string and return it as a string, but it involves returning potentially very large strings from subroutines.</p> </dd> 
<dt>embed_direct</dt> 
<dd>Runs the specified &quot;runmode&quot; of the &quot;webapp&quot; object. Returns the results of this call. <p>Parameters passed to embed_direct should be passed on to the run mode.</p> <p>Even if the result of this call is a scalar reference, the result is NOT dereferenced before returning it.</p> <p>If you call this method instead of embed, you should be careful to deal with the possibility that your results are a reference to a string and not the string itself.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Michael Graham, &quot;&lt;mgraham@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Michael Graham, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
