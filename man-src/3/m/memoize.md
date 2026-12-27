---
title: "Memoize(3)"
name: "memoize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memoize/"
description: "Memoize – Make functions faster by trading space for time"
---

<p>Memoize – Make functions faster by trading space for time</p> <h2>SYNOPSIS</h2>
<pre><code>        use Memoize;
        memoize('slow_function');
        slow_function(arguments);    # Is faster than it was before</code></pre><p>This is normally all you need to know. However, many options are available:</p><pre><code>        memoize(function, options...);</code></pre><p>Options include:</p><pre><code>        NORMALIZER =&gt; function
        INSTALL =&gt; new_name
        SCALAR_CACHE =&gt; 'MEMORY'
        SCALAR_CACHE =&gt; ['HASH', \%cache_hash ]
        SCALAR_CACHE =&gt; 'FAULT'
        SCALAR_CACHE =&gt; 'MERGE'
        LIST_CACHE =&gt; 'MEMORY'
        LIST_CACHE =&gt; ['HASH', \%cache_hash ]
        LIST_CACHE =&gt; 'FAULT'
        LIST_CACHE =&gt; 'MERGE'</code></pre><h2>DESCRIPTION</h2>
<p><i>Memoizing</i> a function makes it faster by trading space for time. It does this by caching the return values of the function in a table. If you call the function again with the same arguments, &quot;memoize&quot; jumps in and gives you the value out of the table, instead of letting the function compute the value all over again.</p> <h2>EXAMPLE</h2>
<p>Here is an extreme example. Consider the Fibonacci sequence, defined by the following function:</p>

<pre>        # Compute Fibonacci numbers
        sub fib {
          my $n = shift;
          return $n if $n &lt; 2;
          fib($n-1) + fib($n-2);
        }
</pre>
<p>This function is very slow. Why? To compute fib(14), it first wants to compute fib(13) and fib(12), and add the results. But to compute fib(13), it first has to compute fib(12) and fib(11), and then it comes back and computes fib(12) all over again even though the answer is the same. And both of the times that it wants to compute fib(12), it has to compute fib(11) from scratch, and then it has to do it again each time it wants to compute fib(13). This function does so much recomputing of old results that it takes a really long time to run---fib(14) makes 1,200 extra recursive calls to itself, to compute and recompute things that it already computed.</p>
<p>This function is a good candidate for memoization. If you memoize the &quot;fib&quot; function above, it will compute fib(14) exactly once, the first time it needs to, and then save the result in a table. Then if you ask for fib(14) again, it gives you the result out of the table. While computing fib(14), instead of computing fib(12) twice, it does it once; the second time it needs the value it gets it from the table. It doesn't compute fib(11) four times; it computes it once, getting it from the table the next three times. Instead of making 1,200 recursive calls to &quot;fib&quot;, it makes 15. This makes the function about 150 times faster.</p>
<p>You could do the memoization yourself, by rewriting the function, like this:</p>

<pre>        # Compute Fibonacci numbers, memoized version
        { my @fib;
          sub fib {
            my $n = shift;
            return $fib[$n] if defined $fib[$n];
            return $fib[$n] = $n if $n &lt; 2;
            $fib[$n] = fib($n-1) + fib($n-2);
          }
        }
</pre>
<p>Or you could use this module, like this:</p>

<pre>        use Memoize;
        memoize('fib');
        # Rest of the fib function just like the original version.
</pre>
<p>This makes it easy to turn memoizing on and off.</p>
<p>Here's an even simpler example: I wrote a simple ray tracer; the program would look in a certain direction, figure out what it was looking at, and then convert the &quot;color&quot; value (typically a string like &quot;red&quot;) of that object to a red, green, and blue pixel value, like this:</p>

<pre>    for ($direction = 0; $direction &lt; 300; $direction++) {
      # Figure out which object is in direction $direction
      $color = $object-&gt;{color};
      ($r, $g, $b) = @{&amp;ColorToRGB($color)};
      ...
    }
</pre>
<p>Since there are relatively few objects in a picture, there are only a few colors, which get looked up over and over again. Memoizing &quot;ColorToRGB&quot; sped up the program by several percent.</p> <h2>DETAILS</h2>
<p>This module exports exactly one function, &quot;memoize&quot;. The rest of the functions in this package are None of Your Business.</p>
<p>You should say</p>

<pre>        memoize(function)
</pre>
<p>where &quot;function&quot; is the name of the function you want to memoize, or a reference to it. &quot;memoize&quot; returns a reference to the new, memoized version of the function, or &quot;undef&quot; on a non-fatal error. At present, there are no non-fatal errors, but there might be some in the future.</p>
<p>If &quot;function&quot; was the name of a function, then &quot;memoize&quot; hides the old version and installs the new memoized version under the old name, so that &amp;function(...) actually invokes the memoized version.</p> <h2>OPTIONS</h2>
<p>There are some optional options you can pass to &quot;memoize&quot; to change the way it behaves a little. To supply options, invoke &quot;memoize&quot; like this:</p>

<pre>        memoize(function, NORMALIZER =&gt; function,
                          INSTALL =&gt; newname,
                          SCALAR_CACHE =&gt; option,
                          LIST_CACHE =&gt; option
                         );
</pre>
<p>Each of these options is optional; you can include some, all, or none of them.</p> <h3>INSTALL</h3>
<p>If you supply a function name with &quot;INSTALL&quot;, memoize will install the new, memoized version of the function under the name you give. For example,</p>

<pre>        memoize('fib', INSTALL =&gt; 'fastfib')
</pre>
<p>installs the memoized version of &quot;fib&quot; as &quot;fastfib&quot;; without the &quot;INSTALL&quot; option it would have replaced the old &quot;fib&quot; with the memoized version.</p>
<p>To prevent &quot;memoize&quot; from installing the memoized version anywhere, use &quot;INSTALL =&gt; undef&quot;.</p> <h3>NORMALIZER</h3>
<p>Suppose your function looks like this:</p>

<pre>        # Typical call: f('aha!', A =&gt; 11, B =&gt; 12);
        sub f {
          my $a = shift;
          my %hash = @_;
          $hash{B} ||= 2;  # B defaults to 2
          $hash{C} ||= 7;  # C defaults to 7
          # Do something with $a, %hash
        }
</pre>
<p>Now, the following calls to your function are all completely equivalent:</p>

<pre>        f(OUCH);
        f(OUCH, B =&gt; 2);
        f(OUCH, C =&gt; 7);
        f(OUCH, B =&gt; 2, C =&gt; 7);
        f(OUCH, C =&gt; 7, B =&gt; 2);
        (etc.)
</pre>
<p>However, unless you tell &quot;Memoize&quot; that these calls are equivalent, it will not know that, and it will compute the values for these invocations of your function separately, and store them separately.</p>
<p>To prevent this, supply a &quot;NORMALIZER&quot; function that turns the program arguments into a string in a way that equivalent arguments turn into the same string. A &quot;NORMALIZER&quot; function for &quot;f&quot; above might look like this:</p>

<pre>        sub normalize_f {
          my $a = shift;
          my %hash = @_;
          $hash{B} ||= 2;
          $hash{C} ||= 7;
          join(',', $a, map ($_ =&gt; $hash{$_}) sort keys %hash);
        }
</pre>
<p>Each of the argument lists above comes out of the &quot;normalize_f&quot; function looking exactly the same, like this:</p>

<pre>        OUCH,B,2,C,7
</pre>
<p>You would tell &quot;Memoize&quot; to use this normalizer this way:</p>

<pre>        memoize('f', NORMALIZER =&gt; 'normalize_f');
</pre>
<p>&quot;memoize&quot; knows that if the normalized version of the arguments is the same for two argument lists, then it can safely look up the value that it computed for one argument list and return it as the result of calling the function with the other argument list, even if the argument lists look different.</p>
<p>The default normalizer just concatenates the arguments with character 28 in between. (In ASCII, this is called FS or control-\.) This always works correctly for functions with only one string argument, and also when the arguments never contain character 28. However, it can confuse certain argument lists:</p>

<pre>        normalizer(&quot;a\034&quot;, &quot;b&quot;)
        normalizer(&quot;a&quot;, &quot;\034b&quot;)
        normalizer(&quot;a\034\034b&quot;)
</pre>
<p>for example.</p>
<p>Since hash keys are strings, the default normalizer will not distinguish between &quot;undef&quot; and the empty string. It also won't work when the function's arguments are references. For example, consider a function &quot;g&quot; which gets two arguments: A number, and a reference to an array of numbers:</p>

<pre>        g(13, [1,2,3,4,5,6,7]);
</pre>
<p>The default normalizer will turn this into something like &quot;13\034ARRAY(0x436c1f)&quot;. That would be all right, except that a subsequent array of numbers might be stored at a different location even though it contains the same data. If this happens, &quot;Memoize&quot; will think that the arguments are different, even though they are equivalent. In this case, a normalizer like this is appropriate:</p>

<pre>        sub normalize { join ' ', $_[0], @{$_[1]} }
</pre>
<p>For the example above, this produces the key &quot;13 1 2 3 4 5 6 7&quot;.</p>
<p>Another use for normalizers is when the function depends on data other than those in its arguments. Suppose you have a function which returns a value which depends on the current hour of the day:</p>

<pre>        sub on_duty {
          my ($problem_type) = @_;
          my $hour = (localtime)[2];
          open my $fh, &quot;$DIR/$problem_type&quot; or die...;
          my $line;
          while ($hour-- &gt; 0)
            $line = &lt;$fh&gt;;
          } 
          return $line;
        }
</pre>
<p>At 10:23, this function generates the 10th line of a data file; at 3:45 PM it generates the 15th line instead. By default, &quot;Memoize&quot; will only see the $problem_type argument. To fix this, include the current hour in the normalizer:</p>

<pre>        sub normalize { join ' ', (localtime)[2], @_ }
</pre>
<p>The calling context of the function (scalar or list context) is propagated to the normalizer. This means that if the memoized function will treat its arguments differently in list context than it would in scalar context, you can have the normalizer function select its behavior based on the results of &quot;wantarray&quot;. Even if called in a list context, a normalizer should still return a single string.</p> <h3>&quot;SCALAR_CACHE&quot;, &quot;LIST_CACHE&quot;</h3>
<p>Normally, &quot;Memoize&quot; caches your function's return values into an ordinary Perl hash variable. However, you might like to have the values cached on the disk, so that they persist from one run of your program to the next, or you might like to associate some other interesting semantics with the cached values.</p>
<p>There's a slight complication under the hood of &quot;Memoize&quot;: There are actually <i>two</i> caches, one for scalar values and one for list values. When your function is called in scalar context, its return value is cached in one hash, and when your function is called in list context, its value is cached in the other hash. You can control the caching behavior of both contexts independently with these options.</p>
<p>The argument to &quot;LIST_CACHE&quot; or &quot;SCALAR_CACHE&quot; must either be one of the following four strings:</p>

<pre>        MEMORY
        FAULT
        MERGE
        HASH
</pre>
<p>or else it must be a reference to an array whose first element is one of these four strings, such as &quot;[HASH, arguments...]&quot;.</p>
<dl> 
<dt>&quot;MEMORY&quot;</dt> 
<dd>&quot;MEMORY&quot; means that return values from the function will be cached in an ordinary Perl hash variable. The hash variable will not persist after the program exits. This is the default.</dd> 
<dt>&quot;HASH&quot;</dt> 
<dd>&quot;HASH&quot; allows you to specify that a particular hash that you supply will be used as the cache. You can tie this hash beforehand to give it any behavior you want. <p>A tied hash can have any semantics at all. It is typically tied to an on-disk database, so that cached values are stored in the database and retrieved from it again when needed, and the disk file typically persists after your program has exited. See &quot;perltie&quot; for more complete details about &quot;tie&quot;.</p> <p>A typical example is:</p>  <pre>        use DB_File;
        tie my %cache =&gt; 'DB_File', $filename, O_RDWR|O_CREAT, 0666;
        memoize 'function', SCALAR_CACHE =&gt; [HASH =&gt; \%cache];
    </pre> <p>This has the effect of storing the cache in a &quot;DB_File&quot; database whose name is in $filename. The cache will persist after the program has exited. Next time the program runs, it will find the cache already populated from the previous run of the program. Or you can forcibly populate the cache by constructing a batch program that runs in the background and populates the cache file. Then when you come to run your real program the memoized function will be fast because all its results have been precomputed.</p> <p>Another reason to use &quot;HASH&quot; is to provide your own hash variable. You can then inspect or modify the contents of the hash to gain finer control over the cache management.</p> </dd> 
<dt>&quot;TIE&quot;</dt> 
<dd>This option is no longer supported. It is still documented only to aid in the debugging of old programs that use it. Old programs should be converted to use the &quot;HASH&quot; option instead.  <pre>        memoize ... ['TIE', PACKAGE, ARGS...]
    </pre> <p>is merely a shortcut for</p>  <pre>        require PACKAGE;
        { tie my %cache, PACKAGE, ARGS...;
          memoize ... [HASH =&gt; \%cache];
        }
    </pre> </dd> 
<dt>&quot;FAULT&quot;</dt> 
<dd>&quot;FAULT&quot; means that you never expect to call the function in scalar (or list) context, and that if &quot;Memoize&quot; detects such a call, it should abort the program. The error message is one of  <pre>        `foo' function called in forbidden list context at line ...
        `foo' function called in forbidden scalar context at line ...
    </pre> </dd> 
<dt>&quot;MERGE&quot;</dt> 
<dd>&quot;MERGE&quot; normally means that the memoized function does not distinguish between list and scalar context, and that return values in both contexts should be stored together. Both &quot;LIST_CACHE =&gt; MERGE&quot; and &quot;SCALAR_CACHE =&gt; MERGE&quot; mean the same thing. <p>Consider this function:</p>  <pre>        sub complicated {
          # ... time-consuming calculation of $result
          return $result;
        }
    </pre> <p>The &quot;complicated&quot; function will return the same numeric $result regardless of whether it is called in list or in scalar context.</p> <p>Normally, the following code will result in two calls to &quot;complicated&quot;, even if &quot;complicated&quot; is memoized:</p>  <pre>    $x = complicated(142);
    ($y) = complicated(142);
    $z = complicated(142);
    </pre> <p>The first call will cache the result, say 37, in the scalar cache; the second will cache the list &quot;(37)&quot; in the list cache. The third call doesn't call the real &quot;complicated&quot; function; it gets the value 37 from the scalar cache.</p> <p>Obviously, the second call to &quot;complicated&quot; is a waste of time, and storing its return value is a waste of space. Specifying &quot;LIST_CACHE =&gt; MERGE&quot; will make &quot;memoize&quot; use the same cache for scalar and list context return values, so that the second call uses the scalar cache that was populated by the first call. &quot;complicated&quot; ends up being called only once, and both subsequent calls return 37 from the cache, regardless of the calling context.</p> </dd>
</dl>
<p><i>List values in scalar context</i></p>
<p>Consider this function:</p>

<pre>    sub iota { return reverse (1..$_[0]) }
</pre>
<p>This function normally returns a list. Suppose you memoize it and merge the caches:</p>

<pre>    memoize 'iota', SCALAR_CACHE =&gt; 'MERGE';
    @i7 = iota(7);
    $i7 = iota(7);
</pre>
<p>Here the first call caches the list (1,2,3,4,5,6,7). The second call does not really make sense. &quot;Memoize&quot; cannot guess what behavior &quot;iota&quot; should have in scalar context without actually calling it in scalar context. Normally &quot;Memoize&quot; <i>would</i> call &quot;iota&quot; in scalar context and cache the result, but the &quot;SCALAR_CACHE =&gt; 'MERGE'&quot; option says not to do that, but to use the cache list-context value instead. But it cannot return a list of seven elements in a scalar context. In this case $i7 will receive the <b>first element</b> of the cached list value, namely 7.</p>
<p><i>Merged disk caches</i></p>
<p>Another use for &quot;MERGE&quot; is when you want both kinds of return values stored in the same disk file; this saves you from having to deal with two disk files instead of one. You can use a normalizer function to keep the two sets of return values separate. For example:</p>

<pre>        local $MLDBM::UseDB = 'DB_File';
        tie my %cache =&gt; 'MLDBM', $filename, ...;
        memoize 'myfunc',
          NORMALIZER =&gt; 'n',
          SCALAR_CACHE =&gt; [HASH =&gt; \%cache],
          LIST_CACHE =&gt; 'MERGE',
        ;
        sub n {
          my $context = wantarray() ? 'L' : 'S';
          # ... now compute the hash key from the arguments ...
          $hashkey = &quot;$context:$hashkey&quot;;
        }
</pre>
<p>This normalizer function will store scalar context return values in the disk file under keys that begin with &quot;S:&quot;, and list context return values under keys that begin with &quot;L:&quot;.</p> <h2>OTHER FACILITIES</h2> <h3>&quot;unmemoize&quot;</h3>
<p>There's an &quot;unmemoize&quot; function that you can import if you want to. Why would you want to? Here's an example: Suppose you have your cache tied to a DBM file, and you want to make sure that the cache is written out to disk if someone interrupts the program. If the program exits normally, this will happen anyway, but if someone types control-C or something then the program will terminate immediately without synchronizing the database. So what you can do instead is</p>

<pre>    $SIG{INT} = sub { unmemoize 'function' };
</pre>
<p>&quot;unmemoize&quot; accepts a reference to, or the name of a previously memoized function, and undoes whatever it did to provide the memoized version in the first place, including making the name refer to the unmemoized version if appropriate. It returns a reference to the unmemoized version of the function.</p>
<p>If you ask it to unmemoize a function that was never memoized, it croaks.</p> <h3>&quot;flush_cache&quot;</h3>
<p>flush_cache(function) will flush out the caches, discarding <i>all</i> the cached data. The argument may be a function name or a reference to a function. For finer control over when data is discarded or expired, see the documentation for &quot;Memoize::Expire&quot;, included in this package.</p>
<p>Note that if the cache is a tied hash, &quot;flush_cache&quot; will attempt to invoke the &quot;CLEAR&quot; method on the hash. If there is no &quot;CLEAR&quot; method, this will cause a run-time error.</p>
<p>An alternative approach to cache flushing is to use the &quot;HASH&quot; option (see above) to request that &quot;Memoize&quot; use a particular hash variable as its cache. Then you can examine or modify the hash at any time in any way you desire. You may flush the cache by using &quot;%hash = ()&quot;.</p> <h2>CAVEATS</h2>
<p>Memoization is not a cure-all:</p>
<ul> <li>Do not memoize a function whose behavior depends on program state other than its own arguments, such as global variables, the time of day, or file input. These functions will not produce correct results when memoized. For a particularly easy example:  <pre>        sub f {
          time;
        }
    </pre> <p>This function takes no arguments, and as far as &quot;Memoize&quot; is concerned, it always returns the same result. &quot;Memoize&quot; is wrong, of course, and the memoized version of this function will call &quot;time&quot; once to get the current time, and it will return that same time every time you call it after that.</p> </li> <li>Do not memoize a function with side effects.  <pre>        sub f {
          my ($a, $b) = @_;
          my $s = $a + $b;
          print &quot;$a + $b = $s.\n&quot;;
        }
    </pre> <p>This function accepts two arguments, adds them, and prints their sum. Its return value is the number of characters it printed, but you probably didn't care about that. But &quot;Memoize&quot; doesn't understand that. If you memoize this function, you will get the result you expect the first time you ask it to print the sum of 2 and 3, but subsequent calls will return 1 (the return value of &quot;print&quot;) without actually printing anything.</p> </li> <li>Do not memoize a function that returns a data structure that is modified by its caller. <p>Consider these functions: &quot;getusers&quot; returns a list of users somehow, and then &quot;main&quot; throws away the first user on the list and prints the rest:</p>  <pre>        sub main {
          my $userlist = getusers();
          shift @$userlist;
          foreach $u (@$userlist) {
            print &quot;User $u\n&quot;;
          }
        }
        sub getusers {
          my @users;
          # Do something to get a list of users;
          \@users;  # Return reference to list.
        }
    </pre> <p>If you memoize &quot;getusers&quot; here, it will work right exactly once. The reference to the users list will be stored in the memo table. &quot;main&quot; will discard the first element from the referenced list. The next time you invoke &quot;main&quot;, &quot;Memoize&quot; will not call &quot;getusers&quot;; it will just return the same reference to the same list it got last time. But this time the list has already had its head removed; &quot;main&quot; will erroneously remove another element from it. The list will get shorter and shorter every time you call &quot;main&quot;.</p> <p>Similarly, this:</p>  <pre>        $u1 = getusers();    
        $u2 = getusers();    
        pop @$u1;
    </pre> <p>will modify $u2 as well as $u1, because both variables are references to the same array. Had &quot;getusers&quot; not been memoized, $u1 and $u2 would have referred to different arrays.</p> </li> <li>Do not memoize a very simple function. <p>Recently someone mentioned to me that the Memoize module made his program run slower instead of faster. It turned out that he was memoizing the following function:</p>  <pre>    sub square {
      $_[0] * $_[0];
    }
    </pre> <p>I pointed out that &quot;Memoize&quot; uses a hash, and that looking up a number in the hash is necessarily going to take a lot longer than a single multiplication. There really is no way to speed up the &quot;square&quot; function.</p> <p>Memoization is not magical.</p> </li>
</ul> <h2>PERSISTENT CACHE SUPPORT</h2>
<p>You can tie the cache tables to any sort of tied hash that you want to, as long as it supports &quot;TIEHASH&quot;, &quot;FETCH&quot;, &quot;STORE&quot;, and &quot;EXISTS&quot;. For example,</p>

<pre>        tie my %cache =&gt; 'GDBM_File', $filename, O_RDWR|O_CREAT, 0666;
        memoize 'function', SCALAR_CACHE =&gt; [HASH =&gt; \%cache];
</pre>
<p>works just fine. For some storage methods, you need a little glue.</p>
<p>&quot;SDBM_File&quot; doesn't supply an &quot;EXISTS&quot; method, so included in this package is a glue module called &quot;Memoize::SDBM_File&quot; which does provide one. Use this instead of plain &quot;SDBM_File&quot; to store your cache table on disk in an &quot;SDBM_File&quot; database:</p>

<pre>        tie my %cache =&gt; 'Memoize::SDBM_File', $filename, O_RDWR|O_CREAT, 0666;
        memoize 'function', SCALAR_CACHE =&gt; [HASH =&gt; \%cache];
</pre>
<p>&quot;NDBM_File&quot; has the same problem and the same solution. (Use &quot;Memoize::NDBM_File instead of plain NDBM_File.&quot;)</p>
<p>&quot;Storable&quot; isn't a tied hash class at all. You can use it to store a hash to disk and retrieve it again, but you can't modify the hash while it's on the disk. So if you want to store your cache table in a &quot;Storable&quot; database, use &quot;Memoize::Storable&quot;, which puts a hashlike front-end onto &quot;Storable&quot;. The hash table is actually kept in memory, and is loaded from your &quot;Storable&quot; file at the time you memoize the function, and stored back at the time you unmemoize the function (or when your program exits):</p>

<pre>        tie my %cache =&gt; 'Memoize::Storable', $filename;
        memoize 'function', SCALAR_CACHE =&gt; [HASH =&gt; \%cache];
        tie my %cache =&gt; 'Memoize::Storable', $filename, 'nstore';
        memoize 'function', SCALAR_CACHE =&gt; [HASH =&gt; \%cache];
</pre>
<p>Include the &quot;nstore&quot; option to have the &quot;Storable&quot; database written in <i>network order</i>. (See Storable for more details about this.)</p>
<p>The flush_cache() function will raise a run-time error unless the tied package provides a &quot;CLEAR&quot; method.</p> <h2>EXPIRATION SUPPORT</h2>
<p>See Memoize::Expire, which is a plug-in module that adds expiration functionality to Memoize. If you don't like the kinds of policies that Memoize::Expire implements, it is easy to write your own plug-in module to implement whatever policy you desire. Memoize comes with several examples. An expiration manager that implements a LRU policy is available on CPAN as Memoize::ExpireLRU.</p> <h2>BUGS</h2>
<p>The test suite is much better, but always needs improvement.</p>
<p>There is some problem with the way &quot;goto &amp;f&quot; works under threaded Perl, perhaps because of the lexical scoping of @_. This is a bug in Perl, and until it is resolved, memoized functions will see a slightly different caller() and will perform a little more slowly on threaded perls than unthreaded perls.</p>
<p>Some versions of &quot;DB_File&quot; won't let you store data under a key of length 0. That means that if you have a function &quot;f&quot; which you memoized and the cache is in a &quot;DB_File&quot; database, then the value of f() (&quot;f&quot; called with no arguments) will not be memoized. If this is a big problem, you can supply a normalizer function that prepends &quot;x&quot; to every key.</p> <h2>SEE ALSO</h2>
<p>At &lt;https://perl.plover.com/MiniMemoize/&gt; there is an article about memoization and about the internals of Memoize that appeared in The Perl Journal, issue #13.</p>
<p>Mark-Jason Dominus's book <i>Higher-Order Perl</i> (2005, ISBN 1558607013, published by Morgan Kaufmann) discusses memoization (and many other topics) in tremendous detail. It is available on-line for free. For more information, visit &lt;https://hop.perl.plover.com/&gt;.</p> <h2>THANK YOU</h2>
<p>Many thanks to Florian Ragwitz for administration and packaging assistance, to John Tromp for bug reports, to Jonathan Roy for bug reports and suggestions, to Michael Schwern for other bug reports and patches, to Mike Cariaso for helping me to figure out the Right Thing to Do About Expiration, to Joshua Gerth, Joshua Chamas, Jonathan Roy (again), Mark D. Anderson, and Andrew Johnson for more suggestions about expiration, to Brent Powers for the Memoize::ExpireLRU module, to Ariel Scolnicov for delightful messages about the Fibonacci function, to Dion Almaer for thought-provoking suggestions about the default normalizer, to Walt Mankowski and Kurt Starsinic for much help investigating problems under threaded Perl, to Alex Dudkevich for reporting the bug in prototyped functions and for checking my patch, to Tony Bass for many helpful suggestions, to Jonathan Roy (again) for finding a use for unmemoize(), to Philippe Verdret for enlightening discussion of &quot;Hook::PrePostCall&quot;, to Nat Torkington for advice I ignored, to Chris Nandor for portability advice, to Randal Schwartz for suggesting the '&quot;flush_cache&quot; function, and to Jenda Krynicky for being a light in the world.</p>
<p>Special thanks to Jarkko Hietaniemi, the 5.8.0 pumpking, for including this module in the core and for his patient and helpful guidance during the integration process.</p> <h2>AUTHOR</h2>
<p>Mark Jason Dominus</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Mark Jason Dominus.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
