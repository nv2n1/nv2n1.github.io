---
title: "Message::Passing::Role::CLIComponent(3)"
name: "message-passing-role-clicomponent"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-role-clicomponent/"
description: "Message::Passing::Role::CLIComponent – Package::Variant providing 'foo' and 'foo_options' attributes"
---

<p>Message::Passing::Role::CLIComponent – Package::Variant providing 'foo' and 'foo_options' attributes</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Message::Passing::Script;
    use Moo;
    use MooX::Options;
    use Message::Passing::Role::CLIComponent;
    use Message::Passing::DSL;
    use namespace::clean -except =&gt; 'meta';
    with
        CLIComponent( name =&gt; 'input', default =&gt; 'STDIN' ),
        'Message::Passing::Role::Script';
    sub build_chain {
        my $self = shift;
        message_chain {
            input example =&gt; ( %{ $self-&gt;input_options }, output_to =&gt; 'test_out', class =&gt; $self-&gt;input, );
            output test_out =&gt; ( ... );
        };
    }
    __PACKAGE__-&gt;start unless caller;
    1;</code></pre><h2>DESCRIPTION</h2>
<p>A Package::Variant role producer, which is used to provide a pair of attributes for name/options as per the message-pass script.</p> <h2>ROLE PARAMETERS</h2> <h3>name</h3>
<p>The name of the main attribute. An additional attribute called &quot;${name}_options&quot; will also be added, which coerces a hashref from JSON.</p> <h3>default</h3>
<p>A default value for the main attribute. If this is not supplied, than the attribute will be required.</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
