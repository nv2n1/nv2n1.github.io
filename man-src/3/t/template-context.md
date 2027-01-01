---
title: "Template::Context(3)"
name: "template-context"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-context/"
description: "Template::Context – Runtime context in which templates are processed"
---

<p>Template::Context – Runtime context in which templates are processed</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Context;
    # constructor
    $context = Template::Context-&gt;new(\%config)
        || die $Template::Context::ERROR;
    # fetch (load and compile) a template
    $template = $context-&gt;template($template_name);
    # fetch (load and instantiate) a plugin object
    $plugin = $context-&gt;plugin($name, \@args);
    # fetch (return or create) a filter subroutine
    $filter = $context-&gt;filter($name, \@args, $alias);
    # process/include a template, errors are thrown via die()
    $output = $context-&gt;process($template, \%vars);
    $output = $context-&gt;include($template, \%vars);
    # raise an exception via die()
    $context-&gt;throw($error_type, $error_message, \$output_buffer);
    # catch an exception, clean it up and fix output buffer
    $exception = $context-&gt;catch($exception, \$output_buffer);
    # save/restore the stash to effect variable localisation
    $new_stash = $context-&gt;localise(\%vars);
    $old_stash = $context-&gt;delocalise();
    # add new BLOCK or FILTER definitions
    $context-&gt;define_block($name, $block);
    $context-&gt;define_filter($name, \&amp;filtersub, $is_dynamic);
    # reset context, clearing any imported BLOCK definitions
    $context-&gt;reset();
    # methods for accessing internal items
    $stash     = $context-&gt;stash();
    $tflag     = $context-&gt;trim();
    $epflag    = $context-&gt;eval_perl();
    $providers = $context-&gt;templates();
    $providers = $context-&gt;plugins();
    $providers = $context-&gt;filters();
    ...</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Context&quot; module defines an object class for representing a runtime context in which templates are processed. It provides an interface to the fundamental operations of the Template Toolkit processing engine through which compiled templates (i.e. Perl code constructed from the template source) can process templates, load plugins and filters, raise exceptions and so on.</p>
<p>A default &quot;Template::Context&quot; object is created by the Template module. Any &quot;Template::Context&quot; options may be passed to the Template <b>new()</b> constructor method and will be forwarded to the &quot;Template::Context&quot; constructor.</p>

<pre>    use Template;
    my $template = Template-&gt;new({
        TRIM      =&gt; 1,
        EVAL_PERL =&gt; 1,
        BLOCKS    =&gt; {
            header =&gt; 'This is the header',
            footer =&gt; 'This is the footer',
        },
    });
</pre>
<p>Similarly, the &quot;Template::Context&quot; constructor will forward all configuration parameters onto other default objects (e.g. Template::Provider, Template::Plugins, Template::Filters, etc.) that it may need to instantiate.</p>

<pre>    $context = Template::Context-&gt;new({
        INCLUDE_PATH =&gt; '/home/abw/templates', # provider option
        TAG_STYLE    =&gt; 'html',                # parser option
    });
</pre>
<p>A &quot;Template::Context&quot; object (or subclass) can be explicitly instantiated and passed to the Template <b>new()</b> constructor method as the &quot;CONTEXT&quot; configuration item.</p>

<pre>    use Template;
    use Template::Context;
    my $context  = Template::Context-&gt;new({ TRIM =&gt; 1 });
    my $template = Template-&gt;new({ CONTEXT =&gt; $context });
</pre>
<p>The Template module uses the Template::Config <b>context()</b> factory method to create a default context object when required. The $Template::Config::CONTEXT package variable may be set to specify an alternate context module. This will be loaded automatically and its <b>new()</b> constructor method called by the <b>context()</b> factory method when a default context object is required.</p>

<pre>    use Template;
    $Template::Config::CONTEXT = 'MyOrg::Template::Context';
    my $template = Template-&gt;new({
        EVAL_PERL   =&gt; 1,
        EXTRA_MAGIC =&gt; 'red hot',  # your extra config items
        ...
    });
</pre> <h2>METHODS</h2> <h3>new(\%params)</h3>
<p>The new() constructor method is called to instantiate a &quot;Template::Context&quot; object. Configuration parameters may be specified as a HASH reference or as a list of &quot;name =&gt; value&quot; pairs.</p>

<pre>    my $context = Template::Context-&gt;new({
        INCLUDE_PATH =&gt; 'header',
        POST_PROCESS =&gt; 'footer',
    });
    my $context = Template::Context-&gt;new( EVAL_PERL =&gt; 1 );
</pre>
<p>The new() method returns a &quot;Template::Context&quot; object or &quot;undef&quot; on error. In the latter case, a relevant error message can be retrieved by the <b>error()</b> class method or directly from the $Template::Context::ERROR package variable.</p>

<pre>    my $context = Template::Context-&gt;new(\%config)
        || die Template::Context-&gt;error();
    my $context = Template::Context-&gt;new(\%config)
        || die $Template::Context::ERROR;
</pre>
<p>The following configuration items may be specified. Please see Template::Manual::Config for further details.</p>
<p><i>VARIABLES</i></p>
<p>The VARIABLES option can be used to specify a hash array of template variables.</p>

<pre>    my $context = Template::Context-&gt;new({
        VARIABLES =&gt; {
            title   =&gt; 'A Demo Page',
            author  =&gt; 'Joe Random Hacker',
            version =&gt; 3.14,
        },
    };
</pre>
<p><i>BLOCKS</i></p>
<p>The BLOCKS option can be used to pre-define a default set of template blocks.</p>

<pre>    my $context = Template::Context-&gt;new({
        BLOCKS =&gt; {
            header  =&gt; 'The Header.  [% title %]',
            footer  =&gt; sub { return $some_output_text },
            another =&gt; Template::Document-&gt;new({ ... }),
        },
    });
</pre>
<p><i>VIEWS</i></p>
<p>The VIEWS option can be used to pre-define one or more Template::View objects.</p>

<pre>    my $context = Template::Context-&gt;new({
        VIEWS =&gt; [
            bottom =&gt; { prefix =&gt; 'bottom/' },
            middle =&gt; { prefix =&gt; 'middle/', base =&gt; 'bottom' },
            top    =&gt; { prefix =&gt; 'top/',    base =&gt; 'middle' },
        ],
    });
</pre>
<p><i>TRIM</i></p>
<p>The TRIM option can be set to have any leading and trailing whitespace automatically removed from the output of all template files and &quot;BLOCK&quot;s.</p>
<p>example:</p>

<pre>    [% BLOCK foo %]
    Line 1 of foo
    [% END %]
    before
    [% INCLUDE foo %]
    after
</pre>
<p>output:</p>

<pre>    before
    Line 1 of foo
    after
</pre>
<p><i>EVAL_PERL</i></p>
<p>The EVAL_PERL is used to indicate if &quot;PERL&quot; and/or &quot;RAWPERL&quot; blocks should be evaluated. It is disabled by default.</p>
<p><i>RECURSION</i></p>
<p>The RECURSION can be set to allow templates to recursively process themselves, either directly (e.g. template &quot;foo&quot; calls &quot;INCLUDE foo&quot;) or indirectly (e.g. &quot;foo&quot; calls &quot;INCLUDE bar&quot; which calls &quot;INCLUDE foo&quot;).</p>
<p><i>LOAD_TEMPLATES</i></p>
<p>The LOAD_TEMPLATES option can be used to provide a reference to a list of Template::Provider objects or sub-classes thereof which will take responsibility for loading and compiling templates.</p>

<pre>    my $context = Template::Context-&gt;new({
        LOAD_TEMPLATES =&gt; [
            MyOrg::Template::Provider-&gt;new({ ... }),
            Template::Provider-&gt;new({ ... }),
        ],
    });
</pre>
<p><i>LOAD_PLUGINS</i></p>
<p>The LOAD_PLUGINS options can be used to specify a list of provider objects responsible for loading and instantiating template plugin objects.</p>

<pre>    my $context = Template::Context-&gt;new({
        LOAD_PLUGINS =&gt; [
            MyOrg::Template::Plugins-&gt;new({ ... }),
            Template::Plugins-&gt;new({ ... }),
        ],
    });
</pre>
<p><i>LOAD_FILTERS</i></p>
<p>The LOAD_FILTERS option can be used to specify a list of provider objects for returning and/or creating filter subroutines.</p>

<pre>    my $context = Template::Context-&gt;new({
        LOAD_FILTERS =&gt; [
            MyTemplate::Filters-&gt;new(),
            Template::Filters-&gt;new(),
        ],
    });
</pre>
<p><i>STASH</i></p>
<p>The STASH option can be used to specify a Template::Stash object or sub-class which will take responsibility for managing template variables.</p>

<pre>    my $stash = MyOrg::Template::Stash-&gt;new({ ... });
    my $context = Template::Context-&gt;new({
        STASH =&gt; $stash,
    });
</pre>
<p><i>DEBUG</i></p>
<p>The DEBUG option can be used to enable various debugging features of the Template::Context module.</p>

<pre>    use Template::Constants qw( :debug );
    my $template = Template-&gt;new({
        DEBUG =&gt; DEBUG_CONTEXT | DEBUG_DIRS,
    });
</pre> <h3>template($name)</h3>
<p>Returns a compiled template by querying each of the LOAD_TEMPLATES providers (instances of Template::Provider, or sub-class) in turn.</p>

<pre>    $template = $context-&gt;template('header');
</pre>
<p>On error, a Template::Exception object of type '&quot;file&quot;' is thrown via die(). This can be caught by enclosing the call to template() in an &quot;eval&quot; block and examining $@.</p>

<pre>    eval { $template = $context-&gt;template('header') };
    if ($@) {
        print &quot;failed to fetch template: $@\n&quot;;
    }
</pre> <h3>plugin($name, \@args)</h3>
<p>Instantiates a plugin object by querying each of the LOAD_PLUGINS providers. The default LOAD_PLUGINS provider is a Template::Plugins object which attempts to load plugin modules, according the various configuration items such as PLUGIN_BASE, LOAD_PERL, etc., and then instantiate an object via <b>new()</b>. A reference to a list of constructor arguments may be passed as the second parameter. These are forwarded to the plugin constructor.</p>
<p>Returns a reference to a plugin (which is generally an object, but doesn't have to be). Errors are thrown as Template::Exception objects with the type set to '&quot;plugin&quot;'.</p>

<pre>    $plugin = $context-&gt;plugin('DBI', 'dbi:msql:mydbname');
</pre> <h3>filter($name, \@args, $alias)</h3>
<p>Instantiates a filter subroutine by querying the LOAD_FILTERS providers. The default LOAD_FILTERS provider is a Template::Filters object.</p>
<p>Additional arguments may be passed by list reference along with an optional alias under which the filter will be cached for subsequent use. The filter is cached under its own $name if $alias is undefined. Subsequent calls to filter($name) will return the cached entry, if defined. Specifying arguments bypasses the caching mechanism and always creates a new filter. Errors are thrown as Template::Exception objects with the type set to '&quot;filter&quot;'.</p>

<pre>    # static filter (no args)
    $filter = $context-&gt;filter('html');
    # dynamic filter (args) aliased to 'padright'
    $filter = $context-&gt;filter('format', '%60s', 'padright');
    # retrieve previous filter via 'padright' alias
    $filter = $context-&gt;filter('padright');
</pre> <h3>process($template, \%vars)</h3>
<p>Processes a template named or referenced by the first parameter and returns the output generated. An optional reference to a hash array may be passed as the second parameter, containing variable definitions which will be set before the template is processed. The template is processed in the current context, with no localisation of variables performed. Errors are thrown as Template::Exception objects via die().</p>

<pre>    $output = $context-&gt;process('header', { title =&gt; 'Hello World' });
</pre> <h3>include($template, \%vars)</h3>
<p>Similar to <b>process()</b>, but using localised variables. Changes made to any variables will only persist until the include() method completes.</p>

<pre>    $output = $context-&gt;include('header', { title =&gt; 'Hello World' });
</pre> <h3>insert($template)</h3>
<p>This method returns the source content of a template file without performing any evaluation. It is used to implement the &quot;INSERT&quot; directive.</p> <h3>throw($error_type, $error_message, \$output)</h3>
<p>Raises an exception in the form of a Template::Exception object by calling die(). This method may be passed a reference to an existing Template::Exception object; a single value containing an error message which is used to instantiate a Template::Exception of type '&quot;undef&quot;'; or a pair of values representing the exception &quot;type&quot; and &quot;info&quot; from which a Template::Exception object is instantiated. e.g.</p>

<pre>    $context-&gt;throw($exception);
    $context-&gt;throw(&quot;I'm sorry Dave, I can't do that&quot;);
    $context-&gt;throw('denied', &quot;I'm sorry Dave, I can't do that&quot;);
</pre>
<p>The optional third parameter may be a reference to the current output buffer. This is then stored in the exception object when created, allowing the catcher to examine and use the output up to the point at which the exception was raised.</p>

<pre>    $output .= 'blah blah blah';
    $output .= 'more rhubarb';
    $context-&gt;throw('yack', 'Too much yacking', \$output);
</pre> <h3>catch($exception, \$output)</h3>
<p>Catches an exception thrown, either as a reference to a Template::Exception object or some other value. In the latter case, the error string is promoted to a Template::Exception object of '&quot;undef&quot;' type. This method also accepts a reference to the current output buffer which is passed to the Template::Exception constructor, or is appended to the output buffer stored in an existing Template::Exception object, if unique (i.e. not the same reference). By this process, the correct state of the output buffer can be reconstructed for simple or nested throws.</p> <h3>define_block($name, $block)</h3>
<p>Adds a new block definition to the internal BLOCKS cache. The first argument should contain the name of the block and the second a reference to a Template::Document object or template sub-routine, or template text which is automatically compiled into a template sub-routine.</p>
<p>Returns a true value (the sub-routine or Template::Document reference) on success or undef on failure. The relevant error message can be retrieved by calling the <b>error()</b> method.</p> <h3>define_filter($name, \&amp;filter, $is_dynamic)</h3>
<p>Adds a new filter definition by calling the <b>store()</b> method on each of the LOAD_FILTERS providers until accepted (in the usual case, this is accepted straight away by the one and only Template::Filters provider). The first argument should contain the name of the filter and the second a reference to a filter subroutine. The optional third argument can be set to any true value to indicate that the subroutine is a dynamic filter factory.</p>
<p>Returns a true value or throws a '&quot;filter&quot;' exception on error.</p> <h3>define_vmethod($type, $name, $code)</h3>
<p>This method is a wrapper around the Template::Stash <b>define_vmethod()</b> method. It can be used to define new virtual methods.</p>

<pre>    # define a new scalar (item) virtual method
    $context-&gt;define_vmethod(
        item =&gt; ucfirst =&gt; sub {
            my $text = shift;
            return ucfirst $text;
        }
    )
</pre> <h3>define_view($name, \%params)</h3>
<p>This method allows you to define a named view.</p>

<pre>    $context-&gt;define_view(
        my_view =&gt; {
            prefix =&gt; 'my_templates/'
        }
    );
</pre>
<p>The view is then accessible as a template variable.</p>

<pre>    [% my_view.print(some_data) %]
</pre> <h3>define_views($views)</h3>
<p>This method allows you to define multiple named views. A reference to a hash array or list reference should be passed as an argument.</p>

<pre>    $context-&gt;define_view({     # hash reference
        my_view_one =&gt; {
            prefix =&gt; 'my_templates_one/'
        },
        my_view_two =&gt; {
            prefix =&gt; 'my_templates_two/'
        }
    });
</pre>
<p>If you're defining multiple views of which one or more are based on other views in the same definition then you should pass them as a list reference. This ensures that they get created in the right order (Perl does not preserve the order of items defined in a hash reference so you can't guarantee that your base class view will be defined before your subclass view).</p>

<pre>    $context-&gt;define_view([     # list referenence
        my_view_one =&gt; {
            prefix =&gt; 'my_templates_one/'
        },
        my_view_two =&gt; {
            prefix =&gt; 'my_templates_two/' ,
            base   =&gt; 'my_view_one',
        }
    ]);
</pre>
<p>The views are then accessible as template variables.</p>

<pre>    [% my_view_one.print(some_data) %]
    [% my_view_two.print(some_data) %]
</pre>
<p>See also the VIEWS option.</p> <h3><b>stash()</b></h3>
<p>This method returns the Template::Stash object used internally to manage template variables.</p> <h3>localise(\%vars)</h3>
<p>Clones the stash to create a context with localised variables. Returns a reference to the newly cloned stash object which is also stored internally.</p>

<pre>    $stash = $context-&gt;localise();
</pre> <h3><b>delocalise()</b></h3>
<p>Restore the stash to its state prior to localisation.</p>

<pre>    $stash = $context-&gt;delocalise();
</pre> <h3>visit(\%blocks)</h3>
<p>This method is called by Template::Document objects immediately before they process their content. It is called to register any local &quot;BLOCK&quot; definitions with the context object so that they may be subsequently delivered on request.</p> <h3><b>leave()</b></h3>
<p>Compliment to the <b>visit()</b> method. Called by Template::Document objects immediately after they process their content.</p> <h3><b>view()</b></h3>
<p>This method creates a Template::View object bound to the context.</p> <h3><b>reset()</b></h3>
<p>Clears the local BLOCKS cache of any &quot;BLOCK&quot; definitions. Any initial set of BLOCKS specified as a configuration item to the constructor will be reinstated.</p> <h3>debugging($flag, @args)</h3>
<p>This method is used to control debugging output. It is used to implement the DEBUG directive.</p>
<p>The first argument can be &quot;on&quot; or &quot;off&quot; to enable or disable debugging respectively. The numerical values 0 and 1 can also be used if you prefer.</p>

<pre>    $context-&gt;debugging('on');
</pre>
<p>Alternately, the first argument can be &quot;format&quot; to define a new debug message format. The second argument should be the format string which can contain any of the $file, $line or $text symbols to indicate where the relevant values should be inserted.</p>

<pre>    # note single quotes to prevent interpolated of variables
    $context-&gt;debugging( format =&gt; '## $file line $line: $text' );
</pre>
<p>The final use of this method is to generate debugging messages themselves. The first argument should be &quot;msg&quot;, followed by a reference to a hash array of value to insert into the debugging format string.</p>

<pre>    $context-&gt;debugging(
        msg =&gt; {
            line =&gt; 20,
            file =&gt; 'example.tt',
            text =&gt; 'Trampoline! Trampoline!',
        }
    );
</pre> <h3>AUTOLOAD</h3>
<p>An &quot;AUTOLOAD&quot; method provides access to context configuration items.</p>

<pre>    $stash     = $context-&gt;stash();
    $tflag     = $context-&gt;trim();
    $epflag    = $context-&gt;eval_perl();
    ...
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Document, Template::Exception, Template::Filters, Template::Plugins, Template::Provider, Template::Service, Template::Stash</p>
