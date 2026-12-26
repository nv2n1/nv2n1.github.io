---
title: "vmod_directors(3)"
name: "vmod_directors"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vmod_directors/"
description: "vmod_directors – Varnish Directors Module"
---

<p>vmod_directors - Varnish Directors Module</p> <h2>SYNOPSIS</h2>
<pre><code>import directors [as name] [from "path"]
new xround_robin = directors.round_robin()
    VOID xround_robin.add_backend(BACKEND)
    VOID xround_robin.remove_backend(BACKEND)
    BACKEND xround_robin.backend()
new xfallback = directors.fallback(BOOL sticky)
    VOID xfallback.add_backend(BACKEND)
    VOID xfallback.remove_backend(BACKEND)
    BACKEND xfallback.backend()
new xrandom = directors.random()
    VOID xrandom.add_backend(BACKEND, REAL)
    VOID xrandom.remove_backend(BACKEND)
    BACKEND xrandom.backend()
new xhash = directors.hash()
    VOID xhash.add_backend(BACKEND, REAL weight)
    VOID xhash.remove_backend(BACKEND)
    BACKEND xhash.backend(STRING)
new xshard = directors.shard()
    VOID xshard.set_warmup(REAL probability)
    VOID xshard.set_rampup(DURATION duration)
    VOID xshard.associate(BLOB param)
    BOOL xshard.add_backend(BACKEND backend, [STRING ident], [DURATION rampup], [REAL weight])
    BOOL xshard.remove_backend([BACKEND backend], [STRING ident])
    BOOL xshard.clear()
    BOOL xshard.reconfigure(INT replicas)
    INT xshard.key(STRING)
    BACKEND xshard.backend([ENUM by], [INT key], [BLOB key_blob], [INT alt], [REAL warmup], [BOOL rampup], [ENUM healthy], [BLOB param], [ENUM resolve])
    VOID xshard.debug(INT)
new xshard_param = directors.shard_param()
    VOID xshard_param.clear()
    VOID xshard_param.set([ENUM by], [INT key], [BLOB key_blob], [INT alt], [REAL warmup], [BOOL rampup], [ENUM healthy])
    STRING xshard_param.get_by()
    INT xshard_param.get_key()
    INT xshard_param.get_alt()
    REAL xshard_param.get_warmup()
    BOOL xshard_param.get_rampup()
    STRING xshard_param.get_healthy()
    BLOB xshard_param.use()
BACKEND lookup(STRING)</code></pre><h2>DESCRIPTION</h2>
<p><i>vmod_directors</i> enables backend load balancing in Varnish.</p>
<p>The module implements load balancing techniques, and also serves as an example on how one could extend the load balancing capabilities of Varnish.</p>
<p>To enable load balancing you must import this vmod (directors).</p>
<p>Then you define your backends. Once you have the backends declared you can add them to a director. This happens in executed VCL code. If you want to emulate the previous behavior of Varnish 3.0 you can just initialize the directors in <b>vcl_init{}</b>, like this:</p> 
<pre>sub vcl_init {
    new vdir = directors.round_robin();
    vdir.add_backend(backend1);
    vdir.add_backend(backend2);
}
</pre>
<p>As you can see there is nothing keeping you from manipulating the directors elsewhere in VCL. So, you could have VCL code that would add more backends to a director when a certain URL is called.</p>
<p>Note that directors can use other directors as backends.</p> <h3>new xround_robin = directors.round_robin()</h3>
<p>Create a round robin director.</p>
<p>This director will pick backends in a round robin fashion.</p>
<p>Example:</p> 
<pre>new vdir = directors.round_robin();
</pre>
<h3>VOID xround_robin.add_backend(BACKEND)</h3>
<p>Add a backend to the round-robin director.</p>
<p>Example:</p> 
<pre>vdir.add_backend(backend1);
</pre>
<h3>VOID xround_robin.remove_backend(BACKEND)</h3>
<p>Remove a backend from the round-robin director.</p>
<p>Example:</p> 
<pre>vdir.remove_backend(backend1);
</pre>
<h3>BACKEND xround_robin.backend()</h3>
<p>Pick a backend from the director.</p>
<p>Example:</p> 
<pre>set req.backend_hint = vdir.backend();
</pre>
<h3>new xfallback = directors.fallback(BOOL sticky=0)</h3>
<p>Create a fallback director.</p>
<p>A fallback director will try each of the added backends in turn, and return the first one that is healthy.</p>
<p>If <i>sticky</i> is set to <b>true</b>, the director will keep using the healthy backend, even if a higher-priority backend becomes available. Once the whole backend list is exhausted, it'll start over at the beginning.</p>
<p>Example:</p> 
<pre>new vdir = directors.fallback();
</pre>
<h3>VOID xfallback.add_backend(BACKEND)</h3>
<p>Add a backend to the director.</p>
<p>Note that the order in which this is done matters for the fallback director.</p>
<p>Example:</p> 
<pre>vdir.add_backend(backend1);
</pre>
<h3>VOID xfallback.remove_backend(BACKEND)</h3>
<p>Remove a backend from the director.</p>
<p>Example:</p> 
<pre>vdir.remove_backend(backend1);
</pre>
<h3>BACKEND xfallback.backend()</h3>
<p>Pick a backend from the director.</p>
<p>Example:</p> 
<pre>set req.backend_hint = vdir.backend();
</pre>
<h3>new xrandom = directors.random()</h3>
<p>Create a random backend director.</p>
<p>The random director distributes load over the backends using a weighted random probability distribution.</p>
<p>The &quot;testable&quot; random generator in varnishd is used, which enables deterministic tests to be run (See: <b>d00004.vtc</b>).</p>
<p>Example:</p> 
<pre>new vdir = directors.random();
</pre>
<h3>VOID xrandom.add_backend(BACKEND, REAL)</h3>
<p>Add a backend to the director with a given weight.</p>
<p>Each backend will receive approximately 100 * (weight / (sum(all_added_weights))) per cent of the traffic sent to this director.</p>
<p>Example:</p> 
<pre># 2/3 to backend1, 1/3 to backend2.
vdir.add_backend(backend1, 10.0);
vdir.add_backend(backend2, 5.0);
</pre>
<h3>VOID xrandom.remove_backend(BACKEND)</h3>
<p>Remove a backend from the director.</p>
<p>Example:</p> 
<pre>vdir.remove_backend(backend1);
</pre>
<h3>BACKEND xrandom.backend()</h3>
<p>Pick a backend from the director.</p>
<p>Example:</p> 
<pre>set req.backend_hint = vdir.backend();
</pre>
<h3>new xhash = directors.hash()</h3>
<p>Create a hashing backend director.</p>
<p>The director chooses the backend server by computing a hash/digest of the string given to xhash.backend().</p>
<p>Commonly used with <b>client.ip</b> or a session cookie to get sticky sessions.</p>
<p>Example:</p> 
<pre>new vdir = directors.hash();
</pre>
<h3>VOID xhash.add_backend(BACKEND, REAL weight=1.0)</h3>
<p>Add a backend to the director with a certain weight.</p>
<p>Weight is used as in the random director. Recommended and default value is 1.0 unless you have special needs.</p>
<p>Example:</p> 
<pre>vdir.add_backend(normal_backend);
vdir.add_backend(larger_backend, 1.5);
</pre>
<h3>VOID xhash.remove_backend(BACKEND)</h3>
<p>Remove a backend from the director.</p> <dl> 
<dt><b>Example::</b></dt> 
<dd>vdir.remove_backend(larger_backend);</dd>
</dl><h3>BACKEND xhash.backend(STRING)</h3>
<p>Pick a backend from the hash director.</p>
<p>Use the string or list of strings provided to pick the backend.</p> <dl> 
<dt><b>Example::</b></dt> 
<dd># pick a backend based on the cookie header from the client set req.backend_hint = vdir.backend(req.http.cookie);</dd>
</dl><h3>new xshard = directors.shard()</h3>
<p>Create a shard director.</p> <h3>Introduction</h3>
<p>The shard director selects backends by a key, which can be provided directly or derived from strings. For the same key, the shard director will always return the same backend, unless the backend configuration or health state changes. Conversely, for differing keys, the shard director will likely choose different backends. In the default configuration, unhealthy backends are not selected.</p>
<p>The shard director resembles the hash director, but its main advantage is that, when the backend configuration or health states change, the association of keys to backends remains as stable as possible.</p>
<p>In addition, the rampup and warmup features can help to further improve user-perceived response times.</p> <h3>Sharding</h3>
<p>This basic technique allows for numerous applications like optimizing backend server cache efficiency, Varnish clustering or persisting sessions to servers without keeping any state, and, in particular, without the need to synchronize state between nodes of a cluster of Varnish servers:</p> <ul> <li>Many applications use caches for data objects, so, in a cluster of application servers, requesting similar objects from the same server may help to optimize efficiency of such caches. <p>For example, sharding by URL or some <i>id</i> component of the url has been shown to drastically improve the efficiency of many content management systems.</p> </li> <li>As special case of the previous example, in clusters of Varnish servers without additional request distribution logic, each cache will need store all hot objects, so the effective cache size is approximately the smallest cache size of any server in the cluster. <p>Sharding allows to segregate objects within the cluster such that each object is only cached on one of the servers (or on one primary and one backup, on a primary for long and others for short etc...). Effectively, this will lead to a cache size in the order of the sum of all individual caches, with the potential to drastically increase efficiency (scales by the number of servers).</p> </li> <li>Another application is to implement persistence of backend requests, such that all requests sharing a certain criterion (such as an IP address or session ID) get forwarded to the same backend server.</li>
</ul><p>When used with clusters of varnish servers, the shard director will, if otherwise configured equally, make the same decision on all servers. In other words, requests sharing a common criterion used as the shard key will be balanced onto the same backend server(s) no matter which Varnish server handles the request.</p>
<p>The drawbacks are:</p> <ul> <li>the distribution of requests depends on the number of requests per key and the uniformity of the distribution of key values. In short, while this technique may lead to much better efficiency overall, it may also lead to less good load balancing for specific cases.</li> <li>When a backend server becomes unavailable, every persistence technique has to reselect a new backend server, but this technique will also switch back to the preferred server once it becomes healthy again, so when used for persistence, it is generally less stable compared to stateful techniques (which would continue to use a selected server for as long as possible (or dictated by a TTL)).</li>
</ul><h3>Method</h3>
<p>When xshard.reconfigure() is called explicitly (or implicitly at the end of any task containing reconfigurations like xshard.add_backend()), a consistent hashing circular data structure gets built from the last 32 bits of SHA256 hash values of <i>&lt;ident&gt;</i><i>&lt;n&gt;</i> (default <i>ident</i> being the backend name) for each backend and for a running number <i>n</i> from 1 to the <i>replicas</i> argument to xshard.reconfigure(). Hashing creates the seemingly random order for placement of backends on the consistent hashing ring. When xshard.add_backend() was called with a <i>weight</i> argument, <i>replicas</i> is scaled by that weight to add proportionally more copies of the that backend on the ring.</p>
<p>When xshard.backend() is called, a load balancing key gets generated unless provided. The smallest hash value in the circle is looked up that is larger than the key (searching clockwise and wrapping around as necessary). The backend for this hash value is the preferred backend for the given key.</p>
<p>If a healthy backend is requested, the search is continued linearly on the ring as long as backends found are unhealthy or all backends have been checked. The order of these &quot;alternative backends&quot; on the ring is likely to differ for different keys. Alternative backends can also be selected explicitly.</p>
<p>On consistent hashing see:</p> <ul> <li>&lt;http://www8.org/w8-papers/2a-webserver/caching/paper2.html&gt;</li> <li>&lt;http://www.audioscrobbler.net/development/ketama/&gt;</li> <li>svn://svn.audioscrobbler.net/misc/ketama</li> <li>&lt;http://en.wikipedia.org/wiki/Consistent_hashing&gt;</li>
</ul><h3>Error Reporting</h3>
<p>Failing methods should report errors to VSL with the Error tag, so when configuring the shard director, you are advised to check:</p> 
<pre>varnishlog -I Error:^vmod_directors.shard
</pre>
<p>Additional information may be provided as Notices, which can be checked using</p> <p>varnishlog -I Notice:^vmod_directors.shard</p><h3>VOID xshard.set_warmup(REAL probability=0.0)</h3>
<p>Set the default warmup probability. See the <i>warmup</i> parameter of xshard.backend(). If <i>probability</i> is 0.0 (default), warmup is disabled.</p> <h3>VOID xshard.set_rampup(DURATION duration=0)</h3>
<p>Set the default rampup duration. See <i>rampup</i> parameter of xshard.backend(). If <i>duration</i> is 0 (default), rampup is disabled.</p> <h3>VOID xshard.associate(BLOB param=0)</h3>
<p>Associate a default directors.shard_param() object or clear an association.</p>
<p>The value of the <i>param</i> argument must be a call to the xshard_param.use() method. No argument clears the association.</p>
<p>The association can be changed per backend request using the <i>param</i> argument of xshard.backend().</p> <h3>BOOL xshard.add_backend(BACKEND backend, [STRING ident], [DURATION rampup], [REAL weight])</h3> 
<pre>BOOL xshard.add_backend(
      BACKEND backend,
      [STRING ident],
      [DURATION rampup],
      [REAL weight]
)
</pre>
<p>Add a backend <i>backend</i> to the director.</p>
<p><i>ident</i>: Optionally specify an identification string for this backend, which will be hashed by xshard.reconfigure() to construct the consistent hashing ring. The identification string defaults to the backend name.</p>
<p><i>ident</i> allows to add multiple instances of the same backend.</p>
<p><i>rampup</i>: Optionally specify a specific rampup time for this backend. Otherwise, the per-director rampup time is used (see xshard.set_rampup()).</p>
<p><i>weight</i>: Optionally specify a weight to scale the xshard.reconfigure() <i>replicas</i> parameter. <i>weight</i> is limited to at least 1. Values above 10 probably do not make much sense. The effect of <i>weight</i> is also capped such that the total number of replicas does not exceed <i>UINT32_MAX</i>.</p> <h3>BOOL xshard.remove_backend([BACKEND backend], [STRING ident])</h3> 
<pre>BOOL xshard.remove_backend(
      [BACKEND backend=0],
      [STRING ident=0]
)
</pre>
<p>Remove backend(s) from the director. Either <i>backend</i> or <i>ident</i> must be specified. <i>ident</i> removes a specific instance. If <i>backend</i> is given without <i>ident</i>, all instances of this backend are removed.</p> <h3>BOOL xshard.clear()</h3>
<p>Remove all backends from the director.</p> <h3>BOOL xshard.reconfigure(INT replicas=67)</h3>
<p>Explicitly reconfigure the consistent hashing ring to reflect backend changes to become effective immediately.</p>
<p>If this method is not called explicitly, reconfiguration happens at the end of the current task (after <b>vcl_init {}</b> or when the current client or backend task is finished).</p> <h3>INT xshard.key(STRING)</h3>
<p>Convenience method to generate a sharding key for use with the <i>key</i> argument to the xshard.backend() method by hashing the given string with SHA256.</p>
<p>To generate sharding keys using other hashes, use a custom vmod like vmod blobdigest &lt;https://code.uplex.de/uplex-varnish/libvmod-blobdigest/blob/master/README.rst&gt; with the <i>key_blob</i> argument of the xshard.backend() method.</p> <h3>BACKEND xshard.backend([ENUM by], [INT key], [BLOB key_blob], [INT alt], [REAL warmup], [BOOL rampup], [ENUM healthy], [BLOB param], [ENUM resolve])</h3> 
<pre>BACKEND xshard.backend(
      [ENUM {HASH, URL, KEY, BLOB} by=HASH],
      [INT key],
      [BLOB key_blob],
      [INT alt=0],
      [REAL warmup=-1],
      [BOOL rampup=1],
      [ENUM {CHOSEN, IGNORE, ALL} healthy=CHOSEN],
      [BLOB param],
      [ENUM {NOW, LAZY} resolve]
)
</pre>
<p>Lookup a backend on the consistent hashing ring.</p>
<p>This documentation uses the notion of an order of backends for a particular shard key. This order is deterministic but seemingly random as determined by the consistent hashing algorithm and is likely to differ for different keys, depending on the number of backends and the number of replicas. In particular, the backend order referred to here is _not_ the order given when backends are added.</p> <dl> 
<dt>•</dt> 
<dd><i>by</i> how to determine the sharding key</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>HASH</b>:</dd>
</dl> <ul> <li>when called in backend context and in <b>vcl_pipe {}</b>: Use the varnish hash value as set by <b>vcl_hash{}</b></li> <li>when called in client context other than <b>vcl_pipe {}</b>: hash <b>req.url</b></li>
</ul>
<ul> <li><b>URL</b>: hash req.url / bereq.url</li> <li><b>KEY</b>: use the <i>key</i> argument</li> <li><b>BLOB</b>: use the <i>key_blob</i> argument</li>
</ul>
<ul> <li><i>key</i> lookup key with <b>by=KEY</b> <p>the xshard.key() method may come handy to generate a sharding key from custom strings.</p> </li> <li><i>key_blob</i> lookup key with <b>by=BLOB</b> <p>Currently, this uses the first 4 bytes from the given blob in network byte order (big endian), left-padded with zeros for blobs smaller than 4 bytes.</p> </li> <li><i>alt</i> alternative backend selection <p>Select the <i>alt</i>-th alternative backend for the given <i>key</i>.</p> <p>This is particularly useful for retries / restarts due to backend errors: By setting <b>alt=req.restarts</b> or <b>alt=bereq.retries</b> with healthy=ALL, another server gets selected.</p> <p>The rampup and warmup features are only active for <b>alt==0</b></p> </li> <li><i>rampup</i> slow start for servers which just went healthy <p>If <b>alt==0</b> and the chosen backend is in its rampup period, with a probability proportional to the fraction of time since the backup became healthy to the rampup period, return the next alternative backend, unless this is also in its rampup period.</p> <p>The default rampup interval can be set per shard director using the xshard.set_rampup() method or specifically per backend with the xshard.add_backend() method.</p> </li> <li><i>warmup</i> probabilistic alternative server selection <p>possible values: -1, 0..1</p> <p><b>-1</b>: use the warmup probability from the director definition</p> <p>Only used for <b>alt==0</b>: Sets the ratio of requests (0.0 to 1.0) that goes to the next alternate backend to warm it up when the preferred backend is healthy. Not active if any of the preferred or alternative backend are in rampup.</p> <p><b>warmup=0.5</b> is a convenient way to spread the load for each key over two backends under normal operating conditions.</p> </li> <li><i>healthy</i></li>
</ul> <ul> <li>CHOSEN: Return a healthy backend if possible. <p>For <b>alt==0</b>, return the first healthy backend or none.</p> <p>For <b>alt &gt; 0</b>, ignore the health state of backends skipped for alternative backend selection, then return the next healthy backend. If this does not exist, return the last healthy backend of those skipped or none.</p> </li> <li>IGNORE: Completely ignore backend health state <p>Just return the first or <i>alt</i>-th alternative backend, ignoring health state, <i>rampup</i> and <i>warmup</i>.</p> </li> <li>ALL: Check health state also for alternative backend selection <p>For <b>alt &gt; 0</b>, return the <i>alt</i>-th alternative backend of all those healthy, the last healthy backend found or none.</p> </li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>resolve</i> <p>default: <b>LAZY</b> in <b>vcl_init{}</b>, <b>NOW</b> otherwise</p> </dd>
</dl> <ul> <li><b>NOW</b>: look up a backend and return it. <p>Cannot be used in <b>vcl_init{}</b>.</p> </li> <li><b>LAZY</b>: return an instance of this director for later backend resolution. <p><b>LAZY</b> mode is required for referencing shard director instances, for example as backends for other directors (director layering).</p> <p>In <b>vcl_init{}</b> and on the client side, <b>LAZY</b> mode cannot be used with any other argument.</p> <p>On the backend side and in <b>vcl_pipe {}</b>, parameters from arguments or an associated parameter set affect the shard director instance for the backend request irrespective of where it is referenced.</p> </li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>param</i> <p>Use or associate a parameter set. The value of the <i>param</i> argument must be a call to the xshard_param.use() method.</p> <p>default: as set by xshard.associate() or unset.</p> </dd>
</dl> <ul> <li>for <b>resolve=NOW</b> take parameter defaults from the directors.shard_param() parameter set</li> <li>for <b>resolve=LAZY</b> associate the directors.shard_param() parameter set for this backend request <p>Implementation notes for use of parameter sets with <b>resolve=LAZY</b>:</p> </li>
</ul> <ul> <li>A <i>param</i> argument remains associated and any changes to the associated parameter set affect the sharding decision once the director resolves to an actual backend.</li> <li>If other parameter arguments are also given, they have preference and are kept even if the parameter set given by the <i>param</i> argument is subsequently changed within the same backend request.</li> <li>Each call to xshard.backend() overrides any previous call.</li>
</ul>
<h3>VOID xshard.debug(INT)</h3>
<p><i>intentionally undocumented</i></p> <h3>new xshard_param = directors.shard_param()</h3>
<p>Create a shard parameter set.</p>
<p>A parameter set allows for re-use of xshard.backend() arguments across many shard director instances and simplifies advanced use cases (e.g. shard director with custom parameters layered below other directors).</p>
<p>Parameter sets have two scopes:</p> <ul> <li>per-VCL scope defined in <b>vcl_init{}</b></li> <li>per backend request scope</li>
</ul><p>The per-VCL scope defines defaults for the per backend scope. Any changes to a parameter set in backend context and in <b>vcl_pipe {}</b> only affect the respective backend request.</p>
<p>Parameter sets cannot be used in client context except for <b>vcl_pipe {}</b>.</p>
<p>The following example is a typical use case: A parameter set is associated with several directors. Director choice happens on the client side and parameters are changed on the backend side to implement retries on alternative backends:</p> 
<pre>sub vcl_init {
  new shard_param = directors.shard_param();
  new dir_A = directors.shard();
  dir_A.add_backend(...);
  dir_A.reconfigure();
  dir_A.associate(shard_param.use()); # &lt;-- !
  new dir_B = directors.shard();
  dir_B.add_backend(...);
  dir_B.reconfigure();
  dir_B.associate(shard_param.use()); # &lt;-- !
}
sub vcl_recv {
  if (...) {
    set req.backend_hint = dir_A.backend(resolve=LAZY);
  } else {
    set req.backend_hint = dir_B.backend(resolve=LAZY);
  }
}
sub vcl_backend_fetch {
  # changes dir_A and dir_B behaviour
  shard_param.set(alt=bereq.retries, by=URL);
}
</pre>
<h3>VOID xshard_param.clear()</h3>
<p>Reset the parameter set to default values as documented for xshard.backend().</p> <ul> <li>in <b>vcl_init{}</b>, resets the parameter set default for this VCL in</li> <li>backend context and in <b>vcl_pipe {}</b>, resets the parameter set for this backend request to the VCL defaults</li>
</ul><p>Restricted to: <b>vcl_pipe</b>, <b>backend</b>, <b>housekeeping</b>.</p> <h3>VOID xshard_param.set([ENUM by], [INT key], [BLOB key_blob], [INT alt], [REAL warmup], [BOOL rampup], [ENUM healthy])</h3> 
<pre>VOID xshard_param.set(
      [ENUM {HASH, URL, KEY, BLOB} by],
      [INT key],
      [BLOB key_blob],
      [INT alt],
      [REAL warmup],
      [BOOL rampup],
      [ENUM {CHOSEN, IGNORE, ALL} healthy]
)
</pre>
<p>Change the given parameters of a parameter set as documented for xshard.backend().</p> <ul> <li>in <b>vcl_init{}</b>, changes the parameter set default for this VCL</li> <li>in backend context and in <b>vcl_pipe {}</b>, changes the parameter set for this backend request, keeping the defaults set for this VCL for unspecified arguments.</li>
</ul><p>Restricted to: <b>vcl_pipe</b>, <b>backend</b>, <b>housekeeping</b>.</p> <h3>STRING xshard_param.get_by()</h3>
<p>Get a string representation of the <i>by</i> enum argument which denotes how a shard director using this parameter object would derive the shard key. See xshard.backend().</p> <h3>INT xshard_param.get_key()</h3>
<p>Get the key which a shard director using this parameter object would use. See xshard.backend().</p> <h3>INT xshard_param.get_alt()</h3>
<p>Get the <i>alt</i> parameter which a shard director using this parameter object would use. See xshard.backend().</p> <h3>REAL xshard_param.get_warmup()</h3>
<p>Get the <i>warmup</i> parameter which a shard director using this parameter object would use. See xshard.backend().</p> <h3>BOOL xshard_param.get_rampup()</h3>
<p>Get the <i>rampup</i> parameter which a shard director using this parameter object would use. See xshard.backend().</p> <h3>STRING xshard_param.get_healthy()</h3>
<p>Get a string representation of the <i>healthy</i> enum argument which a shard director using this parameter object would use. See xshard.backend().</p> <h3>BLOB xshard_param.use()</h3>
<p>For use with the <i>param</i> argument of xshard.backend() to associate this shard parameter set with a shard director.</p>
<p>Restricted to: <b>vcl_pipe</b>, <b>backend</b>, <b>housekeeping</b>.</p> <h3>BACKEND lookup(STRING)</h3>
<p>Lookup a backend by its name.</p>
<p>Restricted to: <b>housekeeping</b>.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development of a previous version of the shard director was partly sponsored by Deutsche Telekom AG - Products &amp; Innovation.</p>
<p>Development of a previous version of the shard director was partly sponsored by BILD GmbH &amp; Co KG.</p> <h2>COPYRIGHT</h2> 
<pre>This document is licensed under the same licence as Varnish
itself. See LICENCE for details.
SPDX-License-Identifier: BSD-2-Clause
Copyright (c) 2013-2015 Varnish Software AS
Copyright 2009-2020 UPLEX - Nils Goroll Systemoptimierung
All rights reserved.
Authors: Poul-Henning Kamp &lt;phk@FreeBSD.org&gt;
         Julian Wiesener &lt;jw@uplex.de&gt;
         Nils Goroll &lt;slink@uplex.de&gt;
         Geoffrey Simmons &lt;geoff@uplex.de&gt;
SPDX-License-Identifier: BSD-2-Clause
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:
1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright
   notice, this list of conditions and the following disclaimer in the
   documentation and/or other materials provided with the distribution.
THIS SOFTWARE IS PROVIDED BY THE AUTHOR AND CONTRIBUTORS ``AS IS'' AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED.  IN NO EVENT SHALL AUTHOR OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS
OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
SUCH DAMAGE.
</pre>
