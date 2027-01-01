---
title: "CPANPLUS::Backend(3)"
name: "cpanplus-backend"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-backend/"
description: "CPANPLUS::Backend – programmer's interface to CPANPLUS"
---

<p>CPANPLUS::Backend – programmer's interface to CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    my $cb      = CPANPLUS::Backend-&gt;new;
    my $conf    = $cb-&gt;configure_object;
    my $author  = $cb-&gt;author_tree('KANE');
    my $mod     = $cb-&gt;module_tree('Some::Module');
    my $mod     = $cb-&gt;parse_module( module =&gt; 'Some::Module' );
    my @objs    = $cb-&gt;search(  type    =&gt; TYPE,
                                allow   =&gt; [...] );
    $cb-&gt;flush('all');
    $cb-&gt;reload_indices;
    $cb-&gt;local_mirror;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the programmer's interface to the &quot;CPANPLUS&quot; libraries.</p> <h2>ENVIRONMENT</h2>
<p>When &quot;CPANPLUS::Backend&quot; is loaded, which is necessary for just about every &lt;CPANPLUS&gt; operation, the environment variable &quot;PERL5_CPANPLUS_IS_RUNNING&quot; is set to the current process id.</p>
<p>Additionally, the environment variable &quot;PERL5_CPANPLUS_IS_VERSION&quot; will be set to the version of &quot;CPANPLUS::Backend&quot;.</p>
<p>This information might be useful somehow to spawned processes.</p> <h2>METHODS</h2> <h3>$cb = CPANPLUS::Backend-&gt;new( [CONFIGURE_OBJ] )</h3>
<p>This method returns a new &quot;CPANPLUS::Backend&quot; object. This also initialises the config corresponding to this object. You have two choices in this:</p>
<dl> 
<dt>Provide a valid &quot;CPANPLUS::Configure&quot; object</dt> 
<dd>This will be used verbatim.</dd> 
<dt>No arguments</dt> 
<dd>Your default config will be loaded and used.</dd>
</dl>
<p>New will return a &quot;CPANPLUS::Backend&quot; object on success and die on failure.</p> <h3>$href = $cb-&gt;module_tree( [@modules_names_list] )</h3>
<p>Returns a reference to the CPANPLUS module tree.</p>
<p>If you give it any arguments, they will be treated as module names and &quot;module_tree&quot; will try to look up these module names and return the corresponding module objects instead.</p>
<p>See CPANPLUS::Module for the operations you can perform on a module object.</p> <h3>$href = $cb-&gt;author_tree( [@author_names_list] )</h3>
<p>Returns a reference to the CPANPLUS author tree.</p>
<p>If you give it any arguments, they will be treated as author names and &quot;author_tree&quot; will try to look up these author names and return the corresponding author objects instead.</p>
<p>See CPANPLUS::Module::Author for the operations you can perform on an author object.</p> <h3>$conf = $cb-&gt;configure_object;</h3>
<p>Returns a copy of the &quot;CPANPLUS::Configure&quot; object.</p>
<p>See CPANPLUS::Configure for operations you can perform on a configure object.</p> <h3>$su = $cb-&gt;selfupdate_object;</h3>
<p>Returns a copy of the &quot;CPANPLUS::Selfupdate&quot; object.</p>
<p>See the CPANPLUS::Selfupdate manpage for the operations you can perform on the selfupdate object.</p> <h3>@mods = $cb-&gt;search( type =&gt; TYPE, allow =&gt; AREF, [data =&gt; AREF, verbose =&gt; BOOL] )</h3>
<p>&quot;search&quot; enables you to search for either module or author objects, based on their data. The &quot;type&quot; you can specify is any of the accessors specified in &quot;CPANPLUS::Module::Author&quot; or &quot;CPANPLUS::Module&quot;. &quot;search&quot; will determine by the &quot;type&quot; you specified whether to search by author object or module object.</p>
<p>You have to specify an array reference of regular expressions or strings to match against. The rules used for this array ref are the same as in &quot;Params::Check&quot;, so read that manpage for details.</p>
<p>The search is an &quot;or&quot; search, meaning that if &quot;any&quot; of the criteria match, the search is considered to be successful.</p>
<p>You can specify the result of a previous search as &quot;data&quot; to limit the new search to these module or author objects, rather than the entire module or author tree. This is how you do &quot;and&quot; searches.</p>
<p>Returns a list of module or author objects on success and false on failure.</p>
<p>See CPANPLUS::Module for the operations you can perform on a module object. See CPANPLUS::Module::Author for the operations you can perform on an author object.</p> <h3>$backend_rv = $cb-&gt;fetch( modules =&gt; \@mods )</h3>
<p>Fetches a list of modules. @mods can be a list of distribution names, module names or module objects--basically anything that parse_module can understand.</p>
<p>See the equivalent method in &quot;CPANPLUS::Module&quot; for details on other options you can pass.</p>
<p>Since this is a multi-module method call, the return value is implemented as a &quot;CPANPLUS::Backend::RV&quot; object. Please consult that module's documentation on how to interpret the return value.</p> <h3>$backend_rv = $cb-&gt;extract( modules =&gt; \@mods )</h3>
<p>Extracts a list of modules. @mods can be a list of distribution names, module names or module objects--basically anything that parse_module can understand.</p>
<p>See the equivalent method in &quot;CPANPLUS::Module&quot; for details on other options you can pass.</p>
<p>Since this is a multi-module method call, the return value is implemented as a &quot;CPANPLUS::Backend::RV&quot; object. Please consult that module's documentation on how to interpret the return value.</p> <h3>$backend_rv = $cb-&gt;install( modules =&gt; \@mods )</h3>
<p>Installs a list of modules. @mods can be a list of distribution names, module names or module objects--basically anything that parse_module can understand.</p>
<p>See the equivalent method in &quot;CPANPLUS::Module&quot; for details on other options you can pass.</p>
<p>Since this is a multi-module method call, the return value is implemented as a &quot;CPANPLUS::Backend::RV&quot; object. Please consult that module's documentation on how to interpret the return value.</p> <h3>$backend_rv = $cb-&gt;readme( modules =&gt; \@mods )</h3>
<p>Fetches the readme for a list of modules. @mods can be a list of distribution names, module names or module objects--basically anything that parse_module can understand.</p>
<p>See the equivalent method in &quot;CPANPLUS::Module&quot; for details on other options you can pass.</p>
<p>Since this is a multi-module method call, the return value is implemented as a &quot;CPANPLUS::Backend::RV&quot; object. Please consult that module's documentation on how to interpret the return value.</p> <h3>$backend_rv = $cb-&gt;files( modules =&gt; \@mods )</h3>
<p>Returns a list of files used by these modules if they are installed. @mods can be a list of distribution names, module names or module objects--basically anything that parse_module can understand.</p>
<p>See the equivalent method in &quot;CPANPLUS::Module&quot; for details on other options you can pass.</p>
<p>Since this is a multi-module method call, the return value is implemented as a &quot;CPANPLUS::Backend::RV&quot; object. Please consult that module's documentation on how to interpret the return value.</p> <h3>$backend_rv = $cb-&gt;distributions( modules =&gt; \@mods )</h3>
<p>Returns a list of module objects representing all releases for this module on success. @mods can be a list of distribution names, module names or module objects, basically anything that parse_module can understand.</p>
<p>See the equivalent method in &quot;CPANPLUS::Module&quot; for details on other options you can pass.</p>
<p>Since this is a multi-module method call, the return value is implemented as a &quot;CPANPLUS::Backend::RV&quot; object. Please consult that module's documentation on how to interpret the return value.</p> <h3>$mod_obj = $cb-&gt;parse_module( module =&gt; $modname|$distname|$modobj|URI|PATH )</h3>
<p>&quot;parse_module&quot; tries to find a &quot;CPANPLUS::Module&quot; object that matches your query. Here's a list of examples you could give to &quot;parse_module&quot;;</p>
<dl> 
<dt>Text::Bastardize</dt> 
 
<dt>Text-Bastardize</dt> 
 
<dt>Text/Bastardize.pm</dt> 
 
<dt>Text-Bastardize-1.06</dt> 
 
<dt>AYRNIEU/Text-Bastardize</dt> 
 
<dt>AYRNIEU/Text-Bastardize-1.06</dt> 
 
<dt>AYRNIEU/Text-Bastardize-1.06.tar.gz</dt> 
 
<dt>http://example.com/Text-Bastardize-1.06.tar.gz</dt> 
 
<dt>file:///tmp/Text-Bastardize-1.06.tar.gz</dt> 
 
<dt>/tmp/Text-Bastardize-1.06</dt> 
 
<dt>./Text-Bastardize-1.06</dt> 
 
<dt>.</dt> 

</dl>
<p>These items would all come up with a &quot;CPANPLUS::Module&quot; object for &quot;Text::Bastardize&quot;. The ones marked explicitly as being version 1.06 would give back a &quot;CPANPLUS::Module&quot; object of that version. Even if the version on CPAN is currently higher.</p>
<p>The last three are examples of PATH resolution. In the first, we supply an absolute path to the unwrapped distribution. In the second the distribution is relative to the current working directory. In the third, we will use the current working directory.</p>
<p>If &quot;parse_module&quot; is unable to actually find the module you are looking for in its module tree, but you supplied it with an author, module and version part in a distribution name or URI, it will create a fake &quot;CPANPLUS::Module&quot; object for you, that you can use just like the real thing.</p>
<p>See CPANPLUS::Module for the operations you can perform on a module object.</p>
<p>If even this fancy guessing doesn't enable &quot;parse_module&quot; to create a fake module object for you to use, it will warn about an error and return false.</p> <h3>$bool = $cb-&gt;reload_indices( [update_source =&gt; BOOL, verbose =&gt; BOOL] );</h3>
<p>This method reloads the source files.</p>
<p>If &quot;update_source&quot; is set to true, this will fetch new source files from your CPAN mirror. Otherwise, &quot;reload_indices&quot; will do its usual cache checking and only update them if they are out of date.</p>
<p>By default, &quot;update_source&quot; will be false.</p>
<p>The verbose setting defaults to what you have specified in your config file.</p>
<p>Returns true on success and false on failure.</p> <h3>$bool = $cb-&gt;flush(CACHE_NAME)</h3>
<p>This method allows flushing of caches. There are several things which can be flushed:</p>
<ul> <li>&quot;methods&quot; <p>The return status of methods which have been attempted, such as different ways of fetching files. It is recommended that automatic flushing be used instead.</p> </li> <li>&quot;hosts&quot; <p>The return status of URIs which have been attempted, such as different hosts of fetching files. It is recommended that automatic flushing be used instead.</p> </li> <li>&quot;modules&quot; <p>Information about modules such as prerequisites and whether installation succeeded, failed, or was not attempted.</p> </li> <li>&quot;lib&quot; <p>This resets PERL5LIB, which is changed to ensure that while installing modules they are in our @INC.</p> </li> <li>&quot;load&quot; <p>This resets the cache of modules we've attempted to load, but failed. This enables you to load them again after a failed load, if they somehow have become available.</p> </li> <li>&quot;all&quot; <p>Flush all of the aforementioned caches.</p> </li>
</ul>
<p>Returns true on success and false on failure.</p> <h3>@mods = $cb-&gt;<b>installed()</b></h3>
<p>Returns a list of module objects of all your installed modules. If an error occurs, it will return false.</p>
<p>See CPANPLUS::Module for the operations you can perform on a module object.</p> <h3>$bool = $cb-&gt;local_mirror([path =&gt; '/dir/to/save/to', index_files =&gt; BOOL, force =&gt; BOOL, verbose =&gt; BOOL] )</h3>
<p>Creates a local mirror of CPAN, of only the most recent sources in a location you specify. If you set this location equal to a custom host in your &quot;CPANPLUS::Config&quot; you can use your local mirror to install from.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>path</dt> 
<dd>The location where to create the local mirror.</dd> 
<dt>index_files</dt> 
<dd>Enable/disable fetching of index files. You can disable fetching of the index files if you don't plan to use the local mirror as your primary site, or if you'd like up-to-date index files be fetched from elsewhere. <p>Defaults to true.</p> </dd> 
<dt>force</dt> 
<dd>Forces refetching of packages, even if they are there already. <p>Defaults to whatever setting you have in your &quot;CPANPLUS::Config&quot;.</p> </dd> 
<dt>verbose</dt> 
<dd>Prints more messages about what its doing. <p>Defaults to whatever setting you have in your &quot;CPANPLUS::Config&quot;.</p> </dd>
</dl>
<p>Returns true on success and false on error.</p> <h3>$file = $cb-&gt;autobundle([path =&gt; OUTPUT_PATH, force =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>Writes out a snapshot of your current installation in &quot;CPAN&quot; bundle style. This can then be used to install the same modules for a different or on a different machine by issuing the following commands:</p>

<pre>    ### using the default shell:
    CPAN Terminal&gt; i file://path/to/Snapshot_XXYY.pm
    ### using the API
    $modobj = $cb-&gt;parse_module( module =&gt; 'file://path/to/Snapshot_XXYY.pm' );
    $modobj-&gt;install;
</pre>
<p>It will, by default, write to an 'autobundle' directory under your cpanplus home directory, but you can override that by supplying a &quot;path&quot; argument.</p>
<p>It will return the location of the output file on success and false on failure.</p> <h3>$bool = $cb-&gt;save_state</h3>
<p>Explicit command to save memory state to disk. This can be used to save information to disk about where a module was extracted, the result of &quot;make test&quot;, etc. This will then be re-loaded into memory when a new session starts.</p>
<p>The capability of saving state to disk depends on the source engine being used (See &quot;CPANPLUS::Config&quot; for the option to choose your source engine). The default storage engine supports this option.</p>
<p>Most users will not need this command, but it can handy for automated systems like setting up CPAN smoke testers.</p>
<p>The method will return true if it managed to save the state to disk, or false if it did not.</p> <h2>CUSTOM MODULE SOURCES</h2>
<p>Besides the sources as provided by the general &quot;CPAN&quot; mirrors, it's possible to add your own sources list to your &quot;CPANPLUS&quot; index.</p>
<p>The methodology behind this works much like &quot;Debian's apt-sources&quot;.</p>
<p>The methods below show you how to make use of this functionality. Also note that most of these methods are available through the default shell plugin command &quot;/cs&quot;, making them available as shortcuts through the shell and via the command line.</p> <h3>%files = $cb-&gt;list_custom_sources</h3>
<p>Returns a mapping of registered custom sources and their local indices as follows:</p>

<pre>    /full/path/to/local/index =&gt; http://remote/source
</pre>
<p>Note that any file starting with an &quot;#&quot; is being ignored.</p> <h3>$local_index = $cb-&gt;add_custom_source( uri =&gt; URI, [verbose =&gt; BOOL] );</h3>
<p>Adds an &quot;URI&quot; to your own sources list and mirrors its index. See the documentation on &quot;$cb-&gt;update_custom_source&quot; on how this is done.</p>
<p>Returns the full path to the local index on success, or false on failure.</p>
<p>Note that when adding a new &quot;URI&quot;, the change to the in-memory tree is not saved until you rebuild or save the tree to disk again. You can do this using the &quot;$cb-&gt;reload_indices&quot; method.</p> <h3>$local_index = $cb-&gt;remove_custom_source( uri =&gt; URI, [verbose =&gt; BOOL] );</h3>
<p>Removes an &quot;URI&quot; from your own sources list and removes its index.</p>
<p>To find out what &quot;URI&quot;s you have as part of your own sources list, use the &quot;$cb-&gt;list_custom_sources&quot; method.</p>
<p>Returns the full path to the deleted local index file on success, or false on failure.</p> <h3>$bool = $cb-&gt;update_custom_source( [remote =&gt; URI] );</h3>
<p>Updates the indexes for all your custom sources. It does this by fetching a file called &quot;packages.txt&quot; in the root of the custom sources' &quot;URI&quot;. If you provide the &quot;remote&quot; argument, it will only update the index for that specific &quot;URI&quot;.</p>
<p>Here's an example of how custom sources would resolve into index files:</p>

<pre>  file:///path/to/sources       =&gt;  file:///path/to/sources/packages.txt
  http://example.com/sources    =&gt;  http://example.com/sources/packages.txt
  ftp://example.com/sources     =&gt;  ftp://example.com/sources/packages.txt
</pre>
<p>The file &quot;packages.txt&quot; simply holds a list of packages that can be found under the root of the &quot;URI&quot;. This file can be automatically generated for you when the remote source is a &quot;file:// URI&quot;. For &quot;http://&quot;, &quot;ftp://&quot;, and similar, the administrator of that repository should run the method &quot;$cb-&gt;write_custom_source_index&quot; on the repository to allow remote users to index it.</p>
<p>For details, see the &quot;$cb-&gt;write_custom_source_index&quot; method below.</p>
<p>All packages that are added via this mechanism will be attributed to the author with &quot;CPANID&quot; &quot;LOCAL&quot;. You can use this id to search for all added packages.</p> <h3>$file = $cb-&gt;write_custom_source_index( path =&gt; /path/to/package/root, [to =&gt; /path/to/index/file, verbose =&gt; BOOL] );</h3>
<p>Writes the index for a custom repository root. Most users will not have to worry about this, but administrators of a repository will need to make sure their indexes are up to date.</p>
<p>The index will be written to a file called &quot;packages.txt&quot; in your repository root, which you can specify with the &quot;path&quot; argument. You can override this location by specifying the &quot;to&quot; argument, but in normal operation, that should not be required.</p>
<p>Once the index file is written, users can then add the &quot;URI&quot; pointing to the repository to their custom list of sources and start using it right away. See the &quot;$cb-&gt;add_custom_source&quot; method for user details.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS::Configure, CPANPLUS::Module, CPANPLUS::Module::Author, CPANPLUS::Selfupdate</p>
