---
title: "Mail::MtPolicyd::Cookbook::ExtendedPlugin(3)"
name: "mail-mtpolicyd-cookbook-extendedplugin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-cookbook-extendedplugin/"
description: "Mail::MtPolicyd::Cookbook::ExtendedModule – how to achieve certain tasks within a plugin"
---

<p>Mail::MtPolicyd::Cookbook::ExtendedModule – how to achieve certain tasks within a plugin</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>Extending your mtpolicyd plugin</h2>
<p>How to achieve common task within your plugin.</p> <h3>Logging</h3>
<p>You can output log messages to the mail.log from within your plugin by calling:</p>

<pre>  $self-&gt;log( $r, '&lt;log message&gt;' );
</pre>
<p>The <b>log()</b> method is inherited from the Plugin base class.</p>
<p>The default log_level used is 4.</p>
<p>To debug your plugin you can overwrite the log_level in your plugins configuration:</p>

<pre>  &lt;Plugin hello-world&gt;
    module = &quot;HelloWorld&quot;
    log_level = 2
  &lt;/Plugin&gt;
</pre>
<p>This will cause your plugin to log with an higher log_level of 2.</p> <h3>Caching lookup results</h3>
<p>If your plugin is called from the smtpd_recipient_restrictions if will be called once for every recipient. If your plugin does an lookup (dns, database, ...) should cache the result.</p>
<p>The Mail::MtPolicyd::Request object implements the method <b>do_cached()</b> to achieve this:</p>

<pre>  my ( $ip_result, $info ) = $r-&gt;do_cached('rbl-'.$self-&gt;name.'-result',
    sub { $self-&gt;_rbl-&gt;check( $ip ) } );
</pre>
<p>The first parameter is the key in the session to store the cached result. The second parameter is a function reference.</p>
<p>It will check if there's already an result stored in the given key within the session. In this case it will return the cached result as an array. If there is no result it will execute the code reference, store the result within the session and will also return an array containing the return values of the result.</p> <h3>Doing things only once per mail</h3>
<p>If your plugin is called from the smtpd_recipient_restrictions if will be called once for every recipient but some tasks should only be performed once per mail.</p>
<p>The Mail::MtPolicyd::Request object implements the method <b>is_already_done()</b> to achieve this:</p>

<pre>  if( defined $self-&gt;score &amp;&amp; ! $r-&gt;is_already_done( $self-&gt;name.'-score' ) ) {
    $self-&gt;add_score($r, $self-&gt;name =&gt; $self-&gt;score);
  }
</pre>
<p>The method takes the key in the session in which the flag is stored.</p>
<p>The example above will add a new score to the scoring, but only once per mail since the session is persisted across different checks.</p> <h3>Use scoring</h3>
<p>To add scoring to your plugin your plugin needs to consume the role Mail::MtPolicyd::Plugin::Role::Scoring.</p>
<p>This will add the method add_score( $r, $key, $value ) to your plugin class.</p>
<p>The $key is a name for the score you'll see when you display the detailed scores. eg. with the AddScoreHeader or ScoreAction plugin.</p>
<p>The $value is positive or negative number. In most cases you want to make this value configurable.</p>
<p>It is also recommended that you check that you add an score only once. See <b>is_already_done()</b> method above.</p>
<p>Here is an example:</p>

<pre>  with 'Mail::MtPolicyd::Plugin::Role::Scoring';
  has 'score' =&gt; ( is =&gt; 'rw', isa =&gt; 'Maybe[Num]' );
</pre>
<p>And somewhere in your <b>run()</b> method:</p>

<pre>  if( defined $self-&gt;score &amp;&amp; ! $r-&gt;is_already_done( $self-&gt;name.'-score' ) ) {
    $self-&gt;add_score( $r, $self-&gt;name =&gt; $self-&gt;score );
  }
</pre> <h3>Make a configuration value user-configurable</h3>
<p>To add user configurable parameters to your plugin the class must consume the Mail::MtPolicyd::Plugin::Role::UserConfig role.</p>

<pre>  with 'Mail::MtPolicyd::Plugin::Role::UserConfig' =&gt; {
    'uc_attributes' =&gt; [ 'enabled', 'mode' ],
  };
</pre>
<p>The regular attributes:</p>

<pre>  has 'enabled' =&gt; ( is =&gt; 'rw', isa =&gt; 'Str', default =&gt; 'on' );
  has 'mode' =&gt; ( is =&gt; 'rw', isa =&gt; 'Str', default =&gt; 'reject' );
</pre>
<p>The UserConfig role adds the get_uc( $session, $param ) method to your class. To retrieve the user-configurable values for this attributes use:</p>

<pre>  my $session = $r-&gt;session;
  my $mode = $self-&gt;get_uc( $session, 'mode' );
  my $enabled = $self-&gt;get_uc( $session, 'enabled' );
</pre>
<p>Per user configuration in mtpolicyd works like this:</p>
<dl> 
<dt>Retrieve configuration values and store them in the session</dt> 
<dd>A plugin like SqlUserConfig retrieves configuration values and stores them in the current session. <p>For example it may set the following key value:</p>  <pre>  hello_world_enabled = off
    </pre> </dd> 
<dt>A Plugin with user configurable parameters</dt> 
<dd>Our HelloWorld plugin may be configured like this:  <pre>  &lt;Plugin hello-world&gt;
        module = &quot;HelloWorld&quot;
        enabled = on
        uc_enabled = &quot;hello_world_enabled&quot;
  &lt;/Plugin&gt;
    </pre> <p>If the key &quot;hello_world_enabled&quot; is defined in the session it will use its value for $mode. If it is not defined it will fall back to value of the &quot;enabled&quot; attribute.</p> </dd>
</dl> <h3>Set a mail header</h3>
<p>The Mail::MtPolicyd::Plugin::Result object has an extra constructor for returning a PREPEND action for setting a header:</p>

<pre>  Mail::MtPolicyd::Plugin::Result-&gt;new_header_once( $is_already_done, $header_name, $value );
</pre>
<p>It could be used like this:</p>

<pre>  return Mail::MtPolicyd::Plugin::Result-&gt;new_header_once(
    $r-&gt;is_already_done( $self-&gt;name.'-tag' ),
    $header_name, $value );
</pre> <h3>Adding periodically scheduled tasks</h3>
<p>When mtpolicyd is called with the option --cron &lt;task1,task2,...&gt; it will execute all plugins that implement a <b>cron()</b> function.</p>
<p>The function is expected to take the following parameters:</p>

<pre>  $plugin-&gt;cron( $server, @tasks );
</pre>
<p>By default mtpolicyd ships with a crontab that will execute the tasks hourly,daily,weekly and monthly.</p>
<p>A plugin that implements a weekly task may look like this:</p>

<pre>  sub cron {
    my $self = shift;
    my $server = shift;
    
    if( grep { $_ eq 'weekly' } @_ ) {
      # do some weekly tasks
      $server-&gt;log(3, 'i am a weekly task');
    }
  }
</pre>
<p>The $server object could be used for logging.</p>
<p>To see the output on the command line you may call mtpolicyd like this:</p>

<pre>  mtpolicyd -f -l 4 --cron=weekly
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
