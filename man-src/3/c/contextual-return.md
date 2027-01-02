---
title: "Contextual::Return(3)"
name: "contextual-return"
section: "3"
letter: "c"
url: "/docs/linux/man/3-contextual-return/"
description: "Contextual::Return – Create context-sensitive return values"
---

<p>Contextual::Return – Create context-sensitive return values</p> <h2>VERSION</h2>
<p>This document describes Contextual::Return version 0.004014</p> <h2>SYNOPSIS</h2>
<pre><code>    use Contextual::Return;
    use Carp;
    sub foo {
        return
            SCALAR { 'thirty-twelve' }
            LIST   { 1,2,3 }
            BOOL { 1 }
            NUM  { 7*6 }
            STR  { 'forty-two' }
            HASHREF  { {name =&gt; 'foo', value =&gt; 99} }
            ARRAYREF { [3,2,1] }
            GLOBREF  { \*STDOUT }
            CODEREF  { croak "Don't use this result as code!"; }
        ;
    }
    # and later...
    if (my $foo = foo()) {
        for my $count (1..$foo) {
            print "$count: $foo is:\n"
                . "  array: @{$foo}\n"
                . "  hash:  $foo-&gt;{name} =&gt; $foo-&gt;{value}\n"
                ;
        }
        print {$foo} $foo-&gt;();
    }</code></pre><h2>DESCRIPTION</h2>
<p>Usually, when you need to create a subroutine that returns different values in different contexts (list, scalar, or void), you write something like:</p>

<pre>    sub get_server_status {
        my ($server_ID) = @_;
        # Acquire server data somehow...
        my %server_data = _ascertain_server_status($server_ID);
        # Return different components of that data,
        # depending on call context...
        if (wantarray()) {
            return @server_data{ qw(name uptime load users) };
        }
        if (defined wantarray()) {
            return $server_data{load};
        }
        if (!defined wantarray()) {
            carp 'Useless use of get_server_status() in void context';
            return;
        }
        else {
            croak q{Bad context! No biscuit!};
        }
    }
</pre>
<p>That works okay, but the code could certainly be more readable. In its simplest usage, this module makes that code more readable by providing three subroutines--&quot;LIST()&quot;, &quot;SCALAR()&quot;, &quot;VOID()&quot;--that are true only when the current subroutine is called in the corresponding context:</p>

<pre>    use Contextual::Return;
    sub get_server_status {
        my ($server_ID) = @_;
        # Acquire server data somehow...
        my %server_data = _ascertain_server_status($server_ID);
        # Return different components of that data
        # depending on call context...
        if (LIST)   { return @server_data{ qw(name uptime load users) } }
        if (SCALAR) { return $server_data{load}                         }
        if (VOID)   { print &quot;$server_data{load}\n&quot;                      }
        else        { croak q{Bad context! No biscuit!}                 }
    }
</pre> <h3>Contextual returns</h3>
<p>Those three subroutines can also be used in another way: as labels on a series of <i>contextual return blocks</i> (collectively known as a <i>contextual</i> <i>return sequence</i>). When a context sequence is returned, it automatically selects the appropriate contextual return block for the calling context. So the previous example could be written even more cleanly as:</p>

<pre>    use Contextual::Return;
    sub get_server_status {
        my ($server_ID) = @_;
        # Acquire server data somehow...
        my %server_data = _ascertain_server_status($server_ID);
        # Return different components of that data
        # depending on call context...
        return (
            LIST    { return @server_data{ qw(name uptime load users) } }
            SCALAR  { return $server_data{load}                         }
            VOID    { print &quot;$server_data{load}\n&quot;                      }
            DEFAULT { croak q{Bad context! No biscuit!}                 }
        );
    }
</pre>
<p>The context sequence automatically selects the appropriate block for each call context.</p> <h3>Lazy contextual return values</h3>
<p>&quot;LIST&quot; and &quot;VOID&quot; blocks are always executed during the &quot;return&quot; statement. However, scalar return blocks (&quot;SCALAR&quot;, &quot;STR&quot;, &quot;NUM&quot;, &quot;BOOL&quot;, etc.) blocks are not. Instead, returning any of scalar block types causes the subroutine to return an object that lazily evaluates that block only when the return value is used.</p>
<p>This means that returning a &quot;SCALAR&quot; block is a convenient way to implement a subroutine with a lazy return value. For example:</p>

<pre>    sub digest {
        return SCALAR {
            my ($text) = @_;
            md5($text);
        }
    }
    my $digest = digest($text);
    print $digest;   # md5() called only when $digest used as string
</pre>
<p>To better document this usage, the &quot;SCALAR&quot; block has a synonym: &quot;LAZY&quot;.</p>

<pre>    sub digest {
        return LAZY {
            my ($text) = @_;
            md5($text);
        }
    }
</pre> <h3>Active contextual return values</h3>
<p>Once a return value has been lazily evaluated in a given context, the resulting value is cached, and thereafter reused in that same context.</p>
<p>However, you can specify that, rather than being cached, the value should be re-evaluated <i>every</i> time the value is used:</p>

<pre>     sub make_counter {
        my $counter = 0;
        return ACTIVE
            SCALAR   { ++$counter }
            ARRAYREF { [1..$counter] }
    }
    my $idx = make_counter();
    print &quot;$idx\n&quot;;      # 1
    print &quot;$idx\n&quot;;      # 2
    print &quot;[@$idx]\n&quot;;   # [1 2]
    print &quot;$idx\n&quot;;      # 3
    print &quot;[@$idx]\n&quot;;   # [1 2 3]
</pre> <h3>Semi-lazy contextual return values</h3>
<p>Sometimes, single or repeated lazy evaluation of a scalar return value in different contexts isn't what you really want. Sometimes what you really want is for the return value to be lazily evaluated once only (the first time it's used in any context), and then for that first value to be reused whenever the return value is subsequently reevaluated in any other context.</p>
<p>To get that behaviour, you can use the &quot;FIXED&quot; modifier, which causes the return value to morph itself into the actual value the first time it is used. For example:</p>

<pre>    sub lazy {
        return
            SCALAR { 42 }
            ARRAYREF { [ 1, 2, 3 ] }
        ;
    }
    my $lazy = lazy();
    print $lazy + 1;            # 43
    print &quot;@{$lazy}&quot;;           # 1 2 3
    sub semilazy {
        return FIXED
            SCALAR { 42 }
            ARRAYREF { [ 1, 2, 3 ] }
        ;
    }
    my $semi = semilazy();
    print $semi + 1;            # 43
    print &quot;@{$semi}&quot;;           # die q{Can't use string (&quot;42&quot;) as an ARRAY ref}
</pre> <h3>Finer distinctions of scalar context</h3>
<p>Because the scalar values returned from a context sequence are lazily evaluated, it becomes possible to be more specific about <i>what kind</i> of scalar value should be returned: a boolean, a number, or a string. To support those distinctions, Contextual::Return provides four extra context blocks: &quot;NUM&quot;, &quot;STR&quot;, &quot;BOOL&quot;, and &quot;PUREBOOL&quot;:</p>

<pre>    sub get_server_status {
        my ($server_ID) = @_;
        # Acquire server data somehow...
        my %server_data = _ascertain_server_status($server_ID);
        # Return different components of that data
        # depending on call context...
        return (
               LIST { @server_data{ qw(name uptime load users) }          }
           PUREBOOL { $_ = $server_data{uptime}; $server_data{uptime} &gt; 0 }
               BOOL { $server_data{uptime} &gt; 0                            }
               NUM  { $server_data{load}                                  }
               STR  { &quot;$server_data{name}: $server_data{uptime}&quot;          }
               VOID { print &quot;$server_data{load}\n&quot;                        }
            DEFAULT { croak q{Bad context! No biscuit!}                   }
        );
    }
</pre>
<p>With these in place, the object returned from a scalar-context call to &quot;get_server_status()&quot; now behaves differently, depending on how it's used. For example:</p>

<pre>    if ( my $status = get_server_status() ) {  # BOOL: True if uptime &gt; 0
        $load_distribution[$status]++;         # INT:  Evaluates to load value
        print &quot;$status\n&quot;;                     # STR:  Prints &quot;name: uptime&quot;
    }
    if (get_server_status()) {                 # PUREBOOL: also sets $_;
        print;                                 # ...which is then used here
    }
</pre>
<p><i>Boolean vs Pure Boolean contexts</i></p>
<p>There is a special subset of boolean contexts where the return value is being used and immediately thrown away. For example, in the loop:</p>

<pre>    while (get_data()) {
        ...
    }
</pre>
<p>the value returned by &quot;get_data()&quot; is tested for truth and then discarded. This is known as &quot;pure boolean context&quot;. In contrast, in the loop:</p>

<pre>    while (my $data = get_data()) {
        ...
    }
</pre>
<p>the value returned by &quot;get_data()&quot; is first assigned to $data, then tested for truth. Because of the assignment, the return value is <i>not</i> discarded after the boolean test. This is ordinary &quot;boolean context&quot;.</p>
<p>In Perl, pure boolean context is often associated with a special side-effect, that does not occur in regular boolean contexts. For example:</p>

<pre>    while (&lt;&gt;) {...}         # $_ set as side-effect of pure boolean context
    while ($v = &lt;&gt;) {...}    # $_ NOT set in ordinary boolean context
</pre>
<p>Contextual::Return supports this with a special subcase of &quot;BOOL&quot; named &lt;PUREBOOL&gt;. In pure boolean contexts, Contextual::Return will call a &quot;PUREBOOL&quot; handler if one has been defined, or fall back to a &quot;BOOL&quot; or &quot;SCALAR&quot; handler if no &quot;PUREBOOL&quot; handler exists. In ordinary boolean contexts only the &quot;BOOL&quot; or &quot;SCALAR&quot; handlers are tried, even if a &quot;PUREBOOL&quot; handler is also defined.</p>
<p>Typically &quot;PUREBOOL&quot; handlers are set up to have some side-effect (most commonly: setting $_ or &lt;$@&gt;), like so:</p>

<pre>    sub get_data {
        my ($succeeded, @data) = _go_and_get_data();
        return
            PUREBOOL { $_ = $data[0]; $succeeded; }
                BOOL {                $succeeded; }
              SCALAR {                $data[0];   }
                LIST {                @data;      }
    }
</pre>
<p>However, there is no requirement that they have side-effects. For example, they can also be used to implement &quot;look-but-don't-retrieve-yet&quot; checking:</p>

<pre>    sub get_data {
        my $data;
        return
            PUREBOOL {        _check_for_but_dont_get_data();   }
                BOOL { defined( $data ||= _go_and_get_data() ); }
                 REF {          $data ||= _go_and_get_data();   }
    }
</pre> <h3>Self-reference within handlers</h3>
<p>Any handler can refer to the contextual return object it is part of, by calling the &quot;RETOBJ()&quot; function. This is particularly useful for &quot;PUREBOOL&quot; and &quot;LIST&quot; handlers. For example:</p>

<pre>    return
        PUREBOOL { $_ = RETOBJ; next handler; }
            BOOL { !$failed;                  }
         DEFAULT { $data;                     };
</pre> <h3>Referential contexts</h3>
<p>The other major kind of scalar return value is a reference. Contextual::Return provides contextual return blocks that allow you to specify what to (lazily) return when the return value of a subroutine is used as a reference to a scalar (&quot;SCALARREF {...}&quot;), to an array (&quot;ARRAYREF {...}&quot;), to a hash (&quot;HASHREF {...}&quot;), to a subroutine (&quot;CODEREF {...}&quot;), or to a typeglob (&quot;GLOBREF {...}&quot;).</p>
<p>For example, the server status subroutine shown earlier could be extended to allow it to return a hash reference, thereby supporting &quot;named return values&quot;:</p>

<pre>    sub get_server_status {
        my ($server_ID) = @_;
        # Acquire server data somehow...
        my %server_data = _ascertain_server_status($server_ID);
        # Return different components of that data
        # depending on call context...
        return (
               LIST { @server_data{ qw(name uptime load users) }  }
               BOOL { $server_data{uptime} &gt; 0                    }
                NUM { $server_data{load}                          }
                STR { &quot;$server_data{name}: $server_data{uptime}&quot;  }
               VOID { print &quot;$server_data{load}\n&quot;                }
            HASHREF { return \%server_data                        }
            DEFAULT { croak q{Bad context! No biscuit!}           }
        );
    }
    # and later...
    my $users = get_server_status-&gt;{users};
    # or, lazily...
    my $server = get_server_status();
    print &quot;$server-&gt;{name} load = $server-&gt;{load}\n&quot;;
</pre> <h3>Interpolative referential contexts</h3>
<p>The &quot;SCALARREF {...}&quot; and &quot;ARRAYREF {...}&quot; context blocks are especially useful when you need to interpolate a subroutine into strings. For example, if you have a subroutine like:</p>

<pre>    sub get_todo_tasks {
        return (
            SCALAR { scalar @todo_list }      # How many?
            LIST   { @todo_list        }      # What are they?
        );
    }
    # and later...
    print &quot;There are &quot;, scalar(get_todo_tasks()), &quot; tasks:\n&quot;,
            get_todo_tasks();
</pre>
<p>then you could make it much easier to interpolate calls to that subroutine by adding:</p>

<pre>    sub get_todo_tasks {
        return (
            SCALAR { scalar @todo_list }      # How many?
            LIST   { @todo_list        }      # What are they?
            SCALARREF { \scalar @todo_list }  # Ref to how many
            ARRAYREF  { \@todo_list        }  # Ref to them
        );
    }
    # and then...
    print &quot;There are ${get_todo_tasks()} tasks:\n@{get_todo_tasks()}&quot;;
</pre>
<p>In fact, this behaviour is so useful that it's the default. If you don't provide an explicit &quot;SCALARREF {...}&quot; block, Contextual::Return automatically provides an implicit one that simply returns a reference to whatever would have been returned in scalar context. Likewise, if no &quot;ARRAYREF {...}&quot; block is specified, the module supplies one that returns the list-context return value wrapped up in an array reference.</p>
<p>So you could just write:</p>

<pre>    sub get_todo_tasks {
        return (
            SCALAR { scalar @todo_list }      # How many?
            LIST   { @todo_list        }      # What are they?
        );
    }
    # and still do this...
    print &quot;There are ${get_todo_tasks()} tasks:\n@{get_todo_tasks()}&quot;;
</pre> <h3>Fallback contexts</h3>
<p>As the previous sections imply, the &quot;BOOL {...}&quot;, &quot;NUM {...}&quot;, &quot;STR {...}&quot;, and various &quot;*REF {...}&quot; blocks, are special cases of the general &quot;SCALAR {...}&quot; context block. If a subroutine is called in one of these specialized contexts but does not use the corresponding context block, then the more general &quot;SCALAR {...}&quot; block is used instead (if it has been specified).</p>
<p>So, for example:</p>

<pre>    sub read_value_from {
        my ($fh) = @_;
        my $value = &lt;$fh&gt;;
        chomp $value;
        return (
            BOOL   { defined $value }
            SCALAR { $value         }
        );
    }
</pre>
<p>ensures that the &quot;read_value_from()&quot; subroutine returns true in boolean contexts if the read was successful. But, because no specific &quot;NUM {...}&quot; or &quot;STR {...}&quot; return behaviours were specified, the subroutine falls back on using its generic &quot;SCALAR {...}&quot; block in all other scalar contexts.</p>
<p>Another way to think about this behaviour is that the various kinds of scalar context blocks form a hierarchy:</p>

<pre>    SCALAR
         ^
         |
         |--&lt; BOOL
         |
         |--&lt; NUM
         |
         `--&lt; STR
</pre>
<p>Contextual::Return uses this hierarchical relationship to choose the most specific context block available to handle any particular return context, working its way up the tree from the specific type it needs, to the more general type, if that's all that is available.</p>
<p>There are two slight complications to this picture. The first is that Perl treats strings and numbers as interconvertable so the diagram (and the Contextual::Return module) also has to allow these interconversions as a fallback strategy:</p>

<pre>    SCALAR
         ^
         |
         |--&lt; BOOL
         |
         |--&lt; NUM
         |    : ^
         |    v :
         `--&lt; STR
</pre>
<p>The dotted lines are meant to indicate that this intraconversion is secondary to the main hierarchical fallback. That is, in a numeric context, a &quot;STR {...}&quot; block will only be used if there is no &quot;NUM {...}&quot; block <i>and</i> no &quot;SCALAR {...}&quot; block. In other words, the generic context type is always used in preference to string&lt;-&gt;number conversion.</p>
<p>The second slight complication is that the above diagram only shows a small part of the complete hierarchy of contexts supported by Contextual::Return. The full fallback hierarchy (including dotted interconversions) is:</p>

<pre>      DEFAULT
         ^
         |
         |--&lt; VOID
         |
         `--&lt; NONVOID
                 ^
                 |
                 |--&lt; VALUE &lt;...............
                 |      ^                   :
                 |      |                   :
                 |      |--&lt; SCALAR &lt;.......:...
                 |      |           ^           :
                 |      |           |           :
                 |      |           |--&lt; BOOL   :
                 |      |           |     ^     :
                 |      |           |     |     :
                 |      |           |  PUREBOOL :
                 |      |           |           :
                 |      |           |--&lt; NUM &lt;..:.
                 |      |           |    : ^      :
                 |      |           |    v :      :
                 |      |           `--&lt; STR &lt;....:..
                 |      |                           :
                 |      |                          ::
                 |      `--&lt; LIST ................: :
                 |            : ^                   :
                 |            : :                   :
                 `--- REF     : :                   :
                       ^      : :                   :
                       |      v :                   :
                       |--&lt; ARRAYREF                :
                       |                            :
                       |--&lt; SCALARREF .............:
                       |
                       |--&lt; HASHREF
                       |
                       |--&lt; CODEREF
                       |
                       |--&lt; GLOBREF
                       |
                       `--&lt; OBJREF &lt;....... METHOD
                               ^
                               :........... BLESSED
</pre>
<p>As before, each dashed arrow represents a fallback relationship. That is, if the required context specifier isn't available, the arrows are followed until a more generic one is found. The dotted arrows again represent the interconversion of return values, which is attempted only after the normal hierarchical fallback fails.</p>
<p>For example, if a subroutine is called in a context that expects a scalar reference, but no &quot;SCALARREF {...}&quot; block is provided, then Contextual::Return tries the following blocks in order:</p>

<pre>        REF {...}
    NONVOID {...}
    DEFAULT {...}
        STR {...} (automatically taking a reference to the result)
        NUM {...} (automatically taking a reference to the result)
     SCALAR {...} (automatically taking a reference to the result)
      VALUE {...} (automatically taking a reference to the result)
</pre>
<p>Likewise, in a list context, if there is no &quot;LIST {...}&quot; context block, the module tries:</p>

<pre>       VALUE {...}
     NONVOID {...}
     DEFAULT {...}
    ARRAYREF {...} (automatically dereferencing the result)
         STR {...} (treating it as a list of one element)
         NUM {...} (treating it as a list of one element)
      SCALAR {...} (treating it as a list of one element)
</pre>
<p>The more generic context blocks are especially useful for intercepting unexpected and undesirable call contexts. For example, to turn <i>off</i> the automatic scalar-ref and array-ref interpolative behaviour described in &quot;Interpolative referential contexts&quot;, you could intercept <i>all</i> referential contexts using a generic &quot;REF {...}&quot; context block:</p>

<pre>    sub get_todo_tasks {
        return (
            SCALAR { scalar @todo_list }      # How many?
            LIST   { @todo_list        }      # What are they?
            REF { croak q{get_todo_task() can't be used as a reference} }
        );
    }
    print 'There are ', get_todo_tasks(), '...';    # Still okay
    print &quot;There are ${get_todo_tasks()}...&quot;;       # Throws an exception
</pre> <h3>Treating return values as objects</h3>
<p>Normally, when a return value is treated as an object (i.e. has a method called on it), Contextual::Return invokes any &quot;OBJREF&quot; handler that was specified in the contextual return list, and delegates the method call to the object returned by that handler.</p>
<p>However, you can also be more specific, by specifying a &quot;METHOD&quot; context handler in the contextual return list. The block of this handler is expected to return one or more method-name/method-handler pairs, like so:</p>

<pre>    return
        METHOD {
            get_count =&gt; sub { my $n = shift; $data[$n]{count} },
            get_items =&gt; sub { my $n = shift; $data[$n]{items} },
            clear     =&gt; sub { @data = (); },
            reset     =&gt; sub { @data = (); },
        }
</pre>
<p>Then, whenever one of the specified methods is called on the return value, the corresponding subroutine will be called to implement it.</p>
<p>The method handlers must always be subroutine references, but the method-name specifiers may be strings (as in the previous example) or they may be specified generically, as either regexes or array references. Generic method names are used to call the same handler for two or more distinct method names. For example, the previous example could be simplified to:</p>

<pre>    return
        METHOD {
            qr/get_(\w+)/     =&gt; sub { my $n = shift; $data[$n]{$1} },
            ['clear','reset'] =&gt; sub { @data = (); },
        }
</pre>
<p>A method name specified by regex will invoke the corresponding handler for any method call request that the regex matches. A method name specified by array ref will invoke the corresponding handler if the method requested matches any of the elements of the array (which may themselves be strings or regexes).</p>
<p>When the method handler is invoked, the name of the method requested is passed to the handler in $_, and the method's argument list is passed (as usual) via @_.</p>
<p>Note that any methods not explicitly handled by the &quot;METHOD&quot; handlers will still be delegated to the object returned by the &quot;OBJREF&quot; handler (if it is also specified).</p> <h3>Not treating return values as objects</h3>
<p>The use of &quot;OBJREF&quot; and &quot;METHOD&quot; are slightly complicated by the fact that contextual return values are themselves objects.</p>
<p>For example, prior to version 0.4.4 of the module, if you passed a contextual return value to &quot;Scalar::Util::blessed()&quot;, it always returned a true value (namely, the string: 'Contextual::Return::Value'), even if the return value had not specified handlers for &quot;OBJREF&quot; or &quot;METHOD&quot;.</p>
<p>In other words, the <i>implementation</i> of contextual return values (as objects) was getting in the way of the <i>use</i> of contextual return values (as non-objects).</p>
<p>So the module now also provides a &quot;BLESSED&quot; handler, which allows you to explicitly control how contextual return values interact with &quot;Scalar::Util::blessed()&quot;.</p>
<p>If $crv is a contextual return value, by default &quot;Scalar::Util::blessed($crv)&quot; will now only return true if that return value has a &quot;OBJREF&quot;, &quot;LAZY&quot;, &quot;REF&quot;, &quot;SCALAR&quot;, &quot;VALUE&quot;, &quot;NONVOID&quot;, or &quot;DEFAULT&quot; handler that in turn returns a blessed object.</p>
<p>However if $crv also provides a &quot;BLESSED&quot; handler, &quot;blessed()&quot; will return whatever that handler returns.</p>
<p>This means:</p>

<pre>    sub simulate_non_object {
        return BOOL { 1 }
                NUM { 42 }
    }
    sub simulate_real_object {
        return OBJREF { bless {}, 'My::Class' }
                 BOOL { 1 }
                  NUM { 42 }
    }
    sub simulate_faked_object {
        return BLESSED { 'Foo' }
                  BOOL { 1 }
                   NUM { 42 }
    }
    sub simulate_previous_behaviour {
        return BLESSED { 'Contextual::Return::Value' }
                  BOOL { 1 }
                   NUM { 42 }
    }
    say blessed( simulate_non_object()         );   # undef
    say blessed( simulate_real_object()        );   # My::Class
    say blessed( simulate_faked_object()       );   # Foo
    say blessed( simulate_previous_behaviour() );   # Contextual::Return::Value
</pre>
<p>Typically, you either want no &quot;BLESSED&quot; handler (in which case contextual return values pretend not to be blessed objects), or you want &quot;BLESSED { 'Contextual::Return::Value' }&quot; for backwards compatibility with pre-v0.4.7 behaviour.</p>
<p><i>Preventing fallbacks</i></p>
<p>Sometimes fallbacks can be too helpful. Or sometimes you want to impose strict type checking on a return value.</p>
<p>Contextual::Returns allows that via the &quot;STRICT&quot; specifier. If you include &quot;STRICT&quot; anywhere in your return statement, the module disables all fallbacks and will therefore through an exception if the return value is used in any way not explicitly specified in the contextual return sequence.</p>
<p>For example, to create a subroutine that returns only a string:</p>

<pre>    sub get_name {
        return STRICT STR { 'Bruce' }
    }
</pre>
<p>If the return value of the subroutine is used in any other way than as a string, an exception will be thrown.</p>
<p>You can still specify handlers for more than a single kind of context when using &quot;STRICT&quot;:</p>

<pre>    sub get_name {
        return STRICT
            STR  { 'Bruce' }
            BOOL { 0 }
    }
</pre>
<p>...but these will still be the only contexts in which the return value can be used:</p>

<pre>    my $n = get_name() ? 1 : 2;  # Okay because BOOL handler specified
    my $n = 'Dr' . get_name();   # Okay because STR handler specified
    my $n = 1 + get_name();      # Exception thrown because no NUM handler
</pre>
<p>In other words, &quot;STRICT&quot; allows you to impose strict type checking on your contextual return value.</p> <h3>Deferring handlers</h3>
<p>Because the various handlers form a hierarchy, it's possible to implement more specific handlers by falling back on (&quot;deferring to&quot;) more general ones. For example, a &quot;PUREBOOL&quot; handler is almost always identical in its basic behaviour to the corresponding &quot;BOOL&quot; handler, except that it adds some side-effect. For example:</p>

<pre>    return
        PUREBOOL { $_ = $return_val; defined $return_val &amp;&amp; $return_val &gt; 0 }
            BOOL {                   defined $return_val &amp;&amp; $return_val &gt; 0 }
          SCALAR {                   $return_val;                           }
</pre>
<p>So Contextual::Return allows you to have a handler perform some action and then defer to a more general handler to supply the actual return value. To fall back to a more general case in this way, you simply write:</p>

<pre>    next handler;
</pre>
<p>at the end of the handler in question, after which Contextual::Return will find the next-most-specific handler and execute it as well. So the previous example, could be re-written:</p>

<pre>    return
        PUREBOOL { $_ = $return_val; next handler;        }
            BOOL { defined $return_val &amp;&amp; $return_val &gt; 0 }
          SCALAR { $return_val;                           }
</pre>
<p>Note that <i>any</i> specific handler can defer to a more general one in this same way. For example, you could provide consistent and maintainable type-checking for a subroutine that returns references by providing &quot;ARRAYREF&quot;, &quot;HASHREF&quot;, and &quot;SCALARREF&quot; handlers that all defer to a generic &quot;REF&quot; handler, like so:</p>

<pre>    my $retval = _get_ref();
    return
       SCALARREF { croak 'Type mismatch' if ref($retval) ne 'SCALAR';
                   next handler;
                 }
        ARRAYREF { croak 'Type mismatch' if ref($retval) ne 'ARRAY';
                   next handler;
                 }
         HASHREF { croak 'Type mismatch' if ref($retval) ne 'HASH';
                   next handler;
                 }
             REF { $retval }
</pre>
<p>If, at a later time, the process of returning a reference became more complex, only the &quot;REF&quot; handler would have to be updated.</p> <h3>Nested handlers</h3>
<p>Another way of factoring out return behaviour is to nest more specific handlers inside more general ones. For instance, in the final example given in &quot;Boolean vs Pure Boolean contexts&quot;:</p>

<pre>    sub get_data {
        my $data;
        return
            PUREBOOL {        _check_for_but_dont_get_data();   }
                BOOL { defined( $data ||= _go_and_get_data() ); }
                 REF {          $data ||= _go_and_get_data();   }
    }
</pre>
<p>you could factor out the repeated calls to &quot;_go_and_get_data()&quot; like so:</p>

<pre>    sub get_data {
        return
            PUREBOOL { _check_for_but_dont_get_data(); }
             DEFAULT {
                my $data = _go_and_get_data();
                BOOL { defined $data; }
                 REF {         $data; }
             }
    }
</pre>
<p>Here, the &quot;DEFAULT&quot; handler deals with every return context except pure boolean. Within that &quot;DEFAULT&quot; handler, the data is first retrieved, and then two &quot;sub-handlers&quot; deal with the ordinary boolean and referential contexts.</p>
<p>Typically nested handlers are used in precisely this way: to optimize for inexpensive special cases (such as pure boolean or integer or void return contexts) and only do extra work for those other cases that require it.</p> <h3>Failure contexts</h3>
<p>Two of the most common ways to specify that a subroutine has failed are to return a false value, or to throw an exception. The Contextual::Return module provides a mechanism that allows the subroutine writer to support <i>both</i> of these mechanisms at the same time, by using the &quot;FAIL&quot; specifier.</p>
<p>A return statement of the form:</p>

<pre>    return FAIL;
</pre>
<p>causes the surrounding subroutine to return &quot;undef&quot; (i.e. false) in boolean contexts, and to throw an exception in any other context. For example:</p>

<pre>    use Contextual::Return;
    sub get_next_val {
        my $next_val = &lt;&gt;;
        return FAIL if !defined $next_val;
        chomp $next_val;
        return $next_val;
    }
</pre>
<p>If the &quot;return FAIL&quot; statement is executed, it will either return false in a boolean context:</p>

<pre>    if (my $val = get_next_val()) {      # returns undef if no next val
        print &quot;[$val]\n&quot;;
    }
</pre>
<p>or else throw an exception if the return value is used in any other context:</p>

<pre>    print get_next_val();       # throws exception if no next val
    my $next_val = get_next_val();
    print &quot;[$next_val]\n&quot;;      # throws exception if no next val
</pre>
<p>The exception that is thrown is of the form:</p>

<pre>    Call to main::get_next_val() failed at demo.pl line 42
</pre>
<p>but you can change that message by providing a block to the &quot;FAIL&quot;, like so:</p>

<pre>    return FAIL { &quot;No more data&quot; } if !defined $next_val;
</pre>
<p>in which case, the final value of the block becomes the exception message:</p>

<pre>    No more data at demo.pl line 42
</pre>
<p>A failure value can be interrogated for its error message, by calling its &quot;error()&quot; method, like so:</p>

<pre>    my $val = get_next_val();
    if ($val) {
        print &quot;[$val]\n&quot;;
    }
    else {
        print $val-&gt;error, &quot;\n&quot;;
    }
</pre> <h3>Configurable failure contexts</h3>
<p>The default &quot;FAIL&quot; behaviour--false in boolean context, fatal in all others--works well in most situations, but violates the Platinum Rule (&quot;Do unto others as <i>they</i> would have done unto them&quot;).</p>
<p>So it may be user-friendlier if the user of a module is allowed decide how the module's subroutines should behave on failure. For example, one user might prefer that failing subs always return undef; another might prefer that they always throw an exception; a third might prefer that they always log the problem and return a special Failure object; whilst a fourth user might want to get back 0 in scalar contexts, an empty list in list contexts, and an exception everywhere else.</p>
<p>You could create a module that allows the user to specify all these alternatives, like so:</p>

<pre>    package MyModule;
    use Contextual::Return;
    use Log::StdLog;
    sub import {
        my ($package, @args) = @_;
        Contextual::Return::FAIL_WITH {
            ':false' =&gt; sub { return undef },
            ':fatal' =&gt; sub { croak @_       },
            ':filed' =&gt; sub {
                            print STDLOG 'Sub ', (caller 1)[3], ' failed';
                            return Failure-&gt;new();
                        },
            ':fussy' =&gt; sub {
                            SCALAR  { undef      }
                            LIST    { ()         }
                            DEFAULT { croak @_ }
                        },
        }, @args;
    }
</pre>
<p>This configures Contextual::Return so that, instead of the usual false-or-fatal semantics, every &quot;return FAIL&quot; within MyModule's namespace is implemented by one of the four subroutines specified in the hash that was passed to &quot;FAIL_WITH&quot;.</p>
<p>Which of those four subs implements the &quot;FAIL&quot; is determined by the arguments passed after the hash (i.e. by the contents of @args). &quot;FAIL_WITH&quot; walks through that list of arguments and compares them against the keys of the hash. If a key matches an argument, the corresponding value is used as the implementation of &quot;FAIL&quot;. Note that, if subsequent arguments also match a key, their subroutine overrides the previously installed implementation, so only the final override has any effect. Contextual::Return generates warnings when multiple overrides are specified.</p>
<p>All of which mean that, if a user loaded the MyModule module like this:</p>

<pre>    use MyModule qw( :fatal other args here );
</pre>
<p>then every &quot;FAIL&quot; within MyModule would be reconfigured to throw an exception in all circumstances, since the presence of the ':fatal' in the argument list will cause &quot;FAIL_WITH&quot; to select the hash entry whose key is ':fatal'.</p>
<p>On the other hand, if they loaded the module:</p>

<pre>    use MyModule qw( :fussy other args here );
</pre>
<p>then each &quot;FAIL&quot; within MyModule would return undef or empty list or throw an exception, depending on context, since that's what the subroutine whose key is ':fussy' does.</p>
<p>Many people prefer module interfaces with a &quot;<i>flag</i> =&gt; <i>value</i>&quot; format, and &quot;FAIL_WITH&quot; supports this too. For example, if you wanted your module to take a &quot;-fail&quot; flag, whose associated value could be any of &quot;undefined&quot;, &quot;exception&quot;, &quot;logged&quot;, or &quot;context&quot;, then you could implement that simply by specifying the flag as the first argument (i.e. <i>before</i> the hash) like so:</p>

<pre>    sub import {
        my $package = shift;
        Contextual::Return::FAIL_WITH -fail =&gt; {
            'undefined' =&gt; sub { return undef },
            'exception' =&gt; sub { croak @_ },
            'logged'    =&gt; sub {
                            print STDLOG 'Sub ', (caller 1)[3], ' failed';
                            return Failure-&gt;new();
                        },
            'context' =&gt; sub {
                            SCALAR  { undef      }
                            LIST    { ()         }
                            DEFAULT { croak @_ }
                        },
        }, @_;
</pre>
<p>and then load the module:</p>

<pre>    use MyModule qw( other args here ), -fail=&gt;'undefined';
</pre>
<p>or:</p>

<pre>    use MyModule qw( other args here ), -fail=&gt;'exception';
</pre>
<p>In this case, &quot;FAIL_WITH&quot; scans the argument list for a pair of values: its flag string, followed by some other selector value. Then it looks up the selector value in the hash, and installs the corresponding subroutine as its local &quot;FAIL&quot; handler.</p>
<p>If this &quot;flagged&quot; interface is used, the user of the module can also specify their own handler directly, by passing a subroutine reference as the selector value instead of a string:</p>

<pre>    use MyModule qw( other args here ), -fail=&gt;sub{ die 'horribly'};
</pre>
<p>If this last example were used, any call to &quot;FAIL&quot; within MyModule would invoke the specified anonymous subroutine (and hence throw a 'horribly' exception).</p>
<p>Note that, any overriding of a &quot;FAIL&quot; handler is specific to the namespace and file from which the subroutine that calls &quot;FAIL_WITH&quot; is itself called. Since &quot;FAIL_WITH&quot; is designed to be called from within a module's &quot;import()&quot; subroutine, that generally means that the &quot;FAIL&quot;s within a given module X are only overridden for the current namespace within the particular file from module X is loaded. This means that two separate pieces of code (in separate files or separate namespaces) can each independently override a module's &quot;FAIL&quot; behaviour, without interfering with each other.</p> <h3>Lvalue contexts</h3>
<p>Recent versions of Perl offer (limited) support for lvalue subroutines: subroutines that return a modifiable variable, rather than a simple constant value.</p>
<p>Contextual::Return can make it easier to create such subroutines, within the limitations imposed by Perl itself. The limitations that Perl places on lvalue subs are:</p>
<dl> 
<dt>1.</dt> 
<dd>The subroutine must be declared with an &quot;:lvalue&quot; attribute:  <pre>    sub foo :lvalue {...}
    </pre> </dd> 
<dt>2.</dt> 
<dd>The subroutine must not return via an explicit &quot;return&quot;. Instead, the last statement must evaluate to a variable, or must be a call to another lvalue subroutine call.  <pre>    my ($foo, $baz);
    sub foo :lvalue {
        $foo;               # last statement evals to a var
    }
    sub bar :lvalue {
        foo();              # last statement is lvalue sub call
    }
    sub baz :lvalue {
        my ($arg) = @_;
        $arg &gt; 0            # last statement evals...
            ? $baz          # ...to a var
            : bar();        # ...or to an lvalue sub call
    }
    </pre> </dd>
</dl>
<p>Thereafter, any call to the lvalue subroutine produces a result that can be assigned to:</p>

<pre>    baz(0) = 42;            # same as: $baz = 42
    baz(1) = 84;            # same as:                  bar() = 84
                            #  which is the same as:    foo() = 84
                            #   which is the same as:   $foo  = 84
</pre>
<p>Ultimately, every lvalue subroutine must return a scalar variable, which is then used as the lvalue of the assignment (or whatever other lvalue operation is applied to the subroutine call). Unfortunately, because the subroutine has to return this variable <i>before</i> the assignment can take place, there is no way that a normal lvalue subroutine can get access to the value that will eventually be assigned to its return value.</p>
<p>This is occasionally annoying, so the Contextual::Return module offers a solution: in addition to all the context blocks described above, it provides three special contextual return blocks specifically for use in lvalue subroutines: &quot;LVALUE&quot;, &quot;RVALUE&quot;, and &quot;NVALUE&quot;.</p>
<p>Using these blocks you can specify what happens when an lvalue subroutine is used in lvalue and non-lvalue (rvalue) context. For example:</p>

<pre>    my $verbosity_level = 1;
    # Verbosity values must be between 0 and 5...
    sub verbosity :lvalue {
        LVALUE { $verbosity_level = max(0, min($_, 5)) }
        RVALUE { $verbosity_level                      }
    }
</pre>
<p>The &quot;LVALUE&quot; block is executed whenever &quot;verbosity&quot; is called as an lvalue:</p>

<pre>    verbosity() = 7;
</pre>
<p>The block has access to the value being assigned, which is passed to it as $_. So, in the above example, the assigned value of 7 would be aliased to $_ within the &quot;LVALUE&quot; block, would be reduced to 5 by the &quot;min-of-max&quot; expression, and then assigned to $verbosity_level.</p>
<p>(If you need to access the caller's $_, it's also still available: as $CALLER::_.)</p>
<p>When the subroutine isn't used as an lvalue:</p>

<pre>    print verbosity();
</pre>
<p>the &quot;RVALUE&quot; block is executed instead and its final value returned. Within an &quot;RVALUE&quot; block you can use any of the other features of Contextual::Return. For example:</p>

<pre>    sub verbosity :lvalue {
        LVALUE { $verbosity_level = int max(0, min($_, 5)) }
        RVALUE {
            NUM  { $verbosity_level               }
            STR  { $description[$verbosity_level] }
            BOOL { $verbosity_level &gt; 2           }
        }
    }
</pre>
<p>but the context sequence must be nested inside an &quot;RVALUE&quot; block.</p>
<p>You can also specify what an lvalue subroutine should do when it is used neither as an lvalue nor as an rvalue (i.e. in void context), by using an &quot;NVALUE&quot; block:</p>

<pre>    sub verbosity :lvalue {
        my ($level) = @_;
        NVALUE { $verbosity_level = int max(0, min($level, 5)) }
        LVALUE { $verbosity_level = int max(0, min($_,     5)) }
        RVALUE {
            NUM  { $verbosity_level               }
            STR  { $description[$verbosity_level] }
            BOOL { $verbosity_level &gt; 2           }
        }
    }
</pre>
<p>In this example, a call to &quot;verbosity()&quot; in void context sets the verbosity level to whatever argument is passed to the subroutine:</p>

<pre>    verbosity(1);
</pre>
<p>Note that you <i>cannot</i> get the same effect by nesting a &quot;VOID&quot; block within an &quot;RVALUE&quot; block:</p>

<pre>        LVALUE { $verbosity_level = int max(0, min($_, 5)) }
        RVALUE {
            NUM  { $verbosity_level               }
            STR  { $description[$verbosity_level] }
            BOOL { $verbosity_level &gt; 2           }
            VOID { $verbosity_level = $level      }  # Wrong!
        }
</pre>
<p>That's because, in a void context the return value is never evaluated, so it is never treated as an rvalue, which means the &quot;RVALUE&quot; block never executes.</p> <h3>Result blocks</h3>
<p>Occasionally, it's convenient to calculate a return value <i>before</i> the end of a contextual return block. For example, you may need to clean up external resources involved in the calculation after it's complete. Typically, this requirement produces a slightly awkward code sequence like this:</p>

<pre>    return
        VALUE {
            $db-&gt;start_work();
            my $result = $db-&gt;retrieve_query($query);
            $db-&gt;commit();
            $result;
        }
</pre>
<p>Such code sequences become considerably more awkward when you want the return value to be context sensitive, in which case you have to write either:</p>

<pre>    return
        LIST {
            $db-&gt;start_work();
            my @result = $db-&gt;retrieve_query($query);
            $db-&gt;commit();
            @result;
        }
        SCALAR {
            $db-&gt;start_work();
            my $result = $db-&gt;retrieve_query($query);
            $db-&gt;commit();
            $result;
        }
</pre>
<p>or, worse:</p>

<pre>    return
        VALUE {
            $db-&gt;start_work();
            my $result = LIST ? [$db-&gt;retrieve_query($query)]
                              :  $db-&gt;retrieve_query($query);
            $db-&gt;commit();
            LIST ? @{$result} : $result;
        }
</pre>
<p>To avoid these infelicities, Contextual::Return provides a second way of setting the result of a context block; a way that doesn't require that the result be the last statement in the block:</p>

<pre>    return
        LIST {
            $db-&gt;start_work();
            RESULT { $db-&gt;retrieve_query($query) };
            $db-&gt;commit();
        }
        SCALAR {
            $db-&gt;start_work();
            RESULT { $db-&gt;retrieve_query($query) };
            $db-&gt;commit();
        }
</pre>
<p>The presence of a &quot;RESULT&quot; block inside a contextual return block causes that block to return the value of the final statement of the &quot;RESULT&quot; block as the handler's return value, rather than returning the value of the handler's own final statement. In other words, the presence of a &quot;RESULT&quot; block overrides the normal return value of a context handler.</p>
<p>Better still, the &quot;RESULT&quot; block always evaluates its final statement in the same context as the surrounding &quot;return&quot;, so you can just write:</p>

<pre>    return
        VALUE {
            $db-&gt;start_work();
            RESULT { $db-&gt;retrieve_query($query) };
            $db-&gt;commit();
        }
</pre>
<p>and the &quot;retrieve_query()&quot; method will be called in the appropriate context in all cases.</p>
<p>A &quot;RESULT&quot; block can appear anywhere inside any contextual return block, but may not be used outside a context block. That is, this is an error:</p>

<pre>    if ($db-&gt;closed) {
        RESULT { undef }; # Error: not in a context block
    }
    return
        VALUE {
            $db-&gt;start_work();
            RESULT { $db-&gt;retrieve_query($query) };
            $db-&gt;commit();
        }
</pre> <h3>Post-handler clean-up</h3>
<p>If a subroutine uses an external resource, it's often necessary to close or clean-up that resource after the subroutine ends...regardless of whether the subroutine exits normally or via an exception.</p>
<p>Typically, this is done by encapsulating the resource in a lexically scoped object whose destructor does the clean-up. However, if the clean-up doesn't involve deallocation of an object (as in the &quot;$db-&gt;commit()&quot; example in the previous section), it can be annoying to have to create a class and allocate a container object, merely to mediate the clean-up.</p>
<p>To make it easier to manage such resources, Contextual::Return supplies a special labelled block: the &quot;RECOVER&quot; block. If a &quot;RECOVER&quot; block is specified as part of a contextual return sequence, that block is executed after any context handler, even if the context handler exits via an exception.</p>
<p>So, for example, you could implement a simple commit-or-revert policy like so:</p>

<pre>    return
        LIST    { $db-&gt;retrieve_all($query)  }
        SCALAR  { $db-&gt;retrieve_next($query) }
        RECOVER {
            if ($@) {
                $db-&gt;revert();
            }
            else {
                $db-&gt;commit();
            }
        }
</pre>
<p>The presence of a &quot;RECOVER&quot; block also intercepts all exceptions thrown in any other context block in the same contextual return sequence. Any such exception is passed into the &quot;RECOVER&quot; block in the usual manner: via the $@ variable. The exception may be rethrown out of the &quot;RECOVER&quot; block by calling &quot;die&quot;:</p>

<pre>    return
        LIST    { $db-&gt;retrieve_all($query) }
        DEFAULT { croak &quot;Invalid call (not in list context)&quot; }
        RECOVER {
            die $@ if $@;    # Propagate any exception
            $db-&gt;commit();   # Otherwise commit the changes
        }
</pre>
<p>A &quot;RECOVER&quot; block can also access or replace the returned value, by invoking a &quot;RESULT&quot; block. For example:</p>

<pre>    return
        LIST    { attempt_to_generate_list_for(@_)  }
        SCALAR  { attempt_to_generate_count_for(@_) }
        RECOVER {
            if ($@) {                # On any exception...
                warn &quot;Replacing return value. Previously: &quot;, RESULT;
                RESULT { undef }     # ...return undef
            }
        }
</pre> <h3>Post-return clean-up</h3>
<p>Occasionally it's necessary to defer the clean-up of resources until after the return value has been used. Once again, this is usually done by returning an object with a suitable destructor.</p>
<p>Using Contextual::Return you can get the same effect, by providing a &quot;CLEANUP&quot; block in the contextual return sequence:</p>

<pre>    return
        LIST    { $db-&gt;retrieve_all($query)  }
        SCALAR  { $db-&gt;retrieve_next($query) }
        CLEANUP { $db-&gt;commit()              }
</pre>
<p>In this example, the &quot;commit&quot; method call is only performed after the return value has been used by the caller. Note that this is quite different from using a &quot;RECOVER&quot; block, which is called as the subroutine returns its value; a &quot;CLEANUP&quot; is called when the returned value is garbage collected.</p>
<p>A &quot;CLEANUP&quot; block is useful for controlling resources allocated to support an &quot;ACTIVE&quot; return value. For example:</p>

<pre>    my %file;
    # Return an active value that is always the next line from a file...
    sub readline_from {
        my ($file_name) = @_;
        # Open the file, if not already open...
        if (!$file{$file_name}) {
            open $file{$file_name}{handle}, '&lt;', $file_name;
        }
        # Track how many active return values are using this file...
        $file{$file_name}{count}++;
        return ACTIVE
            # Evaluating the return value returns the next line...
            VALUE   { readline $file{$file_name}{handle} }
            # Once the active value is finished with, clean up the filehandle...
            CLEANUP {
                delete $file{$file_name}
                    if --$file{$file_name}{count} == 0;
            }
    }
</pre> <h3>Debugging contextual return values</h3>
<p>Contextual return values are implemented as opaque objects (using the &quot;inside-out&quot; technique). This means that passing such values to Data::Dumper produces an uninformative output like:</p>

<pre>    $VAR1 = bless( do{\(my $o = undef)}, 'Contextual::Return::Value' );
</pre>
<p>So the module provides two methods that allow contextual return values to be correctly reported: either directly, or when dumped by Data::Dumper.</p>
<p>To dump a contextual return value directly, call the module's &quot;DUMP()&quot; method explicitly and print the result:</p>

<pre>    print $crv-&gt;Contextual::Return::DUMP();
</pre>
<p>This produces an output something like:</p>

<pre>    [
     { FROM       =&gt; 'main::foo'                                       },
     { NO_HANDLER =&gt; [ 'VOID', 'CODEREF', 'HASHREF', 'GLOBREF' ]       },
     { FALLBACKS  =&gt; [ 'VALUE' ]                                       },
     { LIST       =&gt; [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]                 },
     { STR        =&gt; '&lt;&lt;&lt;Throws exception: Died at demo.pl line 7.&gt;&gt;&gt;' },
     { NUM        =&gt; 42                                                },
     { BOOL       =&gt; -1                                                },
     { SCALARREF  =&gt; '&lt;&lt;&lt;self-reference&gt;&gt;&gt;'                            },
     { ARRAYREF   =&gt; [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]                 },
    ];
</pre>
<p>The &quot;FROM&quot; hash entry names the subroutine that produced the return value. The &quot;NO_HANDLER&quot; hash entry lists those contexts for which no handler was defined (and which would therefore normally produce &quot;can't call&quot; exceptions such as: &quot;Can't call main::foo in VOID context&quot;). The &quot;FALLBACKS&quot; hash entry lists any &quot;generic&quot; contexts such as &quot;VALUE&quot;, &quot;NONVOID&quot;, &quot;REF&quot;, &quot;DEFAULT&quot;, etc. that the contextual return value can also handle. After these, all the remaining hash entries are actual contexts in which the return value could successfully be evaluated, and the value it would produce in each of those contexts.</p>
<p>The Data::Dumper module also has a mechanism by which you can tell it how to produce a similar listing automatically whenever a contextual return value is passed to its &quot;Dumper&quot; method. Data::Dumper allows you to register a &quot;freezer&quot; method, that is called prior to dumping, and which can be used to adapt an opaque object to make it dumpable. Contextual::Return provides just such a method (&quot;Contextual::Return::FREEZE()&quot;) for you to register, like so:</p>

<pre>    use Data::Dumper 'Dumper';
    local $Data::Dumper::Freezer = 'Contextual::Return::FREEZE';
    print Dumper $foo;
</pre>
<p>The output is then precisely the same as &quot;Contextual::Return::DUMP()&quot; would produce.</p>
<p>Note that, with both of the above dumping mechanisms, it is essential to use the full name of the method. That is:</p>

<pre>    print $crv-&gt;Contextual::Return::DUMP();
</pre>
<p>rather than:</p>

<pre>    print $crv-&gt;DUMP();
</pre>
<p>This is because the shorter version is interpreted as calling the &quot;DUMP()&quot; method on the object returned by the return value's &quot;OBJREF&quot; context block (see &quot;Scalar reference contexts&quot;)</p>
<p>For the same reason, you must write:</p>

<pre>    local $Data::Dumper::Freezer = 'Contextual::Return::FREEZE';
</pre>
<p>not:</p>

<pre>    local $Data::Dumper::Freezer = 'FREEZE';
</pre> <h3>Namespace controls</h3>
<p>By default the module exports a large number of return context markers:</p>

<pre>    DEFAULT    REF          LAZY
    VOID       SCALARREF    FIXED
    NONVOID    ARRAYREF     ACTIVE
    LIST       CODEREF      RESULT
    SCALAR     HASHREF      RECOVER
    VALUE      GLOBREF      CLEANUP
    STR        OBJREF       RVALUE
    NUM        METHOD       LVALUE
    BOOL                    NVALUE
    PUREBOOL
</pre>
<p>These are exported as subroutines, and so can conflict with existing subroutines in your namespace, or with subroutines imported from other modules.</p>
<p>Contextual::Return allows you to control which contextual return blocks are exported into any namespace that uses the module. It also allows you to rename blocks to avoid namespace conflicts with existing subroutines.</p>
<p>Both these features are controlled by passing arguments to the &quot;use&quot; statement that loads the module as follows:</p>
<ul> <li>Any string passed as an argument to &quot;use Contextual::Return&quot;, exports only the block name it specifies;</li> <li>Any regex passed as an argument to &quot;use Contextual::Return&quot; exports every block name it matches;</li> <li>Any array ref (recursively) exports each of its elements</li> <li>Any string that appears immediately after one of the above three specifiers, and which is not itself a block name, renames the handlers exported by that preceding specifier by filtering each handler name through &quot;sprintf()&quot;</li>
</ul>
<p>That is, you can specify handlers to be exported by exact name (as a string), by general pattern (as a regex), or collectively (in an array). And after any of these export specifications, you can append a template in which any '%s' will be replaced by the original name of the handler. For example:</p>

<pre>    # Selectively export specific sets of handlers...
    use Contextual::Return  qr/[NLR]VALUE/;
    use Contextual::Return  qr/.*REF/;
    # Selective export specific sets and add a suffix to each...
    use Contextual::Return  qr/[NLR]VALUE/ =&gt; '%s_CONTEXT';
    # Selective export specific sets and add a prefix to each...
    use Contextual::Return  qr/.*REF/ =&gt; 'CR_%s';
    # Export a list of handlers...
    use Contextual::Return    'NUM', 'STR', 'BOOL' ;
    use Contextual::Return qw&lt; NUM    STR    BOOL &gt;;
    use Contextual::Return   ['NUM', 'STR', 'BOOL'];
    # Export a list of handlers, renaming them individually...
    use Contextual::Return  NUM =&gt; 'NUMERIC', STR =&gt; 'TEXT', BOOL =&gt; 'CR_%s';
    # Export a list of handlers, renaming them collectively...
    use Contextual::Return  ['NUM', 'STR', 'BOOL'] =&gt; '%s_CONTEXT';
    # Mixed exports and renames...
    use Contextual::Return (
        STR =&gt; 'TEXT',
        ['NUM', 'BOOL'] =&gt; 'CR_%s',
        ['LIST', 'SCALAR', 'VOID', qr/^[NLR]VALUE/] =&gt; '%s_CONTEXT',
    );
</pre> <h2>INTERFACE</h2> <h3>Context tests</h3>
<dl> 
<dt>&quot;LIST()&quot;</dt> 
<dd>Returns true if the current subroutine was called in list context. A cleaner way of writing: &quot;wantarray()&quot;</dd> 
<dt>&quot;SCALAR()&quot;</dt> 
<dd>Returns true if the current subroutine was called in scalar context. A cleaner way of writing: &quot;defined wantarray() &amp;&amp; ! wantarray()&quot;</dd> 
<dt>&quot;VOID()&quot;</dt> 
<dd>Returns true if the current subroutine was called in void context. A cleaner way of writing: &quot;!defined wantarray()&quot;</dd> 
<dt>&quot;NONVOID()&quot;</dt> 
<dd>Returns true if the current subroutine was called in list or scalar context. A cleaner way of writing: &quot;defined wantarray()&quot;</dd>
</dl> <h3>Standard contexts</h3>
<dl> 
<dt>&quot;LIST {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when called in list context.</dd> 
<dt>&quot;SCALAR {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to in scalar contexts, unless some more-specific specifier scalar context specifier (see below) also occurs in the same context sequence.</dd> 
<dt>&quot;VOID {...}&quot;</dt> 
<dd>The block specifies what the context sequence should do when called in void context.</dd>
</dl> <h3>Scalar value contexts</h3>
<dl> 
<dt>&quot;BOOL {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a boolean value.</dd> 
<dt>&quot;NUM {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a numeric value.</dd> 
<dt>&quot;STR {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a string value.</dd> 
<dt>&quot;LAZY {...}&quot;</dt> 
<dd>Another name for &quot;SCALAR {...}&quot;. Usefully self-documenting when the primary purpose of the contextual return is to defer evaluation of the return value until it's actually required.</dd>
</dl> <h3>Scalar reference contexts</h3>
<dl> 
<dt>&quot;SCALARREF {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a reference to a scalar.</dd> 
<dt>&quot;ARRAYREF {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a reference to an array.</dd> 
<dt>&quot;HASHREF {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a reference to a hash. <p>Note that a common error here is to write:</p> <p>HASHREF { a=&gt;1, b=&gt;2, c=&gt;3 }</p> <p>The curly braces there are a block, not a hash constructor, so the block doesn't return a hash reference and the interpreter throws an exception. What's needed is:</p> <p>HASHREF { {a=&gt;1, b=&gt;2, c=&gt;3} }</p> <p>in which the inner braces <i>are</i> a hash constructor.</p> </dd> 
<dt>&quot;CODEREF {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a reference to a subroutine.</dd> 
<dt>&quot;GLOBREF {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a reference to a typeglob.</dd> 
<dt>&quot;OBJREF {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a reference to an object.</dd> 
<dt>&quot;METHOD {...}&quot;</dt> 
<dd>The block can be used to specify particular handlers for specific method calls when the return value is treated as an object reference. It should return a list of methodname/methodbody pairs. Each method name can be specified as a string, a regex, or an array of strings or regexes. The method bodies must be specified as subroutine references (usually anonymous subs). The first method name that matches the actual method call selects the corresponding handler, which is then called.</dd>
</dl> <h3>Generic contexts</h3>
<dl> 
<dt>&quot;VALUE {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a non-referential value (as a boolean, numeric, string, scalar, or list). Only used if there is no more-specific value context specifier in the context sequence.</dd> 
<dt>&quot;REF {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when treated as a reference of any kind. Only used if there is no more-specific referential context specifier in the context sequence.</dd> 
<dt>&quot;NONVOID {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when used in a non-void context of any kind. Only used if there is no more-specific context specifier in the context sequence.</dd> 
<dt>&quot;DEFAULT {...}&quot;</dt> 
<dd>The block specifies what the context sequence should evaluate to when used in a void or non-void context of any kind. Only used if there is no more-specific context specifier in the context sequence.</dd>
</dl> <h3>Failure context</h3>
<dl> 
<dt>&quot;FAIL&quot;</dt> 
<dd>This block is executed unconditionally and is used to indicate failure. In a Boolean context it return false. In all other contexts it throws an exception consisting of the final evaluated value of the block. <p>That is, using &quot;FAIL&quot;:</p> <p>return FAIL { &quot;Could not defenestrate the widget&quot; }</p> <p>is exactly equivalent to writing:</p> <p>return BOOL { 0 } DEFAULT { croak &quot;Could not defenestrate the widget&quot; }</p> <p>except that the reporting of errors is a little smarter under &quot;FAIL&quot;.</p> <p>If &quot;FAIL&quot; is called without specifying a block:</p> <p>return FAIL;</p> <p>it is equivalent to:</p> <p>return FAIL { croak &quot;Call to &lt;subname&gt; failed&quot; }</p> <p>(where &quot;&lt;subname&gt;&quot; is replaced with the name of the surrounding subroutine).</p> <p>Note that, because &quot;FAIL&quot; implicitly covers every possible return context, it cannot be chained with other context specifiers.</p> </dd> 
<dt>&quot;Contextual::Return::FAIL_WITH&quot;</dt> 
<dd>This subroutine is not exported, but may be called directly to reconfigure &quot;FAIL&quot; behaviour in the caller's namespace. <p>The subroutine is called with an optional string (the <i>flag</i>), followed by a mandatory hash reference (the <i>configurations hash</i>), followed by a list of zero-or-more strings (the <i>selector list</i>). The values of the configurations hash must all be subroutine references.</p> <p>If the optional flag is specified, &quot;FAIL_WITH&quot; searches the selector list looking for that string, then uses the <i>following</i> item in the selector list as its <i>selector value</i>. If that selector value is a string, &quot;FAIL_WITH&quot; looks up that key in the hash, and installs the corresponding subroutine as the namespace's &quot;FAIL&quot; handler (an exception is thrown if the selector string is not a valid key of the configurations hash). If the selector value is a subroutine reference, &quot;FAIL_WITH&quot; installs that subroutine as the &quot;FAIL&quot; handler.</p> <p>If the optional flag is <i>not</i> specified, &quot;FAIL_WITH&quot; searches the entire selector list looking for the last element that matches any key in the configurations hash. It then looks up that key in the hash, and installs the corresponding subroutine as the namespace's &quot;FAIL&quot; handler.</p> <p>See &quot;Configurable failure contexts&quot; for examples of using this feature.</p> </dd>
</dl> <h3>Lvalue contexts</h3>
<dl> 
<dt>&quot;LVALUE&quot;</dt> 
<dd>This block is executed when the result of an &quot;:lvalue&quot; subroutine is assigned to. The assigned value is passed to the block as $_. To access the caller's $_ value, use $CALLER::_.</dd> 
<dt>&quot;RVALUE&quot;</dt> 
<dd>This block is executed when the result of an &quot;:lvalue&quot; subroutine is used as an rvalue. The final value that is evaluated in the block becomes the rvalue.</dd> 
<dt>&quot;NVALUE&quot;</dt> 
<dd>This block is executed when an &quot;:lvalue&quot; subroutine is evaluated in void context.</dd>
</dl> <h3>Explicit result blocks</h3>
<dl> 
<dt>&quot;RESULT&quot;</dt> 
<dd>This block may only appear inside a context handler block. It causes the surrounding handler to return the final value of the &quot;RESULT&quot;'s block, rather than the final value of the handler's own block. This override occurs regardless of the location to the &quot;RESULT&quot; block within the handler. <p>If called without a trailing &quot;{...}&quot;, it simply returns the current result value in scalar contexts, or the list of result values in list context.</p> </dd>
</dl> <h3>Recovery blocks</h3>
<dl> 
<dt>&quot;RECOVER&quot;</dt> 
<dd>If present in a context return sequence, this block grabs control after any context handler returns or exits via an exception. If an exception was thrown it is passed to the &quot;RECOVER&quot; block via the $@ variable.</dd>
</dl> <h3>Clean-up blocks</h3>
<dl> 
<dt>&quot;CLEANUP&quot;</dt> 
<dd>If present in a context return sequence, this block grabs control when a return value is garbage collected.</dd>
</dl> <h3>Modifiers</h3>
<dl> 
<dt>&quot;FIXED&quot;</dt> 
<dd>This specifies that the scalar value will only be evaluated once, the first time it is used, and that the value will then morph into that evaluated value.</dd> 
<dt>&quot;ACTIVE&quot;</dt> 
<dd>This specifies that the scalar value's originating block will be re- evaluated every time the return value is used.</dd>
</dl> <h3>Debugging support</h3>
<dl> 
<dt>&quot;$crv-&gt;Contextual::Return::DUMP()&quot;</dt> 
<dd>Return a dumpable representation of the return value in all viable contexts.</dd> 
<dt>&quot;local $Data::Dumper::Freezer = 'Contextual::Return::FREEZE';&quot;</dt> 
 
<dt>&quot;local $Data::Dumper::Freezer = \&amp;Contextual::Return::FREEZE;&quot;</dt> 
<dd>Configure Data::Dumper to correctly dump a representation of the contextual return value.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Can't use %s as export specifier&quot;</dt> 
<dd>In your &quot;use Contextual::Return&quot; statement you specified something (such as a hash or coderef) that can't be used to select what the module exports. Make sure the list of selectors includes only strings, regexes, or references to arrays of strings or regexes.</dd> 
<dt>&quot;use Contextual::Return qr{%s} didn't export anything&quot;</dt> 
<dd>In your &quot;use Contextual::Return&quot; statement you specified a regex to select which handlers to support, but the regex didn't select any handlers. Check that the regex you're using actually does match at least one of the names of the modules many handlers.</dd> 
<dt>&quot;Can't export %s: no such handler&quot;</dt> 
<dd>In your &quot;use Contextual::Return&quot; statement you specified a string as the name of a context handler to be exported, but the module doesn't export a handler of that name. Check the spelling for the requested export.</dd> 
<dt>&quot;Can't call %s in a %s context&quot;</dt> 
 
<dt>&quot;Can't use return value of %s in a %s context&quot;</dt> 
<dd>The subroutine you called uses a contextual return, but doesn't specify what to return in the particular context in which you called it. You either need to change the context in which you're calling the subroutine, or else add a context block corresponding to the offending context (or perhaps a &quot;DEFAULT {...}&quot; block).</dd> 
<dt>&quot;Can't call bare %s {...} in %s context&quot;</dt> 
<dd>You specified a handler (such as &quot;VOID {...}&quot; or &quot;LIST {...}&quot;) outside any subroutine, and in a context that it can't handle. Did you mean to place the handler outside of a subroutine? If so, then you need to put it in a context it can actually handle. Otherwise, perhaps you need to replace the trailing block with parens (that is: &quot;VOID()&quot; or &quot;LIST()&quot;).</dd> 
<dt>&quot;Call to %s at %s didn't return a %s reference&quot;&quot;</dt> 
<dd>You called the subroutine in a context that expected to get back a reference of some kind but the subroutine didn't specify the corresponding &quot;SCALARREF&quot;, &quot;ARRAYREF&quot;, &quot;HASHREF&quot;, &quot;CODEREF&quot;, &quot;GLOBREF&quot;, or generic &quot;REF&quot;, &quot;NONVOID&quot;, or &quot;DEFAULT&quot; handlers. You need to specify the appropriate one of these handlers in the subroutine.</dd> 
<dt>&quot;Can't call method '%s' on %s value returned by %s&quot;&quot;</dt> 
<dd>You called the subroutine and then tried to call a method on the return value, but the subroutine returned a classname or object that doesn't have that method. This probably means that the subroutine didn't return the classname or object you expected. Or perhaps you need to specify an &quot;OBJREF {...}&quot; context block.</dd> 
<dt>&quot;Can't install two %s handlers&quot;</dt> 
<dd>You attempted to specify two context blocks of the same name in the same return context, which is ambiguous. For example:  <pre>    sub foo: lvalue {
        LVALUE { $foo = $_ }
        RVALUE { $foo }
        LVALUE { $foo = substr($_,1,10) }
    }
    </pre> <p>or:</p>  <pre>    sub bar {
        return
            BOOL { 0 }
            NUM  { 1 }
            STR  { &quot;two&quot; }
            BOOL { 1 };
    }
    </pre> <p>Did you cut-and-paste wrongly, or mislabel one of the blocks?</p> </dd> 
<dt>&quot;Expected a %s block after the %s block but found instead: %s&quot;</dt> 
<dd>If you specify any of &quot;LVALUE&quot;, &quot;RVALUE&quot;, or &quot;NVALUE&quot;, then you can only specify &quot;LVALUE&quot;, &quot;RVALUE&quot;, or &quot;NVALUE&quot; blocks in the same return context. If you need to specify other contexts (like &quot;BOOL&quot;, or &quot;STR&quot;, or &quot;REF&quot;, etc.), put them inside an &quot;RVALUE&quot; block. See &quot;Lvalue contexts&quot; for an example.</dd> 
<dt>&quot;Call to %s failed at %s&quot;</dt> 
<dd>This is the default exception that a &quot;FAIL&quot; throws in a non-scalar context. Which means that the subroutine you called has signalled failure by throwing an exception, and you didn't catch that exception. You should either put the call in an &quot;eval {...}&quot; block or else call the subroutine in boolean context instead.</dd> 
<dt>&quot;Call to %s failed at %s. Attempted to use failure value at %s&quot;</dt> 
<dd>This is the default exception that a &quot;FAIL&quot; throws when a failure value is captured in a scalar variable and later used in a non-boolean context. That means that the subroutine you called must have failed, and you didn't check the return value for that failure, so when you tried to use that invalid value it killed your program. You should either put the original call in an &quot;eval {...}&quot; or else test the return value in a boolean context and avoid using it if it's false.</dd> 
<dt>&quot;Usage: FAIL_WITH $flag_opt, \%selector, @args&quot;</dt> 
<dd>The &quot;FAIL_WITH&quot; subroutine expects an optional flag, followed by a reference to a configuration hash, followed by a list or selector arguments. You gave it something else. See &quot;Configurable Failure Contexts&quot;.</dd> 
<dt>&quot;Selector values must be sub refs&quot;</dt> 
<dd>You passed a configuration hash to &quot;FAIL_WITH&quot; that specified non- subroutines as possible &quot;FAIL&quot; handlers. Since non-subroutines can't possibly be handlers, maybe you forgot the &quot;sub&quot; keyword somewhere?</dd> 
<dt>&quot;Invalid option: %s =&quot; %s&gt;</dt> 
<dd>The &quot;FAIL_WITH&quot; subroutine was passed a flag/selector pair, but the selector was not one of those allowed by the configuration hash.</dd> 
<dt>&quot;FAIL handler for package %s redefined&quot;</dt> 
<dd>A warning that the &quot;FAIL&quot; handler for a particular package was reconfigured more than once. Typically that's because the module was loaded in two places with difference configurations specified. You can't reasonably expect two different sets of behaviours from the one module within the one namespace.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Contextual::Return requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Requires version.pm and Want.pm.</p> <h2>INCOMPATIBILITIES</h2>
<p>&quot;LVALUE&quot;, &quot;RVALUE&quot;, and &quot;NVALUE&quot; do not work correctly under the Perl debugger. This seems to be because the debugger injects code to capture the return values from subroutines, which interferes destructively with the optional final arguments that allow &quot;LVALUE&quot;, &quot;RVALUE&quot;, and &quot;NVALUE&quot; to cascade within a single return.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005-2011, Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
