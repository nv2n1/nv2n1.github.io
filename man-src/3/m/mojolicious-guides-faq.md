---
title: "Mojolicious::Guides::FAQ(3)"
name: "mojolicious-guides-faq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-guides-faq/"
description: "Mojolicious::Guides::FAQ – Frequently Asked Questions"
---

<p>Mojolicious::Guides::FAQ – Frequently Asked Questions</p> <h2>OVERVIEW</h2>
<p>This document contains answers for the most frequently asked questions about Mojolicious.</p> <h2>QUESTIONS</h2>
<p>We hope these answers are to your satisfaction.</p> <h3>How does Mojolicious compare to other Perl web frameworks?</h3>
<p>The short answer is &quot;it doesn't&quot;, because we interpret the term &quot;web framework&quot; much more literally than others. With the emergence of the real-time web and new technologies such as WebSockets, we are facing new challenges that go way beyond what commonly used modules like LWP were designed for. Because of this, Mojolicious contains a whole new HTTP client/server stack called Mojo, which was heavily inspired by the original LWPng effort and carefully designed with these new requirements in mind. So while some of the higher abstraction layers might look similar to other web frameworks, it is more of a web toolkit and can even be used as the foundation for more advanced web frameworks.</p> <h3>Why doesn't Mojolicious have any dependencies?</h3>
<p>We are optimizing Mojolicious for user-friendliness and development speed, without compromises. While there are no rules in Mojolicious::Guides::Contributing that forbid dependencies, we do currently discourage adding non-optional ones in favor of a faster and more painless installation process. And we do in fact already use several optional CPAN modules such as Cpanel::JSON::XS, CryptX, EV, IO::Socket::Socks, IO::Socket::SSL, Net::DNS::Native, Plack and Role::Tiny to provide advanced functionality if possible.</p> <h3>Why reinvent wheels?</h3>
<p>Because we can make them rounder. Components specifically designed for user-friendliness and development speed are not easy to come by. We are strong believers of the Perl mantra &quot;There is more than one way to do it&quot;, and our quest is to develop the best possible solutions for these two criteria.</p> <h3>What about backwards compatibility?</h3>
<p>In conformance with Mojolicious::Guides::Contributing, we will always deprecate a feature for 3 months, before removing or changing it in incompatible ways between major releases. New features can however be marked as experimental to explicitly exclude them from these rules. This gives us the necessary freedom to ensure a healthy future for Mojolicious. So, as long as you are not using anything marked experimental, untested or undocumented, you can always count on backwards compatibility, everything else would be considered a bug. However, to completely avoid any risk of accidental breakage, we do recommend following current best practices for version pinning with Carton for production setups.</p> <h3>Why not split up Mojolicious into many smaller distributions?</h3>
<p>Because there are no advantages, it drastically increases maintenance costs and installation times without giving us anything in return. It would only make sense if we wanted to pass ownership of a module to a new maintainer, which we already have done in the past.</p> <h3>Where can I discuss my patches for Mojolicious?</h3>
<p>We'd love to discuss your contributions to Mojolicious on IRC &lt;https://web.libera.chat/#mojo&gt;.</p> <h3>Which versions of Perl are supported by Mojolicious?</h3>
<p>First of all, you need to be aware that according to the perlpolicy, only the two most recent stable release series of Perl are supported by the community and receive bug fixes, which are currently 5.32.x and 5.30.x. Mojolicious follows this model and fully supports these two release series. In addition we will also keep the distribution installable (and that means passing all tests) up to a certain legacy version that the core team deems worthy of supporting, but not specifically optimize for it, this is currently 5.16.0.</p> <h3>How well is Windows supported by Mojolicious?</h3>
<p>Windows is not officially supported by Mojolicious, even though we try to keep the distribution installable. There may be serious security and/or reliability issues. Some of the more advanced features, such as subprocesses and the Hypnotoad web server, will also require the use of the Windows Subsystem for Linux &lt;https://msdn.microsoft.com/commandline/wsl/&gt;.</p> <h3>Is Perl's taint mode supported by Mojolicious?</h3>
<p>No. There is no benefit at all to using taint mode. Modern Perl applications are much too complex to benefit from such a naive mechanism in any meaningful way. At best it would give you a false sense of security.</p> <h3>Do I need to clean my environment before testing Mojolicious?</h3>
<p>Mojolicious uses many environment variables both internally and externally, notably (but not exclusively) those starting with the prefix &quot;MOJO_*&quot; and &quot;PLACK_ENV&quot;. The test suite expects a clean environment; testing with a non-standard environment is unsupported and is unlikely to succeed. Therefore when installing or upgrading Mojolicious and when running its tests, we highly recommend using an environment which does not set these variables.</p> <h3>Where did my file extension go?</h3>
<p>Standard route placeholders will not match the &quot;.&quot; character, however Mojolicious routes automatically take file extensions like &quot;.html&quot;, remove the leading &quot;.&quot;, and store the result in the &quot;format&quot; stash value. This can be useful for URL-based content negotiation, such as automatically rendering different templates based on the file extension. See &quot;Formats&quot; in Mojolicious::Guides::Routing for information on customizing format detection, or consider using relaxed placeholders to allow matching of the &quot;.&quot; character.</p> <h3>Can I configure Hypnotoad from the command line?</h3>
<p>No, you can't, Hypnotoad is a bit special in this regard. Because when you initiate a zero downtime software upgrade (hot deployment), you are only really sending a &quot;USR2&quot; signal to the already running server, and no other information can be passed along. What you can do instead, is to use a Mojolicious::Plugin::Config, Mojolicious::Plugin::JSONConfig or Mojolicious::Plugin::NotYAMLConfig configuration file.</p>

<pre>  # myapp.conf
  {
    hypnotoad =&gt; {
      listen  =&gt; ['http://*:8080'],
      workers =&gt; 10
    }
  };
</pre>
<p>Or if you don't actually need zero downtime software upgrades, just use Mojolicious::Command::prefork instead, which is otherwise almost identical to Hypnotoad.</p>

<pre>  $ ./myapp.pl prefork -m production -l http://*:8080 -w 10
</pre> <h3>What does the error &quot;...certificate verify failed&quot; mean?</h3>
<p>There are many variations of this error, but most of them mean that TLS certificate verification in Mojo::UserAgent failed. This usually happens for two reasons. The most common one is that the peer certificate is simply invalid. If that's the case and you are certain that no MITM attack is being attempted, you can use the attribute &quot;insecure&quot; in Mojo::UserAgent or &quot;MOJO_INSECURE&quot; environment variable to disable certificate verification. And if that's not the case you might be missing the Mozilla::CA module, which is often required by IO::Socket::SSL to be able to verify certificates.</p> <h3>What does the error &quot;Maximum message size exceeded&quot; mean?</h3>
<p>To protect your applications from excessively large requests and responses, our HTTP parser has a cap after which it will automatically stop accepting new data, and in most cases force the connection to be closed. The limit is 16MiB for requests, and 2GiB for responses by default. You can use the attributes &quot;max_request_size&quot; in Mojolicious and &quot;max_response_size&quot; in Mojo::UserAgent to change these values.</p> <h3>What does the error &quot;Maximum start-line size exceeded&quot; mean?</h3>
<p>This is a very similar protection mechanism to the one described in the previous answer, but a little more specific. It limits the maximum length of the start-line for HTTP requests and responses. The limit is 8KiB by default, you can use the attribute &quot;max_line_size&quot; in Mojo::Message or &quot;MOJO_MAX_LINE_SIZE&quot; environment variable to change this value.</p> <h3>What does the error &quot;Maximum header size exceeded&quot; mean?</h3>
<p>Almost the same as the previous answer, but this protection mechanism limits the number and maximum length of HTTP request and response headers. The limits are 100 headers with 8KiB each by default, you can use the attributes &quot;max_lines&quot; in Mojo::Headers and &quot;max_line_size&quot; in Mojo::Headers or the &quot;MOJO_MAX_LINES&quot; and &quot;MOJO_MAX_LINE_SIZE&quot; environment variables to change these values.</p> <h3>What does the error &quot;Maximum buffer size exceeded&quot; mean?</h3>
<p>This protection mechanism limits how much content the HTTP parser is allowed to buffer when parsing chunked, compressed and multipart messages. The limit is around 256KiB by default, you can use the attribute &quot;max_buffer_size&quot; in Mojo::Content or &quot;MOJO_MAX_BUFFER_SIZE&quot; environment variable to change this value.</p> <h3>What does &quot;Your secret passphrase needs to be changed&quot; mean?</h3>
<p>Mojolicious uses secret passphrases for security features such as signed cookies. It defaults to using &quot;moniker&quot; in Mojolicious, which is not very secure, so we added this log message as a reminder. You can change the passphrase with the attribute &quot;secrets&quot; in Mojolicious. Since some plugins also depend on it, you should try changing it as early as possible in your application.</p>

<pre>  $app-&gt;secrets(['My very secret passphrase.']);
</pre> <h3>What does &quot;Nothing has been rendered, expecting delayed response&quot; mean?</h3>
<p>Mojolicious has been designed from the ground up for non-blocking I/O and event loops. So when a new request comes in and no response is generated right away, it will assume that this was intentional and return control to the web server, which can then handle other requests while waiting for events such as timers to finally generate a response.</p> <h3>What does &quot;Inactivity timeout&quot; mean?</h3>
<p>To protect your applications from denial-of-service attacks, all connections have an inactivity timeout which limits how long a connection may be inactive before being closed automatically. It defaults to 40 seconds for the user agent and 30 seconds for all built-in web servers, and can be changed with the attributes &quot;inactivity_timeout&quot; in Mojo::UserAgent and &quot;inactivity_timeout&quot; in Mojo::Server::Daemon or the &quot;MOJO_INACTIVITY_TIMEOUT&quot; environment variable. In Mojolicious applications you can also use the helper &quot;inactivity_timeout&quot; in Mojolicious::Plugin::DefaultHelpers to change it on demand for each connection individually. This timeout always applies, so you might have to tweak it for applications that take a long time to process a request.</p> <h3>What does &quot;Premature connection close&quot; mean?</h3>
<p>This error message is often related to the one above, and means that the web server closed the connection before the user agent could receive the whole response or that the user agent got destroyed, which forces all connections to be closed immediately.</p>

<pre>  # The variable $ua goes out of scope and gets destroyed too early
  Mojo::IOLoop-&gt;timer(5 =&gt; sub {
    my $ua = Mojo::UserAgent-&gt;new;
    $ua-&gt;get('https://mojolicious.org' =&gt; sub ($ua, $tx) {
      say $tx-&gt;result-&gt;dom-&gt;at('title')-&gt;text;
    });
  });
</pre> <h3>What does &quot;Worker 31842 has no heartbeat (50 seconds), restarting&quot; mean?</h3>
<p>As long as they are accepting new connections, worker processes of all built-in pre-forking web servers send heartbeat messages to the manager process at regular intervals, to signal that they are still responsive. A blocking operation such as an infinite loop in your application can prevent this, and will force the affected worker to be restarted after a timeout. This timeout defaults to 50 seconds and can be extended with the attribute &quot;heartbeat_timeout&quot; in Mojo::Server::Prefork if your application requires it.</p> <h3>What does &quot;Transaction already destroyed&quot; mean?</h3>
<p>This error message usually appears after waiting for the results of a non-blocking operation for longer periods of time, because the underlying connection has been closed in the meantime and the value of the attribute &quot;tx&quot; in Mojolicious::Controller is no longer available. While there might not be a way to prevent the connection from getting closed, you can try to avoid this error message by keeping a reference to the transaction object that is not weakened.</p>

<pre>  # Keep a strong reference to the transaction object
  my $tx = $c-&gt;render_later-&gt;tx;
  $c-&gt;ua-&gt;get_p('https://mojolicious.org')-&gt;then(sub {
    $c-&gt;render(text =&gt; 'Visited mojolicious.org');
  })-&gt;catch(sub ($err) {
    $tx;
    $c-&gt;reply-&gt;exception($err);
  });
</pre> <h3>What does &quot;Illegal character in prototype&quot; mean?</h3>
<p>Mojolicious assumes subroutine signatures are enabled in documentation examples. If the signatures feature has not been enabled in that scope, they are interpreted as prototypes, an unrelated parser feature. Mojolicious does not require signatures; if you don't want to or cannot use signatures (which require Perl 5.20+), you can translate most signatures into a standard subroutine parameter assignment.</p>

<pre>  # With signatures feature
  get '/title' =&gt; sub ($c) {
    $c-&gt;ua-&gt;get('mojolicious.org' =&gt; sub ($ua, $tx) {
      $c-&gt;render(data =&gt; $tx-&gt;result-&gt;dom-&gt;at('title')-&gt;text);
    });
  };
  # Without signatures feature
  get '/title' =&gt; sub {
    my ($c) = @_;
    $c-&gt;ua-&gt;get('mojolicious.org' =&gt; sub {
      my ($ua, $tx) = @_;
      $c-&gt;render(data =&gt; $tx-&gt;result-&gt;dom-&gt;at('title')-&gt;text);
    });
  };
</pre> <h2>MORE</h2>
<p>You can continue with Mojolicious::Guides now or take a look at the Mojolicious wiki &lt;https://github.com/mojolicious/mojo/wiki&gt;, which contains a lot more documentation and examples by many different authors.</p> <h2>SUPPORT</h2>
<p>If you have any questions the documentation might not yet answer, don't hesitate to ask in the Forum &lt;https://forum.mojolicious.org&gt;, or on IRC &lt;https://web.libera.chat/#mojo&gt;.</p>
