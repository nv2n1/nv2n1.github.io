---
title: "pintod(1)"
name: "pintod"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pintod/"
description: "pintod – Web interface to a Pinto repository"
---

<p>pintod – Web interface to a Pinto repository</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pintod --root=/path/to/repository [--auth key=value] [--port=N]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;pintod&quot; provides a web API to a Pinto repository. Clients (like pinto) can use this API to manage and inspect the repository. In addition, &quot;pintod&quot; serves up the distributions within the repository, so you can use it as the backend for cpan or cpanm.</p>
<p>Before running &quot;pintod&quot; you must first create a Pinto repository. For example:</p>

<pre>  pinto --root=/path/to/repository init
</pre>
<p>See pinto for more information about creating a reposiotry.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>--root PATH</dt> 
 
<dt>-r PATH</dt> 
<dd>The path to the root directory of the Pinto repository you wish to serve. Alternatively, you may set the &quot;PINTO_REPOSITORY_ROOT&quot; environment variable.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--auth KEY=VALUE</dt> 
<dd>Sets an option for the authentication scheme (default is no authentication). Each time this is used, a key=value pair must follow; one of them must be 'backend', which should correspond to a class in the Authen::Simple namespace. The remaining options will be passed as-is to the authentication backend. <p>See &quot;USING BASIC HTTP AUTHENTICATION&quot; for more guidance on enabling authenticaion with minimal fuss, or see &quot;USING OTHER AUTHENTICATION SCHEMES&quot; for more complex options.</p> </dd> 
<dt>--port INTEGER</dt> 
 
<dt>-p INTEGER</dt> 
<dd>Specifies the port number that the server will listen on. The default is <b>3111</b>. If you specify a different port, all clients will also have to specify that port. So you probably don't want to change the port unless you have a very good reason.</dd> 
<dt>other options</dt> 
<dd>All other options supported by plackup are supported too, such as &quot;--server&quot;, &quot;--daemonize&quot;, &quot;--access-log&quot;, &quot;--error-log&quot; etc. These will be passed to Plack::Runner. By default, &quot;pintod&quot; uses on the Starman for the server backend. Be aware that not all servers support the same options.</dd>
</dl> <h2>USING BASIC HTTP AUTHENTICATION</h2>
<p>&quot;pintod&quot; ships with Authen::Simple::Passwd, so the easiest way to run the server with basic HTTP authentication is to create a password file using the &quot;htpasswd&quot; utility:</p>

<pre>  htpasswd -c /path/to/htpasswd USER
</pre>
<p>You will be prompted to enter the password for &quot;USER&quot; twice. Then repeat that command <b>without the -c option</b> for each additional user. You may want to put the <i>htpasswd</i> file inside the top of your repository.</p>
<p>Then launch pintod like this:</p>

<pre>  pintod --root path/to/repository --auth backend=Passwd --auth path=path/to/htpasswd
</pre>
<p>If you already have an <i>htpasswd</i> file somewhere, you may just point to it directly, or create a symlink. In any case, the <i>htpasswd</i> file needs to be readable by the user that will be running &quot;pintod&quot;.</p> <h2>USING OTHER AUTHENTICATION SCHEMES</h2>
<p>If you wish to use a different authenticaion scheme, then you'll first need to install the appropriate Authen::Simple backend module. Then configure pintod accordingly. For example, this would be a valid configuration for Kerberos:</p>

<pre>  --auth backend=Kerberos --auth realm=REALM.YOUR_COMPANY.COM
</pre>
<p>and this is how the authentication backend will be constructed:</p>

<pre>  my $auth = Authen::Simple::Kerberos-&gt;new(
    realm =&gt; 'REALM.YOUR_COMPANY.COM'
  );
</pre> <h2>DEPLOYMENT</h2>
<p>&quot;pintod&quot; is PSGI compatible, running under Plack::Runner by default. It will use whatever backend you specify on the command line or have configured in your environment (defaults to Starman).</p>
<p>If you wish to add your own middleware and/or customize the backend in other ways, you can use Pinto::Server in a custom <i>.psgi</i> script like this:</p>

<pre>    # my-pintod.psgi
    my %opts   = (...);
    my $server = Pinto::Server-&gt;new(%opts);
    my $app    = $server-&gt;to_app;
    # wrap $app with middlewares here and/or
    # insert code customized for your backend
    # which operates on the $app
</pre>
<p>Then you may directly launch <i>my-pintod.psgi</i> using plackup.</p> <h2>SEE ALSO</h2>
<p>pinto to create and manage a Pinto repository.</p>
<p>Pinto::Manual for general information on using Pinto.</p>
<p>Stratopan &lt;http://stratopan.com&gt; for hosting your Pinto repository in the cloud.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
