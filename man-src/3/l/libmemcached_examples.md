---

title: "libmemcached_examples(3)"
name: "libmemcached_examples"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmemcached_examples/"
description: "libmemcached_examples – libmemcached Documentation"
---

<p>libmemcached_examples – libmemcached Documentation</p>
<p>Examples for libmemcached</p> <h2>DESCRIPTION</h2>
<p>For full examples, test cases are found in tests/*.c in the main distribution. These are always up to date, and are used for each test run of the library.</p> <h2>CONNECTING TO SERVERS</h2> 
<pre>const char *config_string =
  &quot;--SERVER=host10.example.com &quot;
  &quot;--SERVER=host11.example.com &quot;
  &quot;--SERVER=host10.example.com&quot;;
memcached_st *memc= memcached(config_string, strlen(config_string);
{
  // ...
}
 memcached_free(memc);
</pre>
<p>In the above code you create a <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; object with three server by making use of <b>memcached_create()</b> &lt;#_CPPv416memcached_createP12memcached_st&gt;.</p> <h2>CREATING A POOL OF SERVERS</h2> 
<pre>const char *config_string =
  &quot;--SERVER=host10.example.com &quot;
  &quot;--SERVER=host11.example.com &quot;
  &quot;--SERVER=host10.example.com&quot;;
memcached_pool_st* pool= memcached_pool(config_string, strlen(config_string));
memcached_return_t rc;
memcached_st *memc= memcached_pool_pop(pool, false, &amp;rc);
// .... do work
/*
  Release the memc_ptr that was pulled from the pool
*/
memcached_pool_push(pool, memc);
/*
  Destroy the pool.
*/
memcached_pool_destroy(pool);
</pre>
<p>In the above code you create a <b>memcached_pool_st</b> &lt;#_CPPv417memcached_pool_st&gt; object with three server by making use of <b>memcached_pool()</b> &lt;#_CPPv414memcached_poolPKc6size_t&gt;.</p>
<p>When <b>memcached_pool_destroy()</b> &lt;#_CPPv422memcached_pool_destroyP17memcached_pool_st&gt; all memory will be released that is associated with the pool.</p> <h2>ADDING A VALUE TO THE SERVER</h2> 
<pre>char *key= &quot;foo&quot;;
char *value= &quot;value&quot;;
time_t expires = 0;
uint32_t flags = 0;
memcached_return_t rc = memcached_set(memc,
                                     key, strlen(key),
                                     value, value_length,
                                     expires, flags);
if (rc != MEMCACHED_SUCCESS)
{
    // handle failure
}
</pre>
<p>It is best practice to always look at the return value of any operation.</p> <h2>FETCHING MULTIPLE VALUES</h2> 
<pre>memcached_return_t rc;
char *keys[]= {&quot;fudge&quot;, &quot;son&quot;, &quot;food&quot;};
size_t key_length[]= {5, 3, 4};
unsigned int x;
uint32_t flags;
char return_key[MEMCACHED_MAX_KEY];
size_t return_key_length;
char *return_value;
size_t return_value_length;
rc= memcached_mget(memc, keys, key_length, 3);
x= 0;
while ((return_value= memcached_fetch(memc, return_key, &amp;return_key_length,
                                 &amp;return_value_length, &amp;flags, &amp;rc)))
{
    free(return_value);
    x++;
}
</pre>
<p>Notice that you freed values returned from memcached_fetch(). The define <b>MEMCACHED_MAX_KEY</b> is provided for usage.</p> <h2>SEE ALSO</h2> <p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b></p>
