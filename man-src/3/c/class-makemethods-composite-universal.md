---
title: "Class::MakeMethods::Composite::Universal(3)"
name: "class-makemethods-composite-universal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-composite-universal/"
description: "Class::MakeMethods::Composite::Universal – Composite Method Tricks"
---

<p>Class::MakeMethods::Composite::Universal – Composite Method Tricks</p> <h2>SYNOPSIS</h2>
<pre><code>  Class::MakeMethods::Composite::Universal-&gt;make_patch(
    -TargetClass =&gt; 'SomeClass::OverYonder',
    name =&gt; 'foo',
    pre_rules =&gt; [ 
      sub { 
        my $method = pop; 
        warn "Arguments for foo:", @_ 
      } 
    ]
    post_rules =&gt; [ 
      sub { 
        warn "Result of foo:", Class::MakeMethods::Composite-&gt;CurrentResults 
      } 
    ]
  );</code></pre><h2>DESCRIPTION</h2>
<p>The Composite::Universal suclass of MakeMethods provides some generally-applicable types of methods based on Class::MakeMethods::Composite.</p> <h2>METHOD GENERATOR TYPES</h2> <h3>patch</h3>
<p>The patch ruleset generates composites whose core behavior is based on an existing subroutine.</p>
<p>Here's a sample usage:</p>

<pre>  sub foo {
    my $count = shift;
    return 'foo' x $count;
  }
  
  Class::MakeMethods::Composite::Universal-&gt;make(
    -ForceInstall =&gt; 1,
    patch =&gt; {
      name =&gt; 'foo',
      pre_rules =&gt; [
        sub { 
          my $method = pop @_;
          if ( ! scalar @_ ) {
            @{ $method-&gt;{args} } = ( 2 );
          }
        },
        sub { 
          my $method = pop @_;
          my $count = shift;
          if ( $count &gt; 99 ) {
            Carp::confess &quot;Won't foo '$count' -- that's too many!&quot;
          }
        },
      ],
      post_rules =&gt; [
        sub { 
          my $method = pop @_;
          if ( ref $method-&gt;{result} eq 'SCALAR' ) {
            ${ $method-&gt;{result} } =~ s/oof/oozle-f/g;
          } elsif ( ref $method-&gt;{result} eq 'ARRAY' ) {
            map { s/oof/oozle-f/g } @{ $method-&gt;{result} };
          }
        } 
      ],
    },
  );
</pre> <h3>make_patch</h3>
<p>A convenient wrapper for &quot;make()&quot; and the &quot;patch&quot; method generator.</p>
<p>Provides the '-ForceInstall' flag, which is required to ensure that the patched subroutine replaces the original.</p>
<p>For example, one could add logging to an existing method as follows:</p>

<pre>  Class::MakeMethods::Composite::Universal-&gt;make_patch(
    -TargetClass =&gt; 'SomeClass::OverYonder',
    name =&gt; 'foo',
    pre_rules =&gt; [ 
      sub { 
        my $method = pop; 
        warn &quot;Arguments for foo:&quot;, @_ 
      } 
    ]
    post_rules =&gt; [ 
      sub { 
        warn &quot;Result of foo:&quot;, Class::MakeMethods::Composite-&gt;CurrentResults 
      } 
    ]
  );
</pre> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Composite for more about this family of subclasses.</p>
