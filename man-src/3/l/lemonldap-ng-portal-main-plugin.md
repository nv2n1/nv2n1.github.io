---
title: "Lemonldap::NG::Portal::Main::Plugin(3)"
name: "lemonldap-ng-portal-main-plugin"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-main-plugin/"
description: "Lemonldap::NG::Portal::Main::Plugin – Base class for Lemonldap::NG::Portal modules (plugins, authentication modules,...)."
---

<p>Lemonldap::NG::Portal::Main::Plugin – Base class for Lemonldap::NG::Portal modules (plugins, authentication modules,...).</p> <h2>SYNOPSIS</h2>
<pre><code>  package Lemonldap::NG::Portal::My::Plugin;
  use Mouse;
  extends 'Lemonldap::NG::Portal::Main::Plugin';
  
  use constant beforeAuth =&gt; 'verifyIP';
  
  sub init {
      my ($self) = @_;
      $self-&gt;addUnauthRoute( mypath =&gt; 'hello', [ 'GET', 'PUT' ] );
      $self-&gt;addAuthRoute( mypath =&gt; 'welcome', [ 'GET', 'PUT' ] );
      return 1;
  }
  sub verifyIP {
      my ($self, $req) = @_;
      return PE_ERROR if($req-&gt;address !~ /^10/);
      return PE_OK;
  }
  sub hello {
      my ($self, $req) = @_;
      ...
      return $self-&gt;p-&gt;sendJSONresponse($req, { hello =&gt; 1 });
  }
  sub welcome {
      my ($self, $req) = @_;
      ...
      return $self-&gt;p-&gt;sendHtml($req, 'template', params =&gt; { WELCOME =&gt; 1 });
  }</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Portal::Main::Plugin provides many methods to easily write Lemonldap::NG addons.</p>
<p><b>init()</b> is called for each plugin. If a plugin initialization fails (<b>init()</b> returns 0), the portal responds a 500 status code for each request.</p> <h2>Writing plugins</h2>
<p>Custom plugins can be inserted in portal by declaring them in &quot;lemonldap-ng.ini&quot; file, section &quot;[portal]&quot;, key &quot;customPlugins&quot;:</p>

<pre>  [portal]
  customPlugins = ::My::Plugin1, ::My::Plugin2
</pre>
<p>Plugins must be valid packages well found in @INC.</p> <h3>Plugin entry points</h3>
<p><i>Entry point based on PATH_INFO</i></p>
<p>Plugins can declare unauthRoutes/authRoutes during initialization (= /path/info). Methods declared in this way must be declared in the plugin class. They will be called with $req argument. $req is the HTTP request. (See Lemonldap::NG::Portal::Main::Request). These methods must return a valid PSGI response. You can also use <b>sendJSONresponse()</b> or <b>sendHtml()</b> methods (see Lemonldap::NG::Common::PSGI).</p>
<p>Example:</p>

<pre>  sub init {
      my ($self) = @_;
      $self-&gt;addUnauthRoute( mypath =&gt; 'hello', [ 'GET', 'PUT' ] );
      $self-&gt;addAuthRoute( mypath =&gt; 'welcome', [ 'GET', 'PUT' ] );
      return 1;
  }
  sub hello {
      my ($self, $req) = @_;
      ...
      return $self-&gt;p-&gt;sendJSONresponse($req, { hello =&gt; 1 });
  }
  sub welcome {
      my ($self, $req) = @_;
      ...
      return $self-&gt;p-&gt;sendHtml($req, 'template', params =&gt; { WELLCOME =&gt; 1 });
  }
</pre>
<p>If you want to get a &quot;protected application&quot; behavior, you can use <b>addAuthRouteWithRedirect</b>. This methods calls <b>addAuthRoute</b> with given arguments and build a &quot;unAuth&quot; route that build a redirection after authentication.</p>
<p><i>Entry point in auth process</i></p>
<p>A plugin which wants to be inserted in authentication process has to declare constants set with method name to run. Following entry points are available.</p>
<dl> 
<dt>&quot;beforeAuth&quot;: method called before authentication process</dt> 
 
<dt>&quot;betweenAuthAndData&quot;: method called after authentication and before setting &quot;sessionInfo&quot; provisionning</dt> 
 
<dt>&quot;afterData&quot;: method called after &quot;sessionInfo&quot; provisionning <i>(macros, groups,...)</i>. This entry point is called after 'storeHistory' if login process fails and before 'validSession' if succeeds.</dt> 
 
<dt>&quot;endAuth&quot;: method called when session is validated (after cookie build)</dt> 
 
<dt>&quot;authCancel&quot;: method called when user click on &quot;cancel&quot; during auth process</dt> 
 
<dt>&quot;forAuthUser&quot;: method called for already authenticated users</dt> 
 
<dt>&quot;beforeLogout&quot;: method called before logout</dt> 

</dl>
<p><b>Note</b>: methods inserted so must return a PE_* constant. See Lemonldap::NG::Portal::Main::Constants.</p>
<p>Advanced entry points</p>
<p>These entry points are not stored in &quot;$req-&gt;step&quot; but launched on the fly:</p>
<dl> 
<dt>&quot;afterSub&quot;: hash ref that give methods to call after given main method is called. Example:</dt> 
<dd> <pre>  use constant afterSub =&gt; {
      getUser =&gt; 'mysub',
  };
  sub mysub {
      my ( $self ,$req ) = @_;
      # Do something
      return PE_OK;
  }
    </pre> </dd> 
<dt>&quot;aroundSub&quot;: hash ref that give methods to call instead of given main method. Example:</dt> 
<dd> <pre>  use constant aroundSub =&gt; {
      getUser =&gt; 'mysub',
  };
  sub mysub {
      my ( $self, $sub, $req ) = @_;
      # Do something before
      my $ret = $sub-&gt;($req);
      # Do something after
      return $ret;
  }
    </pre> <p>Do not launch &quot;getUser&quot; but use the given $sub. This permits multiple plugins to use &quot;aroundSub&quot; in the same time.</p> </dd> 
<dt>&quot;hook&quot;: hash ref that gives methods to call when a hook is triggered in the LemonLDAP::NG code. Example:</dt> 
<dd> <pre>  use constant hook =&gt; {
      oidcGenerateIDToken          =&gt; 'addClaimToIDToken'
  };
  sub addClaimToIDToken {
    my ( $self, $req, $payload, $rp ) = @_;
    $payload-&gt;{&quot;id_token_hook&quot;} = 1;
    return PE_OK;
  }
    </pre> </dd>
</dl>
<p><i>Registering new entrypoints</i></p>
<p>Use the &quot;addEntryPoint&quot; method to register a new entrypoint for future plugin loads. This can be useful if you would like to extend your plugin with other plugins, or interact with existing LemonLDAP::NG services in some way.</p>
<p>&quot;addEntryPoint&quot; takes a hash of options, for example:</p>

<pre>        $self-&gt;addEntryPoint(
            isa      =&gt; &quot;My::Base::Class&quot;,
            callback =&gt; sub {
                my ($plugin) = @_;
                $self-&gt;do_domething_with($plugin);
            }
        );
</pre>
<dl> 
<dt>&quot;can&quot;: trigger the entry point when the newly loaded plugin has a given method</dt> 
 
<dt>&quot;does&quot;: trigger the entry point when the newly loaded plugin consumes a given role</dt> 
 
<dt>&quot;isa&quot;: trigger the entry point when the newly loaded plugin extends a given class</dt> 
 
<dt>&quot;callback&quot;: when triggered, run the given code reference, with the new plugin instance as first argument, and optional extra arguments</dt> 
 
<dt>&quot;service&quot; and &quot;method&quot;: when triggered, run the given method of the given portal service, with the new plugin instance as first argument, and optional extra arguments</dt> 
 
<dt>&quot;args&quot;: optional array reference of extra arguments to pass to the callback or service</dt> 

</dl> <h2>LOGGING</h2>
<p>Logging is provided by $self-&gt;logger and $self-&gt;userLogger. The following rules must be applied:</p>
<dl> 
<dt>logger-&gt;debug: technical debugging messages</dt> 
 
<dt>logger-&gt;info: simple technical information</dt> 
 
<dt>logger-&gt;notice: technical information that could interest administrators</dt> 
 
<dt>logger-&gt;warn: technical warning</dt> 
 
<dt>logger-&gt;error: error that must be reported to administrator</dt> 
 
<dt>userLogger-&gt;info: simple information about user's action</dt> 
 
<dt>userLogger-&gt;notice: information that may be registered (auth success,...)</dt> 
 
<dt>userLogger-&gt;warn: bad action of a user (auth failure). Auth/Combination transform it to &quot;info&quot; when another authentication scheme is available</dt> 
 
<dt>userLogger-&gt;error: bad action of a user that must be reported, (even if another backend is available with Combination)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org&gt;</p> <h3>OTHER POD FILES</h3>
<dl> 
<dt>Writing an authentication module: Lemonldap::NG::Portal::Auth</dt> 
 
<dt>Writing a UserDB module: Lemonldap::NG::Portal::UserDB</dt> 
 
<dt>Writing a second factor module: Lemonldap::NG::Portal::Main::SecondFactor</dt> 
 
<dt>Writing an issuer module: Lemonldap::NG::Portal::Main::Issuer</dt> 
 
<dt>Writing another plugin: Lemonldap::NG::Portal::Main::Plugin</dt> 
 
<dt>Request object: Lemonldap::NG::Portal::Main::Request</dt> 
 
<dt>Adding parameters in the manager: Lemonldap::NG::Manager::Build</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
