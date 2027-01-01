---
title: "HTML::FormHandler::Manual::Catalyst(3)"
name: "html-formhandler-manual-catalyst"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-catalyst/"
description: "HTML::FormHandler::Manual::Catalyst – using HFH forms in Catalyst"
---

<p>HTML::FormHandler::Manual::Catalyst – using HFH forms in Catalyst</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>This part of the FormHandler Manual describes the use of the HTML::FormHandler package in Catalyst controllers.</p><p>See the other FormHandler documentation at HTML::FormHandler::Manual, or the base class at HTML::FormHandler.</p><h2>DESCRIPTION</h2>
<p>Although HTML::FormHandler can be used in any Perl web application, module, or script, one of its most common uses is in Catalyst applications.</p>
<p>Using a form takes only a few lines of code, so it's not necessary to have a Catalyst base controller, although you could make a base controller for FormHandler if you're doing more than the basics.</p> <h3>A Controller Example</h3>
<p>The following example uses chained dispatching. The 'form' method is called by both the create and edit actions.</p>

<pre>   package BookDB::Controller::Borrower;
   use Moose;
   BEGIN { extends 'Catalyst::Controller' }
   use BookDB::Form::Borrower;
   sub borrower_base : Chained PathPart('borrower') CaptureArgs(0) { }
   sub list : Chained('borrower_base') PathPart('list') Args(0) {
      my ( $self, $c ) = @_;
      my $borrowers = [ $c-&gt;model('DB::Borrower')-&gt;all ];
      my @columns = ( 'name', 'email' );
      $c-&gt;stash( borrowers =&gt; $borrowers, columns =&gt; \@columns,
                 template =&gt; 'borrower/list.tt' );
   }
   sub add : Chained('borrower_base') PathPart('add') Args(0) {
      my ( $self, $c ) = @_;
      # Create the empty borrower row for the form
      $c-&gt;stash( borrower =&gt; $c-&gt;model('DB::Borrower')-&gt;new_result({}) );
      return $self-&gt;form($c);
   }
   sub item : Chained('borrower_base') PathPart('') CaptureArgs(1) {
      my ( $self, $c, $borrower_id ) = @_;
      $c-&gt;stash( borrower =&gt; $c-&gt;model('DB::Borrower')-&gt;find($borrower_id) );
   }
   sub edit : Chained('item') PathPart('edit') Args(0) {
      my ( $self, $c ) = @_;
      return $self-&gt;form($c);
   }
   sub form {
      my ( $self, $c ) = @_;
      my $form = BookDB::Form::Borrower-&gt;new;
      $c-&gt;stash( form =&gt; $form, template =&gt; 'borrower/form.tt' );
      return unless $form-&gt;process( item =&gt; $c-&gt;stash-&gt;{borrower},
         params =&gt; $c-&gt;req-&gt;parameters );
      $c-&gt;res-&gt;redirect( $c-&gt;uri_for($self-&gt;action_for('list')) );
   }
   sub delete : Chained('item') PathPart('delete') Args(0) {
      my ( $self, $c ) = @_;
      $c-&gt;stash-&gt;{borrower}-&gt;delete;
      $c-&gt;res-&gt;redirect( $c-&gt;uri_for($c-&gt;action_for('list')) );
   }
   1;
</pre> <h3>Another way to set up your form</h3>
<p>If you are setting the schema or other form attributes (such as the user_id, or other attributes) on your form you could create a base controller that would set these in the form on each call using Catalyst::Component::InstancePerContext, or set them in a base Chained method.</p>

<pre>   sub book_base : Chained PathPart('book') CaptureArgs(0) {
      my ( $self, $c ) = @_;
      my $form = MyApp::Form-&gt;new;
      $form-&gt;schema( $c-&gt;model('DB')-&gt;schema );
      $form-&gt;params( $c-&gt;req-&gt;parameters );
      $form-&gt;user_id( $c-&gt;user-&gt;id );
      $c-&gt;stash( form =&gt; $form );
   }
</pre>
<p>Then you could just pass in the item_id when the form is processed.</p>

<pre>   return unless $c-&gt;stash-&gt;{form}-&gt;process( item_id =&gt; $id );
</pre> <h3>Putting a form in a Moose attribute</h3>
<p>You can also put your form in a Moose attribute in the controller.</p>

<pre>    package MyApp::Controller::Book;
    use Moose;
    BEGIN { extends 'Catalyst::Controller'; }
    use MyApp::Form::Book;
    has 'edit_form' =&gt; ( isa =&gt; 'MyApp::Form::Book', is =&gt; 'rw',
       lazy =&gt; 1, default =&gt; sub { MyApp::Form::Book-&gt;new } );
</pre>
<p>Then you can process the form in your actions with &quot;$self-&gt;edit_form-&gt;process( params =&gt; $c-&gt;req-&gt;body_parameters );&quot; or &quot;my $result = $self-&gt;edit_form-&gt;run( params =&gt; $c-&gt;req-&gt;body_parameters );&quot;.</p> <h3>Using HTML::FillInForm</h3>
<p>If you want to use HTML::FillInForm to fill in values instead of doing it in directly in a template using either the field or the form 'fif' methods, you can use Catalyst::View::FillInForm on your view class:</p>

<pre>    package MyApp::View::TT;
    use Moose;
    with 'Catalyst::View::FillInForm';
    ....
    1;
</pre>
<p>and set the 'fif' hash in the 'fillinform' stash variable:</p>

<pre>    $self-&gt;form-&gt;process( ... );
    $c-&gt;stash( fillinform =&gt; $self-&gt;form-&gt;fif );
    return unless $form-&gt;validated;
</pre>
<p>When the 'fillinform' stash variable is set, HTML::FillInForm will automatically be used by your view to fill in the form values. This can be very helpful when you want to build your forms by hand, or when you have legacy forms that you're just trying to hook up to FormHandler.</p> <h3>The Catalyst context</h3>
<p>FormHandler has a 'ctx' attribute that can be used to set the Catalyst context (or anything you want, really). But if you can avoid passing in the context, you should do so, because you're mixing up your MVC and it makes it much more difficult to test your forms. But if you need to do it, you can:</p>

<pre>    my $form = MyApp::Form-&gt;new( ctx =&gt; $c );
</pre>
<p>Usually you should prefer to add new attributes to your form:</p>

<pre>    package MyApp::Form;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    has 'user_id' =&gt; ( is =&gt; 'rw' );
    has 'hostname' =&gt; ( is =&gt; 'rw' );
    has 'captcha_store' =&gt; ( is =&gt; 'rw' );
    ....
    1;
</pre>
<p>Then just pass the attributes in on new:</p>

<pre>    my $form =&gt; MyApp::Form-&gt;new( user_id =&gt; $c-&gt;user-&gt;id, hostname =&gt; $c-&gt;req-&gt;host,
        captcha_store =&gt; $c-&gt;{session}-&gt;{captcha} );
</pre>
<p>Or set them using accessors:</p>

<pre>    $form-&gt;user_id( $c-&gt;user-&gt;id );
    $form-&gt;hostname( $c-&gt;req-&gt;host );
    $form-&gt;captcha_store( $c-&gt;{session}-&gt;{captcha} );
</pre>
<p>Then you can access these attributes in your form validation methods:</p>

<pre>    sub validate_selection {
       my ( $self, $field ) = @_;
       if( $field-&gt;value eq 'something' &amp;&amp; $self-&gt;hostname eq 'something_else' )
       {
          $field-&gt;add_error(&quot;some error message&quot; );
       }
    }
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
