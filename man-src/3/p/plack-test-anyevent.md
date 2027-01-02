---
title: "Plack::Test::AnyEvent(3)"
name: "plack-test-anyevent"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-test-anyevent/"
description: "Plack::Test::AnyEvent – Run Plack::Test on AnyEvent-based PSGI applications"
---

<p>Plack::Test::AnyEvent – Run Plack::Test on AnyEvent-based PSGI applications</p> <h2>VERSION</h2>
<p>version 0.08</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Request::Common;
  use Plack::Test;
  $Plack::Test::Impl = 'AnyEvent'; # or 'AE' for short
  test_psgi $app, sub {
    my ( $cb ) = @_;
    my $res = $cb-&gt;(GET '/streaming-response');
    is $res-&gt;header('Transfer-Encoding'), 'chunked';
    $res-&gt;on_content_received(sub {
        my ( $content ) = @_;
        # test chunk of streaming response
    });
    $res-&gt;recv;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This Plack::Test implementation allows you to easily test your AnyEvent-based PSGI applications. Normally, Plack::Test::MockHTTP or Plack::Test::Server work fine for this, but this implementation comes in handy when you'd like to test your streaming results as they come in, or if your application uses long-polling. For non-streaming requests, you can use this module exactly like Plack::Test::MockHTTP; otherwise, you can set up a content handler and call &quot;$res-&gt;recv&quot;. The event loop will then run until the PSGI application closes its writer handle or until your test client calls &quot;send&quot; on the response.</p> <h2>FUNCTIONS</h2> <h3>test_psgi</h3>
<p>This function behaves almost identically to &quot;test_psgi&quot; in Plack::Test; the main difference is that the returned response object supports a few additional methods on top of those normally found in an HTTP::Response object:</p>
<p><i>$res</i><i>-&gt;recv</i></p>
<p>Calls &quot;recv&quot; on an internal AnyEvent condition variable. Use this after you get the response object to run the event loop.</p>
<p><i>$res</i><i>-&gt;send</i></p>
<p>Calls &quot;send&quot; on an internal AnyEvent condition variable. Use this to stop the event loop when you're done testing.</p>
<p><i>$res</i><i>-&gt;on_content_received($cb)</i></p>
<p>Sets a callback to be called when a chunk is received from the application. A single argument is passed to the callback; namely, the chunk itself.</p> <h2>EXCEPTION HANDLING</h2>
<p>As of version 0.02, this module handles uncaught exceptions thrown by your code. If the exception occurs before your PSGI application returns a response, or directly in the response subroutine ref (if you return a subroutine as your application's response), $cb will propagate the exception. Otherwise, the exception is propagated by &quot;$res-&gt;recv&quot;. Here's an example:</p>

<pre>  my $app = sub {
    die 'thrown by $cb';
    return sub {
        my ( $respond ) = @_;
        die 'still thrown by $cb';
        if($streaming) {
            my $writer = $respond-&gt;([
                200,
                ['Content-Type' =&gt; 'text/plain'],
            ]);
            die 'still thrown by $cb';
            my $timer;
            $timer = AnyEvent-&gt;timer(
                after =&gt; 2,
                cb    =&gt; sub {
                    die 'thrown by $res-&gt;recv';
                    $writer-&gt;write(&quot;Ok&quot;);
                    $writer-&gt;close;
                    undef $timer;
                },
            );
        } else {
            $respond-&gt;([
                200,
                ['Content-Type' =&gt; 'text/plain'],
                ['Ok'],
            ]);
            die 'still thrown by $cb';
        }
    };
  };
  test_psgi $app, sub {
    my ( $cb ) = @_;
    my $res = $cb-&gt;(GET '/');
    $res-&gt;on_content_received(sub {
        ...
    });
    $res-&gt;recv;
  };
</pre>
<p>Note: The exception handling code may or may not work with your event loop. Please run the tests in this distribution with &quot;PERL_ANYEVENT_MODEL&quot; in AnyEvent set to see if it works with your event loop of choice. Patches will be accepted to accommodate loops, as long as it doesn't break known good ones. The known good event loops are:</p>
<dl> 
<dt>Default</dt> 
 
<dt>Cocoa</dt> 
 
<dt>EV</dt> 
 
<dt>Event</dt> 
 
<dt>Glib</dt> 
 
<dt>Perl</dt> 

</dl>
<p>This list isn't exclusive; ie. just because your event loop isn't on this list doesn't mean it doesn't work. Also, even if your event loop doesn't pass the exception tests, the general usage of this module (testing requests, handling streaming results and long polling) should work on any AnyEvent loop. Just don't throw any uncaught exceptions =).</p> <h2>SEE ALSO</h2>
<p>AnyEvent, Plack, Plack::Test</p> <h2>AUTHOR</h2>
<p>Rob Hoelz &lt;rob@hoelz.ro&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Rob Hoelz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/hoelzro/plack-test-anyevent/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
