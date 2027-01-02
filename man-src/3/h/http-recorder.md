---
title: "HTTP::Recorder(3)"
name: "http-recorder"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-recorder/"
description: "HTTP::Recorder – record interaction with websites"
---

<p>HTTP::Recorder – record interaction with websites</p> <h2>SYNOPSIS</h2>
<h3>This module is deprecated</h3><p>It works by tagging links in a page, and then when a link is clicked looking on the submitted tag to see which link was clicked</p><p>It can not handle Javascript-created links or JS manipulation of the page so it works only for fairly static websites</p><p>For better options check out Selenium</p><p>Patchs are welcome, and I'll fix bugs as much as I can, but please don't expect me to implement new features</p><h3>Using HTTP::Recorder as a Web Proxy</h3><p>Set HTTP::Recorder as the user agent for a proxy, and it rewrites HTTP responses so that additional requests can be recorded.</p><p>The Proxy Script</p><p>For quick start, run the httprecorder script</p><pre><code>    httprecorder</code></pre><p>This will open a local proxy on port 8080, and will dump the recorded traffic to a file named http_traffic in the current directory. use the -help parameter for usage info</p><p>Start the proxy script, then change the settings in your web browser so that it will use this proxy for web requests. For more information about proxy settings and the default port, see HTTP::Proxy.</p><p>The script will be recorded in the specified file, and can be viewed and modified via the control panel.</p><p>For better control, use this example:</p><pre><code>    #!/usr/bin/perl
    use HTTP::Proxy;
    use HTTP::Recorder;
    my $proxy = HTTP::Proxy-&gt;new();
    # create a new HTTP::Recorder object
    my $agent = new HTTP::Recorder;
    # set the log file (optional)
    $agent-&gt;file("/tmp/myfile");
    # set HTTP::Recorder as the agent for the proxy
    $proxy-&gt;agent( $agent );
    # start the proxy
    $proxy-&gt;start();</code></pre><p>Start Recording</p><p>Now you can use your browser as your normally would, and your actions will be recorded in the file you specified. Alternatively, you can start recording from the Control Panel.</p><p>Using the Control Panel</p><p>If you have Javascript enabled in your browser, go to the HTTP::Recorder control URL (http://http-recorder by default), optionally type a URL into the "Goto page" field, and click "Go".</p><p>In the new window, interact with web sites as you normally do, including typing a new address into the address field. The Control Panel will be updated after each recorded action.</p><p>The Control Panel allows you to modify, delete, or save your script.</p><h3>SSL sessions</h3><p>As of version 0.03, HTTP::Recorder can record SSL sessions.</p><p>To begin recording an SSL session, go to the control URL (http://http-recorder/ by default), and enter the initial URL. Then, interact with the web site as usual.</p><h3>Script output</h3><p>By default, HTTP::Recorder outputs WWW::Mechanize scripts.</p><p>However, you can override HTTP::Recorder::Logger to output other types of scripts.</p><h2>Functions</h2> <h3>new</h3>
<p>Creates and returns a new HTTP::Recorder object, referred to as the 'agent'.</p> <h3>$agent-&gt;prefix([$value])</h3>
<p>Get or set the prefix string that HTTP::Recorder uses for rewriting responses.</p> <h3>$agent-&gt;control([$value])</h3>
<p>Get or set the URL of the control panel. By default, the control URL is 'http-recorder'.</p>
<p>The control URL will display a control panel which will allow you to view and edit the current script.</p> <h3>$agent-&gt;logger([$value])</h3>
<p>Get or set the logger object. The default logger is a HTTP::Recorder::Logger, which generates WWW::Mechanize scripts.</p> <h3>$agent-&gt;ignore_favicon([0|1])</h3>
<p>Get or set ignore_favicon flag that causes HTTP::Recorder to skip logging requests favicon.ico files. The value is 1 by default.</p> <h3>$agent-&gt;file([$value])</h3>
<p>Get or set the filename for generated scripts. The default is '/tmp/scriptfile'.</p> <h2>Bugs, Missing Features, and other Oddities</h2> <h3>Javascript</h3>
<p>WWW::Mechanize can't play back Javascript actions, and HTTP::Recorder doesn't record them.</p> <h3>Why are my images corrupted?</h3>
<p>HTTP::Recorder only tries to rewrite responses that are of type text/*, which it determines by reading the Content-Type header of the HTTP::Response object. However, if the received image gives the wrong Content-Type header, it may be corrupted by the recorder. While this may not be pleasant to look at, it shouldn't have an effect on your recording session.</p> <h2>See Also</h2>
<p>See also LWP::UserAgent, WWW::Mechanize, HTTP::Proxy.</p> <h2>Requests &amp; Bugs</h2>
<p>Please submit any feature requests, suggestions, bugs, or patches at http://rt.cpan.org/, or email to bug-HTTP-Recorder@rt.cpan.org.</p>
<p>If you're submitting a bug of the type &quot;X doesn't record correctly,&quot; be sure to include a (preferably short and simple) HTML page that demonstrates the problem, and a clear explanation of a) what it does that it shouldn't, and b) what it should do instead.</p> <h2>Author</h2>
<p>Copyright 2003-2005 by Linda Julien &lt;leira@cpan.org&gt;</p>
<p>Maintained by Shmuel Fomberg &lt;semuelf@cpan.org&gt;</p>
<p>Released under the GNU Public License.</p>
