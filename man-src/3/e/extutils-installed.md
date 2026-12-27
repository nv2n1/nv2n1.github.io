---
title: "ExtUtils::Installed(3)"
name: "extutils-installed"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-installed/"
description: "ExtUtils::Installed – Inventory management of installed modules"
---

<p>ExtUtils::Installed – Inventory management of installed modules</p> <h2>SYNOPSIS</h2>
<pre><code>   use ExtUtils::Installed;
   my ($inst) = ExtUtils::Installed-&gt;new( skip_cwd =&gt; 1 );
   my (@modules) = $inst-&gt;modules();
   my (@missing) = $inst-&gt;validate("DBI");
   my $all_files = $inst-&gt;files("DBI");
   my $files_below_usr_local = $inst-&gt;files("DBI", "all", "/usr/local");
   my $all_dirs = $inst-&gt;directories("DBI");
   my $dirs_below_usr_local = $inst-&gt;directory_tree("DBI", "prog");
   my $packlist = $inst-&gt;packlist("DBI");</code></pre><h2>DESCRIPTION</h2>
<p>ExtUtils::Installed provides a standard way to find out what core and module files have been installed. It uses the information stored in .packlist files created during installation to provide this information. In addition it provides facilities to classify the installed files and to extract directory information from the .packlist files.</p> <h2>USAGE</h2>
<p>The <b>new()</b> function searches for all the installed .packlists on the system, and stores their contents. The .packlists can be queried with the functions described below. Where it searches by default is determined by the settings found in %Config::Config, and what the value is of the PERL5LIB environment variable.</p> <h2>METHODS</h2>
<p>Unless specified otherwise all method can be called as class methods, or as object methods. If called as class methods then the &quot;default&quot; object will be used, and if necessary created using the current processes %Config and @INC. See the 'default' option to <b>new()</b> for details.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd>This takes optional named parameters. Without parameters, this searches for all the installed .packlists on the system using information from %Config::Config and the default module search paths @INC. The packlists are read using the ExtUtils::Packlist module. <p>If the named parameter &quot;skip_cwd&quot; is true, the current directory &quot;.&quot; will be stripped from @INC before searching for .packlists. This keeps ExtUtils::Installed from finding modules installed in other perls that happen to be located below the current directory.</p> <p>If the named parameter &quot;config_override&quot; is specified, it should be a reference to a hash which contains all information usually found in %Config::Config. For example, you can obtain the configuration information for a separate perl installation and pass that in.</p>  <pre>    my $yoda_cfg  = get_fake_config('yoda');
    my $yoda_inst =
               ExtUtils::Installed-&gt;new(config_override=&gt;$yoda_cfg);
    </pre> <p>Similarly, the parameter &quot;inc_override&quot; may be a reference to an array which is used in place of the default module search paths from @INC.</p>  <pre>    use Config;
    my @dirs = split(/\Q$Config{path_sep}\E/, $ENV{PERL5LIB});
    my $p5libs = ExtUtils::Installed-&gt;new(inc_override=&gt;\@dirs);
    </pre> <p><b>Note</b>: You probably do not want to use these options alone, almost always you will want to set both together.</p> <p>The parameter &quot;extra_libs&quot; can be used to specify <b>additional</b> paths to search for installed modules. For instance</p>  <pre>    my $installed =
             ExtUtils::Installed-&gt;new(extra_libs=&gt;[&quot;/my/lib/path&quot;]);
    </pre> <p>This should only be necessary if <i>/my/lib/path</i> is not in PERL5LIB.</p> <p>Finally there is the 'default', and the related 'default_get' and 'default_set' options. These options control the &quot;default&quot; object which is provided by the class interface to the methods. Setting &quot;default_get&quot; to true tells the constructor to return the default object if it is defined. Setting &quot;default_set&quot; to true tells the constructor to make the default object the constructed object. Setting the &quot;default&quot; option is like setting both to true. This is used primarily internally and probably isn't interesting to any real user.</p> </dd> 
<dt><b>modules()</b></dt> 
<dd>This returns a list of the names of all the installed modules. The perl 'core' is given the special name 'Perl'.</dd> 
<dt><b>files()</b></dt> 
<dd>This takes one mandatory parameter, the name of a module. It returns a list of all the filenames from the package. To obtain a list of core perl files, use the module name 'Perl'. Additional parameters are allowed. The first is one of the strings &quot;prog&quot;, &quot;doc&quot; or &quot;all&quot;, to select either just program files, just manual files or all files. The remaining parameters are a list of directories. The filenames returned will be restricted to those under the specified directories.</dd> 
<dt><b>directories()</b></dt> 
<dd>This takes one mandatory parameter, the name of a module. It returns a list of all the directories from the package. Additional parameters are allowed. The first is one of the strings &quot;prog&quot;, &quot;doc&quot; or &quot;all&quot;, to select either just program directories, just manual directories or all directories. The remaining parameters are a list of directories. The directories returned will be restricted to those under the specified directories. This method returns only the leaf directories that contain files from the specified module.</dd> 
<dt><b>directory_tree()</b></dt> 
<dd>This is identical in operation to <b>directories()</b>, except that it includes all the intermediate directories back up to the specified directories.</dd> 
<dt><b>validate()</b></dt> 
<dd>This takes one mandatory parameter, the name of a module. It checks that all the files listed in the modules .packlist actually exist, and returns a list of any missing files. If an optional second argument which evaluates to true is given any missing files will be removed from the .packlist</dd> 
<dt><b>packlist()</b></dt> 
<dd>This returns the ExtUtils::Packlist object for the specified module.</dd> 
<dt><b>version()</b></dt> 
<dd>This returns the version number for the specified module.</dd>
</dl> <h2>EXAMPLE</h2>
<p>See the example in ExtUtils::Packlist.</p> <h2>AUTHOR</h2>
<p>Alan Burlison &lt;Alan.Burlison@uk.sun.com&gt;</p>
