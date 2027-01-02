---
title: "MooX::File::ConfigDir(3)"
name: "moox-file-configdir"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-file-configdir/"
description: "MooX::File::ConfigDir – Moo eXtension for File::ConfigDir"
---

<p>MooX::File::ConfigDir – Moo eXtension for File::ConfigDir</p> <h2>SYNOPSIS</h2>
<pre><code>    my App;
    use Moo;
    with MooX::File::ConfigDir;
    1;
    package main;
    my $app = App-&gt;new();
    $app-&gt;config_identifier('MyProject');
    my @cfgdirs = @{ $app-&gt;config_dirs };
    # install support
    my $site_cfg_dir = $app-&gt;site_cfg_dir-&gt;[0];
    my $vendor_cfg_dir = $app-&gt;site_cfg_dir-&gt;[0];</code></pre><h2>DESCRIPTION</h2>
<p>This module is a helper for easily find configuration file locations. Whether to use this information for find a suitable place for installing them or looking around for finding any piece of settings, heavily depends on the requirements.</p> <h2>ATTRIBUTES</h2> <h3>config_identifier</h3>
<p>Allows to deal with a global unique identifier passed to the functions of File::ConfigDir. Using it encapsulates configuration files from the other ones (e.g. &quot;/etc/apache2&quot; vs. &quot;/etc&quot;).</p>
<p>&quot;config_identifier&quot; can be initialized by specifying it as parameter during object construction or via inheriting default builder (&quot;_build_config_identifier&quot;).</p> <h3>system_cfg_dir</h3>
<p>Provides the configuration directory where configuration files of the operating system resides. For details see &quot;system_cfg_dir&quot; in File::ConfigDir.</p> <h3>desktop_cfg_dir</h3>
<p>Provides the configuration directory where configuration files of the desktop applications resides. For details see &quot;desktop_cfg_dir&quot; in File::ConfigDir.</p> <h3>xdg_config_dirs</h3>
<p>Alias for desktop_cfg_dir to support XDG Base Directory Specification &lt;http://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html&gt;</p> <h3>core_cfg_dir</h3>
<p>Provides the configuration directory of the Perl5 core location. For details see &quot;core_cfg_dir&quot; in File::ConfigDir.</p> <h3>site_cfg_dir</h3>
<p>Provides the configuration directory of the Perl5 sitelib location. For details see &quot;site_cfg_dir&quot; in File::ConfigDir.</p> <h3>vendor_cfg_dir</h3>
<p>Provides the configuration directory of the Perl5 vendorlib location. For details see &quot;vendor_cfg_dir&quot; in File::ConfigDir.</p> <h3>singleapp_cfg_dir</h3>
<p>Provides the configuration directory of $0 if it's installed as a separate package - either a program bundle (TSM, Oracle DB) or an independent package combination (e.g. via PkgSrc &lt;http://www.pkgsrc.org/&gt; For details see &quot;singleapp_cfg_dir&quot; in File::ConfigDir.</p> <h3>vendorapp_cfg_dir</h3>
<p>Provides the configuration directory of $0 if it's installed as a separate package via a vendor installation as e.g. PkgSrc &lt;http://www.pkgsrc.org/&gt; or Homebrew &lt;https://brew.sh/&gt;. For details see &quot;vendorapp_cfg_dir&quot; in File::ConfigDir.</p> <h3>local_cfg_dir</h3>
<p>Returns the configuration directory for distribution independent, 3rd party applications. For details see &quot;local_cfg_dir&quot; in File::ConfigDir.</p> <h3>locallib_cfg_dir</h3>
<p>Provides the configuration directory of the Perl5 local::lib environment location. For details see &quot;locallib_cfg_dir&quot; in File::ConfigDir.</p> <h3>here_cfg_dir</h3>
<p>Provides the path for the &quot;etc&quot; directory below the current working directory. For details see &quot;here_cfg_dir&quot; in File::ConfigDir.</p> <h3>user_cfg_dir</h3>
<p>Provides the users home folder using File::HomeDir. For details see &quot;user_cfg_dir&quot; in File::ConfigDir.</p> <h3>xdg_config_home</h3>
<p>Returns the user configuration directory for desktop applications. For details see &quot;xdg_config_home&quot; in File::ConfigDir.</p> <h3>config_dirs</h3>
<p>Tries to get all available configuration directories as described above. Returns those who exists and are readable. For details see &quot;config_dirs&quot; in File::ConfigDir.</p> <h2>AUTHOR</h2>
<p>Jens Rehsack, &quot;&lt;rehsack at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-MooX-File-ConfigDir at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=MooX-File-ConfigDir&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MooX::File::ConfigDir
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooX-File-ConfigDir&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MooX-File-ConfigDir&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/m/MooX-File-ConfigDir&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MooX-File-ConfigDir/&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2013-2020 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
