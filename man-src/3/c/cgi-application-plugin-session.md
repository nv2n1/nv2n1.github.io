---
title: "CGI::Application::Plugin::Session(3)"
name: "cgi-application-plugin-session"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-session/"
description: "CGI::Application::Plugin::Session – Add CGI::Session support to CGI::Application"
---

<p>CGI::Application::Plugin::Session – Plugin that adds session support to CGI::Application</p> <h2>VERSION</h2>
<p>version 1.06</p> <h2>SYNOPSIS</h2>
<pre><code> use CGI::Application::Plugin::Session;
 my $language = $self-&gt;session-&gt;param('language');</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Application::Plugin::Session seamlessly adds session support to your CGI::Application modules by providing a CGI::Session object that is accessible from anywhere in the application.</p>
<p>Lazy loading is used to prevent expensive file system or database calls from being made if the session is not needed during this request. In other words, the Session object is not created until it is actually needed. Also, the Session object will act as a singleton by always returning the same Session object for the duration of the request.</p>
<p>This module aims to be as simple and non obtrusive as possible. By not requiring any changes to the inheritance tree of your modules, it can be easily added to existing applications. Think of it as a plugin module that adds a couple of new methods directly into the CGI::Application namespace simply by loading the module.</p> <h2>NAME</h2>
<p>CGI::Application::Plugin::Session - Add CGI::Session support to CGI::Application</p> <h2>METHODS</h2> <h3>session</h3>
<p>This method will return the current CGI::Session object. The CGI::Session object is created on the first call to this method, and any subsequent calls will return the same object. This effectively creates a singleton session object for the duration of the request. CGI::Session will look for a cookie or param containing the session ID, and create a new session if none is found. If &quot;session_config&quot; has not been called before the first call to &quot;session&quot;, then it will choose some sane defaults to create the session object.</p>

<pre>  # retrieve the session object
  my $session = $self-&gt;session;
  - or -
  # use the session object directly
  my $language = $self-&gt;session-&gt;param('language');
</pre> <h3>session_config</h3>
<p>This method can be used to customize the functionality of the CGI::Application::Plugin::Session module. Calling this method does not mean that a new session object will be immediately created. The session object will not be created until the first call to $self-&gt;session. This 'lazy loading' can prevent expensive file system or database calls from being made if the session is not needed during this request.</p>
<p>The recommended place to call &quot;session_config&quot; is in the &quot;cgiapp_init&quot; stage of CGI::Application. If this method is called after the session object has already been accessed, then it will die with an error message.</p>
<p>If this method is not called at all then a reasonable set of defaults will be used (the exact default values are defined below).</p>
<p>The following parameters are accepted:</p>
<dl> 
<dt>CGI_SESSION_OPTIONS</dt> 
<dd>This allows you to customize how the CGI::Session object is created by providing a list of options that will be passed to the CGI::Session constructor. Please see the documentation for CGI::Session for the exact syntax of the parameters.</dd> 
<dt>DEFAULT_EXPIRY</dt> 
<dd>CGI::Session Allows you to set an expiry time for the session. You can set the DEFAULT_EXPIRY option to have a default expiry time set for all newly created sessions. It takes the same format as the $session-&gt;expiry method of CGI::Session takes. Note that it is only set for new session, not when a session is reloaded from the store.</dd> 
<dt>COOKIE_PARAMS</dt> 
<dd>This allows you to customize the options that are used when creating the session cookie. For example you could provide an expiry time for the cookie by passing -expiry =&gt; '+24h'. The -name and -value parameters for the cookie will be added automatically unless you specifically override them by providing -name and/or -value parameters. See the CGI::Cookie docs for the exact syntax of the parameters. <p>NOTE: You can do the following to get both the cookie name and the internal name of the CGI::Session object to be changed:</p>  <pre>  $self-&gt;session_config(
    CGI_SESSION_OPTIONS =&gt; [
      $driver,
      $self-&gt;query,
      \%driver_options,
      { name =&gt; 'new_cookie_name' } # change cookie and session name
    ]
  );
    </pre> <p>Also, if '-name' parameter and 'name' of session don't match a warning will be emitted.</p> </dd> 
<dt>SEND_COOKIE</dt> 
<dd>If set to a true value, the module will automatically add a cookie header to the outgoing headers if a new session is created (Since the session module is lazy loaded, this will only happen if you make a call to $self-&gt;session at some point to create the session object). This option defaults to true. If it is set to false, then no session cookies will be sent, which may be useful if you prefer URL based sessions (it is up to you to pass the session ID in this case).</dd>
</dl>
<p>The following example shows what options are set by default (ie this is what you would get if you do not call session_config).</p>

<pre> $self-&gt;session_config(
          CGI_SESSION_OPTIONS =&gt; [ &quot;driver:File&quot;, $self-&gt;query, {Directory=&gt;'/tmp'} ],
          COOKIE_PARAMS       =&gt; {
                                   -path  =&gt; '/',
                                 },
          SEND_COOKIE         =&gt; 1,
 );
</pre>
<p>Here is a more customized example that uses the PostgreSQL driver and sets an expiry and domain on the cookie.</p>

<pre> $self-&gt;session_config(
          CGI_SESSION_OPTIONS =&gt; [ &quot;driver:PostgreSQL;serializer:Storable&quot;, $self-&gt;query, {Handle=&gt;$dbh} ],
          COOKIE_PARAMS       =&gt; {
                                   -domain  =&gt; 'mydomain.com',
                                   -expires =&gt; '+24h',
                                   -path    =&gt; '/',
                                   -secure  =&gt; 1,
                                 },
 );
</pre> <h3>session_cookie</h3>
<p>This method will add a cookie to the outgoing headers containing the session ID that was assigned by the CGI::Session module.</p>
<p>This method is called automatically the first time $self-&gt;session is accessed if SEND_COOKIE was set true, which is the default, so it will most likely never need to be called manually.</p>
<p>NOTE that if you do choose to call it manually that a session object will automatically be created if it doesn't already exist. This removes the lazy loading benefits of the plugin where a session is only created/loaded when it is required.</p>
<p>It could be useful if you want to force the cookie header to be sent out even if the session is not used on this request, or if you want to manage the headers yourself by turning SEND_COOKIE to false.</p>

<pre>  # Force the cookie header to be sent including some
  # custom cookie parameters
  $self-&gt;session_cookie(-secure =&gt; 1, -expires =&gt; '+1w');
</pre> <h3>session_loaded</h3>
<p>This method will let you know if the session object has been loaded yet. In other words, it lets you know if $self-&gt;session has been called.</p>

<pre>  sub cgiapp_postrun {
    my $self = shift;
    $self-&gt;session-&gt;flush if $self-&gt;session_loaded;;
  }
</pre> <h3>session_recreate</h3>
<p>This method will delete the existing session, and create a brand new one for you with a new session ID. It copies over all existing parameters into the new session.</p>
<p>This can be useful to protect against some login attacks when storing authentication tokens in the session. Very briefly, an attacker loads a page on your site and creates a session, then tries to trick a victim into loading this page with the same session ID (possibly by embedding it in a URL). Then if the victim follows the link and subsequently logs into their account, the attacker will have a valid session ID where the session is now logged in, and hence the attacker has access to the victims account.</p>

<pre>  sub mylogin {
    my $self = shift;
    if ($newly_authenticated) {
        $self-&gt;session_recreate;
    }
  }
</pre> <h3>session_delete</h3>
<p>This method will perform a more comprehensive clean-up of the session, calling both the CGI::Session <b>delete()</b> method, but also deleting the cookie from the client, if you are using cookies.</p>

<pre>  sub logout {
    my $self = shift;
    $self-&gt;session_delete;
    # what now?  redirect user back to the homepage?
  }
</pre> <h2>EXAMPLE</h2>
<p>In a CGI::Application module:</p>

<pre>  # configure the session once during the init stage
  sub cgiapp_init {
    my $self = shift;
    # Configure the session
    $self-&gt;session_config(
       CGI_SESSION_OPTIONS =&gt; [ &quot;driver:PostgreSQL;serializer:Storable&quot;, $self-&gt;query, {Handle=&gt;$self-&gt;dbh} ],
       DEFAULT_EXPIRY      =&gt; '+1w',
       COOKIE_PARAMS       =&gt; {
                                -expires =&gt; '+24h',
                                -path    =&gt; '/',
                              },
       SEND_COOKIE         =&gt; 1,
    );
  }
  sub cgiapp_prerun {
    my $self = shift;
    # Redirect to login, if necessary
    unless ( $self-&gt;session-&gt;param('~logged-in') ) {
      $self-&gt;prerun_mode('login');
    }
  }
  sub my_runmode {
    my $self = shift;
    # Load the template
    my $template = $self-&gt;load_tmpl('my_runmode.tmpl');
    # Add all the session parameters to the template
    $template-&gt;param($self-&gt;session-&gt;param_hashref());
    # return the template output
    return $template-&gt;output;
  }
</pre> <h2>TODO</h2>
<ul> <li>I am considering adding support for other session modules in the future, like Apache::Session and possibly others if there is a demand.</li> <li>Possibly add some tests to make sure cookies are accepted by the client.</li> <li>Allow a callback to be executed right after a session has been created</li>
</ul> <h2>SEE ALSO</h2>
<p>CGI::Application, CGI::Session, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2004, 2005 Cees Hek &lt;ceeshek@gmail.com&gt;</p>
<p>This library is free software. You can modify and or distribute it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Cees Hek.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
