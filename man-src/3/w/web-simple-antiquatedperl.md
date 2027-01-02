---
title: "Web::Simple::AntiquatedPerl(3)"
name: "web-simple-antiquatedperl"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-simple-antiquatedperl/"
description: "Web::Simple::AntiquatedPerl – the slides from the talk"
---

<p>Web::Simple::AntiquatedPerl – the slides from the talk</p> <h2>WHAT?</h2>
<p>Web::Simple was originally introduced in a talk at the Italian Perl Workshop, entitled Antiquated Perl.</p>
<p>The video is available on the Shadowcat site: &lt;http://www.shadowcat.co.uk/archive/conference-video/ipw-2009/antiquated&gt;</p>
<p>If you don't particularly want to watch me confusing a bunch of Italian perl mongers, the slides are reproduced below.</p> <h2>SLIDES</h2>
<pre>  Antiquated
  Perl
  ----
  Modern
  Perl?
  ----
  Post
  Modern
  Perl
  ----
  Enlightened
  Perl
  ----
  everybody
  knows
  ----
  Catalyst
  Moose
  DBIx::Class
  ----
  Modern
  Perl?
  ----
  perl5
  v10
  ----
    given ($x) {
      when (3) {
    ...
  ----
  ~~
  ----
  what's the
  opposite?
  ----
  Old
  Perl?
  ----
  if it 
  works
  ----
  Legacy
  Perl?
  ----
  not
  interesting
  ----
  Stupid
  Perl
  ----
  *$&amp;^*(^
  FormMail.PL
  ----
  Antiquated
  Perl
  ----
  Antique
  ----
  Old *and*
  beautiful
  ----
  Simple
  Elegant
  ----
    $|++
  ----
    use IO::Handle;
    STDOUT-&gt;autoflush(1);
  ----
  it's core.
  it's fine.
  ----
  but why
  think?
  ----
    select((select(FOO),$|++)[0])
  ----
    (select(FOO),$|++)
    -&gt;
    ($old_selected_fh,$|)
  ----
    (select(FOO),$|++)[0]
    -&gt;
    $old_select_fh
  ----
    select((select(FOO),$|++)[0])
    -&gt;
    use IO::Handle;
    FOO-&gt;autoflush(1)
  ----
  ~~
  ----
    ~~@x
  ----
    ~(~(@x))
  ----
  bitwise
  negation
  ----
  so ...
  ----
    ~@x
    -&gt;
    ~(scalar @x)
  ----
    ~~$number
    -&gt;
    $number
  ----
    ~~@x
    -&gt;
    scalar @x
  ----
    perl -MMoose -e'print ~~keys %INC'
    84
  ----
  overload::constant
  ----
  lets you
  affect
  parsing
  ----
  numbers
  strings
  ----
  q qq qr
  t s qw
  ----
  i18n.pm
  ----
  ~~&quot;$foo bar&quot;
  loc(&quot;_[0] bar&quot;, $foo)
  ----
  for
  ----
    for ($foo) {
      /bar/ and ...
  ----
    for ($foo) {
      /bar/ and return do {
        &lt;code here&gt;
      }
  ----
    /foo/gc
  ----
    /\Gbar/gc
  ----
    sub parse {
      my ($self, $str) = @_;
      for ($str) {
        /match1/gc and return
          $self-&gt;_subparse_1($_)
  ----
    sub _subparse_1 {
      my ($self) = @_;
      for ($_[1]) {
        /\Gsubmatch1/gc ...
  ----
  prototypes
  ----
    sub foo (&amp;) {
  ----
    foo {
      ...
    };
  ----
    prototype \&amp;foo
  ----
  typeglobs
  ----
    *{&quot;${package}::${name}&quot;}
      = sub { ... }
  ---- 
    local
  ----
    local $_
  ----
    local *Carp::croak
      = \&amp;Carp::confess;
  ----
    do {
      local (@ARGV, $/) = $file;
      &lt;&gt;
    }
  ----
  strict
  and
  warnings
  ----
    strict-&gt;import
  ----
  affects
  compilation
  scope
  ----
    sub strict_and_warnings::import {
      strict-&gt;import;
      warnings-&gt;import;
    }
  ----
    use strict_and_warnings;
  ----
  $^H
  %^H
  ----
    $^H |= 0x20000;
    $^H{'foo'}
      = bless($foo, 'My::Foo');
  ----
    sub My::Foo::DESTROY {
  ----
    delete ${$package}{myimport}
  ----
  B::Hooks::EndOfScope
  ----
  tie
  ----
    tie $var, 'Foo';
  ----
    sub FETCH
    sub STORE
  ----
  Scalar
  Array
  Hash
  Handle
  ----
  now ...
  ----
  mst: destruction
  testing technology
  since March 1983
  ----
  3 days
  old
  ----
  2 weeks
  early
  ----
  incubator
  ----
  glass box
  plastic tray
  heater
  ----
  design
  flaw
  ----
  BANG
  ----
  so ...
  ----
  interesting
  fact
  ----
  prototypes
  only warn
  when parsed
  ----
  error when
  compiled
  ----
  so ...
  ----
    dispatch [
      sub (GET + /) { ... },
      sub (GET + /user/*) { ... }
    ];
  ----
    foreach my $sub (@$dispatch) {
      my $proto = prototype $sub;
      $parser-&gt;parse($proto);
      ...
  ----
    PARSE: { do {
      push @match, $self-&gt;_parse_spec_section($spec)
        or $self-&gt;_blam(&quot;Unable to work out what the next section is&quot;);
      last PARSE if (pos == length);
      /\G\+/gc or $self-&gt;_blam('Spec sections must be separated by +');
    } until (pos == length) };
  ----
    sub _blam {
      my ($self, $error) = @_;
      my $hat = (' ' x pos).'^';
      die &quot;Error parsing dispatch specification: ${error}\n
    ${_}
    ${hat} here\n&quot;;
    }
  ----
    Error parsing ...
    GET+/foo
       ^ here
  ----
    sub (GET + /user/*) {
     my ($self, $user) = @_;
  ----
  I hate
  fetching
  $self
  ----
    *{&quot;${app}::self&quot;}
      = \${&quot;${app}::self&quot;};
  ----
  use vars
  ----
    sub _run_with_self {
      my ($self, $run, @args) = @_;
      my $class = ref($self);
      no strict 'refs';
      local *{&quot;${class}::self&quot;} = \$self;
      $self-&gt;$run(@args);
    }
  ----
  HTML
  output
  ----
  templates
  ----
  HTML is
  NOT TEXT
  ----
    &lt;div&gt;,
      $text,
    &lt;/div&gt;;
  ----
  &lt;div&gt;
  ----
  &lt;$fh&gt;
  ----
    tie *{&quot;${app}::${name}&quot;},
      'XML::Tags::TIEHANDLE',
      &quot;&lt;${name}&gt;&quot;;
  ----
    sub TIEHANDLE { my $str = $_[1]; bless \$str, $_[0] }
    sub READLINE { ${$_[0]} }
  ----
    sub DESTROY {
      my ($into, @names) = @$_[0];
      no strict 'refs';
      delete ${$into}{$_}
        for @names;
    }
  ----
  &lt;/div&gt;
  ----
  glob('/div');
  ----
    *CORE::GLOBAL::glob
      = sub { ... };
  ----
    delete
      ${CORE::GLOBAL::}{glob};
  ----
    sub foo {
      use XML::Tags qw(div);
      &lt;div&gt;, &quot;foo!&quot;, &lt;/div&gt;;
    }
  ----
  what about
  interpolation
  ----
    my $stuff = 'foo&quot;bar';
    &lt;a href=&quot;$stuff&quot;&gt;
  ----
  hmm ...
  ----
  overload::constant!
  ----
    glob('a href=&quot;'.$stuff.'&quot;');
  ----
    glob(
      bless(\'a href=&quot;', 'MagicTag')
      .$stuff
      .bless(\'&quot;', 'MagicTag')
    )
  ----
    use overload
      '.' =&gt; 'concat';
  
    sub concat {
  ----
  hooking
  it up
  ----
    sub (.html) {
      filter_response {
        $self-&gt;render_html($_[1])
      }
    }
  ----
    bless(
      $_[1],
      'Web::Simple::ResponseFilter'
    );
  ----
    if ($self-&gt;_is_response_filter($result)) {
      return $self-&gt;_run_with_self(
        $result,
        $self-&gt;_run_dispatch_for($new_env, \@disp)
      );
    }
  ----
  and the result?
  ----
   goto &amp;demo;
  ----
  questions?
  ----
  thank
  you
</pre> <h2>AUTHOR</h2>
<p>Matt S. Trout &lt;mst@shadowcat.co.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011 Matt S. Trout &lt;mst@shadowcat.co.uk&gt;</p> <h2>LICENSE</h2>
<p>This text is free documentation under the same license as perl itself.</p>
