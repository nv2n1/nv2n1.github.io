---
title: "Mojolicious::Command::get(3)"
name: "mojolicious-command-get"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command-get/"
description: "Mojolicious::Command::get – Get command"
---

<p>Mojolicious::Command::get – Get command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION get [OPTIONS] URL [SELECTOR|JSON-POINTER] [COMMANDS]
    ./myapp.pl get /
    ./myapp.pl get -H 'Accept: text/html' /hello.html 'head &gt; title' text
    ./myapp.pl get //sri:secr3t@/secrets.json /1/content
    mojo get mojolicious.org
    mojo get -v -r -o 25 -i 50 google.com
    mojo get -v -H 'Host: mojolicious.org' -H 'Accept: */*' mojolicious.org
    mojo get -u 'sri:s3cret' https://mojolicious.org
    mojo get mojolicious.org &gt; example.html
    mojo get -M PUT mojolicious.org &lt; example.html
    mojo get -f 'q=Mojolicious' -f 'size=5' https://metacpan.org/search
    mojo get -M POST -f 'upload=@example.html' mojolicious.org
    mojo get mojolicious.org 'head &gt; title' text
    mojo get mojolicious.org .footer all
    mojo get mojolicious.org a attr href
    mojo get mojolicious.org '*' attr id
    mojo get mojolicious.org 'h1, h2, h3' 3 text
    mojo get https://fastapi.metacpan.org/v1/author/SRI /name
    mojo get -H 'Host: example.com' http+unix://%2Ftmp%2Fmyapp.sock/index.html
  Options:
    -C, --charset &lt;charset&gt;              Charset of HTML/XML content, defaults
                                         to auto-detection
    -c, --content &lt;content&gt;              Content to send with request
    -f, --form &lt;name=value&gt;              One or more form values and file
                                         uploads
    -H, --header &lt;name:value&gt;            One or more additional HTTP headers
    -h, --help                           Show this summary of available options
        --home &lt;path&gt;                    Path to home directory of your
                                         application, defaults to the value of
                                         MOJO_HOME or auto-detection
    -i, --inactivity-timeout &lt;seconds&gt;   Inactivity timeout, defaults to the
                                         value of MOJO_INACTIVITY_TIMEOUT or 40
    -k, --insecure                       Do not require a valid TLS certificate
                                         to access HTTPS sites
    -M, --method &lt;method&gt;                HTTP method to use, defaults to "GET"
    -m, --mode &lt;name&gt;                    Operating mode for your application,
                                         defaults to the value of
                                         MOJO_MODE/PLACK_ENV or "development"
    -o, --connect-timeout &lt;seconds&gt;      Connect timeout, defaults to the value
                                         of MOJO_CONNECT_TIMEOUT or 10
    -r, --redirect                       Follow up to 10 redirects
    -S, --response-size &lt;size&gt;           Maximum response size in bytes,
                                         defaults to 2147483648 (2GiB)
    -u, --user &lt;userinfo&gt;                Alternate mechanism for specifying
                                         colon-separated username and password
    -v, --verbose                        Print request and response headers to
                                         STDERR</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command::get performs requests to remote hosts or local applications.</p>
<p>This is a core command, that means it is always enabled and its code a good example for learning to build new commands, you're welcome to fork it.</p>
<p>See &quot;COMMANDS&quot; in Mojolicious::Commands for a list of commands that are available by default.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command::get inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $get-&gt;description;
  $get            = $get-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>usage</h3>
<pre>  my $usage = $get-&gt;usage;
  $get      = $get-&gt;usage('Foo');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Mojolicious::Command::get inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>run</h3>
<pre>  $get-&gt;run(@ARGV);
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
