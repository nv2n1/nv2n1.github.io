---
title: "Sub::HandlesVia::HandlerLibrary::Code(3)"
name: "sub-handlesvia-handlerlibrary-code"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-code/"
description: "Sub::HandlesVia::HandlerLibrary::Code – library of code-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::Code – library of code-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'CodeRef';
    has attr =&gt; (
      is =&gt; 'rwp',
      isa =&gt; CodeRef,
      handles_via =&gt; 'Code',
      handles =&gt; {
        'my_execute' =&gt; 'execute',
        'my_execute_list' =&gt; 'execute_list',
        'my_execute_method' =&gt; 'execute_method',
        'my_execute_method_list' =&gt; 'execute_method_list',
        'my_execute_method_scalar' =&gt; 'execute_method_scalar',
        'my_execute_method_void' =&gt; 'execute_method_void',
        'my_execute_scalar' =&gt; 'execute_scalar',
        'my_execute_void' =&gt; 'execute_void',
      },
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2> <h3>execute( @args )</h3>
<p>Calls the coderef, passing it any arguments.</p>

<pre>  my $coderef = sub { 'code' };
  my $object  = My::Class-&gt;new( attr =&gt; $coderef );
  
  # Calls: $coderef-&gt;( 1, 2, 3 )
  $object-&gt;my_execute( 1, 2, 3 );
</pre> <h3>execute_list( @args )</h3>
<p>Calls the coderef, passing it any arguments, and forcing list context. If called in scalar context, returns an arrayref.</p>

<pre>  my $context;
  my $coderef = sub { $context = wantarray(); 'code' };
  my $object  = My::Class-&gt;new( attr =&gt; $coderef );
  
  # Calls: $coderef-&gt;( 1, 2, 3 )
  my $result = $object-&gt;my_execute_list( 1, 2, 3 );
  
  say Dumper( $result );  ## ==&gt; [ 'code' ]
  say $context;           ## ==&gt; true
</pre> <h3>execute_method( @args )</h3>
<p>Calls the coderef as if it were a method, passing any arguments.</p>

<pre>  my $coderef = sub { 'code' };
  my $object  = My::Class-&gt;new( attr =&gt; $coderef );
  
  # Calls: $coderef-&gt;( $object, 1, 2, 3 )
  $object-&gt;my_execute_method( 1, 2, 3 );
</pre> <h3>execute_method_list( @args )</h3>
<p>Calls the coderef as if it were a method, passing any arguments, and forcing list context. If called in scalar context, returns an arrayref.</p>

<pre>  my $context;
  my $coderef = sub { $context = wantarray(); 'code' };
  my $object  = My::Class-&gt;new( attr =&gt; $coderef );
  
  # Calls: $coderef-&gt;( $object, 1, 2, 3 )
  my $result = $object-&gt;my_execute_method_list( 1, 2, 3 );
  
  say Dumper( $result );  ## ==&gt; [ 'code' ]
  say $context;           ## ==&gt; true
</pre> <h3>execute_method_scalar( @args )</h3>
<p>Calls the coderef as if it were a method, passing any arguments, and forcing scalar context.</p>

<pre>  my $context;
  my $coderef = sub { $context = wantarray(); 'code' };
  my $object  = My::Class-&gt;new( attr =&gt; $coderef );
  
  # Calls: $coderef-&gt;( $object, 1, 2, 3 )
  my $result = $object-&gt;my_execute_method_scalar( 1, 2, 3 );
  
  say $result;  ## ==&gt; 'code'
  say $context; ## ==&gt; false
</pre> <h3>execute_method_void( @args )</h3>
<p>Calls the coderef as if it were a method, passing any arguments, and forcing void context. Returns undef.</p>

<pre>  my $context;
  my $coderef = sub { $context = wantarray(); 'code' };
  my $object  = My::Class-&gt;new( attr =&gt; $coderef );
  
  # Calls: $coderef-&gt;( $object, 1, 2, 3 )
  my $result = $object-&gt;my_execute_method_void( 1, 2, 3 );
  
  say $result;  ## ==&gt; undef
  say $context; ## ==&gt; undef
</pre> <h3>execute_scalar( @args )</h3>
<p>Calls the coderef, passing it any arguments, and forcing scalar context.</p>

<pre>  my $context;
  my $coderef = sub { $context = wantarray(); 'code' };
  my $object  = My::Class-&gt;new( attr =&gt; $coderef );
  
  # Calls: $coderef-&gt;( 1, 2, 3 )
  my $result = $object-&gt;my_execute_scalar( 1, 2, 3 );
  
  say $result;  ## ==&gt; 'code'
  say $context; ## ==&gt; false
</pre> <h3>execute_void( @args )</h3>
<p>Calls the coderef, passing it any arguments, and forcing void context. Returns undef.</p>

<pre>  my $context;
  my $coderef = sub { $context = wantarray(); 'code' };
  my $object  = My::Class-&gt;new( attr =&gt; $coderef );
  
  # Calls: $coderef-&gt;( 1, 2, 3 )
  my $result = $object-&gt;my_execute_void( 1, 2, 3 );
  
  say $result;  ## ==&gt; undef
  say $context; ## ==&gt; undef
</pre> <h2>EXTENDED EXAMPLES</h2> <h3>Using execute_method</h3>
<p>The execute_method handler allows a class to effectively provide certain methods which can be overridden by parameters in the constructor.</p>

<pre>  use strict;
  use warnings;
  use Data::Dumper;
  
  package My::Processor {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard qw( Str CodeRef );
    
    has name =&gt; (
      is =&gt; 'ro',
      isa =&gt; Str,
      default =&gt; 'Main Process',
    );
    
    my $NULL_CODEREF = sub {};
    
    has _debug =&gt; (
      is =&gt; 'ro',
      isa =&gt; CodeRef,
      handles_via =&gt; 'Code',
      handles =&gt; { debug =&gt; 'execute_method' },
      default =&gt; sub { $NULL_CODEREF },
      init_arg =&gt; 'debug',
    );
    
    sub _do_stuff {
      my $self = shift;
      $self-&gt;debug( 'continuing process' );
      return;
    }
    
    sub run_process {
      my $self = shift;
      $self-&gt;debug( 'starting process' );
      $self-&gt;_do_stuff;
      $self-&gt;debug( 'ending process' );
    }
  }
  
  my $p1 = My::Processor-&gt;new( name =&gt; 'First Process' );
  $p1-&gt;run_process; # no output
  
  my @got;
  my $p2 = My::Processor-&gt;new(
    name =&gt; 'Second Process',
    debug =&gt; sub {
      my ( $processor, $message ) = @_;
      push @got, sprintf( '%s: %s', $processor-&gt;name, $message );
    },
  );
  $p2-&gt;run_process; # logged output
  
  my @expected = (
    'Second Process: starting process',
    'Second Process: continuing process',
    'Second Process: ending process',
  );
  say Dumper( \@got ); ## ==&gt; \@expected
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
