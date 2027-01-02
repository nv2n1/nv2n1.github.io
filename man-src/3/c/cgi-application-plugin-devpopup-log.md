---
title: "CGI::Application::Plugin::DevPopup::Log(3)"
name: "cgi-application-plugin-devpopup-log"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-devpopup-log/"
description: "CGI::Application::Plugin::DevPopup::Log – show all data written to an IO::Scalar handle."
---

<p>CGI::Application::Plugin::DevPopup::Log – show all data written to an IO::Scalar handle.</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Application::Plugin::DevPopup;
    use CGI::Application::Plugin::DevPopup::Log;
    sub cgiapp_init {
        # example using LogDispatch
        my $log_fh = $this-&gt;devpopup_log_handle;
        $this-&gt;log_config(
            APPEND_NEWLINE =&gt; 1,
            LOG_DISPATCH_MODULES =&gt; [
                    {   module      =&gt; 'Log::Dispatch::Handle',
                        name        =&gt; 'popup',
                        min_level   =&gt; $ENV{CAP_DEVPOPUP_LOGDISPATCH_LEVEL} || 'debug',
                        handle      =&gt; $log_fh,
                    },
                ]
            );
        $this-&gt;log-&gt;debug("log something");
    }
    The rest of your application follows
    ...</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Application::Plugin::DevPopup::Log will create a &quot;Log&quot; section in the DevPopup output. All data written to the filehandle returned by &quot;$this-&gt;devpopup_log_handle&quot; will be output.</p>
<p>CGI::Application::Plugin::LogDispatch is very handy for this, but you can write to that filehandle anyway you'd like.</p> <h2>METHODS</h2>
<dl> 
<dt>devpopup_log_handle</dt> 
<dd>Generates a (fake) filehandle you can pass on to a logging plugin. See the Synopsis for usage.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>    L&lt;CGI::Application::Plugin::DevPopup&gt;
    L&lt;CGI::Application&gt;
    L&lt;CGI::Application::Plugin::LogDispatch&gt;
</pre> <h2>AUTHOR</h2>
<p>Joshua I Miller, unrtst@cpan.org</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-cgi-application-plugin-devpopup@rt.cpan.org, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CGI-Application-Plugin-DevPopup&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Joshua Miller, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
