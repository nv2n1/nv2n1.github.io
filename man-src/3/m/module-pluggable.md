---
title: "Module::Pluggable(3)"
name: "module-pluggable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-pluggable/"
description: "Module::Pluggable – automatically give your module the ability to have plugins"
---

<p>Module::Pluggable – automatically give your module the ability to have plugins</p> <h2>SYNOPSIS</h2>
<p>Simple use Module::Pluggable -</p><pre><code>    package MyClass;
    use Module::Pluggable;</code></pre><p>and then later ...</p><pre><code>    use MyClass;
    my $mc = MyClass-&gt;new();
    # returns the names of all plugins installed under MyClass::Plugin::*
    my @plugins = $mc-&gt;plugins();</code></pre><h2>EXAMPLE</h2>
<p>Why would you want to do this? Say you have something that wants to pass an object to a number of different plugins in turn. For example you may want to extract meta-data from every email you get sent and do something with it. Plugins make sense here because then you can keep adding new meta data parsers and all the logic and docs for each one will be self contained and new handlers are easy to add without changing the core code. For that, you might do something like ...</p>

<pre>    package Email::Examiner;
    use strict;
    use Email::Simple;
    use Module::Pluggable require =&gt; 1;
    sub handle_email {
        my $self  = shift;
        my $email = shift;
        foreach my $plugin ($self-&gt;plugins) {
            $plugin-&gt;examine($email);
        }
        return 1;
    }
</pre>
<p>.. and all the plugins will get a chance in turn to look at it.</p>
<p>This can be trivially extended so that plugins could save the email somewhere and then no other plugin should try and do that. Simply have it so that the &quot;examine&quot; method returns 1 if it has saved the email somewhere. You might also want to be paranoid and check to see if the plugin has an &quot;examine&quot; method.</p>

<pre>        foreach my $plugin ($self-&gt;plugins) {
            next unless $plugin-&gt;can('examine');
            last if     $plugin-&gt;examine($email);
        }
</pre>
<p>And so on. The sky's the limit.</p> <h2>DESCRIPTION</h2>
<p>Provides a simple but, hopefully, extensible way of having 'plugins' for your module. Obviously this isn't going to be the be all and end all of solutions but it works for me.</p>
<p>Essentially all it does is export a method into your namespace that looks through a search path for .pm files and turn those into class names.</p>
<p>Optionally it instantiates those classes for you.</p> <h2>ADVANCED USAGE</h2>
<p>Alternatively, if you don't want to use 'plugins' as the method ...</p>

<pre>    package MyClass;
    use Module::Pluggable sub_name =&gt; 'foo';
</pre>
<p>and then later ...</p>

<pre>    my @plugins = $mc-&gt;foo();
</pre>
<p>Or if you want to look in another namespace</p>

<pre>    package MyClass;
    use Module::Pluggable search_path =&gt; ['Acme::MyClass::Plugin', 'MyClass::Extend'];
</pre>
<p>or directory</p>

<pre>    use Module::Pluggable search_dirs =&gt; ['mylibs/Foo'];
</pre>
<p>If you <i>only</i> want to search those &quot;search_dirs&quot;, provide a true value for &quot;search_dirs_strict&quot;.</p>
<p>Or if you want to instantiate each plugin rather than just return the name</p>

<pre>    package MyClass;
    use Module::Pluggable instantiate =&gt; 'new';
</pre>
<p>and then</p>

<pre>    # whatever is passed to 'plugins' will be passed
    # to 'new' for each plugin
    my @plugins = $mc-&gt;plugins(@options);
</pre>
<p>alternatively you can just require the module without instantiating it</p>

<pre>    package MyClass;
    use Module::Pluggable require =&gt; 1;
</pre>
<p>since requiring automatically searches inner packages, which may not be desirable, you can turn this off</p>

<pre>    package MyClass;
    use Module::Pluggable require =&gt; 1, inner =&gt; 0;
</pre>
<p>You can limit the plugins loaded using the except option, either as a string, array ref or regex</p>

<pre>    package MyClass;
    use Module::Pluggable except =&gt; 'MyClass::Plugin::Foo';
</pre>
<p>or</p>

<pre>    package MyClass;
    use Module::Pluggable except =&gt; ['MyClass::Plugin::Foo', 'MyClass::Plugin::Bar'];
</pre>
<p>or</p>

<pre>    package MyClass;
    use Module::Pluggable except =&gt; qr/^MyClass::Plugin::(Foo|Bar)$/;
</pre>
<p>and similarly for only which will only load plugins which match.</p>
<p>Remember you can use the module more than once</p>

<pre>    package MyClass;
    use Module::Pluggable search_path =&gt; 'MyClass::Filters', sub_name =&gt; 'filters';
    use Module::Pluggable search_path =&gt; 'MyClass::Plugins', sub_name =&gt; 'plugins';
</pre>
<p>and then later ...</p>

<pre>    my @filters = $self-&gt;filters;
    my @plugins = $self-&gt;plugins;
</pre> <h2>PLUGIN SEARCHING</h2>
<p>Every time you call 'plugins' the whole search path is walked again. This allows for dynamically loading plugins even at run time. However this can get expensive and so if you don't expect to want to add new plugins at run time you could do</p>

<pre>  package Foo;
  use strict;
  use Module::Pluggable sub_name =&gt; '_plugins';
  our @PLUGINS;
  sub plugins { @PLUGINS ||= shift-&gt;_plugins }
  1;
</pre> <h2>INNER PACKAGES</h2>
<p>If you have, for example, a file <b>lib/Something/Plugin/Foo.pm</b> that contains package definitions for both &quot;Something::Plugin::Foo&quot; and &quot;Something::Plugin::Bar&quot; then as long as you either have either the <b>require</b> or <b>instantiate</b> option set then we'll also find &quot;Something::Plugin::Bar&quot;. Nifty!</p> <h2>OPTIONS</h2>
<p>You can pass a hash of options when importing this module.</p>
<p>The options can be ...</p> <h3>sub_name</h3>
<p>The name of the subroutine to create in your namespace.</p>
<p>By default this is 'plugins'</p> <h3>search_path</h3>
<p>An array ref of namespaces to look in.</p>

<pre>    search_path =&gt; ['MyApp::Plugin', 'MyApp::Extension']
</pre>
<p>Alternatively, you can pass a hash ref where each key is a namespace prefix and each value is a hash ref of option overrides for that path. The per-path options are merged on top of the global options, so you only need to specify what differs.</p>

<pre>    search_path =&gt; {
        'MyApp::Plugin'    =&gt; { max_depth =&gt; 2 },
        'MyApp::Extension' =&gt; { max_depth =&gt; 3, instantiate =&gt; 'new' },
    }
</pre>
<p>If you want plugins to be in a particular order, use an array ref of mixed plain strings and single-key hash refs instead. Order is preserved; only the hash ref entries carry per-path option overrides.</p>

<pre>    search_path =&gt; [
        'MyApp::Plugin',
        { 'MyApp::Extension' =&gt; { max_depth =&gt; 3, instantiate =&gt; 'new' } },
    ]
</pre>
<p>Results from all paths are combined and returned in a single list. Class names are deduplicated across paths; if any path uses &quot;instantiate&quot; its objects are included as-is alongside any class names from other paths.</p> <h3>search_dirs</h3>
<p>An array ref of directories to look in before @INC.</p> <h3>instantiate</h3>
<p>Call this method on the class. In general this will probably be 'new' but it can be whatever you want. Whatever arguments are passed to 'plugins' will be passed to the method.</p>
<p>The default is 'undef' i.e just return the class name.</p> <h3>require</h3>
<p>Just require the class, don't instantiate (overrides 'instantiate');</p> <h3>inner</h3>
<p>If set to 0 will <b>not</b> search inner packages. If set to 1 will override &quot;require&quot;.</p> <h3>only</h3>
<p>Takes a string, array ref or regex describing the names of the only plugins to return. Whilst this may seem perverse ... well, it is. But it also makes sense. Trust me.</p> <h3>except</h3>
<p>Similar to &quot;only&quot; it takes a description of plugins to exclude from returning. This is slightly less perverse.</p> <h3>package</h3>
<p>This is for use by extension modules which build on &quot;Module::Pluggable&quot;: passing a &quot;package&quot; option allows you to place the plugin method in a different package other than your own.</p> <h3>file_regex</h3>
<p>By default &quot;Module::Pluggable&quot; only looks for <i>.pm</i> files.</p>
<p>By supplying a new &quot;file_regex&quot; then you can change this behaviour e.g</p>

<pre>    file_regex =&gt; qr/\.plugin$/
</pre> <h3>include_editor_junk</h3>
<p>By default &quot;Module::Pluggable&quot; ignores files that look like they were left behind by editors. Currently this means files ending in <i>~</i> (~), the extensions <i>.swp</i> or <i>.swo</i>, or files beginning with <i>.#</i>.</p>
<p>Setting &quot;include_editor_junk&quot; changes &quot;Module::Pluggable&quot; so it does not ignore any files it finds.</p> <h3>follow_symlinks</h3>
<p>Whether, when searching directories, to follow symlinks.</p>
<p>Defaults to 1 i.e do follow symlinks.</p> <h3>min_depth, max_depth</h3>
<p>This will allow you to set what 'depth' of plugin will be allowed.</p>
<p>So, for example, &quot;MyClass::Plugin::Foo&quot; will have a depth of 3 and &quot;MyClass::Plugin::Foo::Bar&quot; will have a depth of 4 so to only get the former (i.e &quot;MyClass::Plugin::Foo&quot;) do</p>

<pre>        package MyClass;
        use Module::Pluggable max_depth =&gt; 3;
</pre>
<p>and to only get the latter (i.e &quot;MyClass::Plugin::Foo::Bar&quot;)</p>

<pre>        package MyClass;
        use Module::Pluggable min_depth =&gt; 4;
</pre> <h3>sort_results</h3>
<p>Controls the order plugin names (or objects) are returned in. One of:</p>
<ul> <li>'alpha' (the default) - sorted alphabetically by package name.</li> <li>'path' - returned in search-path discovery order: all plugins under the first &quot;search_path&quot; entry, then the second, and so on.</li> <li>0 - no sort is applied at all. Fastest option, for callers that will sort or otherwise order the results themselves.</li>
</ul>

<pre>        package MyClass;
        use Module::Pluggable sort_results =&gt; 'path';
</pre> <h2>TRIGGERS</h2>
<p>Various triggers can also be passed in to the options.</p>
<p>If any of these triggers return 0 then the plugin will not be returned.</p> <h3>before_require &lt;plugin&gt;</h3>
<p>Gets passed the plugin name.</p>
<p>If 0 is returned then this plugin will not be required either.</p> <h3>on_require_error &lt;plugin&gt; &lt;err&gt;</h3>
<p>Gets called when there's an error on requiring the plugin.</p>
<p>Gets passed the plugin name and the error.</p>
<p>The default on_require_error handler is to &quot;carp&quot; the error and return 0.</p> <h3>after_require &lt;plugin&gt;</h3>
<p>Gets passed the plugin name.</p>
<p>If 0 is returned then this plugin will be required but not instantiated or returned as a plugin.</p> <h3>before_instantiate &lt;plugin&gt;</h3>
<p>Gets passed the plugin name.</p>
<p>If 0 is returned, then instantiation will not occur.</p> <h3>on_instantiate_error &lt;plugin&gt; &lt;err&gt;</h3>
<p>Gets called when there's an error on instantiating the plugin.</p>
<p>Gets passed the plugin name and the error.</p>
<p>The default on_instantiate_error handler is to &quot;carp&quot; the error and return 0.</p> <h3>after_instantiate &lt;plugin&gt; &lt;obj&gt;</h3>
<p>Gets passed the plugin name and the object that was instentiated. i.e. the return value of &quot;Plugin-&quot;<b>new()</b>&gt;</p>
<p>The return value must be &lt;obj&gt; and will be returned AS the plugin. If the return value is not true, then nothing will be returned as a plugin.</p> <h2>METHODs</h2> <h3>search_path</h3>
<p>The method &quot;search_path&quot; is exported into you namespace as well. You can call that at any time to change or replace the search_path.</p>

<pre>    $self-&gt;search_path( add =&gt; &quot;New::Path&quot; ); # add
    $self-&gt;search_path( new =&gt; &quot;New::Path&quot; ); # replace
</pre> <h2>BEHAVIOUR UNDER TEST ENVIRONMENT</h2>
<p>In order to make testing reliable we exclude anything not from blib if blib.pm is in %INC.</p>
<p>However if the module being tested used another module that itself used &quot;Module::Pluggable&quot; then the second module would fail. This was fixed by checking to see if the caller had (^|/)blib/ in their filename.</p>
<p>There's an argument that this is the wrong behaviour and that modules should explicitly trigger this behaviour but that particular code has been around for 7 years now and I'm reluctant to change the default behaviour.</p>
<p>You can now (as of version 4.1) force Module::Pluggable to look outside blib in a test environment by doing either</p>

<pre>        require Module::Pluggable;
        $Module::Pluggable::FORCE_SEARCH_ALL_PATHS = 1;
        import Module::Pluggable;
</pre>
<p>or</p>

<pre>        use Module::Pluggable force_search_all_paths =&gt; 1;
</pre> <h2>@INC hooks and App::FatPacker</h2>
<p>If a module's @INC has a hook and that hook is an object which has a files() method then we will try and require those files too. See &quot;t/26inc_hook.t&quot; for an example.</p>
<p>This has allowed App::FatPacker (as of version 0.10.0) to provide support for Module::Pluggable.</p>
<p>This should also, theoretically, allow someone to modify PAR to do the same thing.</p> <h2>Module::Require recommended</h2>
<p>Up until version 5.2 Module::Pluggable used a string &quot;eval&quot; to require plugins.</p>
<p>This has now been changed to optionally use Module::Runtime and it's &quot;require_module&quot; method when available and fall back to using a path based &quot;require&quot; when not.</p>
<p>It's recommended, but not required, that you install Module::Runtime.</p> <h2>FUTURE PLANS</h2>
<p>This does everything I need and I can't really think of any other features I want to add. Famous last words of course (not least because we're up to version 5.0 at the time of writing).</p>
<p>However suggestions (and patches) are always welcome.</p> <h2>DEVELOPMENT</h2>
<p>The master repo for this module is at</p>
<p>https://github.com/simonwistow/Module-Pluggable</p> <h2>AUTHOR</h2>
<p>Simon Wistow &lt;simon@thegestalt.org&gt;</p> <h2>COPYING</h2>
<p>Copyright, 2006 Simon Wistow</p>
<p>Distributed under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p>File::Spec, File::Find, File::Basename, Class::Factory::Util, Module::Pluggable::Ordered</p>
