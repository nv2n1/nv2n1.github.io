---
title: "HTML::Mason::Cache::BaseCache(3)"
name: "html-mason-cache-basecache"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-cache-basecache/"
description: "HTML::Mason::Cache::BaseCache – Base cache object"
---

<p>HTML::Mason::Cache::BaseCache – Base cache object</p> <h2>DESCRIPTION</h2>
<p>This is the base module for all cache implementations used in Mason. It provides a few additional methods on top of &quot;Cache::BaseCache&quot; in Dewitt Clinton's &quot;Cache::Cache&quot; package.</p>
<p>An object of this class is returned from $m-&gt;cache.</p> <h2>METHODS</h2>
<dl> 
<dt>clear ()</dt> 
<dd>Remove all values in the cache.</dd> 
<dt>get (key, [%params])</dt> 
<dd>Returns the value associated with <i>key</i> or undef if it is non-existent or expired. This is extended with the following optional name/value parameters:</dd>
</dl> <dl> 
<dt>busy_lock =&gt; duration</dt> 
<dd>If the value has expired, set its expiration time to the current time plus <i>duration</i> (instead of removing it from the cache) before returning undef. This is used to prevent multiple processes from recomputing the same expensive value simultaneously. The <i>duration</i> may be of any form acceptable to set.</dd> 
<dt>expire_if =&gt; sub</dt> 
<dd>If the value exists and has not expired, call <i>sub</i> with the cache object as a single parameter. If <i>sub</i> returns a true value, expire the value.</dd>
</dl> 
<dl> 
<dt>get_object (key)</dt> 
<dd>Returns the underlying &quot;Cache::Object&quot; object associated with <i>key</i>. The most useful methods on this object are  <pre>    $co-&gt;get_created_at();    # when was object stored in cache
    $co-&gt;get_accessed_at();   # when was object last accessed
    $co-&gt;get_expires_at();    # when does object expire
    </pre> </dd> 
<dt>expire (key)</dt> 
<dd>Expires the value associated with <i>key</i>, if it exists. Differs from remove only in that the cache object is left around, e.g. for retrieval by get_object.</dd> 
<dt>remove (key)</dt> 
<dd>Removes the cache object associated with <i>key</i>, if it exists.</dd> 
<dt>set (key, data, [duration])</dt> 
<dd>Associates <i>data</i> with <i>key</i> in the cache. <i>duration</i> indicates the time until the value should be erased. If <i>duration</i> is unspecified, the value will never expire by time. <p><i>$expires_in</i><i></i> may be a simple number of seconds, or a string of the form &quot;[number] [unit]&quot;, e.g., &quot;10 minutes&quot;. The valid units are s, second, seconds, sec, m, minute, minutes, min, h, hour, hours, d, day, days, w, week, weeks, M, month, months, y, year, and years.</p> </dd>
</dl>
