---
title: "Scope::Upper(3)"
name: "scope-upper"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scope-upper/"
description: "Scope::Upper – Act on upper scopes."
---

<p>Scope::Upper – Act on upper scopes.</p> <h2>VERSION</h2>
<p>Version 0.34</p> <h2>SYNOPSIS</h2>
<p>"reap", "localize", "localize_elem", "localize_delete" and "WORDS" :</p><pre><code>    package Scope;
    use Scope::Upper qw&lt;
     reap localize localize_elem localize_delete
     :words
    &gt;;
    sub new {
     my ($class, $name) = @_;
     localize '$tag' =&gt; bless({ name =&gt; $name }, $class) =&gt; UP;
     reap { print Scope-&gt;tag-&gt;name, ": end\n" } UP;
    }
    # Get the tag stored in the caller namespace
    sub tag {
     my $l   = 0;
     my $pkg = __PACKAGE__;
     $pkg    = caller $l++ while $pkg eq __PACKAGE__;
     no strict 'refs';
     ${$pkg . '::tag'};
    }
    sub name { shift-&gt;{name} }
    # Locally capture warnings and reprint them with the name prefixed
    sub catch {
     localize_elem '%SIG', '__WARN__' =&gt; sub {
      print Scope-&gt;tag-&gt;name, ': ', @_;
     } =&gt; UP;
    }
    # Locally clear @INC
    sub private {
     for (reverse 0 .. $#INC) {
      # First UP is the for loop, second is the sub boundary
      localize_delete '@INC', $_ =&gt; UP UP;
     }
    }
    ...
    package UserLand;
    {
     Scope-&gt;new("top");    # initializes $UserLand::tag
     {
      Scope-&gt;catch;
      my $one = 1 + undef; # prints "top: Use of uninitialized value..."
      {
       Scope-&gt;private;
       eval { require Cwd };
       print $@;           # prints "Can't locate Cwd.pm in @INC
      }                    #         (@INC contains:) at..."
      require Cwd;         # loads Cwd.pm
     }
    }                      # prints "top: done"</code></pre><p>"unwind" and "want_at" :</p><pre><code>    package Try;
    use Scope::Upper qw&lt;unwind want_at :words&gt;;
    sub try (&amp;) {
     my @result = shift-&gt;();
     my $cx = SUB UP; # Point to the sub above this one
     unwind +(want_at($cx) ? @result : scalar @result) =&gt; $cx;
    }
    ...
    sub zap {
     try {
      my @things = qw&lt;a b c&gt;;
      return @things; # returns to try() and then outside zap()
      # not reached
     };
     # not reached
    }
    my @stuff = zap(); # @stuff contains qw&lt;a b c&gt;
    my $stuff = zap(); # $stuff contains 3</code></pre><p>"uplevel" :</p><pre><code>    package Uplevel;
    use Scope::Upper qw&lt;uplevel CALLER&gt;;
    sub target {
     faker(@_);
    }
    sub faker {
     uplevel {
      my $sub = (caller 0)[3];
      print "$_[0] from $sub()";
     } @_ =&gt; CALLER(1);
    }
    target('hello'); # "hello from Uplevel::target()"</code></pre><p>"uid" and "validate_uid" :</p><pre><code>    use Scope::Upper qw&lt;uid validate_uid&gt;;
    my $uid;
    {
     $uid = uid();
     {
      if ($uid eq uid(UP)) { # yes
       ...
      }
      if (validate_uid($uid)) { # yes
       ...
      }
     }
    }
    if (validate_uid($uid)) { # no
     ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module lets you defer actions <i>at run-time</i> that will take place when the control flow returns into an upper scope. Currently, you can:</p>
<ul> <li>hook an upper scope end with &quot;reap&quot; ;</li> <li>localize variables, array/hash values or deletions of elements in higher contexts with respectively &quot;localize&quot;, &quot;localize_elem&quot; and &quot;localize_delete&quot; ;</li> <li>return values immediately to an upper level with &quot;unwind&quot;, &quot;yield&quot; and &quot;leave&quot; ;</li> <li>gather information about an upper context with &quot;want_at&quot; and &quot;context_info&quot; ;</li> <li>execute a subroutine in the setting of an upper subroutine stack frame with &quot;uplevel&quot; ;</li> <li>uniquely identify contexts with &quot;uid&quot; and &quot;validate_uid&quot;.</li>
</ul> <h2>FUNCTIONS</h2>
<p>In all those functions, $context refers to the target scope.</p>
<p>You have to use one or a combination of &quot;WORDS&quot; to build the $context passed to these functions. This is needed in order to ensure that the module still works when your program is ran in the debugger. The only thing you can assume is that it is an <i>absolute</i> indicator of the frame, which means that you can safely store it at some point and use it when needed, and it will still denote the original scope.</p> <h3>&quot;reap&quot;</h3>
<pre>    reap { ... };
    reap { ... } $context;
    &amp;reap($callback, $context);
</pre>
<p>Adds a destructor that calls $callback (in void context) when the upper scope represented by $context ends.</p> <h3>&quot;localize&quot;</h3>
<pre>    localize $what, $value;
    localize $what, $value, $context;
</pre>
<p>Introduces a &quot;local&quot; delayed to the time of first return into the upper scope denoted by $context. $what can be :</p>
<ul> <li>A glob, in which case $value can either be a glob or a reference. &quot;localize&quot; follows then the same syntax as &quot;local *x = $value&quot;. For example, if $value is a scalar reference, then the &quot;SCALAR&quot; slot of the glob will be set to $$value - just like &quot;local *x = \1&quot; sets $x to 1.</li> <li>A string beginning with a sigil, representing the symbol to localize and to assign to. If the sigil is '$', &quot;localize&quot; follows the same syntax as &quot;local $x = $value&quot;, i.e. $value isn't dereferenced. For example,  <pre>    localize '$x', \'foo' =&gt; HERE;
    </pre> <p>will set $x to a reference to the string 'foo'. Other sigils ('@', '%', '&amp;' and '*') require $value to be a reference of the corresponding type.</p> <p>When the symbol is given by a string, it is resolved when the actual localization takes place and not when &quot;localize&quot; is called. Thus, if the symbol name is not qualified, it will refer to the variable in the package where the localization actually takes place and not in the one where the &quot;localize&quot; call was compiled. For example,</p>  <pre>    {
     package Scope;
     sub new { localize '$tag', $_[0] =&gt; UP }
    }
    {
     package Tool;
     {
      Scope-&gt;new;
      ...
     }
    }
    </pre> <p>will localize $Tool::tag and not $Scope::tag. If you want the other behaviour, you just have to specify $what as a glob or a qualified name.</p> <p>Note that if $what is a string denoting a variable that wasn't declared beforehand, the relevant slot will be vivified as needed and won't be deleted from the glob when the localization ends. This situation never arises with &quot;local&quot; because it only compiles when the localized variable is already declared. Although I believe it shouldn't be a problem as glob slots definedness is pretty much an implementation detail, this behaviour may change in the future if proved harmful.</p> </li>
</ul> <h3>&quot;localize_elem&quot;</h3>
<pre>    localize_elem $what, $key, $value;
    localize_elem $what, $key, $value, $context;
</pre>
<p>Introduces a &quot;local $what[$key] = $value&quot; or &quot;local $what{$key} = $value&quot; delayed to the time of first return into the upper scope denoted by $context. Unlike &quot;localize&quot;, $what must be a string and the type of localization is inferred from its sigil. The two only valid types are array and hash ; for anything besides those, &quot;localize_elem&quot; will throw an exception. $key is either an array index or a hash key, depending of which kind of variable you localize.</p>
<p>If $what is a string pointing to an undeclared variable, the variable will be vivified as soon as the localization occurs and emptied when it ends, although it will still exist in its glob.</p> <h3>&quot;localize_delete&quot;</h3>
<pre>    localize_delete $what, $key;
    localize_delete $what, $key, $context;
</pre>
<p>Introduces the deletion of a variable or an array/hash element delayed to the time of first return into the upper scope denoted by $context. $what can be:</p>
<ul> <li>A glob, in which case $key is ignored and the call is equivalent to &quot;local *x&quot;.</li> <li>A string beginning with '@' or '%', for which the call is equivalent to respectively &quot;local $a[$key]; delete $a[$key]&quot; and &quot;local $h{$key}; delete $h{$key}&quot;.</li> <li>A string beginning with '&amp;', which more or less does &quot;undef &amp;func&quot; in the upper scope. It's actually more powerful, as &amp;func won't even &quot;exists&quot; anymore. $key is ignored.</li>
</ul> <h3>&quot;unwind&quot;</h3>
<pre>    unwind;
    unwind @values, $context;
</pre>
<p>Returns @values <i>from</i> the subroutine, eval or format context pointed by or just above $context, and immediately restarts the program flow at this point - thus effectively returning @values to an upper scope. If @values is empty, then the $context parameter is optional and defaults to the current context (making the call equivalent to a bare &quot;return;&quot;) ; otherwise it is mandatory.</p>
<p>The upper context isn't coerced onto @values, which is hence always evaluated in list context. This means that</p>

<pre>    my $num = sub {
     my @a = ('a' .. 'z');
     unwind @a =&gt; HERE;
     # not reached
    }-&gt;();
</pre>
<p>will set $num to 'z'. You can use &quot;want_at&quot; to handle these cases.</p> <h3>&quot;yield&quot;</h3>
<pre>    yield;
    yield @values, $context;
</pre>
<p>Returns @values <i>from</i> the context pointed by or just above $context, and immediately restarts the program flow at this point. If @values is empty, then the $context parameter is optional and defaults to the current context ; otherwise it is mandatory.</p>
<p>&quot;yield&quot; differs from &quot;unwind&quot; in that it can target <i>any</i> upper scope (besides a &quot;s///e&quot; substitution context) and not necessarily a sub, an eval or a format. Hence you can use it to return values from a &quot;do&quot; or a &quot;map&quot; block :</p>

<pre>    my $now = do {
     local $@;
     eval { require Time::HiRes } or yield time() =&gt; HERE;
     Time::HiRes::time();
    };
    my @uniq = map {
     yield if $seen{$_}++; # returns the empty list from the block
     ...
    } @things;
</pre>
<p>Like for &quot;unwind&quot;, the upper context isn't coerced onto @values. You can use the fifth value returned by &quot;context_info&quot; to handle context coercion.</p> <h3>&quot;leave&quot;</h3>
<pre>    leave;
    leave @values;
</pre>
<p>Immediately returns @values from the current block, whatever it may be (besides a &quot;s///e&quot; substitution context). &quot;leave&quot; is actually a synonym for &quot;yield HERE&quot;, while &quot;leave @values&quot; is a synonym for &quot;yield @values, HERE&quot;.</p>
<p>Like for &quot;yield&quot;, you can use the fifth value returned by &quot;context_info&quot; to handle context coercion.</p> <h3>&quot;want_at&quot;</h3>
<pre>    my $want = want_at;
    my $want = want_at $context;
</pre>
<p>Like &quot;wantarray&quot; in perlfunc, but for the subroutine, eval or format context located at or just above $context.</p>
<p>It can be used to revise the example showed in &quot;unwind&quot; :</p>

<pre>    my $num = sub {
     my @a = ('a' .. 'z');
     unwind +(want_at(HERE) ? @a : scalar @a) =&gt; HERE;
     # not reached
    }-&gt;();
</pre>
<p>will rightfully set $num to 26.</p> <h3>&quot;context_info&quot;</h3>
<pre>    my ($package, $filename, $line, $subroutine, $hasargs,
        $wantarray, $evaltext, $is_require, $hints, $bitmask,
        $hinthash) = context_info $context;
</pre>
<p>Gives information about the context denoted by $context, akin to what &quot;caller&quot; in perlfunc provides but not limited only to subroutine, eval and format contexts. When $context is omitted, it defaults to the current context.</p>
<p>The returned values are, in order :</p>
<ul> <li><i>(index 0)</i> : the namespace in use when the context was created ;</li> <li><i>(index 1)</i> : the name of the file at the point where the context was created ;</li> <li><i>(index 2)</i> : the line number at the point where the context was created ;</li> <li><i>(index 3)</i> : the name of the subroutine called for this context, or &quot;undef&quot; if this is not a subroutine context ;</li> <li><i>(index 4)</i> : a boolean indicating whether a new instance of @_ was set up for this context, or &quot;undef&quot; if this is not a subroutine context ;</li> <li><i>(index 5)</i> : the context (in the sense of &quot;wantarray&quot; in perlfunc) in which the context (in our sense) is executed ;</li> <li><i>(index 6)</i> : the contents of the string being compiled for this context, or &quot;undef&quot; if this is not an eval context ;</li> <li><i>(index 7)</i> : a boolean indicating whether this eval context was created by &quot;require&quot;, or &quot;undef&quot; if this is not an eval context ;</li> <li><i>(index 8)</i> : the value of the lexical hints in use when the context was created ;</li> <li><i>(index 9)</i> : a bit string representing the warnings in use when the context was created ;</li> <li><i>(index 10)</i> : a reference to the lexical hints hash in use when the context was created (only on perl 5.10 or greater).</li>
</ul> <h3>&quot;uplevel&quot;</h3>
<pre>    my @ret = uplevel { ...; return @ret };
    my @ret = uplevel { my @args = @_; ...; return @ret } @args, $context;
    my @ret = &amp;uplevel($callback, @args, $context);
</pre>
<p>Executes the code reference $callback with arguments @args as if it were located at the subroutine stack frame pointed by $context, effectively fooling &quot;caller&quot; and &quot;die&quot; into believing that the call actually happened higher in the stack. The code is executed in the context of the &quot;uplevel&quot; call, and what it returns is returned as-is by &quot;uplevel&quot;.</p>

<pre>    sub target {
     faker(@_);
    }
    sub faker {
     uplevel {
      map { 1 / $_ } @_;
     } @_ =&gt; CALLER(1);
    }
    my @inverses = target(1, 2, 4); # @inverses contains (0, 0.5, 0.25)
    my $count    = target(1, 2, 4); # $count is 3
</pre>
<p>Note that if @args is empty, then the $context parameter is optional and defaults to the current context ; otherwise it is mandatory.</p>
<p>Sub::Uplevel also implements a pure-Perl version of &quot;uplevel&quot;. Both are identical, with the following caveats :</p>
<ul> <li>The Sub::Uplevel implementation of &quot;uplevel&quot; may execute a code reference in the context of <b>any</b> upper stack frame. The Scope::Upper version can only uplevel to a <b>subroutine</b> stack frame, and will croak if you try to target an &quot;eval&quot; or a format.</li> <li>Exceptions thrown from the code called by this version of &quot;uplevel&quot; will not be caught by &quot;eval&quot; blocks between the target frame and the uplevel call, while they will for Sub::Uplevel's version. This means that :  <pre>    eval {
     sub {
      local $@;
      eval {
       sub {
        uplevel { die 'wut' } CALLER(2); # for Scope::Upper
        # uplevel(3, sub { die 'wut' })  # for Sub::Uplevel
       }-&gt;();
      };
      print &quot;inner block: $@&quot;;
      $@ and exit;
     }-&gt;();
    };
    print &quot;outer block: $@&quot;;
    </pre> <p>will print &quot;inner block: wut...&quot; with Sub::Uplevel and &quot;outer block: wut...&quot; with Scope::Upper.</p> </li> <li>Sub::Uplevel globally overrides the Perl keyword &quot;caller&quot;, while Scope::Upper does not.</li>
</ul>
<p>A simple wrapper lets you mimic the interface of &quot;uplevel&quot; in Sub::Uplevel :</p>

<pre>    use Scope::Upper;
    sub uplevel {
     my $frame = shift;
     my $code  = shift;
     my $cxt   = Scope::Upper::CALLER($frame);
     &amp;Scope::Upper::uplevel($code =&gt; @_ =&gt; $cxt);
    }
</pre>
<p>Albeit the three exceptions listed above, it passes all the tests of Sub::Uplevel.</p> <h3>&quot;uid&quot;</h3>
<pre>    my $uid = uid;
    my $uid = uid $context;
</pre>
<p>Returns an unique identifier (UID) for the context (or dynamic scope) pointed by $context, or for the current context if $context is omitted. This UID will only be valid for the life time of the context it represents, and another UID will be generated next time the same scope is executed.</p>

<pre>    my $uid;
    {
     $uid = uid;
     if ($uid eq uid()) { # yes, this is the same context
      ...
     }
     {
      if ($uid eq uid()) { # no, we are one scope below
       ...
      }
      if ($uid eq uid(UP)) { # yes, UP points to the same scope as $uid
       ...
      }
     }
    }
    # $uid is now invalid
    {
     if ($uid eq uid()) { # no, this is another block
      ...
     }
    }
</pre>
<p>For example, each loop iteration gets its own UID :</p>

<pre>    my %uids;
    for (1 .. 5) {
     my $uid = uid;
     $uids{$uid} = $_;
    }
    # %uids has 5 entries
</pre>
<p>The UIDs are not guaranteed to be numbers, so you must use the &quot;eq&quot; operator to compare them.</p>
<p>To check whether a given UID is valid, you can use the &quot;validate_uid&quot; function.</p> <h3>&quot;validate_uid&quot;</h3>
<pre>    my $is_valid = validate_uid $uid;
</pre>
<p>Returns true if and only if $uid is the UID of a currently valid context (that is, it designates a scope that is higher than the current one in the call stack).</p>

<pre>    my $uid;
    {
     $uid = uid();
     if (validate_uid($uid)) { # yes
      ...
     }
     {
      if (validate_uid($uid)) { # yes
       ...
      }
     }
    }
    if (validate_uid($uid)) { # no
     ...
    }
</pre> <h2>CONSTANTS</h2> <h3>&quot;SU_THREADSAFE&quot;</h3>
<p>True iff the module could have been built when thread-safety features.</p> <h2>WORDS</h2> <h3>Constants</h3>
<p><i>&quot;TOP&quot;</i><i></i></p>

<pre>    my $top_context = TOP;
</pre>
<p>Returns the context that currently represents the highest scope.</p>
<p><i>&quot;HERE&quot;</i><i></i></p>

<pre>    my $current_context = HERE;
</pre>
<p>The context of the current scope.</p> <h3>Getting a context from a context</h3>
<p>For any of those functions, $from is expected to be a context. When omitted, it defaults to the current context.</p>
<p><i>&quot;UP&quot;</i><i></i></p>

<pre>    my $upper_context = UP;
    my $upper_context = UP $from;
</pre>
<p>The context of the scope just above $from. If $from points to the top-level scope in the current stack, then a warning is emitted and $from is returned (see &quot;DIAGNOSTICS&quot; for details).</p>
<p><i>&quot;SUB&quot;</i><i></i></p>

<pre>    my $sub_context = SUB;
    my $sub_context = SUB $from;
</pre>
<p>The context of the closest subroutine above $from. If $from already designates a subroutine context, then it is returned as-is ; hence &quot;SUB SUB == SUB&quot;. If no subroutine context is present in the call stack, then a warning is emitted and the current context is returned (see &quot;DIAGNOSTICS&quot; for details).</p>
<p><i>&quot;EVAL&quot;</i><i></i></p>

<pre>    my $eval_context = EVAL;
    my $eval_context = EVAL $from;
</pre>
<p>The context of the closest eval above $from. If $from already designates an eval context, then it is returned as-is ; hence &quot;EVAL EVAL == EVAL&quot;. If no eval context is present in the call stack, then a warning is emitted and the current context is returned (see &quot;DIAGNOSTICS&quot; for details).</p> <h3>Getting a context from a level</h3>
<p>Here, $level should denote a number of scopes above the current one. When omitted, it defaults to 0 and those functions return the same context as &quot;HERE&quot;.</p>
<p><i>&quot;SCOPE&quot;</i><i></i></p>

<pre>    my $context = SCOPE;
    my $context = SCOPE $level;
</pre>
<p>The $level-th upper context, regardless of its type. If $level points above the top-level scope in the current stack, then a warning is emitted and the top-level context is returned (see &quot;DIAGNOSTICS&quot; for details).</p>
<p><i>&quot;CALLER&quot;</i><i></i></p>

<pre>    my $context = CALLER;
    my $context = CALLER $level;
</pre>
<p>The context of the $level-th upper subroutine/eval/format. It kind of corresponds to the context represented by &quot;caller $level&quot;, but while e.g. &quot;caller 0&quot; refers to the caller context, &quot;CALLER 0&quot; will refer to the top scope in the current context. If $level points above the top-level scope in the current stack, then a warning is emitted and the top-level context is returned (see &quot;DIAGNOSTICS&quot; for details).</p> <h3>Examples</h3>
<p>Where &quot;reap&quot; fires depending on the $cxt :</p>

<pre>    sub {
     eval {
      sub {
       {
        reap \&amp;cleanup =&gt; $cxt;
        ...
       }     # $cxt = SCOPE(0) = HERE
       ...
      }-&gt;(); # $cxt = SCOPE(1) = UP = SUB = CALLER(0)
      ...
     };      # $cxt = SCOPE(2) = UP UP =  UP SUB = EVAL = CALLER(1)
     ...
    }-&gt;();   # $cxt = SCOPE(3) = SUB UP SUB = SUB EVAL = CALLER(2)
    ...
</pre>
<p>Where &quot;localize&quot;, &quot;localize_elem&quot; and &quot;localize_delete&quot; act depending on the $cxt :</p>

<pre>    sub {
     eval {
      sub {
       {
        localize '$x' =&gt; 1 =&gt; $cxt;
        # $cxt = SCOPE(0) = HERE
        ...
       }
       # $cxt = SCOPE(1) = UP = SUB = CALLER(0)
       ...
      }-&gt;();
      # $cxt = SCOPE(2) = UP UP = UP SUB = EVAL = CALLER(1)
      ...
     };
     # $cxt = SCOPE(3) = SUB UP SUB = SUB EVAL = CALLER(2)
     ...
    }-&gt;();
    # $cxt = SCOPE(4), UP SUB UP SUB = UP SUB EVAL = UP CALLER(2) = TOP
    ...
</pre>
<p>Where &quot;unwind&quot;, &quot;yield&quot;, &quot;want_at&quot;, &quot;context_info&quot; and &quot;uplevel&quot; point to depending on the $cxt:</p>

<pre>    sub {
     eval {
      sub {
       {
        unwind @things =&gt; $cxt;   # or yield @things =&gt; $cxt
                                  # or uplevel { ... } $cxt
        ...
       }
       ...
      }-&gt;(); # $cxt = SCOPE(0) = SCOPE(1) = HERE = UP = SUB = CALLER(0)
      ...
     };      # $cxt = SCOPE(2) = UP UP = UP SUB = EVAL = CALLER(1) (*)
     ...
    }-&gt;();   # $cxt = SCOPE(3) = SUB UP SUB = SUB EVAL = CALLER(2)
    ...
    # (*) Note that uplevel() will croak if you pass that scope frame,
    #     because it cannot target eval scopes.
</pre> <h2>DIAGNOSTICS</h2> <h3>&quot;Cannot target a scope outside of the current stack&quot;</h3>
<p>This warning is emitted when &quot;UP&quot;, &quot;SCOPE&quot; or &quot;CALLER&quot; end up pointing to a context that is above the top-level context of the current stack. It indicates that you tried to go higher than the main scope, or to point across a &quot;DESTROY&quot; method, a signal handler, an overloaded or tied method call, a &quot;require&quot; statement or a &quot;sort&quot; callback. In this case, the resulting context is the highest reachable one.</p> <h3>&quot;No targetable %s scope in the current stack&quot;</h3>
<p>This warning is emitted when you ask for an &quot;EVAL&quot; or &quot;SUB&quot; context and no such scope can be found in the call stack. The resulting context is the current one.</p> <h2>EXPORT</h2>
<p>The functions &quot;reap&quot;, &quot;localize&quot;, &quot;localize_elem&quot;, &quot;localize_delete&quot;, &quot;unwind&quot;, &quot;yield&quot;, &quot;leave&quot;, &quot;want_at&quot;, &quot;context_info&quot; and &quot;uplevel&quot; are only exported on request, either individually or by the tags ':funcs' and ':all'.</p>
<p>The constant &quot;SU_THREADSAFE&quot; is also only exported on request, individually or by the tags ':consts' and ':all'.</p>
<p>Same goes for the words &quot;TOP&quot;, &quot;HERE&quot;, &quot;UP&quot;, &quot;SUB&quot;, &quot;EVAL&quot;, &quot;SCOPE&quot; and &quot;CALLER&quot; that are only exported on request, individually or by the tags ':words' and ':all'.</p> <h2>CAVEATS</h2>
<p>It is not possible to act upon a scope that belongs to another perl 'stack', i.e. to target a scope across a &quot;DESTROY&quot; method, a signal handler, an overloaded or tied method call, a &quot;require&quot; statement or a &quot;sort&quot; callback.</p>
<p>Be careful that local variables are restored in the reverse order in which they were localized. Consider those examples:</p>

<pre>    local $x = 0;
    {
     reap sub { print $x } =&gt; HERE;
     local $x = 1;
     ...
    }
    # prints '0'
    ...
    {
     local $x = 1;
     reap sub { $x = 2 } =&gt; HERE;
     ...
    }
    # $x is 0
</pre>
<p>The first case is &quot;solved&quot; by moving the &quot;local&quot; before the &quot;reap&quot;, and the second by using &quot;localize&quot; instead of &quot;reap&quot;.</p>
<p>The effects of &quot;reap&quot;, &quot;localize&quot; and &quot;localize_elem&quot; can't cross &quot;BEGIN&quot; blocks, hence calling those functions in &quot;import&quot; is deemed to be useless. This is an hopeless case because &quot;BEGIN&quot; blocks are executed once while localizing constructs should do their job at each run. However, it's possible to hook the end of the current scope compilation with B::Hooks::EndOfScope.</p>
<p>Some rare oddities may still happen when running inside the debugger. It may help to use a perl higher than 5.8.9 or 5.10.0, as they contain some context-related fixes.</p>
<p>Calling &quot;goto&quot; to replace an &quot;uplevel&quot;'d code frame does not work :</p>
<ul> <li>for a &quot;perl&quot; older than the 5.8 series ;</li> <li>for a &quot;DEBUGGING&quot; &quot;perl&quot; run with debugging flags set (as in &quot;perl -D ...&quot;) ;</li> <li>when the runloop callback is replaced by another module.</li>
</ul>
<p>In those three cases, &quot;uplevel&quot; will look for a &quot;goto &amp;sub&quot; statement in its callback and, if there is one, throw an exception before executing the code.</p>
<p>Moreover, in order to handle &quot;goto&quot; statements properly, &quot;uplevel&quot; currently has to suffer a run-time overhead proportional to the size of the callback in every case (with a small ratio), and proportional to the size of <b>all</b> the code executed as the result of the &quot;uplevel&quot; call (including subroutine calls inside the callback) when a &quot;goto&quot; statement is found in the &quot;uplevel&quot; callback. Despite this shortcoming, this XS version of &quot;uplevel&quot; should still run way faster than the pure-Perl version from Sub::Uplevel.</p>
<p>Starting from &quot;perl&quot; 5.19.4, it is unfortunately no longer possible to reliably throw exceptions from &quot;uplevel&quot;'d code while the debugger is in use. This may be solved in a future version depending on how the core evolves.</p> <h2>DEPENDENCIES</h2>
<p>perl 5.6.1.</p>
<p>A C compiler. This module may happen to build with a C++ compiler as well, but don't rely on it, as no guarantee is made in this regard.</p>
<p>XSLoader (core since perl 5.6.0).</p> <h2>SEE ALSO</h2>
<p>&quot;local&quot; in perlfunc, &quot;Temporary Values via <b>local()</b>&quot; in perlsub.</p>
<p>Alias, Hook::Scope, Scope::Guard, Guard.</p>
<p>Sub::Uplevel.</p>
<p>Continuation::Escape is a thin wrapper around Scope::Upper that gives you a continuation passing style interface to &quot;unwind&quot;. It's easier to use, but it requires you to have control over the scope where you want to return.</p>
<p>Scope::Escape.</p> <h2>AUTHOR</h2>
<p>Vincent Pit &quot;&lt;vpit at cpan.org&gt;&quot;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-scope-upper at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Scope-Upper&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Scope::Upper
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Inspired by Ricardo Signes.</p>
<p>The reimplementation of a large part of this module for perl 5.24 was provided by David Mitchell. His work was sponsored by the Perl 5 Core Maintenance Grant from The Perl Foundation.</p>
<p>Thanks to Shawn M. Moore for motivation.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2021,2023 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
