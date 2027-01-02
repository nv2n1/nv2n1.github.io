---
title: "Lemonldap::NG::Manager::Conf::Parser(3)"
name: "lemonldap-ng-manager-conf-parser"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-manager-conf-parser/"
description: "Lemonldap::NG::Manager::Conf::Parser – Perl extension for parsing new uploaded configurations."
---

<p>Lemonldap::NG::Manager::Conf::Parser – Perl extension for parsing new uploaded configurations.</p> <h2>SYNOPSIS</h2>
<pre><code>  require Lemonldap::NG::Manager::Conf::Parser;
  my $parser = Lemonldap::NG::Manager::Conf::Parser-&gt;new(
      { tree =&gt; $new, refConf =&gt; $self-&gt;currentConf }
  );
  my $res = { result =&gt; $parser-&gt;check };
  $res-&gt;{message} = $parser-&gt;{message};
  foreach my $t (qw(errors warnings changes)) {
      push @{ $res-&gt;{details} }, { message =&gt; $t, items =&gt; $parser-&gt;$t }
        if ( @{$parser-&gt;$t} );
  }</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Manager::Conf::Parser checks new configuration</p>
<p>This package is used by Manager to examine uploaded configuration. It is currently called using <b>check()</b> which return a boolean. <b>check()</b> looks if a newConf is available. If not, it builds it from uploaded JSON (using <b>scanTree()</b> subroutine)</p>
<p>Messages are stored in <b>errors()</b>, <b>warnings()</b> and <b>changes()</b> as arrays.</p>
<p>This interface uses Plack to be compatible with CGI, FastCGI,...</p> <h2>SEE ALSO</h2>
<p>Lemonldap::NG::Manager, &lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p>
<p>If you want to report a bug concerning configuration upload, please change HIGHDEBUG constant value to produce more logs. Then post them in the Gitlab ticket.</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
