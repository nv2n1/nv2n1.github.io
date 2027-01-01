---
title: "MooseX::Role::Parameterized::Tutorial(3)"
name: "moosex-role-parameterized-tutorial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-role-parameterized-tutorial/"
description: "MooseX::Role::Parameterized::Tutorial – why and how"
---

<p>MooseX::Role::Parameterized::Tutorial – why and how</p> <h2>VERSION</h2>
<p>version 1.11</p> <h2>MOTIVATION</h2>
<p>Roles are composable units of behavior. They are useful for factoring out functionality common to many classes from any part of your class hierarchy. See Moose::Cookbook::Roles::Comparable_CodeReuse for an introduction to Moose::Role.</p>
<p>While combining roles affords you a great deal of flexibility, individual roles have very little in the way of configurability. Core Moose provides &quot;-alias&quot; for renaming methods and &quot;-excludes&quot; for ignoring methods. These options are primarily for resolving role conflicts. Depending on how much of a purist you are, these options are <i>solely</i> for resolving role conflicts. See Moose::Cookbook::Roles::Restartable_AdvancedComposition for more about &quot;-alias&quot; and &quot;-excludes&quot;.</p>
<p>Because roles serve many different masters, they usually provide only the least common denominator of functionality. To empower roles further, more configurability than &quot;-alias&quot; and &quot;-excludes&quot; is required. Perhaps your role needs to know which method to call when it is done processing. Or what default value to use for its &quot;url&quot; attribute.</p>
<p>Parameterized roles offer a solution to these (and other) kinds of problems.</p> <h2>USAGE</h2> <h3>&quot;with&quot;</h3>
<p>The syntax of a class consuming a parameterized role has not changed from the standard &quot;with&quot;. You pass in parameters just like you pass in &quot;-alias&quot; and &quot;-excludes&quot; to ordinary roles (though your custom parameters do not get hyphens, since these are not core Moose composition parameters):</p>

<pre>    with 'MyRole::InstrumentMethod' =&gt; {
        method_name =&gt; 'dbh_do',
        log_to      =&gt; 'query.log',
    };
</pre>
<p>You can still combine parameterized roles. You just need to specify parameters immediately after the role they belong to:</p>

<pre>    with (
        'My::Parameterized::Role' =&gt; {
            needs_better_example =&gt; 1,
        },
        'My::Other::Role',
    );
</pre>
<p>We, like Moose itself, use Data::OptList to make sure that a list of role names and associated parameters is handled correctly.</p> <h3>&quot;parameter&quot;</h3>
<p>Inside your parameterized role, you specify a set of parameters. This is exactly like specifying the attributes of a class. Instead of &quot;has&quot; in Moose you use the keyword &quot;parameter&quot;, but your parameters can use any options to &quot;has&quot;.</p>

<pre>    parameter 'delegation' =&gt; (
        isa       =&gt; 'HashRef|ArrayRef|RegexpRef',
        predicate =&gt; 'has_delegation',
    );
</pre>
<p>You do have to declare what parameters you accept, just like you have to declare what attributes you accept for regular Moose objects.</p>
<p>One departure from &quot;has&quot; is that we create a reader accessor for you by default. In other words, we assume &quot;is =&gt; 'ro'&quot;. We create this reader for convenience because generally the parameterized role is the only consumer of the parameters object, so data hiding is not as important than in the general case of &quot;has&quot; in Moose. If you do not want an accessor, you can use &quot;is =&gt; 'bare'&quot;.</p> <h3>&quot;role&quot;</h3>
<p>&quot;role&quot; takes a block of code that will be used to generate your role with its parameters bound. Here is where you declare components that depend on parameters. You can declare attributes, methods, modifiers, etc. The first argument to the &quot;role&quot; is an object containing the parameters specified by &quot;with&quot;. You can access the parameters just like regular attributes on that object.</p>
<p>Each time you compose this parameterized role, the &quot;role {}&quot; block will be executed. It will receive a new parameter object and produce an entirely new role. That's the whole point, after all.</p>
<p>Due to limitations inherent in Perl, you must declare methods with &quot;method name =&gt; sub { ... }&quot; instead of the usual &quot;sub name { ... }&quot;. Your methods may, of course, close over the parameter object. This means that your methods may use parameters however they wish!</p> <h2>USES</h2>
<p>Ideally these will become fully-explained examples in something resembling Moose::Cookbook. But for now, only a brain dump.</p>
<dl> 
<dt>Configure a role's attributes</dt> 
<dd>You can rename methods with core Moose, but now you can rename attributes. You can now also choose type, default value, whether it's required, <b>traits</b>, etc.  <pre>    parameter traits =&gt; (
        isa     =&gt; 'ArrayRef',
        default =&gt; sub { [] },
    );
    parameter type =&gt; (
        isa     =&gt; 'Str',
        default =&gt; 'Any',
    );
    role {
        my $p = shift;
        has action =&gt; (
            traits =&gt; $p-&gt;traits,
            isa    =&gt; $p-&gt;type,
            ...
        );
    };
    </pre> </dd> 
<dt>Inform a role of your class' attributes and methods</dt> 
<dd>Core roles can only require methods with specific names chosen by the role. Now your roles can demand that the class specifies a method name you wish the role to instrument, or which attributes to dump to a file.  <pre>    parameter instrument_method =&gt; (
        isa      =&gt; 'Str',
        required =&gt; 1,
    );
    role {
        my $p = shift;
        around $p-&gt;instrument_method =&gt; sub { ... };
    };
    </pre> </dd> 
<dt>Arbitrary execution choices</dt> 
<dd>Your role may be able to provide configuration in how the role's methods operate. For example, you can tell the role whether to save intermediate states.  <pre>    parameter save_intermediate =&gt; (
        isa     =&gt; 'Bool',
        default =&gt; 0,
    );
    role {
        my $p = shift;
        method process =&gt; sub {
            ...
            if ($p-&gt;save_intermediate) { ... }
            ...
        };
    };
    </pre> </dd> 
<dt>Deciding a backend</dt> 
<dd>Your role may be able to freeze and thaw your instances using YAML, JSON, Storable. Which backend to use can be a parameter.  <pre>    parameter format =&gt; (
        isa     =&gt; (enum ['Storable', 'YAML', 'JSON']),
        default =&gt; 'Storable',
    );
    role {
        my $p = shift;
        if ($p-&gt;format eq 'Storable') {
            method freeze =&gt; \&amp;Storable::freeze;
            method thaw   =&gt; \&amp;Storable::thaw;
        }
        elsif ($p-&gt;format eq 'YAML') {
            method freeze =&gt; \&amp;YAML::Dump;
            method thaw   =&gt; \&amp;YAML::Load;
        }
        ...
    };
    </pre> </dd> 
<dt>Additional validation</dt> 
<dd>Ordinary roles can require that its consumers have a particular list of method names. Since parameterized roles have direct access to its consumer, you can inspect it and throw errors if the consumer does not meet your needs.  <pre>    role {
        my $p    = shift;
        my %args = @_;
        my $consumer = $args{consumer};
        $consumer-&gt;find_attribute_by_name('stack')
            or confess &quot;You must have a 'stack' attribute&quot;;
        my $push = $consumer-&gt;find_method_by_name('push')
            or confess &quot;You must have a 'push' method&quot;;
        my $params = $push-&gt;parsed_signature-&gt;positional_params-&gt;params;
        @$params == 1
            or confess &quot;Your push method must take a single parameter&quot;;
        $params-&gt;[0]-&gt;sigil eq '$'
            or confess &quot;Your push parameter must be a scalar&quot;;
        ...
    };
    </pre> </dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Role-Parameterized&gt; (or bug-MooseX-Role-Parameterized@rt.cpan.org &lt;mailto:bug-MooseX-Role-Parameterized@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;code@sartak.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
