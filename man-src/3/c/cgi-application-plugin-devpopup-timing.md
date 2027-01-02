---
title: "CGI::Application::Plugin::DevPopup::Timing(3)"
name: "cgi-application-plugin-devpopup-timing"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-devpopup-timing/"
description: "CGI::Application::Plugin::DevPopup::Timing – show timing information about cgiapp stages"
---

<p>CGI::Application::Plugin::DevPopup::Timing – show timing information about cgiapp stages</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Application::Plugin::DevPopup;
    use CGI::Application::Plugin::DevPopup::Timing;
    The rest of your application follows
    ...</code></pre><p>Output will look roughly like this:</p><pre><code>    Timings
    Total runtime: 3.1178 sec.
    Application started at: Thu Sep 22 02:55:35 2005
    From                        To                              Time taken
    -------------------------------------------------------------------------
    init                        prerun                          0.107513 sec.
    prerun                      before expensive operation      0.000371 sec.
    before expensive operation  after expensive operation       3.006688 sec.
    after expensive operation   load_tmpl(dp.html)              0.000379 sec.
    load_tmpl(dp.html)          postrun                         0.002849 sec.</code></pre><h2>ADD_TIMING</h2>
<p>You can add your own timing points within your application by calling the hook at &quot;devpopup_addtiming&quot; with a short label. The table above was created with the following code:</p>

<pre>    $self-&gt;call_hook('devpopup_addtiming', 'before expensive operation');
    sleep 3;
    $self-&gt;call_hook('devpopup_addtiming', 'after expensive operation');
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::DevPopup, CGI::Application</p> <h2>AUTHOR</h2>
<p>Rhesa Rozendaal, rhesa@cpan.org</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-cgi-application-plugin-devpopup@rt.cpan.org, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CGI-Application-Plugin-DevPopup&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Rhesa Rozendaal, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
