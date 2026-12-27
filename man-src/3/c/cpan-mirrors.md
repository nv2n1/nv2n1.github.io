---
title: "CPAN::Mirrors(3)"
name: "cpan-mirrors"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-mirrors/"
description: "CPAN::Mirrors – Get CPAN mirror information and select a fast one"
---

<p>CPAN::Mirrors – Get CPAN mirror information and select a fast one</p> <h2>SYNOPSIS</h2>
<pre><code>    use CPAN::Mirrors;
    my $mirrors = CPAN::Mirrors-&gt;new( $mirrored_by_file );
    my $seen = {};
    my $best_continent = $mirrors-&gt;find_best_continents( { seen =&gt; $seen } );
    my @mirrors        = $mirrors-&gt;get_mirrors_by_continents( $best_continent );
    my $callback = sub {
        my( $m ) = @_;
        printf "%s = %s\n", $m-&gt;hostname, $m-&gt;rtt
        };
    $mirrors-&gt;get_mirrors_timings( \@mirrors, $seen, $callback, %args );
    @mirrors = sort { $a-&gt;rtt &lt;=&gt; $b-&gt;rtt } @mirrors;
    print "Best mirrors are ", map( { $_-&gt;rtt } @mirrors[0..3] ), "\n";</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>new( LOCAL_FILE_NAME )</dt> 
<dd>Create a new CPAN::Mirrors object from LOCAL_FILE_NAME. This file should look like that in http://www.cpan.org/MIRRORED.BY .</dd> 
<dt><b>continents()</b></dt> 
<dd>Return a list of continents based on those defined in <i>MIRRORED.BY</i>.</dd> 
<dt>countries( [CONTINENTS] )</dt> 
<dd>Return a list of countries based on those defined in <i>MIRRORED.BY</i>. It only returns countries for the continents you specify (as defined in &quot;continents&quot;). If you don't specify any continents, it returns all of the countries listed in <i>MIRRORED.BY</i>.</dd> 
<dt>mirrors( [COUNTRIES] )</dt> 
<dd>Return a list of mirrors based on those defined in <i>MIRRORED.BY</i>. It only returns mirrors for the countries you specify (as defined in &quot;countries&quot;). If you don't specify any countries, it returns all of the mirrors listed in <i>MIRRORED.BY</i>.</dd> 
<dt>get_mirrors_by_countries( [COUNTRIES] )</dt> 
<dd>A more sensible synonym for mirrors.</dd> 
<dt>get_mirrors_by_continents( [CONTINENTS] )</dt> 
<dd>Return a list of mirrors for all of continents you specify. If you don't specify any continents, it returns all of the mirrors. <p>You can specify a single continent or an array reference of continents.</p> </dd> 
<dt>get_countries_by_continents( [CONTINENTS] )</dt> 
<dd>A more sensible synonym for countries.</dd> 
<dt>default_mirror</dt> 
<dd>Returns the default mirror, http://www.cpan.org/ . This mirror uses dynamic DNS to give a close mirror.</dd> 
<dt>best_mirrors</dt> 
<dd>&quot;best_mirrors&quot; checks for the best mirrors based on the list of continents you pass, or, without that, all continents, as defined by &quot;CPAN::Mirrored::By&quot;. It pings each mirror, up to the value of &quot;how_many&quot;. In list context, it returns up to &quot;how_many&quot; mirrors. In scalar context, it returns the single best mirror. <p>Arguments</p>  <pre>    how_many      - the number of mirrors to return. Default: 1
    callback      - a callback for find_best_continents
    verbose       - true or false on all the whining and moaning. Default: false
    continents    - an array ref of the continents to check
    external_ping - if true, use external ping via Net::Ping::External. Default: false
    </pre> <p>If you don't specify the continents, &quot;best_mirrors&quot; calls &quot;find_best_continents&quot; to get the list of continents to check.</p> <p>If you don't have Net::Ping v2.13 or later, needed for timings, this returns the default mirror.</p> <p>&quot;external_ping&quot; should be set and then &quot;Net::Ping::External&quot; needs to be installed, if the local network has a transparent proxy.</p> </dd> 
<dt>get_n_random_mirrors_by_continents( N, [CONTINENTS] )</dt> 
<dd>Returns up to N random mirrors for the specified continents. Specify the continents as an array reference.</dd> 
<dt>get_mirrors_timings( MIRROR_LIST, SEEN, CALLBACK, %ARGS );</dt> 
<dd>Pings the listed mirrors and returns a list of mirrors sorted in ascending ping times. <p>&quot;MIRROR_LIST&quot; is an anonymous array of &quot;CPAN::Mirrored::By&quot; objects to ping.</p> <p>The optional argument &quot;SEEN&quot; is a hash reference used to track the mirrors you've already pinged.</p> <p>The optional argument &quot;CALLBACK&quot; is a subroutine reference to call after each ping. It gets the &quot;CPAN::Mirrored::By&quot; object after each ping.</p> </dd> 
<dt>find_best_continents( HASH_REF );</dt> 
<dd>&quot;find_best_continents&quot; goes through each continent and pings &quot;N&quot; random mirrors on that continent. It then orders the continents by ascending median ping time. In list context, it returns the ordered list of continent. In scalar context, it returns the same list as an anonymous array. <p>Arguments:</p>  <pre>    n        - the number of hosts to ping for each continent. Default: 3
    seen     - a hashref of cached hostname ping times
    verbose  - true or false for noisy or quiet. Default: false
    callback - a subroutine to run after each ping.
    ping_cache_limit - how long, in seconds, to reuse previous ping times.
        Default: 1 day
    </pre> <p>The &quot;seen&quot; hash has hostnames as keys and anonymous arrays as values. The anonymous array is a triplet of a &quot;CPAN::Mirrored::By&quot; object, a ping time, and the epoch time for the measurement.</p> <p>The callback subroutine gets the &quot;CPAN::Mirrored::By&quot; object, the ping time, and measurement time (the same things in the &quot;seen&quot; hashref) as arguments. &quot;find_best_continents&quot; doesn't care what the callback does and ignores the return value.</p> <p>With a low value for &quot;N&quot;, a single mirror might skew the results enough to choose a worse continent. If you have that problem, try a larger value.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Andreas Koenig &quot;&lt;andk@cpan.org&gt;&quot;, David Golden &quot;&lt;dagolden@cpan.org&gt;&quot;, brian d foy &quot;&lt;bdfoy@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
