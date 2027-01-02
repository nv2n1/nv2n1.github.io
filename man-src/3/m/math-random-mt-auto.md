---
title: "Math::Random::MT::Auto(3)"
name: "math-random-mt-auto"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-mt-auto/"
description: "Math::Random::MT::Auto – Auto-seeded Mersenne Twister PRNGs"
---

<p>Math::Random::MT::Auto – Auto-seeded Mersenne Twister PRNGs</p> <h2>VERSION</h2>
<p>This documentation refers to Math::Random::MT::Auto version 6.23</p> <h2>SYNOPSIS</h2>
<pre><code> use strict;
 use warnings;
 use Math::Random::MT::Auto qw(rand irand shuffle gaussian),
                            '/dev/urandom' =&gt; 256,
                            'random_org';
 # Functional interface
 my $die_roll = 1 + int(rand(6));
 my $coin_flip = (irand() &amp; 1) ? 'heads' : 'tails';
 my @deck = shuffle(1 .. 52);
 my $rand_IQ = gaussian(15, 100);
 # OO interface
 my $prng = Math::Random::MT::Auto-&gt;new('SOURCE' =&gt; '/dev/random');
 my $angle = $prng-&gt;rand(360);
 my $decay_interval = $prng-&gt;exponential(12.4);</code></pre><h2>DESCRIPTION</h2>
<p>The Mersenne Twister is a fast pseudorandom number generator (PRNG) that is capable of providing large volumes (&gt; 10^6004) of &quot;high quality&quot; pseudorandom data to applications that may exhaust available &quot;truly&quot; random data sources or system-provided PRNGs such as rand.</p>
<p>This module provides PRNGs that are based on the Mersenne Twister. There is a functional interface to a single, standalone PRNG, and an OO interface (based on the inside-out object model as implemented by the Object::InsideOut module) for generating multiple PRNG objects. The PRNGs are normally self-seeding, automatically acquiring a (19968-bit) random seed from user-selectable sources. (<i>Manual</i> seeding is optionally available.)</p>
<dl> 
<dt>Random Number Deviates</dt> 
<dd>In addition to integer and floating-point uniformly-distributed random number deviates (i.e., &quot;irand&quot; and &quot;rand&quot;), this module implements the following non-uniform deviates as found in <i>Numerical Recipes in C</i>:</dd>
</dl> <ul> <li>Gaussian (normal)</li> <li>Exponential</li> <li>Erlang (gamma of integer order)</li> <li>Poisson</li> <li>Binomial</li>
</ul>  
<dl> 
<dt>Shuffling</dt> 
<dd>This module also provides a subroutine/method for shuffling data based on the Fisher-Yates shuffling algorithm.</dd> 
<dt>Support for 64-bit Integers</dt> 
<dd>If Perl has been compiled to support 64-bit integers (do perl -V and look for &quot;use64bitint=define&quot;), then this module will use a 64-bit-integer version of the Mersenne Twister, thus providing 64-bit random integers and 52-bit random doubles. The size of integers returned by &quot;irand&quot;, and used by &quot;get_seed&quot; and &quot;set_seed&quot; will be sized accordingly. <p>Programmatically, the size of Perl's integers can be determined using the &quot;Config&quot; module:</p>  <pre> use Config;
 print(&quot;Integers are $Config{'uvsize'} bytes in length\n&quot;);
    </pre> </dd>
</dl>
<p>The code for this module has been optimized for speed. Under Cygwin, it's 2.5 times faster than Math::Random::MT, and under Solaris, it's more than four times faster. (Math::Random::MT fails to build under Windows.)</p> <h2>QUICKSTART</h2>
<p>To use this module as a drop-in replacement for Perl's built-in rand function, just add the following to the top of your application code:</p>

<pre> use strict;
 use warnings;
 use Math::Random::MT::Auto 'rand';
</pre>
<p>and then just use &quot;rand&quot; as you would normally. You don't even need to bother seeding the PRNG (i.e., you don't need to call &quot;srand&quot;), as that gets done automatically when the module is loaded by Perl.</p>
<p>If you need multiple PRNGs, then use the OO interface:</p>

<pre> use strict;
 use warnings;
 use Math::Random::MT::Auto;
 my $prng1 = Math::Random::MT::Auto-&gt;new();
 my $prng2 = Math::Random::MT::Auto-&gt;new();
 my $rand_num = $prng1-&gt;rand();
 my $rand_int = $prng2-&gt;irand();
</pre>
<p><b>CAUTION</b>: If you want to require this module, see the &quot;Delayed Importation&quot; section for important information.</p> <h2>MODULE DECLARATION</h2>
<p>The module must always be declared such that its &quot;-&gt;import()&quot; method gets called:</p>

<pre> use Math::Random::MT::Auto;            # Correct
 #use Math::Random::MT::Auto ();        # Does not work because
                                        #   -&gt;import() does not get invoked
</pre> <h3>Subroutine Declarations</h3>
<p>By default, this module does not automatically export any of its subroutines. If you want to use the standalone PRNG, then you should specify the subroutines you want to use when you declare the module:</p>

<pre> use Math::Random::MT::Auto qw(rand irand shuffle gaussian
                               exponential erlang poisson binomial
                               srand get_seed set_seed get_state set_state);
</pre>
<p>Without the above declarations, it is still possible to use the standalone PRNG by accessing the subroutines using their fully-qualified names. For example:</p>

<pre> my $rand = Math::Random::MT::Auto::rand();
</pre> <h3>Module Options</h3>
<dl> 
<dt>Seeding Sources</dt> 
<dd>Starting the PRNGs with a 19968-bit random seed (312 64-bit integers or 624 32-bit integers) takes advantage of their full range of possible internal vectors states. This module attempts to acquire such seeds using several user-selectable sources. <p>(I would be interested to hear about other random data sources for possible inclusion in future versions of this module.)</p> </dd>
</dl> <dl> 
<dt>Random Devices</dt> 
<dd>Most OSs offer some sort of device for acquiring random numbers. The most common are <i>/dev/urandom</i> and <i>/dev/random</i>. You can specify the use of these devices for acquiring the seed for the PRNG when you declare this module:  <pre> use Math::Random::MT::Auto '/dev/urandom';
   # or
 my $prng = Math::Random::MT::Auto-&gt;new('SOURCE' =&gt; '/dev/random');
    </pre> <p>or they can be specified when using &quot;srand&quot;.</p>  <pre> srand('/dev/random');
   # or
 $prng-&gt;srand('/dev/urandom');
    </pre> <p>The devices are accessed in <i>non-blocking</i> mode so that if there is insufficient data when they are read, the application will not hang waiting for more.</p> </dd> 
<dt>File of Binary Data</dt> 
<dd>Since the above devices are just files as far as Perl is concerned, you can also use random data previously stored in files (in binary format).  <pre> srand('C:\\Temp\\RANDOM.DAT');
   # or
 $prng-&gt;srand('/tmp/random.dat');
    </pre> </dd> 
<dt>Internet Sites</dt> 
<dd>This module provides support for acquiring seed data from several Internet sites: random.org, HotBits and RandomNumbers.info. An Internet connection and LWP::UserAgent are required to utilize these sources.  <pre> use Math::Random::MT::Auto 'random_org';
   # or
 use Math::Random::MT::Auto 'hotbits';
   # or
 use Math::Random::MT::Auto 'rn_info';
    </pre> <p>If you connect to the Internet through an HTTP proxy, then you must set the http_proxy variable in your environment when using these sources. (See &quot;Proxy attributes&quot; in LWP::UserAgent.)</p> <p>The HotBits site will only provide a maximum of 2048 bytes of data per request, and RandomNumbers.info's maximum is 1000. If you want to get the full seed from these sites, then you can specify the source multiple times:</p>  <pre> my $prng = Math::Random::MT::Auto-&gt;new('SOURCE' =&gt; ['hotbits',
                                                     'hotbits']);
    </pre> <p>or specify multiple sources:</p>  <pre> use Math::Random::MT::Auto qw(rn_info hotbits random_org);
    </pre> </dd> 
<dt>Windows XP Random Data</dt> 
<dd>Under MSWin32 or Cygwin on Windows XP, you can acquire random seed data from the system.  <pre> use Math::Random::MT::Auto 'win32';
    </pre> <p>To utilize this option, you must have the Win32::API module installed.</p> </dd> 
<dt>User-defined Seeding Source</dt> 
<dd>A subroutine reference may be specified as a seeding source. When called, it will be passed three arguments: A array reference where seed data is to be added, and the number of integers (64- or 32-bit as the case may be) needed.  <pre> sub MySeeder
 {
     my $seed = $_[0];
     my $need = $_[1];
     while ($need--) {
         my $data = ...;      # Get seed data from your source
         ...
         push(@{$seed}, $data);
     }
 }
 my $prng = Math::Random::MT::Auto-&gt;new('SOURCE' =&gt; \&amp;MySeeder);
    </pre> </dd>
</dl> <p>The default list of seeding sources is determined when the module is loaded. Under MSWin32 or Cygwin on Windows XP, &quot;win32&quot; is added to the list if Win32::API is available. Otherwise, <i>/dev/urandom</i> and then <i>/dev/random</i> are checked. The first one found is added to the list. Finally, &quot;random_org&quot; is added.</p>
<p>For the functional interface to the standalone PRNG, these defaults can be overridden by specifying the desired sources when the module is declared, or through the use of the &quot;srand&quot; subroutine. Similarly for the OO interface, they can be overridden in the -&gt;<b>new()</b> method when the PRNG is created, or later using the &quot;srand&quot; method.</p>
<p>Optionally, the maximum number of integers (64- or 32-bits as the case may be) to be acquired from a particular source may be specified:</p>

<pre> # Get at most 1024 bytes from random.org
 # Finish the seed using data from /dev/urandom
 use Math::Random::MT::Auto 'random_org' =&gt; (1024 / $Config{'uvsize'}),
                            '/dev/urandom';
</pre> <dl> 
<dt>Delayed Seeding</dt> 
<dd>Normally, the standalone PRNG is automatically seeded when the module is loaded. This behavior can be modified by supplying the &quot;:!auto&quot; (or &quot;:noauto&quot;) flag when the module is declared. (The PRNG will still be seeded using data such as <b>time()</b> and PID ($$), just in case.) When the &quot;:!auto&quot; option is used, the &quot;srand&quot; subroutine should be imported, and then run before calling any of the random number deviates.  <pre> use Math::Random::MT::Auto qw(rand srand :!auto);
   ...
 srand();
   ...
 my $rn = rand(10);
    </pre> </dd>
</dl> <h3>Delayed Importation</h3>
<p>If you want to delay the importation of this module using require, then you must execute its &quot;-&gt;import()&quot; method to complete the module's initialization:</p>

<pre> eval {
     require Math::Random::MT::Auto;
     # You may add options to the import call, if desired.
     Math::Random::MT::Auto-&gt;import();
 };
</pre> <h2>STANDALONE PRNG OBJECT</h2>
<dl> 
<dt>my $obj = $MRMA::PRNG;</dt> 
<dd>$MRMA::PRNG is the object that represents the standalone PRNG.</dd>
</dl> <h2>OBJECT CREATION</h2>
<p>The OO interface for this module allows you to create multiple, independent PRNGs.</p>
<p>If your application will only be using the OO interface, then declare this module using the :!auto flag to forestall the automatic seeding of the standalone PRNG:</p>

<pre> use Math::Random::MT::Auto ':!auto';
</pre>
<dl> 
<dt>Math::Random::MT::Auto-&gt;new</dt> 
<dd> <pre> my $prng = Math::Random::MT::Auto-&gt;new( %options );
    </pre> <p>Creates a new PRNG. With no options, the PRNG is seeded using the default sources that were determined when the module was loaded, or that were last supplied to the &quot;srand&quot; subroutine.</p> </dd>
</dl> <dl> 
<dt>'STATE' =&gt; $prng_state</dt> 
<dd>Sets the newly created PRNG to the specified state. The PRNG will then function as a clone of the RPNG that the state was obtained from (at the point when then state was obtained). <p>When the &quot;STATE&quot; option is used, any other options are just stored (i.e., they are not acted upon).</p> </dd> 
<dt>'SEED' =&gt; $seed_array_ref</dt> 
<dd>When the &quot;STATE&quot; option is not used, this option seeds the newly created PRNG using the supplied seed data. Otherwise, the seed data is just copied to the new object.</dd> 
<dt>'SOURCE' =&gt; 'source'</dt> 
 
<dt>'SOURCE' =&gt; ['source', ...]</dt> 
<dd>Specifies the seeding source(s) for the PRNG. If the &quot;STATE&quot; and &quot;SEED&quot; options are not used, then seed data will be immediately fetched using the specified sources, and used to seed the PRNG. <p>The source list is retained for later use by the &quot;srand&quot; method. The source list may be replaced by calling the &quot;srand&quot; method.</p> <p>'SOURCES', 'SRC' and 'SRCS' can all be used as synonyms for 'SOURCE'.</p> </dd>
</dl> <p>The options above are also supported using lowercase and mixed-case names (e.g., 'Seed', 'src', etc.).</p> <dl> 
<dt>$obj-&gt;new</dt> 
<dd> <pre> my $prng2 = $prng1-&gt;new( %options );
    </pre> <p>Creates a new PRNG in the same manner as &quot;Math::Random::MT::Auto-&gt;new&quot;.</p> </dd> 
<dt>$obj-&gt;clone</dt> 
<dd> <pre> my $prng2 = $prng1-&gt;clone();
    </pre> <p>Creates a new PRNG that is a copy of the referenced PRNG.</p> </dd>
</dl> <h2>SUBROUTINES/METHODS</h2>
<p>When any of the <i>functions</i> listed below are invoked as subroutines, they operates with respect to the standalone PRNG. For example:</p>

<pre> my $rand = rand();
</pre>
<p>When invoked as methods, they operate on the referenced PRNG object:</p>

<pre> my $rand = $prng-&gt;rand();
</pre>
<p>For brevity, only usage examples for the functional interface are given below.</p>
<dl> 
<dt>rand</dt> 
<dd> <pre> my $rn = rand();
 my $rn = rand($num);
    </pre> <p>Behaves exactly like Perl's built-in rand, returning a number uniformly distributed in [0, $num). ($num defaults to 1.)</p> <p>NOTE: If you still need to access Perl's built-in rand function, you can do so using CORE::rand().</p> </dd> 
<dt>irand</dt> 
<dd> <pre> my $int = irand();
    </pre> <p>Returns a random integer. For 32-bit integer Perl, the range is 0 to 2^32-1 (0xFFFFFFFF) inclusive. For 64-bit integer Perl, it's 0 to 2^64-1 inclusive.</p> <p>This is the fastest way to obtain random numbers using this module.</p> </dd> 
<dt>shuffle</dt> 
<dd> <pre> my @shuffled = shuffle($data, ...);
 my @shuffled = shuffle(@data);
    </pre> <p>Returns an array of the random ordering of the supplied arguments (i.e., shuffled) by using the Fisher-Yates shuffling algorithm. It can also be called to return an array reference:</p>  <pre> my $shuffled = shuffle($data, ...);
 my $shuffled = shuffle(@data);
    </pre> <p>If called with a single array reference (fastest method), the contents of the array are shuffled in situ:</p>  <pre> shuffle(\@data);
    </pre> </dd> 
<dt>gaussian</dt> 
<dd> <pre> my $gn = gaussian();
 my $gn = gaussian($sd);
 my $gn = gaussian($sd, $mean);
    </pre> <p>Returns floating-point random numbers from a Gaussian (normal) distribution (i.e., numbers that fit a bell curve). If called with no arguments, the distribution uses a standard deviation of 1, and a mean of 0. Otherwise, the supplied argument(s) will be used for the standard deviation, and the mean.</p> </dd> 
<dt>exponential</dt> 
<dd> <pre> my $xn = exponential();
 my $xn = exponential($mean);
    </pre> <p>Returns floating-point random numbers from an exponential distribution. If called with no arguments, the distribution uses a mean of 1. Otherwise, the supplied argument will be used for the mean.</p> <p>An example of an exponential distribution is the time interval between independent Poisson-random events such as radioactive decay. In this case, the mean is the average time between events. This is called the <i>mean life</i> for radioactive decay, and its inverse is the decay constant (which represents the expected number of events per unit time). The well known term <i>half-life</i> is given by &quot;mean * ln(2)&quot;.</p> </dd> 
<dt>erlang</dt> 
<dd> <pre> my $en = erlang($order);
 my $en = erlang($order, $mean);
    </pre> <p>Returns floating-point random numbers from an Erlang distribution of specified order. The order must be a positive integer (&gt; 0). The mean, if not specified, defaults to 1.</p> <p>The Erlang distribution is the distribution of the sum of $order independent identically distributed random variables each having an exponential distribution. (It is a special case of the gamma distribution for which $order is a positive integer.) When &quot;$order = 1&quot;, it is just the exponential distribution. It is named after A. K. Erlang who developed it to predict waiting times in queuing systems.</p> </dd> 
<dt>poisson</dt> 
<dd> <pre> my $pn = poisson($mean);
 my $pn = poisson($rate, $time);
    </pre> <p>Returns integer random numbers (&gt;= 0) from a Poisson distribution of specified mean (rate * time = mean). The mean must be a positive value (&gt; 0).</p> <p>The Poisson distribution predicts the probability of the number of Poisson-random events occurring in a fixed time if these events occur with a known average rate. Examples of events that can be modeled as Poisson distributions include:</p> </dd>
</dl> <ul> <li>The number of decays from a radioactive sample within a given time period.</li> <li>The number of cars that pass a certain point on a road within a given time period.</li> <li>The number of phone calls to a call center per minute.</li> <li>The number of road kill found per a given length of road.</li>
</ul>  
<dl> 
<dt>binomial</dt> 
<dd> <pre> my $bn = binomial($prob, $trials);
    </pre> <p>Returns integer random numbers (&gt;= 0) from a binomial distribution. The probability ($prob) must be between 0.0 and 1.0 (inclusive), and the number of trials must be &gt;= 0.</p> <p>The binomial distribution is the discrete probability distribution of the number of successes in a sequence of $trials independent Bernoulli trials (i.e., yes/no experiments), each of which yields success with probability $prob.</p> <p>If the number of trials is very large, the binomial distribution may be approximated by a Gaussian distribution. If the average number of successes is small (&quot;$prob * $trials &lt; 1&quot;), then the binomial distribution can be approximated by a Poisson distribution.</p> </dd> 
<dt>srand</dt> 
<dd> <pre> srand();
 srand('source', ...);
    </pre> <p>This (re)seeds the PRNG. It may be called anytime reseeding of the PRNG is desired (although this should normally not be needed).</p> <p>When the :!auto flag is used, the &quot;srand&quot; subroutine should be called before any other access to the standalone PRNG.</p> <p>When called without arguments, the previously determined/specified seeding source(s) will be used to seed the PRNG.</p> <p>Optionally, seeding sources may be supplied as arguments as when using the 'SOURCE' option. (These sources will be saved and used again if &quot;srand&quot; is subsequently called without arguments).</p>  <pre> # Get 250 integers of seed data from Hotbits,
 #  and then get the rest from /dev/random
 srand('hotbits' =&gt; 250, '/dev/random');
    </pre> <p>If called with integer data (a list of one or more value, or an array of values), or a reference to an array of integers, these data will be passed to &quot;set_seed&quot; for use in reseeding the PRNG.</p> <p>NOTE: If you still need to access Perl's built-in srand function, you can do so using CORE::srand($seed).</p> </dd> 
<dt>get_seed</dt> 
<dd> <pre> my @seed = get_seed();
   # or
 my $seed = get_seed();
    </pre> <p>Returns an array or an array reference containing the seed last sent to the PRNG.</p> <p>NOTE: Changing the data in the array will not cause any changes in the PRNG (i.e., it will not reseed it). You need to use &quot;srand&quot; or &quot;set_seed&quot; for that.</p> </dd> 
<dt>set_seed</dt> 
<dd> <pre> set_seed($seed, ...);
 set_seed(@seed);
 set_seed(\@seed);
    </pre> <p>When called with integer data (a list of one or more value, or an array of values), or a reference to an array of integers, these data will be used to reseed the PRNG.</p> <p>Together with &quot;get_seed&quot;, &quot;set_seed&quot; may be useful for setting up identical sequences of random numbers based on the same seed.</p> <p>It is possible to seed the PRNG with more than 19968 bits of data (312 64-bit integers or 624 32-bit integers). However, doing so does not make the PRNG &quot;more random&quot; as 19968 bits more than covers all the possible PRNG state vectors.</p> </dd> 
<dt>get_state</dt> 
<dd> <pre> my @state = get_state();
   # or
 my $state = get_state();
    </pre> <p>Returns an array (for list context) or an array reference (for scalar context) containing the current state vector of the PRNG.</p> <p>Note that the state vector is not a full serialization of the PRNG. (See &quot;Serialization&quot; below.)</p> </dd> 
<dt>set_state</dt> 
<dd> <pre> set_state(@state);
   # or
 set_state($state);
    </pre> <p>Sets a PRNG to the state contained in an array or array reference containing the state previously obtained using &quot;get_state&quot;.</p>  <pre> # Get the current state of the PRNG
 my @state = get_state();
 # Run the PRNG some more
 my $rand1 = irand();
 # Restore the previous state of the PRNG
 set_state(@state);
 # Get another random number
 my $rand2 = irand();
 # $rand1 and $rand2 will be equal.
    </pre> <p><b>CAUTION</b>: It should go without saying that you should not modify the values in the state vector obtained from &quot;get_state&quot;. Doing so and then feeding it to &quot;set_state&quot; would be (to say the least) naughty.</p> </dd>
</dl> <h2>INSIDE-OUT OBJECTS</h2>
<p>By using Object::InsideOut, Math::Random::MT::Auto's PRNG objects support the following capabilities:</p> <h3>Cloning</h3>
<p>Copies of PRNG objects can be created using the &quot;-&gt;clone()&quot; method.</p>

<pre> my $prng2 = $prng-&gt;clone();
</pre>
<p>See &quot;Object Cloning&quot; in Object::InsideOut for more details.</p> <h3>Serialization</h3>
<p>PRNG objects can be serialized using the &quot;-&gt;dump()&quot; method.</p>

<pre> my $array_ref = $prng-&gt;dump();
   # or
 my $string = $prng-&gt;dump(1);
</pre>
<p>Serialized object can then be converted back into PRNG objects:</p>

<pre> my $prng2 = Object::InsideOut-&gt;pump($array_ref);
</pre>
<p>See &quot;Object Serialization&quot; in Object::InsideOut for more details.</p>
<p>Serialization using Storable is also supported:</p>

<pre> use Storable qw(freeze thaw);
 BEGIN {
     $Math::Random::MT::Auto::storable = 1;
 }
 use Math::Random::MT::Auto ...;
 my $prng = Math::Random::MT::Auto-&gt;new();
 my $tmp = $prng-&gt;freeze();
 my $prng2 = thaw($tmp);
</pre>
<p>See &quot;Storable&quot; in Object::InsideOut for more details.</p>
<p><b>NOTE:</b> Code refs cannot be serialized. Therefore, any &quot;User-defined Seeding Source&quot; subroutines used in conjunction with &quot;srand&quot; will be filtered out from the serialized results.</p> <h3>Coercion</h3>
<p>Various forms of object coercion are supported through the overload mechanism. For instance, you can to use a PRNG object directly in a string:</p>

<pre> my $prng = Math::Random::MT::Auto-&gt;new();
 print(&quot;Here's a random integer: $prng\n&quot;);
</pre>
<p>The <i>stringification</i> of the PRNG object is accomplished by calling &quot;-&gt;irand()&quot; on the object, and returning the integer so obtained as the <i>coerced</i> result.</p>
<p>A similar overload coercion is performed when the object is used in a numeric context:</p>

<pre> my $neg_rand = 0 - $prng;
</pre>
<p>(See &quot;BUGS AND LIMITATIONS&quot; regarding numeric overloading on 64-bit integer Perls prior to 5.10.)</p>
<p>In a boolean context, the coercion returns true or false based on whether the call to &quot;-&gt;irand()&quot; returns an odd or even result:</p>

<pre> if ($prng) {
     print(&quot;Heads - I win!\n&quot;);
 } else {
     print(&quot;Tails - You lose.\n&quot;);
 }
</pre>
<p>In an array context, the coercion returns a single integer result:</p>

<pre> my @rands = @{$prng};
</pre>
<p>This may not be all that useful, so you can call the &quot;-&gt;array()&quot; method directly with a integer argument for the number of random integers you'd like:</p>

<pre> # Get 20 random integers
 my @rands = @{$prng-&gt;array(20)};
</pre>
<p>Finally, a PRNG object can be used to produce a code reference that will return random integers each time it is invoked:</p>

<pre> my $rand = \&amp;{$prng};
 my $int = &amp;$rand;
</pre>
<p>See &quot;Object Coercion&quot; in Object::InsideOut for more details.</p> <h3>Thread Support</h3>
<p>Math::Random::MT::Auto provides thread support to the extent documented in &quot;THREAD SUPPORT&quot; in Object::InsideOut.</p>
<p>In a threaded application (i.e., &quot;use threads;&quot;), the standalone PRNG and all the PRNG objects from one thread will be copied and made available in a child thread.</p>
<p>To enable the sharing of PRNG objects between threads, do the following in your application:</p>

<pre> use threads;
 use threads::shared;
 BEGIN {
     $Math::Random::MT::Auto::shared = 1;
 }
 use Math::Random::MT::Auto ...;
</pre>
<p><b>NOTE:</b> Code refs cannot be shared between threads. Therefore, you cannot use &quot;User-defined Seeding Source&quot; subroutines in conjunction with &quot;srand&quot; when &quot;use threads::shared;&quot; is in effect.</p>
<p>Depending on your needs, when using threads, but not enabling thread-sharing of PRNG objects as per the above, you may want to perform an &quot;srand&quot; call on the standalone PRNG and/or your PRNG objects inside the threaded code so that the pseudorandom number sequences generated in each thread differs.</p>

<pre> use threads;
 use Math::Random:MT::Auto qw(irand srand);
 my $prng = Math::Random:MT::Auto-&gt;new();
 sub thr_code
 {
     srand();
     $prng-&gt;srand();
     ....
 }
</pre> <h2>EXAMPLES</h2>
<dl> 
<dt>Cloning the standalone PRNG to an object</dt> 
<dd> <pre> use Math::Random::MT::Auto qw(get_state);
 my $prng = Math::Random::MT::Auto-&gt;new('STATE' =&gt; scalar(get_state()));
    </pre> <p>or using the standalone PRNG object directly:</p>  <pre> my $prng = $Math::Random::MT::Auto::SA_PRNG-&gt;clone();
    </pre> <p>The standalone PRNG and the PRNG object will now return the same sequence of pseudorandom numbers.</p> </dd>
</dl>
<p>Included in this module's distribution are several sample programs (located in the <i>samples</i> sub-directory) that illustrate the use of the various random number deviates and other features supported by this module.</p> <h2>DIAGNOSTICS</h2> <h3>WARNINGS</h3>
<p>Warnings are generated by this module primarily when problems are encountered while trying to obtain random seed data for the PRNGs. This may occur after the module is loaded, after a PRNG object is created, or after calling &quot;srand&quot;.</p>
<p>These seed warnings are not critical in nature. The PRNG will still be seeded (at a minimum using data such as <b>time()</b> and PID ($$)), and can be used safely.</p>
<p>The following illustrates how such warnings can be trapped for programmatic handling:</p>

<pre> my @WARNINGS;
 BEGIN {
     $SIG{__WARN__} = sub { push(@WARNINGS, @_); };
 }
 use Math::Random::MT::Auto;
 # Check for standalone PRNG warnings
 if (@WARNINGS) {
     # Handle warnings as desired
     ...
     # Clear warnings
     undef(@WARNINGS);
 }
 my $prng = Math::Random::MT::Auto-&gt;new();
 # Check for PRNG object warnings
 if (@WARNINGS) {
     # Handle warnings as desired
     ...
     # Clear warnings
     undef(@WARNINGS);
 }
</pre>
<ul> <li>Failure opening random device '...': ... <p>The specified device (e.g., /dev/random) could not be opened by the module. Further diagnostic information should be included with this warning message (e.g., device does not exist, permission problem, etc.).</p> </li> <li>Failure setting non-blocking mode on random device '...': ... <p>The specified device could not be set to <i>non-blocking</i> mode. Further diagnostic information should be included with this warning message (e.g., permission problem, etc.).</p> </li> <li>Failure reading from random device '...': ... <p>A problem occurred while trying to read from the specified device. Further diagnostic information should be included with this warning message.</p> </li> <li>Random device '...' exhausted <p>The specified device did not supply the requested number of random numbers for the seed. It could possibly occur if <i>/dev/random</i> is used too frequently. It will occur if the specified device is a file, and it does not have enough data in it.</p> </li> <li>Failure creating user-agent: ... <p>To utilize the option of acquiring seed data from Internet sources, you need to install the LWP::UserAgent module.</p> </li> <li>Failure contacting XXX: ...</li> <li>Failure getting data from XXX: 500 Can't connect to ... (connect: timeout) <p>You need to have an Internet connection to utilize &quot;Internet Sites&quot; as random seed sources.</p> <p>If you connect to the Internet through an HTTP proxy, then you must set the http_proxy variable in your environment when using the Internet seed sources. (See &quot;Proxy attributes&quot; in LWP::UserAgent.)</p> <p>This module sets a 5 second timeout for Internet connections so that if something goes awry when trying to get seed data from an Internet source, your application will not hang for an inordinate amount of time.</p> </li> <li>You have exceeded your 24-hour quota for HotBits. <p>The HotBits site has a quota on the amount of data you can request in a 24-hour period. (I don't know how big the quota is.) Therefore, this source may fail to provide any data if used too often.</p> </li> <li>Failure acquiring Win XP random data: ... <p>A problem occurred while trying to acquire seed data from the Window XP random source. Further diagnostic information should be included with this warning message.</p> </li> <li>Unknown seeding source: ... <p>The specified seeding source is not recognized by this module.</p> <p>This error also occurs if you try to use the win32 random data source on something other than MSWin32 or Cygwin on Windows XP.</p> <p>See &quot;Seeding Sources&quot; for more information.</p> </li> <li>No seed data obtained from sources - Setting minimal seed using PID and time <p>This message will occur in combination with some other message(s) above.</p> <p>If the module cannot acquire any seed data from the specified sources, then data such as <b>time()</b> and PID ($$) will be used to seed the PRNG.</p> </li> <li>Partial seed - only X of Y <p>This message will occur in combination with some other message(s) above. It informs you of how much seed data was acquired vs. how much was needed.</p> </li>
</ul> <h3>ERRORS</h3>
<p>This module uses &quot;Exception::Class&quot; for reporting errors. The base error class provided by Object::InsideOut is &quot;OIO&quot;. Here is an example of the basic manner for trapping and handling errors:</p>

<pre> my $obj;
 eval { $obj = Math::Random::MT::Auto-&gt;new(); };
 if (my $e = OIO-&gt;caught()) {
     print(STDERR &quot;Failure creating new PRNG: $e\n&quot;);
     exit(1);
 }
</pre>
<p>Errors specific to this module have a base class of &quot;MRMA::Args&quot;, and have the following error messages:</p>
<ul> <li>Missing argument to 'set_seed' <p>&quot;set_seed&quot; must be called with an array ref, or a list of integer seed data.</p> </li> <li>Invalid state vector <p>&quot;set_state&quot; was called with an incompatible state vector. For example, a state vector from a 32-bit integer version of Perl being used with a 64-bit integer version of Perl.</p> </li>
</ul> <h2>PERFORMANCE</h2>
<p>Under Cygwin, this module is 2.5 times faster than Math::Random::MT, and under Solaris, it's more than four times faster. (Math::Random::MT fails to build under Windows.) The file <i>samples/timings.pl</i>, included in this module's distribution, can be used to compare timing results.</p>
<p>If you connect to the Internet via a phone modem, acquiring seed data may take a second or so. This delay might be apparent when your application is first started, or when creating a new PRNG object. This is especially true if you specify multiple &quot;Internet Sites&quot; (so as to get the full seed from them) as this results in multiple accesses to the Internet. (If <i>/dev/urandom</i> is available on your machine, then you should definitely consider using the Internet sources only as a secondary source.)</p> <h2>DEPENDENCIES</h2> <h3>Installation</h3>
<p>A 'C' compiler is required for building this module.</p>
<p>This module uses the following 'standard' modules for installation:</p> <dl> 
<dt>ExtUtils::MakeMaker</dt> 
 
<dt>File::Spec</dt> 
 
<dt>Test::More</dt> 

</dl>  <h3>Operation</h3>
<p>Requires Perl 5.6.0 or later.</p>
<p>This module uses the following 'standard' modules:</p> <dl> 
<dt>Scalar::Util (1.18 or later)</dt> 
 
<dt>Carp</dt> 
 
<dt>Fcntl</dt> 
 
<dt>XSLoader</dt> 

</dl> 
<p>This module uses the following modules available through CPAN:</p> <dl> 
<dt>Object::InsideOut (2.06 or later)</dt> 
 
<dt>Exception::Class (1.22 or later)</dt> 

</dl> 
<p>To utilize the option of acquiring seed data from Internet sources, you need to install the LWP::UserAgent module.</p>
<p>To utilize the option of acquiring seed data from the system's random data source under MSWin32 or Cygwin on Windows XP, you need to install the Win32::API module.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>This module does not support multiple inheritance.</p>
<p>For Perl prior to 5.10, there is a bug in the overload code associated with 64-bit integers that causes the integer returned by the &quot;-&gt;irand()&quot; call to be coerced into a floating-point number. The workaround in this case is to call &quot;-&gt;irand()&quot; directly:</p>

<pre> # my $neg_rand = 0 - $prng;          # Result is a floating-point number
 my $neg_rand = 0 - $prng-&gt;irand();   # Result is an integer number
</pre>
<p>The transfer of state vector arrays and serialized objects between 32- and 64-bit integer versions of Perl is not supported, and will produce an 'Invalid state vector' error.</p>
<p>Please submit any bugs, problems, suggestions, patches, etc. to: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Math-Random-MT-Auto&gt;</p> <h2>SEE ALSO</h2>
<p>Math::Random::MT::Auto on MetaCPAN: &lt;https://metacpan.org/release/Math-Random-MT-Auto&gt;</p>
<p>Code repository: &lt;https://github.com/jdhedden/Math-Random-MT-Auto&gt;</p>
<p>Sample code in the <i>examples</i> directory of this distribution on CPAN.</p>
<p>The Mersenne Twister is the (current) quintessential pseudorandom number generator. It is fast, and has a period of 2^19937 - 1. The Mersenne Twister algorithm was developed by Makoto Matsumoto and Takuji Nishimura. It is available in 32- and 64-bit integer versions. &lt;http://www.math.sci.hiroshima-u.ac.jp/~m-mat/MT/emt.html&gt;</p>
<p>Wikipedia entries on the Mersenne Twister and pseudorandom number generators, in general: &lt;http://en.wikipedia.org/wiki/Mersenne_twister&gt;, and &lt;http://en.wikipedia.org/wiki/Pseudorandom_number_generator&gt;</p>
<p>random.org generates random numbers from radio frequency noise. &lt;http://random.org/&gt;</p>
<p>HotBits generates random number from a radioactive decay source. &lt;http://www.fourmilab.ch/hotbits/&gt;</p>
<p>RandomNumbers.info generates random number from a quantum optical source. &lt;http://www.randomnumbers.info/&gt;</p>
<p>OpenBSD random devices: &lt;http://www.openbsd.org/cgi-bin/man.cgi?query=arandom&amp;sektion=4&amp;apropos=0&amp;manpath=OpenBSD+Current&amp;arch=&gt;</p>
<p>FreeBSD random devices: &lt;http://www.freebsd.org/cgi/man.cgi?query=random&amp;sektion=4&amp;apropos=0&amp;manpath=FreeBSD+5.3-RELEASE+and+Ports&gt;</p>
<p>Man pages for <i>/dev/random</i> and <i>/dev/urandom</i> on Unix/Linux/Cygwin/Solaris: &lt;http://www.die.net/doc/linux/man/man4/random.4.html&gt;</p>
<p>Windows XP random data source: &lt;http://blogs.msdn.com/michael_howard/archive/2005/01/14/353379.aspx&gt;</p>
<p>Fisher-Yates Shuffling Algorithm: &lt;http://en.wikipedia.org/wiki/Shuffling_playing_cards#Shuffling_algorithms&gt;, and <b>shuffle()</b> in List::Util</p>
<p>Non-uniform random number deviates in <i>Numerical Recipes in C</i>, Chapters 7.2 and 7.3: &lt;http://www.library.cornell.edu/nr/bookcpdf.html&gt;</p>
<p>Inside-out Object Model: Object::InsideOut</p>
<p>Math::Random::MT::Auto::Range - Subclass of Math::Random::MT::Auto that creates range-valued PRNGs</p>
<p>LWP::UserAgent</p>
<p>Math::Random::MT</p>
<p>Net::Random</p> <h2>AUTHOR</h2>
<p>Jerry D. Hedden, &lt;jdhedden AT cpan DOT org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>A C-Program for MT19937 (32- and 64-bit versions), with initialization improved 2002/1/26. Coded by Takuji Nishimura and Makoto Matsumoto, and including Shawn Cokus's optimizations.</p>

<pre> Copyright (C) 1997 - 2004, Makoto Matsumoto and Takuji Nishimura,
  All rights reserved.
 Copyright (C) 2005, Mutsuo Saito, All rights reserved.
 Copyright 2005 - 2009 Jerry D. Hedden &lt;jdhedden AT cpan DOT org&gt;
</pre>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>1. Redistributions of source code must retain the above copyright <br/> notice, this list of conditions and the following disclaimer.</p>
<p>2. Redistributions in binary form must reproduce the above copyright <br/> notice, this list of conditions and the following disclaimer in the <br/> documentation and/or other materials provided with the distribution.</p>
<p>3. The names of its contributors may not be used to endorse or promote <br/> products derived from this software without specific prior written <br/> permission.</p>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>

<pre> Any feedback is very welcome.
 m-mat AT math DOT sci DOT hiroshima-u DOT ac DOT jp
 http://www.math.sci.hiroshima-u.ac.jp/~m-mat/MT/emt.html
</pre>
