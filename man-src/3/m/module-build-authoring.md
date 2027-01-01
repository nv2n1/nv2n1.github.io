---
title: "Module::Build::Authoring(3)"
name: "module-build-authoring"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-authoring/"
description: "Module::Build::Authoring – Authoring Module::Build modules"
---

<p>Module::Build::Authoring – Authoring Module::Build modules</p> <h2>DESCRIPTION</h2>
<p>When creating a &quot;Build.PL&quot; script for a module, something like the following code will typically be used:</p>

<pre>  use Module::Build;
  my $build = Module::Build-&gt;new
    (
     module_name =&gt; 'Foo::Bar',
     license  =&gt; 'perl',
     requires =&gt; {
                  'perl'          =&gt; '5.6.1',
                  'Some::Module'  =&gt; '1.23',
                  'Other::Module' =&gt; '&gt;= 1.2, != 1.5, &lt; 2.0',
                 },
    );
  $build-&gt;create_build_script;
</pre>
<p>A simple module could get away with something as short as this for its &quot;Build.PL&quot; script:</p>

<pre>  use Module::Build;
  Module::Build-&gt;new(
    module_name =&gt; 'Foo::Bar',
    license     =&gt; 'perl',
  )-&gt;create_build_script;
</pre>
<p>The model used by &quot;Module::Build&quot; is a lot like the &quot;MakeMaker&quot; metaphor, with the following correspondences:</p>

<pre>   In Module::Build                 In ExtUtils::MakeMaker
  ---------------------------      ------------------------
   Build.PL (initial script)        Makefile.PL (initial script)
   Build (a short perl script)      Makefile (a long Makefile)
   _build/ (saved state info)       various config text in the Makefile
</pre>
<p>Any customization can be done simply by subclassing &quot;Module::Build&quot; and adding a method called (for example) &quot;ACTION_test&quot;, overriding the default 'test' action. You could also add a method called &quot;ACTION_whatever&quot;, and then you could perform the action &quot;Build whatever&quot;.</p>
<p>For information on providing compatibility with &quot;ExtUtils::MakeMaker&quot;, see Module::Build::Compat and &lt;http://www.makemaker.org/wiki/index.cgi?ModuleBuildConversionGuide&gt;.</p> <h2>STRUCTURE</h2>
<p>Module::Build creates a class hierarchy conducive to customization. Here is the parent-child class hierarchy in classy ASCII art:</p>

<pre>   /--------------------\
   |   Your::Parent     |  (If you subclass Module::Build)
   \--------------------/
            |
            |
   /--------------------\  (Doesn't define any functionality
   |   Module::Build    |   of its own - just figures out what
   \--------------------/   other modules to load.)
            |
            |
   /-----------------------------------\  (Some values of $^O may
   |   Module::Build::Platform::$^O    |   define specialized functionality.
   \-----------------------------------/   Otherwise it's ...::Default, a
            |                              pass-through class.)
            |
   /--------------------------\
   |   Module::Build::Base    |  (Most of the functionality of 
   \--------------------------/   Module::Build is defined here.)
</pre> <h2>SUBCLASSING</h2>
<p>Right now, there are two ways to subclass Module::Build. The first way is to create a regular module (in a &quot;.pm&quot; file) that inherits from Module::Build, and use that module's class instead of using Module::Build directly:</p>

<pre>  ------ in Build.PL: ----------
  #!/usr/bin/perl
  use lib q(/nonstandard/library/path);
  use My::Builder;  # Or whatever you want to call it
  my $build = My::Builder-&gt;new
    (
     module_name =&gt; 'Foo::Bar',  # All the regular args...
     license     =&gt; 'perl',
     dist_author =&gt; 'A N Other &lt;me@here.net.au&gt;',
     requires    =&gt; { Carp =&gt; 0 }
    );
  $build-&gt;create_build_script;
</pre>
<p>This is relatively straightforward, and is the best way to do things if your My::Builder class contains lots of code. The create_build_script() method will ensure that the current value of @INC (including the &quot;/nonstandard/library/path&quot;) is propagated to the Build script, so that My::Builder can be found when running build actions. If you find that you need to &quot;chdir&quot; into a different directories in your subclass methods or actions, be sure to always return to the original directory (available via the base_dir() method) before returning control to the parent class. This is important to avoid data serialization problems.</p>
<p>For very small additions, Module::Build provides a subclass() method that lets you subclass Module::Build more conveniently, without creating a separate file for your module:</p>

<pre>  ------ in Build.PL: ----------
  #!/usr/bin/perl
  use Module::Build;
  my $class = Module::Build-&gt;subclass
    (
     class =&gt; 'My::Builder',
     code =&gt; q{
       sub ACTION_foo {
         print &quot;I'm fooing to death!\n&quot;;
       }
     },
    );
  my $build = $class-&gt;new
    (
     module_name =&gt; 'Foo::Bar',  # All the regular args...
     license     =&gt; 'perl',
     dist_author =&gt; 'A N Other &lt;me@here.net.au&gt;',
     requires    =&gt; { Carp =&gt; 0 }
    );
  $build-&gt;create_build_script;
</pre>
<p>Behind the scenes, this actually does create a &quot;.pm&quot; file, since the code you provide must persist after Build.PL is run if it is to be very useful.</p>
<p>See also the documentation for the &quot;<b>subclass()</b>&quot; in Module::Build::API method.</p> <h2>PREREQUISITES</h2> <h3>Types of prerequisites</h3>
<p>To specify what versions of other modules are used by this distribution, several types of prerequisites can be defined with the following parameters:</p>
<dl> 
<dt>configure_requires</dt> 
<dd>Items that must be installed <i>before</i> configuring this distribution (i.e. before running the <i>Build.PL</i> script). This might be a specific minimum version of &quot;Module::Build&quot; or any other module the <i>Build.PL</i> needs in order to do its stuff. Clients like &quot;CPAN.pm&quot; or &quot;CPANPLUS&quot; will be expected to pick &quot;configure_requires&quot; out of the <i>META.yml</i> file and install these items before running the &quot;Build.PL&quot;. <p>If no configure_requires is specified, the current version of Module::Build is automatically added to configure_requires.</p> </dd> 
<dt>build_requires</dt> 
<dd>Items that are necessary for building and testing this distribution, but aren't necessary after installation. This can help users who only want to install these items temporarily. It also helps reduce the size of the CPAN dependency graph if everything isn't smooshed into &quot;requires&quot;.</dd> 
<dt>requires</dt> 
<dd>Items that are necessary for basic functioning.</dd> 
<dt>recommends</dt> 
<dd>Items that are recommended for enhanced functionality, but there are ways to use this distribution without having them installed. You might also think of this as &quot;can use&quot; or &quot;is aware of&quot; or &quot;changes behavior in the presence of&quot;.</dd> 
<dt>test_requires</dt> 
<dd>Items that are necessary for testing.</dd> 
<dt>conflicts</dt> 
<dd>Items that can cause problems with this distribution when installed. This is pretty rare.</dd>
</dl> <h3>Format of prerequisites</h3>
<p>The prerequisites are given in a hash reference, where the keys are the module names and the values are version specifiers:</p>

<pre>  requires =&gt; {
               Foo::Module =&gt; '2.4',
               Bar::Module =&gt; 0,
               Ken::Module =&gt; '&gt;= 1.2, != 1.5, &lt; 2.0',
               perl =&gt; '5.6.0'
              },
</pre>
<p>The above four version specifiers have different effects. The value '2.4' means that <b>at least</b> version 2.4 of &quot;Foo::Module&quot; must be installed. The value 0 means that <b>any</b> version of &quot;Bar::Module&quot; is acceptable, even if &quot;Bar::Module&quot; doesn't define a version. The more verbose value '&gt;= 1.2, != 1.5, &lt; 2.0' means that &quot;Ken::Module&quot;'s version must be <b>at least</b> 1.2, <b>less than</b> 2.0, and <b>not equal to</b> 1.5. The list of criteria is separated by commas, and all criteria must be satisfied.</p>
<p>A special &quot;perl&quot; entry lets you specify the versions of the Perl interpreter that are supported by your module. The same version dependency-checking semantics are available, except that we also understand perl's new double-dotted version numbers.</p> <h3>XS Extensions</h3>
<p>Modules which need to compile XS code should list &quot;ExtUtils::CBuilder&quot; as a &quot;build_requires&quot; element.</p> <h2>SAVING CONFIGURATION INFORMATION</h2>
<p>Module::Build provides a very convenient way to save configuration information that your installed modules (or your regression tests) can access. If your Build process calls the feature() or config_data() methods, then a &quot;Foo::Bar::ConfigData&quot; module will automatically be created for you, where &quot;Foo::Bar&quot; is the &quot;module_name&quot; parameter as passed to new(). This module provides access to the data saved by these methods, and a way to update the values. There is also a utility script called &quot;config_data&quot; distributed with Module::Build that provides a command line interface to this same functionality. See also the generated &quot;Foo::Bar::ConfigData&quot; documentation, and the &quot;config_data&quot; script's documentation, for more information.</p> <h2>STARTING MODULE DEVELOPMENT</h2>
<p>When starting development on a new module, it's rarely worth your time to create a tree of all the files by hand. Some automatic module-creators are available: the oldest is &quot;h2xs&quot;, which has shipped with perl itself for a long time. Its name reflects the fact that modules were originally conceived of as a way to wrap up a C library (thus the &quot;h&quot; part) into perl extensions (thus the &quot;xs&quot; part).</p>
<p>These days, &quot;h2xs&quot; has largely been superseded by modules like &quot;ExtUtils::ModuleMaker&quot;, and &quot;Module::Starter&quot;. They have varying degrees of support for &quot;Module::Build&quot;.</p> <h2>AUTOMATION</h2>
<p>One advantage of Module::Build is that since it's implemented as Perl methods, you can invoke these methods directly if you want to install a module non-interactively. For instance, the following Perl script will invoke the entire build/install procedure:</p>

<pre>  my $build = Module::Build-&gt;new(module_name =&gt; 'MyModule');
  $build-&gt;dispatch('build');
  $build-&gt;dispatch('test');
  $build-&gt;dispatch('install');
</pre>
<p>If any of these steps encounters an error, it will throw a fatal exception.</p>
<p>You can also pass arguments as part of the build process:</p>

<pre>  my $build = Module::Build-&gt;new(module_name =&gt; 'MyModule');
  $build-&gt;dispatch('build');
  $build-&gt;dispatch('test', verbose =&gt; 1);
  $build-&gt;dispatch('install', sitelib =&gt; '/my/secret/place/');
</pre>
<p>Building and installing modules in this way skips creating the &quot;Build&quot; script.</p> <h2>MIGRATION</h2>
<p>Note that if you want to provide both a <i>Makefile.PL</i> and a <i>Build.PL</i> for your distribution, you probably want to add the following to &quot;WriteMakefile&quot; in your <i>Makefile.PL</i> so that &quot;MakeMaker&quot; doesn't try to run your <i>Build.PL</i> as a normal <i>.PL</i> file:</p>

<pre>  PL_FILES =&gt; {},
</pre>
<p>You may also be interested in looking at the &quot;Module::Build::Compat&quot; module, which can automatically create various kinds of <i>Makefile.PL</i> compatibility layers.</p> <h2>AUTHOR</h2>
<p>Ken Williams &lt;kwilliams@cpan.org&gt;</p>
<p>Development questions, bug reports, and patches should be sent to the Module-Build mailing list at &lt;module-build@perl.org&gt;.</p>
<p>Bug reports are also welcome at &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Module-Build&gt;.</p>
<p>The latest development version is available from the Git repository at &lt;https://github.com/Perl-Toolchain-Gang/Module-Build&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Module::Build(3), Module::Build::API(3), Module::Build::Cookbook(3), ExtUtils::MakeMaker(3), YAML(3)</p>
<p><i>META.yml</i> Specification: CPAN::Meta::Spec</p>
<p>&lt;http://www.dsmit.com/cons/&gt;</p>
<p>&lt;http://search.cpan.org/dist/PerlBuildSystem/&gt;</p>
