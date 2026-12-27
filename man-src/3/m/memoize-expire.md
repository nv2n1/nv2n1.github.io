---
title: "Memoize::Expire(3)"
name: "memoize-expire"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memoize-expire/"
description: "Memoize::Expire – Plug-in module for automatic expiration of memoized values"
---

<p>Memoize::Expire – Plug-in module for automatic expiration of memoized values</p> <h2>SYNOPSIS</h2>
<pre><code>  use Memoize;
  use Memoize::Expire;
  tie my %cache =&gt; 'Memoize::Expire',
                     LIFETIME =&gt; $lifetime,    # In seconds
                     NUM_USES =&gt; $n_uses;
  memoize 'function', SCALAR_CACHE =&gt; [HASH =&gt; \%cache ];</code></pre><h2>DESCRIPTION</h2>
<p>Memoize::Expire is a plug-in module for Memoize. It allows the cached values for memoized functions to expire automatically. This manual assumes you are already familiar with the Memoize module. If not, you should study that manual carefully first, paying particular attention to the HASH feature.</p>
<p>Memoize::Expire is a layer of software that you can insert in between Memoize itself and whatever underlying package implements the cache. The layer presents a hash variable whose values expire whenever they get too old, have been used too often, or both. You tell &quot;Memoize&quot; to use this forgetful hash as its cache instead of the default, which is an ordinary hash.</p>
<p>To specify a real-time timeout, supply the &quot;LIFETIME&quot; option with a numeric value. Cached data will expire after this many seconds, and will be looked up afresh when it expires. When a data item is looked up afresh, its lifetime is reset.</p>
<p>If you specify &quot;NUM_USES&quot; with an argument of <i>n</i>, then each cached data item will be discarded and looked up afresh after the <i>n</i>th time you access it. When a data item is looked up afresh, its number of uses is reset.</p>
<p>If you specify both arguments, data will be discarded from the cache when either expiration condition holds.</p>
<p>Memoize::Expire uses a real hash internally to store the cached data. You can use the &quot;HASH&quot; option to Memoize::Expire to supply a tied hash in place of the ordinary hash that Memoize::Expire will normally use. You can use this feature to add Memoize::Expire as a layer in between a persistent disk hash and Memoize. If you do this, you get a persistent disk cache whose entries expire automatically. For example:</p>

<pre>  #   Memoize
  #      |
  #   Memoize::Expire  enforces data expiration policy
  #      |
  #   DB_File  implements persistence of data in a disk file
  #      |
  #   Disk file
  use Memoize;
  use Memoize::Expire;
  use DB_File;
  # Set up persistence
  tie my %disk_cache =&gt; 'DB_File', $filename, O_CREAT|O_RDWR, 0666];
  # Set up expiration policy, supplying persistent hash as a target
  tie my %cache =&gt; 'Memoize::Expire', 
                     LIFETIME =&gt; $lifetime,    # In seconds
                     NUM_USES =&gt; $n_uses,
                     HASH =&gt; \%disk_cache; 
  # Set up memoization, supplying expiring persistent hash for cache
  memoize 'function', SCALAR_CACHE =&gt; [ HASH =&gt; \%cache ];
</pre> <h2>INTERFACE</h2>
<p>There is nothing special about Memoize::Expire. It is just an example. If you don't like the policy that it implements, you are free to write your own expiration policy module that implements whatever policy you desire. Here is how to do that. Let us suppose that your module will be named MyExpirePolicy.</p>
<p>Short summary: You need to create a package that defines four methods:</p>
<dl> 
<dt> TIEHASH</dt> 
<dd>Construct and return cache object.</dd> 
<dt> EXISTS</dt> 
<dd>Given a function argument, is the corresponding function value in the cache, and if so, is it fresh enough to use?</dd> 
<dt> FETCH</dt> 
<dd>Given a function argument, look up the corresponding function value in the cache and return it.</dd> 
<dt> STORE</dt> 
<dd>Given a function argument and the corresponding function value, store them into the cache.</dd> 
<dt> CLEAR</dt> 
<dd>(Optional.) Flush the cache completely.</dd>
</dl>
<p>The user who wants the memoization cache to be expired according to your policy will say so by writing</p>

<pre>  tie my %cache =&gt; 'MyExpirePolicy', args...;
  memoize 'function', SCALAR_CACHE =&gt; [HASH =&gt; \%cache];
</pre>
<p>This will invoke &quot;MyExpirePolicy-&gt;TIEHASH(args)&quot;. MyExpirePolicy::TIEHASH should do whatever is appropriate to set up the cache, and it should return the cache object to the caller.</p>
<p>For example, MyExpirePolicy::TIEHASH might create an object that contains a regular Perl hash (which it will to store the cached values) and some extra information about the arguments and how old the data is and things like that. Let us call this object <i>&quot;C&quot;</i><i></i>.</p>
<p>When Memoize needs to check to see if an entry is in the cache already, it will invoke &quot;C-&gt;EXISTS(key)&quot;. &quot;key&quot; is the normalized function argument. MyExpirePolicy::EXISTS should return 0 if the key is not in the cache, or if it has expired, and 1 if an unexpired value is in the cache. It should <i>not</i> return &quot;undef&quot;, because there is a bug in some versions of Perl that will cause a spurious FETCH if the EXISTS method returns &quot;undef&quot;.</p>
<p>If your EXISTS function returns true, Memoize will try to fetch the cached value by invoking &quot;C-&gt;FETCH(key)&quot;. MyExpirePolicy::FETCH should return the cached value. Otherwise, Memoize will call the memoized function to compute the appropriate value, and will store it into the cache by calling &quot;C-&gt;STORE(key, value)&quot;.</p>
<p>Here is a very brief example of a policy module that expires each cache item after ten seconds.</p>

<pre>        package Memoize::TenSecondExpire;
        sub TIEHASH {
          my ($package, %args) = @_;
          my $cache = $args{HASH} || {};
          bless $cache =&gt; $package;
        }
        sub EXISTS {
          my ($cache, $key) = @_;
          if (exists $cache-&gt;{$key} &amp;&amp; 
              $cache-&gt;{$key}{EXPIRE_TIME} &gt; time) {
            return 1
          } else {
            return 0;  # Do NOT return undef here
          }
        }
        sub FETCH {
          my ($cache, $key) = @_;
          return $cache-&gt;{$key}{VALUE};
        }
        sub STORE {
          my ($cache, $key, $newvalue) = @_;
          $cache-&gt;{$key}{VALUE} = $newvalue;
          $cache-&gt;{$key}{EXPIRE_TIME} = time + 10;
        }
</pre>
<p>To use this expiration policy, the user would say</p>

<pre>        use Memoize;
        tie my %cache10sec =&gt; 'Memoize::TenSecondExpire';
        memoize 'function', SCALAR_CACHE =&gt; [HASH =&gt; \%cache10sec];
</pre>
<p>Memoize would then call &quot;function&quot; whenever a cached value was entirely absent or was older than ten seconds.</p>
<p>You should always support a &quot;HASH&quot; argument to &quot;TIEHASH&quot; that ties the underlying cache so that the user can specify that the cache is also persistent or that it has some other interesting semantics. The example above demonstrates how to do this, as does &quot;Memoize::Expire&quot;.</p>
<p>Another sample module, Memoize::Saves, is available in a separate distribution on CPAN. It implements a policy that allows you to specify that certain function values would always be looked up afresh. See the documentation for details.</p> <h2>ALTERNATIVES</h2>
<p>Brent Powers has a Memoize::ExpireLRU module that was designed to work with Memoize and provides expiration of least-recently-used data. The cache is held at a fixed number of entries, and when new data comes in, the least-recently used data is expired.</p>
<p>Joshua Chamas's Tie::Cache module may be useful as an expiration manager. (If you try this, let me know how it works out.)</p>
<p>If you develop any useful expiration managers that you think should be distributed with Memoize, please let me know.</p> <h2>CAVEATS</h2>
<p>This module is experimental, and may contain bugs. Please report bugs to the address below.</p>
<p>Number-of-uses is stored as a 16-bit unsigned integer, so can't exceed 65535.</p>
<p>Because of clock granularity, expiration times may occur up to one second sooner than you expect. For example, suppose you store a value with a lifetime of ten seconds, and you store it at 12:00:00.998 on a certain day. Memoize will look at the clock and see 12:00:00. Then 9.01 seconds later, at 12:00:10.008 you try to read it back. Memoize will look at the clock and see 12:00:10 and conclude that the value has expired. This will probably not occur if you have &quot;Time::HiRes&quot; installed.</p> <h2>AUTHOR</h2>
<p>Mark-Jason Dominus</p>
<p>Mike Cariaso provided valuable insight into the best way to solve this problem.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
<p>The Memoize man page.</p>
