---
title: "Module::Starter::Simple(3)"
name: "module-starter-simple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-starter-simple/"
description: "Module::Starter::Simple – a simple, comprehensive Module::Starter plugin"
---

<p>Module::Starter::Simple – a simple, comprehensive Module::Starter plugin</p> <h2>VERSION</h2>
<p>version 1.80</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::Starter qw(Module::Starter::Simple);
    Module::Starter-&gt;create_distro(%args);</code></pre><h2>DESCRIPTION</h2>
<p>Module::Starter::Simple is a plugin for Module::Starter that will perform all the work needed to create a distribution. Given the parameters detailed in Module::Starter, it will create content, create directories, and populate the directories with the required files.</p> <h2>CLASS METHODS</h2> <h3>new(%args)</h3>
<p>This method is called to construct and initialize a new Module::Starter object. It is never called by the end user, only internally by &quot;create_distro&quot;, which creates ephemeral Module::Starter objects. It's documented only to call it to the attention of subclass authors.</p> <h2>OBJECT METHODS</h2>
<p>All the methods documented below are object methods, meant to be called internally by the ephemeral objects created during the execution of the class method &quot;create_distro&quot; above.</p> <h3>postprocess_config</h3>
<p>A hook to do any work after the configuration is initially processed.</p> <h3>pre_create_distro</h3>
<p>A hook to do any work right before the distro is created.</p> <h3>create_distro(%args)</h3>
<p>This method works as advertised in Module::Starter.</p> <h3>post_create_distro</h3>
<p>A hook to do any work after creating the distribution.</p> <h3>pre_exit</h3>
<p>A hook to do any work right before exit time.</p> <h3>create_basedir</h3>
<p>Creates the base directory for the distribution. If the directory already exists, and <i>$force</i><i></i> is true, then the existing directory will get erased.</p>
<p>If the directory can't be created, or re-created, it dies.</p> <h3>create_modules( @modules )</h3>
<p>This method will create a starter module file for each module named in <i>@modules</i><i></i>.</p> <h3>module_guts( $module, $rtname )</h3>
<p>This method returns the text which should serve as the contents for the named module. <i>$rtname</i><i></i> is the email suffix which rt.cpan.org will use for bug reports. (This should, and will, be moved out of the parameters for this method eventually.)</p> <h3>create_Makefile_PL( $main_module )</h3>
<p>This will create the Makefile.PL for the distribution, and will use the module named in <i>$main_module</i><i></i> as the main module of the distribution.</p> <h3>create_MI_Makefile_PL( $main_module )</h3>
<p>This will create a Module::Install Makefile.PL for the distribution, and will use the module named in <i>$main_module</i><i></i> as the main module of the distribution.</p> <h3>Makefile_PL_guts( $main_module, $main_pm_file )</h3>
<p>This method is called by create_Makefile_PL and returns text used to populate Makefile.PL; <i>$main_pm_file</i><i></i> is the filename of the distribution's main module, <i></i><i>$main_module</i><i></i>.</p> <h3>Makefile_PL_meta_merge</h3>
<p>Method called by Makefile_PL_guts. Returns the &quot;META_MERGE&quot; section - currently only if the option &quot;github&quot; is set, in which case the &quot;resources =&gt; repository&quot; entry is created.</p> <h3>MI_Makefile_PL_guts( $main_module, $main_pm_file )</h3>
<p>This method is called by create_MI_Makefile_PL and returns text used to populate Makefile.PL; <i>$main_pm_file</i><i></i> is the filename of the distribution's main module, <i></i><i>$main_module</i><i></i>.</p> <h3>create_Build_PL( $main_module )</h3>
<p>This will create the Build.PL for the distribution, and will use the module named in <i>$main_module</i><i></i> as the main module of the distribution.</p> <h3>Build_PL_guts( $main_module, $main_pm_file )</h3>
<p>This method is called by create_Build_PL and returns text used to populate Build.PL; <i>$main_pm_file</i><i></i> is the filename of the distribution's main module, <i></i><i>$main_module</i><i></i>.</p> <h3>Build_PL_meta_merge</h3>
<p>Method called by Build_PL_guts. Returns the &quot;meta_merge&quot; section - currently only if the option &quot;github&quot; is set, in which case the &quot;resources =&gt; repository&quot; entry is created.</p> <h3>create_Changes( )</h3>
<p>This method creates a skeletal Changes file.</p> <h3>Changes_guts</h3>
<p>Called by create_Changes, this method returns content for the Changes file.</p> <h3>create_LICENSE</h3>
<p>This method creates the distribution's LICENSE file.</p> <h3>create_README( $build_instructions )</h3>
<p>This method creates the distribution's README file.</p> <h3>README_guts</h3>
<p>Called by create_README, this method returns content for the README file.</p> <h3>create_t( @modules )</h3>
<p>This method creates a bunch of *.t files. <i>@modules</i><i></i> is a list of all modules in the distribution.</p> <h3>t_guts( @modules )</h3>
<p>This method is called by create_t, and returns a description of the *.t files to be created.</p>
<p>The return value is a hash of test files to create. Each key is a filename and each value is the contents of that file.</p> <h3>xt_guts( @modules )</h3>
<p>This method is called by create_t, and returns a description of the author only *.t files to be created in the xt directory.</p>
<p>The return value is a hash of test files to create. Each key is a filename and each value is the contents of that file.</p> <h3>create_MB_MANIFEST</h3>
<p>This methods creates a MANIFEST file using Module::Build's methods.</p> <h3>create_MI_MANIFEST</h3>
<p>This method creates a MANIFEST file using Module::Install's methods.</p>
<p>Currently runs ExtUtils::MakeMaker's methods.</p> <h3>create_EUMM_MANIFEST</h3>
<p>This method creates a MANIFEST file using ExtUtils::MakeMaker's methods.</p> <h3>create_MANIFEST( $method )</h3>
<p>This method creates the distribution's MANIFEST file. It must be run last, because all the other create_* functions have been returning the functions they create.</p>
<p>It receives a method to run in order to create the MANIFEST file. That way it can create a MANIFEST file according to the builder used.</p> <h3>get_builders( )</h3>
<p>This methods gets the correct builder(s).</p>
<p>It is called by &quot;create_build&quot;, and returns an arrayref with the builders.</p> <h3>create_build( )</h3>
<p>This method creates the build file(s) and puts together some build instructions. The builders currently supported are:</p>
<p>ExtUtils::MakeMaker Module::Build Module::Install</p> <h3><b>create_ignores()</b></h3>
<p>This creates a text file for use as MANIFEST.SKIP, .cvsignore, .gitignore, or whatever you use.</p> <h3><b>ignores_guts()</b></h3>
<p>Called by &quot;create_ignores&quot;, this method returns the contents of the ignore file.</p> <h2>HELPER METHODS</h2> <h3>verbose</h3>
<p>&quot;verbose&quot; tells us whether we're in verbose mode.</p> <h3>create_file( $fname, @content_lines )</h3>
<p>Creates <i>$fname</i><i></i>, dumps <i></i><i>@content_lines</i><i></i> in it, and closes it. Dies on any error.</p> <h3>progress( @list )</h3>
<p>&quot;progress&quot; prints the given progress message if we're in verbose mode.</p> <h3>filter_lines_in_file( $filename, @compiled_regexes )</h3>
<p>&quot;filter_lines_in_file&quot; goes over a file and removes lines with the received regexes.</p>
<p>For example, removing t/boilerplate.t in the MANIFEST.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to the bugtracker for this project on GitHub at: &lt;https://github.com/xsawyerx/module-starter/issues&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Dan Book, &lt;dbook@cpan.org&gt;</p>
<p>Sawyer X, &quot;&lt;xsawyerx@cpan.org&gt;&quot;</p>
<p>Andy Lester, &quot;&lt;andy@petdance.com&gt;&quot;</p>
<p>C.J. Adams-Collier, &quot;&lt;cjac@colliertech.org&gt;&quot;</p> <h2>Copyright &amp; License</h2>
<p>Copyright 2005-2009 Andy Lester and C.J. Adams-Collier, All Rights Reserved.</p>
<p>Copyright 2010 Sawyer X, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p>
