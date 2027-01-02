---
title: "Data::Dumper::Compact(3)"
name: "data-dumper-compact"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dumper-compact/"
description: "Data::Dumper::Compact – Vertically compact width-limited data formatter"
---

<p>Data::Dumper::Compact – Vertically compact width-limited data formatter</p> <h2>SYNOPSIS</h2>
<p>Basic usage as a function:</p><pre><code>  use Data::Dumper::Compact 'ddc';
  
  warn ddc($some_data_structure);
  
  warn ddc($some_data_structure, \%options);</code></pre><p>Slightly more clever usage as a function:</p><pre><code>  use Data::Dumper::Compact ddc =&gt; \%default_options;
  
  warn ddc($some_data_structure);
  
  warn ddc($some_data_structure, \%extra_options);</code></pre><p>OO usage:</p><pre><code>  use Data::Dumper::Compact;
  
  warn Data::Dumper::Compact-&gt;dump($data, \%options);
  
  my $ddc = Data::Dumper::Compact-&gt;new(\%options);
  
  warn $ddc-&gt;dump($data);
  
  warn $ddc-&gt;dump($data, \%extra_options);</code></pre><h2>DESCRIPTION</h2>
<p>Data::Dumper::Compact, henceforth referred to as DDC, was born because I was annoyed at valuable wasted whitespace paging through both Data::Dumper and Data::Dump based logs - Data::Dump attempts to format horizontally first, but then if it fails, immediately switches to formatting fully vertically, rather than trying to e.g. format a six element arrayref three per line.</p>
<p>So here's a few of the specifics (noting that all examples unless otherwise specified are dumped with default options):</p> <h3>Arrays and Strings</h3>
<p>Given arrays consisting of reasonably long strings, DDC does its best to produce a sane representation within its &quot;max_width&quot;:</p>

<pre>  [
    1, 2, [
      'longstringislonglongstringislonglongstringislong',
      'longstringislonglongstringislong', 'longstringislong',
      'longstringislonglongstringislonglongstringislong', 'longstringislong',
      'longstringislonglongstringislong', 'longstringislong',
      'longstringislonglongstringislong',
      'longstringislonglongstringislonglongstringislong',
      'longstringislonglongstringislong', 'longstringislonglongstringislong',
      'longstringislonglongstringislonglongstringislong', 'longstringislong',
      'longstringislong', 'longstringislonglongstringislonglongstringislong',
      'longstringislong', 'longstringislong', 'longstringislong',
      'longstringislonglongstringislong',
      'longstringislonglongstringislonglongstringislong', 'a', 'b', 'c',
      'longstringislonglongstringislonglongstringislonglongstringislong',
      'longstringislonglongstringislonglongstringislonglongstringislong',
      'longstringislonglongstringislonglongstringislonglongstringislong',
    ], 3,
  ]
</pre> <h3>Keys and Hashrefs</h3>
<p>When faced with a &quot;-foo&quot; style value, it gets a &quot;=&gt;&quot; even in an array, and hash values that we can are single-line formatted:</p>

<pre>  [
    'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', [
      'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
      'cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc',
    ],
    -blah =&gt; { baz =&gt; 'quux', foo =&gt; 'bar' },
  ]
</pre> <h3>The String Thing</h3>
<p>Strings are single quoted when DDC is absolutely sure that's safe, and double quoted otherwise:</p>

<pre>  [ { -foo =&gt; {
        bar =&gt;
          'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
        baz =&gt; &quot;bbbbbbbbbbbbbbbbbbbb\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb&quot;,
  } } ]
</pre> <h3>Lonely hash key</h3>
<p>When a single hash key can't be formatted in a oneline form within the length, DDC will try spilling it to its own line:</p>

<pre>  {
    -xxxxxxxxxxxxx =&gt; 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
  }
</pre>
<p>If even that isn't enough, it formats it below and indented:</p>

<pre>  { -xxxxxxxxxxxxx =&gt;
      'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
  }
</pre> <h3>Strings and the dot operator</h3>
<p>If a string simply won't fit, DDC splits it and indents it using &quot;.&quot;:</p>

<pre>  [ 'xyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyx'
    .'yxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxy'
    .'xyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyx'
    .'yxyxyxyxyxyxyxyxyxyxyxyxyxyxyxy'
  ]
</pre> <h3>Unknown unknowns</h3>
<p>Anything DDC doesn't understand is passed through its &quot;dumper&quot; option, though since Data::Dumper (at the time of writing) forgets to pass through its indentation level to B::Concise, we slightly tweak that behaviour on the way in for the default &quot;dumper&quot;. But the end result looks like:</p>

<pre>  { foo =&gt; { bar =&gt; sub {
        use warnings;
        use strict 'refs';
        my($x, $y) = @_;
        return $x * $y;
  } } }
</pre> <h3>Bless you</h3>
<p>When encountering an object, if it's a blessed array or hashref, DDC will attempt to format that too:</p>

<pre>  [ bless( {
      x =&gt; 3,
      y =&gt; [ 'foo', 'bar', 'baz', 'quux', 'fleem', 'blather', 'obrien' ],
      z =&gt; 'lololololololololololololololol',
  }, &quot;OhGods::Lol&quot; ) ]
</pre> <h3>All together now</h3>
<p>The full set of behaviours allows compact (and, we hope, readable) versions of complex data structures. To provide one of the examples that expired this module - here is the formatting under standard options for a moderately complex SQL::Abstract update statement:</p>

<pre>  {
    _ =&gt; [
      'tree_table', -join =&gt; {
        as =&gt; 'tree',
        on =&gt; { 'tree.id' =&gt; 'tree_with_path.id' },
        to =&gt; { -select =&gt; {
            from =&gt; 'tree_with_path',
            select =&gt; '*',
            with_recursive =&gt; [
              [ 'tree_with_path', 'id', 'parent_id', 'path' ], { -select =&gt; {
                  _ =&gt; [
                    'id', 'parent_id', { -as =&gt;
                        [
                          { -cast =&gt; { -as =&gt; [ 'id', 'char', 255 ] } },
                          'path',
                        ]
                    },
                  ],
                  from =&gt; 'tree_table',
                  union_all =&gt; { -select =&gt; {
                      _ =&gt; [
                        't.id', 't.parent_id', { -as =&gt; [
                            { -concat =&gt; [ 'r.path', \&quot;'/'&quot;, 't.id' ] },
                            'path',
                        ] },
                      ],
                      from =&gt; [
                        'tree_table', -as =&gt; 't', -join =&gt; {
                          as =&gt; 'r',
                          on =&gt; { 't.parent_id' =&gt; 'r.id' },
                          to =&gt; 'tree_with_path',
                        },
                      ],
                  } },
                  where =&gt; { parent_id =&gt; undef },
              } },
            ],
        } },
      },
    ],
    set =&gt; { path =&gt; { -ident =&gt; [ 'tree', 'path' ] } },
  }
</pre>
<p>And the version (generated by setting &quot;max_width&quot; to 40) that runs out of space and thereby forces the &quot;spill vertically&quot; logic to kick in while still attemping to be at least somewhat compact:</p>

<pre>  {
    _ =&gt; [
      'tree_table',
      '-join',
      {
        as =&gt; 'tree',
        on =&gt; {
          'tree.id' =&gt; 'tree_with_path.id',
        },
        to =&gt; {
          -select =&gt; {
            from =&gt; 'tree_with_path',
            select =&gt; '*',
            with_recursive =&gt; [
              [
                'tree_with_path',
                'id',
                'parent_id',
                'path',
              ],
              {
                -select =&gt; {
                  _ =&gt; [
                    'id',
                    'parent_id',
                    {
                      -as =&gt; [
                        {
                          -cast =&gt; {
                            -as =&gt; [
                              'id',
                              'char',
                              255,
                            ],
                          },
                        },
                        'path',
                      ],
                    },
                  ],
                  from =&gt; 'tree_table',
                  union_all =&gt; {
                    -select =&gt; {
                      _ =&gt; [
                        't.id',
                        't.parent_id',
                        {
                          -as =&gt; [
                            {
                              -concat =&gt; [
                                'r.path',
                                \&quot;'/'&quot;,
                                't.id',
                              ],
                            },
                            'path',
                          ],
                        },
                      ],
                      from =&gt; [
                        'tree_table',
                        '-as',
                        't',
                        '-join',
                        {
                          as =&gt; 'r',
                          on =&gt; {
                            't.parent_id' =&gt; 'r.id',
                          },
                          to =&gt; 'tree_with_path',
                        },
                      ],
                    },
                  },
                  where =&gt; {
                    parent_id =&gt; undef,
                  },
                },
              },
            ],
          },
        },
      },
    ],
    set =&gt; {
      path =&gt; {
        -ident =&gt; [
          'tree',
          'path',
        ],
      },
    },
  }
</pre> <h3>Summary</h3>
<p>Hopefully it's clear what the goal is, and what we've done to achieve it.</p>
<p>While the system is already somewhat configurable, further options are almost certainly implementable, although if you really want such an option then we expect you to turn up with documentation and test cases for it so we just have to write the code.</p> <h2>OPTIONS</h2> <h3>max_width</h3>
<p>Represents the width that DDC will attempt to keep as the maximum (if something overflows it in spite of our best efforts, DDC will fall back to a more vertically sprawling format to at least overflow as little as feasible).</p>
<p>Default: 78</p> <h3>indent_by</h3>
<p>The string to indent by. To set e.g. 4 space indent, pass &quot;' 'x4&quot;.</p>
<p>Default: ' ' (two spaces).</p> <h3>indent_width</h3>
<p>How many characters one indent should be considered to be. Generally you only need to manually set this if your &quot;indent_by&quot; is &quot;\t&quot;.</p>
<p>Default: &quot;length($self-&gt;indent_by)&quot;</p> <h3>transforms</h3>
<p>Set of transforms to apply on every &quot;dump&quot; operation. See &quot;transform&quot; for more information.</p>
<p>Default: &quot;[]&quot;</p> <h3>dumper</h3>
<p>The dumper function to be used for dumping things DDC doesn't understand, such as coderefs, regexprefs, etc.</p>
<p>Defaults to the same options as Data::Dumper::Concise (which is, itself, only a Data::Dumper configuration albeit it comes with Devel::Dwarn which is rather more interesting) - although on top of that we add a little bit of extra cleverness to make B::Deparse use the correct indentation, since for some reason Data::Dumper doesn't (at the time of writing) do that.</p>
<p>If you supply it yourself, it needs to be a single argument coderef - you could for example use &quot;\&amp;Data::Dumper::Dumper&quot; though that would almost certainly be pointless.</p> <h2>EXPORTS</h2> <h3>ddc</h3>
<pre>  use Data::Dumper::Compact 'ddc';
  use Data::Dumper::Compact 'ddc' =&gt; \%options;
</pre>
<p>If the first argument to &quot;use&quot;/&quot;import()&quot; is 'ddc', a subroutine &quot;ddc()&quot; is installed in the calling package which behaves like calling &quot;dump&quot;.</p>
<p>If the second argument is a hashref, it becomes the options passed to &quot;new&quot;.</p>
<p>This feature is effectively sugar over &quot;dump_cb&quot;, in that:</p>

<pre>  Data::Dumper::Compact-&gt;import(ddc =&gt; \%options)
</pre>
<p>is equivalent to:</p>

<pre>  *ddc = Data::Dumper::Compact-&gt;new(\%options)-&gt;dump_cb;
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $ddc = Data::Dumper::Compact-&gt;new;
  my $ddc = Data::Dumper::Compact-&gt;new(%options);
  my $ddc = Data::Dumper::Compact-&gt;new(\%options);
</pre>
<p>Constructor. Takes a hash or hashref of &quot;OPTIONS&quot;</p> <h3>dump</h3>
<pre>  my $formatted = Data::Dumper::Compact-&gt;dump($data, \%options?);
  
  my $formatted = $ddc-&gt;dump($data, \%merge_options?);
</pre>
<p>This is the method you're going to want to call most of the time, and ties together the rest of the functionality into a single data-structure-to-string bundle. With just a data argument, it's equivalent to:</p>

<pre>  $ddc-&gt;format( $ddc-&gt;transform( $ddc-&gt;transforms, $ddc-&gt;expand($data) );
</pre>
<p>In class method form, options provided are passed to &quot;new&quot;; in instance method form, options if provided are merged into $ddc just for this invocation.</p> <h3>dump_cb</h3>
<pre>  my $cb = $ddc-&gt;dump_cb;
</pre>
<p>Returns a subroutine reference that's a curried call to &quot;dump&quot;:</p>

<pre>  $cb-&gt;($data, \%extra_options); # equivalent to $ddc-&gt;dump(...)
</pre>
<p>Mostly useful for if you want to create a custom &quot;ddc()&quot; like thing:</p>

<pre>  use Data::Dumper::Compact;
  BEGIN { *Dumper = Data::Dumper::Compact-&gt;new-&gt;dump_cb }
</pre> <h3>expand</h3>
<pre>  my $exp = $ddc-&gt;expand($data);
</pre>
<p>Expands a data structure to DDC tagged data. The result is, recursively,</p>

<pre>  [ $type, $payload ]
</pre>
<p>where if $type is one of &quot;string&quot;, &quot;key&quot;, or &quot;thing&quot;, the payload is a simple string (&quot;thing&quot; meaning something unknown and therefore delegated to &quot;dumper&quot;). If the type is an array:</p>

<pre>  [ array =&gt; \@values ]
</pre>
<p>and if the type is a hash:</p>

<pre>  [ hash =&gt; [ \@keys, \%value_map ] ]
</pre>
<p>where the keys provide an order for formatting, and the value map is a hashref of keys to expanded values.</p>
<p>A plain string becomes a &quot;string&quot;, unless it fits the &quot;-foo&quot; style pattern that autoquotes, in which case it becomes a &quot;key&quot;.</p> <h3>add_transform</h3>
<pre>  $ddc-&gt;add_transform(sub { ... });
  $ddc-&gt;add_transform({ hash =&gt; sub { ... }, _ =&gt; sub { ... });
</pre>
<p>Appends a transform to &quot;$ddc-&gt;transforms&quot;, see &quot;transform&quot; for behaviour.</p>
<p>Returns $ddc to enable chaining.</p> <h3>transform</h3>
<pre>  my $tf_exp = $ddc-&gt;transform($tfspec, $exp);
</pre>
<p>Takes a transform specification and expanded tagged data and returns the transformed expanded expression. A transform spec is an arrayref containing transforms, where each transform is applied in order, so the last transform added via &quot;add_transform&quot; will be the last one to transform the data (each transform will consist of a datastructure representing which parts of the $exp tree it should be called for, plus subroutines representing the relevant transforms).</p>
<p>Transform subroutines are called as a method on the $ddc with the arguments of &quot;$type, $payload, $path&quot; where $path is an arrayref of the keys/values of the containing hashes and arrays, aggregated as DDC descends through the $exp tree.</p>
<p>Each transform is expected to return either nothing, to indicate it doesn't wish to modify the result, or a replacement expanded data structure. The simplest form of transform is a subref, which gets called for everything.</p>
<p>So, to add ' IN MICE' to every string that's part of an array under a hash key called study_results, i.e.:</p>

<pre>  my $data = { study_results =&gt; [
      'Sense Of Touch Is Formed In the Brain Before Birth'.
      &quot;We can't currently cure MS but a single cell could change that&quot;,
  ] };
  
  my $tf_exp = $ddc-&gt;transform([ sub {
    my ($self, $type, $payload, $path) = @_;
    return unless $type eq 'string' and ($path-&gt;[-2]||'') eq 'study_results';
    return [ $type, $payload.' IN MICE' ];
  } ], $ddc-&gt;expand($data));
</pre>
<p>will return:</p>

<pre>  [ hash =&gt; [
    [ 'study_results' ],
    { study_results =&gt; [ array =&gt; [
      [ string =&gt; 'Sense Of Touch Is Formed In the Brain Before Birth IN MICE' ],
      [ string =&gt; &quot;We can't currently cure MS but a single cell could change that IN MICE&quot;, ],
    ] ] }
  ] ]
</pre>
<p>If a hashref is found, then the values are expected to be transforms, and DDC will use &quot;$hashref-&gt;{$type}||$hashref-&gt;{_}&quot; as the transform, or skip if neither is present. So the previous example could be written as:</p>

<pre>  $ddc-&gt;transform([ { string =&gt; sub {
    my ($self, $type, $payload, $path) = @_;
    return unless ($path-&gt;[-2]||'') eq 'study_results';
    return [ $type, $payload.' IN MICE' ];
  } } ], $ddc-&gt;expand($data));
</pre>
<p>If the value of the spec entry itself <i>or</i> the relevant hash value is an arrayref, it is assumed to contain a spec for trailing path entries, with the last element being the transform subroutine. A path entry match can be an exact scalar (tested via &quot;eq&quot; since it works fine for both strings and integer array indices), regexp, &quot;undef&quot; to indicate &quot;any value is fine here&quot;, or a subroutine which will be called with the path entry as both $_[0] and $_. So the example we've been using could <b>also</b> be written as:</p>

<pre>  $ddc-&gt;transform([ { string =&gt; [
    'study_results', undef,
    sub { [ string =&gt; $_[2].' IN MICE' ] }
  ] } ], $ddc-&gt;expand($data));
</pre>
<p>or</p>

<pre>  $ddc-&gt;transform([ { string =&gt; [
    qr/^study_results$/, sub { 1 },
    sub { [ string =&gt; $_[2].' IN MICE' ] }
  ] } ], $ddc-&gt;expand($data));
</pre>
<p>Note that while the $tfspec is not passed to transform subroutines, for the duration of the &quot;transform&quot; call the &quot;transforms&quot; option is localised to the provided routine, so</p>

<pre>  sub {
    my ($self, $type, $payload, $path) = @_;
    my $tfspec = $self-&gt;transforms;
    ...
  }
</pre>
<p>will return the top level $tfspec passed to the transform call.</p>
<p>Thanks to &lt;http://twitter.com/justsaysinmice&gt; for the inspiration.</p> <h3>format</h3>
<pre>  my $formatted = $ddc-&gt;format($exp);
</pre>
<p>Takes expanded tagged data and renders it to a formatted string, suitable for printing or warning or etc.</p>
<p>Accepts the following type tags: &quot;array&quot;, &quot;list&quot;, &quot;hash&quot;, &quot;key&quot;, &quot;string&quot;, &quot;thing&quot;. Arrays and hashes are formatted as compactly as possible within the constraint of &quot;max_width&quot;, but if overflow occurs then DDC falls back to spilling everything vertically, so newlines are used for most spacing and therefore it doesn't exceed the max width any more than strictly necessary.</p>
<p>Strings are formatted as single quote if obvious, and double quote if not.</p>
<p>Keys are treated as strings when present as hash values, but when an element of array values, are formatted ask &quot;the_key =&gt;&quot; where possible.</p>
<p>Lists are formatted as single line &quot;qw()&quot; expressions if possible, or &quot;( ... )&quot; if not.</p>
<p>Arrays and hashes are formatted in the manner to which one would hope readers are accustomed, except more compact.</p> <h2>ALGORITHM</h2>
<p>The following is a description of the current algorithm of DDC. We reserve the right to change it for the better.</p>
<p>If you didn't already read the overview examples in &quot;WHY&quot; do that first.</p>
<p>Vertical mode means DDC has given up on fitting within the desired width and is now just trying to not use <i>too</i> much vertical space.</p>
<p>Oneline mode is DDC testing to see if a single line rendering of something will fit within the available space. Things will often be rendered more than once since DDC is optimising for compact readable output rather than raw straight line performance.</p> <h3>Top level formatting</h3>
<p>If something is formatted and the remaining width is zero or negative, DDC accepts default on &quot;max_width&quot; and bails out to a fully vertical approach so it overflows the desired width no more than necessary.</p> <h3>Array formatting</h3>
<p>If already in vertical mode, formats one array element per line, appended with &quot;,&quot;:</p>

<pre>  [
    1,
    2,
    3
  ]
</pre>
<p>If in possible oneline mode, formats all but the last element according to the &quot;Array element&quot; rules, the last element according to normal formatting, and joins them with ' ' in the hopes this is narrow enough. Return this if oneline is forced or it fits:</p>

<pre>  [ 1, 2, 3 ]
</pre>
<p>If there's only a single internal member, tries to use the &quot;Single entry formatting&quot; strategy to cuddle it.</p>

<pre>  [ [
    &lt;something inside&gt;
  ] ]
</pre>
<p>Otherwise, attempts to bundle things as best possible: Each element is formatted according to the &quot;Array element&quot; rules, and multiple results are concatenated together onto a single line where that still remains within the available width.</p>

<pre>  [
    'foo', 'bar', 'baz',
    'red', 'white', 'blue',
  ]
</pre> <h3>Array element</h3>
<p>Elements are normally formatted as &quot;$formatted.','&quot; except if an element is of type &quot;key&quot; in which cases it becomes &quot;$key =&gt;&quot;.</p>

<pre>  &quot;whatever the smeg&quot;,
  smeg_off =&gt;
</pre> <h3>List formatting</h3>
<p>The type &quot;list&quot; is synthetic and only introduced by transforms.</p>
<p>It is formatted identically to an arrayref except with &quot;( )&quot; instead of &quot;[ ]&quot;, with the exception that if it consists of only plain strings and will fit onto a single line, it formats as a &quot;qw(x y x)&quot; style list.</p>

<pre>  qw(foo bar baz)
  (
    'foo',
    'bar',
    'baz',
  )
</pre> <h3>Single entry formatting</h3>
<p>Where possible, a single entry will be cuddled such that the opening delimiters are both on the first line, and the closing delimiters both on the final line, to reduce the vertical space consumption of nested single entry array and/or hashrefs.</p>

<pre>  to =&gt; { -select =&gt; {
      ...
  } }
  [ 'SRV:8FB66F32' ], [ [
      '/opt/voice-srvc-native/bin/async-srvc-att-gateway-poller', 33,
      'NERV::Voice::SRV::Native::AsyncSRVATTGatewayPoller::main',
  ] ],
</pre> <h3>Hash formatting</h3>
<p>If already in vertical mode, key/value pairs are formatted separated by newlines, with no attention paid to key length.</p>

<pre>  {
    foo =&gt; ...,
    bar =&gt; ...,
  }
</pre>
<p>If potentially in oneline mode, key/value pairs are formatted separated by ', ' and the value is returned if forced or if remaining width allows the oneline rendering.</p>

<pre>  { foo =&gt; ..., bar =&gt; ... }
</pre>
<p>Otherwise, all key/value pairs are formatted as &quot;key =&gt; value&quot; where possible, but if the first line of the value is too long, the value is moved to the next line and indented.</p>

<pre>  key =&gt; 'shortvalue'
  key =&gt;
    'overlylongvalue'
</pre>
<p>If there's only a single such key/value pair, tries to use the &quot;Single entry formatting&quot; strategy to cuddle it.</p>

<pre>  { zathrus =&gt; {
      listened_to =&gt; 0,
  } }
</pre>
<p>Otherwise returns key/value pairs indented and separated by newlines</p>

<pre>  {
    foo =&gt; ...,
    bar =&gt; ...,
  }
</pre> <h3>String formatting</h3>
<p>Uses single quotes if sure that's safe, double quotes otherwise.</p>

<pre>  'foo bar baz quux'
  &quot;could have been '' but nicer to not screw up\n the indents with a newline&quot;
</pre>
<p>Attempts to format a string within the available width, using multiple lines and the &quot;.&quot; concatenation operator if necessary,.</p>

<pre>  'this would be an'
  .'annoyingly long'
  .'string'
</pre>
<p>The target width is set to 20 in vertical mode to try and not be too ugly.</p> <h3>Object formatting</h3>
<p>Objects are tested to see if their underlying reference is an array or hash. If so, it's formatted with 'bless( ' prepended and ', $class)' appended. This so far appears to interact nicely with everything else.</p> <h2>AUTHOR</h2>
<p>mst - Matt S Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>None so far.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2019 the Data::Dumper::Compact &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself. See &lt;https://dev.perl.org/licenses/&gt;.</p>
