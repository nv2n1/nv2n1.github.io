---
title: "CGI::Application::Plugin::ViewCode(3)"
name: "cgi-application-plugin-viewcode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-viewcode/"
description: "CGI::Application::Plugin::ViewCode – View the source of the running application"
---

<p>CGI::Application::Plugin::ViewCode – View the source of the running application</p> <h2>SYNOPSIS</h2>
<p>In your CGI::Application based class</p><pre><code>    use CGI::Application::Plugin::ViewCode;</code></pre><p>Then you can view your module's source (or pod) as it's running by changing the url</p><pre><code>    ?rm=view_code
    ?rm=view_code#215
    ?rm=view_code&amp;pod=0&amp;line_no=0
    ?rm=view_code&amp;module=CGI-Application
    ?rm=view_pod
    ?rm=view_pod&amp;module=CGI-Application</code></pre><h2>INTERFACE</h2>
<p>This plugin works by adding extra run modes (named &quot;view_code&quot; and &quot; view_pod &quot;) to the application. By calling this run mode you can see the source or POD of the running module (by default) or you can specify which module you would like to view (see SECURITY).</p> <h3>view_code</h3>
<p>This extra run mode will accept the following arguments in the query string:</p>
<dl> 
<dt>module</dt> 
<dd>The name of the module to view. By default it is the module currently being run. Also, since colons (':') aren't simply typed into URL's, you can just substitute '-' for '::'.  <pre>    ?rm=view_code?module=My-Base-Class
    </pre> </dd> 
<dt>highlight</dt> 
<dd>Boolean indicates whether syntax highlighting (using Syntax::Highlight::Perl::Improved) is &quot;on&quot; or &quot;off&quot;. By default it is &quot;on&quot;.</dd> 
<dt>line_no</dt> 
<dd>Boolean indicates whether the viewing of line numbers is &quot;on&quot; or &quot;off&quot;. By default it is &quot;on&quot;. It &quot;line_no&quot; is on, you can also specify which line number you want to see by adding an anchor to the link:  <pre>    ?rm=view_code#215
    </pre> <p>This will take you immediately to line 215 of the current application module.</p> </dd> 
<dt>pod</dt> 
<dd>Boolean indicates whether POD is seen or not. By default it is seen&gt;.</dd>
</dl> <h3>view_pod</h3>
<p>This extra run mode will accept the following arguments in the query string:</p>
<dl> 
<dt>module</dt> 
<dd>The name of the module to view. By default it is the module currently being run. Also, since colons (':') aren't simply typed into URL's, you can just substitute '-' for '::'.  <pre>    ?rm=view_pod?module=My-Base-Class
    </pre> </dd>
</dl> <h2>AS A POPUP WINDOW</h2>
<p>This plugin can be used in conjunction with CGI::Application::Plugin::DevPopup. If we detect that CGI::Application::Plugin::DevPopup is running and turned on, we will create a sub-report that includes the highlighted source code.</p>
<p>So you can simply do the following:</p>

<pre>    BEGIN { $ENV{CAP_DEVPOPUP_EXEC} = 1; } # turn it on for real
    use CGI::Application::Plugin::DevPopup;
    use CGI::Application::Plugin::ViewCode;
</pre>
<p>Befault, this report will be the same thing produced by &quot;view_code&quot;. If you want this report to include the &quot;view_pod&quot; report, simply set the the $ENV{CAP_VIEWCODE_POPUP_POD} to true. You can also turn off the &quot;view_code&quot; report but setting $ENV{CAP_VIEWCODE_POPUP_CODE} to false.</p>

<pre>    # have the POD report, but not the code in the dev popup window
    BEGIN { 
        $ENV{CAP_DEVPOPUP_EXEC} = 1;       # turn it on for real
        $ENV{CAP_VIEWCODE_POPUP_POD} = 1;  # turn on POD report
        $ENV{CAP_VIEWCODE_POPUP_CODE} = 0; # turn off code report
    }
    use CGI::Application::Plugin::DevPopup;
    use CGI::Application::Plugin::ViewCode;
</pre> <h2>SECURITY</h2>
<p>This plugin is designed to be used for development only. Please do not use it in a production system as it will allow anyone to see the source code for any loaded module. Consider yourself warned.</p> <h2>AUTHOR</h2>
<p>Michael Peters, &quot;&lt;mpeters@plusthree.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-cgi-application-plugin-viewsource@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CGI-Application-Plugin-ViewCode&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>  <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Michael Peters, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
