---
title: "CPANPLUS::Module(3)"
name: "cpanplus-module"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-module/"
description: "CPANPLUS::Module – CPAN module objects for CPANPLUS"
---

<p>CPANPLUS::Module – CPAN module objects for CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    ### get a module object from the CPANPLUS::Backend object
    my $mod = $cb-&gt;module_tree('Some::Module');
    ### accessors
    $mod-&gt;version;
    $mod-&gt;package;
    ### methods
    $mod-&gt;fetch;
    $mod-&gt;extract;
    $mod-&gt;install;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CPANPLUS::Module&quot; creates objects from the information in the source files. These can then be used to query and perform actions on, like fetching or installing.</p>
<p>These objects should only be created internally. For &quot;fake&quot; objects, there's the &quot;CPANPLUS::Module::Fake&quot; class. To obtain a module object consult the &quot;CPANPLUS::Backend&quot; documentation.</p> <h2>CLASS METHODS</h2> <h3>accessors ()</h3>
<p>Returns a list of all accessor methods to the object</p> <h2>ACCESSORS</h2>
<p>An objects of this class has the following accessors:</p>
<dl> 
<dt>name</dt> 
<dd>Name of the module.</dd> 
<dt>module</dt> 
<dd>Name of the module.</dd> 
<dt>version</dt> 
<dd>Version of the module. Defaults to '0.0' if none was provided.</dd> 
<dt>path</dt> 
<dd>Extended path on the mirror.</dd> 
<dt>comment</dt> 
<dd>Any comment about the module -- largely unused.</dd> 
<dt>package</dt> 
<dd>The name of the package.</dd> 
<dt>description</dt> 
<dd>Description of the module -- only registered modules have this.</dd> 
<dt>dslip</dt> 
<dd>The five character dslip string, that represents meta-data of the module -- again, only registered modules have this.</dd> 
<dt>status</dt> 
<dd>The &quot;CPANPLUS::Module::Status&quot; object associated with this object. (see below).</dd> 
<dt>author</dt> 
<dd>The &quot;CPANPLUS::Module::Author&quot; object associated with this object.</dd> 
<dt>parent</dt> 
<dd>The &quot;CPANPLUS::Internals&quot; object that spawned this module object.</dd>
</dl> <h2>STATUS ACCESSORS</h2>
<p>&quot;CPANPLUS&quot; caches a lot of results from method calls and saves data it collected along the road for later reuse.</p>
<p>&quot;CPANPLUS&quot; uses this internally, but it is also available for the end user. You can get a status object by calling:</p>

<pre>    $modobj-&gt;status
</pre>
<p>You can then query the object as follows:</p>
<dl> 
<dt>installer_type</dt> 
<dd>The installer type used for this distribution. Will be one of 'makemaker' or 'build'. This determines whether &quot;CPANPLUS::Dist::MM&quot; or &quot;CPANPLUS::Dist::Build&quot; will be used to build this distribution.</dd> 
<dt>dist_cpan</dt> 
<dd>The dist object used to do the CPAN-side of the installation. Either a &quot;CPANPLUS::Dist::MM&quot; or &quot;CPANPLUS::Dist::Build&quot; object.</dd> 
<dt>dist</dt> 
<dd>The custom dist object used to do the operating specific side of the installation, if you've chosen to use this. For example, if you've chosen to install using the &quot;ports&quot; format, this may be a &quot;CPANPLUS::Dist::Ports&quot; object. <p>Undefined if you didn't specify a separate format to install through.</p> </dd> 
<dt>prereqs | requires</dt> 
<dd>A hashref of prereqs this distribution was found to have. Will look something like this:  <pre>    { Carp  =&gt; 0.01, strict =&gt; 0 }
    </pre> <p>Might be undefined if the distribution didn't have any prerequisites.</p> </dd> 
<dt>configure_requires</dt> 
<dd>Like prereqs, but these are necessary to be installed before the build process can even begin.</dd> 
<dt>signature</dt> 
<dd>Flag indicating, if a signature check was done, whether it was OK or not.</dd> 
<dt>extract</dt> 
<dd>The directory this distribution was extracted to.</dd> 
<dt>fetch</dt> 
<dd>The location this distribution was fetched to.</dd> 
<dt>readme</dt> 
<dd>The text of this distributions README file.</dd> 
<dt>uninstall</dt> 
<dd>Flag indicating if an uninstall call was done successfully.</dd> 
<dt>created</dt> 
<dd>Flag indicating if the &quot;create&quot; call to your dist object was done successfully.</dd> 
<dt>installed</dt> 
<dd>Flag indicating if the &quot;install&quot; call to your dist object was done successfully.</dd> 
<dt>checksums</dt> 
<dd>The location of this distributions CHECKSUMS file.</dd> 
<dt>checksum_ok</dt> 
<dd>Flag indicating if the checksums check was done successfully.</dd> 
<dt>checksum_value</dt> 
<dd>The checksum value this distribution is expected to have</dd>
</dl> <h2>METHODS</h2> <h3>$self = CPANPLUS::Module-&gt;new( OPTIONS )</h3>
<p>This method returns a &quot;CPANPLUS::Module&quot; object. Normal users should never call this method directly, but instead use the &quot;CPANPLUS::Backend&quot; to obtain module objects.</p>
<p>This example illustrates a new() call with all required arguments:</p>

<pre>        CPANPLUS::Module-&gt;new(
            module  =&gt; 'Foo',
            path    =&gt; 'authors/id/A/AA/AAA',
            package =&gt; 'Foo-1.0.tgz',
            author  =&gt; $author_object,
            _id     =&gt; INTERNALS_OBJECT_ID,
        );
</pre>
<p>Every accessor is also a valid option to pass to &quot;new&quot;.</p>
<p>Returns a module object on success and false on failure.</p> <h3>$mod-&gt;package_name( [$package_string] )</h3>
<p>Returns the name of the package a module is in. For &quot;Acme::Bleach&quot; that might be &quot;Acme-Bleach&quot;.</p> <h3>$mod-&gt;package_version( [$package_string] )</h3>
<p>Returns the version of the package a module is in. For a module in the package &quot;Acme-Bleach-1.1.tar.gz&quot; this would be 1.1.</p> <h3>$mod-&gt;package_extension( [$package_string] )</h3>
<p>Returns the suffix added by the compression method of a package a certain module is in. For a module in &quot;Acme-Bleach-1.1.tar.gz&quot;, this would be &quot;tar.gz&quot;.</p> <h3>$mod-&gt;package_is_perl_core</h3>
<p>Returns a boolean indicating of the package a particular module is in, is actually a core perl distribution.</p> <h3>$mod-&gt;module_is_supplied_with_perl_core( [version =&gt; $]] )</h3>
<p>Returns a boolean indicating whether &quot;ANY VERSION&quot; of this module was supplied with the current running perl's core package.</p> <h3>$mod-&gt;is_bundle</h3>
<p>Returns a boolean indicating if the module you are looking at, is actually a bundle. Bundles are identified as modules whose name starts with &quot;Bundle::&quot;.</p> <h3>$mod-&gt;is_autobundle;</h3>
<p>Returns a boolean indicating if the module you are looking at, is actually an autobundle as generated by &quot;$cb-&gt;autobundle&quot;.</p> <h3>$mod-&gt;is_third_party</h3>
<p>Returns a boolean indicating whether the package is a known third-party module (i.e. it's not provided by the standard Perl distribution and is not available on the CPAN, but on a third party software provider). See Module::ThirdParty for more details.</p> <h3>$mod-&gt;third_party_information</h3>
<p>Returns a reference to a hash with more information about a third-party module. See the documentation about module_information() in Module::ThirdParty for more details.</p> <h3>$clone = $self-&gt;clone</h3>
<p>Clones the current module object for tinkering with. It will have a clean &quot;CPANPLUS::Module::Status&quot; object, as well as a fake &quot;CPANPLUS::Module::Author&quot; object.</p> <h3>$where = $self-&gt;fetch</h3>
<p>Fetches the module from a CPAN mirror. Look at <b>CPANPLUS::Internals::Fetch::_fetch()</b> for details on the options you can pass.</p> <h3>$path = $self-&gt;extract</h3>
<p>Extracts the fetched module. Look at <b>CPANPLUS::Internals::Extract::_extract()</b> for details on the options you can pass.</p> <h3>$type = $self-&gt;get_installer_type([prefer_makefile =&gt; BOOL])</h3>
<p>Gets the installer type for this module. This may either be &quot;build&quot; or &quot;makemaker&quot;. If &quot;Module::Build&quot; is unavailable or no installer type is available, it will fall back to &quot;makemaker&quot;. If both are available, it will pick the one indicated by your config, or by the &quot;prefer_makefile&quot; option you can pass to this function.</p>
<p>Returns the installer type on success, and false on error.</p> <h3>$dist = $self-&gt;dist([target =&gt; 'prepare|create', format =&gt; DISTRIBUTION_TYPE, args =&gt; {key =&gt; val}]);</h3>
<p>Create a distribution object, ready to be installed. Distribution type defaults to your config settings</p>
<p>The optional &quot;args&quot; hashref is passed on to the specific distribution types' &quot;create&quot; method after being dereferenced.</p>
<p>Returns a distribution object on success, false on failure.</p>
<p>See &quot;CPANPLUS::Dist&quot; for details.</p> <h3>$bool = $mod-&gt;prepare( )</h3>
<p>Convenience method around install() that prepares a module without actually building it. This is equivalent to invoking &quot;install&quot; with &quot;target&quot; set to &quot;prepare&quot;</p>
<p>Returns true on success, false on failure.</p> <h3>$bool = $mod-&gt;create( )</h3>
<p>Convenience method around install() that creates a module. This is equivalent to invoking &quot;install&quot; with &quot;target&quot; set to &quot;create&quot;</p>
<p>Returns true on success, false on failure.</p> <h3>$bool = $mod-&gt;test( )</h3>
<p>Convenience wrapper around install() that tests a module, without installing it. It's the equivalent to invoking install() with &quot;target&quot; set to &quot;create&quot; and &quot;skiptest&quot; set to 0.</p>
<p>Returns true on success, false on failure.</p> <h3>$bool = $self-&gt;install([ target =&gt; 'init|prepare|create|install', format =&gt; FORMAT_TYPE, extractdir =&gt; DIRECTORY, fetchdir =&gt; DIRECTORY, prefer_bin =&gt; BOOL, force =&gt; BOOL, verbose =&gt; BOOL, ..... ]);</h3>
<p>Installs the current module. This includes fetching it and extracting it, if this hasn't been done yet, as well as creating a distribution object for it.</p>
<p>This means you can pass it more arguments than described above, which will be passed on to the relevant methods as they are called.</p>
<p>See &quot;CPANPLUS::Internals::Fetch&quot;, &quot;CPANPLUS::Internals::Extract&quot; and &quot;CPANPLUS::Dist&quot; for details.</p>
<p>Returns true on success, false on failure.</p> <h3>@list = $self-&gt;<b>bundle_modules()</b></h3>
<p>Returns a list of module objects the Bundle specifies.</p>
<p>This requires you to have extracted the bundle already, using the extract() method.</p>
<p>Returns false on error.</p> <h3>$text = $self-&gt;readme</h3>
<p>Fetches the readme belonging to this module and stores it under &quot;$obj-&gt;status-&gt;readme&quot;. Returns the readme as a string on success and returns false on failure.</p> <h3>$version = $self-&gt;<b>installed_version()</b></h3>
<p>Returns the currently installed version of this module, if any.</p> <h3>$where = $self-&gt;<b>installed_file()</b></h3>
<p>Returns the location of the currently installed file of this module, if any.</p> <h3>$dir = $self-&gt;<b>installed_dir()</b></h3>
<p>Returns the directory (or more accurately, the @INC handle) from which this module was loaded, if any.</p> <h3>$bool = $self-&gt;is_uptodate([version =&gt; VERSION_NUMBER])</h3>
<p>Returns a boolean indicating if this module is uptodate or not.</p> <h3>$href = $self-&gt;<b>details()</b></h3>
<p>Returns a hashref with key/value pairs offering more information about a particular module. For example, for &quot;Time::HiRes&quot; it might look like this:</p>

<pre>    Author                  Jarkko Hietaniemi (jhi@iki.fi)
    Description             High resolution time, sleep, and alarm
    Development Stage       Released
    Installed File          /usr/local/perl/lib/Time/Hires.pm
    Interface Style         plain Functions, no references used
    Language Used           C and perl, a C compiler will be needed
    Package                 Time-HiRes-1.65.tar.gz
    Public License          Unknown
    Support Level           Developer
    Version Installed       1.52
    Version on CPAN         1.65
</pre> <h3>@list = $self-&gt;<b>contains()</b></h3>
<p>Returns a list of module objects that represent the modules also present in the package of this module.</p>
<p>For example, for &quot;Archive::Tar&quot; this might return:</p>

<pre>    Archive::Tar
    Archive::Tar::Constant
    Archive::Tar::File
</pre> <h3>@list_of_hrefs = $self-&gt;<b>fetch_report()</b></h3>
<p>This function queries the CPAN testers database at <i>http://testers.cpan.org/</i> for test results of specified module objects, module names or distributions.</p>
<p>Look at <b>CPANPLUS::Internals::Report::_query_report()</b> for details on the options you can pass and the return value to expect.</p> <h3>$bool = $self-&gt;uninstall([type =&gt; [all|man|prog])</h3>
<p>This function uninstalls the specified module object.</p>
<p>You can install 2 types of files, either &quot;man&quot; pages or &quot;prog&quot;ram files. Alternately you can specify &quot;all&quot; to uninstall both (which is the default).</p>
<p>Returns true on success and false on failure.</p>
<p>Do note that this does an uninstall via the so-called &quot;.packlist&quot;, so if you used a module installer like say, &quot;ports&quot; or &quot;apt&quot;, you should not use this, but use your package manager instead.</p> <h3>@modobj = $self-&gt;<b>distributions()</b></h3>
<p>Returns a list of module objects representing all releases for this module on success, false on failure.</p> <h3>@list = $self-&gt;files ()</h3>
<p>Returns a list of files used by this module, if it is installed.</p> <h3>@list = $self-&gt;directory_tree ()</h3>
<p>Returns a list of directories used by this module.</p> <h3>@list = $self-&gt;packlist ()</h3>
<p>Returns the &quot;ExtUtils::Packlist&quot; object for this module.</p> <h3>@list = $self-&gt;validate ()</h3>
<p>Returns a list of files that are missing for this modules, but are present in the .packlist file.</p> <h3>$bool = $self-&gt;add_to_includepath;</h3>
<p>Adds the current modules path to @INC and $PERL5LIB. This allows you to add the module from its build dir to your path.</p>
<p>It also adds the current modules &quot;bin&quot; and/or &quot;script&quot; paths to the PATH.</p>
<p>You can reset $PATH, @INC and $PERL5LIB to their original state when you started the program, by calling:</p>

<pre>    $self-&gt;parent-&gt;flush('lib');
</pre> <h3>$path = $self-&gt;<b>best_path_to_module_build()</b>;</h3>
<p><b>OBSOLETE</b></p>
<p>If a newer version of Module::Build is found in your path, it will return this &quot;special&quot; path. If the newest version of &quot;Module::Build&quot; is found in your regular @INC, the method will return false. This indicates you do not need to add a special directory to your @INC.</p>
<p>Note that this is only relevant if you're building your own &quot;CPANPLUS::Dist::*&quot; plugin -- the built-in dist types already have this taken care of.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
