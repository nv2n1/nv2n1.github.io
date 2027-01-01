---
title: "Type::Tiny::Manual::UsingWithMoo(3)"
name: "type-tiny-manual-usingwithmoo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-usingwithmoo/"
description: "Type::Tiny::Manual::UsingWithMoo – basic use of Type::Tiny with Moo"
---

<p>Type::Tiny::Manual::UsingWithMoo – basic use of Type::Tiny with Moo</p> <h2>MANUAL</h2> <h3>Type Constraints</h3>
<p>Consider the following basic Moo class:</p>

<pre>  package Horse {
    use Moo;
    use namespace::autoclean;
    
    has name       =&gt; ( is =&gt; 'ro' );
    has gender     =&gt; ( is =&gt; 'ro' );
    has age        =&gt; ( is =&gt; 'rw' );
    has children   =&gt; ( is =&gt; 'ro', default =&gt; sub { [] } );
  }
</pre>
<p>Code like this seems simple enough:</p>

<pre>  my $br = Horse-&gt;new(name =&gt; &quot;Bold Ruler&quot;, gender =&gt; 'm', age =&gt; 16);
  push @{ $br-&gt;children },
    Horse-&gt;new(name =&gt; 'Secretariat', gender =&gt; 'm', age =&gt; 0);
</pre>
<p>However, once you step away from very simple use of the class, things can start to go wrong. When we push a new horse onto &quot;@{ $br-&gt;children }&quot;, we are assuming that &quot;$br-&gt;children&quot; returned an arrayref.</p>
<p>What if the code that created the $br horse had instantiated it like this?</p>

<pre>  my $br = Horse-&gt;new(name =&gt; &quot;Bold Ruler&quot;, children =&gt; 'no');
</pre>
<p>It is for this reason that it's useful for the Horse class to perform some basic sanity-checking on its own attributes.</p>

<pre>  package Horse {
    use Moo;
    use Types::Standard qw( Str Num ArrayRef );
    use namespace::autoclean;
    
    has name       =&gt; ( is =&gt; 'ro', isa =&gt; Str );
    has gender     =&gt; ( is =&gt; 'ro', isa =&gt; Str );
    has age        =&gt; ( is =&gt; 'rw', isa =&gt; Num );
    has children   =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; ArrayRef,
      default =&gt; sub { return  [] },
    );
  }
</pre>
<p>Now, if you instantiate a horse like this, it will throw an error:</p>

<pre>  my $br = Horse-&gt;new(name =&gt; &quot;Bold Ruler&quot;, children =&gt; 'no');
</pre>
<p>The first type constraint we used here was <b>Str</b>. This is type constraint that requires values to be strings.</p>
<p>Note that although &quot;undef&quot; is not a string, the empty string is still a string and you will often want to check that a string is non-empty. We could have done this:</p>

<pre>  use Types::Common::String qw( NonEmptyStr );
  has name =&gt; ( is =&gt; 'ro', isa =&gt; NonEmptyStr );
</pre>
<p>While most of the type constraints we will use in this manual are defined in Types::Standard, the Types::Common::String type library also defines many useful type constraints.</p>
<p>We have required the horse's age to be a number. This is also a common, useful type constraint. If we want to make sure it's a whole number, we could use:</p>

<pre>  use Types::Standard qw( Int );
  has age =&gt; ( is =&gt; 'rw', isa =&gt; Int );
</pre>
<p>Or because negative numbers make little sense as an age:</p>

<pre>  use Types::Common::Numeric qw( PositiveOrZeroInt );
  has age =&gt; ( is =&gt; 'rw', isa =&gt; PositiveOrZeroInt );
</pre>
<p>The Types::Common::Numeric library defines many useful subtypes of <b>Int</b> and <b>Num</b>, such as <b>PositiveInt</b> and <b>PositiveOrZeroInt</b>.</p>
<p>The last type constraint we've used in this example is <b>ArrayRef</b>. This requires the value to be a reference to an array.</p>
<p>Types::Standard also provides <b>HashRef</b> and <b>CodeRef</b> type constraints. An example of using the latter:</p>

<pre>  package Task {
    use Moo;
    use Types::Standard qw( CodeRef Bool );
    has on_success =&gt; ( is =&gt; 'ro', isa =&gt; CodeRef );
    has on_failure =&gt; ( is =&gt; 'ro', isa =&gt; CodeRef );
    has finished   =&gt; ( is =&gt; 'ro', isa =&gt; Bool, default =&gt; 0 );
    ...;
  }
  
  my $task = Task-&gt;new(
    on_success =&gt; sub { ... },
    on_failure =&gt; sub { ... },
    ...,
  );
</pre>
<p>The <b>Bool</b> type constraint accepts &quot;1&quot; as a true value, and &quot;0&quot;, &quot;&quot;, or undef as false values. No other values are accepted.</p>
<p>There exists an <b>Object</b> type constraint that accepts any blessed object.</p>

<pre>  package Horse {
    use Moo;
    use Types::Standard qw( Object );
    use namespace::autoclean;
    
    ...;  # name, gender, age, children
    has father =&gt; ( is =&gt; 'ro', isa =&gt; Object );
    has mother =&gt; ( is =&gt; 'ro', isa =&gt; Object );
  }
</pre>
<p>Finally, another useful type constraint to know about is <b>Any</b>:</p>

<pre>  use Types::Standard qw( Any );
  has stuff =&gt; ( is =&gt; 'rw', isa =&gt; Any );
</pre>
<p>This type constraint allows any value; it is essentially the same as not doing any type check, but makes your intent clearer. Where possible, Type::Tiny will optimize away this type check, so it should have little (if any) impact on performance.</p> <h3>Parameterized Types</h3>
<p>Let's imagine we want to keep track of our horse's race wins:</p>

<pre>  package Horse {
    use Moo;
    use Types::Standard qw( Str Num ArrayRef );
    use namespace::autoclean;
    
    ...;  # name, gender, age, children
    has wins =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; ArrayRef,
      default =&gt; sub { return [] },
    );
  }
</pre>
<p>We can create a horse like this:</p>

<pre>  my $br = Horse-&gt;new(
    name    =&gt; &quot;Bold Ruler&quot;,
    gender  =&gt; 'm',
    age     =&gt; 4,
    wins    =&gt; [&quot;Futurity Stakes 1956&quot;, &quot;Juvenile Stakes 1956&quot;],
  );
</pre>
<p>The list of wins is an arrayref of strings. The <b>ArrayRef</b> type constraint prevents it from being set to a hashref, for example, but it doesn't ensure that everything in the arrayref is a string. To do that, we need to parameterize the type constraint:</p>

<pre>  has wins =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef[Str],
    default =&gt; sub { return [] },
  );
</pre>
<p>Thanks to the <b>ArrayRef[Str]</b> parameterized type, the constructor will throw an error if the arrayref you pass to it contains anything non-string.</p>
<p>An alternative way of writing this is:</p>

<pre>  has wins =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef-&gt;of(Str),
    default =&gt; sub { return [] },
  );
</pre>
<p>Which way you choose is largely a style preference. TIMTOWTDI!</p>
<p>Note that although the constructor and any setter/accessor method will perform type checks, it is possible to bypass them using:</p>

<pre>  push @{ $br-&gt;wins }, $not_a_string;
</pre>
<p>The constructor isn't being called here, and although the accessor <i>is</i> being called, it's being called as a reader, not a writer, so never gets an opportunity to inspect the value being added. (It is possible to use &quot;tie&quot; to solve this, but that will be covered later.)</p>
<p>And of course, if you directly poke at the underlying hashref of the object, all bets are off:</p>

<pre>  $br-&gt;{wins} = $not_an_arrayref;
</pre>
<p>So type constraints do have limitations. Careful API design (and not circumventing the proper API) can help.</p>
<p>The <b>HashRef</b> type constraint can also be parameterized:</p>

<pre>  package Design {
    use Moo;
    use Types::Standard qw( HashRef Str );
    has colours =&gt; ( is =&gt; 'ro', isa =&gt; HashRef[Str] );
  }
  
  my $eiffel65 = Design-&gt;new(
    colours =&gt; { house =&gt; &quot;blue&quot;, little_window =&gt; &quot;blue&quot; },
  );
</pre>
<p>The <b>HashRef[Str]</b> type constraint ensures the <i>values</i> of the hashref are strings; it doesn't check the keys of the hashref because keys in Perl hashes are always strings!</p>
<p>If you do need to constrain the keys, it is possible to use a parameterized <b>Map</b> constraint:</p>

<pre>  use Types::Common::String qw( NonEmptyStr );
  use Types::Standard qw( Map );
  has colours =&gt; ( is =&gt; 'ro', isa =&gt; Map[NonEmptyStr, NonEmptyStr] );
</pre>
<p><b>Map</b> takes two parameters; the first is a type to check keys against and the second is a type to check values against.</p>
<p>Another useful type constraint is the <b>Tuple</b> type constraint.</p>

<pre>  use Types::Standard qw( ArrayRef Tuple );
  use Types::Common::Numeric qw( PositiveInt );
  use Types::Common::String qw( NonEmptyStr );
  
  has wins =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef[ Tuple[PositiveInt, NonEmptyStr] ],
    default =&gt; sub { return [] },
  );
</pre>
<p>The <b>Tuple[PositiveInt, NonEmptyStr]</b> type constraint checks that a value is a two-element arrayref where the first element is a positive integer and the second element is a non-empty string. For example:</p>

<pre>  my $br = Horse-&gt;new(
    name    =&gt; &quot;Bold Ruler&quot;,
    wins    =&gt; [
      [ 1956, &quot;Futurity Stakes&quot; ],
      [ 1956, &quot;Juvenile Stakes&quot; ],
    ],
  );
</pre>
<p>As you can see, parameterized type constraints may be nested to arbitrary depth, though of course the more detailed your checks become, the slower they will perform.</p>
<p>It is possible to have tuples with variable length. For example, we may wish to include the jockey name in our race wins when it is known.</p>

<pre>  use Types::Standard qw( ArrayRef Tuple Optional );
  use Types::Common::Numeric qw( PositiveInt );
  use Types::Common::String qw( NonEmptyStr );
  
  has wins =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef[
      Tuple[ PositiveInt, NonEmptyStr, Optional[NonEmptyStr] ]
    ],
    default =&gt; sub { return [] },
  );
</pre>
<p>The third element will be checked if it is present, but forgiven if it is absent.</p>
<p>Or we could just allow tuples to contain an arbitrary list of strings after the year and race name:</p>

<pre>  use Types::Standard qw( ArrayRef Tuple Str Slurpy );
  use Types::Common::Numeric qw( PositiveInt );
  use Types::Common::String qw( NonEmptyStr );
  
  has wins =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef[
      Tuple[ PositiveInt, NonEmptyStr, Slurpy[ ArrayRef[Str] ] ]
    ],
    default =&gt; sub { return [] },
  );
</pre>
<p>The <b>Slurpy[ ArrayRef[Str] ]</b> type will &quot;slurp&quot; all the remaining items in the tuple into an arrayref and check it against <b>ArrayRef[Str]</b>.</p>
<p>It's even possible to do this:</p>

<pre>  use Types::Standard qw( ArrayRef Tuple Any Slurpy );
  use Types::Common::Numeric qw( PositiveInt );
  use Types::Common::String qw( NonEmptyStr );
  
  has wins =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef[ 
      Tuple[ PositiveInt, NonEmptyStr, Slurpy[Any] ]
    ],
    default =&gt; sub { return [] },
  );
</pre>
<p>With this type constraint, any elements after the first two will be slurped into an arrayref and we don't check that arrayref at all. (In fact, the implementation of the <b>Tuple</b> type is smart enough to not bother creating the temporary arrayref to check.)</p>
<p><b>Dict</b> is the equivalent of <b>Tuple</b> for checking values of hashrefs.</p>

<pre>  use Types::Standard qw( ArrayRef Dict Optional );
  use Types::Common::Numeric qw( PositiveInt );
  use Types::Common::String qw( NonEmptyStr );
  
  has wins =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef[
      Dict[
        year    =&gt; PositiveInt,
        race    =&gt; NonEmptyStr,
        jockey  =&gt; Optional[NonEmptyStr],
      ],
    ],
    default =&gt; sub { return [] },
  );
</pre>
<p>An example of using it:</p>

<pre>  my $br = Horse-&gt;new(
    name    =&gt; &quot;Bold Ruler&quot;,
    wins    =&gt; [
      { year =&gt; 1956, race =&gt; &quot;Futurity Stakes&quot;, jockey =&gt; &quot;Eddie&quot; },
      { year =&gt; 1956, race =&gt; &quot;Juvenile Stakes&quot; },
    ],
  );
</pre>
<p>The <b>Slurpy</b> type does work for <b>Dict</b> too:</p>

<pre>  Dict[
    year    =&gt; PositiveInt,
    race    =&gt; NonEmptyStr,
    jockey  =&gt; Optional[NonEmptyStr],
    ()      =&gt; Slurpy[ HashRef[Str] ],  # other Str values allowed
  ]
</pre>
<p>And &quot;Slurpy[Any]&quot; means what you probably think it means:</p>

<pre>  Dict[
    year    =&gt; PositiveInt,
    race    =&gt; NonEmptyStr,
    jockey  =&gt; Optional[NonEmptyStr],
    ()      =&gt; Slurpy[Any], # allow hashref to contain absolutely anything else
  ]
</pre>
<p>Going back to our first example, there's an opportunity to refine our <b>ArrayRef</b> constraint:</p>

<pre>  package Horse {
    use Moo;
    use Types::Standard qw( Str Num ArrayRef );
    use namespace::autoclean;
    
    has name       =&gt; ( is =&gt; 'ro', isa =&gt; Str );
    has gender     =&gt; ( is =&gt; 'ro', isa =&gt; Str );
    has age        =&gt; ( is =&gt; 'rw', isa =&gt; Num );
    has children   =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; ArrayRef[ InstanceOf[&quot;Horse&quot;] ],
      default =&gt; sub { return [] },
    );
  }
</pre>
<p>The <b>InstanceOf[&quot;Horse&quot;]</b> type constraint checks that a value is a blessed object in the Horse class. So the horse's children should be an arrayref of other Horse objects.</p>
<p>Internally it just checks &quot;$_-&gt;isa(&quot;Horse&quot;)&quot; on each item in the arrayref.</p>
<p>It is sometimes useful to instead check &quot;$_-&gt;DOES($role)&quot; or &quot;$_-&gt;can($method)&quot; on an object. For example:</p>

<pre>  package MyAPI::Client {
    use Moo;
    use Types::Standard qw( HasMethods );
    
    has ua =&gt; (is =&gt; 'ro', isa =&gt; HasMethods[&quot;get&quot;, &quot;post&quot;] );
  }
</pre>
<p>The <b>ConsumerOf</b> and <b>HasMethods</b> parameterizable types allow you to easily check roles and methods of objects.</p>
<p>The <b>Enum</b> parameterizable type allows you to accept a more limited set of string values. For example:</p>

<pre>  use Types::Standard qw( Enum );
  has gender =&gt; ( is =&gt; 'ro', isa =&gt; Enum[&quot;m&quot;,&quot;f&quot;] );
</pre>
<p>Or if you want a little more flexibility, you can use <b>StrMatch</b> which allows you to test strings against a regular expression:</p>

<pre>  use Types::Standard qw( StrMatch );
  has gender =&gt; ( is =&gt; 'ro', isa =&gt; StrMatch[qr/^[MF]/i] );
</pre>
<p>Or <b>StrLength</b> to check the maximum and minimum length of a string:</p>

<pre>  use Types::Common::String qw( StrLength );
  has name =&gt; ( is =&gt; 'ro', isa =&gt; StrLength[3, 100] );
</pre>
<p>The maximum can be omitted.</p>
<p>Similarly, the maximum and minimum values for a numeric type can be expressed using <b>IntRange</b> and <b>NumRange</b>:</p>

<pre>  use Types::Common::Numeric qw( IntRange );
  # values over 200 are probably an input error
  has age =&gt; ( is =&gt; 'ro', isa =&gt; IntRange[0, 200] );
</pre>
<p>Parameterized type constraints are one of the most powerful features of Type::Tiny, allowing a small set of constraints to be combined in useful ways.</p> <h3>Type Coercions</h3>
<p>It is often good practice to be liberal in what you accept.</p>

<pre>  package Horse {
    use Moo;
    use Types::Standard qw( Str Num ArrayRef Bool );
    use namespace::autoclean;
    
    ...;  # name, gender, age, children, wins
    has is_alive =&gt; ( is =&gt; 'rw', isa =&gt; Bool, coerce =&gt; 1 );
  }
</pre>
<p>The &quot;coerce&quot; option indicates that if a value is given which <i>does not</i> pass the <b>Bool</b> type constraint, then it should be coerced (converted) into something that does.</p>
<p>The definition of <b>Bool</b> says that to convert a non-boolean to a bool, you just do &quot;!! $non_bool&quot;. So all of the following will be living horses:</p>

<pre>  Horse-&gt;new(is_alive =&gt; 42)
  Horse-&gt;new(is_alive =&gt; [])
  Horse-&gt;new(is_alive =&gt; &quot;false&quot;) # in Perl, string &quot;false&quot; is true!
</pre>
<p><b>Bool</b> is the only type constraint in Types::Standard that has a coercion defined for it. The <b>NumericCode</b>, <b>UpperCaseStr</b>, <b>LowerCaseStr</b>, <b>UpperCaseSimpleStr</b>, and <b>LowerCaseSimpleStr</b> types from Types::Common::String also have conversions defined.</p>
<p>The other built-in constraints do not define any coercions because it would be hard to agree on what it means to coerce from, say, a <b>HashRef</b> to an <b>ArrayRef</b>. Do we keep the keys? The values? Both?</p>
<p>But it is pretty simple to add your own coercions!</p>

<pre>  use Types::Standard qw( ArrayRef HashRef Str );
  has things =&gt; (
    is     =&gt; 'rw',
    isa    =&gt; ArrayRef-&gt;plus_coercions(
      HashRef,     sub { [ values %$_ ] },
      Str,         sub { [ split /;/, $_ ] },
    ),
    coerce =&gt; 1,
  );
</pre>
<p>(Don't ever forget the &quot;coerce =&gt; 1&quot;!)</p>
<p>If a hashref is provided, the values will be used, and if a string is provided, it will be split on the semicolon. Of course, if an arrayref if provided, it already passes the type constraint, so no conversion is necessary.</p>
<p>The coercions should be pairs of &quot;from types&quot; and code to coerce the value. The code can be a coderef (as above) or just string of Perl code (as below). Strings of Perl code can usually be optimized better by Type::Tiny's internals, so are generally preferred. Thanks to Perl's &quot;q{...}&quot; operator, they can look just as clean and pretty as coderefs.</p>

<pre>  use Types::Standard qw( ArrayRef HashRef Str );
  has things =&gt; (
    is     =&gt; 'rw',
    isa    =&gt; ArrayRef-&gt;plus_coercions(
      HashRef,     q{ [ values %$_ ] },
      Str,         q{ [ split /;/, $_ ] },
    ),
    coerce =&gt; 1,
  );
</pre>
<p>Coercions are deeply applied automatically, so the following will do what you expect.</p>

<pre>  has inputs =&gt; (
    is     =&gt; 'ro',
    isa    =&gt; ArrayRef-&gt;of(Bool),
    coerce =&gt; 1
  );
</pre>
<p>I am, of course, assuming you expect something like:</p>

<pre>  my $coerced = [ map { !!$_ } @$orig ];
</pre>
<p>If you were assuming that, congratulations! We are on the same wavelength.</p>
<p>And of course you can still add more coercions to the inherited ones...</p>

<pre>  has inputs =&gt; (
    is     =&gt; 'ro',
    isa    =&gt; ArrayRef-&gt;of(Bool)-&gt;plus_coercions(Str, sub {...}),
    coerce =&gt; 1
  );
</pre> <h3>Type Defaults</h3>
<p>A previous example included:</p>

<pre>  has children =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef,
    default =&gt; sub { return [] },
  );
</pre>
<p>It's actually pretty common that you'll want an arrayref attribute to default to being an empty arrayref, a numeric attribute to default to zero, etc. Type::Tiny provides a method for that:</p>

<pre>  has children =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef,
    default =&gt; ArrayRef-&gt;type_default,
  );
</pre>
<p>Many of the types in Types::Standard have sensible type defaults defined.</p> <h3>Method Parameters</h3>
<p>So far we have just concentrated on the definition of object attributes, but type constraints are also useful to validate method parameters.</p>
<p>Let's remember our attribute for keeping track of a horse's race wins:</p>

<pre>  use Types::Standard qw( ArrayRef Tuple Optional );
  use Types::Common::Numeric qw( PositiveInt );
  use Types::Common::String qw( NonEmptyStr );
  
  has wins =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef[
      Tuple[ PositiveInt, NonEmptyStr, Optional[NonEmptyStr] ]
    ],
    default =&gt; sub { return [] },
  );
</pre>
<p>Because we don't trust outside code to push new entries onto this array, let's define a method in our class to do it.</p>

<pre>  package Horse {
    ...;
    
    sub add_win ( $self, $year, $race, $jockey ) {
      my $win = [
        $year,
        $race,
        $jockey ? $jockey : (),
      ];
      push $self-&gt;wins-&gt;@*, $win;
      return $self;
    }
  }
</pre>
<p>This works pretty well, but we're still not actually checking the values of $year, $race, and $jockey. Let's use Type::Params for that:</p>

<pre>  package Horse {
    use Types::Common::Numeric qw( PositiveInt );
    use Types::Common::String qw( NonEmptyStr );
    use Type::Params qw( signature_for );
    use constant { true =&gt; !!1, false =&gt; !!0 };
    ...;
    
    signature_for add_win =&gt; (
      method     =&gt; true,    # it's a method, so has $self
      positional =&gt; [
        PositiveInt,
        NonEmptyStr,
        NonEmptyStr, { optional =&gt; true },
      ],
    );
    
    sub add_win ( $self, $year, $race, $jockey ) {
      my $win = [
        $year,
        $race,
        $jockey ? $jockey : (),
      ];
      push $self-&gt;wins-&gt;@*, $win;
      return $self;
    }
  }
</pre>
<p>The &quot;add_win&quot; method will be wrapped with code that checks incoming arguments, throwing an exception if they fail to meet requirements. It will also perform coercions if types have them (and you don't even need to remember &quot;coerce =&gt; 1&quot;; it's automatic) and can even add in defaults:</p>

<pre>  signature_for add_win =&gt; (
    method     =&gt; true,
    positional =&gt; [
      PositiveInt,
      NonEmptyStr,
      NonEmptyStr, { default =&gt; sub { &quot;Eddie&quot; } },
    ],
  );
</pre>
<p>The generalized syntax for positional parameters in &quot;signature_for&quot; is:</p>

<pre>  signature_for $method_name =&gt; (
    %general_options,
    positional =&gt; [
      TypeForFirstParam,  \%options_for_first_param,
      TypeForSecondParam, \%options_for_second_param,
      ...,
    ],
  );
</pre>
<p>As a shortcut for the &quot;{ optional =&gt; true }&quot; option, you can just use <b>Optional</b> like in <b>Tuple</b>.</p>

<pre>  signature_for add_win =&gt; (
    method     =&gt; true,
    positional =&gt; [
      PositiveInt,
      NonEmptyStr,
      Optional[NonEmptyStr],
    ],
  );
</pre>
<p>You can also use 0 (or &quot;builtin::false&quot; if your Perl is new enough) and 1 (or &quot;builtin::true&quot;) as shortcuts for <b>Optional[Any]</b> and <b>Any</b>. The following checks that the first parameter is a positive integer, the second parameter is required (but doesn't care what value it is) and a third parameter is allowed but not required.</p>

<pre>  signature_for thingy =&gt; ( positional =&gt; [ PositiveInt, 1, 0 ] );
</pre>
<p>It is possible to accept a variable number of values using <b>Slurpy</b>:</p>

<pre>  package Horse {
    use Types::Common::Numeric qw( PositiveInt );
    use Types::Common::String qw( NonEmptyStr );
    use Types::Standard qw( ArrayRef Slurpy );
    use Type::Params qw( signature_for );
    use constant { true =&gt; !!1, false =&gt; !!0 };
    ...;
    
    signature_for add_wins_for_year =&gt; (
      method     =&gt; true,
      positional =&gt; [
        PositiveInt,
        Slurpy[ ArrayRef[NonEmptyStr] ],
      ],
    );
    
    sub add_wins_for_year ( $self, $year, $races ) {
      for my $race ( $races-&gt;@* ) {
        push $self-&gt;wins-&gt;@*, [ $year, $race ];
      }
      return $self;
    }
  }
</pre>
<p>It would be called like this:</p>

<pre>  $bold_ruler-&gt;add_wins_for_year(
    1956,
    &quot;Futurity Stakes&quot;,
    &quot;Juvenile Stakes&quot;,
  );
</pre>
<p>The additional parameters are slurped into an arrayref and checked against <b>ArrayRef[NonEmptyStr]</b>. Note that with a slurpy arrayref like this, the method receives the values as an arrayref even though they were passed as a list.</p>
<p>Optional parameters are only allowed after required parameters, and <b>Slurpy</b> parameters are only allowed at the end. (And there can only be a at most one <b>Slurpy</b> parameter!)</p>
<p>For methods that accept more than one or two parameters, it is often a good idea to provide them as a hash. For example:</p>

<pre>  $horse-&gt;add_win(
    year    =&gt; 1956,
    race    =&gt; &quot;Futurity Stakes&quot;,
    jockey  =&gt; &quot;Eddie&quot;,
  );
</pre>
<p>This can make your code more readable.</p>
<p>To accept named parameters, use the &quot;named&quot; option instead of &quot;positional&quot;.</p>

<pre>  package Horse {
    use Types::Common::Numeric qw( PositiveInt );
    use Types::Common::String qw( NonEmptyStr );
    use Type::Params qw( signature_for );
    use constant { true =&gt; !!1, false =&gt; !!0 };
    ...;
    
    signature_for add_win =&gt; (
      method     =&gt; true,
      named      =&gt; [
        year    =&gt; PositiveInt,
        race    =&gt; NonEmptyStr,
        jockey  =&gt; NonEmptyStr, { optional =&gt; true },
      ],
    );
    
    sub add_win ( $self, $arg ) {
      my $win = [
        $arg-&gt;year,
        $arg-&gt;race,
        $arg-&gt;has_jockey ? $arg-&gt;jockey : (),
      ];
      push $self-&gt;wins-&gt;@*, $win;
      return $self;
    }
  }
</pre>
<p>The &quot;named&quot; option will bundle all of your named arguments into an object $arg. It allows your method to be called with a list of name-value pairs or a hashref:</p>

<pre>  $horse-&gt;add_win(
    year    =&gt; 1956,
    race    =&gt; &quot;Futurity Stakes&quot;,
    jockey  =&gt; &quot;Eddie&quot;,
  );
  
  $horse-&gt;add_win( {
    year    =&gt; 1956,
    race    =&gt; &quot;Juvenile Stakes&quot;,
  } );
</pre>
<p>It is also possible for your check to <i>accept</i> named parameters but <i>receive</i> a positional list of parameters, using &quot;named_to_list&quot;.</p>

<pre>  package Horse {
    use Types::Common::Numeric qw( PositiveInt );
    use Types::Common::String qw( NonEmptyStr );
    use Type::Params qw( signature_for );
    use constant { true =&gt; !!1, false =&gt; !!0 };
    ...;
    
    signature_for add_win =&gt; (
      method     =&gt; true,
      named      =&gt; [
        year    =&gt; PositiveInt,
        race    =&gt; NonEmptyStr,
        jockey  =&gt; NonEmptyStr, { optional =&gt; true },
      ],
      named_to_list =&gt; true,
    );
    
    sub add_win ( $self, $year, $race, $jockey ) {
      my $win = [
        $year,
        $race,
        $jockey ? $jockey : (),
      ];
      push $self-&gt;wins-&gt;@*, $win;
      return $self;
    }
  }
  
  ...;
  
  $horse-&gt;add_win(
    year    =&gt; 1956,
    race    =&gt; &quot;Futurity Stakes&quot;,
    jockey  =&gt; &quot;Eddie&quot;,
  );
</pre>
<p>Optional and Slurpy named parameters are supported as you'd expect.</p>
<p>For more information on Type::Params, and third-party alternatives, see Type::Tiny::Manual::Params.</p> <h2>NEXT STEPS</h2>
<p>Congratulations! I know this was probably a lot to take in, but you've covered all of the essentials.</p>
<p>You can now set type constraints and coercions for attributes and method parameters in Moo! You are familiar with a lot of the most important and useful type constraints and understand parameterization and how it can be used to build more specific type constraints.</p>
<p>(And I'll let you in on a secret. Using Type::Tiny with Moose or Mouse instead of Moo is exactly the same. You can just replace &quot;use Moo&quot; with &quot;use Moose&quot; in any of these examples and they should work fine!)</p>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::UsingWithMoo2 <p>Advanced use of Type::Tiny with Moo, including unions and intersections, &quot;stringifies_to&quot;, &quot;numifies_to&quot;, &quot;with_attribute_values&quot;, and &quot;where&quot;.</p> </dd>
</dl> <h2>NOTES</h2>
<p>On very old versions of Moo &quot;coerce =&gt; 1&quot; is not supported. Instead you will need to provide a coderef or object overloading &quot;&amp;{}&quot; to coerce. Type::Tiny can provide you with an overloaded object.</p>

<pre>  package Horse {
    use Moo;
    use Types::Standard qw( Str Num ArrayRef Bool );
    use namespace::autoclean;
    
    ...;  # name, gender, age, children, wins
    has is_alive =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; Bool,
      coerce  =&gt; Bool-&gt;coercion,  # overloaded object
    );
  }
</pre>
<p>If you have a very old version of Moo, please upgrade to at least Moo 1.006000 which was the version that added support for &quot;coerce =&gt; 1&quot;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
