---
title: "ExtUtils::InstallPaths(3)"
name: "extutils-installpaths"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-installpaths/"
description: "ExtUtils::InstallPaths – Build.PL install path logic made easy"
---

<p>ExtUtils::InstallPaths – Build.PL install path logic made easy</p> <h2>VERSION</h2>
<p>version 0.015</p> <h2>SYNOPSIS</h2>
<pre><code> use ExtUtils::InstallPaths;
 use ExtUtils::Install 'install';
 GetOptions(\my %opt, 'install_base=s', 'install_path=s%', 'installdirs=s', 'destdir=s', 'prefix=s', 'uninst:1', 'verbose:1');
 my $paths = ExtUtils::InstallPaths-&gt;new(%opt, dist_name =&gt; $dist_name);
 install($paths-&gt;install_map, $opt{verbose}, 0, $opt{uninst});</code></pre><h2>DESCRIPTION</h2>
<p>This module tries to make install path resolution as easy as possible.</p>
<p>When you want to install a module, it needs to figure out where to install things. The nutshell version of how this works is that default installation locations are determined from ExtUtils::Config, and they may be individually overridden by using the &quot;install_path&quot; attribute. An &quot;install_base&quot; attribute lets you specify an alternative installation root like <i>/home/foo</i> and &quot;prefix&quot; does something similar in a rather different (and more complicated) way. &quot;destdir&quot; lets you specify a temporary installation directory like <i>/tmp/install</i> in case you want to create bundled-up installable packages.</p>
<p>The following types are supported by default.</p>
<ul> <li>lib <p>Usually pure-Perl module files ending in <i>.pm</i> or <i>.pod</i>.</p> </li> <li>arch <p>&quot;Architecture-dependent&quot; module files, usually produced by compiling XS, Inline, or similar code.</p> </li> <li>script <p>Programs written in pure Perl. In order to improve reuse, you may want to make these as small as possible - put the code into modules whenever possible.</p> </li> <li>bin <p>&quot;Architecture-dependent&quot; executable programs, i.e. compiled C code or something. Pretty rare to see this in a perl distribution, but it happens.</p> </li> <li>bindoc <p>Documentation for the stuff in &quot;script&quot; and &quot;bin&quot;. Usually generated from the POD in those files. Under Unix, these are manual pages belonging to the 'man1' category. Unless explicitly set, this is only available on platforms supporting manpages.</p> </li> <li>libdoc <p>Documentation for the stuff in &quot;lib&quot; and &quot;arch&quot;. This is usually generated from the POD in <i>.pm</i> and <i>.pod</i> files. Under Unix, these are manual pages belonging to the 'man3' category. Unless explicitly set, this is only available on platforms supporting manpages.</p> </li> <li>binhtml <p>This is the same as &quot;bindoc&quot; above, but applies to HTML documents. Unless explicitly set, this is only available when perl was configured to do so.</p> </li> <li>libhtml <p>This is the same as &quot;libdoc&quot; above, but applies to HTML documents. Unless explicitly set, this is only available when perl was configured to do so.</p> </li>
</ul> <h2>ATTRIBUTES</h2> <h3>installdirs</h3>
<p>The default destinations for these installable things come from entries in your system's configuration. You can select from three different sets of default locations by setting the &quot;installdirs&quot; parameter as follows:</p>

<pre>                          'installdirs' set to:
                   core          site                vendor
              uses the following defaults from ExtUtils::Config:
  lib     =&gt; installprivlib  installsitelib      installvendorlib
  arch    =&gt; installarchlib  installsitearch     installvendorarch
  script  =&gt; installscript   installsitescript   installvendorscript
  bin     =&gt; installbin      installsitebin      installvendorbin
  bindoc  =&gt; installman1dir  installsiteman1dir  installvendorman1dir
  libdoc  =&gt; installman3dir  installsiteman3dir  installvendorman3dir
  binhtml =&gt; installhtml1dir installsitehtml1dir installvendorhtml1dir [*]
  libhtml =&gt; installhtml3dir installsitehtml3dir installvendorhtml3dir [*]
  * Under some OS (eg. MSWin32) the destination for HTML documents is determined by the C&lt;Config.pm&gt; entry C&lt;installhtmldir&gt;.
</pre>
<p>The default value of &quot;installdirs&quot; is &quot;site&quot;.</p> <h3>install_base</h3>
<p>You can also set the whole bunch of installation paths by supplying the &quot;install_base&quot; parameter to point to a directory on your system. For instance, if you set &quot;install_base&quot; to &quot;/home/ken&quot; on a Linux system, you'll install as follows:</p>

<pre>  lib     =&gt; /home/ken/lib/perl5
  arch    =&gt; /home/ken/lib/perl5/i386-linux
  script  =&gt; /home/ken/bin
  bin     =&gt; /home/ken/bin
  bindoc  =&gt; /home/ken/man/man1
  libdoc  =&gt; /home/ken/man/man3
  binhtml =&gt; /home/ken/html
  libhtml =&gt; /home/ken/html
</pre> <h3>prefix</h3>
<p>This sets a prefix, identical to ExtUtils::MakeMaker's PREFIX option. This does something similar to &quot;install_base&quot; in a much more complicated way.</p> <h3><b>config()</b></h3>
<p>The ExtUtils::Config object used for this object.</p> <h3>verbose</h3>
<p>The verbosity of ExtUtils::InstallPaths. It defaults to 0</p> <h3>create_packlist</h3>
<p>Together with &quot;module_name&quot; this controls whether a packlist will be added; it defaults to 1.</p> <h3>dist_name</h3>
<p>The name of the current module.</p> <h3>module_name</h3>
<p>The name of the main module of the package. This is required for packlist creation, but in the future it may be replaced by dist_name. It defaults to &quot;dist_name =~ s/-/::/gr&quot; if dist_name is set.</p> <h3>destdir</h3>
<p>If you want to install everything into a temporary directory first (for instance, if you want to create a directory tree that a package manager like &quot;rpm&quot; or &quot;dpkg&quot; could create a package from), you can use the &quot;destdir&quot; parameter. E.g. Setting &quot;destdir&quot; to &quot;/tmp/foo&quot; will effectively install to &quot;/tmp/foo/$sitelib&quot;, &quot;/tmp/foo/$sitearch&quot;, and the like, except that it will use &quot;File::Spec&quot; to make the pathnames work correctly on whatever platform you're installing on.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new ExtUtils::InstallPaths object. <b>All attributes are valid arguments</b> to the constructor, as well as this:</p>
<ul> <li>install_path <p>This must be a hashref with the type as keys and the destination as values.</p> </li> <li>install_base_relpaths <p>This must be a hashref with types as keys and a path relative to the install_base as value.</p> </li> <li>prefix_relpaths <p>This must be a hashref any of these three keys: core, vendor, site. Each of the values mush be a hashref with types as keys and a path relative to the prefix as value. You probably want to make these three hashrefs identical.</p> </li> <li>original_prefix <p>This must be a hashref with the legal installdirs values as keys and the prefix directories as values.</p> </li> <li>install_sets <p>This mush be a hashref with the legal installdirs are keys, and the values being hashrefs with types as keys and locations as values.</p> </li>
</ul> <h3><b>install_map()</b></h3>
<p>Return a map suitable for use with ExtUtils::Install. <b>In most cases, this is the only method you'll need</b>.</p> <h3>install_destination($type)</h3>
<p>Returns the destination of a certain type.</p> <h3><b>install_types()</b></h3>
<p>Return a list of all supported install types in the current configuration.</p> <h3>is_default_installable($type)</h3>
<p>Given a file type, will return true if the file type would normally be installed when neither install-base nor prefix has been set. I.e. it will be true only if the path is set from the configuration object or set explicitly by the user via install_path.</p> <h3>install_path($type)</h3>
<p>Gets the install path for a certain type.</p> <h3>install_sets($installdirs, $type)</h3>
<p>Get the path for a certain $type with a certain $installdirs.</p> <h3>install_base_relpaths($type, $relpath)</h3>
<p>Get the relative paths for use with install_base for a certain type.</p> <h3>prefix_relative($installdirs, $type)</h3>
<p>Gets the path of a certain $type and $installdirs relative to the prefix.</p> <h3>prefix_relpaths($install_dirs, $type)</h3>
<p>Get the default relative path to use in case the config install paths cannot be prefixified. You do not want to use this to get any relative path, but may require it to set it for custom types.</p> <h3>original_prefix($installdirs)</h3>
<p>Get the original prefix for a certain type of $installdirs.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Build.PL spec &lt;http://github.com/dagolden/cpan-api-buildpl/blob/master/lib/CPAN/API/BuildPL.pm&gt;</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Ken Williams &lt;kwilliams@cpan.org&gt;</li> <li>Leon Timmermans &lt;fawaka@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Ken Williams, Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
