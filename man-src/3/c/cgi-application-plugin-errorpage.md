---
title: "CGI::Application::Plugin::ErrorPage(3)"
name: "cgi-application-plugin-errorpage"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-errorpage/"
description: "CGI::Application::Plugin::ErrorPage – A simple error page plugin for CGI::Application"
---

<p>CGI::Application::Plugin::ErrorPage – A simple error page plugin for CGI::Application</p> <h2>SYNOPSIS</h2>
<pre><code>  use CGI::Application::Plugin::ErrorPage 'error';
  sub my_run_mode {
    my $self = shift;
    eval { .... };
    if ($@) {
        # Send the gory details to the log for the developers
        warn "$@";
        
        # Send a comprehensible message to the users
        return $self-&gt;error(
            title =&gt; "Technical Failure',
            msg   =&gt; "There was a techical failure during the operation.",
        );
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides a shortcut for the common need of returning a simple error message to the user.</p>
<p>You are encouraged to provide a template file so that the error messages can be presented with a design consistent with the rest of your application.</p>
<p>A simple design is provided below to get to you started.</p> <h3>A better default error page.</h3>
<p>If you don't install an AUTOLOAD run mode in the normal way in &quot;setup&quot;, this plugin will automatically install a reasonable default at the &quot;prerun&quot; stage, which returns an error page like this:</p>

<pre>  return $c-&gt;error(
      title =&gt; 'The requested page was not found.',
      msg =&gt; &quot;(The page tried was: &quot;.$c-&gt;get_current_runmode.&quot;)&quot;
  );
</pre> <h3>Relation to <b>error_mode()</b></h3>
<p>CGI::Application includes &quot;error_mode()&quot; to provide custom handling when the application dies. This <b>error()</b> routine provides a shortcut for displaying error messages to the user. So, they both have a place on their own, and it could make sense to use them together. In your 'error_mode' routine, you might call <b>error()</b> to return a message to the user:</p>

<pre>    $self-&gt;error( title =&gt; 'Technical Failure', msg =&gt; 'There was a technical failure' );
</pre> <h3>Suggested Uses</h3>
<p>Some common cases for returning error messages to the user include:</p>

<pre>  * &quot;Technical Failure&quot; - The software failed unexpectedly  
  * &quot;Insufficient Information&quot; - some required query parameter was missing 
  * &quot;Request Not Understood&quot; - Some value we received in the query just didn't make sense.
</pre> <h3>Silliness</h3>
<pre>  [22:36] &lt;rjbs&gt; Techno Failure.  We were cruising along and rocking out while fulfilling your request, but then the music stopped and we sort of got distracted.
  [22:36] &lt;rjbs&gt; Tek Failure.  Too busy reading Shatner novels to respond to your request.
</pre> <h2>METHODS</h2> <h3><b>error()</b></h3>
<pre>        return $self-&gt;error(
            title =&gt; &quot;Technical Failure',
            msg   =&gt; &quot;There was a techical failure during the operation&quot;,
        );
</pre>
<p>Nothing fancy, just a shortcut to load a template meant to display errors. I've used it for the past several years, and it's been very handy to always have around on projects to quickly write error handling code.</p>
<p>It tries to load a template file named 'error.html' to display the error page.</p>
<p>If you want to use a different location, I recommend putting something like this in your base class, so you only have to provide your error template location once.</p>

<pre> # In this case, intentionally *don't* import 'error' to avoid a &quot;redefined&quot; warning.
 use CGI::Application::Plugin::ErrorPage;
 sub error {
      my $c = shift;
      return $c-&gt;CGI::Application::Plugin::ErrorPage::error(
          tmpl =&gt; $self-&gt;cfg('ROOT_URI').'/path/to/my/alternate/error/file.html',
          @_,
      );
 }
</pre>
<p>This module intentionally ignores any &quot;tmpl_path()&quot; set by application, since this is usually an indication of where the intended file is located, not the error template. This exceptional handling of the &quot;tmpl_path()&quot; is one of the only value added bits of logic that this plugin adds. The rest of it is primarily a simple recommendation for error page handling wrapped up as a module.</p>
<p>If you don't want this behavior, it's simple enough just to roll your own <b>error()</b> page method and skip using this plugin. Here's the simple essential code:</p>

<pre>    use Params::Validate ':all';
    sub error {
        my $self  = shift;
        my %p = validate(@_, { title =&gt; SCALAR, msg =&gt; SCALAR });
        my $t = $self-&gt;load_tmpl;
        $t-&gt;param( title =&gt; $p{title}, msg =&gt; $p{msg} );
        return $t-&gt;output;
    }
</pre> <h3>Example error.html</h3>
<p>Here's a very basic example of an &quot;error.html&quot; file to get you started.</p>

<pre> &lt;!DOCTYPE html
         PUBLIC &quot;-//W3C//DTD XHTML 1.0 Transitional//EN&quot;
          &quot;http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd&quot;&gt;
 &lt;html xmlns=&quot;http://www.w3.org/1999/xhtml&quot; lang=&quot;en-US&quot; xml:lang=&quot;en-US&quot;&gt;
 &lt;head&gt;
 &lt;title&gt;&lt;!-- tmpl_var title escape=HTML --&gt;&lt;/title&gt;
 &lt;meta http-equiv=&quot;Content-Type&quot; content=&quot;text/html; charset=utf-8&quot; /&gt;
 &lt;/head&gt;
 &lt;body&gt;
 &lt;h1&gt;&lt;!-- tmpl_var title escape=HTML--&gt;&lt;/h1&gt;
 &lt;p&gt;&lt;!-- tmpl_var msg escape=HTML --&gt;&lt;/p&gt;
 &lt;/body&gt;
 &lt;/html&gt;
</pre>
<p>We manage site-wide designs with Dreamweaver and keep a basic 'error.html' that uses a generic Dreamweaver 'page.dwt' template with standard EditableRegion names. That way, we can copy this error.html into a new Dreamweaver-managed project and have the new design applied to it easily through Dreamweaver.</p> <h2>SUPPORT</h2>
<p>Ask for help on the CGI::Application mailing list. Report bugs and wishes through the rt.cpan.org bug tracker.</p> <h2>AUTHOR</h2>
<pre>    Mark Stosberg
    CPAN ID: MARKSTOS
    mark@summersault.com
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
