---
title: "App::cpanminus(3)"
name: "app-cpanminus"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cpanminus/"
description: "App::cpanminus – get, unpack, build and install modules from CPAN"
---

<p>App::cpanminus – get, unpack, build and install modules from CPAN</p> <h2>SYNOPSIS</h2>
<pre><code>    cpanm Module</code></pre><p>Run "cpanm -h" or "perldoc cpanm" for more options.</p><h2>DESCRIPTION</h2>
<p>cpanminus is a script to get, unpack, build and install modules from CPAN and does nothing else.</p>
<p>It's dependency free (can bootstrap itself), requires zero configuration, and stands alone. When running, it requires only 10MB of RAM.</p> <h2>INSTALLATION</h2>
<p>There are several ways to install cpanminus to your system.</p> <h3>Package management system</h3>
<p>There are Debian packages, RPMs, FreeBSD ports, and packages for other operation systems available. If you want to use the package management system, search for cpanminus and use the appropriate command to install. This makes it easy to install &quot;cpanm&quot; to your system without thinking about where to install, and later upgrade.</p> <h3>Installing to system perl</h3>
<p>You can also use the latest cpanminus to install cpanminus itself:</p>

<pre>    curl -L https://cpanmin.us | perl - --sudo App::cpanminus
</pre>
<p>This will install &quot;cpanm&quot; to your bin directory like &quot;/usr/local/bin&quot; and you'll need the &quot;--sudo&quot; option to write to the directory, unless you configured &quot;INSTALL_BASE&quot; with local::lib.</p> <h3>Installing to local perl (perlbrew, plenv etc.)</h3>
<p>If you have perl in your home directory, which is the case if you use tools like perlbrew or plenv, you don't need the &quot;--sudo&quot; option, since you're most likely to have a write permission to the perl's library path. You can just do:</p>

<pre>    curl -L https://cpanmin.us | perl - App::cpanminus
</pre>
<p>to install the &quot;cpanm&quot; executable to the perl's bin path, like &quot;~/perl5/perlbrew/bin/cpanm&quot;.</p> <h3>Downloading the standalone executable</h3>
<p>You can also copy the standalone executable to whatever location you'd like.</p>

<pre>    cd ~/bin
    curl -L https://cpanmin.us/ -o cpanm
    chmod +x cpanm
</pre>
<p>This just works, but be sure to grab the new version manually when you upgrade because &quot;--self-upgrade&quot; might not work with this installation setup.</p> <h3>Troubleshoot: HTTPS warnings</h3>
<p>When you run &quot;curl&quot; commands above, you may encounter SSL handshake errors or certification warnings. This is due to your HTTP client (curl) being old, or SSL certificates installed on your system needs to be updated.</p>
<p>You're recommended to update the software or system if you can. If that is impossible or difficult, use the &quot;-k&quot; option with curl.</p> <h2>DEPENDENCIES</h2>
<p>perl 5.8.1 or later.</p>
<ul> <li>'tar' executable (bsdtar or GNU tar version 1.22 are recommended) or Archive::Tar to unpack files.</li> <li>C compiler, if you want to build XS modules.</li> <li>make</li> <li>Module::Build (core in 5.10)</li>
</ul> <h2>QUESTIONS</h2> <h3>How does cpanm get/parse/update the CPAN index?</h3>
<p>It queries the CPAN Meta DB site at &lt;http://cpanmetadb.plackperl.org/&gt;. The site is updated at least every hour to reflect the latest changes from fast syncing mirrors. The script then also falls back to query the module at &lt;http://metacpan.org/&gt; using its search API.</p>
<p>Upon calling these API hosts, cpanm (1.6004 or later) will send the local perl versions to the server in User-Agent string by default. You can turn it off with &quot;--no-report-perl-version&quot; option. Read more about the option with cpanm, and read more about the privacy policy about this data collection at &lt;http://cpanmetadb.plackperl.org/#privacy&gt;</p>
<p>Fetched files are unpacked in &quot;~/.cpanm&quot; and automatically cleaned up periodically. You can configure the location of this with the &quot;PERL_CPANM_HOME&quot; environment variable.</p> <h3>Where does this install modules to? Do I need root access?</h3>
<p>It installs to wherever ExtUtils::MakeMaker and Module::Build are configured to (via &quot;PERL_MM_OPT&quot; and &quot;PERL_MB_OPT&quot;).</p>
<p>By default, it installs to the site_perl directory that belongs to your perl. You can see the locations for that by running &quot;perl -V&quot; and it will be likely something under &quot;/opt/local/perl/...&quot; if you're using system perl, or under your home directory if you have built perl yourself using perlbrew or plenv.</p>
<p>If you've already configured local::lib on your shell, cpanm respects that settings and modules will be installed to your local perl5 directory.</p>
<p>At a boot time, cpanminus checks whether you have already configured local::lib, or have a permission to install modules to the site_perl directory. If neither, i.e. you're using system perl and do not run cpanm as a root, it automatically sets up local::lib compatible installation path in a &quot;perl5&quot; directory under your home directory.</p>
<p>To avoid this, run &quot;cpanm&quot; either as a root user, with &quot;--sudo&quot; option, or with &quot;--local-lib&quot; option.</p> <h3>cpanminus can't install the module XYZ. Is it a bug?</h3>
<p>It is more likely a problem with the distribution itself. cpanminus doesn't support or may have issues with distributions such as follows:</p>
<ul> <li>Tests that require input from STDIN.</li> <li>Build.PL or Makefile.PL that prompts for input even when &quot;PERL_MM_USE_DEFAULT&quot; is enabled.</li> <li>Modules that have invalid numeric values as VERSION (such as &quot;1.1a&quot;)</li>
</ul>
<p>These failures can be reported back to the author of the module so that they can fix it accordingly, rather than to cpanminus.</p> <h3>Does cpanm support the feature XYZ of CPAN and CPANPLUS?</h3>
<p>Most likely not. Here are the things that cpanm doesn't do by itself.</p>
<p>If you need these features, use CPAN, CPANPLUS or the standalone tools that are mentioned.</p>
<ul> <li>CPAN testers reporting. See App::cpanminus::reporter</li> <li>Building RPM packages from CPAN modules</li> <li>Listing the outdated modules that needs upgrading. See App::cpanoutdated</li> <li>Showing the changes of the modules you're about to upgrade. See cpan-listchanges</li> <li>Patching CPAN modules with distroprefs.</li>
</ul>
<p>See cpanm or &quot;cpanm -h&quot; to see what cpanminus <i>can</i> do :)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010- Tatsuhiko Miyagawa</p>
<p>The standalone executable contains the following modules embedded.</p>
<dl> 
<dt>CPAN::DistnameInfo Copyright 2003 Graham Barr</dt> 
 
<dt>local::lib Copyright 2007-2009 Matt S Trout</dt> 
 
<dt>HTTP::Tiny Copyright 2011 Christian Hansen</dt> 
 
<dt>Module::Metadata Copyright 2001-2006 Ken Williams. 2010 Matt S Trout</dt> 
 
<dt>version Copyright 2004-2010 John Peacock</dt> 
 
<dt>JSON::PP Copyright 2007-2011 by Makamaka Hannyaharamitu</dt> 
 
<dt>CPAN::Meta, CPAN::Meta::Requirements Copyright (c) 2010 by David Golden and Ricardo Signes</dt> 
 
<dt>CPAN::Meta::YAML Copyright 2010 Adam Kennedy</dt> 
 
<dt>CPAN::Meta::Check Copyright (c) 2012 by Leon Timmermans</dt> 
 
<dt>File::pushd Copyright 2012 David Golden</dt> 
 
<dt>parent Copyright (c) 2007-10 Max Maischein</dt> 
 
<dt>Parse::PMFile Copyright 1995 - 2013 by Andreas Koenig, Copyright 2013 by Kenichi Ishigaki</dt> 
 
<dt>String::ShellQuote by Roderick Schertler</dt> 

</dl> <h2>LICENSE</h2>
<p>This software is licensed under the same terms as Perl.</p> <h2>CREDITS</h2> <h3>CONTRIBUTORS</h3>
<p>Patches and code improvements were contributed by:</p>
<p>Goro Fuji, Kazuhiro Osawa, Tokuhiro Matsuno, Kenichi Ishigaki, Ian Wells, Pedro Melo, Masayoshi Sekimura, Matt S Trout (mst), squeeky, horus and Ingy dot Net.</p> <h3>ACKNOWLEDGEMENTS</h3>
<p>Bug reports, suggestions and feedbacks were sent by, or general acknowledgement goes to:</p>
<p>Jesse Vincent, David Golden, Andreas Koenig, Jos Boumans, Chris Williams, Adam Kennedy, Audrey Tang, J. Shirley, Chris Prather, Jesse Luehrs, Marcus Ramberg, Shawn M Moore, chocolateboy, Chirs Nehren, Jonathan Rockway, Leon Brocard, Simon Elliott, Ricardo Signes, AEvar Arnfjord Bjarmason, Eric Wilhelm, Florian Ragwitz and xaicron.</p> <h2>COMMUNITY</h2>
<dl> 
<dt>&lt;http://github.com/miyagawa/cpanminus&gt; - source code repository, issue tracker</dt> 
 
<dt>&lt;irc://irc.perl.org/#cpanm&gt; - discussions about cpanm and its related tools</dt> 

</dl> <h2>NO WARRANTY</h2>
<p>This software is provided &quot;as-is,&quot; without any express or implied warranty. In no event shall the author be held liable for any damages arising from the use of the software.</p> <h2>SEE ALSO</h2>
<p>CPAN CPANPLUS pip</p>
