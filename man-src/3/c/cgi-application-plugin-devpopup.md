---
title: "CGI::Application::Plugin::DevPopup(3)"
name: "cgi-application-plugin-devpopup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-devpopup/"
description: "CGI::Application::Plugin::DevPopup – Runtime cgiapp info in a popup window"
---

<p>CGI::Application::Plugin::DevPopup – Runtime cgiapp info in a popup window</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<h3>End user information</h3><p>This module provides a plugin framework for displaying runtime information about your CGI::Application app in a popup window. A sample Timing plugin is provided to show how it works:</p><pre><code>    BEGIN { $ENV{'CAP_DEVPOPUP_EXEC'} = 1; } # turn it on for real
    use CGI::Application::Plugin::DevPopup;
    use CGI::Application::Plugin::DevPopup::Timing;
    The rest of your application follows
    ...</code></pre><p>Now whenever you access a runmode, a window pops up over your content, showing information about how long the various stages have taken. Adding other CAP::DevPopup plugins will get you more information. A HTML::Tidy plugin showing you how your document conforms to W3C standards is available: see CGI::Application::Plugin::HtmlTidy.</p><p>The output consists of a Table of Contents, and a bunch of reports. A rough translation into plain text could look like this:</p><pre><code>    Devpopup report for My::App -&gt; add_timing
    * Timings - Total runtime: 3.1178 sec.
    +-----------------------------------------------------------------------+
    | Timings                                                               |
    +-----------------------------------------------------------------------+
    | Application started at: Thu Sep 22 02:55:35 2005                      |
    | From                       To                         Time taken      |
    |-----------------------------------------------------------------------|
    | init                       prerun                     0.107513 sec.   |
    | prerun                     before expensive operation 0.000371 sec.   |
    | before expensive operation after expensive operation  3.006688 sec.   |
    | after expensive operation  load_tmpl(dp.html)         0.000379 sec.   |
    | load_tmpl(dp.html)         postrun                    0.002849 sec.   |
    +-----------------------------------------------------------------------+</code></pre><p>The reports expand and collapse by clicking on the ToC entry or the report header.</p><h3>Developer information</h3><p>Creating a new plugin for DevPopup is fairly simple. CAP::DevPopup registers a new callback point (named "devpopup_report"), which it uses to collect output from your plugin. You can add a callback to that point, and return your formatted output from there. The callback has this signature:</p><pre><code>    sub callback($cgiapp_class, $outputref)</code></pre><p>You pass your output to the devpopup object by calling</p><pre><code>    $cgiapp_class-&gt;devpopup-&gt;add_report(
                title   =&gt; $title,
                summary =&gt; $summary,
                report  =&gt; $body,
    );</code></pre><p>You are receiving $outputref, because DevPopup wants to be the last one to be called in the postrun callback. If you had wanted to act at postrun time, then please do so with this variable, and not through a callback at postrun.</p><h3>The &quot;on&quot; switch</h3><p>Since this is primarily a development plugin, and you wouldn't want it to run in your production code, an environment variable named CAP_DEVPOPUP_EXEC has to be set to 1 for this module to function, and it must be present at compile time. This means you should place it in a BEGIN{} block, or use SetEnv or PerlSetEnv (remember to set those before any PerlRequire or PerlModule lines).</p><p>Absence of the environment variable turns this module into a no-op: while the plugin and its plugins are still loaded, they won't modify your output.</p><h2>Available Plugins</h2>
<dl> 
<dt>o CGI::Application::Plugin::DevPopup::Timing, CGI::Application::Plugin::DevPopup::Log and CGI::Application::Plugin::DevPopup::HTTPHeaders are bundled with this distribution.</dt> 
 
<dt>o CGI::Application::Plugin::HtmlTidy integrates with this module.</dt> 
 
<dt>o CGI::Application::Plugin::TT integrates with this module.</dt> 

</dl> <h2>EXPORTS</h2>
<dl> 
<dt>•</dt> 
<dd>devpopup <p>This method is the only one exported into your module, and can be used to access the underlying DevPopup object. See below for the methods that this object exposes.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>add_report( %fields ) <p>Adds a new report about the current run of the application. The following fields are supported:</p> </dd>
</dl> <ul> <li>title <p>A short title for your report</p> </li> <li>summary <p>An optional one- or two-line summary of your findings</p> </li> <li>report <p>Your full output</p> </li> <li>severity <p>An optional value specifying the importance of your report. Accepted values are qw/debug info warning error fatal/. This value is used to color-code the report headers.</p> </li> <li>script <p>If you have custom javascript, then please pass it in through this field. Otherwise if it's embedded in your report, it will break the popup window. I will take care of the surrounding &quot;&lt;script&quot;&gt; tags, so just the code body is needed.</p> </li>
</ul>  <h2>INSTALLATION</h2>
<p>INSTALLATION</p>
<p>To install this module, run:</p>

<pre>    cpan CGI::Application::Plugin::DevPopup
</pre>
<p>To mnually install this module, run the following commands:</p>

<pre>    perl Makefile.PL
    make
    make test
    make install
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application. CGI::Application::Plugin::DevPopup::Timing</p> <h2>AUTHOR</h2>
<p>Rhesa Rozendaal, rhesa@cpan.org</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-cgi-application-plugin-devpopup@rt.cpan.org, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CGI-Application-Plugin-DevPopup&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>Mark Stosberg for the initial idea, and for pushing me to write it.</dt> 
 
<dt>Sam Tregar for providing me with the skeleton cgiapp_postrun.</dt> 
 
<dt>Joshua Miller for providing the ::Log plugin.</dt> 
 
<dt>Everybody on the cgiapp mailinglist and on #cgiapp for cheering me on :-)</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2007 Rhesa Rozendaal, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
