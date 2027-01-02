---
title: "Badger::Config::Filesystem(3)"
name: "badger-config-filesystem"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-config-filesystem/"
description: "Badger::Config::Filesystem – reads configuration files in a directory"
---

<p>Badger::Config::Filesystem – reads configuration files in a directory</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Config::Filesystem;
    my $config = Badger::Config::Filesystem-&gt;new(
        root =&gt; 'path/to/some/dir'
    );
    # Fetch the data in user.[yaml|json] in above dir
    my $user = $config-&gt;get('user')
        || die "user: not found";
    # Fetch sub-data items using dotted syntax
    print $config-&gt;get('user.name');
    print $config-&gt;get('user.emails.0');</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of Badger::Config for reading data from configuration files in a directory.</p>
<p>Consider a directory that contains the following files and sub-directories:</p>

<pre>    config/
        site.yaml
        style.yaml
        pages.yaml
        pages/
            admin.yaml
            developer.yaml
</pre>
<p>We can create a Badger::Config::Filesystem object to read the configuration data from the files in this directory like so:</p>

<pre>    my $config = Badger::Config::Filesystem-&gt;new(
        root =&gt; 'config'
    );
</pre>
<p>Reading the data from &quot;site.yaml&quot; is as simple as this:</p>

<pre>    my $site = $config-&gt;get('site');
</pre>
<p>Note that the file extension is <b>not</b> required. You can have either a &quot;site.yaml&quot; or a &quot;site.json&quot; file in the directory and the module will load whichever one it finds first. It's possible to add other data codecs if you want to use something other than YAML or JSON.</p>
<p>You can also access data from within a configuration file. If the &quot;site.yaml&quot; file contains the following:</p>

<pre>    name:    My Site
    version: 314
    author:
      name:  Andy Wardley
      email: abw@wardley.org
</pre>
<p>Then we can read the version and author name like so:</p>

<pre>    print $config-&gt;get('site.version');
    print $config-&gt;get('author.name');
</pre>
<p>If the configuration directory contains a sub-directory with the same name as the data file being loaded (minus the extension) then any files under that directory will also be loaded. Going back to our earlier example, the &quot;pages&quot; item is such a case:</p>

<pre>    config/
        site.yaml
        style.yaml
        pages.yaml
        pages/
            admin.yaml
            developer.yaml
</pre>
<p>There are three files relevant to &quot;pages&quot; here. Let's assume the content of each is as follow:</p>
<p><i>pages.yaml</i>:</p>

<pre>    one:        Page One
    two:        Page Two
</pre>
<p><i>pages/admin.yaml</i>:</p>

<pre>    three:      Page Three
    four:       Page Four
</pre>
<p><i>pages/developer.yaml</i>:</p>

<pre>    five:       Page Five
</pre>
<p>When we load the &quot;pages&quot; data like so:</p>

<pre>    my $pages = $config-&gt;get('pages');
</pre>
<p>We end up with a data structure like this:</p>

<pre>    {
        one   =&gt; 'Page One',
        two   =&gt; 'Page Two',
        admin =&gt; {
            three =&gt; 'Page Three',
            four  =&gt; 'Page Four',
        },
        developer =&gt; {
            five  =&gt; 'Page Five',
        },
    }
</pre>
<p>Note how the &quot;admin&quot; and &quot;developer&quot; items have been nested into the data. The filename base (e.g. &quot;admin&quot;, &quot;developer&quot;) is used to define an entry in the &quot;parent&quot; hash array containing the data in the &quot;child&quot; data file.</p>
<p>The &quot;tree_type&quot; option can be used to change the way that this data is merged. To use this option, put it in a &quot;schema&quot; section in the top level configuration file, e.g. the &quot;pages.yaml&quot;:</p>
<p><i>pages.yaml</i>:</p>

<pre>    one:        Page One
    two:        Page Two
    schema:
      tree_type: flat
</pre>
<p>If you don't want the data nested at all then specify a &quot;flat&quot; value for &quot;tree_type&quot;. This would return the following data:</p>

<pre>    {
        one   =&gt; 'Page One',
        two   =&gt; 'Page Two',
        three =&gt; 'Page Three',
        four  =&gt; 'Page Four',
        five  =&gt; 'Page Five',
    }
</pre>
<p>The &quot;join&quot; type collapses the nested data files by joining the file path (without extension) onto the data items contain therein. e.g.</p>

<pre>    {
        one             =&gt; 'Page One',
        two             =&gt; 'Page Two',
        admin_three     =&gt; 'Page Three',
        admin_four      =&gt; 'Page Four',
        developer_five  =&gt; 'Page Five',
    }
</pre>
<p>You can specify a different character sequence to join paths via the &quot;tree_joint&quot; option, e.g.</p>

<pre>    schema:
      tree_type:  join
      tree_joint: '-'
</pre>
<p>That would producing this data structure:</p>

<pre>    {
        one             =&gt; 'Page One',
        two             =&gt; 'Page Two',
        admin-three     =&gt; 'Page Three',
        admin-four      =&gt; 'Page Four',
        developer-five  =&gt; 'Page Five',
    }
</pre>
<p>The &quot;uri&quot; type is a slightly smarter version of the &quot;join&quot; type. It joins path elements with the &quot;/&quot; character to create URI paths.</p>

<pre>    {
        one             =&gt; 'Page One',
        two             =&gt; 'Page Two',
        admin/three     =&gt; 'Page Three',
        admin/four      =&gt; 'Page Four',
        developer/five  =&gt; 'Page Five',
    }
</pre>
<p>What makes it special is that it follows the standard rules for URI resolution and recognises a path with a leading slash to be absolute rather than relative to the current location.</p>
<p>For example, the <i>pages/admin.yaml</i> file could contain something like this:</p>
<p><i>pages/admin.yaml</i>:</p>

<pre>    three:      Page Three
    /four:      Page Four
</pre>
<p>The &quot;three&quot; entry is considered to be relative to the &quot;admin&quot; file so results in a final path of &quot;admin/three&quot; as before. However, &quot;/four&quot; is an absolute path so the &quot;admin&quot; path is ignored. The end result is a data structure like this:</p>

<pre>    {
        one             =&gt; 'Page One',
        two             =&gt; 'Page Two',
        admin/three     =&gt; 'Page Three',
        /four           =&gt; 'Page Four',
        developer/five  =&gt; 'Page Five',
    }
</pre>
<p>In this example we've ended up with an annoying inconsistency in that our &quot;/four&quot; path has a leading slash when the other items don't. The &quot;uri_paths&quot; option can be set to &quot;relative&quot; or &quot;absolute&quot; to remove or add leading slashes respectively, effectively standardising all paths as one or the other.</p>

<pre>    schema:
      tree_type:  uri
      uri_paths:  absolute
</pre>
<p>The data would then be returned like so:</p>

<pre>    {
        /one            =&gt; 'Page One',
        /two            =&gt; 'Page Two',
        /admin/three    =&gt; 'Page Three',
        /four           =&gt; 'Page Four',
        /developer/five =&gt; 'Page Five',
    }
</pre> <h2>CONFIGURATION OPTIONS</h2> <h3>root / directory / dir</h3>
<p>The &quot;root&quot; (or &quot;directory&quot; or &quot;dir&quot; if you prefer) option must be provided to specify the directory that the module should load configuration files from. Directories can be specified as absolute paths or relative to the current working directory.</p>

<pre>    my $config = Badger::Config::Filesystem-&gt;new(
        dir =&gt; 'path/to/config/dir'
    );
</pre> <h3>data</h3>
<p>Any additional configuration data can be provided via the &quot;data&quot; named parameter:</p>

<pre>    my $config = Badger::Config::Filesystem-&gt;new(
        dir  =&gt; 'path/to/config/dir'
        data =&gt; {
            name  =&gt; 'Arthur Dent',
            email =&gt; 'arthur@dent.org',
        },
    );
</pre> <h3>encoding</h3>
<p>The character encoding of the configuration files. Defaults to &quot;utf8&quot;.</p> <h3>extensions</h3>
<p>A list of file extensions to try in addition to &quot;yaml&quot; and &quot;json&quot;. Note that you may also need to define a &quot;codecs&quot; entry to map the file extension to a data encoder/decoder module.</p>

<pre>    my $config = Badger::Config::Filesystem-&gt;new(
        dir        =&gt; 'path/to/config/dir'
        extensions =&gt; ['str'],
        codecs     =&gt; {
            str    =&gt; 'storable',
        }
    );
</pre> <h3>codecs</h3>
<p>File extensions like &quot;.yaml&quot; and &quot;.json&quot; are recognised by Badger::Codecs which can then provide the appropriate Badger::Codec module to handle the encoding and decoding of data in the file. The codecs options can be used to provide mapping from other file extensions to Badger::Codec modules.</p>

<pre>    my $config = Badger::Config::Filesystem-&gt;new(
        dir        =&gt; 'path/to/config/dir'
        extensions =&gt; ['str'],
        codecs     =&gt; {
            str    =&gt; 'storable',   # *.str files loaded via storable codec
        }
    );
</pre>
<p>You may need to write a simple codec module yourself if there isn't one for the data format you want, but it's usually just a few lines of code that are required to provide the Badger::Codec wrapper module around whatever other Perl module or custom code you've using to load and save the data format.</p> <h3>schemas</h3>
<p>TODO: document specification of item schemas. The items below (tree_type through uri_paths) must now be defined in a schema. Support for a default schema has temporarily been disabled/broken.</p> <h3>tree_type</h3>
<p>This option can be used to sets the default tree type for any configuration items that don't explicitly declare it by other means. The default tree type is &quot;nest&quot;.</p>
<p>NOTE: this has been changed. Don't trust these docs.</p>
<p>The following tree types are supported:</p>
<p><i>nest</i></p>
<p>This is the default tree type, creating nested hash arrays of data.</p>
<p><i>flat</i></p>
<p>Creates a flat hash array by merging all nested hash array of data into one.</p>
<p><i>join</i></p>
<p>Joins data paths together using the &quot;tree_joint&quot; string which is &quot;_&quot; by default.</p>
<p><i>uri</i></p>
<p>Joins data paths together using slash characters to create URI paths. An item in a sub-directory can have a leading slash (i.e. an absolute path) and it will be promoted to the top-level data hash.</p>
<p>e.g.</p>

<pre>    foo/bar + baz  = foo/bar/baz
    foo/bar + /bam = /bam
</pre>
<p><i>none</i></p>
<p>No tree is created. No sub-directories are scanned. You never saw me. I wasn't here.</p> <h3>tree_joint</h3>
<p>This option can be used to set the default character sequence for joining paths</p> <h3>uri_paths</h3>
<p>This option can be used to set the default &quot;uri_paths&quot; option for joining paths as URIs. It should be set to &quot;relative&quot; or &quot;absolute&quot;. It can be over-ridden in a &quot;schema&quot; section of a top-level configuration file.</p> <h2>METHODS</h2>
<p>The module inherits all methods defined in the Badger::Config and Badger::Workplace base classes.</p> <h2>INTERNAL METHODS</h2>
<p>The following methods are defined for internal use.</p> <h3>init($config)</h3>
<p>This overrides the default initialisation method inherited from Badger::Config. It calls the <b>init_config()</b> method to perform the base class Badger::Config initialisation and then the <b>init_filesystem()</b> method to perform initialisation specific to the Badger::Config::Filesystem module.</p> <h3>init_filesystem($config)</h3>
<p>This performs the initialisation of the object specific to the filesystem object.</p> <h3>head($item)</h3>
<p>This redefines the <b>head()</b> method in the Badger::Config base class. The method is called by <b>get()</b> to fetch a top-level data item (e.g. &quot;user&quot; in &quot;$config-&gt;get('user.name')&quot;). This implementation looks for existing data items as usual, but additionally falls back on a call to fetch($item) to load additional data (or attempt to load it).</p> <h3>tail($item, $data)</h3>
<p>This is a do-nothing stub for subclasses to redefine. It is called after a successful call to <b>fetch()</b>.</p> <h3>fetch($item)</h3>
<p>This is the main method called to load a configuration file (or tree of files) from the filesystem. It looks to see if a configuration file (with one of the known extensions appended, e.g. &quot;$item.yaml&quot;, &quot;$item.json&quot;, etc) exists and/or a directory named $item.</p>
<p>If the file exists but the directory doesn't then the configuration data is read from the file. If the directory exists</p> <h3>config_tree($item, $file, $dir)</h3>
<p>This scans a configuration tree comprising of a configuration file and/or a directory. The $file and $dir arguments are optional and are only supported as an internal optimisation. The method can safely be called with a single $item argument and the relevant file and directory will be determined automatically.</p>
<p>The configuration file is loaded (via <b>scan_config_file()</b>). If the directory exists then it is also scanned (via <b>scan_config_dir()</b>) and the files contained therein are loaded.</p> <h3>scan_config_file($file, $data, $path, $schema, $binder)</h3>
<p>Loads the data in a configuration $file and merges it into the common $data hash under the $path prefix (a reference to an array). The $schema contains any schema rules for this data item. The $binder is a reference to a <b>tree_binder()</b> method to handle the data merge.</p> <h3>scan_config_dir($dir, $data, $path, $schema, $binder)</h3>
<p>Scans the diles in a configuration directory, $dir and recursively calls <b>scan_config_dir()</b> for each sub-directory found, and <b>scan_config_file()</b> for each file.</p> <h3>tree_binder($name)</h3>
<p>This method returns a reference to one of the binder methods below based on the $name parameter provided.</p>

<pre>    # returns a reference to the nest_binder() method
    my $binder = $config-&gt;tree_binder('nest');
</pre>
<p>If no $name is specified then it uses the default &quot;tree_type&quot; of &quot;nest&quot;. This can be changed via the tree_type configuration option.</p> <h3>nest_tree_binder($parent, $path, $child, $schema)</h3>
<p>This handles the merging of data for the nest tree_type.</p> <h3>flat_tree_binder($parent, $path, $child, $schema)</h3>
<p>This handles the merging of data for the flat tree_type.</p> <h3>uri_tree_binder($parent, $path, $child, $schema)</h3>
<p>This handles the merging of data for the uri tree_type.</p> <h3>join_tree_binder($parent, $path, $child, $schema)</h3>
<p>This handles the merging of data for the join tree_type.</p> <h3>config_file($name)</h3>
<p>This method returns a Badger::Filesystem::File object representing a configuration file in the configuration directory. It will automatically have the correct filename extension added (via a call to config_filename) and the correct &quot;codec&quot; and &quot;encoding&quot; parameters set (via a call to config_filespec) so that the data in the configuration file can be automatically loaded (see config_data($name)).</p> <h3>config_file_data($name)</h3>
<p>This method fetches a configuration file via a call to <b>config_file()</b> and then returns the data contained therein.</p> <h3>config_filespec($params)</h3>
<p>Returns a reference to a hash array containing appropriate initialisation parameters for Badger::Filesystem::File objects created to read general and resource-specific configuration files. The parameters are constructed from the &quot;codecs&quot; (default: &quot;yaml&quot;) and &quot;encoding&quot; (default: &quot;utf8&quot;) configuration options. These can be overridden or augmented by extra parameters passed as arguments.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2014 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
