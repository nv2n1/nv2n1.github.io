---
title: "Web::Simple::Deployment(3)"
name: "web-simple-deployment"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-simple-deployment/"
description: "Web::Simple::Deployment – various deployment options"
---

<p>Web::Simple::Deployment – various deployment options</p> <h2>DESCRIPTION</h2>
<p>This file documents common deployment methods for Web::Simple. If you feel one is missing, please ask in the IRC channel and we'll work with you to add it.</p> <h2>CGI</h2>
<p>The most basic deployment option is as a CGI script loading and running your Web::Simple-module:</p>

<pre>  #!/usr/bin/env perl
  use Your::Web::Simple::App;
  Your::Web::Simple::App-&gt;run_if_script;
</pre>
<p>Save that as script.cgi and your web server will handle it correctly.</p> <h2>Plack-Server</h2>
<p>This works in with exactly the same code as CGI deployment. However instead of letting your web server load script.cgi, you run this on the command line:</p>

<pre>  plackup script.cgi
</pre> <h3>Self-contained CGI</h3>
<p>Sometimes your app is so small that you have only one or two tiny classes that you want to run as a CGI script. Web::Simple offers a helpful mechanism to achieve that.</p>

<pre>  #!/usr/bin/env perl
  use Web::Simple 'HelloWorld';   # enables strictures and warnings for the file
                                  # additionally, HelloWorld is upgraded to a
                                  # Web::Simple application
  {
    package HelloWorld;
    sub dispatch_request {
      sub (GET) {
        [
          200,
          [ 'Content-type', 'text/plain' ],
          [ 'Hello world! It is a fine ' . HelloWorld::Helper-&gt;day ]
        ]
      },
      sub () {
        [ 405, [ 'Content-type', 'text/plain' ], [ 'Method not allowed' ] ]
      }
    }
  }
  {
    package HelloWorld::Helper;
    use DateTime;
    sub day {
      return DateTime-&gt;now-&gt;day_name;
    }
  }
  HelloWorld-&gt;run_if_script;
</pre> <h2>AUTHORS</h2>
<p>See Web::Simple for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See Web::Simple for the copyright and license.</p>
