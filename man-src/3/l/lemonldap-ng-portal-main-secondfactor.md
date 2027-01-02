---
title: "Lemonldap::NG::Portal::Main::SecondFactor(3)"
name: "lemonldap-ng-portal-main-secondfactor"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-main-secondfactor/"
description: "Lemonldap::NG::Portal::Main::SecondFactor – Base class for Lemonldap::NG::Portal second factor plugins."
---

<p>Lemonldap::NG::Portal::Main::SecondFactor – Base class for Lemonldap::NG::Portal second factor plugins.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Lemonldap::NG::Portal::2F::MySecondFactor;
  use Mouse;
  # Import used constants
  use Lemonldap::NG::Portal::Main::Constants qw(
    PE_OK
    PE_BADCREDENTIALS
    PE_SENDRESPONSE
  );
  extends 'Lemonldap::NG::Portal::Main::SecondFactor';
  
  # INITIALIZATION
  
  # Prefix that will be used in parameter names. The form used to enter the
  # second factor must post its result to "/my2fcheck" (if "my" is the prefix).
  has prefix =&gt; ( is =&gt; 'ro', default =&gt; 'my' );
  # Optional logo
  has logo =&gt; ( is =&gt; 'rw', default =&gt; 'mylogo.png' );
  
  # Required init method
  sub init {
      my ($self) = @_;
      # Insert here initialization process
      #
      # If self registration is enabled and "activation" is set to "enabled",
      # replace the rule to detect if user has registered a device key.
      # The rule must be like this :
      # By example :
      $self-&gt;conf-&gt;{totp2fActivation} = '$_2fDevices =~ /"type":\s*"TOTP"/s'
      # Optionally, the rule can be : '$_2fDevices and $_2fDevices =~ /"type":\s*"TOTP"/s'
      # to avoid warning due to undef variable
      #
      # Required call:
      return $self-&gt;SUPER::init();
  }
  # RUNNING METHODS
  
  # Required 2nd factor send method
  sub run {
      my ( $self, $req, $token ) = @_;
      # $token must be inserted in a hidden input in your form with the name
      # "token"
      ...
      # A LLNG constant must be returned. Example:
      $req-&gt;response($my_psgi_response);
      return PE_SENDRESPONSE;
  }
  # Required 2nd factor verify method
  sub verify {
      my ( $self, $req, $session ) = @_;
      # Use $req-&gt;param('field') to get POST responses
      ...
      if ($result eq $goodResult) {
        return PE_OK;
      }
      else {
        return PE_BADCREDENTIALS;
      }
  }
  1;</code></pre><p>Enable your plugin in lemonldap-ng.ini, section [portal]:</p><dl> 
<dt>&lt;prefix&gt;2fActivation (required): 1, 0 or a rule</dt> 
 
<dt>&lt;prefix&gt;2fAuthnLevel (optional): change authentication level for users authenticated by this plugin</dt> 

</dl><p>Example:</p><pre><code>  [portal]
  customPlugins = Lemonldap::NG::Portal::2F::MyPlugin
  my2fActivation = 1
  my2fAuthnLevel = 4</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Portal::Main::SecondFactor provides a simple framework to build Lemonldap::NG second authentication factor plugin.</p>
<p>See Lemonldap::NG::Portal::Plugins::2F::* packages for examples.</p> <h2>SEE ALSO</h2>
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
