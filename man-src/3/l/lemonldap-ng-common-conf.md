---
title: "Lemonldap::NG::Common::Conf(3)"
name: "lemonldap-ng-common-conf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-conf/"
description: "Lemonldap::NG::Common::Conf – Perl extension written to manage Lemonldap::NG Web-SSO configuration."
---

<p>Lemonldap::NG::Common::Conf – Perl extension written to manage Lemonldap::NG Web-SSO configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lemonldap::NG::Common::Conf;
  # Lemonldap::NG::Common::Conf reads loacl configuration from lemonldap-ng.ini.
  # Parameters can be overridden in a hash:
  my $confAccess = new Lemonldap::NG::Common::Conf(
              {
                  type=&gt;'File',
                  dirName=&gt;"/tmp/",
                  # To use local cache, set :
                  localStorage =&gt; "Cache::FileCache",
                  localStorageOptions = {
                      'namespace' =&gt; 'lemonldap-ng-config',
                      'default_expires_in' =&gt; 600,
                      'directory_umask' =&gt; '007',
                      'cache_root' =&gt; '/tmp',
                      'cache_depth' =&gt; 5,
                  },
              },
    ) or die "Unable to build Lemonldap::NG::Common::Conf, see Apache logs";
  # Next, get global configuration. Note that local parameters override global
  # ones
  my $config = $confAccess-&gt;getConf();</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Common::Conf is used by all Lemonldap::NG packages to access to local/global configuration.</p> <h3>SUBROUTINES</h3>
<dl> 
<dt>•</dt> 
<dd><b>new</b> (constructor) <p>It can takes any Lemonldap::NG parameter to override configuration. The 'confFile' parameter can be used to override lemonldap-ng.ini path. Examples:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Set another lemonldap-ng.ini file</b> <br/> $confAccess = new Lemonldap::NG::Common::Conf( <br/> { confFile =&gt; '/opt/lemonldap-ng.ini' } ); =item * <b>Override global storage</b>: <br/> $confAccess = new Lemonldap::NG::Common::Conf( <br/> { <br/> type =&gt; 'File', <br/> dirName =&gt; '/var/lib/lemonldap-ng/conf', <br/> });</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>getConf</b>: returns a hash reference to the configuration. it takes a hash reference as first argument containing 2 optional parameters:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;cfgNum =&quot; $number&gt;: the number of the configuration wanted. If this argument is omitted, the last configuration is returned.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>saveConf</b>: stores the Lemonldap::NG configuration passed in argument (hash reference). it returns the number of the new configuration.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
