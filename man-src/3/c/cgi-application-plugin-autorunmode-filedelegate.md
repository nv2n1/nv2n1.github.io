---
title: "CGI::Application::Plugin::AutoRunmode::FileDelegate(3)"
name: "cgi-application-plugin-autorunmode-filedelegate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-autorunmode-filedelegate/"
description: "CGI::Application::Plugin::AutoRunmode::FileDelegate – delegate CGI::App run modes to a directory of files"
---

<p>CGI::Application::Plugin::AutoRunmode::FileDelegate – delegate CGI::App run modes to a directory of files</p> <h2>SYNOPSIS</h2>
<pre><code>        # in file runmodes/my_run_mode.pl
                sub  {
                        my ($app, $delegate) = @_;
                                # do something here
                };
                
        # in file runmodes/another_run_mode.pl
                sub {
                                # do something else
                };
                
        
        package MyApp;
        use base 'CGI::Application';
        use CGI::Application::Plugin::AutoRunmode 
                qw [ cgiapp_prerun];
        use CGI::Application::Plugin::AutoRunmode::FileDelegate();
                
                sub setup{
                        my ($self) = @_;
                        my $delegate = new CGI::Application::Plugin::AutoRunmode::FileDelegate
                                        ('/path/to/runmodes')
                        $self-&gt;param('::Plugin::AutoRunmode::delegate' =&gt; $delegate);
                }
        
         # you now have two run modes
         # "my_run_mode" and "another_run_mode"</code></pre><h2>DESCRIPTION</h2>
<p>Using this module, you can place the definition of your run modes for a CGI::Application into directory of files (as opposed to into a Perl module).</p>
<p>Each run mode is contained in its own file, named foo.pl for a run mode called foo. The run modes are lazily evaluated (on demand) for each request. In the case of mod_perl this means you can update them without restarting your web server. In the case of plain CGI it means a reduced startup cost if you have many run modes (because only the one that you need gets parsed and loaded, along with dependent modules).</p> <h3>Using more than one directory with runmodes</h3>
<p>You can pass multiple directory paths to the constructor for the delegate:</p>

<pre>        my $delegate = new CGI::Application::Plugin::AutoRunmode::FileDelegate
                        ('/path/to/runmodes', '/path/to/more_runmodes')
</pre>
<p>In this case, they will be searched in order. The first matching file becomes the run mode. In the case of errors with that file, the module will croak (and not continue the search in the remaining directories).</p> <h2>BUGS</h2>
<p>With all the namespace nesting going on the name of this module has reached an intolerable Java-esque length.</p> <h2>SEE ALSO</h2>
<p>If you like the idea of moving everything outside of Perl modules into separate files, you should also have a look at CGI::Application::Plugin::TemplateRunner, which does a similar thing for HTML templates and the Perl code needed to provide them with data.</p> <h2>AUTHOR</h2>
<p>Thilo Planz, &lt;thilo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005 by Thilo Planz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
