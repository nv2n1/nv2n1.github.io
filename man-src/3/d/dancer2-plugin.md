---
title: "Dancer2::Plugin(3)"
name: "dancer2-plugin"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-plugin/"
description: "Dancer2::Plugin – base class for Dancer2 plugins"
---

<p>Dancer2::Plugin – base class for Dancer2 plugins</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<p>The plugin itself:</p><pre><code>    package Dancer2::Plugin::Polite;
    use strict;
    use warnings;
    use Dancer2::Plugin;
    has smiley =&gt; (
        is =&gt; 'ro',
        default =&gt; sub {
            $_[0]-&gt;config-&gt;{smiley} || ':-)'
        }
    );
    plugin_keywords 'add_smileys';
    sub BUILD {
        my $plugin = shift;
        $plugin-&gt;app-&gt;add_hook( Dancer2::Core::Hook-&gt;new(
            name =&gt; 'after',
            code =&gt; sub { $_[0]-&gt;content( $_[0]-&gt;content . " ... please?" ) }
        ));
        $plugin-&gt;app-&gt;add_route(
            method =&gt; 'get',
            regexp =&gt; '/goodbye',
            code   =&gt; sub {
                my $app = shift;
                'farewell, ' . $app-&gt;request-&gt;params-&gt;{name};
            },
        );
    }
    sub add_smileys {
        my( $plugin, $text ) = @_;
        $text =~ s/ (?&lt;= \. ) / $plugin-&gt;smiley /xeg;
        return $text;
    }
    1;</code></pre><p>then to load into the app:</p><pre><code>    package MyApp;
    use strict;
    use warnings;
    use Dancer2;
    BEGIN { # would usually be in config.yml
        set plugins =&gt; {
            Polite =&gt; {
                smiley =&gt; '8-D',
            },
        };
    }
    use Dancer2::Plugin::Polite;
    get '/' =&gt; sub {
        add_smileys( 'make me a sandwich.' );
    };
    1;</code></pre><h2>DESCRIPTION</h2> <h3>Writing the plugin</h3>
<p><i>&quot;use Dancer2::Plugin&quot;</i><i></i></p>
<p>The plugin must begin with</p>

<pre>    use Dancer2::Plugin;
</pre>
<p>which will turn the package into a Moo class that inherits from Dancer2::Plugin. The base class provides the plugin with two attributes: &quot;app&quot;, which is populated with the Dancer2 app object for which the plugin is being initialized for, and &quot;config&quot; which holds the plugin section of the application configuration.</p>
<p><i>Modifying the app at building time</i></p>
<p>If the plugin needs to tinker with the application -- add routes or hooks, for example -- it can do so within its BUILD() function.</p>

<pre>    sub BUILD {
        my $plugin = shift;
        $plugin-&gt;app-&gt;add_route( ... );
    }
</pre>
<p><i>Adding keywords</i></p>
<p>Via &quot;plugin_keywords&quot;</p>
<p>Keywords that the plugin wishes to export to the Dancer2 app can be defined via the &quot;plugin_keywords&quot; keyword:</p>

<pre>    plugin_keywords qw/
        add_smileys
        add_sad_kitten
    /;
</pre>
<p>Each of the keyword will resolve to the class method of the same name. When invoked as keyword, it'll be passed the plugin object as its first argument.</p>

<pre>    sub add_smileys {
        my( $plugin, $text ) = @_;
        return join ' ', $text, $plugin-&gt;smiley;
    }
    # and then in the app
    get '/' =&gt; sub {
        add_smileys( &quot;Hi there!&quot; );
    };
</pre>
<p>You can also pass the functions directly to &quot;plugin_keywords&quot;.</p>

<pre>    plugin_keywords
        add_smileys =&gt; sub {
            my( $plugin, $text ) = @_;
            $text =~ s/ (?&lt;= \. ) / $plugin-&gt;smiley /xeg;
            return $text;
        },
        add_sad_kitten =&gt; sub { ... };
</pre>
<p>Or a mix of both styles. We're easy that way:</p>

<pre>    plugin_keywords
        add_smileys =&gt; sub {
            my( $plugin, $text ) = @_;
            $text =~ s/ (?&lt;= \. ) / $plugin-&gt;smiley /xeg;
            return $text;
        },
        'add_sad_kitten';
    sub add_sad_kitten {
        ...;
    }
</pre>
<p>If you want several keywords to be synonyms calling the same function, you can list them in an arrayref. The first function of the list is taken to be the &quot;real&quot; method to link to the keywords.</p>

<pre>    plugin_keywords [qw/ add_smileys add_happy_face /];
    sub add_smileys { ... }
</pre>
<p>Calls to &quot;plugin_keywords&quot; are cumulative.</p>
<p>Via the &quot;:PluginKeyword&quot; function attribute</p>
<p>For perl 5.12 and higher, keywords can also be defined by adding the &quot;:PluginKeyword&quot; attribute to the function you wish to export.</p>
<p>For Perl 5.10, the export triggered by the sub attribute comes too late in the game, and the keywords won't be exported in the application namespace.</p>

<pre>    sub foo :PluginKeyword { ... }
    sub bar :PluginKeyword( baz quux ) { ... }
    # equivalent to
    sub foo { ... }
    sub bar { ... }
    plugin_keywords 'foo', [ qw/ baz quux / ] =&gt; \&amp;bar;
</pre>
<p>For an attribute</p>
<p>You can also turn an attribute of the plugin into a keyword.</p>

<pre>    has foo =&gt; (
        is =&gt; 'ro',
        plugin_keyword =&gt; 1,  # keyword will be 'foo'
    );
    has bar =&gt; (
        is =&gt; 'ro',
        plugin_keyword =&gt; 'quux',  # keyword will be 'quux'
    );
    has baz =&gt; (
        is =&gt; 'ro',
        plugin_keyword =&gt; [ 'baz', 'bazz' ],  # keywords will be 'baz' and 'bazz'
    );
</pre>
<p><i>Accessing the plugin configuration</i></p>
<p>The plugin configuration is available via the config() method.</p>

<pre>    sub BUILD {
        my $plugin = shift;
        if ( $plugin-&gt;config-&gt;{feeling_polite} ) {
            $plugin-&gt;app-&gt;add_hook( Dancer2::Core::Hook-&gt;new(
                name =&gt; 'after',
                code =&gt; sub { $_[0]-&gt;content( $_[0]-&gt;content . &quot; ... please?&quot; ) }
            ));
        }
    }
</pre>
<p><i>Getting default values from config file</i></p>
<p>Since initializing a plugin with either a default or a value passed via the configuration file, like</p>

<pre>    has smiley =&gt; (
        is =&gt; 'ro',
        default =&gt; sub {
            $_[0]-&gt;config-&gt;{smiley} || ':-)'
        }
    );
</pre>
<p>&quot;Dancer2::Plugin&quot; allows for a &quot;from_config&quot; key in the attribute definition. Its value is the plugin configuration key that will be used to initialize the attribute.</p>
<p>If it's given the value 1, the name of the attribute will be taken as the configuration key.</p>
<p>Nested hash keys can also be referred to using a dot notation.</p>
<p>If the plugin configuration has no value for the given key, the attribute default, if specified, will be honored.</p>
<p>If the key is given a coderef as value, it's considered to be a &quot;default&quot; value combo:</p>

<pre>    has foo =&gt; (
        is =&gt; 'ro',
        from_config =&gt; sub { 'my default' },
    );
    # equivalent to
    has foo =&gt; (
        is =&gt; 'ro',
        from_config =&gt; 'foo',
        default =&gt; sub { 'my default' },
    );
</pre>
<p>For example:</p>

<pre>    # in config.yml
    plugins:
        Polite:
            smiley: ':-)'
            greeting:
                casual: Hi!
                formal: How do you do?
    # in the plugin
    has smiley =&gt; (             # will be ':-)'
        is          =&gt; 'ro',
        from_config =&gt; 1,
        default     =&gt; sub { ':-(' },
    );
    has casual_greeting =&gt; (    # will be 'Hi!'
        is          =&gt; 'ro',
        from_config =&gt; 'greeting.casual',
    );
    has apology =&gt; (            # will be 'sorry'
        is          =&gt; 'ro',
        from_config =&gt; 'apology',
        default     =&gt; sub { 'sorry' },
    )
    has closing =&gt; (            # will be 'See ya!'
        is =&gt; 'ro',
        from_config =&gt; sub { 'See ya!' },
    );
</pre>
<p><i>Config becomes immutable</i></p>
<p>The plugin's &quot;config&quot; attribute is loaded lazily on the first call to &quot;config&quot;. After this first call &quot;config&quot; becomes immutable so you cannot do the following in a test:</p>

<pre>    use Dancer2;
    use Dancer2::Plugin::FooBar;
    set plugins =&gt; {
        FooBar =&gt; {
            wibble =&gt; 1,  # this is OK
        },
    };
    flibble(45);          # plugin keyword called which causes config read
    
    set plugins =&gt; {
        FooBar =&gt; {
            wibble =&gt; 0,  # this will NOT change plugin config
        },
    };
</pre>
<p><i>Accessing the parent Dancer app</i></p>
<p>If the plugin is instantiated within a Dancer app, it'll be accessible via the method app().</p>

<pre>    sub BUILD {
        my $plugin = shift;
        $plugin-&gt;app-&gt;add_route( ... );
    }
</pre>
<p>To use Dancer's DSL in your plugin:</p>

<pre>    $self-&gt;dsl-&gt;debug( “Hi! I’m logging from your plugin!” );
</pre>
<p>See &quot;DSL KEYWORDS&quot; in Dancer2::Manual for a full list of Dancer2 DSL.</p> <h3>Using the plugin within the app</h3>
<p>A plugin is loaded via</p>

<pre>    use Dancer2::Plugin::Polite;
</pre>
<p>The plugin will assume that it's loading within a Dancer module and will automatically register itself against its app() and export its keywords to the local namespace. If you don't want this to happen, specify that you don't want anything imported via empty parentheses when &quot;use&quot;ing the module:</p>

<pre>    use Dancer2::Plugin::Polite ();
</pre> <h3>Plugins using plugins</h3>
<p>It's easy to use plugins from within a plugin:</p>

<pre>    package Dancer2::Plugin::SourPuss;
    
    use Dancer2::Plugin; 
    use Dancer2::Plugin::Polite; 
    
    sub my_keyword { my $smiley = smiley(); } 
    1;
</pre>
<p>This does not export smiley() into your application - it is only available from within your plugin. However, from the example above, you can wrap DSL from other plugins and make it available from your plugin.</p> <h3>Utilizing other plugins</h3>
<p>You can use the &quot;find_plugin&quot; to locate other plugins loaded by the user, in order to use them, or their information, directly:</p>

<pre>    # MyApp.pm
    use Dancer2;
    use Dancer2::Plugin::Foo;
    use Dancer2::Plugin::Bar;
    # Dancer2::Plugin::Bar;
    ...
    sub my_keyword {
        my $self = shift;
        my $foo  = $self-&gt;find_plugin('Dancer2::Plugin::Foo')
            or $self-&gt;dsl-&gt;send_error('Could not find Foo');
        return $foo-&gt;foo_keyword(...);
    }
</pre> <h3>Hooks</h3>
<p>New plugin hooks are declared via &quot;plugin_hooks&quot;.</p>

<pre>    plugin_hooks 'my_hook', 'my_other_hook';
</pre>
<p>Hooks are prefixed with &quot;plugin.plugin_name&quot;. So the plugin &quot;my_hook&quot; coming from the plugin &quot;Dancer2::Plugin::MyPlugin&quot; will have the hook name &quot;plugin.myplugin.my_hook&quot;.</p>
<p>Hooks are executed within the plugin by calling them via the associated <i>app</i>.</p>

<pre>    $plugin-&gt;execute_plugin_hook( 'my_hook' );
</pre>
<p>You can also call any other hook if you provide the full name using the &quot;execute_hook&quot; method:</p>

<pre>    $plugin-&gt;app-&gt;execute_hook( 'core.app.route_exception' );
</pre>
<p>Or using their alias:</p>

<pre>    $plugin-&gt;app-&gt;execute_hook( 'on_route_exception' );
</pre>
<p><b>Note:</b> If your plugin consumes a plugin that declares any hooks, those hooks are added to your application, even though DSL is not.</p> <h3>Writing Test Gotchas</h3>
<p><i>Constructor for Dancer2::Plugin::Foo has been inlined and cannot be updated</i></p>
<p>You'll usually get this one because you are defining both the plugin and app in your test file, and the runtime creation of Moo's attributes happens after the compile-time import voodoo dance.</p>
<p>To get around this nightmare, wrap your plugin definition in a &quot;BEGIN&quot; block.</p>

<pre>    BEGIN {
        package Dancer2::Plugin::Foo;
        use Dancer2::Plugin;
            has bar =&gt; (
                is =&gt; 'ro',
                from_config =&gt; 1,
            );
            plugin_keywords qw/ bar /;
    }
    {
        package MyApp;
        use Dancer2;
        use Dancer2::Plugin::Foo;
        bar();
    }
</pre>
<p><i>You cannot overwrite a locally defined method (bar) with a reader</i></p>
<p>If you set an object attribute of your plugin to be a keyword as well, you need to call &quot;plugin_keywords&quot; after the attribute definition.</p>

<pre>    package Dancer2::Plugin::Foo;
    use Dancer2::Plugin;
    has bar =&gt; (
        is =&gt; 'ro',
    );
    plugin_keywords 'bar';
</pre>
<p><i>Coverage for Dancer2::Plugin::&lt;Name&gt; is 0.0%, with 15 naked subroutines</i></p>
<p>To avoid errors caused by missing pod for private plugin methods, write your pod coverage test like so:</p>

<pre>    pod_coverage_ok(
        &quot;Dancer2::Plugin::MyAwesomePlugin&quot;, {
            also_private =&gt; [
                qw/
                  BUILDARGS BUILD ClassHooks PluginKeyword dancer_app
                  execute_plugin_hook hook keywords on_plugin_import plugin_args
                  plugin_setting realms realm realm_providers register register_hook
                  register_plugin request var
                  /
            ]
        });
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
