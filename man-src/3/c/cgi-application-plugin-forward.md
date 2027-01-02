---
title: "CGI::Application::Plugin::Forward(3)"
name: "cgi-application-plugin-forward"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-forward/"
description: "CGI::Application::Plugin::Forward – Pass control from one run mode to another"
---

<p>CGI::Application::Plugin::Forward – Pass control from one run mode to another</p> <h2>VERSION</h2>
<p>Version 1.06</p> <h2>SYNOPSIS</h2>
<pre><code>    use base 'CGI::Application';
    use CGI::Application::Plugin::Forward;
    sub setup {
        my $self = shift;
        $self-&gt;run_modes([qw(
            start
            second_runmode
        )]);
    }
    sub start {
        my $self = shift;
        return $self-&gt;forward('second_runmode');
    }
    sub second_runmode {
        my $self = shift;
        my $rm = $self-&gt;get_current_runmode;  # 'second_runmode'
    }</code></pre><h2>DESCRIPTION</h2>
<p>The forward method passes control to another run mode and returns its output. This is equivalent to calling &quot;$self-&gt;$other_runmode&quot;, except that CGI::Application's internal value of the current run mode is updated.</p>
<p>This means that calling &quot;$self-&gt;get_current_runmode&quot; after calling &quot;forward&quot; will return the name of the new run mode. This is useful for modules that depend on the name of the current run mode such as CGI::Application::Plugin::AnyTemplate.</p>
<p>For example, here's how to pass control to a run mode named &quot;other_action&quot; from &quot;start&quot; while updating the value of &quot;current_run_mode&quot;:</p>

<pre>    sub setup {
        my $self = shift;
        $self-&gt;run_modes({
            start         =&gt; 'start',
            other_action  =&gt; 'other_method',
        });
    }
    sub start {
        my $self = shift;
        return $self-&gt;forward('other_action');
    }
    sub other_method {
        my $self = shift;
        my $rm = $self-&gt;get_current_runmode;  # 'other_action'
    }
</pre>
<p>Note that forward accepts the <i>name</i> of the run mode (in this case <i>'other_action'</i>), which might not be the same as the name of the method that handles the run mode (in this case <i>'other_method'</i>)</p>
<p>You can still call &quot;$self-&gt;other_method&quot; directly, but &quot;current_run_mode&quot; will not be updated:</p>

<pre>    sub setup {
        my $self = shift;
        $self-&gt;run_modes({
            start         =&gt; 'start',
            other_action  =&gt; 'other_method',
        });
    }
    sub start {
        my $self = shift;
        return $self-&gt;other_method;
    }
    sub other_method {
        my $self = shift;
        my $rm = $self-&gt;get_current_runmode;  # 'start'
    }
</pre>
<p>Forward will work with coderef-based runmodes as well:</p>

<pre>    sub setup {
        my $self = shift;
        $self-&gt;run_modes({
            start         =&gt; 'start',
            anon_action   =&gt; sub {
                my $self = shift;
                my $rm = $self-&gt;get_current_runmode;  # 'anon_action'
            },
        });
    }
    sub start {
        my $self = shift;
        return $self-&gt;forward('anon_action');
    }
</pre> <h2>FORWARD vs. REDIRECT</h2>
<p>Calling &quot;forward&quot; changes the run mode of your application, but it stays within the same HTTP request.</p>
<p>To redirect to a new runmode using a completely new web request, you might consider using the &quot;redirect&quot; method provided by CGI::Application::Plugin::Redirect.</p>
<p>The advantage of using an external redirect as opposed to an internal forward is that it provides a 'clean break' between pages.</p>
<p>For instance, in a typical BREAD application (Browse, Read, Edit, Add, Delete), after the user completes an action, you usually return the user to the Browse list. For instance, when the user adds a new record via a POST form, and your app returns them to the list of records.</p>
<p>If you use &quot;forward&quot;, then you are still in the same request as the original <i>add record</i>. The user might hit <i>reload</i>, expecting to refresh the list of records. But in fact, <i>reload</i> will attempt to repost the <i>add record</i> form. The user's browser might present a warning about reposting the same data. The browser may refuse to redisplay the page, due for caching reasons.</p>
<p>So in this case, it may make more sense to do a fresh HTTP redirect back to the Browse list.</p> <h2>METHODS</h2> <h3>forward</h3>
<p>Runs another run mode passing any parameters you supply. Returns the output of the new run mode.</p>

<pre>    return $self-&gt;forward('run_mode_name', @run_mode_params);
</pre> <h2>HOOKS</h2>
<p>Before the forwarded run mode is called, the &quot;forward_prerun&quot; hook is called. You can use this hook to do any prep work that you want to do before any new run mode gains control.</p>
<p>This is similar to CGI::Application's built in &quot;cgiapp_prerun&quot; method, but it is called each time you call forward; not just the when your application starts.</p>

<pre>    sub setup {
        my $self = shift;
        $self-&gt;add_callback('forward_prerun' =&gt; \&amp;prepare_rm_stuff);
    }
    sub prepare_rm_stuff {
        my $self = shift;
        # do any necessary prep work here....
    }
</pre>
<p>Note that your hooked method will only be called when you call forward. If you never call &quot;forward&quot;, the hook will not be called. In particuar, the hook will not be called for your application's &quot;start_mode&quot;. For that, you still use &quot;cgiapp_prerun&quot;.</p>
<p>If you want to have a method run for every run mode <i>including</i> the &quot;start_mode&quot;, then you can call the hook directly from &quot;cgiapp_prerun&quot;.</p>

<pre>    sub setup {
        my $self = shift;
        $self-&gt;add_callback('forward_prerun' =&gt; \&amp;prepare_rm_stuff);
    }
    sub cgiapp_prerun {
        my $self = shift;
        $self-&gt;prepare_rm_stuff;
    }
    sub prepare_rm_stuff {
        my $self = shift;
        # do any necessary prep work here....
    }
</pre>
<p>Alternately, you can hook &quot;cgiapp_prerun&quot; to the &quot;forward_prerun&quot; hook:</p>

<pre>    sub setup {
        my $self = shift;
        $self-&gt;add_callback('forward_prerun' =&gt; \&amp;cgiapp_prerun);
    }
    sub cgiapp_prerun {
        my $self = shift;
        # do any necessary prep work here....
    }
</pre>
<p>This is a less flexible solution, since certain things that can be done in &quot;cgiapp_prerun&quot; (like setting &quot;prerun_mode&quot;) won't work when the method is called from the &quot;forward_prerun&quot; hook.</p> <h2>AUTHOR</h2>
<p>Michael Graham, &quot;&lt;mag-perl@occamstoothbrush.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-cgi-application-plugin-forward@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Mark Stosberg for the idea and...well...the implementation as well.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Michael Graham, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
