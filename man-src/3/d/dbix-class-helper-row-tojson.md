---
title: "DBIx::Class::Helper::Row::ToJSON(3)"
name: "dbix-class-helper-row-tojson"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-tojson/"
description: "DBIx::Class::Helper::Row::ToJSON – Remove the boilerplate from your TO_JSON functions"
---

<p>DBIx::Class::Helper::Row::ToJSON – Remove the boilerplate from your TO_JSON functions</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::Result::KittenRobot;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;load_components(qw{Helper::Row::ToJSON});
 __PACKAGE__-&gt;table('KittenRobot');
 __PACKAGE__-&gt;add_columns(
    id =&gt; {
       data_type         =&gt; 'integer',
       is_auto_increment =&gt; 1,
    },
    kitten =&gt; {
       data_type         =&gt; 'integer',
    },
    robot =&gt; {
       data_type         =&gt; 'text',
       is_nullable       =&gt; 1,
    },
    your_mom =&gt; {
       data_type         =&gt; 'blob',
       is_nullable       =&gt; 1,
       is_serializable   =&gt; 1,
    },
 );
 1;</code></pre><p>This helper adds a JSON method like the following:</p><pre><code> sub TO_JSON {
    return {
       id       =&gt; $self-&gt;id,
       kitten   =&gt; $self-&gt;kitten,
       # robot  =&gt; $self-&gt;robot,    # &lt;-- doesn't serialize text columns
       your_mom =&gt; $self-&gt;your_mom, # &lt;-- normally wouldn't but explicitly
                                    #     asked for in the column spec above
    }
 }</code></pre><h2>METHODS</h2> <h3>_is_column_serializable</h3>
<pre> $self-&gt;_is_column_serializable('kitten')
</pre>
<p>returns true if a column should be serializable or not. Currently this marks everything as serializable unless &quot;is_serializable&quot; is set to false, or &quot;data_type&quot; is a &quot;blob&quot;, &quot;text&quot;, or &quot;ntext&quot; columns. If you wanted to only have explicit serialization you might override this method to look like this:</p>

<pre> sub _is_column_serializable {
    my ( $self, $column ) = @_;
    my $info = $self-&gt;column_info($column);
    return defined $info-&gt;{is_serializable} &amp;&amp; $info-&gt;{is_serializable};
 }
</pre> <h3>serializable_columns</h3>
<pre> $self-&gt;serializable_columns
</pre>
<p>simply returns a list of columns that TO_JSON should serialize.</p> <h3>TO_JSON</h3>
<pre> $self-&gt;TO_JSON
</pre>
<p>returns a hashref representing your object. Override this method to add data to the returned hashref:</p>

<pre> sub TO_JSON {
    my $self = shift;
    return {
       customer_name =&gt; $self-&gt;customer-&gt;name,
       %{ $self-&gt;next::method },
    }
 }
</pre> <h3>unserializable_data_types</h3>
<pre> $self-&gt;unserializable_data_types
</pre>
<p>Simply returns a hashref of data types that TO_JSON should not serialize. Defaults to &quot;blob&quot;, &quot;text&quot;, or &quot;ntext&quot;.</p>
<p>If you wanted to allow serialization of text data types, you might override this method to look like this:</p>

<pre> sub unserializable_data_types {
    return {
       blob  =&gt; 1,
       ntext =&gt; 1,
    };
 }
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
