---
title: "Dist::Metadata(3)"
name: "dist-metadata"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-metadata/"
description: "Dist::Metadata – Information about a perl module distribution"
---

<p>Dist::Metadata – Information about a perl module distribution</p> <h2>VERSION</h2>
<p>version 0.927</p> <h2>SYNOPSIS</h2>
<pre><code>  my $dist = Dist::Metadata-&gt;new(file =&gt; $path_to_archive);
  my $description = sprintf "Dist %s (%s)", $dist-&gt;name, $dist-&gt;version;
  my $provides = $dist-&gt;package_versions;
  while( my ($package, $version) = each %$provides ){
    print "$description includes $package $version\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an easy interface for getting various metadata about a Perl module distribution.</p>
<p>It takes care of the common logic of:</p>
<ul> <li>reading a tar file (Archive::Tar)</li> <li>finding and reading the correct META file if the distribution contains one (CPAN::Meta)</li> <li>and determining some of the metadata if there is no META file (Module::Metadata, CPAN::DistnameInfo)</li>
</ul>
<p>This is mostly a wrapper around CPAN::Meta providing an easy interface to find and load the meta file from a <i>tar.gz</i> file. A dist can also be represented by a directory or merely a structure of data.</p>
<p>If the dist does not contain a meta file the module will attempt to determine some of that data from the dist.</p>
<p><b>NOTE</b>: This interface is still being defined. Please submit any suggestions or concerns.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  Dist::Metadata-&gt;new(file =&gt; $path);
</pre>
<p>A dist can be represented by a tar file, a directory, or a data structure.</p>
<p>The format will be determined by the presence of the following options (checked in this order):</p>
<ul> <li>&quot;struct&quot; - hash of data to build a mock dist; See Dist::Metadata::Struct.</li> <li>&quot;dir&quot; - path to the root directory of a dist</li> <li>&quot;file&quot; - the path to a <i>.tar.gz</i> file</li>
</ul>
<p>You can also slyly pass in your own object as a &quot;dist&quot; parameter in which case this module will just use that. This can be useful if you need to use your own subclass (perhaps while developing a new format).</p>
<p>Other options that can be specified:</p>
<ul> <li>&quot;name&quot; - dist name</li> <li>&quot;version&quot; - dist version</li> <li>&quot;determine_packages&quot; - boolean to indicate whether dist should be searched for packages if no META file is found. Defaults to true.</li> <li>&quot;include_inner_packages&quot; - When determining provided packages the default behavior is to only include packages that match the name of the file that defines them (like &quot;Foo::Bar&quot; matches &quot;*/Bar.pm&quot;). This way only modules that can be loaded (via &quot;use&quot; or &quot;require&quot;) will be returned (and &quot;inner&quot; packages will be ignored). This mimics the behavior of PAUSE. Set this to true to include any &quot;inner&quot; packages provided by the dist (that are not otherwise excluded by another mechanism (such as &quot;no_index&quot;)).</li>
</ul> <h3>dist</h3>
<p>Returns the dist object (subclass of Dist::Metadata::Dist).</p> <h3>default_metadata</h3>
<p>Returns a hashref of default values used to initialize a CPAN::Meta object when a META file is not found. Called from &quot;determine_metadata&quot;.</p> <h3>determine_metadata</h3>
<p>Examine the dist and try to determine metadata. Returns a hashref which can be passed to &quot;new&quot; in CPAN::Meta. This is used when the dist does not contain a META file.</p> <h3>determine_packages</h3>
<pre>  my $provides = $dm-&gt;determine_packages($meta);
</pre>
<p>Attempt to determine packages provided by the dist. This is used when the META file does not include a &quot;provides&quot; section and &quot;determine_packages&quot; is not set to false in the constructor.</p>
<p>If a CPAN::Meta object is not provided a default one will be used. Files contained in the dist and packages found therein will be checked against the meta object's &quot;no_index&quot; attribute (see &quot;should_index_file&quot; in CPAN::Meta and &quot;should_index_package&quot; in CPAN::Meta). By default this ignores any files found in <i>inc/</i>, <i>t/</i>, or <i>xt/</i> directories.</p> <h3>load_meta</h3>
<p>Loads the metadata from the &quot;dist&quot;.</p> <h3>meta</h3>
<p>Returns the CPAN::Meta instance in use.</p> <h3>meta_from_struct</h3>
<pre>  $meta = $dm-&gt;meta_from_struct(\%struct);
</pre>
<p>Passes the provided &quot;\%struct&quot; to &quot;create&quot; in CPAN::Meta and returns the result.</p> <h3>package_versions</h3>
<pre>  $pv = $dm-&gt;package_versions();
  # { 'Package::Name' =&gt; '1.0', 'Module::2' =&gt; '2.1' }
</pre>
<p>Returns a simplified version of &quot;provides&quot;: a hashref with package names as keys and versions as values.</p>
<p>This can also be called as a class method which will operate on a passed in hashref.</p>

<pre>  $pv = Dist::Metadata-&gt;package_versions(\%provides);
</pre> <h3>module_info</h3>
<p>Returns a hashref of meta data for each of the packages provided by this dist.</p>
<p>The hashref starts with the same data as &quot;provides&quot; but additional data can be added to the output by specifying options in a hashref:</p>
<dl> 
<dt>&quot;checksum&quot;</dt> 
<dd>Use the specified algorithm to compute a hex digest of the file. The type you specify will be the key in the returned hashref. You can use an arrayref to specify more than one type.  <pre>  $dm-&gt;module_info({checksum =&gt; ['sha256', 'md5']});
  # returns:
  {
    'Mod::Name' =&gt; {
      file    =&gt; 'lib/Mod/Name.pm',
      version =&gt; '0.1',
      md5     =&gt; '258e88dcbd3cd44d8e7ab43f6ecb6af0',
      sha256  =&gt; 'f22136124cd3e1d65a48487cecf310771b2fd1e83dc032e3d19724160ac0ff71',
    },
  }
    </pre> <p>See &quot;file_checksum&quot; in Dist::Metadata::Dist for more information.</p> </dd> 
<dt>&quot;provides&quot;</dt> 
<dd>The default is to start with the hashref returned from &quot;provides&quot; but you can pass in an alternate hashref using this key.</dd>
</dl>
<p>Other options may be added in the future.</p> <h2>INHERITED METHODS</h2>
<p>The following methods are available on this object and simply call the corresponding method on the CPAN::Meta object.</p>
<ul> <li> <br/> name</li> <li> <br/> provides</li> <li> <br/> version</li>
</ul> <h2>TODO</h2>
<ul> <li>More tests</li> <li>&quot;trust_meta&quot; option (to allow setting it to false)</li> <li>Guess main module from dist name if no packages can be found</li> <li>Determine abstract?</li> <li>Add change log info (CPAN::Changes)?</li> <li>Subclass as &quot;CPAN::Dist::Metadata&quot; just so that it has &quot;CPAN&quot; in the name?</li> <li>Use File::Find::Rule::Perl?</li>
</ul> <h2>SEE ALSO</h2> <h3>Dependencies</h3>
<ul> <li>CPAN::Meta</li> <li>Module::Metadata</li> <li>CPAN::DistnameInfo</li>
</ul> <h3>Related Modules</h3>
<ul> <li>MyCPAN::Indexer</li> <li>CPAN::ParseDistribution</li>
</ul> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Dist::Metadata
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<dl> 
<dt>•</dt> 
<dd>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://metacpan.org/release/Dist-Metadata&gt;</p> </dd>
</dl> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-dist-metadata at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Dist-Metadata&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>&lt;https://github.com/rwstauner/Dist-Metadata&gt;</p>

<pre>  git clone https://github.com/rwstauner/Dist-Metadata.git
</pre> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Jeffrey Ryan Thalhammer &lt;thaljef@cpan.org&gt;</li> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
