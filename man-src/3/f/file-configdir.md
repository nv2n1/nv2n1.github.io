---
title: "File::ConfigDir(3)"
name: "file-configdir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-configdir/"
description: "File::ConfigDir – Get directories of configuration files"
---

<p>File::ConfigDir – Get directories of configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::ConfigDir ':ALL';
    my @cfgdirs = config_dirs();
    my @appcfgdirs = config_dirs('app');
    # install support
    my $site_cfg_dir = (site_cfg_dir())[0];
    my $vendor_cfg_dir = (site_cfg_dir()))[0];</code></pre><h2>DESCRIPTION</h2>
<p>This module is a helper for installing, reading and finding configuration file locations. It's intended to work in every supported Perl5 environment and will always try to Do The Right Thing(TM).</p>
<p>&quot;File::ConfigDir&quot; is a module to help out when perl modules (especially applications) need to read and store configuration files from more than one location. Writing user configuration is easy thanks to File::HomeDir, but what when the system administrator needs to place some global configuration or there will be system related configuration (in &quot;/etc&quot; on UNIX(TM) or $ENV{windir} on Windows(TM)) and some network configuration in NFS mapped &quot;/etc/p5-app&quot; or &quot;$ENV{ALLUSERSPROFILE} . &quot;\\Application Data\\p5-app&quot;&quot;, respectively.</p>
<p>&quot;File::ConfigDir&quot; has no &quot;do what I mean&quot; mode - it's entirely up to the user to pick the right directory for each particular application.</p> <h2>EXPORT</h2>
<p>Every function listed below can be exported, either by name or using the tag &quot;:ALL&quot;.</p> <h2>SUBROUTINES/METHODS</h2>
<p>All functions can take one optional argument as application specific configuration directory. If given, it will be embedded at the right (TM) place of the resulting path.</p> <h3>system_cfg_dir</h3>
<p>Returns the configuration directory where configuration files of the operating system resides. For Unices this is &quot;/etc&quot;, for MSWin32 it's the value of the environment variable &quot;%windir%&quot;.</p> <h3>machine_cfg_dir</h3>
<p>Alias for desktop_cfg_dir - deprecated.</p> <h3>xdg_config_dirs</h3>
<p>Alias for desktop_cfg_dir</p> <h3>desktop_cfg_dir</h3>
<p>Returns the configuration directory where configuration files of the desktop applications resides. For Unices this is &quot;/etc/xdg&quot;, for MSWin32 it's the value of the environment variable &quot;%ALLUSERSPROFILE%&quot; concatenated with the basename of the environment variable &quot;%APPDATA%&quot;.</p> <h3>core_cfg_dir</h3>
<p>Returns the &quot;etc&quot; directory below $Config{prefix}.</p> <h3>site_cfg_dir</h3>
<p>Returns the &quot;etc&quot; directory below $Config{sitelib_stem} or the common base directory of $Config{sitelib} and $Config{sitebin}.</p> <h3>vendor_cfg_dir</h3>
<p>Returns the &quot;etc&quot; directory below $Config{vendorlib_stem} or the common base directory of $Config{vendorlib} and $Config{vendorbin}.</p> <h3>singleapp_cfg_dir</h3>
<p>Returns the configuration file for stand-alone installed applications. In Unix speak, installing JRE to &quot;/usr/local/jre-&lt;version&gt;&quot; means there is a &quot;/usr/local/jre-&lt;version&gt;/bin/java&quot; and going from it's directory name one above and into &quot;etc&quot; there is the <i>singleapp_cfg_dir</i>. For a Perl module it means, we're assuming that $FindBin::Bin is installed as a stand-alone package somewhere, e.g. into &quot;/usr/pkg&quot; - as recommended for pkgsrc &lt;http://www.pkgsrc.org/&gt;.</p> <h3>vendorapp_cfg_dir</h3>
<p>Returns the configuration file for vendor installed applications. In Unix speak, installing bacula to &quot;/opt/${vendor}&quot; means there is a &quot;/opt/${vendor}/bin/bacula&quot; and going from it's directory name one above and into &quot;etc&quot; there is the <i>vendorapp_cfg_dir</i>. For a Perl module it means, we're assuming that $FindBin::Bin is installed as a stand-alone package somewhere, e.g. into &quot;/usr/pkg&quot; - as recommended for pkgsrc &lt;http://www.pkgsrc.org/&gt;.</p> <h3>local_cfg_dir</h3>
<p>Returns the configuration directory for distribution independent, 3rd party applications. While this directory doesn't exists for MSWin32, there will be only the path &quot;/usr/local/etc&quot; for Unices.</p> <h3>locallib_cfg_dir</h3>
<p>Extracts the &quot;INSTALL_BASE&quot; from $ENV{PERL_MM_OPT} and returns the &quot;etc&quot; directory below it.</p> <h3>here_cfg_dir</h3>
<p>Returns the path for the &quot;etc&quot; directory below the current working directory.</p> <h3>user_cfg_dir</h3>
<p>Returns the users home folder using File::HomeDir. Without File::HomeDir, nothing is returned.</p> <h3>xdg_config_home</h3>
<p>Returns the user configuration directory for desktop applications. If $ENV{XDG_CONFIG_HOME} is not set, for MSWin32 the value of $ENV{APPDATA} is return and on Unices the &quot;.config&quot; directory in the users home folder. Without File::HomeDir, on Unices the returned list might be empty.</p> <h3>config_dirs</h3>
<pre>    @cfgdirs = config_dirs();
    @cfgdirs = config_dirs( 'appname' );
</pre>
<p>Tries to get all available configuration directories as described above. Returns those who exists and are readable.</p> <h3>_plug_dir_source</h3>
<pre>    my $dir_src = sub { return _better_config_dir(@_); }
    File::ConfigDir::_plug_dir_source($dir_src);
    my $pure_src = sub { return _better_config_plain_dir(@_); }
    File::ConfigDir::_plug_dir_source($pure_src, 1); # see 2nd arg is true
</pre>
<p>Registers more sources to ask for suitable directories to check or search for config files. Each &quot;config_dirs&quot; will traverse them in subsequent invocations, too.</p>
<p>Returns the number of directory sources in case of success. Returns nothing when $dir_src is not a code ref.</p> <h2>AUTHOR</h2>
<p>Jens Rehsack, &quot;&lt;rehsack at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-File-ConfigDir at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=File-ConfigDir&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc File::ConfigDir
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=File-ConfigDir&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/File-ConfigDir&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/File-ConfigDir&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/File-ConfigDir/&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks are sent out to Lars Dieckow (daxim) for his suggestion to add support for the Base Directory Specification of the Free Desktop Group. Matthew S. Trout (mst) earns the credit to suggest &quot;singleapp_cfg_dir&quot; and remind about &quot;/usr/local/etc&quot;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2010-2018 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p> <h2>SEE ALSO</h2>
<p>File::HomeDir, File::ShareDir, File::BaseDir (Unices only)</p>
