---
title: "CGI::Application::Dispatch::Regexp(3)"
name: "cgi-application-dispatch-regexp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-dispatch-regexp/"
description: "CGI::Application::Dispatch::Regexp – Dispatch requests to CGI::Application based objects using regular expressions"
---

<p>CGI::Application::Dispatch::Regexp – Dispatch requests to CGI::Application based objects using regular expressions</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Application::Dispatch::Regexp;
    CGI::Application::Dispatch::Regexp-&gt;dispatch(
        prefix  =&gt; 'MyApp',
        table   =&gt; [
            ''                                    =&gt; { app =&gt; 'Welcome',
                                                       rm  =&gt; 'start',
                                                     },
            qr|/([^/]+)/?|                        =&gt; { names =&gt; ['app'],
                                                     },
            qr|/([^/]+)/([^/]+)/?|                =&gt; { names =&gt;
                                                         [qw(app rm)]
                                                     },
            qr|/([^/]+)/([^/]+)/page(\d+)\.html?| =&gt; { names =&gt;
                                                         [qw(app rm page)]
                                                     },
        ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Application::Dispatch uses its own syntax dispatch table. &quot;CGI::Application::Dispatch::Regexp&quot; allows one to use flexible and powerful Perl regular expressions to transform a path into argument list.</p> <h2>DISPATCH TABLE</h2>
<p>The dispatch table should contain list of regular expressions with hashref of corresponding parameters. Hash element 'names' is a list of names of regular expression groups. The default table looks like this:</p>

<pre>        table       =&gt; [
            qr|/([^/]+)/?|          =&gt; { names =&gt; ['app']      },
            qr|/([^/]+)/([^/]+)/?|  =&gt; { names =&gt; [qw(app rm)] },
        ],
</pre>
<p>Here's an example of defining a custom 'page' parameter:</p>

<pre>        qr|/([^/]+)/([^/]+)/page(\d+)\.html/?| =&gt; {
            names =&gt; [qw(app rm page)],
        },
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright Michael Peters and Mark Stosberg 2008, all rights reserved.</p> <h2>SEE ALSO</h2>
<p>CGI::Application, CGI::Application::Dispatch</p>
