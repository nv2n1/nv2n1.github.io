---
title: "App::Yath::Options(3)"
name: "app-yath-options"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-options/"
description: "App::Yath::Options – Tools for defining and tracking yath CLI options."
---

<p>App::Yath::Options – Tools for defining and tracking yath CLI options.</p> <h2>DESCRIPTION</h2>
<p>This class represents a collection of options, and holds the logic for processing them. This package also exports sugar to help you define options.</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Options;
    use App::Yath::Options;
    # This package now has a package instance of options, which can be obtained
    # via the options() method.
    my $options = __PACKAGE__-&gt;options;
    # We can include options from other packages
    include_options(
        'Package::With::Options::A',
        'Package::With::Options::B',
        ...,
    );
    # Define an option group with some options
    option_group { %common_fields } =&gt; sub {
        # Define an option
        option foo =&gt; (
            type =&gt; 's',
            default =&gt; "FOOOOOOO",
            category =&gt; 'foo',
            description =&gt; "This is foo"
            long_examples =&gt; [' value'],
            ...
        );
        option bar =&gt; ( ... );
        ...
    };
    # Action to call right after options are parsed.
    post sub {
        my %params = @_;
        ...
    };</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$opts = <b>options()</b></dt> 
 
<dt>$opts = $class-&gt;<b>options()</b></dt> 
<dd>This returns the options instance associated with your package.</dd> 
<dt>include_options(@CLASSES)</dt> 
<dd>This lets you include options defined in other packages.</dd> 
<dt>option_group \%COMMON_FIELDS =&gt; sub { ... }</dt> 
<dd>An option group is simply a block where all calls to option() will have common fields added automatically, this makes it easier to define multiple options that share common fields. Common fields can be overridden inside the option definition. <p>These are both equivalent:</p>  <pre>    # Using option group
    option_group { category =&gt; 'foo', prefix =&gt; 'foo' } =&gt; sub {
        option a =&gt; (type =&gt; 'b');
        option b =&gt; (type =&gt; 's');
    };
    # Not using option group
    option a =&gt; (type =&gt; 'b', category =&gt; 'foo', prefix =&gt; 'foo');
    option b =&gt; (type =&gt; 's', category =&gt; 'foo', prefix =&gt; 'foo');
    </pre> </dd> 
<dt>option TITLE =&gt; %FIELDS</dt> 
<dd>Define an option. The first argument is the &quot;title&quot; attribute for the new option, all other arguments should be attribute/value pairs used to construct the option. See App::Yath::Option for the documentation of attributes.</dd> 
<dt>post sub { ... }</dt> 
 
<dt>post $weight =&gt; sub { ... }</dt> 
<dd>&quot;post&quot; callbacks are run after all command line arguments have been processed. This is a place to verify the result of several options combined, sanity check, or even add short-circuit behavior. This is how the &quot;--help&quot; and &quot;--show-opts&quot; options are implemented. <p>If no $weight is specified then 0 is used. &quot;post&quot; callbacks or sorted based on weight with higher values being run later.</p> </dd>
</dl> <h2>OPTIONS INSTANCES</h2>
<p>In general you should not be using the options instance directly. Options instances are mostly an implementation detail that should be treated as a black box. There are however a few valid reasons to interact with them directly. In those cases there are a few public attributes/methods you can work with. This section documents the public interface.</p> <h3>ATTRIBUTES</h3>
<p>This section only lists attributes that may be useful to people working with options instances. There are a lot of internal (to yath) attributes that are implementation details that are not listed here. Attributes not listed here are not intended for external use and may change at any time.</p>
<dl> 
<dt>$arrayref = $options-&gt;all</dt> 
<dd>Arrayref containing all the App::Yath::Option instances in the options instance.</dd> 
<dt>$settings = $options-&gt;settings</dt> 
<dd>Get the Test2::Harness::Settings instance.</dd> 
<dt>$arrayref = $options-&gt;args</dt> 
<dd>Get the reference to the list of command line arguments. This list is modified as arguments are processed, there are no guarentees about what is in here at any given stage of argument processing.</dd> 
<dt>$class_name = $options-&gt;command_class</dt> 
<dd>If yath has determined what command is being executed this will be populated with that command class. This will be undefined if the class has not been determined yet.</dd> 
<dt>$arrayref = $options-&gt;used_plugins</dt> 
<dd>This is a list of all plugins who's options have been used. Plugins may appear more than once.</dd> 
<dt>$hashref = $options-&gt;included</dt> 
<dd>A hashref where every key is a package who's options have been included into this options instance. The values are an implementation detail, do not rely on them.</dd>
</dl> <h3>METHODS</h3>
<p>This section only lists methods that may be useful to people working with options instances. There are a lot of internal (to yath) methods that are implementation details that are not listed here. Methods not listed here are not intended for external use and may change at any time.</p>
<dl> 
<dt>$opt = $options-&gt;option(%OPTION_ATTRIBUTES)</dt> 
<dd>This will create a new option with the provided attributes and add it to the options instance. A &quot;trace&quot; attribute will be automatically set for you.</dd> 
<dt>$options-&gt;include($options_instance)</dt> 
<dd>This method lets you directly include options from a second instance into the first.</dd> 
<dt>$options-&gt;include_from(@CLASSES)</dt> 
<dd>This lets you include options from multiple classes that have options defined.</dd> 
<dt>$options-&gt;include_option($opt)</dt> 
<dd>This lets you include a single already defined option instance.</dd> 
<dt>$options-&gt;pre_docs($format, @args)</dt> 
<dd>Get documentation for pre-command options. $format may be 'cli' or 'pod'.</dd> 
<dt>$options-&gt;cmd_docs($format, @args)</dt> 
<dd>Get documentation for command options. $format may be 'cli' or 'pod'.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
