---
title: "Alien::Build::Manual::Security(3)"
name: "alien-build-manual-security"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-manual-security/"
description: "Alien::Build::Manual::Security – General alien author documentation"
---

<p>Alien::Build::Manual::Security – General alien author documentation</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> perldoc Alien::Build::Manual::Security</code></pre><h2>DESCRIPTION</h2>
<p>You are rightly concerned that an Alien might be downloading something random off the internet. This manual will describe some of the real risks and go over how you can mitigate them.</p> <h3>no warranty</h3>
<p>Alien::Build provides Alien authors with tools to add external non-Perl dependencies to CPAN modules. It is open source software that is entirely volunteer driven, meaning the people writing this software are not getting compensated monetarily for the work. As such, we do our best not to intentionally introduce security vulnerabilities into our modules, or their dependencies. But it is also not our responsibility either. If you are operating in an environment where you need absolute security, you need to carefully audit <i>all</i> of the software that you use.</p> <h3>Alien::Build vs. CPAN</h3>
<p>I suppose you could argue that Alien::Build based Aliens and Aliens in general are inherently less secure than the the Perl modules on CPAN that don't download random stuff off the internet. Worse yet, Aliens might be downloading from insecure sources like &quot;http&quot; or &quot;ftp&quot;.</p>
<p>This argument falls apart pretty quickly when you realize that</p>
<dl> 
<dt>1.</dt> 
<dd>Perl modules from CPAN are in fact random stuff off the internet. Most modules, when installed execute a &quot;Makefile.PL&quot; which can execute completely arbitrary Perl code. Without a proper audit or firewalls that CPAN code could be making connections to insecure sources like &quot;http&quot; if they are not themselves doing something nefarious.</dd> 
<dt>2.</dt> 
<dd>By default, the most frequently used CPAN client App::cpanminus uses &quot;http&quot; to fetch CPAN modules. So unless you have specifically configured it to connect to a secure source you are downloading even more random stuff than usual off the internet.</dd>
</dl>
<p>The TL;DR is that if you are using a Perl module, whether it be &quot;Foo::PP&quot;, &quot;Foo::XS&quot; or &quot;Alien::libfoo&quot; and you are concerned about security you need to audit all of your Perl modules, not just the Alien ones.</p> <h3>Restricting Alien::Build by environment</h3>
<p>Okay, granted you need to audit software for security regardless of if it is Alien, you still don't like the idea of downloading external dependencies and you can't firewall just the CPAN module installs.</p>
<p>Alien::Build based Aliens respect a number of environment variables that at least give you some control over how aggresive Alien::Build will be at fetching random stuff off the internet.</p>
<dl> 
<dt>&quot;ALIEN_DOWNLOAD_RULE&quot;</dt> 
<dd>This environment variable configures how Alien::Build will deal with insecure protocols and files that do not include a cryptographic signature. <p>Part of the design of the Alien::Build system is that it typically tries to download the latest version of a package instead of a fixed version, so that the Alien doesn't need to be updated when a new alienized package is released. This means that we frequently have to rely on TLS or bundled alienized packages to ensure that the alienized package is fetched securely.</p> <p>Recently (as of Alien::Build 2.59) we started supporting cryptographic signatures defined in alienfiles, but they are not yet very common, and they only really work when a single alienized package URL is hard coded into the alienfile instead of the more typical mode of operation where the latest version is downloaded.</p> </dd>
</dl> <dl> 
<dt>warn</dt> 
<dd>This mode will warn you if an Alien::Build based Alien attempts to fetch a alienized package insecurely. It will also warn you if a package doesn't have a cryptographic signature. Neither of these things wild stop the Alien from being installed. <p>This is unfortunately currently the default mode of Alien::Build, for historical reasons. Once plugins and Aliens are updated to either use secure fetch (TLS or bundled alienized packages), or cryptographic signatures, the default will be changed to &quot;digest_or_encrypt&quot;.</p> </dd> 
<dt>digest_or_encrypt</dt> 
<dd>This mode will require that before an alienized package is extracted that it is either fetched via a secure protocol (&quot;http&quot; or &quot;file&quot;), or the package matches a cryptographic signature. <p>This will likely be the default for Alien::Build in the near future, but it doesn't hurt to set it now, if you don't mind submitting tickets to Aliens or plugins that don't support this mode yet.</p> </dd>
</dl> 
<dl> 
<dt>&quot;ALIEN_INSTALL_NETWORK&quot;</dt> 
<dd>By design Aliens should use local installs of libraries and tools before downloading source from the internet. Setting this environment variable to false, will instruct Alien::Build to not attempt to fetch the alienized package off the internet if it is not available locally or as a bundled package. <p>This is similar to setting &quot;ALIEN_INSTALL_TYPE&quot; to &quot;system&quot; (see below), except it does allow Aliens that bundle their alienized package inside the CPAN package tarball.</p> <p>Some Aliens will not install properly at first, but when they error you can install the system package and try to re-install the Alien.</p> </dd> 
<dt>&quot;ALIEN_INSTALL_TYPE&quot;</dt> 
<dd>Setting &quot;ALIEN_INSTALL_TYPE&quot; to &quot;system&quot; is similar to setting &quot;ALIEN_INSTALL_NETWORK&quot; to false, except that bundled alienized packages will also be rejected. This environment variable is really intended for use by operating system vendors packaging Aliens, or for Alien developer testing (in CI for example). For some who want to restrict how Aliens install this might be the right tool to reach for.</dd>
</dl>
<p>Note that this is definitely best effort. If the Alien author makes a mistake or is malicious they could override these environment variables inside the &quot;Makefile.PL&quot;, so you still need to audit any software to ensure that it doesn't fetch source off the internet.</p> <h3>Security Related Plugins</h3>
<p>There are a number of plugins that give the user or installer control over how Alien::Build behaves, and may be useful for rudimentary security.</p>
<dl> 
<dt>Alien::Build::Plugin::Fetch::Prompt</dt> 
<dd>This plugin will prompt before fetching any remote files. This only really works when you are installing Aliens interactively.</dd> 
<dt>Alien::Build::Plugin::Fetch::HostAllowList</dt> 
<dd>This plugin will only allow fetching from hosts that are in an allow list.</dd> 
<dt>Alien::Build::Plugin::Fetch::HostBlockList</dt> 
<dd>This plugin will not allow fetching from hosts that are in a block list.</dd> 
<dt>Alien::Build::Plugin::Fetch::Rewrite</dt> 
<dd>This plugin can re-write fetched URLs before the request is made. This can be useful if you have a local mirror of certain sources that you want to use instead of fetching from the wider internet.</dd> 
<dt>Alien::Build::Plugin::Probe::Override</dt> 
<dd>This plugin can override the &quot;ALIEN_INSTALL_TYPE&quot; on a perl-Alien basis. This can be useful if you want to install some Aliens in &quot;share&quot; mode, but generally want to enforce &quot;system&quot; mode.</dd>
</dl> <h3>local configuration</h3>
<p>You can configure the way Alien::Build based Aliens are installed with the local configuration file &quot;~/.alienbuild/rc.pl&quot;. See Alien::Build::rc for details.</p> <h2>CAVEATS</h2>
<p>This whole document is caveats, but if you haven't gotten it by now then, fundamentally if you need to use Perl modules securely then you need to audit the code for security vulnerabilities. If you think that the security of Alien::Build and the Aliens that depend on it, then <i>patches welcome</i>.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Alien::Build::Manual</dt> 
<dd>Other Alien::Build manuals.</dd>
</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Roy Storey (KIWIROY)</p>
<p>Ilya Pavlov</p>
<p>David Mertens (run4flat)</p>
<p>Mark Nunberg (mordy, mnunberg)</p>
<p>Christian Walde (Mithaldu)</p>
<p>Brian Wightman (MidLifeXis)</p>
<p>Zaki Mughal (zmughal)</p>
<p>mohawk (mohawk2, ETJ)</p>
<p>Vikas N Kumar (vikasnkumar)</p>
<p>Flavio Poletti (polettix)</p>
<p>Salvador Fandiño (salva)</p>
<p>Gianni Ceccarelli (dakkar)</p>
<p>Pavel Shaydo (zwon, trinitum)</p>
<p>Kang-min Liu (劉康民, gugod)</p>
<p>Nicholas Shipp (nshp)</p>
<p>Juan Julián Merelo Guervós (JJ)</p>
<p>Joel Berger (JBERGER)</p>
<p>Petr Písař (ppisar)</p>
<p>Lance Wicks (LANCEW)</p>
<p>Ahmad Fatoum (a3f, ATHREEF)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Duke Leto (LETO)</p>
<p>Shoichi Kaji (SKAJI)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Paul Evans (leonerd, PEVANS)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>nick nauwelaerts (INPHOBIA)</p>
<p>Florian Weimer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
