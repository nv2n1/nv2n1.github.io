---
title: "CGI::Application::Plugin::ActionDispatch(3)"
name: "cgi-application-plugin-actiondispatch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-actiondispatch/"
description: "CGI::Application::Plugin::ActionDispatch – Perl extension"
---

<p>CGI::Application::Plugin::ActionDispatch – Perl extension</p> <h2>SYNOPSIS</h2>
<pre><code>  # In "WebApp.pm"...
  package WebApp;
  use base 'CGI::Application';
  use CGI::Application::Plugin::ActionDispatch;
  sub do_stuff : Path('do/stuff') { ... }
  sub do_more_stuff : Regex('^/do/more/stuff\/?$') { ... }
  sub do_something_else : Regex('do/something/else/(\w+)/(\d+)$') { ... }</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Application::Plugin::ActionDispatch adds attribute based support for parsing the PATH_INFO of the incoming request. For those who are familiar with Catalyst. The interface works very similar.</p>
<p>This plugin is plug and play and shouldn't interrupt the default behavior of CGI::Application.</p> <h2>CAVEATS</h2>
<p>Be aware though, this plugin will not likely work with other modules that use attributes.</p>
<p>This module should work with mod_perl. It however has not be thoroughly tested as such. If you have used it with mod_perl please e-mail me with your experience.</p> <h2>METHODS</h2>
<dl> 
<dt><b>action_args()</b></dt> 
<dd>If using capturing parentheses in a Regex action. The captured values are accessible using this method.  <pre>  sub addElement : Regex('add/(\d+)/(\d+)') {
    my $self = shift;
    my($column, $row) = $self-&gt;action_args();
    ...
  }
    </pre> <p>The Path action will store everything after the matched path into the action args.</p>  <pre>  # http://example.com/state/pa/philadelphia
  sub find_state_and_city : Path('state/') {
    my $self = shift;
    my($state, $city) = $self-&gt;action_args();
        # $state == pa, $city == philadelphia
    ...
  }
    </pre> </dd>
</dl> <h2>ACTIONS</h2>
<dl> 
<dt>Regex</dt> 
<dd>Regex action is used for regular expression matching against PATH_INFO. If capturing parentheses are used; the matched parameters are accesssible using the <b>action_args()</b> method.  <pre>  Regex('^blah/foo');
    </pre> <p>The Regex action either matches or it doesn't. There are no secrets to it.</p> <p>It is important to note Regex action takes priority. It is assumed if a Path and Regex action both match. The Regex action will take priority, which may not always be the outcome of least suprise, for instance:</p> <p># http://example.com/music/the_clash sub clash : Path('/music/the_clash') {} # This is an exact match, BUT. sub the_class : Regex('/music/the_clash') {} # This takes priority. Beware.</p> </dd> 
<dt>Path</dt> 
<dd>The Path action is basically a shortcut for a commonly used Regex action.  <pre>  # http://example.com/products/movies/2
  sub show_product : Path('products/') {
    my $self = shift;
    my($category, $id) = $self-&gt;action_args();
    ....
  }
    </pre> <p>Is basically the same thing as.</p>  <pre>  sub show_product : Regex('^/products/(\w+)/(\d+)') {
    my $self = shift; 
    my($category, $id) = $self-&gt;action_args();
    ...
  }
    </pre> <p>For those that care, the Path('products/') will be converted to the regular expression &quot;^/products\/?(\/.*)$&quot;; then split('/') is run on the captured value and stored in <b>action_args()</b>.</p> </dd> 
<dt>Runmode</dt> 
<dd>This action will take the method name and run a match on that. <p># http://example.com/foobar</p> <p>sub foobar : Runmode {}</p> </dd> 
<dt>Default</dt> 
<dd>The default run mode if no match is found. Essentially the equivalent of the <b>start_mode()</b> method. <p>sub default_mode : Default {}</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>In CGI::Application module:</p>

<pre>  package WebApp;
  
  use base 'CGI::Application';
  use CGI::Application::Plugin::ActionDispatch;
  use strict;
  sub setup {
    my $self = shift;
    self-&gt;mode_param('test_rm');
    $self-&gt;run_modes(
      basic_runmode =&gt; 'basic_runmode'
    );
  }
  # Regular runmodes should work.
  sub basic_runmode {
    my $self = shift
  }
</pre>
<p>The <b>product()</b> runmode will match anything starting with &quot;/products&quot; in the PATH_INFO.</p>

<pre>  # http://example.com/myapp.cgi/products/this/is/optional/and/stored/in/action_args/
  sub product : Path('products/') {  
    my $self = shift;
    my($category, $product) = $self-&gt;action_args();
  }
</pre>
<p>The <b>music()</b> runmode will match anything starting with &quot;/products/music&quot; in the PATH_INFO. The <b>product()</b> runmode also matches &quot;/products/music&quot;. However since this runmode matches closer it takes priority over <b>product()</b>.</p>

<pre>  # http://example.com/myapp.cgi/products/music/product/
  sub music : Path('products/music/') {
    my $self = shift; 
    my $product = $self-&gt;action_args();
    ...
  }
</pre>
<p>This <b>beatles()</b> runmode will match ONLY &quot;/product/music/beatles&quot; or &quot;/product/music/beatles/&quot;. Regex takes priority over Path so the previous runmodes which match this PATH_INFO are not run.</p>

<pre>  # http://example.com/myapp.cgi/products/music/beatles/
  sub beatles : Regex('^/products/music/beatles\/?')  { 
    my $self = shift; 
    ...
  }
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application, CGI::Application::Dispatch</p>
<p>http://github.com/jaywhy/cgi-application-plugin-actiondispatch</p> <h2>AUTHOR</h2>
<p>Jason Yates, &lt;jaywhy@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006-2008 by Jason Yates</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
