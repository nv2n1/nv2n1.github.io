---
title: "Convert::Scalar(3)"
name: "convert-scalar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-scalar/"
description: "Convert::Scalar – convert between different representations of perl scalars"
---

<p>Convert::Scalar – convert between different representations of perl scalars</p> <h2>SYNOPSIS</h2>
<pre><code> use Convert::Scalar;</code></pre><h2>DESCRIPTION</h2>
<p>This module exports various internal perl methods that change the internal representation or state of a perl scalar. All of these work in-place, that is, they modify their scalar argument. No functions are exported by default.</p>
<p>The following export tags exist:</p>

<pre> :utf8   all functions with utf8 in their name
 :taint  all functions with taint in their name
 :refcnt all functions with refcnt in their name
 :ok     all *ok-functions.
</pre>
<dl> 
<dt>utf8 scalar[, mode]</dt> 
<dd>Returns true when the given scalar is marked as utf8, false otherwise. If the optional mode argument is given, also forces the interpretation of the string to utf8 (mode true) or plain bytes (mode false). The actual (byte-) content is not changed. The return value always reflects the state before any modification is done. <p>This function is useful when you &quot;import&quot; utf8-data into perl, or when some external function (e.g. storing/retrieving from a database) removes the utf8-flag.</p> </dd> 
<dt>utf8_on scalar</dt> 
<dd>Similar to &quot;utf8 scalar, 1&quot;, but additionally returns the scalar (the argument is still modified in-place).</dd> 
<dt>utf8_off scalar</dt> 
<dd>Similar to &quot;utf8 scalar, 0&quot;, but additionally returns the scalar (the argument is still modified in-place).</dd> 
<dt>utf8_valid scalar [Perl 5.7]</dt> 
<dd>Returns true if the bytes inside the scalar form a valid utf8 string, false otherwise (the check is independent of the actual encoding perl thinks the string is in).</dd> 
<dt>utf8_upgrade scalar</dt> 
<dd>Convert the string content of the scalar in-place to its UTF8-encoded form (and also returns it).</dd> 
<dt>utf8_downgrade scalar[, fail_ok=0]</dt> 
<dd>Attempt to convert the string content of the scalar from UTF8-encoded to ISO-8859-1. This may not be possible if the string contains characters that cannot be represented in a single byte; if this is the case, it leaves the scalar unchanged and either returns false or, if &quot;fail_ok&quot; is not true (the default), croaks.</dd> 
<dt>utf8_encode scalar</dt> 
<dd>Convert the string value of the scalar to UTF8-encoded, but then turn off the &quot;SvUTF8&quot; flag so that it looks like bytes to perl again. (Might be removed in future versions).</dd> 
<dt>utf8_length scalar</dt> 
<dd>Returns the number of characters in the string, counting wide UTF8 characters as a single character, independent of whether the scalar is marked as containing bytes or mulitbyte characters.</dd> 
<dt>$old = readonly scalar[, $new]</dt> 
<dd>Returns whether the scalar is currently readonly, and sets or clears the readonly status if a new status is given.</dd> 
<dt>readonly_on scalar</dt> 
<dd>Sets the readonly flag on the scalar.</dd> 
<dt>readonly_off scalar</dt> 
<dd>Clears the readonly flag on the scalar.</dd> 
<dt>unmagic scalar, type</dt> 
<dd>Remove the specified magic from the scalar (DANGEROUS!).</dd> 
<dt>weaken scalar</dt> 
<dd>Weaken a reference. (See also WeakRef).</dd> 
<dt>taint scalar</dt> 
<dd>Taint the scalar.</dd> 
<dt>tainted scalar</dt> 
<dd>returns true when the scalar is tainted, false otherwise.</dd> 
<dt>untaint scalar</dt> 
<dd>Remove the tainted flag from the specified scalar.</dd> 
<dt>length = len scalar</dt> 
<dd>Returns SvLEN (scalar), that is, the actual number of bytes allocated to the string value, or &quot;undef&quot;, is the scalar has no string value.</dd> 
<dt>scalar = grow scalar, newlen</dt> 
<dd>Sets the memory area used for the scalar to the given length, if the current length is less than the new value. This does not affect the contents of the scalar, but is only useful to &quot;pre-allocate&quot; memory space if you know the scalar will grow. The return value is the modified scalar (the scalar is modified in-place).</dd> 
<dt>scalar = extend scalar, addlen=64</dt> 
<dd>Reserves enough space in the scalar so that addlen bytes can be appended without reallocating it. The actual contents of the scalar will not be affected. The modified scalar will also be returned. <p>This function is meant to make append workloads efficient - if you append a short string to a scalar many times (millions of times), then perl will have to reallocate and copy the scalar basically every time.</p> <p>If you instead use &quot;extend $scalar, length $shortstring&quot;, then Convert::Scalar will use a &quot;size to next power of two, roughly&quot; algorithm, so as the scalar grows, perl will have to resize and copy it less and less often.</p> </dd> 
<dt>nread = extend_read fh, scalar, addlen=64</dt> 
<dd>Calls &quot;extend scalar, addlen&quot; to ensure some space is available, then do the equivalent of &quot;sysread&quot; to the end, to try to fill the extra space. Returns how many bytes have been read, 0 on EOF or undef&gt; on error, just like &quot;sysread&quot;. <p>This function is useful to implement many protocols where you read some data, see if it is enough to decode, and if not, read some more, where the naive or easy way of doing this would result in bad performance.</p> </dd> 
<dt>nread = read_all fh, scalar, length</dt> 
<dd>Tries to read &quot;length&quot; bytes into &quot;scalar&quot;. Unlike &quot;read&quot; or &quot;sysread&quot;, it will try to read more bytes if not all bytes could be read in one go (this is often called &quot;xread&quot; in C). <p>Returns the total nunmber of bytes read (normally &quot;length&quot;, unless an error or EOF occurred), 0 on EOF and &quot;undef&quot; on errors.</p> </dd> 
<dt>nwritten = write_all fh, scalar</dt> 
<dd>Like &quot;readall&quot;, but for writes - the equivalent of the &quot;xwrite&quot; function often seen in C.</dd> 
<dt>refcnt scalar[, newrefcnt]</dt> 
<dd>Returns the current reference count of the given scalar and optionally sets it to the given reference count.</dd> 
<dt>refcnt_inc scalar</dt> 
<dd>Increments the reference count of the given scalar inplace.</dd> 
<dt>refcnt_dec scalar</dt> 
<dd>Decrements the reference count of the given scalar inplace. Use &quot;weaken&quot; instead if you understand what this function is fore. Better yet: don't use this module in this case.</dd> 
<dt>refcnt_rv scalar[, newrefcnt]</dt> 
<dd>Works like &quot;refcnt&quot;, but dereferences the given reference first. This is useful to find the reference count of arrays or hashes, which cannot be passed directly. Remember that taking a reference of some object increases it's reference count, so the reference count used by the *_rv-functions tend to be one higher.</dd> 
<dt>refcnt_inc_rv scalar</dt> 
<dd>Works like &quot;refcnt_inc&quot;, but dereferences the given reference first.</dd> 
<dt>refcnt_dec_rv scalar</dt> 
<dd>Works like &quot;refcnt_dec&quot;, but dereferences the given reference first.</dd> 
<dt>ok scalar</dt> 
 
<dt>uok scalar</dt> 
 
<dt>rok scalar</dt> 
 
<dt>pok scalar</dt> 
 
<dt>nok scalar</dt> 
 
<dt>niok scalar</dt> 
<dd>Calls SvOK, SvUOK, SvROK, SvPOK, SvNOK or SvNIOK on the given scalar, respectively.</dd>
</dl> <h3>CANDIDATES FOR FUTURE RELEASES</h3>
<p>The following API functions (perlapi) are considered for future inclusion in this module If you want them, write me.</p>

<pre> sv_upgrade
 sv_pvn_force
 sv_pvutf8n_force
 the sv2xx family
</pre> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
</pre>
