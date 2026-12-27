---
title: "Module::Metadata(3)"
name: "module-metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-metadata/"
description: "Module::Metadata – Gather package and POD information from perl module files"
---

<p>Module::Metadata – Gather package and POD information from perl module files</p> <h2>VERSION</h2>
<p>version 1.000038</p> <h2>SYNOPSIS</h2>
<pre><code>  use Module::Metadata;
  # information about a .pm file
  my $info = Module::Metadata-&gt;new_from_file( $file );
  my $version = $info-&gt;version;
  # CPAN META 'provides' field for .pm files in a directory
  my $provides = Module::Metadata-&gt;provides(
    dir =&gt; 'lib', version =&gt; 2
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a standard way to gather metadata about a .pm file through (mostly) static analysis and (some) code execution. When determining the version of a module, the $VERSION assignment is &quot;eval&quot;ed, as is traditional in the CPAN toolchain.</p> <h2>CLASS METHODS</h2> <h3>&quot;new_from_file($filename, collect_pod =&gt; 1, decode_pod =&gt; 1)&quot;</h3>
<p>Constructs a &quot;Module::Metadata&quot; object given the path to a file. Returns undef if the filename does not exist.</p>
<p>&quot;collect_pod&quot; is a optional boolean argument that determines whether POD data is collected and stored for reference. POD data is not collected by default. POD headings are always collected.</p>
<p>If the file begins by an UTF-8, UTF-16BE or UTF-16LE byte-order mark, then it is skipped before processing, and the content of the file is also decoded appropriately starting from perl 5.8.</p>
<p>Alternatively, if &quot;decode_pod&quot; is set, it will decode the collected pod sections according to the &quot;=encoding&quot; declaration.</p> <h3>&quot;new_from_handle($handle, $filename, collect_pod =&gt; 1, decode_pod =&gt; 1)&quot;</h3>
<p>This works just like &quot;new_from_file&quot;, except that a handle can be provided as the first argument.</p>
<p>Note that there is no validation to confirm that the handle is a handle or something that can act like one. Passing something that isn't a handle will cause a exception when trying to read from it. The &quot;filename&quot; argument is mandatory or undef will be returned.</p>
<p>You are responsible for setting the decoding layers on $handle if required.</p> <h3>&quot;new_from_module($module, collect_pod =&gt; 1, inc =&gt; \@dirs, decode_pod =&gt; 1)&quot;</h3>
<p>Constructs a &quot;Module::Metadata&quot; object given a module or package name. Returns undef if the module cannot be found.</p>
<p>In addition to accepting the &quot;collect_pod&quot; and &quot;decode_pod&quot; arguments as described above, this method accepts a &quot;inc&quot; argument which is a reference to an array of directories to search for the module. If none are given, the default is @INC.</p>
<p>If the file that contains the module begins by an UTF-8, UTF-16BE or UTF-16LE byte-order mark, then it is skipped before processing, and the content of the file is also decoded appropriately starting from perl 5.8.</p> <h3>&quot;find_module_by_name($module, \@dirs)&quot;</h3>
<p>Returns the path to a module given the module or package name. A list of directories can be passed in as an optional parameter, otherwise @INC is searched.</p>
<p>Can be called as either an object or a class method.</p> <h3>&quot;find_module_dir_by_name($module, \@dirs)&quot;</h3>
<p>Returns the entry in @dirs (or @INC by default) that contains the module $module. A list of directories can be passed in as an optional parameter, otherwise @INC is searched.</p>
<p>Can be called as either an object or a class method.</p> <h3>provides( %options )</h3>
<p>This is a convenience wrapper around &quot;package_versions_from_directory&quot; to generate a CPAN META &quot;provides&quot; data structure. It takes key/value pairs. Valid option keys include:</p>
<dl> 
<dt>version <b>(required)</b></dt> 
<dd>Specifies which version of the CPAN::Meta::Spec should be used as the format of the &quot;provides&quot; output. Currently only '1.4' and '2' are supported (and their format is identical). This may change in the future as the definition of &quot;provides&quot; changes. <p>The &quot;version&quot; option is required. If it is omitted or if an unsupported version is given, then &quot;provides&quot; will throw an error.</p> </dd> 
<dt>dir</dt> 
<dd>Directory to search recursively for <i>.pm</i> files. May not be specified with &quot;files&quot;.</dd> 
<dt>files</dt> 
<dd>Array reference of files to examine. May not be specified with &quot;dir&quot;.</dd> 
<dt>prefix</dt> 
<dd>String to prepend to the &quot;file&quot; field of the resulting output. This defaults to <i>lib</i>, which is the common case for most CPAN distributions with their <i>.pm</i> files in <i>lib</i>. This option ensures the META information has the correct relative path even when the &quot;dir&quot; or &quot;files&quot; arguments are absolute or have relative paths from a location other than the distribution root.</dd>
</dl>
<p>For example, given &quot;dir&quot; of 'lib' and &quot;prefix&quot; of 'lib', the return value is a hashref of the form:</p>

<pre>  {
    'Package::Name' =&gt; {
      version =&gt; '0.123',
      file =&gt; 'lib/Package/Name.pm'
    },
    'OtherPackage::Name' =&gt; ...
  }
</pre> <h3>&quot;package_versions_from_directory($dir, \@files?)&quot;</h3>
<p>Scans $dir for .pm files (unless @files is given, in which case looks for those files in $dir - and reads each file for packages and versions, returning a hashref of the form:</p>

<pre>  {
    'Package::Name' =&gt; {
      version =&gt; '0.123',
      file =&gt; 'Package/Name.pm'
    },
    'OtherPackage::Name' =&gt; ...
  }
</pre>
<p>The &quot;DB&quot; and &quot;main&quot; packages are always omitted, as are any &quot;private&quot; packages that have leading underscores in the namespace (e.g. &quot;Foo::_private&quot;)</p>
<p>Note that the file path is relative to $dir if that is specified. This <b>must not</b> be used directly for CPAN META &quot;provides&quot;. See the &quot;provides&quot; method instead.</p> <h3>&quot;log_info (internal)&quot;</h3>
<p>Used internally to perform logging; imported from Log::Contextual if Log::Contextual has already been loaded, otherwise simply calls warn.</p> <h2>OBJECT METHODS</h2> <h3>name()</h3>
<p>Returns the name of the package represented by this module. If there is more than one package, it makes a best guess based on the filename. If it's a script (i.e. not a *.pm) the package name is 'main'.</p> <h3>version($package)</h3>
<p>Returns the version as defined by the $VERSION variable for the package as returned by the &quot;name&quot; method if no arguments are given. If given the name of a package it will attempt to return the version of that package if it is specified in the file.</p> <h3>filename()</h3>
<p>Returns the absolute path to the file. Note that this file may not actually exist on disk yet, e.g. if the module was read from an in-memory filehandle.</p> <h3>packages_inside()</h3>
<p>Returns a list of packages. Note: this is a raw list of packages discovered (or assumed, in the case of &quot;main&quot;). It is not filtered for &quot;DB&quot;, &quot;main&quot; or private packages the way the &quot;provides&quot; method does. Invalid package names are not returned, for example &quot;Foo:Bar&quot;. Strange but valid package names are returned, for example &quot;Foo::Bar::&quot;, and are left up to the caller on how to handle.</p> <h3>pod_inside()</h3>
<p>Returns a list of POD sections.</p> <h3>contains_pod()</h3>
<p>Returns true if there is any POD in the file.</p> <h3>pod($section)</h3>
<p>Returns the POD data in the given section.</p> <h3>is_indexable($package) or is_indexable()</h3>
<p>Available since version 1.000020.</p>
<p>Returns a boolean indicating whether the package (if provided) or any package (otherwise) is eligible for indexing by PAUSE, the Perl Authors Upload Server. Note This only checks for valid &quot;package&quot; declarations, and does not take any ownership information into account.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Module-Metadata&gt; (or bug-Module-Metadata@rt.cpan.org &lt;mailto:bug-Module-Metadata@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/cpan-workers.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#toolchain&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#toolchain&gt;.</p> <h2>AUTHOR</h2>
<p>Original code from Module::Build::ModuleInfo by Ken Williams &lt;kwilliams@cpan.org&gt;, Randy W. Sims &lt;RandyS@ThePierianSpring.org&gt;</p>
<p>Released as Module::Metadata by Matt S Trout (mst) &lt;mst@shadowcat.co.uk&gt; with assistance from David Golden (xdg) &lt;dagolden@cpan.org&gt;.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Vincent Pit &lt;perl@profvince.com&gt;</li> <li>Matt S Trout &lt;mst@shadowcat.co.uk&gt;</li> <li>Chris Nehren &lt;apeiron@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Craig A. Berry &lt;cberry@cpan.org&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>tokuhirom &lt;tokuhirom@gmail.com&gt;</li> <li>Chris 'BinGOs' Williams &lt;chris@bingosnet.co.uk&gt;</li> <li>David Mitchell &lt;davem@iabyn.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Edward Zborowski &lt;ed@rubensteintech.com&gt;</li> <li>Gareth Harper &lt;gareth@broadbean.com&gt;</li> <li>James Raspass &lt;jraspass@gmail.com&gt;</li> <li>Jerry D. Hedden &lt;jdhedden@cpan.org&gt;</li> <li>Josh Jore &lt;jjore@cpan.org&gt;</li> <li>Kent Fredric &lt;kentnl@cpan.org&gt;</li> <li>Leon Timmermans &lt;fawaka@gmail.com&gt;</li> <li>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</li> <li>Steve Hay &lt;steve.m.hay@googlemail.com&gt;</li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Original code Copyright (c) 2001-2011 Ken Williams. Additional code Copyright (c) 2010-2011 Matt Trout and David Golden. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
