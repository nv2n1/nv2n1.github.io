---
title: "String::Print(3)"
name: "string-print"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-print/"
description: "String::Print – printf alternative"
---

<p>String::Print – printf alternative</p> <h2>SYNOPSIS</h2>
<pre><code>  ### Functional interface
  use String::Print;           # simpelest way
  use String::Print qw/printi printp/, %config;
  printi 'age {years}', years =&gt; 12;   # to STDOUT
  my $s = sprinti 'age {years}', years =&gt; 12;  # in variable
  # interpolation of arrays and hashes (serializers)
  printi 'price-list: {prices}', prices =&gt; \@p, _join =&gt; "+";
  printi 'dump: {c}', c =&gt; \%data;
  # same with positional parameters
  printp 'age %d", 12;
  printp 'price-list: %.2f', \@prices;
  printp 'dump: %s', \%settings;
  my $s = sprintp 'age %d", 12;
  # modifiers
  printi 'price: {price%.2f}', price =&gt; 3.14 * EURO;
  # [0.91] more complex interpolation names
  printi 'filename: {c.filename}', c =&gt; \%data;
  printi 'username: {user.name}', user =&gt; $user_object;
  printi 'price: {product.price €}', product =&gt; $db-&gt;product(3);
  ### Object Oriented interface
  use String::Print 'oo', %config;      # import no functions
  my $f = String::Print-&gt;new(%config);
  $f-&gt;printi('age {years}', years =&gt; 12);
  $f-&gt;printp('age %d', 12);
  my $s = $f-&gt;sprinti('age {y}', y =&gt; 12);
  my $s = $f-&gt;sprintp('age %d', 12);
  ### via Log::Report's __* functions (optional translation)
  use Log::Report;             # or Log::Report::Optional
  print __x"age {years}", years =&gt; 12;
  ### via Log::Report::Template (Template Toolkit extension)
  [% SET name = 'John Doe' %]
  [% loc("Dear {name},") %]    # includes translation</code></pre><h2>DESCRIPTION</h2>
<p>This module inserts values into (format) strings. It provides printf() and sprintf() alternatives via both an object oriented and a functional interface.</p>
<p>Read in the &quot;DETAILS&quot; chapter below, why this module provides a better alternative for printf(). Also, some extended <b>examples</b> can be found down there. Take a look at them first, when you start using this module!</p> <h2>METHODS</h2>
<p>See functions <b>printi()</b>, <b>sprinti()</b>, <b>printp()</b>, and <b>sprintp()</b>: you can also call them as method.</p>

<pre>  use String::Print 'oo';
  my $f = String::Print-&gt;new(%config);
  $f-&gt;printi($format, @params);
  # exactly the same functionality:
  use String::Print 'printi', %config;
  printi $format, @params;
</pre>
<p>The Object Oriented interface wins when you need the same configuration in multiple source files, or when you need different configurations within one program. In these cases, the hassle of explicitly using the object has some benefits.</p> <h3>Constructors</h3>
<p>When you use this package with functions, then you do not call the constructor explicitly. In that case, these <b>new()</b> parameters are added to the &quot;&lt;use String::Print&quot;&gt; line.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>The %options of the constructure configure processing options.  <pre> -Option     --Default
  defaults     see modifier docs
  encode_for   undef
  missing_key  &lt;warning&gt;
  modifiers    [ qr/^%\S+/ = \&amp;format_printf]&gt;
  serializers  &lt;useful defaults&gt;
    </pre> </dd>
</dl> <dl> 
<dt>defaults =&gt; \%map</dt> 
<dd>[1.00] change the defaults for some modifiers. This is a %map of modifier name to HASH with modifier specific settings.</dd> 
<dt>encode_for =&gt; \%rules|'HTML'</dt> 
<dd>[0.91] The format string and the inserted values will get encoded according to some %rules. Function encode_entities() provided by HTML::Entities is used when you specify the predefined string &quot;HTML&quot;. See <b>encodeFor()</b> and &quot;Output encoding&quot;.</dd> 
<dt>missing_key =&gt; CODE</dt> 
<dd>[0.91] During interpolation, it may be discovered that a key is missing from the parameter list. In that case, a warning is produced and &quot;undef&quot; inserted. May can overrule that behavior.</dd> 
<dt>modifiers =&gt; ARRAY</dt> 
<dd>Add one or more modifier handlers to power of the formatter. They will get preference over the predefined modifiers, but lower than the modifiers passed to &quot;print[ip]&quot; itself.</dd> 
<dt>serializers =&gt; HASH|ARRAY</dt> 
<dd>How to serialize data elements.</dd>
</dl> <p>» example:</p>

<pre>  my $f = String::Print-&gt;new(
    modifiers   =&gt; [ EUR   =&gt; sub {sprintf &quot;%5.2f e&quot;, $_[0]} ],
    serializers =&gt; [ UNDEF =&gt; sub {'-'} ],
    encode_for  =&gt; 'HTML',
  );
  $f-&gt;printi(&quot;price: {p EUR}&quot;, p =&gt; 3.1415); # price: ␣␣3.14 e
  $f-&gt;printi(&quot;count: {c}&quot;, c =&gt; undef);      # count: -
</pre> <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>addModifiers</b>(PAIRS)</dt> 
<dd>The &quot;PAIRS&quot; are a combination of an selector and a CODE which processes the value when the modifier matches. The selector is a string or (preferred) a regular expression. Later modifiers with the same name overrule earlier definitions. You may also specify an ARRAY of modifiers per <b>printi()</b> or <b>printp()</b>. <p>See section &quot;Interpolation: Modifiers&quot; about the details.</p> </dd> 
<dt>$obj-&gt;<b>defaults</b>($modifier)</dt> 
<dd>[1.00] Returns the current defaults for the $modifier. <p>» example: getting defaults for a modifier</p>  <pre>  my $def = $sp-&gt;defaults('EL');
  say &quot;Default max width is &quot;, $def-&gt;{width};
    </pre> </dd> 
<dt>$obj-&gt;<b>encodeFor</b>(\%settings|undef|($predefined, %overrule))</dt> 
<dd>[0.91] Enable/define the output encoding. The %settings contain the &quot;encoding&quot; CODE and the tag name patterns to &quot;exclude&quot; from encoding. Output for &quot;HTML&quot; is $predefined, but you may %overrule its settings. <p>Read section &quot;Output encoding&quot; about the details.</p> </dd> 
<dt>$obj-&gt;<b>setDefaults</b>(\%defaults|@defaults)</dt> 
<dd>[1.00] Set the defaults for modifiers, either with a HASH where the key modifier name maps to a HASH of settings, or a list of PAIRS. <p>When using the methods in OO style , you can change the defaults at any time. For functional style, the object is hidden.</p> <p>» example: setting defaults</p>  <pre>  $sp-&gt;setDefaults(EL =&gt; {width =&gt; 30}, CHOP =&gt; {width =&gt; 10});
  my %defs = (EL =&gt; {width =&gt; 30}, CHOP =&gt; {width =&gt; 10});
  $sp-&gt;setDefaults(\%defs);
    </pre> </dd>
</dl> <h3>Printing</h3>
<p>The following are provided both as method and as function. The function version is explained further down on this page, because it reads a bit easier, but the object version is most flexible.</p>

<pre>  my $sp = String::Print-&gt;new;
  $sp-&gt;printi([$fh], $format, %data|\%data);        # see printi()
  $sp-&gt;printp([$fh], $format, @params, %options);   # see printp()
  my $s = $sp-&gt;sprinti($format, %data|\%data);      # see sprinti()
  my $s = $sp-&gt;sprintp($format, @params, %options); # see sprintp()
</pre>
<p>» Example</p>

<pre>  use String::Print 'oo';    # do not import the functions
  my $sp = String::Print-&gt;new(
    modifiers   =&gt; [ EUR   =&gt; sub {sprintf &quot;%5.2f e&quot;, $_[0]} ],
    serializers =&gt; [ UNDEF =&gt; sub {'-'} ],
    defaults    =&gt; [ DT    =&gt; { standard =&gt; 'ISO' } ],
  );
  $sp-&gt;printi(&quot;price: {p EUR}&quot;, p =&gt; 3.1415); # price: ␣␣3.14 e
  $sp-&gt;printi(&quot;count: {c}&quot;, c =&gt; undef);      # count: -
  my $s = $sp-&gt;sprinti(&quot;price: {p EUR}&quot;, p =&gt; 7); # output in $s
</pre> <h2>FUNCTIONS</h2>
<p>The functional interface creates a hidden &quot;String::Print&quot; object, which is reused in the whole active package. Seperate packages will use different hidden objects.</p>
<p>You may import any of these functions explicitly, or all together by not specifying the names.</p>
<p>» Example</p>

<pre>  use String::Print;           # all
  use String::Print 'sprinti'; # only sprinti
  use String::Print 'printi',   # only printi
    modifiers   =&gt; [ EUR   =&gt; sub {sprintf &quot;%5.2f e&quot;, $_[0]} ],
    serializers =&gt; [ UNDEF =&gt; sub {'-'} ],
    defaults    =&gt; [ DT =&gt; { standard =&gt; 'ISO' } ];
  printi &quot;price: {p EUR}&quot;, p =&gt; 3.1415; # price: ␣␣3.14 e
  printi &quot;count: {c}&quot;, c =&gt; undef;      # count: -
  my $s = sprinti &quot;price: {p EUR}&quot;, p =&gt; 7;  # output in $s
</pre>
<dl> 
<dt><b>printi</b>( [$fh], $format, %data|\%data )</dt> 
<dd>Calls <b>sprinti()</b> to fill the %data into $format, and then sends it to the $fh (by default the selected file handle)  <pre>  open my $fh, '&gt;:encoding(UTF-8)', $file;
  printi $fh, ...
  printi \*STDERR, ...
    </pre> </dd> 
<dt><b>printp</b>( [$fh], $format, @positionals, %options )</dt> 
<dd>Calls <b>sprintp()</b> to fill the @positionals in $format, and then sends it to the $fh (by default the selected file handle).</dd> 
<dt><b>sprinti</b>($format, %data|\%data|OBJECT, %options)</dt> 
<dd>The $format refers to some string, maybe the result of a translation. <p>The %data (which may be passed as LIST, HASH, or blessed HASH) contains a mixture of special and normal variables to be filled in. The names of the special variables (the %options) start with an underscore (&quot;_&quot;).</p>  <pre> -Option  --Default
  _append   undef
  _count    undef
  _join     ', '
  _prepend  undef
    </pre> </dd>
</dl> <dl> 
<dt>_append =&gt; STRING|OBJECT</dt> 
<dd>Text as STRING appended after $format, without interpolation.</dd> 
<dt>_count =&gt; INTEGER</dt> 
<dd>Result of the translation process: when Log::Report subroutine __xn is are used for count-sensitive translation. Those function may add more specials to the parameter list.</dd> 
<dt>_join =&gt; STRING</dt> 
<dd>Which STRING to use when an ARRAY is being filled-in as parameter.</dd> 
<dt>_prepend =&gt; STRING|OBJECT</dt> 
<dd>Text as STRING prepended before $format, without interpolation. This may also be an &quot;OBJECT&quot; which gets stringified, but variables not filled-in.</dd>
</dl> 
<dl> 
<dt><b>sprintp</b>($format, @positionals, %options)</dt> 
<dd>Where <b>sprinti()</b> uses named parameters --especially useful when the strings need translation-- this function stays close to the standard sprintf(). All features of POSIX formats are supported. This should say enough: you can use &quot;%3$0#5.*d&quot;, if you like. <p>It may be useful to know that the positional $format is rewritten and then fed into <b>sprinti()</b>. <b>Be careful</b> with the length of the @positionals: superfluous parameter %options are passed along to sprinti(), and should only contain &quot;specials&quot;: parameter names which start with '_'.</p> <p>» example: of the rewrite</p>  <pre>  # positional parameters
  my $x = sprintp &quot;dumpfiles: %s\n&quot;, \@dumpfiles, _join =&gt; ':';
  # is rewritten into, and then processed as
  my $x = sprinti &quot;dumpfiles: {_1}\n&quot;, _1 =&gt; \@dumpfiles, _join =&gt; ':';
    </pre> </dd>
</dl> <h2>DETAILS</h2>
<pre>  Your manual-page reader may not support the unicode used
  in some of the examples below.
</pre> <h3>Why use printi() to replace printf()?</h3>
<p>The printf() function is provided by Perl's CORE; you do not need to install any module to use it. Why would you use consider using this module?</p>
<dl> 
<dt>translating</dt> 
<dd>printf() uses positional parameters, where <b>printi()</b> uses names to refer to the values to be filled-in. Especially in a set-up with translations, where the format strings get extracted into PO-files, it is much clearer to use names. This is also a disadvantage of <b>printp()</b></dd> 
<dt>pluggable serializers</dt> 
<dd>printi() supports serialization for specific data-types: how to interpolate &quot;undef&quot;, HASHes, etc.</dd> 
<dt>pluggable modifiers</dt> 
<dd>Especially useful in context of translations, the FORMAT string may contain (language specific) helpers to insert the values correctly.</dd> 
<dt>correct use of utf8</dt> 
<dd>Sized string formatting in printf() is broken: it takes your string as bytes, not Perl strings (which may be utf8). In unicode, one &quot;character&quot; may use many bytes. Also, some characters are displayed double wide, for instance in Chinese. The <b>printi()</b> implementation will use Unicode::GCString for correct behavior.</dd> 
<dt>automatic output encoding (for HTML)</dt> 
<dd>You can globally declare that all produced strings must be encoded in a certain format, for instance that HTML entities should be encoded.</dd>
</dl> <h3>Four components</h3>
<p>To fill-in a FORMAT, four clearly separated components play a role:</p>
<dl> 
<dt>1. modifiers</dt> 
<dd>How to change the provided values, for instance to hide locale differences.</dd> 
<dt>2. serializer</dt> 
<dd>How to represent (the modified) the values correctly, for instance &quot;undef&quot; and ARRAYs.</dd> 
<dt>3. conversion</dt> 
<dd>The standard UNIX format rules, like %d. One conversion rule has been added 'S', which provides unicode correct behavior.</dd> 
<dt>4. encoding</dt> 
<dd>Prepare the output for a certain syntax, like HTML.</dd>
</dl>
<p>Simplified:</p>

<pre>  # sprinti() replaces &quot;{$key$modifiers$conversion}&quot; by
  $encode-&gt;($format-&gt;($serializer-&gt;($modifiers-&gt;($args{$key}))))
  # sprintp() replaces &quot;%pos{$modifiers}$conversion&quot; by
  $encode-&gt;($format-&gt;($serializer-&gt;($modifiers-&gt;($arg[$pos]))))
</pre>
<p>Example:</p>

<pre>  printi &quot;price: {price € %-10s}&quot;, price =&gt; $cost;
  printi &quot;price: {price € %-10s}&quot;, { price =&gt; $cost };
  printp &quot;price: %-10{€}s&quot;, $cost;
  $value      = $cost (in €)
  $modifier   = convert € to local currency £
  $serializer = show float as string
  $format     = column width %-10s
  $encode     = £ into &amp;pound;     # when encodingFor('HTML')
</pre> <h3>Interpolation: keys</h3>
<p>A key is a bareword (like a variable name) or a list of barewords separated by dots (no blanks!)</p>
<p><b>Please</b> use explanatory key names, to help the translation process once you need that (in the future).</p>
<p><i>Simple keys</i></p>
<p>A simple key directly refers to a named parameter of the function or method:</p>

<pre>  printi &quot;Username: {name}&quot;, name =&gt; 'John';
</pre>
<p>You may also pass them as HASH or CODE:</p>

<pre>  printi &quot;Username: {name}&quot;, { name =&gt; 'John' };
  printi &quot;Username: {name}&quot;, name =&gt; sub { 'John' };
  printi &quot;Username: {name}&quot;, { name =&gt; sub { 'John' } };
  printi &quot;Username: {name}&quot;, name =&gt; sub { sub {'John'} };
</pre>
<p>The smartness of pre-processing CODE is part of serialization.</p>
<p><i>Complex keys</i></p>
<p>[0.91] In the previous section, we kept our addressing it simple: let's change that now. Two alternatives for the same:</p>

<pre>  my $user = { name =&gt; 'John' };
  printi &quot;Username: {name}&quot;, name =&gt; $user-&gt;{name}; # simple key
  printi &quot;Username: {user.name}&quot;, user =&gt; $user;    # complex key
</pre>
<p>The way these complex keys work, is close to the flexibility of template toolkit: the only thing you cannot do, is passing parameters to called CODE.</p>
<p>You can pass a parameter name as HASH, which contains values. This may even be nested into multiple levels. You may also pass objects, class (package names), and code references.</p>
<p>In above case of &quot;user.name&quot;, when &quot;user&quot; is a HASH it will take the value which belongs to the key &quot;name&quot;. When &quot;user&quot; is a CODE, it will run code to get a value. When &quot;user&quot; is an object, the method &quot;name&quot; is called to get a value back. When &quot;user&quot; is a class name, the &quot;name&quot; refers to an instance method on that class.</p>
<p>More examples which do work:</p>

<pre>  # when name is a column in the database query result
  printi &quot;Username: {user.name}&quot;, user =&gt; $sth-&gt;fetchrow_hashref;
  # call a sub which does the database query, returning a HASH
  printi &quot;Username: {user.name}&quot;, user =&gt; sub { $db-&gt;getUser('John') };
  # using an instance method (object)
  { package User;
    sub new  { bless { myname =&gt; $_[1] }, $_[0] }
    sub name { $_[0]-&gt;{myname} }
  }
  my $user = User-&gt;new('John');
  printi &quot;Username: {user.name}&quot;, user =&gt; $user;
  # using a class method
  sub User::count   { 42 }
  printi &quot;Username: {user.count}&quot;, user =&gt; 'User';
  # nesting, mixing
  printi &quot;Complain to {product.factory.address}&quot;, product =&gt; $p;
  # mixed, here CODE, HASH, and Object
  printi &quot;Username: {document.author.name}&quot;, document =&gt; sub {
    return +{ author =&gt; User-&gt;new('John') }
  };
</pre>
<p>Limitation: you cannot pass arguments to CODE calls.</p> <h3>Interpolation: Serialization</h3>
<p>The 'interpolation' functions have named VARIABLES to be filled-in, but also additional OPTIONS. To distinguish between the OPTIONS and VARIABLES (both a list of key-value pairs), the keys of the OPTIONS start with an underscore &quot;_&quot;. As result of this, please avoid the use of keys which start with an underscore in variable names. On the other hand, you are allowed to interpolate OPTION values in your strings.</p>
<p>There is no way of checking beforehand whether you have provided all values to be interpolated in the translated string. When you refer to value which is missing, it will be interpreted as &quot;undef&quot;.</p>
<dl> 
<dt>strings</dt> 
<dd>Simple scalar values are interpolated &quot;as is&quot;</dd> 
<dt>CODE</dt> 
<dd>When a value is passed as CODE reference, that function will get called to return the value to be filled in. For interpolating, the following rules apply:</dd> 
<dt>SCALAR</dt> 
<dd>Takes the value where the scalar reference points to.</dd> 
<dt>ARRAY</dt> 
<dd>All members will be interpolated with &quot;,␣&quot; between the elements. Alternatively (maybe nicer), you can pass an interpolation parameter via the &quot;_join&quot; OPTION.  <pre>  printi &quot;matching files: {files}&quot;, files =&gt; \@files, _join =&gt; ', '
    </pre> </dd> 
<dt>HASH</dt> 
<dd>By default, HASHes are interpolated with sorted keys,  <pre>  $key =&gt; $value, $key2 =&gt; $value2, ...
    </pre> <p>There is no quoting on the keys or values (yet). Usually, this will produce an ugly result anyway.</p> </dd> 
<dt>Objects</dt> 
<dd>With the &quot;serialization&quot; parameter, you can overrule the interpolation of above defaults, but also add rules for your own objects. By default, objects get stringified.  <pre>  serialization =&gt; [ $myclass =&gt; \&amp;name_in_reverse ]
  sub name_in_reverse($$$)
  {   my ($formatter, $object, $args) = @_;
      # the $args are all parameters to be filled-in
      scalar reverse $object-&gt;name;
  }
    </pre> </dd>
</dl> <h3>Interpolation: Modifiers</h3>
<p>Modifiers are used to change the value to be inserted, before the characters get interpolated in the line. This is a powerful simplification. Some useful modifiers are already provided by default. They are also good examples how to write your own.</p>
<p>Let's discuss this with an example. In traditional (gnu) gettext, you would write:</p>

<pre>  printf(gettext(&quot;approx pi: %.6f\n&quot;), PI);
</pre>
<p>to get PI printed with six digits in the fragment. Locale::TextDomain has two ways to achieve that:</p>

<pre>  printf __&quot;approx pi: %.6f\n&quot;, PI;
  print __x&quot;approx pi: {approx}\n&quot;, approx =&gt; sprintf(&quot;%.6f&quot;, PI);
</pre>
<p>The first does not respect the wish to be able to reorder the arguments during translation (although there are ways to work around that) The second version is quite long. The string to be translated differs between the two examples.</p>
<p>With &quot;Log::Report&quot;, above syntaxes do work as well, but you can also do:</p>

<pre>  # with optional translations
  print __x&quot;approx pi: {pi%.6f}\n&quot;, pi =&gt; PI;
</pre>
<p>The base for &quot;__x()&quot; is the <b>printi()</b> provided by this module. Internally, it will call &quot;printi&quot; to fill-in parameters:</p>

<pre>  printi &quot;approx pi: {pi%.6f}\n&quot;, pi =&gt; PI;
</pre>
<p>Another example:</p>

<pre>  printi &quot;{perms} {links%2d} {user%-8s} {size%10d} {fn}\n&quot;,
     perms =&gt; '-rw-r--r--', links =&gt; 7, user =&gt; 'me',
     size =&gt; 12345, fn =&gt; $filename;
</pre>
<p>An additional advantage (when you use translation) is the fact that not all languages produce comparable length strings. Now, the translators can change the format, such that the layout of tables is optimal for their language.</p>
<p>Above example in <b>printp()</b> syntax, shorter but less maintainable:</p>

<pre>  printp &quot;%s %2d %-8s 10d %s\n&quot;,
     '-rw-r--r--', 7, 'me', 12345, $filename;
</pre>
<p><i>Modifier: POSIX format starts with '%'</i></p>
<p>As shown in the examples above, you can specify a format. This can, for instance, help you with rounding or columns:</p>

<pre>  printp &quot;π = {pi%.3f}&quot;, pi =&gt; 3.1415;
  printp &quot;weight is {kilogram%d}&quot;, kilogram =&gt; 127*OUNCE_PER_KILO;
  printp &quot;{filename%-20.20s}\n&quot;, filename =&gt; $fn;
</pre>
<p>POSIX modifier extension '%S'</p>
<p>The POSIX printf() does not handle unicode strings. Perl does understand that the 's' modifier may need to insert utf8 so does not count bytes but characters. <b>printi()</b> does not use characters but &quot;grapheme clusters&quot; via Unicode::GCString. Now, also composed characters do work correctly.</p>
<p>Additionally, you can use the <b>new 'S' conversion</b> to count in columns. In fixed-width fonts, graphemes can have width 0, 1 or 2. For instance, Chinese characters have width 2. When printing in fixed-width, this 'S' is probably the better choice over 's'. When the field does not specify its width, then there is no performance penalty for using 'S'.</p>

<pre>  # name right aligned, commas on same position, always
  printp &quot;name: {name%20S},\n&quot;, name =&gt; $some_chinese;
</pre>
<p>POSIX modifier extensions '%d'</p>
<p>The full pattern is pretty complex: &quot;%[+ -0]?[0-9]*[_,.]?d&quot;, POSIX format style with a few extra features. The middle (optional) digits tell the minimal size of the integer to be displayed. The optional character before it says: &quot;+&quot; will add a '+' sign when positive, 'blank' adds one blank before the digits when positive, a 0 pads left with zeros instead of blanks. Finally, a &quot;-&quot; means left-align padding blanks on the right.</p>
<p>[0.96] The last pattern is only useful when you print (big) decimals: add an underscore, comma, or dot on the thousands.</p>

<pre>  printi &quot;{count%_d}\n&quot;, count =&gt; 1e9;   # 1_000_000_000
  printi &quot;{count%,d}\n&quot;, count =&gt; 1e9;   # 1,000,000,000
  printi &quot;{count%.d}\n&quot;, count =&gt; 1e9;   # 1.000.000.000
  printi &quot;'{v%10.d}'&quot;,  v =&gt;  10000;   # '    10.000';
  printi &quot;'{v%10_d}'&quot;,  v =&gt; -10000;   # '   -10_000';
  printi &quot;'{v%-10.d}'&quot;, v =&gt;  10000;   # '10.000    ';
  printi &quot;'{v%-10.d}'&quot;, v =&gt; -10000;   # '-10.000   ';
  printi &quot;'{v%+10,d}'&quot;, v =&gt;  10000;   # '   +10,000';
  printi &quot;'{v% ,d}'&quot;,   v =&gt;  10000;   # ' 10,000';
  printi &quot;'{v% ,d}'&quot;,   v =&gt; -10000;   # '-10,000';
</pre>
<p>[1.00] You can set the default &quot;FORMAT&quot; separator:</p>

<pre>  use String::Print
      defaults =&gt; [ FORMAT =&gt; { thousands =&gt; ',' } ];
  # or
  my $sp = String::Print-&gt;new(
     defaults =&gt; { FORMAT =&gt; { thousands =&gt; ',' }},
  );
  # or
  $sp-&gt;setDefaults(FORMAT =&gt; { thousands =&gt; ',' });
</pre>
<p><i>Modifier: BYTES</i></p>
<p>[0.91] Too often, you have to translate a (file) size into humanly readible format. The &quot;BYTES&quot; modifier simplifies this a lot:</p>

<pre>  printp &quot;{size BYTES} {fn}\n&quot;, fn =&gt; $fn, size =&gt; -s $fn;
</pre>
<p>The output will always be 5 characters. Examples are &quot;999 B&quot;, &quot;1.2kB&quot;, and &quot; 27MB&quot;.</p>
<p><i>Modifier: HTML</i></p>
<p>[0.95] interpolate the parameter with HTML entity encoding.</p>
<p><i>Modifiers: YEAR, </i><b><i>DATE()</i></b><i>, TIME, and </i><b><i>DT()</i></b></p>
<p>[0.91] A set of modifiers help displaying dates and times. They are a little flexible in values they accept, but do not expect miracles: when it get harder, you will need to process it yourself.</p>
<p>The actual treatment of a time value depends on the value. Four different situations:</p>
<dl> 
<dt>1. numeric</dt> 
<dd>A pure numeric value is considered &quot;seconds since epoch&quot;, unless it is smaller than 21000000, in which case it is taken as date without separators.</dd> 
<dt>2. DateTime object</dt> 
<dd>[1.00] Use a DateTime object to provide the value. This way, the format does not need to know whether the date is specified as object or as string.  <pre>  my $now = DateTime-&gt;now;
  printi &quot;{t YEAR}&quot;, t =&gt; $now;  # works for DateTime, epoch and string
  printi &quot;{t.year YEAR}&quot;, t =&gt; $now;  # same effect, DateTime only
  printi &quot;{t.year}&quot;, t =&gt; $now;  # will also work, not as nice
    </pre> </dd> 
<dt>3. date format without time-zone</dt> 
<dd>The same formats are understood as in the next option, but without time-zone information. The date is processed as text as if in the local time zone, and the output in the local time-zone.</dd> 
<dt>4. date format with time-zone</dt> 
<dd>By far not all possible date formats are supported, just a few common versions, like  <pre>  2017-06-27 10:04:15 +02:00
  2017-06-27 17:34:28.571491+02  # psql timestamp with zone
  20170627100415+2
  2017-06-27T10:04:15Z           # iso 8601
  20170627                       # only for YEAR and DATE
  2017-6-1                       # only for YEAR and DATE
  12:34                          # only for TIME
    </pre> <p>The meaning of &quot;05-04-2017&quot; is ambiguous, so not supported. Milliseconds get ignored.</p> <p>When the provided value has a timezone indication, it will get converted into the local timezone of the observer.</p> </dd>
</dl>
<p>The output of &quot;YEAR&quot; is in format 'YYYY', where &quot;TIME&quot; produces 'HH:mm:ss'. &quot;DT&quot; and &quot;DATE&quot; are configurable.</p>
<p>The DT modifier can produce different formats:</p>

<pre>  DT(ASC)     : %a %b %e %T %Y       asctime output (not on Windows)
  DT(FT)      : %F %T                YYYY-MM-DD HH:MM:SS (default)
  DT(ISO)     : %FT%T%z              iso8601
  DT(RFC822)  : %a, %d %b %y %T %z   email old
  DT(RFC2822) : %a, %d %b %Y %T %z   email newer
  DT(RFC5322) : %a, %d %b %Y %T %z   email newest [0.96]
  DT(%F-%T)                          [1.02] any own format
</pre>
<p>You may suggest additional formats, or add your own modifier. For your own format: be warned that %F and %T are not supported on some Windows versions (but the difference is hidden by Perl &gt;5.38).</p>
<p>[1.02] Also, the DATE modifier can produce different formats:</p>

<pre>  DATE(-)     : %Y-%m-%d
  DATE(/)     : %Y/%m/%d
  DATE(%d-%m-%Y)         any own pattern
  DATE(%m-%d-%Y)         better not use this broken order
</pre>
<p>Other fields than %Y, %m, and %d are not supported. Other characters are left untouched.</p>
<p>The defaults are:</p>

<pre>  DATE =&gt; { format =&gt; '-' },
  DT   =&gt; { format =&gt; 'FT' },
</pre>
<p><i>Modifier: //word, //&quot;string&quot;, //'string'</i></p>
<p>[0.91] By default, an undefined value is shown as text '&quot;undef&quot;'. Empty strings are shown as nothing. This may not be nice. You may want to be more specific when a value is missing.</p>

<pre>  &quot;visitors: {count //0}&quot;
  &quot;published: {date DT//'not yet'}&quot;
  &quot;copyright: {year//2017 YEAR}
</pre>
<p>Modifiers will usually return &quot;undef&quot; when they are called with an undefined or empty value. By the right order of '//', you may product different kinds of output:</p>

<pre>  &quot;price: {price//5 EUR}&quot;
  &quot;price: {price EUR//unknown}&quot;
</pre>
<p><i>Modifier: '=' (show name)</i></p>
<p>[0.96] As (always trailing) modifier, this will show the interpolated name before the value. It might simplify debugging statements.</p>

<pre>  &quot;visitors: {count=}&quot;, count =&gt; 1;      # visitors: count=1
  &quot;v: {count %-8,d =}X&quot;, count =&gt; 10000; # v: count=10,000␣␣X
</pre>
<p><i>Modifier: EL or EL($width, [$replace])</i></p>
<p>[1.00] When the string is larger than $width columns, then chop it short and add a 'mid-line ellipsis' character: &quot; ⋯ &quot;. You may also pick another replacement string. The comma is optional</p>
<p>Attention: &quot;columns&quot; not &quot;characters&quot;: it is aware of wide fonts, like chinese characters (see %S above). The default ellipsis is also two columns wide.</p>

<pre>  &quot;Intro: {text EL(10)}&quot;;     # Intro: 12345678⋯ 
  &quot;Intro: {text EL(10,⋮)}&quot;;   # Intro: 123456789⋮ 
  &quot;Intro: {text EL(10⋮)}&quot;;    # Intro: 123456789⋮ 
  &quot;Intro: {text EL(10,XY)}&quot;;  # Intro: 12345678XY 
  &quot;Intro: {text EL(10XY)}&quot;;   # Intro: 12345678XY
</pre>
<p>The defaults for EL are '20' and '⋯' (mid-dots). You can changes these with <b>setDefaults()</b>:</p>

<pre>  $sp-&gt;setDefaults(EL =&gt; { width =&gt; 10, replace =&gt; '⋮' });
  $sp-&gt;printi(&quot;Intro: {text EL}&quot;); # Intro: 12345678⋯
</pre>
<p><i>Modifier: CHOP or CHOP($width, [$units])</i></p>
<p>[1.00] When the string is larger than $width columns (defaults to 20), then chop it short and add &quot;[+42]&quot;: the number of character chopped off. The $width is the size of the result string. The comma is optional.</p>

<pre>  &quot;Intro: {text CHOP(10)}&quot;;        # Intro: 12345[+42]
  &quot;Intro: {text CHOP(19 chars)}&quot;;  # Intro: 1234578[+33 chars]
  &quot;Intro: {text CHOP(19, chars)}&quot;; # Intro: 1234578[+33 chars]
</pre>
<p>The same effect can be reached by setting the defaults</p>

<pre>  $sp-&gt;setDefaults(CHOP =&gt; +{width =&gt; 19, units =&gt; ' chars'});
  $sp-&gt;printi(&quot;Intro: {text CHOP}&quot;, text =&gt; $t); # Intro: 1234578[+33 chars]
</pre>
<p>Other defaults are &quot;head&quot; (&quot;&lt;[&quot;&gt;) and &quot;tail&quot; (&quot;&lt;]&quot;&gt;).</p>

<pre>  $sp-&gt;setDefaults(CHOP =&gt; +{head =&gt; '«', tail =&gt; '»'});
  $sp-&gt;printi(&quot;Intro: {text CHOP}&quot;, text =&gt; $t); # Intro: 1234578«+12»
</pre>
<p><i>Modifier: UNKNOWN or UNKNOWN($width)</i></p>
<p>[1.01] When you need to interpolate a value which is unknown and potentially unsafe, then use this. For instance, you produce an internal error message to report that a method is used incorrectly:</p>

<pre>  sub openFolder
  {  my ($self, $folder) = @_;
     blessed $folder &amp;&amp; $folder-&gt;isa('Mail::Box')
        or printi &quot;ERROR: expected a Mail::Box, got a {t UNKNOWN}.&quot;,
              t =&gt; $folder;
  }
</pre>
<p>Now, this $folder parameter is clearly wrong. But what is it? Did we pass a wrong object type? Did we pass a string? An ARRAY maybe?</p>
<p>The &quot;UNKNOWN&quot; modifier distibuishes the following:</p>
<ul> <li>undefined values will be shown as the UNDEF serializer does;</li> <li>objects will be represented by their type;</li> <li>references will show the first part of their Data::Dumper dump; and</li> <li>the leading parts of strings will be shown between double quotes.</li>
</ul>
<p>Care is taken that weird characters are escaped. The shortening uses the &quot;trim&quot; setting: either 'EL' (default) or 'CHOP'.</p>
<p><i>Private modifiers</i></p>
<p>You may pass your own modifiers. A modifier consists of a selector and a CODE, which is called when the selector matches. The selector is either a string or a regular expression.</p>

<pre>  # in Object Oriented syntax:
  my $f = String::Print-&gt;new(
    modifiers =&gt; [ qr/[€₤]/ =&gt; \&amp;money ],
  );
  # in function syntax:
  use String::Print 'printi', 'sprinti',
    modifiers =&gt; [ qr/[€₤]/ =&gt; \&amp;money ];
  # the implementation:
  sub money$$$$)
  { my ($formatter, $modif, $value, $args) = @_;
      $modif eq '€' ? sprintf(&quot;%.2f EUR&quot;, $value+0.0001)
    : $modif eq '₤' ? sprintf(&quot;%.2f GBP&quot;, $value/1.16+0.0001)
    :                 'ERROR';
  }
</pre>
<p>Using <b>printp()</b> makes it a little shorter, but will become quite complex when there are more parameter in one string.</p>

<pre>  printi &quot;price: {p€}&quot;, p =&gt; $pi;   # price: 3.14 EUR
  printi &quot;price: {p₤}&quot;, p =&gt; $pi;   # price: 2.71 GBP
  printp &quot;price: %{€}s&quot;, $pi;       # price: 3.14 EUR
  printp &quot;price: %{₤}s&quot;, $pi;       # price: 2.71 GBP
</pre>
<p>This is very useful in the translation context, where the translator can specify abstract formatting rules. As example, see the (GNU) gettext files, in the translation table for Dutch into English. The translator tells us which currency to use in the display.</p>

<pre>  msgid  &quot;kostprijs: {p€}&quot;
  msgstr &quot;price: {p₤}&quot;
</pre>
<p>Another example. Now, we want to add timestamps. In this case, we decide for modifier names in &quot;\w&quot;, so we need a blank to separate the parameter from the modifer.</p>
<p><i>Stacking modifiers</i></p>
<p>You can add more than one modifier. The modifiers detect the extend of their own information (via a regular expression), and therefore the formatter understands where one ends and the next begins.</p>
<p>The modifiers are called in order:</p>

<pre>  printi &quot;price: {p€%9s}\n&quot;, p =&gt; $p; # price: ␣␣␣123.45
  printi &quot;!{t TIME%10s}!&quot;, t =&gt; $now; # !␣␣12:59:17!
  printp &quot;price: %9{€}s\n&quot;, $p;       # price: ␣␣␣123.45
  printp &quot;!%10{TIME}s!&quot;, $now;        # !␣␣12:59:17!
</pre> <h3>Output encoding</h3>
<p>[0.91] This module is also used by Log::Report::Template, which is used to insert (translated) strings with parameters into HTML templates. You can imagine that some of the parameter may need to be encoded to HTML in the template, and other not.</p>
<p><i>Example with Log::Report::Template</i></p>
<p>In pure Template Toolkit, you would write</p>

<pre>  # in your TT-template
  &lt;div&gt;Username: [% username | html %]&lt;/div&gt;
  # in your code
  username =&gt; $user-&gt;name,
</pre>
<p>With plain String::Print with output encoding enabled, you can do:</p>

<pre>  # in your TT-template
  &lt;div&gt;[% show_username %]&lt;/div&gt;
  # in your code with encodeFor('HTML')
  show_username =&gt; printi(&quot;Username: {user}&quot;, user =&gt; $user-&gt;name),
  # or
  show_username =&gt; printp(&quot;Username: %s&quot;, $user-&gt;name),
</pre>
<p>That does not look very efficient, however it changes for the good when this is combined with Log::Report::Lexicon (translations) You can either do:</p>

<pre>  # in your TT-template
  &lt;div&gt;[% show_username %]&lt;/div&gt;
  # in your code with encodeFor('HTML')
  show_username =&gt; __x(&quot;Username: {user}&quot;, user =&gt; $user-&gt;name),
</pre>
<p>Shorter:</p>

<pre>  # in your TT-template with encodeFor('HTML')
  &lt;div&gt;[% loc(&quot;Username: {user}&quot;, user =&gt; username) %]&lt;/div&gt;
  # in your code
  username =&gt; $user-&gt;name,
</pre>
<p>Even shorter:</p>

<pre>  # in your TT-template with encodeFor('HTML')
  &lt;div&gt;[% loc(&quot;Username: {user.name}&quot;, user =&gt; userobj) %]&lt;/div&gt;
  # in your code
  userobj =&gt; $user,
</pre>
<p>Shortest:</p>

<pre>  # in your TT-template with encodeFor('HTML')
  &lt;div&gt;[% loc(&quot;Username: {user.name}&quot;) %]&lt;/div&gt;
  # in your code
  user =&gt; $user,
</pre>
<p>Shorter that the original, and translations for free! More examples in Log::Report::Template.</p>
<p><i>Output encoding exclusion</i></p>
<p>In some cases, the data which is inserted is already encoded in the output syntax. For instance, you already have HTML to be included.</p>
<p>The default exclusion rule for HTML output is &quot;qr/html$/i&quot;, which means that all inserted named parameters, where the name ends on &quot;html&quot; will not get html-entity encoded.</p>
<p>This will work by default:</p>

<pre>  # with encodeFor('HTML')
  printp &quot;Me &amp; Co: {name}, {description_html}&quot;,
     name =&gt; 'RenE&lt;eacute&gt;', description_html =&gt; $descr;
</pre>
<p>This may result in:</p>

<pre>  Me E&lt;amp&gt;amp; Co: RenE&lt;amp&gt;eacute;, &lt;font color=&quot;red&quot;&gt;new member&lt;/font&gt;
</pre>
<p>Better not to have HTML in your program: leave it to the template. But in some cases, you have no choice.</p> <h3>String::Print compared to other modules on CPAN</h3>
<p>There are a quite a number of modules on CPAN which extend the functionality of printf(). To name a few: String::Format &lt;https://metacpan.org/dist/String-Format&gt;, String::Errf &lt;https://metacpan.org/dist/String-Errf&gt;, String::Formatter &lt;https://metacpan.org/dist/String-Formatter&gt;, Text::Sprintf::Named &lt;https://metacpan.org/dist/Text-Sprintf-Named&gt;, Acme::StringFormat &lt;https://metacpan.org/dist/Acme-StringFormat&gt;, Text::sprintf &lt;https://metacpan.org/dist/Text-sprintfn&gt;, Log::Sprintf &lt;https://metacpan.org/dist/Log-Sprintf&gt;, and String::Sprintf &lt;https://metacpan.org/dist/String-Sprintf&gt;. They are all slightly different.</p>
<p>When the &quot;String::Print&quot; module was created, none of the modules mentioned above handled unicode correctly. Global configuration of serializers and modifiers is also usually not possible, sometimes provided per explicit function call. Only &quot;String::Print&quot; cleanly separates the roles of serializers, modifiers, and conversions.</p>
<p>&quot;String::Print&quot; is nicely integrated with Log::Report.</p> <h2>SEE ALSO</h2>
<p>This module is part of String-Print version 1.02, built on December 09, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2016-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
