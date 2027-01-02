---
title: "Cache::FastMmap(3)"
name: "cache-fastmmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-fastmmap/"
description: "Cache::FastMmap – Uses an mmap'ed file to act as a shared memory interprocess cache"
---

<p>Cache::FastMmap – Uses an mmap'ed file to act as a shared memory interprocess cache</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::FastMmap;
  # Uses vaguely sane defaults
  $Cache = Cache::FastMmap-&gt;new();
  # Uses Storable to serialize $Value to bytes for storage
  $Cache-&gt;set($Key, $Value);
  $Value = $Cache-&gt;get($Key);
  $Cache = Cache::FastMmap-&gt;new(serializer =&gt; '');
  # Stores stringified bytes of $Value directly
  $Cache-&gt;set($Key, $Value);
  $Value = $Cache-&gt;get($Key);</code></pre><h2>ABSTRACT</h2>
<p>A shared memory cache through an mmap'ed file. It's core is written in C for performance. It uses fcntl locking to ensure multiple processes can safely access the cache at the same time. It uses a basic LRU algorithm to keep the most used entries in the cache.</p> <h2>DESCRIPTION</h2>
<p>In multi-process environments (eg mod_perl, forking daemons, etc), it's common to want to cache information, but have that cache shared between processes. Many solutions already exist, and may suit your situation better:</p>
<ul> <li>MLDBM::Sync - acts as a database, data is not automatically expired, slow</li> <li>IPC::MM - hash implementation is broken, data is not automatically expired, slow</li> <li>Cache::FileCache - lots of features, slow</li> <li>Cache::SharedMemoryCache - lots of features, VERY slow. Uses IPC::ShareLite which freeze/thaws ALL data at each read/write</li> <li>DBI - use your favourite RDBMS. can perform well, need a DB server running. very global. socket connection latency</li> <li>Cache::Mmap - similar to this module, in pure perl. slows down with larger pages</li> <li>BerkeleyDB - very fast (data ends up mostly in shared memory cache) but acts as a database overall, so data is not automatically expired</li>
</ul>
<p>In the case I was working on, I needed:</p>
<ul> <li>Automatic expiry and space management</li> <li>Very fast access to lots of small items</li> <li>The ability to fetch/store many items in one go</li>
</ul>
<p>Which is why I developed this module. It tries to be quite efficient through a number of means:</p>
<ul> <li>Core code is written in C for performance</li> <li>It uses multiple pages within a file, and uses Fcntl to only lock a page at a time to reduce contention when multiple processes access the cache.</li> <li>It uses a dual level hashing system (hash to find page, then hash within each page to find a slot) to make most get() calls O(1) and fast</li> <li>On each set(), if there are slots and page space available, only the slot has to be updated and the data written at the end of the used data space. If either runs out, a re-organisation of the page is performed to create new slots/space which is done in an efficient way</li>
</ul>
<p>The class also supports read-through, and write-back or write-through callbacks to access the real data if it's not in the cache, meaning that code like this:</p>

<pre>  my $Value = $Cache-&gt;get($Key);
  if (!defined $Value) {
    $Value = $RealDataSource-&gt;get($Key);
    $Cache-&gt;set($Key, $Value)
  }
</pre>
<p>Isn't required, you instead specify in the constructor:</p>

<pre>  Cache::FastMmap-&gt;new(
    ...
    context =&gt; $RealDataSourceHandle,
    read_cb =&gt; sub { $_[0]-&gt;get($_[1]) },
    write_cb =&gt; sub { $_[0]-&gt;set($_[1], $_[2]) },
  );
</pre>
<p>And then:</p>

<pre>  my $Value = $Cache-&gt;get($Key);
  $Cache-&gt;set($Key, $NewValue);
</pre>
<p>Will just work and will be read/written to the underlying data source as needed automatically.</p> <h2>PERFORMANCE</h2>
<p>If you're storing relatively large and complex structures into the cache, then you're limited by the speed of the Storable module. If you're storing simple structures, or raw data, then Cache::FastMmap has noticeable performance improvements.</p>
<p>See &lt;http://cpan.robm.fastmail.fm/cache_perf.html&gt; for some comparisons to other modules.</p> <h2>COMPATIBILITY</h2>
<p>Cache::FastMmap uses mmap to map a file as the shared cache space, and fcntl to do page locking. This means it should work on most UNIX like operating systems.</p>
<p>Ash Berlin has written a Win32 layer using MapViewOfFile et al. to provide support for Win32 platform.</p> <h2>MEMORY SIZE</h2>
<p>Because Cache::FastMmap mmap's a shared file into your processes memory space, this can make each process look quite large, even though it's just mmap'd memory that's shared between all processes that use the cache, and may even be swapped out if the cache is getting low usage.</p>
<p>However, the OS will think your process is quite large, which might mean you hit some BSD::Resource or 'ulimits' you set previously that you thought were sane, but aren't anymore, so be aware.</p> <h2>CACHE FILES AND OS ISSUES</h2>
<p>Because Cache::FastMmap uses an mmap'ed file, when you put values into the cache, you are actually &quot;dirtying&quot; pages in memory that belong to the cache file. Your OS will want to write those dirty pages back to the file on the actual physical disk, but the rate it does that at is very OS dependent.</p>
<p>In most cases, people are not actually concerned about the persistence of data in the cache, and so are happy to disable writing of any cache data back to disk at all. Baically what they want is an in memory only shared cache. The best way to do that is to use a &quot;tmpfs&quot; filesystem and put all cache files on there.</p>
<p>For instance, all our machines have a /tmpfs mount point that we create in /etc/fstab as:</p>

<pre>  none /tmpfs tmpfs defaults,noatime,size=1000M 0 0
</pre>
<p>And we put all our cache files on there. The tmpfs filesystem is smart enough to only use memory as required by files actually on the tmpfs, so making it 1G in size doesn't actually use 1G of memory, it only uses as much as the cache files we put on it. In all cases, we ensure that we never run out of real memory, so the cache files effectively act just as named access points to shared memory.</p>
<p>If you do put the cache file on a filesystem backed by a real disk, in Linux you have some control over how the OS writes those pages back using a number of parameters in /proc/sys/vm</p>

<pre>  dirty_background_ratio
  dirty_expire_centisecs
  dirty_ratio
  dirty_writeback_centisecs
</pre>
<p>How you tune these depends heavily on your setup.</p>
<p>Some people have suggested using anonymous mmaped memory. Unfortunately we need a file descriptor to do the fcntl locking on, so we'd have to create a separate file on a filesystem somewhere anyway. It seems easier to just create an explicit &quot;tmpfs&quot; filesystem.</p> <h2>PAGE SIZE AND KEY/VALUE LIMITS</h2>
<p>To reduce lock contention, Cache::FastMmap breaks up the file into pages. When you get/set a value, it hashes the key to get a page, then locks that page, and uses a hash table within the page to get/store the actual key/value pair.</p>
<p>One consequence of this is that you cannot store values larger than a page in the cache at all. Attempting to store values larger than a page size will fail (the <b>set()</b> function will return false).</p>
<p>Also keep in mind that each page has it's own hash table, and that we store the key and value data of each item. So if you are expecting to store large values and/or keys in the cache, you should use page sizes that are definitely larger than your largest key + value size + a few kbytes for the overhead.</p> <h2>USAGE</h2>
<p>Because the cache uses shared memory through an mmap'd file, you have to make sure each process connects up to the file. There's probably two main ways to do this:</p>
<ul> <li>Create the cache in the parent process, and then when it forks, each child will inherit the same file descriptor, mmap'ed memory, etc and just work. This is the recommended way. (BEWARE: This only works under UNIX as Win32 has no concept of forking)</li> <li>Explicitly connect up in each forked child to the share file. In this case, make sure the file already exists and the children connect with init_file =&gt; 0 to avoid deleting the cache contents and possible race corruption conditions. Also be careful that multiple children may race to create the file at the same time, each overwriting and corrupting content. Use a separate lock file if you must to ensure only one child creates the file. (This is the only possible way under Win32)</li>
</ul>
<p>The first way is usually the easiest. If you're using the cache in a Net::Server based module, you'll want to open the cache in the &quot;pre_loop_hook&quot;, because that's executed before the fork, but after the process ownership has changed and any chroot has been done.</p>
<p>In mod_perl, just open the cache at the global level in the appropriate module, which is executed as the server is starting and before it starts forking children, but you'll probably want to chmod or chown the file to the permissions of the apache process.</p> <h2>RELIABILITY</h2>
<p>Cache::FastMmap is being used in an extensive number of systems at www.fastmail.com and is regarded as extremely stable and reliable. Development has in general slowed because there are currently no known bugs and no additional needed features at this time.</p> <h2>METHODS</h2>
<dl> 
<dt><i>new(%Opts)</i></dt> 
<dd>Create a new Cache::FastMmap object. <p>Basic global parameters are:</p> </dd>
</dl> <ul> <li><b>share_file</b> <p>File to mmap for sharing of data. default on unix: /tmp/sharefile-$pid-$time-$random default on windows: %TEMP%\sharefile-$pid-$time-$random</p> </li> <li><b>init_file</b> <p>Clear any existing values and re-initialise file. Useful to do in a parent that forks off children to ensure that file is empty at the start (default: 0)</p> <p><b>Note:</b> This is quite important to do in the parent to ensure a consistent file structure. The shared file is not perfectly transaction safe, and so if a child is killed at the wrong instant, it might leave the cache file in an inconsistent state.</p> </li> <li><b>serializer</b> <p>Use a serialization library to serialize perl data structures before storing in the cache. If not set, the raw value in the variable passed to <b>set()</b> is stored as a string. You must set this if you want to store anything other than basic scalar values. Supported values are:</p>  <pre>  ''         for none
  'storable' for 'Storable'
  'sereal'   for 'Sereal'
  'json'     for 'JSON'
  [ $s, $d ] for custom serializer/de-serializer
    </pre> <p>If this parameter has a value the module will attempt to load the associated package and then use the API of that package to serialize data before storing in the cache, and deserialize it upon retrieval from the cache. (default: 'storable')</p> <p>You can use a custom serializer/de-serializer by passing an array-ref with two values. The first should be a subroutine reference that takes the data to serialize as a single argument and returns an octet stream to store. The second should be a subroutine reference that takes the octet stream as a single argument and returns the original data structure.</p> <p>One thing to note, the data structure passed to the serializer is always a *scalar* reference to the original data passed in to the -&gt;set(...) call. If your serializer doesn't support that, you might need to dereference it first before storing, but rembember to return a reference again in the de-serializer.</p> <p>(Note: Historically this module only supported a boolean value for the `raw_values` parameter and defaulted to 0, which meant it used Storable to serialze all values.)</p> </li> <li><b>raw_values</b> <p>Deprecated. Use <b>serializer</b> above</p> </li> <li><b>compressor</b> <p>Compress the value (but not the key) before storing into the cache, using the compression package identified by the value of the parameter. Supported values are:</p>  <pre>  'zlib'     for 'Compress::Zlib'
  'lz4'      for 'Compress::LZ4'
  'snappy'   for 'Compress::Snappy'
  [ $c, $d ] for custom compressor/de-compressor
    </pre> <p>If this parameter has a value the module will attempt to load the associated package and then use the API of that package to compress data before storing in the cache, and uncompress it upon retrieval from the cache. (default: undef)</p> <p>You can use a custom compressor/de-compressor by passing an array-ref with two values. The first should be a subroutine reference that takes the data to compress as a single octet stream argument and returns an octet stream to store. The second should be a subroutine reference that takes the compressed octet stream as a single argument and returns the original uncompressed data.</p> <p>(Note: Historically this module only supported a boolean value for the `compress` parameter and defaulted to use Compress::Zlib. The note for the old `compress` parameter stated: &quot;Some initial testing shows that the uncompressing tends to be very fast, though the compressing can be quite slow, so it's probably best to use this option only if you know values in the cache are long-lived and have a high hit rate.&quot;</p> <p>Comparable test results for the other compression tools are not yet available; submission of benchmarks welcome. However, the documentation for the 'Snappy' library (http://google.github.io/snappy/) states: For instance, compared to the fastest mode of zlib, Snappy is an order of magnitude faster for most inputs, but the resulting compressed files are anywhere from 20% to 100% bigger. )</p> </li> <li><b>compress</b> <p>Deprecated. Please use <b>compressor</b>, see above.</p> </li> <li><b>enable_stats</b> <p>Enable some basic statistics capturing. When enabled, every read to the cache is counted, and every read to the cache that finds a value in the cache is also counted. You can then retrieve these values via the <b>get_statistics()</b> call. This causes every read action to do a write on a page, which can cause some more IO, so it's disabled by default. (default: 0)</p> </li> <li><b>expire_time</b> <p>Maximum time to hold values in the cache in seconds. A value of 0 means does no explicit expiry time, and values are expired only based on LRU usage. Can be expressed as 1m, 1h, 1d for minutes/hours/days respectively. (default: 0)</p> </li>
</ul> <p>You may specify the cache size as:</p>
<dl> 
<dt>•</dt> 
<dd><b>cache_size</b> <p>Size of cache. Can be expresses as 1k, 1m for kilobytes or megabytes respectively. Automatically guesses page size/page count values.</p> </dd>
</dl> <p>Or specify explicit page size/page count values. If none of these are specified, the values page_size = 64k and num_pages = 89 are used.</p>
<ul> <li><b>page_size</b> <p>Size of each page. Must be a power of 2 between 4k and 1024k. If not, is rounded to the nearest value.</p> </li> <li><b>num_pages</b> <p>Number of pages. Should be a prime number for best hashing</p> </li>
</ul> <p>The cache allows the use of callbacks for reading/writing data to an underlying data store.</p>
<ul> <li><b>context</b> <p>Opaque reference passed as the first parameter to any callback function if specified</p> </li> <li><b>read_cb</b> <p>Callback to read data from the underlying data store. Called as:</p>  <pre>  $read_cb-&gt;($context, $Key)
    </pre> <p>Should return the value to use. This value will be saved in the cache for future retrievals. Return undef if there is no value for the given key</p> </li> <li><b>write_cb</b> <p>Callback to write data to the underlying data store. Called as:</p>  <pre>  $write_cb-&gt;($context, $Key, $Value, $ExpiryTime)
    </pre> <p>In 'write_through' mode, it's always called as soon as a <i>set(...)</i> is called on the Cache::FastMmap class. In 'write_back' mode, it's called when a value is expunged from the cache if it's been changed by a <i>set(...)</i> rather than read from the underlying store with the <i>read_cb</i> above.</p> <p>Note: Expired items do result in the <i>write_cb</i> being called if 'write_back' caching is enabled and the item has been changed. You can check the $ExpiryTime against time() if you only want to write back values which aren't expired.</p> <p>Also remember that <i>write_cb</i> may be called in a different process to the one that placed the data in the cache in the first place</p> </li> <li><b>delete_cb</b> <p>Callback to delete data from the underlying data store. Called as:</p>  <pre>  $delete_cb-&gt;($context, $Key)
    </pre> <p>Called as soon as <i>remove(...)</i> is called on the Cache::FastMmap class</p> </li> <li><b>cache_not_found</b> <p>If set to true, then if the <i>read_cb</i> is called and it returns undef to say nothing was found, then that information is stored in the cache, so that next time a <i>get(...)</i> is called on that key, undef is returned immediately rather than again calling the <i>read_cb</i></p> </li> <li><b>write_action</b> <p>Either 'write_back' or 'write_through'. (default: write_through)</p> </li> <li><b>allow_recursive</b> <p>If you're using a callback function, then normally the cache is not re-enterable, and attempting to call a get/set on the cache will cause an error. By setting this to one, the cache will unlock any pages before calling the callback. During the unlock time, other processes may change data in current cache page, causing possible unexpected effects. You shouldn't set this unless you know you want to be able to recall to the cache within a callback. (default: 0)</p> </li> <li><b>empty_on_exit</b> <p>When you have 'write_back' mode enabled, then you really want to make sure all values from the cache are expunged when your program exits so any changes are written back.</p> <p>The trick is that we only want to do this in the parent process, we don't want any child processes to empty the cache when they exit. So if you set this, it takes the PID via $$, and only calls empty in the DESTROY method if $$ matches the pid we captured at the start. (default: 0)</p> </li> <li><b>unlink_on_exit</b> <p>Unlink the share file when the cache is destroyed.</p> <p>As with empty_on_exit, this will only unlink the file if the DESTROY occurs in the same PID that the cache was created in so that any forked children don't unlink the file.</p> <p>This value defaults to 1 if the share_file specified does not already exist. If the share_file specified does already exist, it defaults to 0.</p> </li> <li><b>catch_deadlocks</b> <p>Sets an alarm(10) before each page is locked via fcntl(F_SETLKW) to catch any deadlock. This used to be the default behaviour, but it's not really needed in the default case and could clobber sub-second Time::HiRes alarms setup by other code. Defaults to 0.</p> </li>
</ul> 
<dl> 
<dt><i>get($Key, [ \%Options ])</i></dt> 
<dd>Search cache for given Key. Returns undef if not found. If <i>read_cb</i> specified and not found, calls the callback to try and find the value for the key, and if found (or 'cache_not_found' is set), stores it into the cache and returns the found value. <p><i>%Options</i><i></i> is optional, and is used by <b>get_and_set()</b> to control the locking behaviour. For now, you should probably ignore it unless you read the code to understand how it works</p> </dd> 
<dt><i>set($Key, </i><i>$Value</i><i>, [ \%Options ])</i></dt> 
<dd>Store specified key/value pair into cache <p><i>%Options</i><i></i> is optional. If it's not a hash reference, it's assumed to be an explicit expiry time for the key being set, this is to make <b>set()</b> compatible with the Cache::Cache interface</p> <p>If a hash is passed, the only useful entries right now are expire_on to set an explicit expiry time for this entry (epoch seconds), or expire_time to set an explicit relative future expiry time for this entry in seconds/minutes/days in the same format as passed to the new constructor.</p> <p>Some other options are used internally, such as by <b>get_and_set()</b> to control the locking behaviour. For now, you should probably ignore it unless you read the code to understand how it works</p> <p>This method returns true if the value was stored in the cache, false otherwise. See the PAGE SIZE AND KEY/VALUE LIMITS section for more details.</p> </dd> 
<dt><i>get_and_set($Key, </i><i>$AtomicSub</i><i>)</i></dt> 
<dd>Atomically retrieve and set the value of a Key. <p>The page is locked while retrieving the $Key and is unlocked only after the value is set, thus guaranteeing the value does not change between the get and set operations.</p> <p>$AtomicSub is a reference to a subroutine that is called to calculate the new value to store. $AtomicSub gets $Key, the current value from the cache, and an options hash as paramaters. Currently the only option passed is the expire_on of the item.</p> <p>It should return the new value to set in the cache for the given $Key, and an optional hash of arguments in the same format as would be passed to a set() call.</p> <p>If $AtomicSub returns an empty list, no value is stored back in the cache. This avoids updating the expiry time on an entry if you want to do a &quot;get if in cache, store if not present&quot; type callback.</p> <p>For example:</p> </dd>
</dl> <ul> <li>To atomically increment a value in the cache  <pre>  $Cache-&gt;get_and_set($Key, sub { return $_[1]+1; });
    </pre> </li> <li>To add an item to a cached list and set the expiry time depending on the size of the list  <pre>  $Cache-&gt;get_and_set($Key, sub ($, $v) {
    push @$v, $item;
    return ($v, { expire_time =&gt; @$v &gt; 2 ? '10s' : '2m' });
  });
    </pre> </li> <li>To update a counter, but maintain the original expiry time  <pre>  $Cache-&gt;get_and_set($Key, sub {
    return ($_[1]+1, { expire_on =&gt; $_[2]-&gt;{expire_on} );
  });
    </pre> </li>
</ul> <p>In scalar context the return value from get_and_set(), is the *new* value stored back into the cache.</p>
<p>In list context, a two item array is returned; the new value stored back into the cache and a boolean that's true if the value was stored in the cache, false otherwise. See the PAGE SIZE AND KEY/VALUE LIMITS section for more details.</p>
<p>Notes:</p>
<ul> <li>Do not perform any get/set operations from the callback sub, as these operations lock the page and you may end up with a dead lock!</li> <li>If your sub does a die/throws an exception, the page will correctly be unlocked (1.15 onwards)</li>
</ul> 
<dl> 
<dt><i>exists($Key)</i></dt> 
<dd>Search cache for given Key. Returns false if not found or true if found. This will *not* call the <i>read_cb</i> if not found. <p>This is also an optimisation over get() as it will not uncompress or deserialize the value if found in the cache.</p> </dd> 
<dt><i>remove($Key, [ \%Options ])</i></dt> 
<dd>Delete the given key from the cache <p><i>%Options</i><i></i> is optional, and is used by <b>get_and_remove()</b> to control the locking behaviour. For now, you should probably ignore it unless you read the code to understand how it works</p> </dd> 
<dt><i>get_and_remove($Key)</i></dt> 
<dd>Atomically retrieve value of a Key while removing it from the cache. <p>The page is locked while retrieving the $Key and is unlocked only after the value is removed, thus guaranteeing the value stored by someone else isn't removed by us.</p> </dd> 
<dt><i>expire($Key)</i></dt> 
<dd>Explicitly expire the given $Key. For a cache in write-back mode, this will cause the item to be written back to the underlying store if dirty, otherwise it's the same as removing the item.</dd> 
<dt><b><i>clear()</i></b><i></i></dt> 
<dd>Clear all items from the cache <p>Note: If you're using callbacks, this has no effect on items in the underlying data store. No delete callbacks are made</p> </dd> 
<dt><b><i>purge()</i></b><i></i></dt> 
<dd>Clear all expired items from the cache <p>Note: If you're using callbacks, this has no effect on items in the underlying data store. No delete callbacks are made, and no write callbacks are made for the expired data</p> </dd> 
<dt><i>empty($OnlyExpired)</i></dt> 
<dd>Empty all items from the cache, or if $OnlyExpired is true, only expired items. <p>Note: If 'write_back' mode is enabled, any changed items are written back to the underlying store. Expired items are written back to the underlying store as well.</p> </dd> 
<dt><i>get_keys($Mode)</i></dt> 
<dd>Get a list of keys/values held in the cache. May immediately be out of date because of the shared access nature of the cache <p>If $Mode == 0, an array of keys is returned</p> <p>If $Mode == 1, then an array of hashrefs, with 'key', 'last_access', 'expire_on' and 'flags' keys is returned</p> <p>If $Mode == 2, then hashrefs also contain 'value' key</p> </dd> 
<dt><i>get_statistics($Clear)</i></dt> 
<dd>Returns a two value list of (nreads, nreadhits). This only works if you passed enable_stats in the constructor <p>nreads is the total number of read attempts done on the cache since it was created</p> <p>nreadhits is the total number of read attempts done on the cache since it was created that found the key/value in the cache</p> <p>If $Clear is true, the values are reset immediately after they are retrieved</p> </dd> 
<dt><i>multi_get($PageKey, [ </i><i>$Key1</i><i>, </i><i>$Key2</i><i>, ... ])</i></dt> 
<dd>The two multi_xxx routines act a bit differently to the other routines. With the multi_get, you pass a separate PageKey value and then multiple keys. The PageKey value is hashed, and that page locked. Then that page is searched for each key. It returns a hash ref of Key =&gt; Value items found in that page in the cache. <p>The main advantage of this is just a speed one, if you happen to need to search for a lot of items on each call.</p> <p>For instance, say you have users and a bunch of pieces of separate information for each user. On a particular run, you need to retrieve a sub-set of that information for a user. You could do lots of <b>get()</b> calls, or you could use the 'username' as the page key, and just use one <b>multi_get()</b> and <b>multi_set()</b> call instead.</p> <p>A couple of things to note:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>This makes <b>multi_get()</b>/<b>multi_set()</b> and <b>get()</b>/<b>set()</b> incompatible. Don't mix calls to the two, because you won't find the data you're expecting</dd> 
<dt>2.</dt> 
<dd>The writeback and callback modes of operation do not work with <b>multi_get()</b>/<b>multi_set()</b>. Don't attempt to use them together.</dd>
</dl> 
<dl> 
<dt><i>multi_set($PageKey, { </i><i>$Key1</i><i> =</i> $Value1, $Key2 =&gt; $Value2, ... }, [ \%Options ])&gt;</dt> 
<dd>Store specified key/value pair into cache</dd>
</dl> <h2>INTERNAL METHODS</h2>
<dl> 
<dt><i>_expunge_all($Mode, </i><i>$WB</i><i>)</i></dt> 
<dd>Expunge all items from the cache <p>Expunged items (that have not expired) are written back to the underlying store if write_back is enabled</p> </dd> 
<dt><i>_expunge_page($Mode, </i><i>$WB</i><i>, </i><i>$Len</i><i>)</i></dt> 
<dd>Expunge items from the current page to make space for $Len bytes key/value items <p>Expunged items (that have not expired) are written back to the underlying store if write_back is enabled</p> </dd>
</dl> <h2>INCOMPATIBLE CHANGES</h2>
<dl> 
<dt>•</dt> 
<dd>From 1.15</dd>
</dl> <ul> <li>Default share_file name is no-longer /tmp/sharefile, but /tmp/sharefile-$pid-$time. This ensures that different runs/processes don't interfere with each other, but means you may not connect up to the file you expect. You should be choosing an explicit name in most cases. <p>On Unix systems, you can pass in the environment variable TMPDIR to override the default directory of /tmp</p> </li> <li>The new option unlink_on_exit defaults to true if you pass a filename for the share_file which doesn't already exist. This means if you have one process that creates the file, and another that expects the file to be there, by default it won't be. <p>Otherwise the defaults seem sensible to cleanup unneeded share files rather than leaving them around to accumulate.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>From 1.29</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Default share_file name is no longer /tmp/sharefile-$pid-$time but /tmp/sharefile-$pid-$time-$random.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>From 1.31</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Before 1.31, if you were using raw_values =&gt; 0 mode, then the write_cb would be called with raw frozen data, rather than the thawed object. From 1.31 onwards, it correctly calls write_cb with the thawed object value (eg what was passed to the -&gt;<b>set()</b> call in the first place)</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>From 1.36</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Before 1.36, an alarm(10) would be set before each attempt to lock a page. The only purpose of this was to detect deadlocks, which should only happen if the Cache::FastMmap code was buggy, or a callback function in <b>get_and_set()</b> made another call into Cache::FastMmap. <p>However this added unnecessary extra system calls for every lookup, and for users using Time::HiRes, it could clobber any existing alarms that had been set with sub-second resolution.</p> <p>So this has now been made an optional feature via the catch_deadlocks option passed to new.</p> </dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>From 1.52</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The term expire_time was overloaded in the code to sometimes mean a relative future time (e.g. as passed to new constructor) or an absolute unix epoch (e.g. as returned from <b>get_keys</b>(2)). <p>To avoid this confusion, the code now uses expire_time to always means a relative future time, and expire_on to mean an absolute epoch time. You can use either as an optional argument to a <b>set()</b> call.</p> <p>Since expire_time was used in the constructor and is likely more commonly used, I changed the result of <b>get_keys</b>(2) so it now returns expire_on rather than expire_time.</p> </dd>
</dl>  <h2>SEE ALSO</h2>
<p>MLDBM::Sync, IPC::MM, Cache::FileCache, Cache::SharedMemoryCache, DBI, Cache::Mmap, BerkeleyDB</p>
<p>Latest news/details can also be found at:</p>
<p>&lt;http://cpan.robm.fastmail.fm/cachefastmmap/&gt;</p>
<p>Available on github at:</p>
<p>&lt;https://github.com/robmueller/cache-fastmmap/&gt;</p> <h2>AUTHOR</h2>
<p>Rob Mueller &lt;mailto:cpan@robm.fastmail.fm&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2017 by FastMail Pty Ltd</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
