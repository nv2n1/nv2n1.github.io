---
title: "Module::Pluggable::Object(3)"
name: "module-pluggable-object"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-pluggable-object/"
description: "Module::Pluggable::Object – the underlying plugin-finding object used by Module::Pluggable"
---

<p>Module::Pluggable::Object – the underlying plugin-finding object used by Module::Pluggable</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    use Module::Pluggable::Object;
    my $finder = Module::Pluggable::Object-&gt;new(
        package     =&gt; __PACKAGE__,
        search_path =&gt; ['MyClass::Plugin'],
        require     =&gt; 1,
    );
    my @plugins = $finder-&gt;plugins;
    print "Found: ", join(", ", @plugins), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Module::Pluggable::Object&quot; is the engine underneath Module::Pluggable. It walks a set of search paths (namespaces and directories) looking for &quot;.pm&quot; files, maps their paths to package names, and optionally &quot;require&quot;s or instantiates them.</p>
<p>Most of the time you should use Module::Pluggable directly, which wraps this class and exports a plugins() method into your namespace. Use this class directly when you need more control:</p>
<ul> <li>You want to create multiple independent finders in the same package.</li> <li>You want to subclass or decorate the finder object.</li> <li>You want to store the finder and call plugins() on it explicitly rather than through an exported method.</li> <li>You are building your own higher-level abstraction on top of the plugin-discovery machinery.</li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new(%opts)</h3>
<pre>    my $finder = Module::Pluggable::Object-&gt;new(%opts);
</pre>
<p>Creates and returns a new finder object. All options are passed as a flat hash; they are stored on the object and consulted by &quot;plugins&quot;. See &quot;OPTIONS&quot; below for the full list.</p> <h2>METHODS</h2> <h3>plugins</h3>
<pre>    my @plugins = $finder-&gt;plugins;        # list of class names
    my @objects = $finder-&gt;plugins(@args); # instances when 'instantiate' is set
</pre>
<p>The main entry point. Walks &quot;search_path&quot; across &quot;search_dirs&quot; (and @INC) and returns either a sorted list of fully-qualified package names or, if &quot;instantiate&quot; is set, a list of objects created by calling the named method on each plugin class.</p>
<p>Arguments passed to plugins() are forwarded to the &quot;instantiate&quot; method on each plugin class.</p>
<p>The full search is repeated on every call, which allows plugins installed after startup to be discovered at run time. If you do not need dynamic discovery and want to pay the I/O cost only once, memoize the result yourself:</p>

<pre>    our @PLUGINS;
    sub plugins { @PLUGINS ||= shift-&gt;_finder-&gt;plugins }
</pre> <h3>search_directories(@dirs)</h3>
<pre>    my @plugins = $finder-&gt;search_directories(@INC);
</pre>
<p>Iterates over @dirs and delegates to &quot;search_paths&quot; for each one. Normally called internally by &quot;plugins&quot;, but exposed so subclasses can override the top-level directory loop.</p> <h3>search_paths($dir)</h3>
<pre>    my @plugins = $finder-&gt;search_paths($dir);
</pre>
<p>For a single base directory, iterates over &quot;/search_path&quot; namespaces, locates &quot;.pm&quot; files under the corresponding subdirectory, converts file paths to package names, and calls &quot;handle_finding_plugin&quot; for each candidate.</p>
<p>Handles case-insensitive filesystems by reading the &quot;package&quot; declaration out of the file when the file name is all-lower or all-upper case.</p> <h3>handle_finding_plugin($plugin, \@plugins, $no_require)</h3>
<pre>    $finder-&gt;handle_finding_plugin('MyApp::Plugin::Foo', \@plugins);
</pre>
<p>Called for each candidate package name discovered during the search. Applies the &quot;only&quot;/&quot;except&quot;/&quot;min_depth&quot;/&quot;max_depth&quot; filters, invokes &quot;before_require&quot; and &quot;after_require&quot; triggers, optionally &quot;require&quot;s the module, and pushes it onto &quot;\@plugins&quot; if everything succeeds.</p>
<p>Pass a true value for $no_require to skip the &quot;require&quot; step (used when the module is known to already be loaded, e.g. for inner packages).</p> <h3>find_files($search_path)</h3>
<pre>    my @files = $finder-&gt;find_files($dir);
</pre>
<p>Recursively finds all files matching &quot;file_regex&quot; (default &quot;qr/\.pm$/&quot;) under $dir using File::Find. Respects the &quot;follow_symlinks&quot; option.</p> <h3>handle_inc_hooks($search_path, @dirs)</h3>
<pre>    my @plugins = $finder-&gt;handle_inc_hooks($path, @SEARCHDIR);
</pre>
<p>Handles the case where an entry in @INC is a blessed object with a files() method (as used by App::FatPacker and PAR). Calls files() on each such object, filters by $search_path, and delegates to &quot;handle_finding_plugin&quot;.</p> <h3>handle_innerpackages($search_path)</h3>
<pre>    my @plugins = $finder-&gt;handle_innerpackages('MyApp::Plugin');
</pre>
<p>Uses Devel::InnerPackage to find any package declared inside an already- loaded file whose name falls under $search_path. This is how &quot;Something::Plugin::Bar&quot; is discovered when it is defined inside <i>Something/Plugin/Foo.pm</i>. Set &quot;inner =&gt; 0&quot; to disable this behaviour.</p> <h2>OPTIONS</h2>
<p>All options are passed to &quot;new&quot; as a flat hash and may be set or overridden directly on the object before calling &quot;plugins&quot;.</p> <h3>package</h3>
<p>The package name used to build the default &quot;search_path&quot;. When using Module::Pluggable this is set automatically to the calling package. When using &quot;Module::Pluggable::Object&quot; directly you should set it explicitly.</p> <h3>search_path</h3>
<p>An array ref (or a single string, which is promoted to an array ref) of namespace prefixes to search. Defaults to &quot;[&quot;${package}::Plugin&quot;]&quot;.</p>

<pre>    search_path =&gt; ['MyApp::Plugin', 'MyApp::Extension']
</pre>
<p>Alternatively, you can pass a hash ref where each key is a namespace prefix and each value is a hash ref of option overrides for that path. The per-path options are merged on top of the global options, so you only need to specify what differs.</p>

<pre>    search_path =&gt; {
        'MyApp::Plugin'    =&gt; { max_depth =&gt; 2 },
        'MyApp::Extension' =&gt; { max_depth =&gt; 3, instantiate =&gt; 'new' },
    }
</pre>
<p>As another alternative, if you want plugins to be in a particular order, use an array ref of mixed plain strings and single-key hash refs. Order is preserved; only the hash ref entries carry per-path option overrides.</p>

<pre>    search_path =&gt; [
        'MyApp::Plugin',
        { 'MyApp::Extension' =&gt; { max_depth =&gt; 3, instantiate =&gt; 'new' } },
    ]
</pre>
<p>Results from all paths are combined and returned in a single list. Class names are deduplicated across paths; if any path uses &quot;instantiate&quot; its objects are included as-is alongside any class names from other paths.</p> <h3>search_dirs</h3>
<p>An array ref (or a single string) of filesystem directories to search <i>before</i> @INC. Use this when plugins live outside the normal include path.</p>

<pre>    search_dirs =&gt; ['/opt/myapp/plugins']
</pre> <h3>search_dirs_strict</h3>
<p>When true, only the directories in &quot;search_dirs&quot; are searched; @INC is ignored entirely. Requires &quot;search_dirs&quot; to also be set.</p>

<pre>    search_dirs_strict =&gt; 1
</pre> <h3>instantiate</h3>
<p>Name of the method to call on each plugin class to create an instance. Typically 'new'. When set, plugins() returns a list of objects instead of class names. Arguments passed to plugins() are forwarded to this method.</p>

<pre>    instantiate =&gt; 'new'
</pre> <h3>require</h3>
<p>When true, each plugin module is &quot;require&quot;d but not instantiated. Overrides &quot;instantiate&quot;. Also enables inner-package discovery (see &quot;inner&quot;).</p>

<pre>    require =&gt; 1
</pre> <h3>inner</h3>
<p>Controls whether inner packages (secondary &quot;package&quot; declarations inside a single <i>.pm</i> file) are discovered.</p>
<ul> <li>Defaults to true when &quot;require&quot; or &quot;instantiate&quot; is set.</li> <li>Set to 0 to disable even when &quot;require&quot; is set.</li>
</ul>

<pre>    inner =&gt; 0
</pre> <h3>only</h3>
<p>Restricts the returned plugins to those matching this value. May be:</p>
<ul> <li>A string - only the exact named plugin is returned.</li> <li>An array ref of strings - only those exact plugins are returned.</li> <li>A compiled regex - only plugins whose name matches are returned.</li>
</ul>

<pre>    only =&gt; qr/^MyApp::Plugin::Safe/
</pre> <h3>except</h3>
<p>Excludes matching plugins from the results. Accepts the same forms as &quot;only&quot;.</p>

<pre>    except =&gt; ['MyApp::Plugin::Broken', 'MyApp::Plugin::Deprecated']
</pre> <h3>min_depth / max_depth</h3>
<p>Restrict discovery to plugins at a certain namespace depth (number of &quot;::&quot;-separated components).</p>
<p>For example, &quot;MyApp::Plugin::Foo&quot; has depth 3 and &quot;MyApp::Plugin::Foo::Bar&quot; has depth 4.</p>

<pre>    max_depth =&gt; 3   # only MyApp::Plugin::Foo, not MyApp::Plugin::Foo::Bar
    min_depth =&gt; 4   # only MyApp::Plugin::Foo::Bar and deeper
</pre> <h3>file_regex</h3>
<p>A compiled regex used to identify plugin files. Defaults to &quot;qr/\.pm$/&quot;.</p>

<pre>    file_regex =&gt; qr/\.plugin$/
</pre> <h3>follow_symlinks</h3>
<p>Whether to follow symbolic links when walking the filesystem. Defaults to 1 (follow symlinks) on all platforms except Windows with File::Find ≥ 1.39, where it defaults to 0 to preserve the historical behaviour.</p>

<pre>    follow_symlinks =&gt; 0
</pre> <h3>include_editor_junk</h3>
<p>By default, files that look like editor artefacts are silently skipped:</p>
<ul> <li>Files ending in &quot;~&quot; (Emacs / generic backup files).</li> <li>Files beginning with &quot;.#&quot; (Emacs lock files).</li> <li>Files matching &quot;^[._].*\.s[a-w][a-z]$&quot; (Vim swap files).</li>
</ul>
<p>Set &quot;include_editor_junk&quot; to a true value to disable this filtering and include every file that matches &quot;file_regex&quot;.</p>

<pre>    include_editor_junk =&gt; 1
</pre> <h3>force_search_all_paths</h3>
<p>By default, when the module is loaded from inside a &quot;blib/&quot; tree (i.e. during &quot;make test&quot;), only @INC entries that themselves contain &quot;blib&quot; are searched. Set this option to search all of @INC regardless.</p>

<pre>    force_search_all_paths =&gt; 1
</pre> <h3>sort_results</h3>
<p>Controls the order plugin names (or objects) are returned in. One of:</p>
<ul> <li>'alpha' (the default) - sorted alphabetically by package name.</li> <li>'path' - returned in search-path discovery order: all plugins under the first &quot;search_path&quot; entry, then the second, and so on. Within a single path, order follows the underlying filesystem traversal.</li> <li>0 - no sort is applied at all. Fastest option, for callers that will sort or otherwise order the results themselves.</li>
</ul>

<pre>    sort_results =&gt; 'path'
</pre> <h2>TRIGGERS</h2>
<p>Triggers are callbacks passed as options to &quot;new&quot;. If a trigger returns 0 (or any false value), the plugin is dropped at that point in the pipeline.</p> <h3>before_require</h3>
<pre>    before_require =&gt; sub { my ($plugin) = @_; ... }
</pre>
<p>Called with the plugin package name before it is &quot;require&quot;d. Return 0 to skip both the &quot;require&quot; and all subsequent steps for this plugin.</p> <h3>on_require_error</h3>
<pre>    on_require_error =&gt; sub { my ($plugin, $err) = @_; ... }
</pre>
<p>Called when &quot;require&quot; raises an exception. The default handler &quot;carp&quot;s the error and returns 0 (dropping the plugin). Return a true value to keep the plugin in the list despite the error.</p> <h3>after_require</h3>
<pre>    after_require =&gt; sub { my ($plugin) = @_; ... }
</pre>
<p>Called after a successful &quot;require&quot;. Return 0 to exclude the plugin from results even though it has already been loaded.</p> <h3>before_instantiate</h3>
<pre>    before_instantiate =&gt; sub { my ($plugin) = @_; ... }
</pre>
<p>Called with the plugin package name before the &quot;instantiate&quot; method is invoked. Return 0 to skip instantiation for this plugin.</p> <h3>on_instantiate_error</h3>
<pre>    on_instantiate_error =&gt; sub { my ($plugin, $err) = @_; ... }
</pre>
<p>Called when the &quot;instantiate&quot; method raises an exception. The default handler &quot;carp&quot;s the error and returns 0.</p> <h3>after_instantiate</h3>
<pre>    after_instantiate =&gt; sub { my ($plugin, $obj) = @_; return $obj }
</pre>
<p>Called after successful instantiation with the plugin name and the newly created object. The return value is used as the plugin entry in the results list; return a false value to discard the plugin entirely. Use this to wrap or decorate plugin objects transparently.</p> <h2>BEHAVIOUR UNDER TEST ENVIRONMENTS</h2>
<p>When &quot;blib.pm&quot; is present in %INC and the calling file's path contains &quot;blib/&quot;, only @INC entries that themselves contain &quot;blib&quot; are searched. This prevents installed (non-blib) versions of plugins from interfering with tests. See &quot;force_search_all_paths&quot; to override this.</p> <h2>@INC HOOKS AND App::FatPacker</h2>
<p>If an entry in @INC is a blessed object with a files() method, its files() list is searched for plugin modules. This is how App::FatPacker (from version 0.10.0 onwards) integrates with &quot;Module::Pluggable::Object&quot;, and how PAR can be made to do the same. See <i>t/26inc_hook.t</i> for a working example.</p> <h2>AUTHOR</h2>
<p>Simon Wistow &lt;simon@thegestalt.org&gt;</p> <h2>COPYING</h2>
<p>Copyright, 2006-2026 Simon Wistow</p>
<p>Distributed under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Module::Pluggable, Devel::InnerPackage, Module::Runtime, App::FatPacker, PAR</p>
