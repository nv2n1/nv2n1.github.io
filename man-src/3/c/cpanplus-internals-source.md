---
title: "CPANPLUS::Internals::Source(3)"
name: "cpanplus-internals-source"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-internals-source/"
description: "CPANPLUS::Internals::Source – internals for updating source files"
---

<p>CPANPLUS::Internals::Source – internals for updating source files</p> <h2>SYNOPSIS</h2>
<pre><code>    ### lazy load author/module trees ###
    $cb-&gt;_author_tree;
    $cb-&gt;_module_tree;</code></pre><h2>DESCRIPTION</h2>
<p>CPANPLUS::Internals::Source controls the updating of source files and the parsing of them into usable module/author trees to be used by &quot;CPANPLUS&quot;.</p>
<p>Functions exist to check if source files are still &quot;good to use&quot; as well as update them, and then parse them.</p>
<p>The flow looks like this:</p>

<pre>    $cb-&gt;_author_tree || $cb-&gt;_module_tree
        $cb-&gt;_check_trees
            $cb-&gt;__check_uptodate
                $cb-&gt;_update_source
            $cb-&gt;__update_custom_module_sources
                $cb-&gt;__update_custom_module_source
        $cb-&gt;_build_trees
            ### engine methods
            {   $cb-&gt;_init_trees;
                $cb-&gt;_standard_trees_completed
                $cb-&gt;_custom_trees_completed
            }
            $cb-&gt;__create_author_tree
                ### engine methods
                { $cb-&gt;_add_author_object }
            $cb-&gt;__create_module_tree
                $cb-&gt;__create_dslip_tree
                ### engine methods
                { $cb-&gt;_add_module_object }
            $cb-&gt;__create_custom_module_entries
    $cb-&gt;_dslip_defs
</pre> <h2>METHODS</h2> <h3>$cb-&gt;_build_trees( uptodate =&gt; BOOL, [use_stored =&gt; BOOL, path =&gt; $path, verbose =&gt; BOOL] )</h3>
<p>This method rebuilds the author- and module-trees from source.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>uptodate</dt> 
<dd>Indicates whether any on disk caches are still ok to use.</dd> 
<dt>path</dt> 
<dd>The absolute path to the directory holding the source files.</dd> 
<dt>verbose</dt> 
<dd>A boolean flag indicating whether or not to be verbose.</dd> 
<dt>use_stored</dt> 
<dd>A boolean flag indicating whether or not it is ok to use previously stored trees. Defaults to true.</dd>
</dl>
<p>Returns a boolean indicating success.</p> <h3>$cb-&gt;_check_trees( [update_source =&gt; BOOL, path =&gt; PATH, verbose =&gt; BOOL] )</h3>
<p>Retrieve source files and return a boolean indicating whether or not the source files are up to date.</p>
<p>Takes several arguments:</p>
<dl> 
<dt>update_source</dt> 
<dd>A flag to force re-fetching of the source files, even if they are still up to date.</dd> 
<dt>path</dt> 
<dd>The absolute path to the directory holding the source files.</dd> 
<dt>verbose</dt> 
<dd>A boolean flag indicating whether or not to be verbose.</dd>
</dl>
<p>Will get information from the config file by default.</p> <h3>$cb-&gt;__check_uptodate( file =&gt; $file, name =&gt; $name, [update_source =&gt; BOOL, verbose =&gt; BOOL] )</h3>
<p>&quot;__check_uptodate&quot; checks if a given source file is still up-to-date and if not, or when &quot;update_source&quot; is true, will re-fetch the source file.</p>
<p>Takes the following arguments:</p>
<dl> 
<dt>file</dt> 
<dd>The source file to check.</dd> 
<dt>name</dt> 
<dd>The internal shortcut name for the source file (used for config lookups).</dd> 
<dt>update_source</dt> 
<dd>Flag to force updating of sourcefiles regardless.</dd> 
<dt>verbose</dt> 
<dd>Boolean to indicate whether to be verbose or not.</dd>
</dl>
<p>Returns a boolean value indicating whether the current files are up to date or not.</p> <h3>$cb-&gt;_update_source( name =&gt; $name, [path =&gt; $path, verbose =&gt; BOOL] )</h3>
<p>This method does the actual fetching of source files.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>name</dt> 
<dd>The internal shortcut name for the source file (used for config lookups).</dd> 
<dt>path</dt> 
<dd>The full path where to write the files.</dd> 
<dt>verbose</dt> 
<dd>Boolean to indicate whether to be verbose or not.</dd>
</dl>
<p>Returns a boolean to indicate success.</p> <h3>$cb-&gt;__create_author_tree([path =&gt; $path, uptodate =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>This method opens a source files and parses its contents into a searchable author-tree or restores a file-cached version of a previous parse, if the sources are uptodate and the file-cache exists.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>uptodate</dt> 
<dd>A flag indicating whether the file-cache is uptodate or not.</dd> 
<dt>path</dt> 
<dd>The absolute path to the directory holding the source files.</dd> 
<dt>verbose</dt> 
<dd>A boolean flag indicating whether or not to be verbose.</dd>
</dl>
<p>Will get information from the config file by default.</p>
<p>Returns a tree on success, false on failure.</p> <h3>$cb-&gt;_create_mod_tree([path =&gt; $path, uptodate =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>This method opens a source files and parses its contents into a searchable module-tree or restores a file-cached version of a previous parse, if the sources are uptodate and the file-cache exists.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>uptodate</dt> 
<dd>A flag indicating whether the file-cache is up-to-date or not.</dd> 
<dt>path</dt> 
<dd>The absolute path to the directory holding the source files.</dd> 
<dt>verbose</dt> 
<dd>A boolean flag indicating whether or not to be verbose.</dd>
</dl>
<p>Will get information from the config file by default.</p>
<p>Returns a tree on success, false on failure.</p> <h3>$cb-&gt;__create_dslip_tree([path =&gt; $path, uptodate =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>This method opens a source files and parses its contents into a searchable dslip-tree or restores a file-cached version of a previous parse, if the sources are uptodate and the file-cache exists.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>uptodate</dt> 
<dd>A flag indicating whether the file-cache is uptodate or not.</dd> 
<dt>path</dt> 
<dd>The absolute path to the directory holding the source files.</dd> 
<dt>verbose</dt> 
<dd>A boolean flag indicating whether or not to be verbose.</dd>
</dl>
<p>Will get information from the config file by default.</p>
<p>Returns a tree on success, false on failure.</p> <h3>$cb-&gt;_dslip_defs ()</h3>
<p>This function returns the definition structure (ARRAYREF) of the dslip tree.</p> <h3>$file = $cb-&gt;_add_custom_module_source( uri =&gt; URI, [verbose =&gt; BOOL] );</h3>
<p>Adds a custom source index and updates it based on the provided URI.</p>
<p>Returns the full path to the index file on success or false on failure.</p> <h3>$index = $cb-&gt;__custom_module_source_index_file( uri =&gt; $uri );</h3>
<p>Returns the full path to the encoded index file for $uri, as used by all &quot;custom module source&quot; routines.</p> <h3>$file = $cb-&gt;_remove_custom_module_source( uri =&gt; URI, [verbose =&gt; BOOL] );</h3>
<p>Removes a custom index file based on the URI provided.</p>
<p>Returns the full path to the index file on success or false on failure.</p> <h3>%files = $cb-&gt;__list_custom_module_sources</h3>
<p>This method scans the 'custom-sources' directory in your base directory for additional sources to include in your module tree.</p>
<p>Returns a list of key value pairs as follows:</p>

<pre>  /full/path/to/source/file%3Fencoded =&gt; http://decoded/mirror/path
</pre> <h3>$bool = $cb-&gt;__update_custom_module_sources( [verbose =&gt; BOOL] );</h3>
<p>Attempts to update all the index files to your custom module sources.</p>
<p>If the index is missing, and it's a &quot;file://&quot; uri, it will generate a new local index for you.</p>
<p>Return true on success, false on failure.</p> <h3>$ok = $cb-&gt;__update_custom_module_source</h3>
<p>Attempts to update all the index files to your custom module sources.</p>
<p>If the index is missing, and it's a &quot;file://&quot; uri, it will generate a new local index for you.</p>
<p>Return true on success, false on failure.</p> <h3>$bool = $cb-&gt;__write_custom_module_index( path =&gt; /path/to/packages, [to =&gt; /path/to/index/file, verbose =&gt; BOOL] )</h3>
<p>Scans the &quot;path&quot; you provided for packages and writes an index with all the available packages to &quot;$path/packages.txt&quot;. If you'd like the index to be written to a different file, provide the &quot;to&quot; argument.</p>
<p>Returns true on success and false on failure.</p> <h3>$bool = $cb-&gt;__create_custom_module_entries( [verbose =&gt; BOOL] )</h3>
<p>Creates entries in the module tree based upon the files as returned by &quot;__list_custom_module_sources&quot;.</p>
<p>Returns true on success, false on failure.</p>
