---
title: "Lemonldap::NG::Portal::Captcha(3)"
name: "lemonldap-ng-portal-captcha"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-captcha/"
description: "Lemonldap:NG::Portal::Captcha – Writing CAPTCHA modules for LemonLDAP::NG."
---

<p>Lemonldap:NG::Portal::Captcha – Writing CAPTCHA modules for LemonLDAP::NG.</p> <h2>SYNOPSIS</h2>
<pre><code>  package Lemonldap::NG::Portal::Captcha::My;
  use strict;
  use Mouse;
  # Add constants used by this module
  our $VERSION = '0.1';
  extends 'Lemonldap::NG::Portal::Main::Plugin';
  sub init {
      my $self = shift;
      return 1;
  }
  sub init_captcha {
    my ( $self, $req ) = @_;
    # Read option from the manager configuration
    my $option = $self-&gt;conf-&gt;{captchaOptions}-&gt;{option1};
    # This can be used to inject custom JS code at the beginning
    # of the page
    my $script = &lt;your html code&gt;;
    $req-&gt;data-&gt;{customScript} .= $script;
    # This will add your custom HTML code to the protected form
    my $html = &lt;your html code&gt;;
    $req-&gt;captchaHtml($html);
  }
  sub check_captcha {
    my ( $self, $req ) = @_;
    my $captcha_input = $req-&gt;param('some_post_param');
    my $is_captcha_valid = &lt;your code here&gt;;
    if($is_captcha_valid) {
        return 1;
    } else {
        return 0;
    }
  }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>Captcha modules only need to implement two methods: one for initializing the challenge, before the form is displayed, and the other to verify that the submitted response is correct.</p> <h2>METHODS</h2> <h3>Accessors and methods provided by Lemonldap::NG::Portal::Main::Plugin</h3>
<dl> 
<dt>p: portal object</dt> 
 
<dt>conf: configuration hash (as reference)</dt> 
 
<dt>logger alias for p-&gt;logger accessor</dt> 
 
<dt>userLogger alias for p-&gt;userLogger accessor</dt> 
 
<dt>error: alias for p-&gt;error method</dt> 

</dl> <h3>&quot;Routes&quot; management</h3>
<p>Like each module that inherits from Lemonldap::NG::Portal::Plugin, you can define dedicated routes in a Captcha plugin.</p>
<dl> 
<dt>addAuthRoute: wrapper to Lemonldap::NG::Handler::PSGI::Try <b>addAuthRoute()</b> method</dt> 
 
<dt>addUnauthRoute: wrapper to Lemonldap::NG::Handler::PSGI::Try <b>addUnauthRoute()</b> method</dt> 

</dl> <h3>Methods that must be provided by a Captcha module</h3>
<p><i>init_captcha($req)</i></p>
<p>This method is called when the protected form is built by LemonLDAP::NG. Your responsibility is to do any preparatory step, and provide LemonLDAP::NG with the HTML code that it has to display in the form to enable the Captcha.</p>
<p>This is done by setting &quot;$req-&gt;captchaHtml&quot;</p>
<p><i>check_captcha($req)</i></p>
<p>This method is called after the user submitted the protected form. Your responibility is to check the user's response (usually provided as a POST field), and return 0 if the response is incorrect, 1 if the response is correct.</p> <h2>LOGGING</h2>
<p>Logging is provided by &quot;$self-&gt;logger&quot; and &quot;$self-&gt;userLogger&quot;. See Lemonldap::NG::Portal::Main::Plugin for a detailed description of logging levels.</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
