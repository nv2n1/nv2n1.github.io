---
title: "hashDelete(3)"
name: "hashdelete"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hashdelete/"
description: "hashstash – libbash library that implements hash data structure"
---

<p><code>hashstash</code> – libbash library that implements hash data structure</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><code>hashSet</code></dt> 
<dd>⟨Value⟩ ⟨Key⟩ ⟨HashName⟩ [SubHashName [...]]</dd> 
<dt><var>$retval</var> <code>hashGet</code></dt> 
<dd>⟨Key⟩ ⟨HashName⟩ [SubHashName [...]]</dd> 
<dt><var>$retval</var> <code>hashKeys</code></dt> 
<dd>⟨HashName⟩ [SubHashName [...]]</dd> 
<dt><code>hashRemove</code></dt> 
<dd>⟨Key⟩ ⟨HashName⟩ [SubHashName [...]]</dd> 
<dt><code>hashDelete</code></dt> 
<dd>⟨HashName⟩ [SubHashName [...]]</dd>
</dl><h2>DESCRIPTION</h2> <h3>General</h3>
<p><code>hashstash</code> is a collection of functions that implement basic hash data-structure in bash scripting language.</p><p>The function list:</p> <dl> 
<dt><b>hashSet</b></dt> 
<dd>Adds a value to the hash</dd> 
<dt><b>hashGet</b></dt> 
<dd>Returns a value from the hash</dd> 
<dt><b>hashKeys</b></dt> 
<dd>Returns a list of keys of the hash</dd> 
<dt><b>hashRemove</b></dt> 
<dd>Removes a key from the hash</dd> 
<dt><b>hashDelete</b></dt> 
<dd>Deletes a hash</dd>
</dl> <p>Detailed interface description follows.</p> <h2>FUNCTIONS DESCRIPTIONS</h2> <h3><code>hashSet</code> ⟨<var>Value</var>⟩ ⟨<var>Key</var>⟩ ⟨<var>Hashname</var>⟩ [SubHashName [...]]</h3>
<p>Adds a value to the hash.</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>Value</var>⟩</dt> 
<dd>The value to set in <var>HashName</var>[<var>Key</var>].</dd> 
<dt>⟨<var>Key</var>⟩</dt> 
<dd>The key for the value <var>Value</var>.</dd> 
<dt>⟨<var>HashName</var>⟩ [SubHashName [...]]</dt> 
<dd>A string that contains the name of the hash. If the hash is a sub hash of another hash, the &quot;father hash&quot; name MUST BE WRITTEN FIRST, followed by the sub-hash name.</dd>
</dl> <p><var>Value</var> will be the value of the key <var>Key</var> in the hash <var>HashName</var>. For example if you have (or want to define) hash <i>C</i>, which is subhash of hash <i>B</i>, which is subhash of hash <i>A</i>, and <i>C</i> has a key named <i>ckey1</i> with value <i>cval1</i>, then you should use:</p>
<p><b>hashSet cval1 ckey1 A B C</b></p> <h3><var>$retval</var> <code>hashGet</code> ⟨<var>Key</var>⟩ ⟨<var>HashName</var>⟩ [SubHashName [...]]</h3>
<p>Returns the value of <var>Key</var> in <var>HashName</var> to the <var>$retval</var> variable.</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>Key</var>⟩</dt> 
<dd>The key that hold the value we wish to get.</dd> 
<dt>⟨<var>HashName</var>⟩ [SubHashName [...]]</dt> 
<dd>A string that contains the name of the hash. If the hash is a sub hash of another hash, the &quot;father hash&quot; name MUST BE WRITTEN FIRST, followed by the sub-hash name.</dd>
</dl> <p>Return Value:</p>
<p>The value of the key <var>Key</var> in the hash <var>HashName</var>. The value is returned in the variable <var>$retval</var>.</p> <h3><var>$retval</var> <code>hashKeys</code> ⟨<var>HashName</var>⟩ [SubHashName [...]]</h3>
<p>Returns a list of keys of the hash <var>HashName</var> in the variable <var>$retval</var>.</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>HashName</var>⟩ [SubHashName [...]]</dt> 
<dd>A string that contains the name of the hash. If the hash is a sub hash of another hash, the &quot;father hash&quot; name MUST BE WRITTEN FIRST, followed by the sub-hash name.</dd>
</dl> <p>Return Value:</p>
<p>The value of the key <var>Key</var> in the hash <var>HashName</var>. The value is returned in the variable <var>$retval</var>.</p> <h3><code>hashRemove</code> ⟨<var>Key</var>⟩ ⟨<var>HashName</var>⟩ [SubHashName [...]]</h3>
<p>Removes the key <var>Key</var> from the hash <var>HashName</var>.</p> <dl> 
<dt>⟨<var>Key</var>⟩</dt> 
<dd>The key we wish to remove from <var>HashName</var>.</dd> 
<dt>⟨<var>HashName</var>⟩ [SubHashName [...]]</dt> 
<dd>A string that contains the name of the hash. If the hash is a sub hash of another hash, the &quot;father hash&quot; name MUST BE WRITTEN FIRST, followed by the sub-hash name.</dd>
</dl> <p>This function should also be used to remove a sub-hash from its &quot;father hash&quot;. In that case, the <var>key</var> will be the name of the sub-hash.</p> <h3><code>hashDelete</code> ⟨<var>HashName</var>⟩ [SubHashName [...]]</h3>
<p>Deletes the hash <var>HashName</var> [SubHashName [...]].</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>HashName</var>⟩ [SubHashName [...]]</dt> 
<dd>A string that contains the name of the hash. If the hash is a sub hash of another hash, the &quot;father hash&quot; name MUST BE WRITTEN FIRST, followed by the sub-hash name.</dd>
</dl> <p>If this function is used on a sub-hash, a key with the name of the sub-hash will remain in its &quot;father hash&quot; and will hold a NULL value.</p> <h2>BUGS</h2> <p>A hash name can only contain characters that are valid as part of bash variable names (i.e. a-zA-Z0-9_). The same applies for hash keys.</p>
<p>As for now, there is no way of knowing if a key represents a value or a sub-hash. If a sub-hash will be used as a key, the returned value will be its keys list.</p> <h2>EXAMPLES</h2>
<p>Define hash table <i>hashA</i> with key <i>Akey1</i> with value <i>Aval1</i> use:</p>
<p><code><b>% hashSet Aval1 Akey1 Ahash</b></code></p><p>Now:</p><p><code><b>% hashGet Akey1 Ahash</b></code></p>
<p><code><b>% echo $retval</b></code></p>
<p><code><b>Aval1</b></code></p>
<p><code><b>% hashKeys Ahash</b></code></p>
<p><code><b>% echo $retval</b></code></p>
<p><code><b>Akey1</b></code></p>
<p><code><b>%</b></code></p> <h2>HISTORY</h2>
<p>The idea to write <code>hashstash</code> library appeared when we've discovered the full power of the bash <i>eval</i> function.</p><p>As of the name <code>hashstash</code>, it has two meanings. The first, it means ‘<code>stash</code>’ of hash functions. The second is, that <code>hashstash</code> contains subhashes inside, so it looks like stash of packed information.</p> <h2>AUTHORS</h2>
<p>Hai Zaar ⟨haizaar@haizaar.com⟩ <br/> Gil Ran ⟨gil@ran4.net⟩</p> <h2>SEE ALSO</h2>
<p>ldbash(1), libbash(1)</p>
