---
title: "HTML::FormHandler::TraitFor::DBICFields(3)"
name: "html-formhandler-traitfor-dbicfields"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-traitfor-dbicfields/"
description: "HTML::FormHandler::TraitFor::DBICFields – role to get fields from DBIx::Class result source"
---

<p>HTML::FormHandler::TraitFor::DBICFields – role to get fields from DBIx::Class result source</p> <h2>VERSION</h2>
<p>version 0.29</p> <h2>SYNOPSIS</h2>
<p>This is a role to pull fields from a DBIx::Class result source. Requires existence of a 'source' attribute.</p><p>This feature is new. It doesn't handle relationships yet, and the interfaces are still subject to change.</p><pre><code>  my $form = HTML::FormHandler::Model::DBIC-&gt;new_with_traits(
      traits =&gt; ['HTML::FormHandler::TraitFor::DBICFields'],
      item =&gt; $book
  );
    for my $rel( $source-&gt;relationships ) {
        next if grep { $_ eq $rel } @exclude;
        next if grep { $_-&gt;[1] eq $rel } $self-&gt;m2m_for_class($class);
        my $info = $source-&gt;relationship_info($rel);
        push @exclude, get_self_cols( $info-&gt;{cond} );
        my $rel_class = _strip_class( $info-&gt;{class} );
        my $elem_conf;
        if ( ! ( $info-&gt;{attrs}{accessor} eq 'multi' ) ) {
            push @fields, "has_field '$rel' =&gt; ( type =&gt; 'Select', );"
        }
        elsif( $level &lt; 1 ) {
            my @new_exclude = get_foreign_cols ( $info-&gt;{cond} );
            my $config = $self-&gt;get_fields ( $rel_class, 1, );
            my $target_class = $rel_class;
            $target_class = $self-&gt;class_prefix . '::' . $rel_class if $self-&gt;class_prefix;
            $config-&gt;{class} = $target_class;
            $config-&gt;{name} = $rel;
#           $self-&gt;set_field_class_data( $target_class =&gt; $config ) if !$self-&gt;exists_field_class( $target_class );
            my $field_def = '';
#           if( defined $self-&gt;style &amp;&amp; $self-&gt;style eq 'single' ){
#               $field_def .= '# ';
#           }
            $field_def .= "has_field '$rel' =&gt; ( type =&gt; '+${target_class}Field', );";
            push @fields, $field_def;
        }
    }</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
