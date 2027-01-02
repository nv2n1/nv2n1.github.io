---
title: "CPAN::Mini::Inject::Config(3)"
name: "cpan-mini-inject-config"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-mini-inject-config/"
description: "CPAN::Mini::Inject::Config – Config for CPAN::Mini::Inject"
---

<p>CPAN::Mini::Inject::Config – Config for CPAN::Mini::Inject</p> <h2>SYNOPSIS</h2>
<pre><code>        my $config = CPAN::Mini::Inject::Config-&gt;new;</code></pre><h2>DESCRIPTION</h2> <h3>Configuration</h3>
<p>This is the default class dealing with the default CPAN::Mini::Inject config. The simplest config is a key-value file:</p>

<pre>        local: t/local/CPAN
        remote : http://localhost:11027
        repository: t/local/MYCPAN
        dirmode: 0775
        passive: yes
</pre>
<p>This module digests that and returns it as a hash reference. Any module that wants to use a different sort of config structure needs to return the same hash:</p>

<pre>        {
        local      =&gt; 't/local/CPAN',
        remote     =&gt; 'http://localhost:11027',
        repository =&gt; 't/local/MYCPAN',
        dirmode    =&gt; '0775',
        passive    =&gt; 'yes',
        }
</pre>
<ul> <li>dirmode <p>Set the permissions of created directories to the specified mode. The default value is based on umask if supported.</p> </li> <li>force <p>passthrough to CPAN::Mini.</p> </li> <li>local <p>(required) location to store local CPAN::Mini mirror</p> </li> <li>log_level <p>passthrough to CPAN::Mini</p> </li> <li>module_filters <p>passthrough to CPAN::Mini</p> </li> <li>passive <p>Enable passive FTP.</p> </li> <li>remote <p>(required) CPAN site(s) to mirror from. Multiple sites can be listed space separated.</p> </li> <li>repository <p>Location to store modules to add to the local CPAN::Mini mirror.</p> </li> <li>skip_cleanup <p>passthrough to CPAN::Mini</p> </li> <li>skip_perl <p>passthrough to CPAN::Mini</p> </li> <li>trace <p>passthrough to CPAN::Mini</p> </li>
</ul> <h3>Methods</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
 
<dt>config_file( [FILE] )</dt> 
 
<dt>load_config()</dt> 
<dd>loadcfg accepts a CPAN::Mini::Inject config file or if not defined will search the following four places in order:</dd>
</dl> <ul> <li>file pointed to by the environment variable &quot;MCPANI_CONFIG&quot;</li> <li><i>$HOME</i><i>/.mcpani/config</i></li> <li><i>/usr/local/etc/mcpani</i></li> <li><i>/etc/mcpani</i></li>
</ul> <p>loadcfg sets the instance variable cfgfile to the file found or undef if none is found.</p>

<pre> print &quot;$mcpi-&gt;{cfgfile}\n&quot;; # /etc/mcpani
</pre> <dl> 
<dt>parse_config()</dt> 
<dd>parsecfg reads the config file stored in the instance variable cfgfile and creates a hash in config with each setting.  <pre>  $mcpi-&gt;{config}{remote} # CPAN sites to mirror from.
    </pre> <p>parsecfg expects the config file in the following format:</p>  <pre> local: /www/CPAN
 remote: http://cpan.metacpan.org/
 repository: /work/mymodules
 passive: yes
 dirmode: 0755
    </pre> <p>If either local or remote are not defined parsecfg croaks.</p> </dd> 
<dt>get( DIRECTIVE )</dt> 
<dd>Return the value for the named configuration directive.</dd> 
<dt>&quot;set( DIRECTIVE, VALUE )&quot;</dt> 
<dd>Sets the value for the named configuration directive.</dd>
</dl> <h2>AUTHOR</h2>
<p>Shawn Sorichetti &quot;&lt;ssoriche@coloredblocks.net&gt;&quot;</p> <h2>SOURCE AVAILABILITY</h2>
<p>The main repository is on GitHub:</p>

<pre>        https://github.com/briandfoy/cpan-mini-inject
</pre>
<p>There are also backup repositories on several other services:</p>

<pre>        https://bitbucket.org/briandfoy/cpan-mini-inject
        https://codeberg.org/briandfoy/cpan-mini-inject
        https://gitlab.com/briandfoy/cpan-mini-inject
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2004 Shawn Sorichetti, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
