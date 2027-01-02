---
title: "HTML::Auto(3)"
name: "html-auto"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-auto/"
description: "HTML::Auto – write HTML for common elements"
---

<p>HTML::Auto – write HTML for common elements</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<p>Simple example:</p><pre><code>  use HTML::Auto qw/matrix h v/;
  my @cols = qw/c1 c2 c3 c4 c5/;
  my @lines = qw/l1 l2 l3 l4 l5/;
  my $data =
     [ [1,2,3,4,5],
       [6,7,8,9,0],
       [1,1,1,1,1],
       [2,2,2,2,2],
       [3,3,3,3,3] ];
  my $m = matrix(\@cols,\@lines,$data);
  print v(
          h($m,$m,$m),
          h($m,$m),
        );</code></pre><p>Using attributes:</p><pre><code>  use HTML::Auto qw/matrix h v/;
  my @cols = qw/c1 c2/;
  my @lines = qw/l1 l2/;
  my $data =
     [
       [
         {v =&gt; 1, a =&gt; { style =&gt; 'background: green'}},
         2
       ],
       [
         {v =&gt; 3, a =&gt; {class =&gt; 'foo'}},
         {v =&gt; 4, a =&gt; {style =&gt; 'color: red'}}
       ]
     ];
  my $m = matrix(\@cols,\@lines,$data);
  print v(
          h($m)
        );</code></pre><p>With mouse-over span:</p><pre><code>  use HTML::Auto qw/matrix h v/;
  my @cols = qw/c1 c2/;
  my @lines = qw/l1 l2/;
  my $data =
     [[1,2],
    [3,
    { v=&gt; 4,
      more_info =&gt; "This is a pop-up!"
    }]
   ];
  my $m = matrix(\@cols,\@lines,$data);
  print v(
          h($m)
        );</code></pre><p>Passing additional CSS:</p><pre><code>  use HTML::Auto qw/matrix h v/;
  my @cols = qw/c1 c2/;
  my @lines = qw/l1 l2/;
  my $data =
     [
       [
         {v =&gt; 1, a =&gt; { class =&gt; 'warn'}},
         2
       ],
       [3,4]
     ];
  my $options = { css =&gt; '.warn { background-color: yellow !important; }' };
  my $m = matrix(\@cols,\@lines,$data,$options);
  print v(
          h($m)
        );</code></pre><h2>FUNCTIONS</h2> <h3>matrix</h3>
<p>Build a matrix. Some options are available to pass to the matrix function:</p>
<dl> 
<dt>&quot;diagonal&quot;</dt> 
<dd>Highlight the diagonal of the matrix.  <pre>  my $m = matrix(\@cols,\@lines,$data, {diagonal =&gt; 1});
    </pre> </dd> 
<dt>&quot;format&quot;</dt> 
<dd>Pass a string to be used by the &quot;format&quot; filter in the TT2 template.  <pre>  my $m = matrix(\@cols,\@lines,$data, {format =&gt; '%.6f'});
    </pre> </dd> 
<dt>&quot;ucfirst&quot;</dt> 
<dd>Option to uppercase first letter in columns and lines labels.  <pre>  my $m = matrix(\@cols,\@lines,$data, {ucfirst =&gt; 1});
    </pre> </dd>
</dl> <h3>h</h3>
<p>A function to allow horizontal composition.</p> <h3>v</h3>
<p>A function to allow vertical composition.</p> <h2>AUTHORS</h2>
<ul> <li>Nuno Carvalho &lt;smash@cpan.org&gt;</li> <li>André Santos &lt;andrefs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012-2016 by Project Natura &lt;natura@natura.di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
