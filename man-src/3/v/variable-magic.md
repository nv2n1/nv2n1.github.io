---
title: "Variable::Magic(3)"
name: "variable-magic"
section: "3"
letter: "v"
url: "/docs/linux/man/3-variable-magic/"
description: "Variable::Magic – Associate user-defined magic to variables from Perl."
---

<p>Variable::Magic – Associate user-defined magic to variables from Perl.</p> <h2>VERSION</h2>
<p>Version 0.64</p> <h2>SYNOPSIS</h2>
<pre><code>    use Variable::Magic qw&lt;wizard cast VMG_OP_INFO_NAME&gt;;
    { # A variable tracer
     my $wiz = wizard(
      set  =&gt; sub { print "now set to ${$_[0]}!\n" },
      free =&gt; sub { print "destroyed!\n" },
     );
     my $a = 1;
     cast $a, $wiz;
     $a = 2;        # "now set to 2!"
    }               # "destroyed!"
    { # A hash with a default value
     my $wiz = wizard(
      data     =&gt; sub { $_[1] },
      fetch    =&gt; sub { $_[2] = $_[1] unless exists $_[0]-&gt;{$_[2]}; () },
      store    =&gt; sub { print "key $_[2] stored in $_[-1]\n" },
      copy_key =&gt; 1,
      op_info  =&gt; VMG_OP_INFO_NAME,
     );
     my %h = (_default =&gt; 0, apple =&gt; 2);
     cast %h, $wiz, '_default';
     print $h{banana}, "\n"; # "0" (there is no 'banana' key in %h)
     $h{pear} = 1;           # "key pear stored in helem"
    }</code></pre><h2>DESCRIPTION</h2>
<p>Magic is Perl's way of enhancing variables. This mechanism lets the user add extra data to any variable and hook syntactical operations (such as access, assignment or destruction) that can be applied to it. With this module, you can add your own magic to any variable without having to write a single line of XS.</p>
<p>You'll realize that these magic variables look a lot like tied variables. It is not surprising, as tied variables are implemented as a special kind of magic, just like any 'irregular' Perl variable : scalars like $!, $( or $^W, the %ENV and %SIG hashes, the @ISA array, vec() and substr() lvalues, threads::shared variables... They all share the same underlying C API, and this module gives you direct access to it.</p>
<p>Still, the magic made available by this module differs from tieing and overloading in several ways :</p>
<ul> <li>Magic is not copied on assignment. <p>You attach it to variables, not values (as for blessed references).</p> </li> <li>Magic does not replace the original semantics. <p>Magic callbacks usually get triggered before the original action takes place, and cannot prevent it from happening. This also makes catching individual events easier than with &quot;tie&quot;, where you have to provide fallbacks methods for all actions by usually inheriting from the correct &quot;Tie::Std*&quot; class and overriding individual methods in your own class.</p> </li> <li>Magic is multivalued. <p>You can safely apply different kinds of magics to the same variable, and each of them will be invoked successively.</p> </li> <li>Magic is type-agnostic. <p>The same magic can be applied on scalars, arrays, hashes, subs or globs. But the same hook (see below for a list) may trigger differently depending on the type of the variable.</p> </li> <li>Magic is invisible at Perl level. <p>Magical and non-magical variables cannot be distinguished with &quot;ref&quot;, &quot;tied&quot; or another trick.</p> </li> <li>Magic is notably faster. <p>Mainly because perl's way of handling magic is lighter by nature, and because there is no need for any method resolution. Also, since you don't have to reimplement all the variable semantics, you only pay for what you actually use.</p> </li>
</ul>
<p>The operations that can be overloaded are :</p>
<ul> <li><i>get</i> <p>This magic is invoked when the variable is evaluated. It is never called for arrays and hashes.</p> </li> <li><i>set</i> <p>This magic is called each time the value of the variable changes. It is called for array subscripts and slices, but never for hashes.</p> </li> <li><i>len</i> <p>This magic only applies to arrays (though it used to also apply to scalars), and is triggered when the 'size' or the 'length' of the variable has to be known by Perl. This is typically the magic involved when an array is evaluated in scalar context, but also on array assignment and loops (&quot;for&quot;, &quot;map&quot; or &quot;grep&quot;). The length is returned from the callback as an integer.</p> <p>Starting from perl 5.12, this magic is no longer called by the &quot;length&quot; keyword, and starting from perl 5.17.4 it is also no longer called for scalars in any situation, making this magic only meaningful on arrays. You can use the constants &quot;VMG_COMPAT_SCALAR_LENGTH_NOLEN&quot; and &quot;VMG_COMPAT_SCALAR_NOLEN&quot; to see if this magic is available for scalars or not.</p> </li> <li><i>clear</i> <p>This magic is invoked when the variable is reset, such as when an array is emptied. Please note that this is different from undefining the variable, even though the magic is called when the clearing is a result of the undefine (e.g. for an array, but actually a bug prevent it to work before perl 5.9.5 - see the history).</p> </li> <li><i>free</i> <p>This magic is called when a variable is destroyed as the result of going out of scope (but not when it is undefined). It behaves roughly like Perl object destructors (i.e. &quot;DESTROY&quot; methods), except that exceptions thrown from inside a <i>free</i> callback will always be propagated to the surrounding code.</p> </li> <li><i>copy</i> <p>When applied to tied arrays and hashes, this magic fires when you try to access or change their elements.</p> <p>Starting from perl 5.17.0, it can also be applied to closure prototypes, in which case the magic will be called when the prototype is cloned. The &quot;VMG_COMPAT_CODE_COPY_CLONE&quot; constant is true when your perl support this feature.</p> </li> <li><i>dup</i> <p>This magic is invoked when the variable is cloned across threads. It is currently not available.</p> </li> <li><i>local</i> <p>When this magic is set on a variable, all subsequent localizations of the variable will trigger the callback. It is available on your perl if and only if &quot;MGf_LOCAL&quot; is true.</p> </li>
</ul>
<p>The following actions only apply to hashes and are available if and only if &quot;VMG_UVAR&quot; is true. They are referred to as <i>uvar</i> magics.</p>
<ul> <li><i>fetch</i> <p>This magic is invoked each time an element is fetched from the hash.</p> </li> <li><i>store</i> <p>This one is called when an element is stored into the hash.</p> </li> <li><i>exists</i> <p>This magic fires when a key is tested for existence in the hash.</p> </li> <li><i>delete</i> <p>This magic is triggered when a key is deleted in the hash, regardless of whether the key actually exists in it.</p> </li>
</ul>
<p>You can refer to the tests to have more insight of where the different magics are invoked.</p> <h2>FUNCTIONS</h2> <h3>&quot;wizard&quot;</h3>
<pre>    wizard(
     data     =&gt; sub { ... },
     get      =&gt; sub { my ($ref, $data [, $op]) = @_; ... },
     set      =&gt; sub { my ($ref, $data [, $op]) = @_; ... },
     len      =&gt; sub {
      my ($ref, $data, $len [, $op]) = @_; ... ; return $newlen
     },
     clear    =&gt; sub { my ($ref, $data [, $op]) = @_; ... },
     free     =&gt; sub { my ($ref, $data [, $op]) = @_, ... },
     copy     =&gt; sub { my ($ref, $data, $key, $elt [, $op]) = @_; ... },
     local    =&gt; sub { my ($ref, $data [, $op]) = @_; ... },
     fetch    =&gt; sub { my ($ref, $data, $key [, $op]) = @_; ... },
     store    =&gt; sub { my ($ref, $data, $key [, $op]) = @_; ... },
     exists   =&gt; sub { my ($ref, $data, $key [, $op]) = @_; ... },
     delete   =&gt; sub { my ($ref, $data, $key [, $op]) = @_; ... },
     copy_key =&gt; $bool,
     op_info  =&gt; [ 0 | VMG_OP_INFO_NAME | VMG_OP_INFO_OBJECT ],
    )
</pre>
<p>This function creates a 'wizard', an opaque object that holds the magic information. It takes a list of keys / values as argument, whose keys can be :</p>
<ul> <li>&quot;data&quot; <p>A code (or string) reference to a private data constructor. It is called in scalar context each time the magic is cast onto a variable, with $_[0] being a reference to this variable and @_[1 .. @_-1] being all extra arguments that were passed to &quot;cast&quot;. The scalar returned from this call is then attached to the variable and can be retrieved later with &quot;getdata&quot;.</p> </li> <li>&quot;get&quot;, &quot;set&quot;, &quot;len&quot;, &quot;clear&quot;, &quot;free&quot;, &quot;copy&quot;, &quot;local&quot;, &quot;fetch&quot;, &quot;store&quot;, &quot;exists&quot; and &quot;delete&quot; <p>Code (or string) references to the respective magic callbacks. You don't have to specify all of them : the magic corresponding to undefined entries will simply not be hooked.</p> <p>When those callbacks are executed, $_[0] is a reference to the magic variable and $_[1] is the associated private data (or &quot;undef&quot; when no private data constructor is supplied with the wizard). Other arguments depend on which kind of magic is involved :</p> </li>
</ul> <ul> <li><i>len</i> <p>$_[2] contains the natural, non-magical length of the variable (which can only be a scalar or an array as <i>len</i> magic is only relevant for these types). The callback is expected to return the new scalar or array length to use, or &quot;undef&quot; to default to the normal length.</p> </li> <li><i>copy</i> <p>When the variable for which the magic is invoked is an array or an hash, $_[2] is a either an alias or a copy of the current key, and $_[3] is an alias to the current element (i.e. the value). Since $_[2] might be a copy, it is useless to try to change it or cast magic on it.</p> <p>Starting from perl 5.17.0, this magic can also be called for code references. In this case, $_[2] is always &quot;undef&quot; and $_[3] is a reference to the cloned anonymous subroutine.</p> </li> <li><i>fetch</i>, <i>store</i>, <i>exists</i> and <i>delete</i> <p>$_[2] is an alias to the current key. Note that $_[2] may rightfully be readonly if the key comes from a bareword, and as such it is unsafe to assign to it. You can ask for a copy instead by passing &quot;copy_key =&gt; 1&quot; to &quot;wizard&quot; which, at the price of a small performance hit, allows you to safely assign to $_[2] in order to e.g. redirect the action to another key.</p> </li>
</ul> <p>Finally, if &quot;op_info =&gt; $num&quot; is also passed to &quot;wizard&quot;, then one extra element is appended to @_. Its nature depends on the value of $num :</p>
<ul> <li>&quot;VMG_OP_INFO_NAME&quot; <p>$_[-1] is the current op name.</p> </li> <li>&quot;VMG_OP_INFO_OBJECT&quot; <p>$_[-1] is the &quot;B::OP&quot; object for the current op.</p> </li>
</ul> <p>Both result in a small performance hit, but just getting the name is lighter than getting the op object.</p>
<p>These callbacks are always executed in scalar context. The returned value is coerced into a signed integer, which is then passed straight to the perl magic API. However, note that perl currently only cares about the return value of the <i>len</i> magic callback and ignores all the others. Starting with Variable::Magic 0.58, a reference returned from a non-<i>len</i> magic callback will not be destroyed immediately but will be allowed to survive until the end of the statement that triggered the magic. This lets you use this return value as a token for triggering a destructor after the original magic action takes place. You can see an example of this technique in the cookbook.</p> <p>Each callback can be specified as :</p>
<ul> <li>a code reference, which will be called as a subroutine.</li> <li>a string reference, where the string denotes which subroutine is to be called when magic is triggered. If the subroutine name is not fully qualified, then the current package at the time the magic is invoked will be used instead.</li> <li>a reference to &quot;undef&quot;, in which case a no-op magic callback is installed instead of the default one. This may especially be helpful for <i>local</i> magic, where an empty callback prevents magic from being copied during localization.</li>
</ul>
<p>Note that <i>free</i> magic is never called during global destruction, as there is no way to ensure that the wizard object and the callback were not destroyed before the variable.</p>
<p>Here is a simple usage example :</p>

<pre>    # A simple scalar tracer
    my $wiz = wizard(
     get  =&gt; sub { print STDERR &quot;got ${$_[0]}\n&quot; },
     set  =&gt; sub { print STDERR &quot;set to ${$_[0]}\n&quot; },
     free =&gt; sub { print STDERR &quot;${$_[0]} was deleted\n&quot; },
    );
</pre> <h3>&quot;cast&quot;</h3>
<pre>    cast [$@%&amp;*]var, $wiz, @args
</pre>
<p>This function associates $wiz magic to the supplied variable, without overwriting any other kind of magic. It returns true on success or when $wiz magic is already attached, and croaks on error. When $wiz provides a data constructor, it is called just before magic is cast onto the variable, and it receives a reference to the target variable in $_[0] and the content of @args in @_[1 .. @args]. Otherwise, @args is ignored.</p>

<pre>    # Casts $wiz onto $x, passing (\$x, '1') to the data constructor.
    my $x;
    cast $x, $wiz, 1;
</pre>
<p>The &quot;var&quot; argument can be an array or hash value. Magic for these scalars behaves like for any other, except that it is dispelled when the entry is deleted from the container. For example, if you want to call &quot;POSIX::tzset&quot; each time the 'TZ' environment variable is changed in %ENV, you can use :</p>

<pre>    use POSIX;
    cast $ENV{TZ}, wizard set =&gt; sub { POSIX::tzset(); () };
</pre>
<p>If you want to handle the possible deletion of the 'TZ' entry, you must also specify <i>store</i> magic.</p> <h3>&quot;getdata&quot;</h3>
<pre>    getdata [$@%&amp;*]var, $wiz
</pre>
<p>This accessor fetches the private data associated with the magic $wiz in the variable. It croaks when $wiz does not represent a valid magic object, and returns an empty list if no such magic is attached to the variable or when the wizard has no data constructor.</p>

<pre>    # Get the data attached to $wiz in $x, or undef if $wiz
    # did not attach any.
    my $data = getdata $x, $wiz;
</pre> <h3>&quot;dispell&quot;</h3>
<pre>    dispell [$@%&amp;*]variable, $wiz
</pre>
<p>The exact opposite of &quot;cast&quot; : it dissociates $wiz magic from the variable. This function returns true on success, 0 when no magic represented by $wiz could be found in the variable, and croaks if the supplied wizard is invalid.</p>

<pre>    # Dispell now.
    die 'no such magic in $x' unless dispell $x, $wiz;
</pre> <h2>CONSTANTS</h2> <h3>&quot;MGf_COPY&quot;</h3>
<p>Evaluates to true if and only if the <i>copy</i> magic is available. This is the case for perl 5.7.3 and greater, which is ensured by the requirements of this module.</p> <h3>&quot;MGf_DUP&quot;</h3>
<p>Evaluates to true if and only if the <i>dup</i> magic is available. This is the case for perl 5.7.3 and greater, which is ensured by the requirements of this module.</p> <h3>&quot;MGf_LOCAL&quot;</h3>
<p>Evaluates to true if and only if the <i>local</i> magic is available. This is the case for perl 5.9.3 and greater.</p> <h3>&quot;VMG_UVAR&quot;</h3>
<p>When this constant is true, you can use the <i>fetch</i>, <i>store</i>, <i>exists</i> and <i>delete</i> magics on hashes. Initial &quot;VMG_UVAR&quot; capability was introduced in perl 5.9.5, with a fully functional implementation shipped with perl 5.10.0.</p> <h3>&quot;VMG_COMPAT_SCALAR_LENGTH_NOLEN&quot;</h3>
<p>True for perls that don't call <i>len</i> magic when taking the &quot;length&quot; of a magical scalar.</p> <h3>&quot;VMG_COMPAT_SCALAR_NOLEN&quot;</h3>
<p>True for perls that don't call <i>len</i> magic on scalars. Implies &quot;VMG_COMPAT_SCALAR_LENGTH_NOLEN&quot;.</p> <h3>&quot;VMG_COMPAT_ARRAY_PUSH_NOLEN&quot;</h3>
<p>True for perls that don't call <i>len</i> magic when you push an element in a magical array. Starting from perl 5.11.0, this only refers to pushes in non-void context and hence is false.</p> <h3>&quot;VMG_COMPAT_ARRAY_PUSH_NOLEN_VOID&quot;</h3>
<p>True for perls that don't call <i>len</i> magic when you push in void context an element in a magical array.</p> <h3>&quot;VMG_COMPAT_ARRAY_UNSHIFT_NOLEN_VOID&quot;</h3>
<p>True for perls that don't call <i>len</i> magic when you unshift in void context an element in a magical array.</p> <h3>&quot;VMG_COMPAT_ARRAY_UNDEF_CLEAR&quot;</h3>
<p>True for perls that call <i>clear</i> magic when undefining magical arrays.</p> <h3>&quot;VMG_COMPAT_HASH_DELETE_NOUVAR_VOID&quot;</h3>
<p>True for perls that don't call <i>delete</i> magic when you delete an element from a hash in void context.</p> <h3>&quot;VMG_COMPAT_CODE_COPY_CLONE&quot;</h3>
<p>True for perls that call <i>copy</i> magic when a magical closure prototype is cloned.</p> <h3>&quot;VMG_COMPAT_GLOB_GET&quot;</h3>
<p>True for perls that call <i>get</i> magic for operations on globs.</p> <h3>&quot;VMG_PERL_PATCHLEVEL&quot;</h3>
<p>The perl patchlevel this module was built with, or 0 for non-debugging perls.</p> <h3>&quot;VMG_THREADSAFE&quot;</h3>
<p>True if and only if this module could have been built with thread-safety features enabled.</p> <h3>&quot;VMG_FORKSAFE&quot;</h3>
<p>True if and only if this module could have been built with fork-safety features enabled. This is always true except on Windows where it is false for perl 5.10.0 and below.</p> <h3>&quot;VMG_OP_INFO_NAME&quot;</h3>
<p>Value to pass with &quot;op_info&quot; to get the current op name in the magic callbacks.</p> <h3>&quot;VMG_OP_INFO_OBJECT&quot;</h3>
<p>Value to pass with &quot;op_info&quot; to get a &quot;B::OP&quot; object representing the current op in the magic callbacks.</p> <h2>COOKBOOK</h2> <h3>Associate an object to any perl variable</h3>
<p>This technique can be useful for passing user data through limited APIs. It is similar to using inside-out objects, but without the drawback of having to implement a complex destructor.</p>

<pre>    {
     package Magical::UserData;
     use Variable::Magic qw&lt;wizard cast getdata&gt;;
     my $wiz = wizard data =&gt; sub { \$_[1] };
     sub ud (\[$@%*&amp;]) : lvalue {
      my ($var) = @_;
      my $data = &amp;getdata($var, $wiz);
      unless (defined $data) {
       $data = \(my $slot);
       &amp;cast($var, $wiz, $slot)
                 or die &quot;Couldn't cast UserData magic onto the variable&quot;;
      }
      $$data;
     }
    }
    {
     BEGIN { *ud = \&amp;Magical::UserData::ud }
     my $cb;
     $cb = sub { print 'Hello, ', ud(&amp;$cb), &quot;!\n&quot; };
     ud(&amp;$cb) = 'world';
     $cb-&gt;(); # Hello, world!
    }
</pre> <h3>Recursively cast magic on datastructures</h3>
<p>&quot;cast&quot; can be called from any magical callback, and in particular from &quot;data&quot;. This allows you to recursively cast magic on datastructures :</p>

<pre>    my $wiz;
    $wiz = wizard data =&gt; sub {
     my ($var, $depth) = @_;
     $depth ||= 0;
     my $r = ref $var;
     if ($r eq 'ARRAY') {
      &amp;cast((ref() ? $_ : \$_), $wiz, $depth + 1) for @$var;
     } elsif ($r eq 'HASH') {
      &amp;cast((ref() ? $_ : \$_), $wiz, $depth + 1) for values %$var;
     }
     return $depth;
    },
    free =&gt; sub {
     my ($var, $depth) = @_;
     my $r = ref $var;
     print &quot;free $r at depth $depth\n&quot;;
     ();
    };
    {
     my %h = (
      a =&gt; [ 1, 2 ],
      b =&gt; { c =&gt; 3 }
     );
     cast %h, $wiz;
    }
</pre>
<p>When %h goes out of scope, this prints something among the lines of :</p>

<pre>    free HASH at depth 0
    free HASH at depth 1
    free SCALAR at depth 2
    free ARRAY at depth 1
    free SCALAR at depth 3
    free SCALAR at depth 3
</pre>
<p>Of course, this example does nothing with the values that are added after the &quot;cast&quot;.</p> <h3>Delayed magic actions</h3>
<p>Starting with Variable::Magic 0.58, the return value of the magic callbacks can be used to delay the action until after the original action takes place :</p>

<pre>    my $delayed;
    my $delayed_aux = wizard(
     data =&gt; sub { $_[1] },
     free =&gt; sub {
      my ($target) = $_[1];
      my $target_data = &amp;getdata($target, $delayed);
      local $target_data-&gt;{guard} = 1;
      if (ref $target eq 'SCALAR') {
       my $orig = $$target;
       $$target = $target_data-&gt;{mangler}-&gt;($orig);
      }
      return;
     },
    );
    $delayed = wizard(
     data =&gt; sub {
      return +{ guard =&gt; 0, mangler =&gt; $_[1] };
     },
     set  =&gt; sub {
      return if $_[1]-&gt;{guard};
      my $token;
      cast $token, $delayed_aux, $_[0];
      return \$token;
     },
    );
    my $x = 1;
    cast $x, $delayed =&gt; sub { $_[0] * 2 };
    $x = 2;
    # $x is now 4
    # But note that the delayed action only takes place at the end of the
    # current statement :
    my @y = ($x = 5, $x);
    # $x is now 10, but @y is (5, 5)
</pre> <h2>PERL MAGIC HISTORY</h2>
<p>The places where magic is invoked have changed a bit through perl history. Here is a little list of the most recent ones.</p>
<ul> <li><b>5.6.x</b> <p><i>p14416</i> : <i>copy</i> and <i>dup</i> magic.</p> </li> <li><b>5.8.9</b> <p><i>p28160</i> : Integration of <i>p25854</i> (see below).</p> <p><i>p32542</i> : Integration of <i>p31473</i> (see below).</p> </li> <li><b>5.9.3</b> <p><i>p25854</i> : <i>len</i> magic is no longer called when pushing an element into a magic array.</p> <p><i>p26569</i> : <i>local</i> magic.</p> </li> <li><b>5.9.5</b> <p><i>p31064</i> : Meaningful <i>uvar</i> magic.</p> <p><i>p31473</i> : <i>clear</i> magic was not invoked when undefining an array. The bug is fixed as of this version.</p> </li> <li><b>5.10.0</b> <p>Since &quot;PERL_MAGIC_uvar&quot; is uppercased, hv_magic_check() triggers <i>copy</i> magic on hash stores for (non-tied) hashes that also have <i>uvar</i> magic.</p> </li> <li><b>5.11.x</b> <p><i>p32969</i> : <i>len</i> magic is no longer invoked when calling &quot;length&quot; with a magical scalar.</p> <p><i>p34908</i> : <i>len</i> magic is no longer called when pushing / unshifting an element into a magical array in void context. The &quot;push&quot; part was already covered by <i>p25854</i>.</p> <p><i>g9cdcb38b</i> : <i>len</i> magic is called again when pushing into a magical array in non-void context.</p> </li>
</ul> <h2>EXPORT</h2>
<p>The functions &quot;wizard&quot;, &quot;cast&quot;, &quot;getdata&quot; and &quot;dispell&quot; are only exported on request. All of them are exported by the tags ':funcs' and ':all'.</p>
<p>All the constants are also only exported on request, either individually or by the tags ':consts' and ':all'.</p> <h2>CAVEATS</h2>
<p>In order to hook hash operations with magic, you need at least perl 5.10.0 (see &quot;VMG_UVAR&quot;).</p>
<p>If you want to store a magic object in the private data slot, you will not be able to recover the magic with &quot;getdata&quot;, since magic is not copied by assignment. You can work around this gotcha by storing a reference to the magic object instead.</p>
<p>If you define a wizard with <i>free</i> magic and cast it on itself, it results in a memory cycle, so this destructor will not be called when the wizard is freed.</p> <h2>DEPENDENCIES</h2>
<p>perl 5.8.</p>
<p>A C compiler. This module may happen to build with a C++ compiler as well, but don't rely on it, as no guarantee is made in this regard.</p>
<p>Carp (core since perl 5), XSLoader (since 5.6.0).</p> <h2>SEE ALSO</h2>
<p>perlguts and perlapi for internal information about magic.</p>
<p>perltie and overload for other ways of enhancing objects.</p> <h2>AUTHOR</h2>
<p>Vincent Pit &quot;&lt;vpit at cpan.org&gt;&quot;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-variable-magic at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Variable-Magic&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Variable::Magic
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007,2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,2022,2024 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
