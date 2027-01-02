---
title: "CGI::Application::Plugin::TT::LastModified(3)"
name: "cgi-application-plugin-tt-lastmodified"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-tt-lastmodified/"
description: "CGI::Application::Plugin::TT::LastModified – Set \"Last-Modified\" header based on TT template"
---

<p>CGI::Application::Plugin::TT::LastModified – Set &quot;Last-Modified&quot; header based on TT template</p> <h2>SYNOPSIS</h2>
<pre><code>  # when you want to set the "Last-Modified" header manually
    use base qw(CGI::Application);
    use CGI::Application::Plugin::TT;
    use CGI::Application::Plugin::TT::LastModified;
    sub my_runmode {
        my $self = shift;
        my %params = (
            # ...
            );
        my $html = $self-&gt;tt_process( 'template.html', \%params );
        $self-&gt;tt_set_last_modified_header();
        return $html;
    }
  # when you want the "Last-Modified" header set automatically
    use base qw(CGI::Application);
    use CGI::Application::Plugin::TT;
    use CGI::Application::Plugin::TT::LastModified qw(:auto);
    sub my_runmode {
        my $self = shift;
        my %params = (
            # ...
            );
        return $self-&gt;tt_process( 'template.html', \%params );
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CGI::Application::Plugin::TT::LastModified&quot; adds support to &quot;CGI::Application&quot; for setting a &quot;Last-Modified&quot; header based on the most recent modification time of <i>any</i> of the components of a template that was processed with TT.</p>
<p>Normally you'll want to call it manually, on as &quot;as needed&quot; basis; if you're processing templates with TT you're most likely dealing with dynamic content (in which case you probably don't even want a &quot;Last-Modified&quot; header). The odd time you'll want to set a &quot;Last-Modified&quot; header, though, this plugin helps make that easier.</p>
<p><b>If</b> you have a desire to have the &quot;Last-Modified&quot; header set automatically for you, though, &quot;CGI::Application::Plugin::TT::LastModified&quot; does have an &quot;:auto&quot; import tag which auto-registers &quot;<b>tt_set_last_modified_header()</b>&quot; as a &quot;tt_post_process&quot; hook for you. If you've got an app that just processes static TT pages and generates output, this will be useful for you.</p> <h2>METHODS</h2>
<dl> 
<dt><b>import()</b></dt> 
<dd>Custom import routine, which allows for tt_set_last_modified_header() to be auto-added in as a TT post process hook.</dd> 
<dt><b>tt_last_modified()</b></dt> 
<dd>Returns the most recent modification time for any component of the most recently processed template (via tt_process()). Time is returned back to the caller as &quot;the number of seconds since the epoch&quot;.</dd> 
<dt><b>tt_set_last_modified_header()</b></dt> 
<dd>Sets a &quot;Last-Modified&quot; header in the HTTP response, equivalent to the last modification time of the template components as returned by tt_last_modified().</dd>
</dl> <h2>AUTHOR</h2>
<p>Graham TerMarsch (cpan@howlingfrog.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007, Graham TerMarsch. All Rights Reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CGI::Application::Plugin::TT</dt> 
 
<dt>CGI::Application</dt> 
 
<dt>Template</dt> 

</dl>
