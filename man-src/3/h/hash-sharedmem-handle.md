---
title: "Hash::SharedMem::Handle(3)"
name: "hash-sharedmem-handle"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-sharedmem-handle/"
description: "Hash::SharedMem::Handle – handle for efficient shared mutable hash"
---

<p>Hash::SharedMem::Handle – handle for efficient shared mutable hash</p> <h2>SYNOPSIS</h2>
<pre><code>    use Hash::SharedMem::Handle;
    if(Hash::SharedMem::Handle-&gt;referential_handle) { ...
    $shash = Hash::SharedMem::Handle-&gt;open($filename, "rwc");
    if($shash-&gt;is_readable) { ...
    if($shash-&gt;is_writable) { ...
    $mode = $shash-&gt;mode;
    if($shash-&gt;exists($key)) { ...
    $length = $shash-&gt;length($key);
    $value = $shash-&gt;get($key);
    $shash-&gt;set($key, $newvalue);
    $oldvalue = $shash-&gt;gset($key, $newvalue);
    if($shash-&gt;cset($key, $chkvalue, $newvalue)) { ...
    if($shash-&gt;occupied) { ...
    $count = $shash-&gt;count;
    $size = $shash-&gt;size;
    $key = $shash-&gt;key_min;
    $key = $shash-&gt;key_max;
    $key = $shash-&gt;key_ge($key);
    $key = $shash-&gt;key_gt($key);
    $key = $shash-&gt;key_le($key);
    $key = $shash-&gt;key_lt($key);
    $keys = $shash-&gt;keys_array;
    $keys = $shash-&gt;keys_hash;
    $group = $shash-&gt;group_get_hash;
    $snap_shash = $shash-&gt;snapshot;
    if($shash-&gt;is_snapshot) { ...
    $shash-&gt;idle;
    $shash-&gt;tidy;
    $tally = $shash-&gt;tally_get;
    $shash-&gt;tally_zero;
    $tally = $shash-&gt;tally_gzero;
    tie %shash, "Hash::SharedMem::Handle", $shash;
    tie %shash, "Hash::SharedMem::Handle", $filename, "rwc";
    $shash = tied(%shash);
    if(exists($shash{$key})) { ...
    $value = $shash{$key};
    $shash{$key} = $newvalue;
    $oldvalue = delete($shash{$key});</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class is a handle referring to a memory-mapped shared hash object of the kind described in Hash::SharedMem. It can be passed to the functions of that module, or the same operations can be performed by calling the methods described below. Uses of the function and method interfaces may be intermixed arbitrarily; they are completely equivalent in function. They are not equivalent in performance, however, with the method interface being somewhat slower.</p>
<p>This class also supplies a tied-hash interface to shared hashes. The tied interface is much slower than the function and method interfaces. The behaviour of a tied hash more resembles the function and method interfaces to shared hashes than it resembles the syntactically-similar use of ordinary Perl hashes. Using a non-string as a key will result in an exception, rather than stringification of the key. Using a string containing a non-octet codepoint as a key will also result in an exception, rather than merely referring to an absent hash element.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>Hash::SharedMem::Handle-&gt;referential_handle</dt> 
<dd>Returns a truth value indicating whether each shared hash handle contains a first-class reference to the shared hash to which it refers. See &quot;Filesystem referential integrity&quot; in Hash::SharedMem for discussion of the significance of this.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Hash::SharedMem::Handle-&gt;open(FILENAME, MODE)</dt> 
<dd>Opens and returns a handle referring to a shared hash object, or &quot;die&quot;s if the shared hash can't be opened as specified. See &quot;shash_open&quot; in Hash::SharedMem for details.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$shash-&gt;is_readable</dt> 
 
<dt>$shash-&gt;is_writable</dt> 
 
<dt>$shash-&gt;mode</dt> 
 
<dt>$shash-&gt;exists(KEY)</dt> 
 
<dt>$shash-&gt;getd(KEY)</dt> 
 
<dt>$shash-&gt;length(KEY)</dt> 
 
<dt>$shash-&gt;get(KEY)</dt> 
 
<dt>$shash-&gt;set(KEY, NEWVALUE)</dt> 
 
<dt>$shash-&gt;gset(KEY, NEWVALUE)</dt> 
 
<dt>$shash-&gt;cset(KEY, CHKVALUE, NEWVALUE)</dt> 
 
<dt>$shash-&gt;occupied</dt> 
 
<dt>$shash-&gt;count</dt> 
 
<dt>$shash-&gt;size</dt> 
 
<dt>$shash-&gt;key_min</dt> 
 
<dt>$shash-&gt;key_max</dt> 
 
<dt>$shash-&gt;key_ge(KEY)</dt> 
 
<dt>$shash-&gt;key_gt(KEY)</dt> 
 
<dt>$shash-&gt;key_le(KEY)</dt> 
 
<dt>$shash-&gt;key_lt(KEY)</dt> 
 
<dt>$shash-&gt;keys_array</dt> 
 
<dt>$shash-&gt;keys_hash</dt> 
 
<dt>$shash-&gt;group_get_hash</dt> 
 
<dt>$shash-&gt;snapshot</dt> 
 
<dt>$shash-&gt;is_snapshot</dt> 
 
<dt>$shash-&gt;idle</dt> 
 
<dt>$shash-&gt;tidy</dt> 
 
<dt>$shash-&gt;tally_get</dt> 
 
<dt>$shash-&gt;tally_zero</dt> 
 
<dt>$shash-&gt;tally_gzero</dt> 
<dd>These methods are each equivalent to the corresponding &quot;&quot;shash_&quot;&quot;-prefixed function in Hash::SharedMem. See that document for details.</dd>
</dl> <h2>TIE CONSTRUCTORS</h2>
<dl> 
<dt>tie(VARIABLE, &quot;Hash::SharedMem::Handle&quot;, SHASH)</dt> 
<dd><i>VARIABLE</i> must be a hash variable, and <i>SHASH</i> must be a handle referring to a shared hash object. The call binds the variable to the shared hash, so that the variable provides a view of the shared hash that resembles an ordinary Perl hash. The shared hash handle is returned.</dd> 
<dt>tie(VARIABLE, &quot;Hash::SharedMem::Handle&quot;, FILENAME, MODE)</dt> 
<dd><i>VARIABLE</i> must be a hash variable. The call opens a handle referring to a shared hash object, as described in &quot;shash_open&quot; in Hash::SharedMem, and binds the variable to the shared hash, so that the variable provides a view of the shared hash that resembles an ordinary Perl hash. The shared hash handle is returned.</dd>
</dl> <h2>TIED OPERATORS</h2>
<p>For all of these operators, the key of interest (<i>KEY</i> parameter) and values can each be any octet (Latin-1) string. Strings containing non-octets (Unicode characters above U+FF) and items other than strings cannot be used as keys or values. If a dualvar (scalar with independent string and numeric values) is supplied, only its string value will be used.</p>
<dl> 
<dt>tied(%SHASH)</dt> 
<dd>Returns the handle via which <i>%SHASH</i><i></i> is bound to the shared hash. This is a shared hash handle that can be used by calling the methods described above or by passing it to the functions of Hash::SharedMem.</dd> 
<dt>exists($SHASH{KEY})</dt> 
<dd>Returns a truth value indicating whether the specified key is currently present in the shared hash.</dd> 
<dt>$SHASH{KEY}</dt> 
<dd>Returns the value currently referenced by the specified key in the shared hash, or &quot;undef&quot; if the key is absent.</dd> 
<dt>$SHASH{KEY} = NEWVALUE</dt> 
<dd>Modifies the shared hash so that the specified key henceforth references the specified value. The new value must be a string.</dd> 
<dt>delete($SHASH{KEY})</dt> 
<dd>Modifies the shared hash so that the specified key is henceforth absent, and returns the value that the key previously referenced, or &quot;undef&quot; if the key was already absent. This swap is performed atomically.</dd> 
<dt>scalar(%SHASH)</dt> 
<dd>From Perl 5.25.3 onwards, returns the number of items that are currently in the shared hash. This matches the behaviour of untied hashes on these Perl versions. Prior to Perl 5.25.3, from Perl 5.8.3 onwards, returns a truth value indicating whether there are currently any items in the shared hash. Does not supply any additional information corresponding to the hash bucket usage information that untied hashes supply in this situation. Prior to Perl 5.8.3, returns a meaningless value, due to a limitation of the tying system. <p>If the hash is evaluated in a truth value context, with the expectation of this testing whether the shared hash is occupied, there is a performance concern. Prior to Perl 5.25.3 only the truth value would be determined, quite cheaply. From Perl 5.25.3 onwards, a more expensive operation is performed, counting all the keys. If this is a problem, one can evaluate &quot;tied(%SHASH)-&gt;occupied&quot; to explicitly invoke the truth-value-only operation. However, if performance is a concern then the tied interface is best entirely avoided.</p> </dd> 
<dt>scalar(keys(%SHASH))</dt> 
 
<dt>scalar(values(%SHASH))</dt> 
<dd>Returns the number of items that are currently in the shared hash. <p>Due to a limitation of the tying system, the item count is not extracted atomically, but is derived by means equivalent to a loop using &quot;each&quot;. If the set of keys in the shared hash changes during this process, the count of keys visited (which is what is actually returned) does not necessarily match any state that the shared hash has ever been in.</p> </dd> 
<dt>each(%SHASH)</dt> 
<dd>Iterates over the shared hash. On each call, returns either the next key (in scalar context) or the next key and the value that it references (in list context). The iterator state, preserved between calls, is attached to %SHASH. <p>The iteration process always visits the keys in lexicographical order. Unlike iteration of untied hashes, it is safe to make any changes at all to the shared hash content between calls to &quot;each&quot;. Subsequent calls see the new content, and the iteration process resumes with whatever key (in the new content) follows the key most recently visited (from the old content).</p> <p>When using &quot;each&quot; in list context, the fetching of the next key and its corresponding value is not an atomic operation, due to a limitation of the tying system. The key and value are fetched as two separate operations (each one individually atomic), and it is possible for the shared hash content to change between them. This is noticeable if the key that was fetched gets deleted before the value is fetched: it will appear that the value is &quot;undef&quot;, which is not a permitted value in a shared hash.</p> </dd> 
<dt>keys(%SHASH)</dt> 
 
<dt>values(%SHASH)</dt> 
 
<dt>%SHASH</dt> 
<dd>Enumerates the shared hash's content (keys alone, values alone, or keys with values), and as a side effect resets the iterator state used by &quot;each&quot;. Always returns the content in lexicographical order of key. <p>Due to a limitation of the tying system, the content is not extracted atomically, and so the content returned as a whole does not necessarily match any state that the shared hash has ever been in. The content is extracted by means equivalent to a loop using &quot;each&quot;, and the inconsistencies that may be seen follow therefrom.</p> </dd> 
<dt>%SHASH = LIST</dt> 
<dd>Setting the entire content of the shared hash (throwing away the previous content) is not supported.</dd>
</dl> <h2>BUGS</h2>
<p>Due to details of the Perl implementation, this object-oriented interface to the shared hash mechanism is somewhat slower than the function interface, and the tied interface is much slower. The functions in Hash::SharedMem are the recommended interface.</p>
<p>Limitations of the tying system mean that whole-hash operations (including iteration and enumeration) performed on shared hashes via the tied interface are not as atomic as they appear. If it is necessary to see a consistent state of a shared hash, one must create and use a snapshot handle. A snapshot may be iterated over or enumerated at leisure via any of the interfaces.</p> <h2>SEE ALSO</h2>
<p>Hash::SharedMem</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014, 2015 PhotoBox Ltd</p>
<p>Copyright (C) 2014, 2015, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
