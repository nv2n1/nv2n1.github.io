---
title: "Lemonldap::NG::Common::PSGI(3)"
name: "lemonldap-ng-common-psgi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-psgi/"
description: "Lemonldap::NG::Common::PSGI – Base library for PSGI modules of Lemonldap::NG. Use Lemonldap::NG::Common::PSGI::Router for REST API."
---

<p>Lemonldap::NG::Common::PSGI – Base library for PSGI modules of Lemonldap::NG. Use Lemonldap::NG::Common::PSGI::Router for REST API.</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::PSGI;
  
  use base Lemonldap::NG::Common::PSGI;
  
  sub init {
    my ($self,$args) = @_;
    # Will be called 1 time during startup
  
    # Store debug level
    $self-&gt;logLevel('info');
    # It is possible to use syslog for user actions
    $self-&gt;syslog('daemon');
    # Return a boolean. If false, then error message has to be stored in
    # $self-&gt;error
    return 1;
  }
  
  sub handler {
    my ( $self, $req ) = @_;
    # Do something and return a PSGI response
    # NB: $req is a Lemonldap::NG::Common::PSGI::Request object
  
    return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Body lines' ] ];
  }</code></pre><p>This package could then be called as a CGI, using FastCGI,...</p><pre><code>  #!/usr/bin/env perl
  
  use My::PSGI;
  use Plack::Handler::FCGI; # or Plack::Handler::CGI
  
  Plack::Handler::FCGI-&gt;new-&gt;run( My::PSGI-&gt;run() );</code></pre><h2>DESCRIPTION</h2>
<p>This package provides base class for Lemonldap::NG web interfaces but could be used regardless.</p> <h2>METHODS</h2> <h3>Running methods</h3>
<p><i>run ( </i><i>$args</i><i> )</i></p>
<p>Main method that will manage requests. It can be called using class or already created object:</p>
<dl> 
<dt>Class-&gt;run($args):</dt> 
<dd>launch new($args), <b>init()</b>, then manage requests (using private <b>_run()</b> method</dd> 
<dt>$object-&gt;<b>run()</b>:</dt> 
<dd>manage directly requests. Initialization must have be done earlier.</dd>
</dl> <h3>Logging</h3>
<p><i>lmLog ( </i><i>$msg</i><i>, </i><i>$level</i><i>)</i></p>
<p>Print on STDERR messages if level &gt; $self-&gt;{logLevel}. Defined log levels are: debug, info, notice, warn, error.</p>
<p><i>userLog ($msg, </i><i>$level</i><i>)</i></p>
<p>Alias for $self-&gt;userLogger-&gt;$level($msg). Prefer to use this form (required for Auth/Combination)</p>
<p><b><i>userError()</i></b><i> </i><b><i>userNotice()</i></b><i> </i><b><i>userInfo()</i></b><i></i></p>
<p>Alias for userLog(level). Note that you must use $self-&gt;userLogger-&gt;$level instead</p> <h3>Content sending</h3>
<p>Note that $req, the first argument of these functions, is a Lemonldap::NG::Common::PSGI::Request. See the corresponding documentation.</p>
<p><i>sendHtml ( </i><i>$req</i><i>, </i><i>$template</i><i> )</i></p>
<p>This method build HTML response using HTML::Template and the template $template. $template file must be in $self-&gt;templateDir directory. HTML template will receive 5 variables:</p>
<dl> 
<dt>SCRIPT_NAME: the path to the (F)CGI</dt> 
 
<dt>STATIC_PREFIX: content of $self-&gt;staticPrefix</dt> 
 
<dt>AVAILABLE_LANGUAGES: content of $self-&gt;languages</dt> 
 
<dt>LINKS: JSON stringification of $self-&gt;links</dt> 
 
<dt>VERSION: Lemonldap::NG version</dt> 

</dl>
<p>The response is always send with a 200 code.</p>
<p><i>sendJSONresponse ( </i><i>$req</i><i>, </i><i>$json</i><i>, </i><i>%args</i><i> )</i></p>
<p>Stringify $json object and send it to the client. $req is the Lemonldap::NG::Common::PSGI::Request object; %args can define the HTTP error code (200 by default) or headers to add.</p>
<p>If client is not json compatible (`Accept` header), response is send in XML.</p>
<p>Examples:</p>

<pre>  $self-&gt;sendJSONresponse ( $req, { result =&gt; 0 }, code =&gt; 400 );
  $self-&gt;sendJSONresponse ( $req, { result =&gt; 1 } );
  $self-&gt;sendJSONresponse ( $req, { result =&gt; 1 }, headers =&gt; [ X =&gt; Z ] );
</pre>
<p><i>sendError ( </i><i>$req</i><i>, </i><i>$msg</i><i>, </i><i>$code</i><i> )</i></p>
<p>Call sendJSONresponse with `{ error =&gt; $msg }` and code (default to 500) and call <b>lmLog()</b> to duplicate error in logs</p>
<p><i>abort ( </i><i>$msg</i><i> )</i></p>
<p>When an error is detected during startup (<b>init()</b> sub), you must not call <b>sendError()</b> but call <b>abort()</b>. Each request received later will receive the error (abort uses <b>sendError()</b> behind the scene).</p> <h3>Accessors</h3>
<p><i>error</i></p>
<p>String error. Used if <b>init()</b> fails or if sendError is called without argument.</p>
<p><i>languages</i></p>
<p>String containing list of languages (ie &quot;fr, en'). Used by <b>sendHtml()</b>.</p>
<p><i>logLevel</i></p>
<p>See <b>lmLog()</b>.</p>
<p><i>staticPrefix</i></p>
<p>String indicating the path of static content (js, css,...). Used by <b>sendHtml()</b>.</p>
<p><i>templateDir</i></p>
<p>Directory containing template files.</p>
<p><i>links</i></p>
<p>Array of links to display by <b>sendHtml()</b>. Each element has the form:</p>

<pre> { target =&gt; 'http://target', title =&gt; 'string to display' }
</pre>
<p><i>syslog</i></p>
<p>Syslog facility. If empty, STDERR will be used for logging</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;, Lemonldap::NG::Portal, Lemonldap::NG::Handler, Plack, PSGI, Lemonldap::NG::Common::PSGI::Router, Lemonldap::NG::Common::PSGI::Request, HTML::Template,</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
