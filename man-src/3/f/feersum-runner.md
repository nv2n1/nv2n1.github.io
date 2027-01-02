---
title: "Feersum::Runner(3)"
name: "feersum-runner"
section: "3"
letter: "f"
url: "/docs/linux/man/3-feersum-runner/"
description: "Feersum::Runner – feersum script core"
---

<p>Feersum::Runner – feersum script core</p> <h2>SYNOPSIS</h2>
<pre><code>    use Feersum::Runner;
    my $runner = Feersum::Runner-&gt;new(
        listen =&gt; 'localhost:5000',
        pre_fork =&gt; 0,
        quiet =&gt; 1,
        app_file =&gt; 'app.feersum',
    );
    $runner-&gt;run($feersum_app);</code></pre><h2>DESCRIPTION</h2>
<p>Much like Plack::Runner, but with far fewer options.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;Feersum::Runner-&gt;new(%params)&quot;</dt> 
<dd>Returns a Feersum::Runner singleton. Params are only applied for the first invocation.</dd>
</dl> <dl> 
<dt>listen</dt> 
<dd>Listen on this TCP socket (&quot;host:port&quot; format).</dd> 
<dt>pre_fork</dt> 
<dd>Fork this many worker processes. <p>The fork is run immediately at startup and after the app is loaded (i.e. in the run() method).</p> </dd> 
<dt>keepalive</dt> 
<dd>Enable/disable http keepalive requests.</dd> 
<dt>read_timeout</dt> 
<dd>Set read/keepalive timeout in seconds.</dd> 
<dt>max_connection_reqs</dt> 
<dd>Set max requests per connection in case of keepalive - 0(default) for unlimited.</dd> 
<dt>quiet</dt> 
<dd>Don't be so noisy. (default: on)</dd> 
<dt>app_file</dt> 
<dd>Load this filename as a native feersum app.</dd>
</dl> 
<dl> 
<dt>&quot;$runner-&gt;run($feersum_app)&quot;</dt> 
<dd>Run Feersum with the specified app code reference. Note that this is not a PSGI app, but a native Feersum app.</dd> 
<dt>&quot;$runner-&gt;assign_request_handler($subref)&quot;</dt> 
<dd>For sub-classes to override, assigns an app handler. (e.g. Plack::Handler::Feersum). By default, this assigns a Feersum-native (and not PSGI) handler.</dd> 
<dt>&quot;$runner-&gt;quit()&quot;</dt> 
<dd>Initiate a graceful shutdown. A signal handler for SIGQUIT will call this method.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeremy Stashewsky, &quot;stash@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Jeremy Stashewsky &amp; Socialtext Inc.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
