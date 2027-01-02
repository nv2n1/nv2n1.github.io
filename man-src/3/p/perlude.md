---
title: "Perlude(3)"
name: "perlude"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlude/"
description: "If you're used to a unix shell, Windows Powershell or any language coming with the notion of streams, perl could be frustrating as functions like map and grep only works with arrays."
---

<p>If you're used to a unix shell, Windows Powershell or any language coming with the notion of streams, perl could be frustrating as functions like map and grep only works with arrays.</p><p>The goodness of it is that "|" is an on demand operator that can easily compose actions on potentially very large amount of data in a very memory and you can control the amount of consummed data in a friendly way.</p><p>Perlude gives a better "|" to Perl: as it works on scalars which can be both strings (like unix shell), numbers or references (like powershell).</p><p>In Perlude::Tutorial i show examples</p><p>The big difference is there is no "|" operator, so the generator is used as function parameter instead of lhs of the pipe (still, the ease of composition remains). So the perlude notation of</p><pre><code>    seq 1000 | sed 5q</code></pre><p>is</p><pre><code>    take 5, range 1, 1000</code></pre><p>this code returns a new iterator you want to consume, maybe to fold it in a array, maybe to act on each lastly generated element with the keyword "now" (as "now, compute things you learnt to compute").</p><pre><code>    my @five = fold take 5, range 1, 1000;
    map {say} take 5, range 1, 1000;</code></pre><p>a classical, memory aggressive, Perl code would be</p><pre><code>    map {say} (1..1000)[0..4]</code></pre><p>Note that</p><pre><code>    map {say} (1..4)[0..1000]</code></pre><p>is an error when</p><pre><code>    now {say} take 1000, range 1,4</code></pre><p>Perlude stole some keywords from the Haskell Prelude (mainly) to make iterators easy to combine and consume.</p><pre><code>    map say, grep /foo/, &lt;STDIN&gt;;</code></pre><p>Perlude provides "streamed" counterpart where a stream is a set (whole or partial) of results an iterator can return.</p><pre><code>    now {say} filter {/foo/} lines \*STDIN;</code></pre><p>Now we'll define the concepts under Perlude. the functions provided are in the next section.</p><h3>an iterator</h3><p>is a function reference that can produce a list of at least one element at each calls. an exhausted iterator returns an empty list.</p><p>Counter is a basic example of iterator</p><pre><code>    my $counter = sub {
        state $x = 0;
        $x++
    };</code></pre><p>If you use Perl before 5.10, you can write</p><pre><code>    my $counter = do {
        my $x = 0;
        sub {$x++}
    };</code></pre><p>(see "Persistent variables with closures") in the "perldoc perlsub".</p><h3>an iteration</h3><p>one call of an iterator</p><pre><code>    print $counter-&gt;();</code></pre><h3>a stream</h3><p>the list of all elements an iterator can produce (it may be infinite).</p><p>the five first elements of the stream of $counter (if it wasn't previously used) is</p><pre><code>    my @top5 = map $counter-&gt;(), 1..5;</code></pre><p>the perlude counterpart is</p><pre><code>    my @top5 = fold take 5, $counter;</code></pre><h3>a generator</h3><p>is a function that returns an iterator.</p><pre><code>    sub counter ($) {
        my $x = $_[0];
        # iterator starts here
        sub { $x++ }
    }
    my $iterator = counter 1;
    print $iterator-&gt;();</code></pre><h3>a filter</h3><p>is a function that take an iterator as argument and returns an iterator, applying a behavior to the elements of the stream.</p><p>such behavior can be removing or adding elements of the stream, exhaust it or applying a function in the elements of it.</p><p>some filters are Perlude counterparts of the perl "map" and "grep", other can control the way the stream is consumed (think of them as unix shell filters).</p><h3>a consumer</h3><p>filters are about combining things nothing is computed as long as you don't use the stream. consumers actually starts to stream (iterate on) them (think python3 "list()" or the perl6 &amp;eager).</p><h2>to sumarize</h2>
<p>A stream is a list finished by an empty list (which makes sense if you come from a functional language).</p>

<pre>        (2,4,6,8,10,())
</pre>
<p>A an iterator is a function that can return the elements of an iterator one by one. A generator is a function that returns the iterator</p>

<pre>        sub from_to { # the generator
                my ( $from, $to ) = @_;
                sub { # the iterator
                        return () if $from &gt; $to;
                        my $r = $from;
                        $from+=2;
                        return $r
                }
        }
</pre>
<p>note that perlude authors are used to implicit notations so we're used to write more like</p>

<pre>        sub {
                return if $from &gt; $to;
                (my $r, $from) = ( $from, $from + 2 );
                $r;
        }
</pre>
<p>(see the code of the &amp;lines generator)</p> <h2>Examples</h2>
<p>find the first five zsh users</p>

<pre>    my @top5 =
        fold
        take 5,
        filter {/zsh$/}
        lines &quot;/etc/passwd&quot;;
</pre>
<p>A math example: every elements of fibo below 1000 (1 element a time in memory)</p>

<pre>    use Perlude;
    use strict;
    use warnings;
    sub fibo {
        my @seed = @_;
        sub {
            push @seed, $seed[0] + $seed[1];
            shift @seed
        }
    }
    now {say} takeWhile { $_ &lt; 1000 } fibo 1,1;
</pre>
<p>Used to shell? the Perlude version of</p>

<pre>    yes &quot;happy birthday&quot; | sed 5q
</pre>
<p>is</p>

<pre>    sub yes ($msg) { sub { $msg } }
    now {say} take 5, yes &quot;happy birthday&quot;
</pre>
<p>A sysop example: throw your shellscripts away</p>

<pre>    use Perlude;
    use strictures;
    use 5.10.0;
    # iterator on a glob matches stolen from Perlude::Sh module
    sub ls {
        my $glob = glob shift;
        my $match;
        sub {
            return $match while $match = &lt;$glob&gt;;
            ();
        }
    }
    # show every txt files in /tmp
    now {say} ls &quot;/tmp/*txt
    # remove empty files from tmp
    now { unlink if -f &amp;&amp; ! -s } ls &quot;/tmp/*&quot;
    # something more reusable/readable ?
    sub is_empty_file { -f &amp;&amp; ! -s }
    sub empty_files_of { filter {is_empty_file} shift }
    sub rm { now {unlink} shift }
    rm empty_files_of ls &quot;/tmp/*./txt&quot;;
</pre> <h2>Function composition</h2>
<p>When relevant, i used the Haskell Prelude documentation descriptions and examples. for example, the take documentation comes from &lt;http://hackage.haskell.org/packages/archive/base/latest/doc/html/Prelude.html#v:take&gt;.</p> <h2>Functions</h2> <h3>generators</h3>
<p><i>range </i><i>$begin</i><i>, [ </i><i>$end</i><i>, [ </i><i>$step</i><i> ] ]</i></p>
<p>A range of numbers from $begin to $end (infinity if $end isn't set) $step by $step.</p>

<pre>    range 5     # from 5 to infinity
    range 5,9   # 5, 6, 7, 8, 9
    range 5,9,2 # 5, 7, 9
</pre>
<p><i>cycle </i><i>@set</i><i></i></p>
<p>infinitly loop on a set of values</p>

<pre>    cycle 1,4,7
    # 1,4,7,1,4,7,1,4,7,1,4,7,1,4,7,...
</pre>
<p><i>records </i><i>$ref</i><i></i></p>
<p>given any kind of ref that implements the &quot;&lt;&gt;&quot; iterator, returns a Perlude compliant iterator.</p>

<pre>    now {print if /data/} records do {
        open my $fh,&quot;foo&quot;;
        $fh;
    };
</pre>
<p><i>as_open</i></p>
<p>just easier (yet safer?) to use wrapper on the sub described in &quot;perldoc -f open&quot; (also &quot;open&quot; in perlfunc).</p>
<p>the goal is to have an wrapper on open does a coercion (just return @_ if nothing to do). so</p>
<ul> <li>don't carre about prototype (so you can call it with an array, not only a list)</li> <li>return a FILEHANDLE instead of having a side effect on the first variable</li> <li>just return a FILEHANDLE passed as argument (so it's a coercion from @_ to an open handler).  <pre>    open FILEHANDLE
    open EXPR
    open MODE,EXPR
    open MODE,EXPR,LIST
    open MODE,EXPR,REF
    </pre> </li>
</ul>
<p><i>lines </i><i>@openargs</i><i></i></p>
<p>if $openargs[0] is a string, &amp;open @openargs (nothing done there if it's already a file handler).</p>
<p>return an iterator that chomp the records of the open file.</p>
<p>so</p>

<pre>    now {say} lines &quot;/etc/passwd&quot;
</pre>
<p>can be written like</p>

<pre>    now {say} apply { chomp; $_ } do {
        open my $fh, &quot;/etc/passwd&quot;;
        sub {
            return unless defined my $line = &lt;$fh&gt;;
            chomp $line;
            $line;
        }
    }
</pre> <h3>filters</h3>
<p>filters are composition functions that take a stream and returns a modified stream.</p>
<p><i>filter </i><i>$xs</i><i></i></p>
<p>the Perlude counterpart of &quot;grep&quot;.</p>

<pre>    sub odds () { filter { $_ % 2 } shift }
</pre>
<p><i>apply</i></p>
<p>the Perlude counterpart of &quot;map&quot;.</p>

<pre>    sub double { apply {$_*2} shift }
</pre>
<p><i>take </i><i>$n</i><i>, </i><i>$xs</i><i></i></p>
<p>take $n, applied to a list $xs, returns the prefix of $xs of length $n, or $xs itself if $n &gt; length $xs:</p>

<pre>    sub top10 { take 10, shift }
    take 5, range 1, 10
    # 1, 2, 3, 4, 5, ()
    take 5, range 1, 3
    # 1, 2, 3, ()
</pre>
<p><i>takeWhile </i><i>$predicate</i><i>, </i><i>$xs</i><i></i></p>
<p>takeWhile, applied to a predicate $p and a list $xs, returns the longest prefix (possibly empty) of $xs of elements that satisfy $p</p>

<pre>    takeWhile { 10 &gt; ($_*2) } range 1,5
    # 1, 2, 3, 4
</pre>
<p><i>drop </i><i>$n</i><i>, </i><i>$xs</i><i></i></p>
<p>drop $n $xs returns the suffix of $xs after the first $n elements, or () if $n &gt; length $xs:</p>

<pre>    drop 3, range 1,5
    # 4 , 5
    drop 3, range 1,2
    # ()
</pre>
<p><i>dropWhile </i><i>$predicate</i><i>, </i><i>$xs</i><i></i></p>
<p>dropWhile $predicate, $xs returns the suffix remaining after dropWhile $predicate, $xs</p>

<pre>     dropWhile { $_ &lt; 3 } unfold [1,2,3,4,5,1,2,3] # [3,4,5,1,2,3]
     dropWhile { $_ &lt; 9 } unfold [1,2,3]           # []
     dropWhile { $_ &lt; 0 } unfold [1,2,3]           # [1,2,3]
</pre> <h3>misc</h3>
<p><i>unfold </i><i>$array</i><i></i></p>
<p>unfold returns an iterator on the $array ref so that every Perlude goodies can be applied. there is no side effect on the referenced array.</p>

<pre>    my @lower = fold takeWhile {/data/} unfold $abstract
</pre>
<p>see also fold</p>
<p><i>pairs </i><i>$hash</i><i></i></p>
<p>returns an iterator on the pairs of $hash stored in a 2 items array ref.</p>

<pre>    now {
        my ( $k, $v ) = @$_;
        say &quot;$k : $v&quot;;
    } pairs {qw&lt; a A b B &gt;};
</pre>
<p>aims to be equivalent to</p>

<pre>    my $hash = {qw&lt; a A b B &gt;};
    while ( my ( $k, $v ) = each %$hash ) {
        say &quot;$k : $v&quot;;
    }
</pre>
<p>except that:</p>
<ul> <li>pairs can use an anonymous hash</li> <li>can be used in streams</li> <li>i hate the while syntax</li>
</ul> <h3>consumers</h3>
<p><i>now {actions} </i><i>$xs</i><i></i></p>
<p>read the $xs stream and execute the {actions} block with the returned element as $_ until the $xs stream exhausts. it also returns the last transformed element so that it can be used to foldl.</p>
<p>(compare it to perl6 &quot;eager&quot; or haskell foldl)</p>
<p><i>fold </i><i>$xs</i><i></i></p>
<p>returns the array of all the elements computed by $xs</p>

<pre>    say join ',',      take 5, sub { state $x=-2; $x+=2 } # CODE(0x180bad8)
    say join ',', fold take 5, sub { state $x=-2; $x+=2 } # 0,2,4,6,8
</pre>
<p>see also unfold</p>
<p><i>nth </i><i>$xs</i><i></i></p>
<p>returns the nth element of a stream</p>

<pre>    say fold nth 5, sub { state $x=1; $x++ }
    # 5
</pre>
<p><i>chunksOf</i></p>
<p>non destructive splice alike (maybe best named as &quot;traverse&quot;? haskell name?). you can traverse an array by a group of copies of elements</p>

<pre>    say &quot;@$_&quot; for fold chunksOf 3, ['a'..'f'];
    # a b c
    # d e f
</pre> <h3>Composers</h3>
<p><i>concat </i><i>@streams</i><i></i></p>
<p>concat takes a list of streams and returns them as a unique one:</p>

<pre>    concat map { unfold [split //] } split /\s*/;
</pre>
<p>streams every chars of the words of the text</p>
<p><i>concatC </i><i>$stream_of_streams</i><i></i></p>
<p>takes a stream of streams $stream_of_streams and expose them as a single one. A stream of streams is a steam that returns streams.</p>

<pre>    concatC { take 3, range $_ } lines $fh
</pre>
<p>take 3 elements from the range started by the values of $fh, so if $fh contains (5,10), the stream is (5,6,7,10,11,12)</p>
<p><i>concatM </i><i>$apply</i><i>, </i><i>$stream</i><i></i></p>
<p>applying $apply on each iterations of $stream must return a new stream. concatM expose them as a single stream.</p>

<pre>    # ls is a generator for a glob
    sub cat { concatM {lines} ls shift }
    cat &quot;/tmp/*.conf&quot;
</pre> <h2>Perlude companions</h2>
<p>some modules comes with generators so they are perfect Perlude companions (send me an example if yours does too).</p> <h2>&quot;Path::Iterator::Rule&quot;</h2>
<pre>    use aliased qw(Path::Iterator::Rule find);
    now {print}
        take 3,
        find-&gt;new
        -&gt; file
        -&gt; size('&gt;1k')
        -&gt; and( sub { -r } )
        -&gt; iter(qw( /tmp ));
</pre>
<p>you can use &quot;filter&quot; instead of &quot;and&quot;:</p>

<pre>    now {print}
        take 3,
        filter {-r}
        find-&gt;new
        -&gt; file
        -&gt; size('&gt;1k')
        -&gt; iter(qw( /tmp ));
</pre> <h2>&quot;Path::Tiny&quot;</h2>
<pre>    use Path::Tiny;
    now {print} take 3, path(&quot;/etc&quot;)-&gt;iterator;  
    now {print}
        take 3,
        apply {chomp;$_}
        records path(&quot;/etc/passwd&quot;)-&gt;openr_utf8( {qw( locked 1 )});
</pre> <h2>&quot;curry&quot;</h2>
<p>a very friendly way to write iterators. i rewrote the example from the &quot;TAP::Parser&quot; doc:</p>

<pre>    use TAP::Parser;
     
    my $parser = TAP::Parser-&gt;new( { tap =&gt; $output } );
     
    while ( my $result = $parser-&gt;next ) {
        print $result-&gt;as_string;
    }
</pre>
<p>with Perlude</p>

<pre>    now {print $_-&gt;as_string.&quot;\n&quot;} do {
        my $parser =
            TAP::Parser
            -&gt; new( { tap =&gt; path(&quot;/tmp/x&quot;)-&gt;slurp });
        sub { $parser-&gt;next // () }
    }
</pre>
<p>with Perlude and curry</p>

<pre>    now {defined and print $_-&gt;as_string.&quot;\n&quot;}
        TAP::Parser
        -&gt; new( { tap =&gt; path(&quot;/tmp/x&quot;)-&gt;slurp })
        -&gt; curry::next;
</pre> <h2>TODO / CONTRIBUTONS</h2>
<p>feedbacks and contributions are very welcome</p>

<pre>    http://github.com/eiro/p5-perlude
</pre>
<ul> <li>Improve general quality: doc, have a look on &lt;http://cpants.cpanauthors.org/dist/perlude&gt;, &lt;https://metacpan.org/pod/Devel::Cover&gt;.</li> <li>Explore test suite to know what isn't well tested. find bugs :)  <pre>    * see range implementation # what if step 0 ? 
    * pairs must support streams and array
    * provide an alternative to takeWhile to return the combo breaker
    * explore AST manipulations for further optimizations
    </pre> </li> <li>deprecate open_file and lines (or/and find a companion) as it is out of the scope of Perlude and open_file seems scary (anything to avoid the &quot;open&quot; prototype?).</li> <li>reboot &quot;Perl::builtins&quot; <p>remove the hardcoded &quot;f&quot; namespace and use &quot;use aliased&quot; instead.</p> </li> <li>ask for BooK and Dolmen if they mind to remove &quot;Perlude::Lazy&quot; as no one seems to use it anymore.</li> <li>&quot;Perlude::XS&quot; anyone ?</li> <li>Something to revert the callback mechanism: how to provide a generic syntax to use Anyevent driven streams or &quot;callback to closures&quot; (for example: Net::LDAP callback to treat entries onfly)</li> <li>provide streamers for common sources CSV, LDAP, DBI (see &quot;p5-csv-stream&quot;)</li>
</ul> <h2>KNOWN BUGS</h2>
<p>not anymore, if you find one, please email bug-Perlude [at] rt.cpan.org.</p> <h2>AUTHORS</h2>
<ul> <li>Philippe Bruhat (BooK)</li> <li>Marc Chantreux (eiro)</li> <li>Olivier Mengué (dolmen)</li>
</ul> <h2>CONTRIBUTORS</h2>
<p>Burak Gürsoy (cpanization)</p> <h2>ACKNOWLEDGMENTS</h2>
<ul> <li>Thanks to Nicolas Pouillard and Valentin (#haskell-fr), i leanrt a lot about streams, laziness, lists and so on. Lazyness.pm was my first attempt.</li> <li>The name &quot;Perlude&quot; is an idea from Germain Maurice, the amazing sysop of http://linkfluence.com back to early 2010.</li> <li>Former versions of Perlude used undef as stream terminator. After my talk at the French Perl Workshop 2011, dolmen suggested to use () as stream terminator, which makes sense not only because undef is a value but also because () is the perfect semantic to end a stream. So Book, Dolmen and myself rewrote the entire module from scratch in the hall of the hotel with a bottle of chartreuse and Cognominal. <p>We also tried some experiments about real laziness, memoization and so on. it becomes clear now that this is hell to implement correctly: use perl6 instead :)</p> <p>I was drunk and and misspelled Perlude as &quot;Perl dude&quot; so Cognominal collected some quotes of &quot;The Big Lebowski&quot; and we called ourselves &quot;the Perl Dudes&quot;. This is way my best remember of peer programming and one of the best moment i shared with my friends mongueurs.</p> </li>
</ul>
