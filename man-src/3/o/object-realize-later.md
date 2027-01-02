---
title: "Object::Realize::Later(3)"
name: "object-realize-later"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-realize-later/"
description: "Object::Realize::Later – Delayed creation of objects"
---

<p>Object::Realize::Later – Delayed creation of objects</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyLazyObject;
  use Object::Realize::Later
     becomes =&gt; 'MyRealObject',
     realize =&gt; 'load';</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Object::Realize::Later&quot; class helps with implementing transparent on demand realization of object data. This is related to the tricks on autoloading of data, the lesser known cousin of autoloading of functionality.</p>
<p>This module versions 4.0 and up is not fully compatible with older releases: mainly the exception handling has changed. When you need to upgrade, please read <i>https://github.com/markov2/perl5-Mail-Box/wiki/</i> <b>Version 3 is still maintained</b> and may see new releases as well.</p>
<p>On demand realization is all about performance gain. Why should you spent costly time on realizing an object, when the data on the object is never (or not yet) used? In interactive programs, postponed realization may boost start-up: the realization of objects is triggered by the use, so spread over time.</p> <h2>METHODS</h2> <h3>Construction</h3>
<dl> 
<dt><b>use</b>(Object::Realize::Later %options)</dt> 
<dd>When you invoke (&quot;use&quot;) the &quot;Object::Realize::Later&quot; package, it will add a set of methods to your package (see section &quot;Added to YOUR class&quot;).  <pre> -Option            --Default
  becomes             &lt;required&gt;
  believe_caller      false
  realize             &lt;required&gt;
  source_module       &lt;becomes&gt;
  warn_realization    false
  warn_realize_again  false
    </pre> </dd>
</dl> <dl> 
<dt>becomes =&gt; $class</dt> 
<dd>Which type will this object become after realization.</dd> 
<dt>believe_caller =&gt; BOOLEAN</dt> 
<dd>When a method is called on the un-realized object, the AUTOLOAD checks whether this resolves the need. If not, the realization is not done. However, when realization may result in an object that extends the functionality of the class specified with &quot;becomes&quot;, this check must be disabled. In that case, specify &quot;true&quot; for this option.</dd> 
<dt>realize =&gt; $method|CODE</dt> 
<dd>How will transform. If you specify a CODE reference, then this will be called with the lazy-object as first argument, and the requested $method as second. <p>After realization, you may still have your hands on the lazy object on various places. Be sure that your realization method is coping with that, for instance by using Memoize. See examples below.</p> </dd> 
<dt>source_module =&gt; $class</dt> 
<dd>if the $class (a package) is included in a file (module) with a different name, then use this argument to specify the file name. The name is expected to be the same as in the &quot;require&quot; call which would load it.</dd> 
<dt>warn_realization =&gt; BOOLEAN</dt> 
<dd>Print a warning message when the realization starts. This is for debugging purposes.</dd> 
<dt>warn_realize_again =&gt; BOOLEAN</dt> 
<dd>When an object is realized, the original object -which functioned as a stub- is reconstructed to work as proxy to the realized object. This option will issue a warning when that proxy is used, which means that somewhere in your program there is a variable still holding a reference to the stub. This latter is not problematic at all, although it slows-down each method call.</dd>
</dl>  <h3>Added to YOUR class</h3>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>When a method is called which is not available for the lazy object, the AUTOLOAD is called.</dd> 
<dt>$any-&gt;<b>can</b>($method)</dt> 
<dd>Is the specified $method available for the lazy or the realized version of this object? It will return the reference to the code. <p>» example:</p>  <pre>  MyLazyObject-&gt;can('lazyWork')      # true
  MyLazyObject-&gt;can('realWork')      # true
  my $lazy = MyLazyObject-&gt;new;
  $lazy-&gt;can('lazyWork');            # true
  $lazy-&gt;can('realWork');            # true
    </pre> </dd> 
<dt>$obj-&gt;<b>forceRealize</b>()</dt> 
<dd>You can force the load by calling this method on your object. It returns the realized object.</dd> 
<dt>$class-&gt;<b>isa</b>($class)</dt> 
<dd>Is this object a (sub-)class of the specified $class or can it become a (sub-)class of $class. <p>» example:</p>  <pre>  MyLazyObject-&gt;isa('MyRealObject')      # true
  MyLazyObject-&gt;isa('SuperClassOfLazy'); # true
  MyLazyObject-&gt;isa('SuperClassOfReal'); # true
  my $lazy = MyLazyObject-&gt;new;
  $lazy-&gt;isa('MyRealObject');            # true
  $lazy-&gt;isa('SuperClassOfLazy');        # true
  $lazy-&gt;isa('SuperClassOfReal');        # true
    </pre> </dd> 
<dt>$obj-&gt;<b>willRealize</b>()</dt> 
<dd>Returns which class will be the realized to follow-up this class.</dd>
</dl> <h3>Object::Realize::Later internals</h3>
<p>The next methods are not exported to the class where the `use' took place. These methods implement the actual realization.</p>
<dl> 
<dt>$class-&gt;<b>import</b>(%options)</dt> 
<dd>The %options used for &quot;import&quot; are the values after the class name with &quot;use&quot;. So this routine implements the actual option parsing. It generates code dynamically, which is then evaluated in the callers name-space.</dd> 
<dt>$class-&gt;<b>realizationOf</b>( $object, [$realized] )</dt> 
<dd>Returns the $realized version of $object, optionally after setting it first. When the method returns &quot;undef&quot;, the realization has not yet taken place or the realized object has already been removed again.</dd> 
<dt>$class-&gt;<b>realize</b>(%options)</dt> 
<dd>This method is called when a &quot;$object-&quot;<b>forceRealize()</b>&gt; takes place. It checks whether the realization has been done already (is which case the realized object is returned)</dd>
</dl> <h2>DETAILS</h2> <h3>About lazy loading</h3>
<p>There are two ways to implement lazy behaviour: you may choose to check whether you have realized the data in each method which accesses the data, or use the autoloading of data trick.</p>
<p>An implementation of the first solution is:</p>

<pre>  sub realize {
      my $self = shift;
      return $self unless $self-&gt;{_is_realized};
      # read the data from file, or whatever
      $self-&gt;{data} = ....;
      $self-&gt;{_is_realized} = 1;
      $self;
  }
  sub getData() {
      my $self = shift;
      return $self-&gt;realize-&gt;{data};
  }
</pre>
<p>The above implementation is error-prone, where you can easily forget to call <b>realize()</b>. The tests cannot cover all ordenings of method-calls to detect the mistakes.</p>
<p>The <i>second approach</i> uses autoloading, and is supported by this package. First we create a stub-object, which will be transformable into a realized object later. This transformation is triggered by AUTOLOAD.</p>
<p>This stub-object may contain some methods from the realized object, to reduce the need for realization. The stub will also contain some information which is required for the creation of the real object.</p>
<p>&quot;Object::Realize::Later&quot; solves the inheritance problems (especially the <b>isa()</b> and <b>can()</b> methods) and supplies the AUTOLOAD method. Class methods which are not defined in the stub object are forwarded as class methods without realization.</p> <h3>Traps</h3>
<p>Be aware of dangerous traps in the current implementation. These problems appear by having multiple references to the same delayed object. Depending on how the realization is implemented, terrible things can happen.</p>
<p>The two versions of realization:</p>
<ul> <li>by reblessing <p>This is the safe version. The realized object is the same object as the delayed one, but reblessed in a different package. When multiple references to the delayed object exists, they will all be updated at the same, because the bless information is stored within the refered variable.</p> </li> <li>by new instance <p>This is the nicest way of realization, but also quite more dangerous. Consider this:</p>  <pre>  package Delayed;
  use Object::Realize::Later
       becomes =&gt; 'Realized',
       realize =&gt; 'load';
  sub new($)      { my($class,$v)=@_; bless {label=&gt;$v}, $class }
  sub setLabel($) { my $self = shift; $self-&gt;{label} = shift }
  sub load()      { $_[0] = Realized-&gt;new($_[0]-&gt;{label}) }
  package Realized;  # file Realized.pm or use use(source_module)
  sub new($)      { my($class,$v)=@_; bless {label=&gt;$v}, $class }
  sub setLabel($) { my $self = shift; $self-&gt;{label} = shift }
  sub getLabel()  { my $self = shift; $self-&gt;{label} }
  package main;
  my $original = Delayed-&gt;new('original');
  my $copy     = $original;
  print $original-&gt;getLabel;     # prints 'original'
  print ref $original;           # prints 'Realized'
  print ref $copy;               # prints 'Delayed'
  $original-&gt;setLabel('changed');
  print $original-&gt;getLabel;     # prints 'changed'
  print $copy-&gt;getLabel;         # prints 'original'
    </pre> </li>
</ul> <h3>Examples</h3>
<p><i>Example 1</i></p>
<p>In the first example, we delay-load a message. On the moment the message is defined, we only take the location. When the data of the message is taken (header or body), the data is autoloaded.</p>

<pre>  package Mail::Message::Delayed;
  use Object::Realize::Later(
    becomes =&gt; 'Mail::Message::Real',
    realize =&gt; 'loadMessage'
  );
  sub new($) {
      my ($class, $file) = @_;
      bless { filename =&gt; $file }, $class;
  }
  sub loadMessage() {
      my $self = shift;
      Mail::Message::Real-&gt;new($self-&gt;{filename});
  }
</pre>
<p>In the main program:</p>

<pre>  package main;
  use Mail::Message::Delayed;
  my $msg    = Mail::Message::Delayed-&gt;new('/home/user/mh/1');
  $msg-&gt;body-&gt;print;     # this will trigger autoload.
</pre>
<p><i>Example 2</i></p>
<p>Your realization may also be done by reblessing. In that case to change the type of your object into a different type which stores the same information. Is that right? Are you sure? For simple cases, this may be possible:</p>

<pre>  package Alive;
  use Object::Realize::Later
       becomes =&gt; 'Dead',
       realize =&gt; 'kill';
  sub new()         {my $class = shift; bless {@_}, $class}
  sub jump()        {print &quot;Jump!\n&quot;}
  sub showAntlers() {print &quot;Fight!\n&quot;}
  sub kill()        {bless(shift, 'Dead')}
  package Dead;
  sub takeAntlers() {...}
</pre>
<p>In the main program:</p>

<pre>  my $deer   = Alive-&gt;new(Animal =&gt; 'deer');
  my $trophy = $deer-&gt;takeAntlers();
</pre>
<p>In this situation, the object (reference) is not changed but is <i>reblessed</i>. There is no danger that the un-realized version of the object is kept somewhere: all variable which know about this partical <i>deer</i> see the change.</p>
<p><i>Example 3</i></p>
<p>This module is especially useful for larger projects, which there is a need for speed or memory reduction. In this case, you may have an extra overview on which objects have been realized (transformed), and which not. This example is taken from the MailBox modules:</p>
<p>The Mail::Box module tries to boost the access-time to a folder. If you only need the messages of the last day, why shall all be read? So, MailBox only creates an invertory of messages at first. It takes the headers of all messages, but leaves the body (content) of the message in the file.</p>
<p>In MailBox' case, the Mail::Message-object has the choice between a number of Mail::Message::Body's, one of which has only be prepared to read the body when needed. A code snippet:</p>

<pre>  package Mail::Message;
  sub new($$)
  {   my ($class, $head, $body) = @_;
      my $self = bless +{ head =&gt; $head, body =&gt; $body }, $class;
      $body-&gt;message($self);          # tell body about the message
  }
  sub head()     { $_[0]-&gt;{head} }
  sub body()     { $_[0]-&gt;{body} }
  sub loadBody()
  {   my $self = shift;
      my $body = $self-&gt;body;
      # Catch re-invocations of the loading.  If anywhere was still
      # a reference to the old (unrealized) body of this message, we
      # return the new-one directly.
      $body-&gt;can('forceRealize') or return $body;
      # Load the body (change it to anything which really is of
      # the promised type, or a sub-class of it.
      my ($lines, $size) = .......;    # get the data
      $self-&gt;{body} = Mail::Message::Body::Lines-&gt;new($lines, $size, $self);
      # Return the realized object.
      return $self-&gt;{body};
  }
  package Mail::Message::Body::Lines;
  use base 'Mail::Message::Body';
  sub new($$$)
  {   my ($class, $lines, $size, $message) = @_;
      bless { lines =&gt; $lines, size =&gt; $size, message =&gt; $message }, $class;
  }
  sub size()    { $_[0]-&gt;{size} }
  sub lines()   { $_[0]-&gt;{lines} }
  sub message() { $_[0]-&gt;{message} };
  package Mail::Message::Body::Delayed;
  use Object::Realize::Later
      becomes =&gt; 'Mail::Message::Body',
      realize =&gt; sub {shift-&gt;message-&gt;loadBody};
  sub new($)
  {   my ($class, $size) = @_;
      bless +{ size =&gt; $size }, $class;
  }
  sub size() { $_[0]-&gt;{size} }
  sub message(;$)
  {   my $self = shift;
      @_ ? ($self-&gt;{message} = shift) : $self-&gt;{messages};
  }
  package main;
  use Mail::Message ();
  use Mail::Message::Body::Delayed ();
  my $body    = Mail::Message::Body::Delayed-&gt;new(42);
  my $message = Mail::Message-&gt;new($head, $body);
  print $message-&gt;size;         # will not trigger realization!
  print $message-&gt;can('lines'); # true, but no realization yet.
  print $message-&gt;lines;        # realizes automatically.
</pre> <h2>SEE ALSO</h2>
<p>This module is part of Object-Realize-Later version 4.00, built on December 12, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
