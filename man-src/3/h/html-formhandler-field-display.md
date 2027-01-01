---
title: "HTML::FormHandler::Field::Display(3)"
name: "html-formhandler-field-display"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-display/"
description: "HTML::FormHandler::Field::Display – display only field"
---

<p>HTML::FormHandler::Field::Display – display only field</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>This class can be used for fields that are display only. It will render the value returned by a form's 'html_&lt;field_name&gt;' method, or the field's 'html' attribute.</p><pre><code>  has_field 'explanation' =&gt; ( type =&gt; 'Display',
     html =&gt; '&lt;p&gt;This is an explanation...&lt;/p&gt;' );</code></pre><p>or in a form:</p><pre><code>  has_field 'explanation' =&gt; ( type =&gt; 'Display' );
  sub html_explanation {
     my ( $self, $field ) = @_;
     if( $self-&gt;something ) {
        return '&lt;p&gt;This type of explanation...&lt;/p&gt;';
     }
     else {
        return '&lt;p&gt;Another type of explanation...&lt;/p&gt;';
     }
  }
  #----
  has_field 'username' =&gt; ( type =&gt; 'Display' );
  sub html_username {
      my ( $self, $field ) = @_;
      return '&lt;div&gt;&lt;b&gt;User:&amp;nbsp;&lt;/b&gt;' . $field-&gt;value . '&lt;/div&gt;';
  }</code></pre><p>or set the name of the rendering method:</p><pre><code>   has_field 'explanation' =&gt; ( type =&gt; 'Display', set_html =&gt; 'my_explanation' );
   sub my_explanation {
     ....
   }</code></pre><p>or provide a 'render_method':</p><pre><code>   has_field 'my_button' =&gt; ( type =&gt; 'Display', render_method =&gt; \&amp;render_my_button );
   sub render_my_button {
       my $self = shift;
       ....
       return '...';
   }</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
