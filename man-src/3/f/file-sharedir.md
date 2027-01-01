---
title: "File::ShareDir(3)"
name: "file-sharedir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-sharedir/"
description: "File::ShareDir – Locate per-dist and per-module shared files"
---

<p>File::ShareDir – Locate per-dist and per-module shared files</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::ShareDir ':ALL';
  
  # Where are distribution-level shared data files kept
  $dir = dist_dir('File-ShareDir');
  
  # Where are module-level shared data files kept
  $dir = module_dir('File::ShareDir');
  
  # Find a specific file in our dist/module shared dir
  $file = dist_file(  'File-ShareDir',  'file/name.txt');
  $file = module_file('File::ShareDir', 'file/name.txt');
  
  # Like module_file, but search up the inheritance tree
  $file = class_file( 'Foo::Bar', 'file/name.txt' );</code></pre><h2>DESCRIPTION</h2>
<p>The intent of File::ShareDir is to provide a companion to Class::Inspector and File::HomeDir, modules that take a process that is well-known by advanced Perl developers but gets a little tricky, and make it more available to the larger Perl community.</p>
<p>Quite often you want or need your Perl module (CPAN or otherwise) to have access to a large amount of read-only data that is stored on the file-system at run-time.</p>
<p>On a linux-like system, this would be in a place such as /usr/share, however Perl runs on a wide variety of different systems, and so the use of any one location is unreliable.</p>
<p>Perl provides a little-known method for doing this, but almost nobody is aware that it exists. As a result, module authors often go through some very strange ways to make the data available to their code.</p>
<p>The most common of these is to dump the data out to an enormous Perl data structure and save it into the module itself. The result are enormous multi-megabyte .pm files that chew up a lot of memory needlessly.</p>
<p>Another method is to put the data &quot;file&quot; after the __DATA__ compiler tag and limit yourself to access as a filehandle.</p>
<p>The problem to solve is really quite simple.</p>

<pre>  1. Write the data files to the system at install time.
  
  2. Know where you put them at run-time.
</pre>
<p>Perl's install system creates an &quot;auto&quot; directory for both every distribution and for every module file.</p>
<p>These are used by a couple of different auto-loading systems to store code fragments generated at install time, and various other modules written by the Perl &quot;ancient masters&quot;.</p>
<p>But the same mechanism is available to any dist or module to store any sort of data.</p> <h3>Using Data in your Module</h3>
<p>&quot;File::ShareDir&quot; forms one half of a two part solution.</p>
<p>Once the files have been installed to the correct directory, you can use &quot;File::ShareDir&quot; to find your files again after the installation.</p>
<p>For the installation half of the solution, see File::ShareDir::Install and its &quot;install_share&quot; directive.</p>
<p>Using File::ShareDir::Install together with File::ShareDir allows one to rely on the files in appropriate &quot;dist_dir()&quot; or &quot;module_dir()&quot; in development phase, too.</p> <h2>FUNCTIONS</h2>
<p>&quot;File::ShareDir&quot; provides four functions for locating files and directories.</p>
<p>For greater maintainability, none of these are exported by default and you are expected to name the ones you want at use-time, or provide the ':ALL' tag. All of the following are equivalent.</p>

<pre>  # Load but don't import, and then call directly
  use File::ShareDir;
  $dir = File::ShareDir::dist_dir('My-Dist');
  
  # Import a single function
  use File::ShareDir 'dist_dir';
  dist_dir('My-Dist');
  
  # Import all the functions
  use File::ShareDir ':ALL';
  dist_dir('My-Dist');
</pre>
<p>All of the functions will check for you that the dir/file actually exists, and that you have read permissions, or they will throw an exception.</p> <h3>dist_dir</h3>
<pre>  # Get a distribution's shared files directory
  my $dir = dist_dir('My-Distribution');
</pre>
<p>The &quot;dist_dir&quot; function takes a single parameter of the name of an installed (CPAN or otherwise) distribution, and locates the shared data directory created at install time for it.</p>
<p>Returns the directory path as a string, or dies if it cannot be located or is not readable.</p> <h3>module_dir</h3>
<pre>  # Get a module's shared files directory
  my $dir = module_dir('My::Module');
</pre>
<p>The &quot;module_dir&quot; function takes a single parameter of the name of an installed (CPAN or otherwise) module, and locates the shared data directory created at install time for it.</p>
<p>In order to find the directory, the module <b>must</b> be loaded when calling this function.</p>
<p>Returns the directory path as a string, or dies if it cannot be located or is not readable.</p> <h3>dist_file</h3>
<pre>  # Find a file in our distribution shared dir
  my $dir = dist_file('My-Distribution', 'file/name.txt');
</pre>
<p>The &quot;dist_file&quot; function takes two parameters of the distribution name and file name, locates the dist directory, and then finds the file within it, verifying that the file actually exists, and that it is readable.</p>
<p>The filename should be a relative path in the format of your local filesystem. It will simply added to the directory using File::Spec's &quot;catfile&quot; method.</p>
<p>Returns the file path as a string, or dies if the file or the dist's directory cannot be located, or the file is not readable.</p> <h3>module_file</h3>
<pre>  # Find a file in our module shared dir
  my $dir = module_file('My::Module', 'file/name.txt');
</pre>
<p>The &quot;module_file&quot; function takes two parameters of the module name and file name. It locates the module directory, and then finds the file within it, verifying that the file actually exists, and that it is readable.</p>
<p>In order to find the directory, the module <b>must</b> be loaded when calling this function.</p>
<p>The filename should be a relative path in the format of your local filesystem. It will simply added to the directory using File::Spec's &quot;catfile&quot; method.</p>
<p>Returns the file path as a string, or dies if the file or the dist's directory cannot be located, or the file is not readable.</p> <h3>class_file</h3>
<pre>  # Find a file in our module shared dir, or in our parent class
  my $dir = class_file('My::Module', 'file/name.txt');
</pre>
<p>The &quot;module_file&quot; function takes two parameters of the module name and file name. It locates the module directory, and then finds the file within it, verifying that the file actually exists, and that it is readable.</p>
<p>In order to find the directory, the module <b>must</b> be loaded when calling this function.</p>
<p>The filename should be a relative path in the format of your local filesystem. It will simply added to the directory using File::Spec's &quot;catfile&quot; method.</p>
<p>If the file is NOT found for that module, &quot;class_file&quot; will scan up the module's @ISA tree, looking for the file in all of the parent classes.</p>
<p>This allows you to, in effect, &quot;subclass&quot; shared files.</p>
<p>Returns the file path as a string, or dies if the file or the dist's directory cannot be located, or the file is not readable.</p> <h2>EXTENDING</h2> <h3>Overriding Directory Resolution</h3>
<p>&quot;File::ShareDir&quot; has two convenience hashes for people who have advanced usage requirements of &quot;File::ShareDir&quot; such as using uninstalled &quot;share&quot; directories during development.</p>

<pre>  #
  # Dist-Name =&gt; /absolute/path/for/DistName/share/dir
  #
  %File::ShareDir::DIST_SHARE
  #
  # Module::Name =&gt; /absolute/path/for/Module/Name/share/dir
  #
  %File::ShareDir::MODULE_SHARE
</pre>
<p>Setting these values any time before the corresponding calls</p>

<pre>  dist_dir('Dist-Name')
  dist_file('Dist-Name','some/file');
  module_dir('Module::Name');
  module_file('Module::Name','some/file');
</pre>
<p>Will override the base directory for resolving those calls.</p>
<p>An example of where this would be useful is in a test for a module that depends on files installed into a share directory, to enable the tests to use the development copy without needing to install them first.</p>

<pre>  use File::ShareDir;
  use Cwd qw( getcwd );
  use File::Spec::Functions qw( rel2abs catdir );
  $File::ShareDir::MODULE_SHARE{'Foo::Module'} = rel2abs(catfile(getcwd,'share'));
  use Foo::Module;
  # internal calls in Foo::Module to module_file('Foo::Module','bar') now resolves to
  # the source trees share/ directory instead of something in @INC
</pre> <h2>SUPPORT</h2>
<p>Bugs should always be submitted via the CPAN request tracker, see below.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc File::ShareDir
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=File-ShareDir&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/File-ShareDir&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/s/File-ShareDir&gt;</p> </li> <li>CPAN Search <p>&lt;http://search.cpan.org/dist/File-ShareDir/&gt;</p> </li>
</ul> <h3>Where can I go for other help?</h3>
<p>If you have a bug report, a patch or a suggestion, please open a new report ticket at CPAN (but please check previous reports first in case your issue has already been addressed).</p>
<p>Report tickets should contain a detailed description of the bug or enhancement request and at least an easily verifiable way of reproducing the issue or fix. Patches are always welcome, too.</p> <h3>Where can I go for help with a concrete version?</h3>
<p>Bugs and feature requests are accepted against the latest version only. To get patches for earlier versions, you need to get an agreement with a developer of your choice - who may or not report the issue and a suggested fix upstream (depends on the license you have chosen).</p> <h3>Business support and maintenance</h3>
<p>For business support you can contact the maintainer via his CPAN email address. Please keep in mind that business support is neither available for free nor are you eligible to receive any support based on the license distributed with this package.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h3>MAINTAINER</h3>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>File::ShareDir::Install, File::ConfigDir, File::HomeDir, Module::Install, Module::Install::Share, File::ShareDir::PAR, Dist::Zilla::Plugin::ShareDir</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy, Copyright 2014 - 2018 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
