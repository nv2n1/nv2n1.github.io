---
title: "ExtUtils::Depends(3)"
name: "extutils-depends"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-depends/"
description: "ExtUtils::Depends – Easily build XS extensions that depend on XS extensions"
---

<p>ExtUtils::Depends – Easily build XS extensions that depend on XS extensions</p> <h2>SYNOPSIS</h2>
<pre><code>        use ExtUtils::Depends;
        $package = new ExtUtils::Depends ('pkg::name', 'base::package')
        # set the flags and libraries to compile and link the module
        $package-&gt;set_inc("-I/opt/blahblah");
        $package-&gt;set_libs("-lmylib");
        # add a .c and an .xs file to compile
        $package-&gt;add_c('code.c');
        $package-&gt;add_xs('module-code.xs');
        # add the typemaps to use
        $package-&gt;add_typemaps("typemap");
        # install some extra data files and headers
        $package-&gt;install (qw/foo.h data.txt/);
        # save the info
        $package-&gt;save_config('Files.pm');
        WriteMakefile(
                'NAME' =&gt; 'Mymodule',
                $package-&gt;get_makefile_vars()
        );</code></pre><h2>DESCRIPTION</h2>
<p>This module tries to make it easy to build Perl extensions that use functions and typemaps provided by other perl extensions. This means that a perl extension is treated like a shared library that provides also a C and an XS interface besides the perl one.</p>
<p>This works as long as the base (or &quot;producing&quot;) extension is loaded with the &quot;RTLD_GLOBAL&quot; flag (usually done with a</p>

<pre>        sub dl_load_flags {0x01}
</pre>
<p>in the main <i>.pm</i> file) if you need to use functions defined in the module. That &quot;producing&quot; extension will also need to tell ExtUtils::MakeMaker the specific functions to export, with arguments to &quot;WriteMakefile&quot; like:</p>

<pre>  FUNCLIST =&gt; [qw(function_name)],
  DL_FUNCS =&gt; { 'Extension::Name' =&gt; [] },
</pre>
<p>The basic scheme of operation is to collect information about a module in the instance, and then store that data in the Perl library where it may be retrieved later. The object can also reformat this information into the data structures required by ExtUtils::MakeMaker's WriteMakefile function.</p>
<p>For information on how to make your module fit into this scheme, see &quot;hashref = ExtUtils::Depends::load (name)&quot;.</p>
<p>When creating a new Depends object, you give it a name, which is the name of the module you are building. You can also specify the names of modules on which this module depends. These dependencies will be loaded automatically, and their typemaps, header files, etc merged with your new object's stuff. When you store the data for your object, the list of dependencies are stored with it, so that another module depending on your needn't know on exactly which modules yours depends.</p>
<p>For example:</p>

<pre>  Gtk2 depends on Glib
  Gnome2::Canvas depends on Gtk2
  ExtUtils::Depends-&gt;new ('Gnome2::Canvas', 'Gtk2');
     this command automatically brings in all the stuff needed
     for Glib, since Gtk2 depends on it.
</pre>
<p>When the configuration information is saved, it also includes a class method called &quot;Inline&quot;, inheritable by your module. This allows you in your module to simply say at the top:</p>

<pre>  package Mymod;
  use parent 'Mymod::Install::Files'; # to inherit 'Inline' method
</pre>
<p>And users of &quot;Mymod&quot; who want to write inline code (using Inline) will simply be able to write:</p>

<pre>  use Inline with =&gt; 'Mymod';
</pre>
<p>And all the necessary header files, defines, and libraries will be added for them.</p>
<p>The &quot;Mymod::Install::Files&quot; will also implement a &quot;deps&quot; method, which will return a list of any modules that &quot;Mymod&quot; depends on - you will not normally need to use this:</p>

<pre>  require Mymod::Install::Files;
  @deps = Mymod::Install::Files-&gt;deps;
</pre> <h2>METHODS</h2>
<dl> 
<dt>$object = ExtUtils::Depends-&gt;new($name, @deps)</dt> 
<dd>Create a new depends object named <i>$name</i><i></i>. Any modules listed in <i></i><i>@deps</i><i></i> (which may be empty) are added as dependencies and their dependency information is loaded. An exception is raised if any dependency information cannot be loaded.</dd> 
<dt>$depends-&gt;add_deps (@deps)</dt> 
<dd>Add modules listed in <i>@deps</i><i></i> as dependencies.</dd> 
<dt>(hashes) = $depends-&gt;get_deps</dt> 
<dd>Fetch information on the dependencies of <i>$depends</i><i></i> as a hash of hashes, which are dependency information indexed by module name. See &quot;load&quot;.</dd> 
<dt>$depends-&gt;set_inc (@newinc)</dt> 
<dd>Add strings to the includes or cflags variables.</dd> 
<dt>$depends-&gt;set_libs (@newlibs)</dt> 
<dd>Add strings to the libs (linker flags) variable.</dd> 
<dt>$depends-&gt;add_pm (%pm_files)</dt> 
<dd>Add files to the hash to be passed through ExtUtils::WriteMakefile's PM key.</dd> 
<dt>$depends-&gt;add_xs (@xs_files)</dt> 
<dd>Add xs files to be compiled.</dd> 
<dt>$depends-&gt;add_c (@c_files)</dt> 
<dd>Add C files to be compiled.</dd> 
<dt>$depends-&gt;add_typemaps (@typemaps)</dt> 
<dd>Add typemap files to be used and installed.</dd> 
<dt>$depends-&gt;add_headers (list)</dt> 
<dd>No-op, for backward compatibility.</dd> 
<dt>$depends-&gt;install (@files)</dt> 
<dd>Install <i>@files</i><i></i> to the data directory for <i></i><i>$depends</i><i></i>. <p>This actually works by adding them to the hash of pm files that gets passed through WriteMakefile's PM key.</p> </dd> 
<dt>$depends-&gt;save_config ($filename)</dt> 
<dd>Save the important information from <i>$depends</i><i></i> to <i></i><i>$filename</i><i></i>, and set it up to be installed as <i>name</i>::Install::Files. <p>Note: the actual value of <i>$filename</i><i></i> is unimportant so long as it doesn't clash with any other local files. It will be installed as <i>name</i>::Install::Files.</p> </dd> 
<dt>hash = $depends-&gt;get_makefile_vars</dt> 
<dd>Return the information in <i>$depends</i><i></i> in a format digestible by WriteMakefile. <p>This sets at least the following keys:</p>  <pre>        INC
        LIBS
        TYPEMAPS
        PM
    </pre> <p>And these if there is data to fill them:</p>  <pre>        clean
        OBJECT
        XS
    </pre> </dd> 
<dt>hashref = ExtUtils::Depends::load (name)</dt> 
<dd>Load and return dependency information for <i>name</i>. Croaks if no such information can be found. The information is returned as an anonymous hash containing these keys:</dd>
</dl> <dl> 
<dt>instpath</dt> 
<dd>The absolute path to the data install directory for this module.</dd> 
<dt>typemaps</dt> 
<dd>List of absolute pathnames for this module's typemap files.</dd> 
<dt>inc</dt> 
<dd>CFLAGS string for this module.</dd> 
<dt>libs</dt> 
<dd>LIBS string for this module.</dd> 
<dt>deps</dt> 
<dd>List of modules on which this one depends. This key will not exist when loading files created by old versions of ExtUtils::Depends.</dd>
</dl> <p>If you want to make module <i>name</i> support this, you must provide a module <i>name</i>::Install::Files, which on loading will implement the following class methods:</p>

<pre>  $hashref = name::Install::Files-&gt;Inline('C');
  # hash to contain any necessary TYPEMAPS (array-ref), LIBS, INC
  @deps = name::Install::Files-&gt;deps;
  # any modules on which &quot;name&quot; depends
</pre>
<p>An easy way to achieve this is to use the method &quot;$depends-&gt;save_config ($filename)&quot;, but your package may have different facilities already.</p> <dl> 
<dt>$depends-&gt;load_deps</dt> 
<dd>Load <i>$depends</i><i></i> dependencies, by calling &quot;load&quot; on each dependency module. This is usually done for you, and should only be needed if you want to call &quot;get_deps&quot; after calling &quot;add_deps&quot; manually.</dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs/Feature Requests</h3>
<p>Version 0.2 discards some of the more esoteric features provided by the older versions. As they were completely undocumented, and this module has yet to reach 1.0, this may not exactly be a bug.</p>
<p>This module is tightly coupled to the ExtUtils::MakeMaker architecture.</p>
<p>You can submit new bugs/feature requests by using one of two bug trackers (below).</p>
<dl> 
<dt>CPAN Request Tracker</dt> 
<dd>You can submit bugs/feature requests via the web by going to &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=ExtUtils-Depends&gt; (requires PAUSE ID or Bitcard), or by sending an e-mail to &quot;bug-ExtUtils-Depends at rt.cpan.org&quot;.</dd> 
<dt>Gnome.org Bugtracker</dt> 
<dd>Report bugs/feature requests to 'perl-extutils-depends' (requires login) &lt;https://gitlab.gnome.org/GNOME/perl-extutils-depends/-/issues/&gt;</dd>
</dl>
<p>Patches that implement new features with test cases, and/or test cases that exercise existing bugs are always welcome.</p>
<p>The Gtk-Perl support forum is at &lt;https://discourse.gnome.org/tags/c/platform/language-bindings/11/perl&gt;</p> <h3>Source Code</h3>
<p>The source code to ExtUtils::Depends is available at the Gnome.org Git repo (&lt;https://gitlab.gnome.org/GNOME/perl-extutils-depends&gt;). Create your own copy of the Git repo with:</p>

<pre>  git clone git://git.gnome.org/perl-ExtUtils-Depends (Git protocol)
  git clone https://git.gnome.org/browse/perl-ExtUtils-Depends/ (HTTPS)
</pre> <h2>SEE ALSO</h2>
<p>ExtUtils::MakeMaker.</p> <h2>AUTHOR</h2>
<p>Paolo Molaro &lt;lupus at debian dot org&gt; wrote the original version for Gtk-Perl. muppet &lt;scott at asofyet dot org&gt; rewrote the innards for version 0.2, borrowing liberally from Paolo's code.</p> <h2>MAINTAINER</h2>
<p>The Gtk2 project, &lt;http://gtk2-perl.sf.net&gt;/&quot;gtk-perl-list at gnome dot org&quot;.</p> <h2>LICENSE</h2>
<p>This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
