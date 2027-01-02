---
title: "Dist::Metadata::Dist(3)"
name: "dist-metadata-dist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-metadata-dist/"
description: "Dist::Metadata::Dist – Base class for format-specific implementations"
---

<p>Dist::Metadata::Dist – Base class for format-specific implementations</p> <h2>VERSION</h2>
<p>version 0.927</p> <h2>SYNOPSIS</h2>
<pre><code>  # don't use this, use a subclass</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for different dist formats.</p>
<p>The following methods <b>must</b> be defined by subclasses:</p>
<ul> <li>&quot;file_content&quot;</li> <li>&quot;find_files&quot;</li>
</ul> <h2>METHODS</h2> <h3>new</h3>
<p>Simple constructor that subclasses can inherit. Ensures the presence of &quot;required_attribute&quot; if defined by the subclass.</p> <h3>default_file_spec</h3>
<p>Defaults to 'Native' in the base class which will let File::Spec determine the value.</p> <h3>determine_name_and_version</h3>
<p>Some dist formats may define a way to determine the name and version.</p> <h3>determine_packages</h3>
<pre>  $packages = $dist-&gt;determine_packages(@files);
</pre>
<p>Search the specified files (or all files if unspecified) for perl packages.</p>
<p>Extracts the files to a temporary directory if necessary and uses Module::Metadata to discover package names and versions.</p> <h3>extract_into</h3>
<pre>  $ddir = $dist-&gt;extract_into($dir);
  ($ddir, @dfiles) = $dist-&gt;extract_into($dir, @files);
</pre>
<p>Extracts the specified files (or all files if not specified) into the specified directory.</p>
<p>In list context this returns a list of the directory (which may be a subdirectory of the $dir passed in) and the files extracted (in native OS (on-disk) format).</p>
<p>In scalar context just the directory is returned.</p> <h3>file_content</h3>
<p>Returns the content for the specified file from the dist.</p>
<p>This <b>must</b> be defined by subclasses.</p> <h3>file_checksum</h3>
<pre>  $dist-&gt;file_checksum('lib/Mod/Name.pm', 'sha256');
</pre>
<p>Returns a checksum (hex digest) of the file content.</p>
<p>The Digest module is used to generate the checksums. The value specified should be one accepted by &quot;Digest-&gt;new&quot;. A small effort is made to translate simpler names like &quot;md5&quot; into &quot;MD5&quot; and &quot;sha1&quot; into &quot;SHA-1&quot; (which are the names Digest expects).</p>
<p>If the type of checksum is not specified &quot;md5&quot; will be used.</p> <h3>find_files</h3>
<p>Determine the files contained in the dist.</p>
<p>This is called from &quot;list_files&quot; and cached on the object.</p>
<p>This <b>must</b> be defined by subclasses.</p> <h3>file_spec</h3>
<p>Returns the OS name of the File::Spec module used for this format. This is mostly so subclasses can define a specific one (as &quot;default_file_spec&quot;) if necessary.</p>
<p>A &quot;file_spec&quot; attribute can be passed to the constructor to override the default.</p>
<p><b>NOTE</b>: This is used for the internal format of the dist. Tar archives, for example, are always in unix format. For operations outside of the dist, the format determined by File::Spec will always be used.</p> <h3>full_path</h3>
<pre>  $dist-&gt;full_path(&quot;lib/Mod.pm&quot;); # &quot;root-dir/lib/Mod.pm&quot;
</pre>
<p>Used internally to put the &quot;root&quot; directory back onto the file.</p> <h3>list_files</h3>
<p>Returns a list of the files in the dist starting at the dist root.</p>
<p>This calls &quot;find_files&quot; to get a listing of the contents of the dist, determines (and caches) the root directory (if any), caches and returns the list of files with the root dir stripped.</p>

<pre>  @files = $dist-&gt;list_files;
  # something like qw( README META.yml lib/Mod.pm )
</pre> <h3>name</h3>
<p>The dist name if it could be determined.</p> <h3>packages_from_directory</h3>
<pre>  $provides = $dist-&gt;packages_from_directory($dir, @files);
</pre>
<p>Determines the packages provided by the perl modules found in a directory. This is thin wrapper around &quot;package_versions_from_directory&quot; in Module::Metadata. It returns a hashref like &quot;provides&quot; in CPAN::Meta::Spec.</p>
<p><b>NOTE</b>: $dir must be a physical directory on the disk, therefore @files (if specified) must be in native OS format. This function is called internally from &quot;determine_packages&quot; (which calls physical_directory (which calls &quot;extract_into&quot;)) which manages these requirements.</p> <h3>parse_name_and_version</h3>
<pre>  ($name, $version) = $dist-&gt;parse_name_and_version($path);
</pre>
<p>Attempt to parse name and version from the provided string. This will work for dists named like &quot;Dist-Name-1.0&quot;.</p> <h3>path_class_dir</h3>
<p>Returns the class name used for Path::Class::Dir objects.</p> <h3>path_class_file</h3>
<p>Returns the class name used for Path::Class::File objects.</p> <h3>path_classify_dir</h3>
<p>This is a shortcut for returning an object representing the provided dir utilizing &quot;path_class_dir&quot; and &quot;file_spec&quot;.</p> <h3>path_classify_file</h3>
<p>This is a shortcut for returning an object representing the provided file utilizing &quot;path_class_file&quot; and &quot;file_spec&quot;.</p> <h3>perl_files</h3>
<p>Returns the subset of &quot;list_files&quot; that look like perl files. Currently returns anything matching &quot;/\.pm$/&quot;</p>
<p><b>TODO</b>: This should probably be customizable.</p> <h3>physical_directory</h3>
<pre>  $dir = $dist-&gt;physical_directory();
  ($dir, @dir_files) = $dist-&gt;physical_directory(@files);
</pre>
<p>Returns the path to a physical directory on the disk where the specified files (if any) can be found.</p>
<p>For in-memory formats this will make a temporary directory and write the specified files (or all files) into it.</p>
<p>The return value is the same as &quot;extract_into&quot;: In scalar context the path to the directory is returned. In list context the (possibly adjusted) paths to any specified files are appended to the return value.</p> <h3>remove_root_dir</h3>
<pre>  my ($dir, @rel) = $dm-&gt;remove_root_dir(@files);
</pre>
<p>If all the @files are beneath the same root directory (as is normally the case) this will strip the root directory off of each file and return a list of the root directory and the stripped files.</p>
<p>If there is no root directory the first element of the list will be &quot;undef&quot;.</p> <h3>required_attribute</h3>
<p>A single attribute that is required by the class. Subclasses can define this to make &quot;new&quot; &quot;croak&quot; if it isn't present.</p> <h3>root</h3>
<p>Returns the root directory of the dist (if there is one).</p> <h3>set_name_and_version</h3>
<p>This is a convenience method for setting the name and version if they haven't already been set. This is often called by &quot;determine_name_and_version&quot;.</p> <h3>version</h3>
<p>Returns the version if it could be determined from the dist.</p> <h2>SEE ALSO</h2>
<ul> <li>Dist::Metadata::Tar - for examining a tar file</li> <li>Dist::Metadata::Dir - for a directory already on the disk</li> <li>Dist::Metadata::Struct - for mocking up a dist with perl data structures</li>
</ul> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
