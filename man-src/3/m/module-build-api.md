---
title: "Module::Build::API(3)"
name: "module-build-api"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-api/"
description: "Module::Build::API – API Reference for Module Authors"
---

<p>Module::Build::API – API Reference for Module Authors</p> <h2>DESCRIPTION</h2>
<p>I list here some of the most important methods in &quot;Module::Build&quot;. Normally you won't need to deal with these methods unless you want to subclass &quot;Module::Build&quot;. But since one of the reasons I created this module in the first place was so that subclassing is possible (and easy), I will certainly write more docs as the interface stabilizes.</p> <h3>CONSTRUCTORS</h3>
<dl> 
<dt><b>current()</b></dt> 
<dd>[version 0.20] <p>This method returns a reasonable facsimile of the currently-executing &quot;Module::Build&quot; object representing the current build. You can use this object to query its &quot;<b>notes()</b>&quot; method, inquire about installed modules, and so on. This is a great way to share information between different parts of your build process. For instance, you can ask the user a question during &quot;perl Build.PL&quot;, then use their answer during a regression test:</p>  <pre>  # In Build.PL:
  my $color = $build-&gt;prompt(&quot;What is your favorite color?&quot;);
  $build-&gt;notes(color =&gt; $color);
  # In t/colortest.t:
  use Module::Build;
  my $build = Module::Build-&gt;current;
  my $color = $build-&gt;notes('color');
  ...
    </pre> <p>The way the current() method is currently implemented, there may be slight differences between the $build object in Build.PL and the one in &quot;t/colortest.t&quot;. It is our goal to minimize these differences in future releases of Module::Build, so please report any anomalies you find.</p> <p>One important caveat: in its current implementation, current() will <b>NOT</b> work correctly if you have changed out of the directory that &quot;Module::Build&quot; was invoked from.</p> </dd> 
<dt><b>new()</b></dt> 
<dd>[version 0.03] <p>Creates a new Module::Build object. Arguments to the <b>new()</b> method are listed below. Most arguments are optional, but you must provide either the &quot;module_name&quot; argument, or &quot;dist_name&quot; and one of &quot;dist_version&quot; or &quot;dist_version_from&quot;. In other words, you must provide enough information to determine both a distribution name and version.</p> </dd>
</dl> <dl> 
<dt>add_to_cleanup</dt> 
<dd>[version 0.19] <p>An array reference of files to be cleaned up when the &quot;clean&quot; action is performed. See also the <b>add_to_cleanup()</b> method.</p> </dd> 
<dt>allow_pureperl</dt> 
<dd>[version 0.4005] <p>A bool indicating the module is still functional without its xs parts. When an XS module is build with --pureperl_only, it will otherwise fail.</p> </dd> 
<dt>auto_configure_requires</dt> 
<dd>[version 0.34] <p>This parameter determines whether Module::Build will add itself automatically to configure_requires (and build_requires) if Module::Build is not already there. The required version will be the last 'major' release, as defined by the decimal version truncated to two decimal places (e.g. 0.34, instead of 0.3402). The default value is true.</p> </dd> 
<dt>auto_features</dt> 
<dd>[version 0.26] <p>This parameter supports the setting of features (see &quot;feature($name)&quot;) automatically based on a set of prerequisites. For instance, for a module that could optionally use either MySQL or PostgreSQL databases, you might use &quot;auto_features&quot; like this:</p>  <pre>  my $build = Module::Build-&gt;new
    (
     ...other stuff here...
     auto_features =&gt; {
       pg_support    =&gt; {
                         description =&gt; &quot;Interface with Postgres databases&quot;,
                         requires    =&gt; { 'DBD::Pg' =&gt; 23.3,
                                          'DateTime::Format::Pg' =&gt; 0 },
                        },
       mysql_support =&gt; {
                         description =&gt; &quot;Interface with MySQL databases&quot;,
                         requires    =&gt; { 'DBD::mysql' =&gt; 17.9,
                                          'DateTime::Format::MySQL' =&gt; 0 },
                        },
     }
    );
    </pre> <p>For each feature named, the required prerequisites will be checked, and if there are no failures, the feature will be enabled (set to 1). Otherwise the failures will be displayed to the user and the feature will be disabled (set to 0).</p> <p>See the documentation for &quot;requires&quot; for the details of how requirements can be specified.</p> </dd> 
<dt>autosplit</dt> 
<dd>[version 0.04] <p>An optional &quot;autosplit&quot; argument specifies a file which should be run through the <b>AutoSplit::autosplit()</b> function. If multiple files should be split, the argument may be given as an array of the files to split.</p> <p>In general I don't consider autosplitting a great idea, because it's not always clear that autosplitting achieves its intended performance benefits. It may even harm performance in environments like mod_perl, where as much as possible of a module's code should be loaded during startup.</p> </dd> 
<dt>build_class</dt> 
<dd>[version 0.28] <p>The Module::Build class or subclass to use in the build script. Defaults to &quot;Module::Build&quot; or the class name passed to or created by a call to &quot;<b>subclass()</b>&quot;. This property is useful if you're writing a custom Module::Build subclass and have a bootstrapping problem--that is, your subclass requires modules that may not be installed when &quot;perl Build.PL&quot; is executed, but you've listed in &quot;build_requires&quot; so that they should be available when &quot;./Build&quot; is executed.</p> </dd> 
<dt>build_requires</dt> 
<dd>[version 0.07] <p>Modules listed in this section are necessary to build and install the given module, but are not necessary for regular usage of it. This is actually an important distinction - it allows for tighter control over the body of installed modules, and facilitates correct dependency checking on binary/packaged distributions of the module.</p> <p>See the documentation for &quot;PREREQUISITES&quot; in Module::Build::Authoring for the details of how requirements can be specified.</p> </dd> 
<dt>configure_requires</dt> 
<dd>[version 0.30] <p>Modules listed in this section must be installed <i>before</i> configuring this distribution (i.e. before running the <i>Build.PL</i> script). This might be a specific minimum version of &quot;Module::Build&quot; or any other module the <i>Build.PL</i> needs in order to do its stuff. Clients like &quot;CPAN.pm&quot; or &quot;CPANPLUS&quot; will be expected to pick &quot;configure_requires&quot; out of the <i>META.yml</i> file and install these items before running the &quot;Build.PL&quot;.</p> <p>Module::Build may automatically add itself to configure_requires. See &quot;auto_configure_requires&quot; for details.</p> <p>See the documentation for &quot;PREREQUISITES&quot; in Module::Build::Authoring for the details of how requirements can be specified.</p> </dd> 
<dt>test_requires</dt> 
<dd>[version 0.4004] <p>Modules listed in this section must be installed before testing the distribution.</p> <p>See the documentation for &quot;PREREQUISITES&quot; in Module::Build::Authoring for the details of how requirements can be specified.</p> </dd> 
<dt>create_packlist</dt> 
<dd>[version 0.28] <p>If true, this parameter tells Module::Build to create a <i>.packlist</i> file during the &quot;install&quot; action, just like &quot;ExtUtils::MakeMaker&quot; does. The file is created in a subdirectory of the &quot;arch&quot; installation location. It is used by some other tools (CPAN, CPANPLUS, etc.) for determining what files are part of an install.</p> <p>The default value is true. This parameter was introduced in Module::Build version 0.2609; previously no packlists were ever created by Module::Build.</p> </dd> 
<dt>c_source</dt> 
<dd>[version 0.04] <p>An optional &quot;c_source&quot; argument specifies a directory or a reference to array of directories which contain C source files that the rest of the build may depend on. Any &quot;.c&quot; files in the directory will be compiled to object files. The directory will be added to the search path during the compilation and linking phases of any C or XS files.</p> <p>[version 0.3604]</p> <p>A list of directories can be supplied using an anonymous array reference of strings.</p> </dd> 
<dt>conflicts</dt> 
<dd>[version 0.07] <p>Modules listed in this section conflict in some serious way with the given module. &quot;Module::Build&quot; (or some higher-level tool) will refuse to install the given module if the given module/version is also installed.</p> <p>See the documentation for &quot;PREREQUISITES&quot; in Module::Build::Authoring for the details of how requirements can be specified.</p> </dd> 
<dt>create_license</dt> 
<dd>[version 0.31] <p>This parameter tells Module::Build to automatically create a <i>LICENSE</i> file at the top level of your distribution, containing the full text of the author's chosen license. This requires &quot;Software::License&quot; on the author's machine, and further requires that the &quot;license&quot; parameter specifies a license that it knows about.</p> </dd> 
<dt>create_makefile_pl</dt> 
<dd>[version 0.19] <p>This parameter lets you use &quot;Module::Build::Compat&quot; during the &quot;distdir&quot; (or &quot;dist&quot;) action to automatically create a Makefile.PL for compatibility with &quot;ExtUtils::MakeMaker&quot;. The parameter's value should be one of the styles named in the Module::Build::Compat documentation.</p> <p>Use of this parameter is discouraged.</p> </dd> 
<dt>create_readme</dt> 
<dd>[version 0.22] <p>This parameter tells Module::Build to automatically create a <i>README</i> file at the top level of your distribution. Currently it will simply use &quot;Pod::Text&quot; (or &quot;Pod::Readme&quot; if it's installed) on the file indicated by &quot;dist_version_from&quot; and put the result in the <i>README</i> file. This is by no means the only recommended style for writing a <i>README</i>, but it seems to be one common one used on the CPAN.</p> <p>If you generate a <i>README</i> in this way, it's probably a good idea to create a separate <i>INSTALL</i> file if that information isn't in the generated <i>README</i>.</p> </dd> 
<dt>dist_abstract</dt> 
<dd>[version 0.20] <p>This should be a short description of the distribution. This is used when generating metadata for <i>META.yml</i> and PPD files. If it is not given then &quot;Module::Build&quot; looks in the POD of the module from which it gets the distribution's version. If it finds a POD section marked &quot;=head1 NAME&quot;, then it looks for the first line matching &quot;\s+-\s+(.+)&quot;, and uses the captured text as the abstract.</p> </dd> 
<dt>dist_author</dt> 
<dd>[version 0.20] <p>This should be something like &quot;John Doe &lt;jdoe@example.com&gt;&quot;, or if there are multiple authors, an anonymous array of strings may be specified. This is used when generating metadata for <i>META.yml</i> and PPD files. If this is not specified, then &quot;Module::Build&quot; looks at the module from which it gets the distribution's version. If it finds a POD section marked &quot;=head1 AUTHOR&quot;, then it uses the contents of this section.</p> </dd> 
<dt>dist_name</dt> 
<dd>[version 0.11] <p>Specifies the name for this distribution. Most authors won't need to set this directly, they can use &quot;module_name&quot; to set &quot;dist_name&quot; to a reasonable default. However, some agglomerative distributions like &quot;libwww-perl&quot; or &quot;bioperl&quot; have names that don't correspond directly to a module name, so &quot;dist_name&quot; can be set independently.</p> </dd> 
<dt>dist_suffix</dt> 
<dd>[version 0.37] <p>Specifies an optional suffix to include after the version number in the distribution directory (and tarball) name. The only suffix currently recognized by PAUSE is 'TRIAL', which indicates that the distribution should not be indexed. For example:</p>  <pre>  Foo-Bar-1.23-TRIAL.tar.gz
    </pre> <p>This will automatically do the &quot;right thing&quot; depending on &quot;dist_version&quot; and &quot;release_status&quot;. When &quot;dist_version&quot; does not have an underscore and &quot;release_status&quot; is not 'stable', then &quot;dist_suffix&quot; will default to 'TRIAL'. Otherwise it will default to the empty string, disabling the suffix.</p> <p>In general, authors should only set this if they <b>must</b> override the default behavior for some particular purpose.</p> </dd> 
<dt>dist_version</dt> 
<dd>[version 0.11] <p>Specifies a version number for the distribution. See &quot;module_name&quot; or &quot;dist_version_from&quot; for ways to have this set automatically from a $VERSION variable in a module. One way or another, a version number needs to be set.</p> </dd> 
<dt>dist_version_from</dt> 
<dd>[version 0.11] <p>Specifies a file to look for the distribution version in. Most authors won't need to set this directly, they can use &quot;module_name&quot; to set it to a reasonable default.</p> <p>The version is extracted from the specified file according to the same rules as ExtUtils::MakeMaker and &quot;CPAN.pm&quot;. It involves finding the first line that matches the regular expression</p>  <pre>   /([\$*])(([\w\:\']*)\bVERSION)\b.*\=/
    </pre> <p><b>eval()</b>-ing that line, then checking the value of the $VERSION variable. Quite ugly, really, but all the modules on CPAN depend on this process, so there's no real opportunity to change to something better.</p> <p>If the target file of &quot;dist_version_from&quot; contains more than one package declaration, the version returned will be the one matching the configured &quot;module_name&quot;.</p> </dd> 
<dt>dynamic_config</dt> 
<dd>[version 0.07] <p>A boolean flag indicating whether the <i>Build.PL</i> file must be executed to determine prerequisites, or whether they can be determined solely from consulting its metadata file. The main reason to set this to a true value is that your module adds or removes prerequisites dynamically in <i>Build.PL</i>. If the flag is omitted, it will be treated as 1 (true), because this is a safer way to behave.</p> <p>Currently &quot;Module::Build&quot; doesn't actually do anything with this flag - it's up to higher-level tools like &quot;CPAN.pm&quot; to do something useful with it. It can also be very helpful for static analysis. See &quot;dynamic_config&quot; in CPAN::Meta::Spec for details on the metadata field.</p> </dd> 
<dt>extra_compiler_flags</dt> 
 
<dt>extra_linker_flags</dt> 
<dd>[version 0.19] <p>These parameters can contain array references (or strings, in which case they will be split into arrays) to pass through to the compiler and linker phases when compiling/linking C code. For example, to tell the compiler that your code is C++, you might do:</p>  <pre>  my $build = Module::Build-&gt;new
    (
     module_name          =&gt; 'Foo::Bar',
     extra_compiler_flags =&gt; ['-x', 'c++'],
    );
    </pre> <p>To link your XS code against glib you might write something like:</p>  <pre>  my $build = Module::Build-&gt;new
    (
     module_name          =&gt; 'Foo::Bar',
     dynamic_config       =&gt; 1,
     extra_compiler_flags =&gt; scalar `glib-config --cflags`,
     extra_linker_flags   =&gt; scalar `glib-config --libs`,
    );
    </pre> </dd> 
<dt>extra_manify_args</dt> 
<dd>[version 0.4006] <p>Any extra arguments to pass to &quot;Pod::Man-&gt;new()&quot; when building man pages. One common choice might be &quot;utf8 =&gt; 1&quot; to get Unicode support.</p> </dd> 
<dt>get_options</dt> 
<dd>[version 0.26] <p>You can pass arbitrary command line options to <i>Build.PL</i> or <i>Build</i>, and they will be stored in the Module::Build object and can be accessed via the &quot;<b>args()</b>&quot; method. However, sometimes you want more flexibility out of your argument processing than this allows. In such cases, use the &quot;get_options&quot; parameter to pass in a hash reference of argument specifications, and the list of arguments to <i>Build.PL</i> or <i>Build</i> will be processed according to those specifications before they're passed on to &quot;Module::Build&quot;'s own argument processing.</p> <p>The supported option specification hash keys are:</p> </dd>
</dl> <dl> 
<dt>type</dt> 
<dd>The type of option. The types are those supported by Getopt::Long; consult its documentation for a complete list. Typical types are &quot;=s&quot; for strings, &quot;+&quot; for additive options, and &quot;!&quot; for negatable options. If the type is not specified, it will be considered a boolean, i.e. no argument is taken and a value of 1 will be assigned when the option is encountered.</dd> 
<dt>store</dt> 
<dd>A reference to a scalar in which to store the value passed to the option. If not specified, the value will be stored under the option name in the hash returned by the args() method.</dd> 
<dt>default</dt> 
<dd>A default value for the option. If no default value is specified and no option is passed, then the option key will not exist in the hash returned by args().</dd>
</dl> <p>You can combine references to your own variables or subroutines with unreferenced specifications, for which the result will also be stored in the hash returned by args(). For example:</p>

<pre>  my $loud = 0;
  my $build = Module::Build-&gt;new
    (
     module_name =&gt; 'Foo::Bar',
     get_options =&gt; {
                     Loud =&gt;     { store =&gt; \$loud },
                     Dbd  =&gt;     { type  =&gt; '=s'   },
                     Quantity =&gt; { type  =&gt; '+'    },
                    }
    );
  print STDERR &quot;HEY, ARE YOU LISTENING??\n&quot; if $loud;
  print &quot;We'll use the &quot;, $build-&gt;args('Dbd'), &quot; DBI driver\n&quot;;
  print &quot;Are you sure you want that many?\n&quot;
    if $build-&gt;args('Quantity') &gt; 2;
</pre>
<p>The arguments for such a specification can be called like so:</p>

<pre>  perl Build.PL --Loud --Dbd=DBD::pg --Quantity --Quantity --Quantity
</pre>
<p><b>WARNING:</b> Any option specifications that conflict with Module::Build's own options (defined by its properties) will throw an exception. Use capitalized option names to avoid unintended conflicts with future Module::Build options.</p>
<p>Consult the Getopt::Long documentation for details on its usage.</p> <dl> 
<dt>include_dirs</dt> 
<dd>[version 0.24] <p>Specifies any additional directories in which to search for C header files. May be given as a string indicating a single directory, or as a list reference indicating multiple directories.</p> </dd> 
<dt>install_path</dt> 
<dd>[version 0.19] <p>You can set paths for individual installable elements by using the &quot;install_path&quot; parameter:</p>  <pre>  my $build = Module::Build-&gt;new
    (
     ...other stuff here...
     install_path =&gt; {
                      lib  =&gt; '/foo/lib',
                      arch =&gt; '/foo/lib/arch',
                     }
    );
    </pre> </dd> 
<dt>installdirs</dt> 
<dd>[version 0.19] <p>Determines where files are installed within the normal perl hierarchy as determined by <i>Config.pm</i>. Valid values are: &quot;core&quot;, &quot;site&quot;, &quot;vendor&quot;. The default is &quot;site&quot;. See &quot;INSTALL PATHS&quot; in Module::Build</p> </dd> 
<dt>license</dt> 
<dd>[version 0.07] <p>Specifies the licensing terms of your distribution.</p> <p>As of Module::Build version 0.36_14, you may use a Software::License subclass name (e.g. 'Apache_2_0') instead of one of the keys below.</p> <p>The legacy list of valid license values include:</p> </dd>
</dl> <dl> 
<dt>apache</dt> 
<dd>The distribution is licensed under the Apache License, Version 2.0 (&lt;http://apache.org/licenses/LICENSE-2.0&gt;).</dd> 
<dt>apache_1_1</dt> 
<dd>The distribution is licensed under the Apache Software License, Version 1.1 (&lt;http://apache.org/licenses/LICENSE-1.1&gt;).</dd> 
<dt>artistic</dt> 
<dd>The distribution is licensed under the Artistic License, as specified by the <i>Artistic</i> file in the standard Perl distribution.</dd> 
<dt>artistic_2</dt> 
<dd>The distribution is licensed under the Artistic 2.0 License (&lt;http://opensource.org/licenses/artistic-license-2.0.php&gt;.)</dd> 
<dt>bsd</dt> 
<dd>The distribution is licensed under the BSD License (&lt;http://www.opensource.org/licenses/bsd-license.php&gt;).</dd> 
<dt>gpl</dt> 
<dd>The distribution is licensed under the terms of the GNU General Public License (&lt;http://www.opensource.org/licenses/gpl-license.php&gt;).</dd> 
<dt>lgpl</dt> 
<dd>The distribution is licensed under the terms of the GNU Lesser General Public License (&lt;http://www.opensource.org/licenses/lgpl-license.php&gt;).</dd> 
<dt>mit</dt> 
<dd>The distribution is licensed under the MIT License (&lt;http://opensource.org/licenses/mit-license.php&gt;).</dd> 
<dt>mozilla</dt> 
<dd>The distribution is licensed under the Mozilla Public License. (&lt;http://opensource.org/licenses/mozilla1.0.php&gt; or &lt;http://opensource.org/licenses/mozilla1.1.php&gt;)</dd> 
<dt>open_source</dt> 
<dd>The distribution is licensed under some other Open Source Initiative-approved license listed at &lt;http://www.opensource.org/licenses/&gt;.</dd> 
<dt>perl</dt> 
<dd>The distribution may be copied and redistributed under the same terms as Perl itself (this is by far the most common licensing option for modules on CPAN). This is a dual license, in which the user may choose between either the GPL or the Artistic license.</dd> 
<dt>restrictive</dt> 
<dd>The distribution may not be redistributed without special permission from the author and/or copyright holder.</dd> 
<dt>unrestricted</dt> 
<dd>The distribution is licensed under a license that is <b>not</b> approved by www.opensource.org but that allows distribution without restrictions.</dd>
</dl> <p>Note that you must still include the terms of your license in your code and documentation - this field only sets the information that is included in distribution metadata to let automated tools figure out your licensing restrictions. Humans still need something to read. If you choose to provide this field, you should make sure that you keep it in sync with your written documentation if you ever change your licensing terms.</p>
<p>You may also use a license type of &quot;unknown&quot; if you don't wish to specify your terms in the metadata.</p>
<p>Also see the &quot;create_license&quot; parameter.</p> <dl> 
<dt>meta_add</dt> 
<dd>[version 0.28] <p>A hash of key/value pairs that should be added to the <i>META.yml</i> file during the &quot;distmeta&quot; action. Any existing entries with the same names will be overridden.</p> <p>See the &quot;MODULE METADATA&quot; section for details.</p> </dd> 
<dt>meta_merge</dt> 
<dd>[version 0.28] <p>A hash of key/value pairs that should be merged into the <i>META.yml</i> file during the &quot;distmeta&quot; action. Any existing entries with the same names will be overridden.</p> <p>The only difference between &quot;meta_add&quot; and &quot;meta_merge&quot; is their behavior on hash-valued and array-valued entries: &quot;meta_add&quot; will completely blow away the existing hash or array value, but &quot;meta_merge&quot; will merge the supplied data into the existing hash or array value.</p> <p>See the &quot;MODULE METADATA&quot; section for details.</p> </dd> 
<dt>module_name</dt> 
<dd>[version 0.03] <p>The &quot;module_name&quot; is a shortcut for setting default values of &quot;dist_name&quot; and &quot;dist_version_from&quot;, reflecting the fact that the majority of CPAN distributions are centered around one &quot;main&quot; module. For instance, if you set &quot;module_name&quot; to &quot;Foo::Bar&quot;, then &quot;dist_name&quot; will default to &quot;Foo-Bar&quot; and &quot;dist_version_from&quot; will default to &quot;lib/Foo/Bar.pm&quot;. &quot;dist_version_from&quot; will in turn be used to set &quot;dist_version&quot;.</p> <p>Setting &quot;module_name&quot; won't override a &quot;dist_*&quot; parameter you specify explicitly.</p> </dd> 
<dt>needs_compiler</dt> 
<dd>[version 0.36] <p>The &quot;needs_compiler&quot; parameter indicates whether a compiler is required to build the distribution. The default is false, unless XS files are found or the &quot;c_source&quot; parameter is set, in which case it is true. If true, ExtUtils::CBuilder is automatically added to &quot;build_requires&quot; if needed.</p> <p>For a distribution where a compiler is <i>optional</i>, e.g. a dual XS/pure-Perl distribution, &quot;needs_compiler&quot; should explicitly be set to a false value.</p> </dd> 
<dt>PL_files</dt> 
<dd>[version 0.06] <p>An optional parameter specifying a set of &quot;.PL&quot; files in your distribution. These will be run as Perl scripts prior to processing the rest of the files in your distribution with the name of the file they're generating as an argument. They are usually used as templates for creating other files dynamically, so that a file like &quot;lib/Foo/Bar.pm.PL&quot; might create the file &quot;lib/Foo/Bar.pm&quot;.</p> <p>The files are specified with the &quot;.PL&quot; files as hash keys, and the file(s) they generate as hash values, like so:</p>  <pre>  my $build = Module::Build-&gt;new
    (
     module_name =&gt; 'Foo::Bar',
     ...
     PL_files =&gt; { 'lib/Foo/Bar.pm.PL' =&gt; 'lib/Foo/Bar.pm' },
    );
    </pre> <p>Note that the path specifications are <i>always</i> given in Unix-like format, not in the style of the local system.</p> <p>If your &quot;.PL&quot; scripts don't create any files, or if they create files with unexpected names, or even if they create multiple files, you can indicate that so that Module::Build can properly handle these created files:</p>  <pre>  PL_files =&gt; {
               'lib/Foo/Bar.pm.PL' =&gt; 'lib/Foo/Bar.pm',
               'lib/something.PL'  =&gt; ['/lib/something', '/lib/else'],
               'lib/funny.PL'      =&gt; [],
              }
    </pre> <p>Here's an example of a simple PL file.</p>  <pre>    my $output_file = shift;
    open my $fh, &quot;&gt;&quot;, $output_file or die &quot;Can't open $output_file: $!&quot;;
    print $fh &lt;&lt;'END';
    #!/usr/bin/perl
    print &quot;Hello, world!\n&quot;;
    END
    </pre> <p>PL files are not installed by default, so its safe to put them in <i>lib/</i> and <i>bin/</i>.</p> </dd> 
<dt>pm_files</dt> 
<dd>[version 0.19] <p>An optional parameter specifying the set of &quot;.pm&quot; files in this distribution, specified as a hash reference whose keys are the files' locations in the distributions, and whose values are their logical locations based on their package name, i.e. where they would be found in a &quot;normal&quot; Module::Build-style distribution. This parameter is mainly intended to support alternative layouts of files.</p> <p>For instance, if you have an old-style &quot;MakeMaker&quot; distribution for a module called &quot;Foo::Bar&quot; and a <i>Bar.pm</i> file at the top level of the distribution, you could specify your layout in your &quot;Build.PL&quot; like this:</p>  <pre>  my $build = Module::Build-&gt;new
    (
     module_name =&gt; 'Foo::Bar',
     ...
     pm_files =&gt; { 'Bar.pm' =&gt; 'lib/Foo/Bar.pm' },
    );
    </pre> <p>Note that the values should include &quot;lib/&quot;, because this is where they would be found in a &quot;normal&quot; Module::Build-style distribution.</p> <p>Note also that the path specifications are <i>always</i> given in Unix-like format, not in the style of the local system.</p> </dd> 
<dt>pod_files</dt> 
<dd>[version 0.19] <p>Just like &quot;pm_files&quot;, but used for specifying the set of &quot;.pod&quot; files in your distribution.</p> </dd> 
<dt>recommends</dt> 
<dd>[version 0.08] <p>This is just like the &quot;requires&quot; argument, except that modules listed in this section aren't essential, just a good idea. We'll just print a friendly warning if one of these modules aren't found, but we'll continue running.</p> <p>If a module is recommended but not required, all tests should still pass if the module isn't installed. This may mean that some tests may be skipped if recommended dependencies aren't present.</p> <p>Automated tools like CPAN.pm should inform the user when recommended modules aren't installed, and it should offer to install them if it wants to be helpful.</p> <p>See the documentation for &quot;PREREQUISITES&quot; in Module::Build::Authoring for the details of how requirements can be specified.</p> </dd> 
<dt>recursive_test_files</dt> 
<dd>[version 0.28] <p>Normally, &quot;Module::Build&quot; does not search subdirectories when looking for tests to run. When this options is set it will search recursively in all subdirectories of the standard 't' test directory.</p> </dd> 
<dt>release_status</dt> 
<dd>[version 0.37] <p>The CPAN Meta Spec version 2 adds &quot;release_status&quot; to allow authors to specify how a distribution should be indexed. Consistent with the spec, this parameter can only have one three values: 'stable', 'testing' or 'unstable'.</p> <p>Unless explicitly set by the author, &quot;release_status&quot; will default to 'stable' unless &quot;dist_version&quot; contains an underscore, in which case it will default to 'testing'.</p> <p>It is an error to specify a &quot;release_status&quot; of 'stable' when &quot;dist_version&quot; contains an underscore character.</p> </dd> 
<dt>requires</dt> 
<dd>[version 0.07] <p>An optional &quot;requires&quot; argument specifies any module prerequisites that the current module depends on.</p> <p>One note: currently &quot;Module::Build&quot; doesn't actually <i>require</i> the user to have dependencies installed, it just strongly urges. In the future we may require it. There's also a &quot;recommends&quot; section for things that aren't absolutely required.</p> <p>Automated tools like CPAN.pm should refuse to install a module if one of its dependencies isn't satisfied, unless a &quot;force&quot; command is given by the user. If the tools are helpful, they should also offer to install the dependencies.</p> <p>A synonym for &quot;requires&quot; is &quot;prereq&quot;, to help succour people transitioning from &quot;ExtUtils::MakeMaker&quot;. The &quot;requires&quot; term is preferred, but the &quot;prereq&quot; term will remain valid in future distributions.</p> <p>See the documentation for &quot;PREREQUISITES&quot; in Module::Build::Authoring for the details of how requirements can be specified.</p> </dd> 
<dt>script_files</dt> 
<dd>[version 0.18] <p>An optional parameter specifying a set of files that should be installed as executable Perl scripts when the module is installed. May be given as an array reference of the files, as a hash reference whose keys are the files (and whose values will currently be ignored), as a string giving the name of a directory in which to find scripts, or as a string giving the name of a single script file.</p> <p>The default is to install any scripts found in a <i>bin</i> directory at the top level of the distribution, minus any keys of PL_files.</p> <p>For backward compatibility, you may use the parameter &quot;scripts&quot; instead of &quot;script_files&quot;. Please consider this usage deprecated, though it will continue to exist for several version releases.</p> </dd> 
<dt>share_dir</dt> 
<dd>[version 0.36] <p>An optional parameter specifying directories of static data files to be installed as read-only files for use with File::ShareDir. The &quot;share_dir&quot; property supports both distribution-level and module-level share files.</p> <p>The simplest use of &quot;share_dir&quot; is to set it to a directory name or an arrayref of directory names containing files to be installed in the distribution-level share directory.</p>  <pre>  share_dir =&gt; 'share'
    </pre> <p>Alternatively, if &quot;share_dir&quot; is a hashref, it may have &quot;dist&quot; or &quot;module&quot; keys providing full flexibility in defining how share directories should be installed.</p>  <pre>  share_dir =&gt; {
    dist =&gt; [ 'examples', 'more_examples' ],
    module =&gt; {
      Foo::Templates =&gt; ['share/html', 'share/text'],
      Foo::Config    =&gt; 'share/config',
    }
  }
    </pre> <p>If &quot;share_dir&quot; is set, then File::ShareDir will automatically be added to the &quot;requires&quot; hash.</p> </dd> 
<dt>sign</dt> 
<dd>[version 0.16] <p>If a true value is specified for this parameter, Module::Signature will be used (via the 'distsign' action) to create a SIGNATURE file for your distribution during the 'distdir' action, and to add the SIGNATURE file to the MANIFEST (therefore, don't add it yourself).</p> <p>The default value is false. In the future, the default may change to true if you have &quot;Module::Signature&quot; installed on your system.</p> </dd> 
<dt>tap_harness_args</dt> 
<dd>[version 0.2808_03] <p>An optional parameter specifying parameters to be passed to TAP::Harness when running tests. Must be given as a hash reference of parameters; see the TAP::Harness documentation for details. Note that specifying this parameter will implicitly set &quot;use_tap_harness&quot; to a true value. You must therefore be sure to add TAP::Harness as a requirement for your module in &quot;build_requires&quot;.</p> </dd> 
<dt>test_files</dt> 
<dd>[version 0.23] <p>An optional parameter specifying a set of files that should be used as &quot;Test::Harness&quot;-style regression tests to be run during the &quot;test&quot; action. May be given as an array reference of the files, or as a hash reference whose keys are the files (and whose values will currently be ignored). If the argument is given as a single string (not in an array reference), that string will be treated as a glob() pattern specifying the files to use.</p> <p>The default is to look for a <i>test.pl</i> script in the top-level directory of the distribution, and any files matching the glob pattern &quot;*.t&quot; in the <i>t/</i> subdirectory. If the &quot;recursive_test_files&quot; property is true, then the &quot;t/&quot; directory will be scanned recursively for &quot;*.t&quot; files.</p> </dd> 
<dt>use_tap_harness</dt> 
<dd>[version 0.2808_03] <p>An optional parameter indicating whether or not to use TAP::Harness for testing rather than Test::Harness. Defaults to false. If set to true, you must therefore be sure to add TAP::Harness as a requirement for your module in &quot;build_requires&quot;. Implicitly set to a true value if &quot;tap_harness_args&quot; is specified.</p> </dd> 
<dt>xs_files</dt> 
<dd>[version 0.19] <p>Just like &quot;pm_files&quot;, but used for specifying the set of &quot;.xs&quot; files in your distribution.</p> </dd>
</dl> 
<dl> 
<dt>new_from_context(%args)</dt> 
<dd>[version 0.28] <p>When called from a directory containing a <i>Build.PL</i> script (in other words, the base directory of a distribution), this method will run the <i>Build.PL</i> and call resume() to return the resulting &quot;Module::Build&quot; object to the caller. Any key-value arguments given to new_from_context() are essentially like command line arguments given to the <i>Build.PL</i> script, so for example you could pass &quot;verbose =&gt; 1&quot; to this method to turn on verbosity.</p> </dd> 
<dt><b>resume()</b></dt> 
<dd>[version 0.03] <p>You'll probably never call this method directly, it's only called from the auto-generated &quot;Build&quot; script (and the &quot;new_from_context&quot; method). The new() method is only called once, when the user runs &quot;perl Build.PL&quot;. Thereafter, when the user runs &quot;Build test&quot; or another action, the &quot;Module::Build&quot; object is created using the resume() method to re-instantiate with the settings given earlier to new().</p> </dd> 
<dt><b>subclass()</b></dt> 
<dd>[version 0.06] <p>This creates a new &quot;Module::Build&quot; subclass on the fly, as described in the &quot;SUBCLASSING&quot; in Module::Build::Authoring section. The caller must provide either a &quot;class&quot; or &quot;code&quot; parameter, or both. The &quot;class&quot; parameter indicates the name to use for the new subclass, and defaults to &quot;MyModuleBuilder&quot;. The &quot;code&quot; parameter specifies Perl code to use as the body of the subclass.</p> </dd> 
<dt>add_property</dt> 
<dd>[version 0.31]  <pre>  package 'My::Build';
  use base 'Module::Build';
  __PACKAGE__-&gt;add_property( 'pedantic' );
  __PACKAGE__-&gt;add_property( answer =&gt; 42 );
  __PACKAGE__-&gt;add_property(
     'epoch',
      default =&gt; sub { time },
      check   =&gt; sub {
          return 1 if /^\d+$/;
          shift-&gt;property_error( &quot;'$_' is not an epoch time&quot; );
          return 0;
      },
  );
    </pre> <p>Adds a property to a Module::Build class. Properties are those attributes of a Module::Build object which can be passed to the constructor and which have accessors to get and set them. All of the core properties, such as &quot;module_name&quot; and &quot;license&quot;, are defined using this class method.</p> <p>The first argument to add_property() is always the name of the property. The second argument can be either a default value for the property, or a list of key/value pairs. The supported keys are:</p> </dd>
</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>The default value. May optionally be specified as a code reference, in which case the return value from the execution of the code reference will be used. If you need the default to be a code reference, just use a code reference to return it, e.g.:  <pre>      default =&gt; sub { sub { ... } },
    </pre> </dd> 
<dt>&quot;check&quot;</dt> 
<dd>A code reference that checks that a value specified for the property is valid. During the execution of the code reference, the new value will be included in the $_ variable. If the value is correct, the &quot;check&quot; code reference should return true. If the value is not correct, it sends an error message to property_error() and returns false.</dd>
</dl> <p>When this method is called, a new property will be installed in the Module::Build class, and an accessor will be built to allow the property to be get or set on the build object.</p>

<pre>  print $build-&gt;pedantic, $/;
  $build-&gt;pedantic(0);
</pre>
<p>If the default value is a hash reference, this generates a special-case accessor method, wherein individual key/value pairs may be set or fetched:</p>

<pre>  print &quot;stuff{foo} is: &quot;, $build-&gt;stuff( 'foo' ), $/;
  $build-&gt;stuff( foo =&gt; 'bar' );
  print $build-&gt;stuff( 'foo' ), $/; # Outputs &quot;bar&quot;
</pre>
<p>Of course, you can still set the entire hash reference at once, as well:</p>

<pre>  $build-&gt;stuff( { foo =&gt; 'bar', baz =&gt; 'yo' } );
</pre>
<p>In either case, if a &quot;check&quot; has been specified for the property, it will be applied to the entire hash. So the check code reference should look something like:</p>

<pre>      check =&gt; sub {
            return 1 if defined $_ &amp;&amp; exists $_-&gt;{foo};
            shift-&gt;property_error(qq{Property &quot;stuff&quot; needs &quot;foo&quot;});
            return 0;
      },
</pre> <dl> 
<dt>property_error</dt> 
<dd>[version 0.31]</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>add_build_element($type)</dt> 
<dd>[version 0.26] <p>Adds a new type of entry to the build process. Accepts a single string specifying its type-name. There must also be a method defined to process things of that type, e.g. if you add a build element called 'foo', then you must also define a method called process_foo_files().</p> <p>See also &quot;Adding new file types to the build process&quot; in Module::Build::Cookbook.</p> </dd> 
<dt>add_to_cleanup(@files)</dt> 
<dd>[version 0.03] <p>You may call &quot;$self-&gt;add_to_cleanup(@patterns)&quot; to tell &quot;Module::Build&quot; that certain files should be removed when the user performs the &quot;Build clean&quot; action. The arguments to the method are patterns suitable for passing to Perl's glob() function, specified in either Unix format or the current machine's native format. It's usually convenient to use Unix format when you hard-code the filenames (e.g. in <i>Build.PL</i>) and the native format when the names are programmatically generated (e.g. in a testing script).</p> <p>I decided to provide a dynamic method of the $build object, rather than just use a static list of files named in the <i>Build.PL</i>, because these static lists can get difficult to manage. I usually prefer to keep the responsibility for registering temporary files close to the code that creates them.</p> </dd> 
<dt><b>args()</b></dt> 
<dd>[version 0.26]  <pre>  my $args_href = $build-&gt;args;
  my %args = $build-&gt;args;
  my $arg_value = $build-&gt;args($key);
  $build-&gt;args($key, $value);
    </pre> <p>This method is the preferred interface for retrieving the arguments passed via command line options to <i>Build.PL</i> or <i>Build</i>, minus the Module-Build specific options.</p> <p>When called in a scalar context with no arguments, this method returns a reference to the hash storing all of the arguments; in an array context, it returns the hash itself. When passed a single argument, it returns the value stored in the args hash for that option key. When called with two arguments, the second argument is assigned to the args hash under the key passed as the first argument.</p> </dd> 
<dt>autosplit_file($from, $to)</dt> 
<dd>[version 0.28] <p>Invokes the AutoSplit module on the $from file, sending the output to the &quot;lib/auto&quot; directory inside $to. $to is typically the &quot;blib/&quot; directory.</p> </dd> 
<dt><b>base_dir()</b></dt> 
<dd>[version 0.14] <p>Returns a string containing the root-level directory of this build, i.e. where the &quot;Build.PL&quot; script and the &quot;lib&quot; directory can be found. This is usually the same as the current working directory, because the &quot;Build&quot; script will chdir() into this directory as soon as it begins execution.</p> </dd> 
<dt><b>build_requires()</b></dt> 
<dd>[version 0.21] <p>Returns a hash reference indicating the &quot;build_requires&quot; prerequisites that were passed to the new() method.</p> </dd> 
<dt>can_action( $action )</dt> 
<dd>Returns a reference to the method that defines $action, or false otherwise. This is handy for actions defined (or maybe not!) in subclasses. <p>[version 0.32_xx]</p> </dd> 
<dt><b>cbuilder()</b></dt> 
<dd>[version 0.2809] <p>Returns the internal ExtUtils::CBuilder object that can be used for compiling &amp; linking C code. If no such object is available (e.g. if the system has no compiler installed) an exception will be thrown.</p> </dd> 
<dt>check_installed_status($module, $version)</dt> 
<dd>[version 0.11] <p>This method returns a hash reference indicating whether a version dependency on a certain module is satisfied. The $module argument is given as a string like &quot;Data::Dumper&quot; or &quot;perl&quot;, and the $version argument can take any of the forms described in &quot;requires&quot; above. This allows very fine-grained version checking.</p> <p>The returned hash reference has the following structure:</p>  <pre>  {
   ok =&gt; $whether_the_dependency_is_satisfied,
   have =&gt; $version_already_installed,
   need =&gt; $version_requested, # Same as incoming $version argument
   message =&gt; $informative_error_message,
  }
    </pre> <p>If no version of $module is currently installed, the &quot;have&quot; value will be the string &quot;&lt;none&gt;&quot;. Otherwise the &quot;have&quot; value will simply be the version of the installed module. Note that this means that if $module is installed but doesn't define a version number, the &quot;have&quot; value will be &quot;undef&quot; - this is why we don't use &quot;undef&quot; for the case when $module isn't installed at all.</p> <p>This method may be called either as an object method (&quot;$build-&gt;check_installed_status($module, $version)&quot;) or as a class method (&quot;Module::Build-&gt;check_installed_status($module, $version)&quot;).</p> </dd> 
<dt>check_installed_version($module, $version)</dt> 
<dd>[version 0.05] <p>Like <b>check_installed_status()</b>, but simply returns true or false depending on whether module $module satisfies the dependency $version.</p> <p>If the check succeeds, the return value is the actual version of $module installed on the system. This allows you to do the following:</p>  <pre>  my $installed = $build-&gt;check_installed_version('DBI', '1.15');
  if ($installed) {
    print &quot;Congratulations, version $installed of DBI is installed.\n&quot;;
  } else {
    die &quot;Sorry, you must install DBI.\n&quot;;
  }
    </pre> <p>If the check fails, we return false and set $@ to an informative error message.</p> <p>If $version is any non-true value (notably zero) and any version of $module is installed, we return true. In this case, if $module doesn't define a version, or if its version is zero, we return the special value &quot;0 but true&quot;, which is numerically zero, but logically true.</p> <p>In general you might prefer to use &quot;check_installed_status&quot; if you need detailed information, or this method if you just need a yes/no answer.</p> </dd> 
<dt>compare_versions($v1, $op, $v2)</dt> 
<dd>[version 0.28] <p>Compares two module versions $v1 and $v2 using the operator $op, which should be one of Perl's numeric operators like &quot;!=&quot; or &quot;&gt;=&quot; or the like. We do at least a halfway-decent job of handling versions that aren't strictly numeric, like &quot;0.27_02&quot;, but exotic stuff will likely cause problems.</p> <p>In the future, the guts of this method might be replaced with a call out to &quot;version.pm&quot;.</p> </dd> 
<dt>config($key)</dt> 
 
<dt>config($key, $value)</dt> 
 
<dt><b>config()</b> [deprecated]</dt> 
<dd>[version 0.22] <p>With a single argument $key, returns the value associated with that key in the &quot;Config.pm&quot; hash, including any changes the author or user has specified.</p> <p>With $key and $value arguments, sets the value for future callers of config($key).</p> <p>With no arguments, returns a hash reference containing all such key-value pairs. This usage is deprecated, though, because it's a resource hog and violates encapsulation.</p> </dd> 
<dt>config_data($name)</dt> 
 
<dt>config_data($name =&gt; $value)</dt> 
<dd>[version 0.26] <p>With a single argument, returns the value of the configuration variable $name. With two arguments, sets the given configuration variable to the given value. The value may be any Perl scalar that's serializable with &quot;Data::Dumper&quot;. For instance, if you write a module that can use a MySQL or PostgreSQL back-end, you might create configuration variables called &quot;mysql_connect&quot; and &quot;postgres_connect&quot;, and set each to an array of connection parameters for &quot;DBI-&gt;connect()&quot;.</p> <p>Configuration values set in this way using the Module::Build object will be available for querying during the build/test process and after installation via the generated &quot;...::ConfigData&quot; module, as &quot;...::ConfigData-&gt;config($name)&quot;.</p> <p>The <b>feature()</b> and config_data() methods represent Module::Build's main support for configuration of installed modules. See also &quot;SAVING CONFIGURATION INFORMATION&quot; in Module::Build::Authoring.</p> </dd> 
<dt><b>conflicts()</b></dt> 
<dd>[version 0.21] <p>Returns a hash reference indicating the &quot;conflicts&quot; prerequisites that were passed to the new() method.</p> </dd> 
<dt>contains_pod($file) [deprecated]</dt> 
<dd>[version 0.20] <p>[Deprecated] Please see Module::Metadata instead.</p> <p>Returns true if the given file appears to contain POD documentation. Currently this checks whether the file has a line beginning with '=pod', '=head', or '=item', but the exact semantics may change in the future.</p> </dd> 
<dt>copy_if_modified(%parameters)</dt> 
<dd>[version 0.19] <p>Takes the file in the &quot;from&quot; parameter and copies it to the file in the &quot;to&quot; parameter, or the directory in the &quot;to_dir&quot; parameter, if the file has changed since it was last copied (or if it doesn't exist in the new location). By default the entire directory structure of &quot;from&quot; will be copied into &quot;to_dir&quot;; an optional &quot;flatten&quot; parameter will copy into &quot;to_dir&quot; without doing so.</p> <p>Returns the path to the destination file, or &quot;undef&quot; if nothing needed to be copied.</p> <p>Any directories that need to be created in order to perform the copying will be automatically created.</p> <p>The destination file is set to read-only. If the source file has the executable bit set, then the destination file will be made executable.</p> </dd> 
<dt><b>create_build_script()</b></dt> 
<dd>[version 0.05] <p>Creates an executable script called &quot;Build&quot; in the current directory that will be used to execute further user actions. This script is roughly analogous (in function, not in form) to the Makefile created by &quot;ExtUtils::MakeMaker&quot;. This method also creates some temporary data in a directory called &quot;_build/&quot;. Both of these will be removed when the &quot;realclean&quot; action is performed.</p> <p>Among the files created in &quot;_build/&quot; is a <i>_build/prereqs</i> file containing the set of prerequisites for this distribution, as a hash of hashes. This file may be eval()-ed to obtain the authoritative set of prerequisites, which might be different from the contents of <i>META.yml</i> (because <i>Build.PL</i> might have set them dynamically). But fancy developers take heed: do not put any fancy custom runtime code in the <i>_build/prereqs</i> file, leave it as a static declaration containing only strings and numbers. Similarly, do not alter the structure of the internal &quot;$self-&gt;{properties}{requires}&quot; (etc.) data members, because that's where this data comes from.</p> </dd> 
<dt><b>current_action()</b></dt> 
<dd>[version 0.28] <p>Returns the name of the currently-running action, such as &quot;build&quot; or &quot;test&quot;. This action is not necessarily the action that was originally invoked by the user. For example, if the user invoked the &quot;test&quot; action, <b>current_action()</b> would initially return &quot;test&quot;. However, action &quot;test&quot; depends on action &quot;code&quot;, so <b>current_action()</b> will return &quot;code&quot; while that dependency is being executed. Once that action has completed, <b>current_action()</b> will again return &quot;test&quot;.</p> <p>If you need to know the name of the original action invoked by the user, see &quot;<b>invoked_action()</b>&quot; below.</p> </dd> 
<dt>depends_on(@actions)</dt> 
<dd>[version 0.28] <p>Invokes the named action or list of actions in sequence. Using this method is preferred to calling the action explicitly because it performs some internal record-keeping, and it ensures that the same action is not invoked multiple times (note: in future versions of Module::Build it's conceivable that this run-only-once mechanism will be changed to something more intelligent).</p> <p>Note that the name of this method is something of a misnomer; it should really be called something like invoke_actions_unless_already_invoked() or something, but for better or worse (perhaps better!) we were still thinking in &quot;make&quot;-like dependency terms when we created this method.</p> <p>See also <b>dispatch()</b>. The main distinction between the two is that depends_on() is meant to call an action from inside another action, whereas dispatch() is meant to set the very top action in motion.</p> </dd> 
<dt>dir_contains($first_dir, $second_dir)</dt> 
<dd>[version 0.28] <p>Returns true if the first directory logically contains the second directory. This is just a convenience function because &quot;File::Spec&quot; doesn't really provide an easy way to figure this out (but &quot;Path::Class&quot; does...).</p> </dd> 
<dt>dispatch($action, %args)</dt> 
<dd>[version 0.03] <p>Invokes the build action $action. Optionally, a list of options and their values can be passed in. This is equivalent to invoking an action at the command line, passing in a list of options.</p> <p>Custom options that have not been registered must be passed in as a hash reference in a key named &quot;args&quot;:</p>  <pre>  $build-&gt;dispatch('foo', verbose =&gt; 1, args =&gt; { my_option =&gt; 'value' });
    </pre> <p>This method is intended to be used to programmatically invoke build actions, e.g. by applications controlling Module::Build-based builds rather than by subclasses.</p> <p>See also <b>depends_on()</b>. The main distinction between the two is that depends_on() is meant to call an action from inside another action, whereas dispatch() is meant to set the very top action in motion.</p> </dd> 
<dt><b>dist_dir()</b></dt> 
<dd>[version 0.28] <p>Returns the name of the directory that will be created during the &quot;dist&quot; action. The name is derived from the &quot;dist_name&quot; and &quot;dist_version&quot; properties.</p> </dd> 
<dt><b>dist_name()</b></dt> 
<dd>[version 0.21] <p>Returns the name of the current distribution, as passed to the new() method in a &quot;dist_name&quot; or modified &quot;module_name&quot; parameter.</p> </dd> 
<dt><b>dist_version()</b></dt> 
<dd>[version 0.21] <p>Returns the version of the current distribution, as determined by the new() method from a &quot;dist_version&quot;, &quot;dist_version_from&quot;, or &quot;module_name&quot; parameter.</p> </dd> 
<dt>do_system($cmd, @args)</dt> 
<dd>[version 0.21] <p>This is a fairly simple wrapper around Perl's system() built-in command. Given a command and an array of optional arguments, this method will print the command to &quot;STDOUT&quot;, and then execute it using Perl's system(). It returns true or false to indicate success or failure (the opposite of how system() works, but more intuitive).</p> <p>Note that if you supply a single argument to do_system(), it will/may be processed by the system's shell, and any special characters will do their special things. If you supply multiple arguments, no shell will get involved and the command will be executed directly.</p> </dd> 
<dt><b>extra_compiler_flags()</b></dt> 
 
<dt>extra_compiler_flags(@flags)</dt> 
<dd>[version 0.25] <p>Set or retrieve the extra compiler flags. Returns an arrayref of flags.</p> </dd> 
<dt><b>extra_linker_flags()</b></dt> 
 
<dt>extra_linker_flags(@flags)</dt> 
<dd>[version 0.25] <p>Set or retrieve the extra linker flags. Returns an arrayref of flags.</p> </dd> 
<dt>feature($name)</dt> 
 
<dt>feature($name =&gt; $value)</dt> 
<dd>[version 0.26] <p>With a single argument, returns true if the given feature is set. With two arguments, sets the given feature to the given boolean value. In this context, a &quot;feature&quot; is any optional functionality of an installed module. For instance, if you write a module that could optionally support a MySQL or PostgreSQL backend, you might create features called &quot;mysql_support&quot; and &quot;postgres_support&quot;, and set them to true/false depending on whether the user has the proper databases installed and configured.</p> <p>Features set in this way using the Module::Build object will be available for querying during the build/test process and after installation via the generated &quot;...::ConfigData&quot; module, as &quot;...::ConfigData-&gt;feature($name)&quot;.</p> <p>The feature() and config_data() methods represent Module::Build's main support for configuration of installed modules. See also &quot;SAVING CONFIGURATION INFORMATION&quot; in Module::Build::Authoring.</p> </dd> 
<dt>fix_shebang_line(@files)</dt> 
<dd>[version 0.??] <p>Modify any &quot;shebang&quot; line in the specified files to use the path to the perl executable being used for the current build. Files are modified in-place. The existing shebang line must have a command that contains &quot;&quot;perl&quot;&quot;; arguments to the command do not count. In particular, this means that the use of &quot;#!/usr/bin/env perl&quot; will not be changed.</p> <p>For an explanation of shebang lines, see &lt;http://en.wikipedia.org/wiki/Shebang_%28Unix%29&gt;.</p> </dd> 
<dt><b>have_c_compiler()</b></dt> 
<dd>[version 0.21] <p>Returns true if the current system seems to have a working C compiler. We currently determine this by attempting to compile a simple C source file and reporting whether the attempt was successful.</p> </dd> 
<dt><b>install_base_relpaths()</b></dt> 
 
<dt>install_base_relpaths($type)</dt> 
 
<dt>install_base_relpaths($type =&gt; $path)</dt> 
<dd>[version 0.28] <p>Set or retrieve the relative paths that are appended to &quot;install_base&quot; for any installable element. This is useful if you want to set the relative install path for custom build elements.</p> <p>With no argument, it returns a reference to a hash containing all elements and their respective values. This hash should not be modified directly; use the multiple argument below form to change values.</p> <p>The single argument form returns the value associated with the element $type.</p> <p>The multiple argument form allows you to set the paths for element types. $value must be a relative path using Unix-like paths. (A series of directories separated by slashes, e.g. &quot;foo/bar&quot;.) The return value is a localized path based on $value.</p> <p>Assigning the value &quot;undef&quot; to an element causes it to be removed.</p> </dd> 
<dt>install_destination($type)</dt> 
<dd>[version 0.28] <p>Returns the directory in which items of type $type (e.g. &quot;lib&quot;, &quot;arch&quot;, &quot;bin&quot;, or anything else returned by the &quot;<b>install_types()</b>&quot; method) will be installed during the &quot;install&quot; action. Any settings for &quot;install_path&quot;, &quot;install_base&quot;, and &quot;prefix&quot; are taken into account when determining the return value.</p> </dd> 
<dt><b>install_path()</b></dt> 
 
<dt>install_path($type)</dt> 
 
<dt>install_path($type =&gt; $path)</dt> 
<dd>[version 0.28] <p>Set or retrieve paths for specific installable elements. This is useful when you want to examine any explicit install paths specified by the user on the command line, or if you want to set the install path for a specific installable element based on another attribute like install_base().</p> <p>With no argument, it returns a reference to a hash containing all elements and their respective values. This hash should not be modified directly; use the multiple argument below form to change values.</p> <p>The single argument form returns the value associated with the element $type.</p> <p>The multiple argument form allows you to set the paths for element types. The supplied $path should be an absolute path to install elements of $type. The return value is $path.</p> <p>Assigning the value &quot;undef&quot; to an element causes it to be removed.</p> </dd> 
<dt><b>install_types()</b></dt> 
<dd>[version 0.28] <p>Returns a list of installable types that this build knows about. These types each correspond to the name of a directory in <i>blib/</i>, and the list usually includes items such as &quot;lib&quot;, &quot;arch&quot;, &quot;bin&quot;, &quot;script&quot;, &quot;libdoc&quot;, &quot;bindoc&quot;, and if HTML documentation is to be built, &quot;libhtml&quot; and &quot;binhtml&quot;. Other user-defined types may also exist.</p> </dd> 
<dt><b>invoked_action()</b></dt> 
<dd>[version 0.28] <p>This is the name of the original action invoked by the user. This value is set when the user invokes <i>Build.PL</i>, the <i>Build</i> script, or programmatically through the <b>dispatch()</b> method. It does not change as sub-actions are executed as dependencies are evaluated.</p> <p>To get the name of the currently executing dependency, see &quot;<b>current_action()</b>&quot; above.</p> </dd> 
<dt><b>notes()</b></dt> 
 
<dt>notes($key)</dt> 
 
<dt>notes($key =&gt; $value)</dt> 
<dd>[version 0.20] <p>The notes() value allows you to store your own persistent information about the build, and to share that information among different entities involved in the build. See the example in the current() method.</p> <p>The notes() method is essentially a glorified hash access. With no arguments, notes() returns the entire hash of notes. With one argument, notes($key) returns the value associated with the given key. With two arguments, &quot;notes($key, $value)&quot; sets the value associated with the given key to $value and returns the new value.</p> <p>The lifetime of the &quot;notes&quot; data is for &quot;a build&quot; - that is, the &quot;notes&quot; hash is created when &quot;perl Build.PL&quot; is run (or when the new() method is run, if the Module::Build Perl API is being used instead of called from a shell), and lasts until &quot;perl Build.PL&quot; is run again or the &quot;clean&quot; action is run.</p> </dd> 
<dt><b>orig_dir()</b></dt> 
<dd>[version 0.28] <p>Returns a string containing the working directory that was in effect before the <i>Build</i> script <b>chdir()</b>-ed into the &quot;base_dir&quot;. This might be useful for writing wrapper tools that might need to <b>chdir()</b> back out.</p> </dd> 
<dt><b>os_type()</b></dt> 
<dd>[version 0.04] <p>If you're subclassing Module::Build and some code needs to alter its behavior based on the current platform, you may only need to know whether you're running on Windows, Unix, MacOS, VMS, etc., and not the fine-grained value of Perl's $^O variable. The os_type() method will return a string like &quot;Windows&quot;, &quot;Unix&quot;, &quot;MacOS&quot;, &quot;VMS&quot;, or whatever is appropriate. If you're running on an unknown platform, it will return &quot;undef&quot; - there shouldn't be many unknown platforms though.</p> </dd> 
<dt><b>is_vmsish()</b></dt> 
 
<dt><b>is_windowsish()</b></dt> 
 
<dt><b>is_unixish()</b></dt> 
<dd>Convenience functions that return a boolean value indicating whether this platform behaves respectively like VMS, Windows, or Unix. For arbitrary reasons other platforms don't get their own such functions, at least not yet.</dd> 
<dt><b>prefix_relpaths()</b></dt> 
 
<dt>prefix_relpaths($installdirs)</dt> 
 
<dt>prefix_relpaths($installdirs, $type)</dt> 
 
<dt>prefix_relpaths($installdirs, $type =&gt; $path)</dt> 
<dd>[version 0.28] <p>Set or retrieve the relative paths that are appended to &quot;prefix&quot; for any installable element. This is useful if you want to set the relative install path for custom build elements.</p> <p>With no argument, it returns a reference to a hash containing all elements and their respective values as defined by the current &quot;installdirs&quot; setting.</p> <p>With a single argument, it returns a reference to a hash containing all elements and their respective values as defined by $installdirs.</p> <p>The hash returned by the above calls should not be modified directly; use the three-argument below form to change values.</p> <p>The two argument form returns the value associated with the element $type.</p> <p>The multiple argument form allows you to set the paths for element types. $value must be a relative path using Unix-like paths. (A series of directories separated by slashes, e.g. &quot;foo/bar&quot;.) The return value is a localized path based on $value.</p> <p>Assigning the value &quot;undef&quot; to an element causes it to be removed.</p> </dd> 
<dt><b>get_metadata()</b></dt> 
<dd>[version 0.36] <p>This method returns a hash reference of metadata that can be used to create a YAML datastream. It is provided for authors to override or customize the fields of <i>META.yml</i>. E.g.</p>  <pre>  package My::Builder;
  use base 'Module::Build';
  sub get_metadata {
    my $self, @args = @_;
    my $data = $self-&gt;SUPER::get_metadata(@args);
    $data-&gt;{custom_field} = 'foo';
    return $data;
  }
    </pre> <p>Valid arguments include:</p> </dd>
</dl> <ul> <li>&quot;fatal&quot; -- indicates whether missing required metadata fields should be a fatal error or not. For META creation, it generally should, but for MYMETA creation for end-users, it should not be fatal.</li> <li>&quot;auto&quot; -- indicates whether any necessary configure_requires should be automatically added. This is used in META creation.</li>
</ul> <p>This method is a wrapper around the old prepare_metadata API now that we no longer use YAML::Node to hold metadata.</p> <dl> 
<dt><b>prepare_metadata()</b> [deprecated]</dt> 
<dd>[version 0.36] <p>[Deprecated] As of 0.36, authors should use &quot;get_metadata&quot; instead. This method is preserved for backwards compatibility only.</p> <p>It takes three positional arguments: a hashref (to which metadata will be added), an optional arrayref (to which metadata keys will be added in order if the arrayref exists), and a hashref of arguments (as provided to get_metadata). The latter argument is new as of 0.36. Earlier versions are always fatal on errors.</p> <p>Prior to version 0.36, this method took a YAML::Node as an argument to hold assembled metadata.</p> </dd> 
<dt><b>prereq_failures()</b></dt> 
<dd>[version 0.11] <p>Returns a data structure containing information about any failed prerequisites (of any of the types described above), or &quot;undef&quot; if all prerequisites are met.</p> <p>The data structure returned is a hash reference. The top level keys are the type of prerequisite failed, one of &quot;requires&quot;, &quot;build_requires&quot;, &quot;conflicts&quot;, or &quot;recommends&quot;. The associated values are hash references whose keys are the names of required (or conflicting) modules. The associated values of those are hash references indicating some information about the failure. For example:</p>  <pre>  {
   have =&gt; '0.42',
   need =&gt; '0.59',
   message =&gt; 'Version 0.42 is installed, but we need version 0.59',
  }
    </pre> <p>or</p>  <pre>  {
   have =&gt; '&lt;none&gt;',
   need =&gt; '0.59',
   message =&gt; 'Prerequisite Foo isn't installed',
  }
    </pre> <p>This hash has the same structure as the hash returned by the check_installed_status() method, except that in the case of &quot;conflicts&quot; dependencies we change the &quot;need&quot; key to &quot;conflicts&quot; and construct a proper message.</p> <p>Examples:</p>  <pre>  # Check a required dependency on Foo::Bar
  if ( $build-&gt;prereq_failures-&gt;{requires}{Foo::Bar} ) { ...
  # Check whether there were any failures
  if ( $build-&gt;prereq_failures ) { ...
  # Show messages for all failures
  my $failures = $build-&gt;prereq_failures;
  while (my ($type, $list) = each %$failures) {
    while (my ($name, $hash) = each %$list) {
      print &quot;Failure for $name: $hash-&gt;{message}\n&quot;;
    }
  }
    </pre> </dd> 
<dt><b>prereq_data()</b></dt> 
<dd>[version 0.32] <p>Returns a reference to a hash describing all prerequisites. The keys of the hash will be the various prerequisite types ('requires', 'build_requires', 'test_requires', 'configure_requires', 'recommends', or 'conflicts') and the values will be references to hashes of module names and version numbers. Only prerequisites types that are defined will be included. The &quot;prereq_data&quot; action is just a thin wrapper around the prereq_data() method and dumps the hash as a string that can be loaded using eval().</p> </dd> 
<dt><b>prereq_report()</b></dt> 
<dd>[version 0.28] <p>Returns a human-readable (table-form) string showing all prerequisites, the versions required, and the versions actually installed. This can be useful for reviewing the configuration of your system prior to a build, or when compiling data to send for a bug report. The &quot;prereq_report&quot; action is just a thin wrapper around the prereq_report() method.</p> </dd> 
<dt>prompt($message, $default)</dt> 
<dd>[version 0.12] <p>Asks the user a question and returns their response as a string. The first argument specifies the message to display to the user (for example, &quot;Where do you keep your money?&quot;). The second argument, which is optional, specifies a default answer (for example, &quot;wallet&quot;). The user will be asked the question once.</p> <p>If prompt() detects that it is not running interactively and there is nothing on STDIN or if the PERL_MM_USE_DEFAULT environment variable is set to true, the $default will be used without prompting.</p> <p>To prevent automated processes from blocking, the user must either set PERL_MM_USE_DEFAULT or attach something to STDIN (this can be a pipe/file containing a scripted set of answers or /dev/null.)</p> <p>If no $default is provided an empty string will be used instead. In non-interactive mode, the absence of $default is an error (though explicitly passing undef() as the default is valid as of 0.27.)</p> <p>This method may be called as a class or object method.</p> </dd> 
<dt><b>recommends()</b></dt> 
<dd>[version 0.21] <p>Returns a hash reference indicating the &quot;recommends&quot; prerequisites that were passed to the new() method.</p> </dd> 
<dt><b>requires()</b></dt> 
<dd>[version 0.21] <p>Returns a hash reference indicating the &quot;requires&quot; prerequisites that were passed to the new() method.</p> </dd> 
<dt>rscan_dir($dir, $pattern)</dt> 
<dd>[version 0.28] <p>Uses &quot;File::Find&quot; to traverse the directory $dir, returning a reference to an array of entries matching $pattern. $pattern may either be a regular expression (using &quot;qr//&quot; or just a plain string), or a reference to a subroutine that will return true for wanted entries. If $pattern is not given, all entries will be returned.</p> <p>Examples:</p>  <pre> # All the *.pm files in lib/
 $m-&gt;rscan_dir('lib', qr/\.pm$/)
 # All the files in blib/ that aren't *.html files
 $m-&gt;rscan_dir('blib', sub {-f $_ and not /\.html$/});
 # All the files in t/
 $m-&gt;rscan_dir('t');
    </pre> </dd> 
<dt><b>runtime_params()</b></dt> 
 
<dt>runtime_params($key)</dt> 
<dd>[version 0.28] <p>The runtime_params() method stores the values passed on the command line for valid properties (that is, any command line options for which valid_property() returns a true value). The value on the command line may override the default value for a property, as well as any value specified in a call to new(). This allows you to programmatically tell if &quot;perl Build.PL&quot; or any execution of &quot;./Build&quot; had command line options specified that override valid properties.</p> <p>The runtime_params() method is essentially a glorified read-only hash. With no arguments, runtime_params() returns the entire hash of properties specified on the command line. With one argument, runtime_params($key) returns the value associated with the given key.</p> <p>The lifetime of the &quot;runtime_params&quot; data is for &quot;a build&quot; - that is, the &quot;runtime_params&quot; hash is created when &quot;perl Build.PL&quot; is run (or when the new() method is called, if the Module::Build Perl API is being used instead of called from a shell), and lasts until &quot;perl Build.PL&quot; is run again or the &quot;clean&quot; action is run.</p> </dd> 
<dt><b>script_files()</b></dt> 
<dd>[version 0.18] <p>Returns a hash reference whose keys are the perl script files to be installed, if any. This corresponds to the &quot;script_files&quot; parameter to the new() method. With an optional argument, this parameter may be set dynamically.</p> <p>For backward compatibility, the scripts() method does exactly the same thing as script_files(). scripts() is deprecated, but it will stay around for several versions to give people time to transition.</p> </dd> 
<dt>up_to_date($source_file, $derived_file)</dt> 
 
<dt>up_to_date(\@source_files, \@derived_files)</dt> 
<dd>[version 0.20] <p>This method can be used to compare a set of source files to a set of derived files. If any of the source files are newer than any of the derived files, it returns false. Additionally, if any of the derived files do not exist, it returns false. Otherwise it returns true.</p> <p>The arguments may be either a scalar or an array reference of file names.</p> </dd> 
<dt>y_n($message, $default)</dt> 
<dd>[version 0.12] <p>Asks the user a yes/no question using prompt() and returns true or false accordingly. The user will be asked the question repeatedly until they give an answer that looks like &quot;yes&quot; or &quot;no&quot;.</p> <p>The first argument specifies the message to display to the user (for example, &quot;Shall I invest your money for you?&quot;), and the second argument specifies the default answer (for example, &quot;y&quot;).</p> <p>Note that the default is specified as a string like &quot;y&quot; or &quot;n&quot;, and the return value is a Perl boolean value like 1 or 0. I thought about this for a while and this seemed like the most useful way to do it.</p> <p>This method may be called as a class or object method.</p> </dd>
</dl> <h3>Autogenerated Accessors</h3>
<p>In addition to the aforementioned methods, there are also some get/set accessor methods for the following properties:</p>
<dl> 
<dt><b>PL_files()</b></dt> 
 
<dt><b>allow_mb_mismatch()</b></dt> 
 
<dt><b>allow_pureperl()</b></dt> 
 
<dt><b>auto_configure_requires()</b></dt> 
 
<dt><b>autosplit()</b></dt> 
 
<dt><b>base_dir()</b></dt> 
 
<dt><b>bindoc_dirs()</b></dt> 
 
<dt><b>blib()</b></dt> 
 
<dt><b>build_bat()</b></dt> 
 
<dt><b>build_class()</b></dt> 
 
<dt><b>build_elements()</b></dt> 
 
<dt><b>build_requires()</b></dt> 
 
<dt><b>build_script()</b></dt> 
 
<dt><b>bundle_inc()</b></dt> 
 
<dt><b>bundle_inc_preload()</b></dt> 
 
<dt><b>c_source()</b></dt> 
 
<dt><b>config_dir()</b></dt> 
 
<dt><b>configure_requires()</b></dt> 
 
<dt><b>conflicts()</b></dt> 
 
<dt><b>cover()</b></dt> 
 
<dt><b>cpan_client()</b></dt> 
 
<dt><b>create_license()</b></dt> 
 
<dt><b>create_makefile_pl()</b></dt> 
 
<dt><b>create_packlist()</b></dt> 
 
<dt><b>create_readme()</b></dt> 
 
<dt><b>debug()</b></dt> 
 
<dt><b>debugger()</b></dt> 
 
<dt><b>destdir()</b></dt> 
 
<dt><b>dynamic_config()</b></dt> 
 
<dt><b>extra_manify_args()</b></dt> 
 
<dt><b>get_options()</b></dt> 
 
<dt><b>html_css()</b></dt> 
 
<dt><b>include_dirs()</b></dt> 
 
<dt><b>install_base()</b></dt> 
 
<dt><b>installdirs()</b></dt> 
 
<dt><b>libdoc_dirs()</b></dt> 
 
<dt><b>license()</b></dt> 
 
<dt><b>magic_number()</b></dt> 
 
<dt><b>mb_version()</b></dt> 
 
<dt><b>meta_add()</b></dt> 
 
<dt><b>meta_merge()</b></dt> 
 
<dt><b>metafile()</b></dt> 
 
<dt><b>metafile2()</b></dt> 
 
<dt><b>module_name()</b></dt> 
 
<dt><b>mymetafile()</b></dt> 
 
<dt><b>mymetafile2()</b></dt> 
 
<dt><b>needs_compiler()</b></dt> 
 
<dt><b>orig_dir()</b></dt> 
 
<dt><b>perl()</b></dt> 
 
<dt><b>pm_files()</b></dt> 
 
<dt><b>pod_files()</b></dt> 
 
<dt><b>pollute()</b></dt> 
 
<dt><b>prefix()</b></dt> 
 
<dt><b>prereq_action_types()</b></dt> 
 
<dt><b>program_name()</b></dt> 
 
<dt><b>pureperl_only()</b></dt> 
 
<dt><b>quiet()</b></dt> 
 
<dt><b>recommends()</b></dt> 
 
<dt><b>recurse_into()</b></dt> 
 
<dt><b>recursive_test_files()</b></dt> 
 
<dt><b>requires()</b></dt> 
 
<dt><b>scripts()</b></dt> 
 
<dt><b>sign()</b></dt> 
 
<dt><b>tap_harness_args()</b></dt> 
 
<dt><b>test_file_exts()</b></dt> 
 
<dt><b>test_requires()</b></dt> 
 
<dt><b>use_rcfile()</b></dt> 
 
<dt><b>use_tap_harness()</b></dt> 
 
<dt><b>verbose()</b></dt> 
 
<dt><b>xs_files()</b></dt> 

</dl> <h2>MODULE METADATA</h2>
<p>If you would like to add other useful metadata, &quot;Module::Build&quot; supports this with the &quot;meta_add&quot; and &quot;meta_merge&quot; arguments to &quot;<b>new()</b>&quot;. The authoritative list of supported metadata can be found at CPAN::Meta::Spec but for convenience - here are a few of the more useful ones:</p>
<dl> 
<dt>keywords</dt> 
<dd>For describing the distribution using keyword (or &quot;tags&quot;) in order to make CPAN.org indexing and search more efficient and useful.</dd> 
<dt>resources</dt> 
<dd>A list of additional resources available for users of the distribution. This can include links to a homepage on the web, a bug tracker, the repository location, and even a subscription page for the distribution mailing list.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken Williams &lt;kwilliams@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2006 Ken Williams. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Module::Build(3), Module::Build::Authoring(3), Module::Build::Cookbook(3), ExtUtils::MakeMaker(3)</p>
<p><i>META.yml</i> Specification: CPAN::Meta::Spec</p>
