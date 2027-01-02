---
title: "Lemonldap::NG::Portal::MenuTab(3)"
name: "lemonldap-ng-portal-menutab"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-menutab/"
description: "Lemonldap:NG::Portal::MenuTab – Writing custom menu tabs for LemonLDAP::NG"
---

<p>Lemonldap:NG::Portal::MenuTab – Writing custom menu tabs for LemonLDAP::NG</p> <h2>SYNOPSIS</h2>
<pre><code>  package Lemonldap::NG::Portal::Plugins::CustomMenuTab;
  use strict;
  use warnings;
  use Mouse;
  our $VERSION = '0.1';
  extends 'Lemonldap::NG::Portal::Main::Plugin';
  use constant name =&gt; "CustomMenuTab";
  has rule =&gt; (
      is      =&gt; "ro",
      lazy    =&gt; 1,
      builder =&gt; sub { $_[0]-&gt;conf-&gt;{customPluginsParams}-&gt;{customMenuRule} },
  );
  with 'Lemonldap::NG::Portal::MenuTab';
  sub display {
      my ( $self, $req ) = @_;
      return {
          logo =&gt; "wrench",
          name =&gt; "myplugin",
          id   =&gt; "myplugin",
          html =&gt; $self-&gt;loadTemplate($req, "mytemplate"),
      };
  }
  sub init {
      my $self = shift;
      # [your initialization stuff]
      return 1;
  }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>A MenuTab module handles displaying an additional tab to authenticated users.</p> <h3>Methods that must be provided by a MenuTab module</h3>
<p><i>rule</i></p>
<p>This method must return the text of a rule that decides whether or not the tab is displayed to a user.</p>
<p>Rules can be simple expressions such as &quot;$uid eq &quot;dwho&quot;&quot;. If you want the tab to always be displayed, simply return a non-zero integer</p>

<pre>    use constant rule =&gt; 1;
</pre>
<p><i>name</i></p>
<p>This method must return a name for the plugin. This name is used for ordering the tab in the &quot;portalDisplayOrder&quot; variable. It is not displayed to the user.</p>
<p><i>display($req)</i></p>
<p>This method is called by the portal in order to display the tab. It takes the current request object as a parameters, and must return a hash with the following subkeys:</p>
<dl> 
<dt>&quot;logo&quot;: name of a fontawesome icon for the tab</dt> 
 
<dt>&quot;name&quot;: user-displayed name of the tab, which should be translated in <i>lang</i>.json files.</dt> 
 
<dt>&quot;id&quot;: HTML element id for the tab, must be unique</dt> 
 
<dt>&quot;html&quot;: HTML content of the tab</dt> 

</dl>
<p>The &quot;display&quot; method can call helper functions such as &quot;loadTemplate&quot; to render a template</p> <h3>Ordering of portal tabs</h3>
<p>You can use the &quot;portalDisplayOrder&quot; variable to change the order of portal tabs.</p>
<p>Use the &quot;name&quot; of your plugin in this list, or use the special &quot;_unknown&quot; keyword to specify an order for all plugin-managed tabs. If multiple modules are loaded, they will be displayed in the order they were loaded.</p>

<pre>    portalDisplayOrder = Appslist ChangePassword CustomMenuTab LoginHistory \
        OidcConsents _unknown Logout
</pre> <h2>METHODS</h2> <h3>Accessors and methods provided by Lemonldap::NG::Portal::Main::Plugin</h3>
<dl> 
<dt>p: portal object</dt> 
 
<dt>conf: configuration hash (as reference)</dt> 
 
<dt>logger alias for p-&gt;logger accessor</dt> 
 
<dt>userLogger alias for p-&gt;userLogger accessor</dt> 
 
<dt>error: alias for p-&gt;error method</dt> 
 
<dt>loadTemplate: render a HTML template from a .tpl file</dt> 

</dl> <h3>&quot;Routes&quot; management</h3>
<p>Like each module that inherits from Lemonldap::NG::Portal::Plugin, you can define dedicated routes in a MenuTab plugin.</p>
<dl> 
<dt>addAuthRoute: wrapper to Lemonldap::NG::Handler::PSGI::Try <b>addAuthRoute()</b> method</dt> 
 
<dt>addUnauthRoute: wrapper to Lemonldap::NG::Handler::PSGI::Try <b>addUnauthRoute()</b> method</dt> 

</dl> <h2>LOGGING</h2>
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
