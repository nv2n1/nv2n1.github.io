---
title: "threads::shared(3)"
name: "threads-shared"
section: "3"
letter: "t"
url: "/docs/linux/man/3-threads-shared/"
description: "threads::shared – Perl extension for sharing data structures between threads"
---

<p>threads::shared – Perl extension for sharing data structures between threads</p> <h2>VERSION</h2>
<p>This document describes threads::shared version 1.70</p> <h2>SYNOPSIS</h2>
<pre><code>  use threads;
  use threads::shared;
  my $var :shared;
  my %hsh :shared;
  my @ary :shared;
  my ($scalar, @array, %hash);
  share($scalar);
  share(@array);
  share(%hash);
  $var = $scalar_value;
  $var = $shared_ref_value;
  $var = shared_clone($non_shared_ref_value);
  $var = shared_clone({'foo' =&gt; [qw/foo bar baz/]});
  $hsh{'foo'} = $scalar_value;
  $hsh{'bar'} = $shared_ref_value;
  $hsh{'baz'} = shared_clone($non_shared_ref_value);
  $hsh{'quz'} = shared_clone([1..3]);
  $ary[0] = $scalar_value;
  $ary[1] = $shared_ref_value;
  $ary[2] = shared_clone($non_shared_ref_value);
  $ary[3] = shared_clone([ {}, [] ]);
  { lock(%hash); ...  }
  cond_wait($scalar);
  cond_timedwait($scalar, time() + 30);
  cond_broadcast(@array);
  cond_signal(%hash);
  my $lockvar :shared;
  # condition var != lock var
  cond_wait($var, $lockvar);
  cond_timedwait($var, time()+30, $lockvar);</code></pre><h2>DESCRIPTION</h2>
<p>By default, variables are private to each thread, and each newly created thread gets a private copy of each existing variable. This module allows you to share variables across different threads (and pseudo-forks on Win32). It is used together with the threads module.</p>
<p>This module supports the sharing of the following data types only: scalars and scalar refs, arrays and array refs, and hashes and hash refs.</p> <h2>EXPORT</h2>
<p>The following functions are exported by this module: &quot;share&quot;, &quot;shared_clone&quot;, &quot;is_shared&quot;, &quot;cond_wait&quot;, &quot;cond_timedwait&quot;, &quot;cond_signal&quot; and &quot;cond_broadcast&quot;</p>
<p>Note that if this module is imported when threads has not yet been loaded, then these functions all become no-ops. This makes it possible to write modules that will work in both threaded and non-threaded environments.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>share VARIABLE</dt> 
<dd>&quot;share&quot; takes a variable and marks it as shared:  <pre>  my ($scalar, @array, %hash);
  share($scalar);
  share(@array);
  share(%hash);
    </pre> <p>&quot;share&quot; will return the shared rvalue, but always as a reference.</p> <p>Variables can also be marked as shared at compile time by using the &quot;:shared&quot; attribute:</p>  <pre>  my ($var, %hash, @array) :shared;
    </pre> <p>Shared variables can only store scalars, refs of shared variables, or refs of shared data (discussed in next section):</p>  <pre>  my ($var, %hash, @array) :shared;
  my $bork;
  # Storing scalars
  $var = 1;
  $hash{'foo'} = 'bar';
  $array[0] = 1.5;
  # Storing shared refs
  $var = \%hash;
  $hash{'ary'} = \@array;
  $array[1] = \$var;
  # The following are errors:
  #   $var = \$bork;                    # ref of non-shared variable
  #   $hash{'bork'} = [];               # non-shared array ref
  #   push(@array, { 'x' =&gt; 1 });       # non-shared hash ref
    </pre> </dd> 
<dt>shared_clone REF</dt> 
<dd>&quot;shared_clone&quot; takes a reference, and returns a shared version of its argument, performing a deep copy on any non-shared elements. Any shared elements in the argument are used as is (i.e., they are not cloned).  <pre>  my $cpy = shared_clone({'foo' =&gt; [qw/foo bar baz/]});
    </pre> <p>Object status (i.e., the class an object is blessed into) is also cloned.</p>  <pre>  my $obj = {'foo' =&gt; [qw/foo bar baz/]};
  bless($obj, 'Foo');
  my $cpy = shared_clone($obj);
  print(ref($cpy), &quot;\n&quot;);         # Outputs 'Foo'
    </pre> <p>For cloning empty array or hash refs, the following may also be used:</p>  <pre>  $var = &amp;share([]);   # Same as $var = shared_clone([]);
  $var = &amp;share({});   # Same as $var = shared_clone({});
    </pre> <p>Not all Perl data types can be cloned (e.g., globs, code refs). By default, &quot;shared_clone&quot; will croak if it encounters such items. To change this behaviour to a warning, then set the following:</p>  <pre>  $threads::shared::clone_warn = 1;
    </pre> <p>In this case, &quot;undef&quot; will be substituted for the item to be cloned. If set to zero:</p>  <pre>  $threads::shared::clone_warn = 0;
    </pre> <p>then the &quot;undef&quot; substitution will be performed silently.</p> </dd> 
<dt>is_shared VARIABLE</dt> 
<dd>&quot;is_shared&quot; checks if the specified variable is shared or not. If shared, returns the variable's internal ID (similar to refaddr() (see Scalar::Util). Otherwise, returns &quot;undef&quot;.  <pre>  if (is_shared($var)) {
      print(&quot;\$var is shared\n&quot;);
  } else {
      print(&quot;\$var is not shared\n&quot;);
  }
    </pre> <p>When used on an element of an array or hash, &quot;is_shared&quot; checks if the specified element belongs to a shared array or hash. (It does not check the contents of that element.)</p>  <pre>  my %hash :shared;
  if (is_shared(%hash)) {
      print(&quot;\%hash is shared\n&quot;);
  }
  $hash{'elem'} = 1;
  if (is_shared($hash{'elem'})) {
      print(&quot;\$hash{'elem'} is in a shared hash\n&quot;);
  }
    </pre> </dd> 
<dt>lock VARIABLE</dt> 
<dd>&quot;lock&quot; places a <b>advisory</b> lock on a variable until the lock goes out of scope. If the variable is locked by another thread, the &quot;lock&quot; call will block until it's available. Multiple calls to &quot;lock&quot; by the same thread from within dynamically nested scopes are safe -- the variable will remain locked until the outermost lock on the variable goes out of scope. <p>&quot;lock&quot; follows references exactly <i>one</i> level:</p>  <pre>  my %hash :shared;
  my $ref = \%hash;
  lock($ref);           # This is equivalent to lock(%hash)
    </pre> <p>Note that you cannot explicitly unlock a variable; you can only wait for the lock to go out of scope. This is most easily accomplished by locking the variable inside a block.</p>  <pre>  my $var :shared;
  {
      lock($var);
      # $var is locked from here to the end of the block
      ...
  }
  # $var is now unlocked
    </pre> <p>As locks are advisory, they do not prevent data access or modification by another thread that does not itself attempt to obtain a lock on the variable.</p> <p>You cannot lock the individual elements of a container variable:</p>  <pre>  my %hash :shared;
  $hash{'foo'} = 'bar';
  #lock($hash{'foo'});          # Error
  lock(%hash);                  # Works
    </pre> <p>If you need more fine-grained control over shared variable access, see Thread::Semaphore.</p> </dd> 
<dt>cond_wait VARIABLE</dt> 
 
<dt>cond_wait CONDVAR, LOCKVAR</dt> 
<dd>The &quot;cond_wait&quot; function takes a <b>locked</b> variable as a parameter, unlocks the variable, and blocks until another thread does a &quot;cond_signal&quot; or &quot;cond_broadcast&quot; for that same locked variable. The variable that &quot;cond_wait&quot; blocked on is re-locked after the &quot;cond_wait&quot; is satisfied. If there are multiple threads &quot;cond_wait&quot;ing on the same variable, all but one will re-block waiting to reacquire the lock on the variable. (So if you're only using &quot;cond_wait&quot; for synchronization, give up the lock as soon as possible). The two actions of unlocking the variable and entering the blocked wait state are atomic, the two actions of exiting from the blocked wait state and re-locking the variable are not. <p>In its second form, &quot;cond_wait&quot; takes a shared, <b>unlocked</b> variable followed by a shared, <b>locked</b> variable. The second variable is unlocked and thread execution suspended until another thread signals the first variable.</p> <p>It is important to note that the variable can be notified even if no thread &quot;cond_signal&quot; or &quot;cond_broadcast&quot; on the variable. It is therefore important to check the value of the variable and go back to waiting if the requirement is not fulfilled. For example, to pause until a shared counter drops to zero:</p>  <pre>  { lock($counter); cond_wait($counter) until $counter == 0; }
    </pre> </dd> 
<dt>cond_timedwait VARIABLE, ABS_TIMEOUT</dt> 
 
<dt>cond_timedwait CONDVAR, ABS_TIMEOUT, LOCKVAR</dt> 
<dd>In its two-argument form, &quot;cond_timedwait&quot; takes a <b>locked</b> variable and an absolute timeout in <i>epoch</i> seconds (see <b>time()</b> in perlfunc for more) as parameters, unlocks the variable, and blocks until the timeout is reached or another thread signals the variable. A false value is returned if the timeout is reached, and a true value otherwise. In either case, the variable is re-locked upon return. <p>Like &quot;cond_wait&quot;, this function may take a shared, <b>locked</b> variable as an additional parameter; in this case the first parameter is an <b>unlocked</b> condition variable protected by a distinct lock variable.</p> <p>Again like &quot;cond_wait&quot;, waking up and reacquiring the lock are not atomic, and you should always check your desired condition after this function returns. Since the timeout is an absolute value, however, it does not have to be recalculated with each pass:</p>  <pre>  lock($var);
  my $abs = time() + 15;
  until ($ok = desired_condition($var)) {
      last if !cond_timedwait($var, $abs);
  }
  # we got it if $ok, otherwise we timed out!
    </pre> </dd> 
<dt>cond_signal VARIABLE</dt> 
<dd>The &quot;cond_signal&quot; function takes a <b>locked</b> variable as a parameter and unblocks one thread that's &quot;cond_wait&quot;ing on that variable. If more than one thread is blocked in a &quot;cond_wait&quot; on that variable, only one (and which one is indeterminate) will be unblocked. <p>If there are no threads blocked in a &quot;cond_wait&quot; on the variable, the signal is discarded. By always locking before signaling, you can (with care), avoid signaling before another thread has entered <b>cond_wait()</b>.</p> <p>&quot;cond_signal&quot; will normally generate a warning if you attempt to use it on an unlocked variable. On the rare occasions where doing this may be sensible, you can suppress the warning with:</p>  <pre>  { no warnings 'threads'; cond_signal($foo); }
    </pre> </dd> 
<dt>cond_broadcast VARIABLE</dt> 
<dd>The &quot;cond_broadcast&quot; function works similarly to &quot;cond_signal&quot;. &quot;cond_broadcast&quot;, though, will unblock <b>all</b> the threads that are blocked in a &quot;cond_wait&quot; on the locked variable, rather than only one.</dd>
</dl> <h2>OBJECTS</h2>
<p>threads::shared exports a version of <b>bless()</b> that works on shared objects such that <i>blessings</i> propagate across threads.</p>

<pre>  # Create a shared 'Foo' object
  my $foo :shared = shared_clone({});
  bless($foo, 'Foo');
  # Create a shared 'Bar' object
  my $bar :shared = shared_clone({});
  bless($bar, 'Bar');
  # Put 'bar' inside 'foo'
  $foo-&gt;{'bar'} = $bar;
  # Rebless the objects via a thread
  threads-&gt;create(sub {
      # Rebless the outer object
      bless($foo, 'Yin');
      # Cannot directly rebless the inner object
      #bless($foo-&gt;{'bar'}, 'Yang');
      # Retrieve and rebless the inner object
      my $obj = $foo-&gt;{'bar'};
      bless($obj, 'Yang');
      $foo-&gt;{'bar'} = $obj;
  })-&gt;join();
  print(ref($foo),          &quot;\n&quot;);    # Prints 'Yin'
  print(ref($foo-&gt;{'bar'}), &quot;\n&quot;);    # Prints 'Yang'
  print(ref($bar),          &quot;\n&quot;);    # Also prints 'Yang'
</pre> <h2>NOTES</h2>
<p>threads::shared is designed to disable itself silently if threads are not available. This allows you to write modules and packages that can be used in both threaded and non-threaded applications.</p>
<p>If you want access to threads, you must &quot;use threads&quot; before you &quot;use threads::shared&quot;. threads will emit a warning if you use it after threads::shared.</p> <h2>WARNINGS</h2>
<dl> 
<dt><b>cond_broadcast()</b> called on unlocked variable</dt> 
 
<dt><b>cond_signal()</b> called on unlocked variable</dt> 
<dd>See &quot;cond_signal VARIABLE&quot;, above.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>When &quot;share&quot; is used on arrays, hashes, array refs or hash refs, any data they contain will be lost.</p>

<pre>  my @arr = qw(foo bar baz);
  share(@arr);
  # @arr is now empty (i.e., == ());
  # Create a 'foo' object
  my $foo = { 'data' =&gt; 99 };
  bless($foo, 'foo');
  # Share the object
  share($foo);        # Contents are now wiped out
  print(&quot;ERROR: \$foo is empty\n&quot;)
      if (! exists($foo-&gt;{'data'}));
</pre>
<p>Therefore, populate such variables <b>after</b> declaring them as shared. (Scalar and scalar refs are not affected by this problem.)</p>
<p>Blessing a shared item after it has been nested in another shared item does not propagate the blessing to the shared reference:</p>

<pre>  my $foo = &amp;share({});
  my $bar = &amp;share({});
  $bar-&gt;{foo} = $foo;
  bless($foo, 'baz');   # $foo is now of class 'baz',
                        # but $bar-&gt;{foo} is unblessed.
</pre>
<p>Therefore, you should bless objects before sharing them.</p>
<p>It is often not wise to share an object unless the class itself has been written to support sharing. For example, a shared object's destructor may get called multiple times, once for each thread's scope exit, or may not get called at all if it is embedded inside another shared object. Another issue is that the contents of hash-based objects will be lost due to the above mentioned limitation. See <i>examples/class.pl</i> (in the CPAN distribution of this module) for how to create a class that supports object sharing.</p>
<p>Destructors may not be called on objects if those objects still exist at global destruction time. If the destructors must be called, make sure there are no circular references and that nothing is referencing the objects before the program ends.</p>
<p>Does not support &quot;splice&quot; on arrays. Does not support explicitly changing array lengths via $#array -- use &quot;push&quot; and &quot;pop&quot; instead.</p>
<p>Taking references to the elements of shared arrays and hashes does not autovivify the elements, and neither does slicing a shared array/hash over non-existent indices/keys autovivify the elements.</p>
<p>share() allows you to share($hashref-&gt;{key}) and share($arrayref-&gt;[idx]) without giving any error message. But the &quot;$hashref-&gt;{key}&quot; or &quot;$arrayref-&gt;[idx]&quot; is <b>not</b> shared, causing the error &quot;lock can only be used on shared values&quot; to occur when you attempt to lock($hashref-&gt;{key}) or lock($arrayref-&gt;[idx]) in another thread.</p>
<p>Using refaddr() is unreliable for testing whether or not two shared references are equivalent (e.g., when testing for circular references). Use <b>is_shared()</b>, instead:</p>

<pre>    use threads;
    use threads::shared;
    use Scalar::Util qw(refaddr);
    # If ref is shared, use threads::shared's internal ID.
    # Otherwise, use refaddr().
    my $addr1 = is_shared($ref1) || refaddr($ref1);
    my $addr2 = is_shared($ref2) || refaddr($ref2);
    if ($addr1 == $addr2) {
        # The refs are equivalent
    }
</pre>
<p><b>each()</b> does not work properly on shared references embedded in shared structures. For example:</p>

<pre>    my %foo :shared;
    $foo{'bar'} = shared_clone({'a'=&gt;'x', 'b'=&gt;'y', 'c'=&gt;'z'});
    while (my ($key, $val) = each(%{$foo{'bar'}})) {
        ...
    }
</pre>
<p>Either of the following will work instead:</p>

<pre>    my $ref = $foo{'bar'};
    while (my ($key, $val) = each(%{$ref})) {
        ...
    }
    foreach my $key (keys(%{$foo{'bar'}})) {
        my $val = $foo{'bar'}{$key};
        ...
    }
</pre>
<p>This module supports dual-valued variables created using dualvar() from Scalar::Util. However, while $! acts like a dualvar, it is implemented as a tied SV. To propagate its value, use the follow construct, if needed:</p>

<pre>    my $errno :shared = dualvar($!,$!);
</pre>
<p>View existing bug reports at, and submit any new bugs, problems, patches, etc. to: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=threads-shared&gt;</p> <h2>SEE ALSO</h2>
<p>threads::shared on MetaCPAN: &lt;https://metacpan.org/release/threads-shared&gt;</p>
<p>Code repository for CPAN distribution: &lt;https://github.com/Dual-Life/threads-shared&gt;</p>
<p>threads, perlthrtut</p>
<p>&lt;http://www.perl.com/pub/a/2002/06/11/threads.html&gt; and &lt;http://www.perl.com/pub/a/2002/09/04/threads.html&gt;</p>
<p>Perl threads mailing list: &lt;http://lists.perl.org/list/ithreads.html&gt;</p>
<p>Sample code in the <i>examples</i> directory of this distribution on CPAN.</p> <h2>AUTHOR</h2>
<p>Artur Bergman &lt;sky AT crucially DOT net&gt;</p>
<p>Documentation borrowed from the old Thread.pm.</p>
<p>CPAN version produced by Jerry D. Hedden &lt;jdhedden AT cpan DOT org&gt;.</p> <h2>LICENSE</h2>
<p>threads::shared is released under the same license as Perl.</p>
