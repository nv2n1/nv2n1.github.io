---
title: "LaTeXML::Core::KeyVals(3)"
name: "latexml-core-keyvals"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core-keyvals/"
description: "\"LaTeXML::Core::KeyVals\" – Key-Value Pairs in LaTeXML"
---

<p>&quot;LaTeXML::Core::KeyVals&quot; – Key-Value Pairs in LaTeXML</p> <h2>DESCRIPTION</h2>
<p>Provides a parser and representation of keyval pairs &quot;LaTeXML::Core::KeyVals&quot; represents parameters handled by LaTeX's keyval package. It extends LaTeXML::Common::Object.</p> <h3>Accessors</h3>
<dl> 
<dt>&quot;GetKeyVal($arg,$key)&quot;</dt> 
<dd>Access the value associated with a given key. This is useful within constructors to access the value associated with $key in the argument $arg. Example usage in a copnstructor: <p>&lt;foo attrib='&amp;GetKeyVal(#1,'key')'&gt;</p> </dd> 
<dt>GetKeyVals($arg)</dt> 
<dd>Access the entire hash. Can be used in a constructor like: Can use in constructor: &lt;foo %&amp;GetKeyVals(#1)/&gt;</dd>
</dl> <h3>Constructors</h3>
<dl> 
<dt>&quot;&lt;LaTeXML::Core::KeyVals-&quot;new(<i>prefix</i>, <i>keysets</i>, <i>options</i>)); &gt;&gt;</dt> 
<dd>Creates a new KeyVals object with the given parameters. All arguments are optional and the simples way of calling this method is &quot;my $keyvals = LaTeXML::Core::KeyVals-&gt;new()&quot;. <p><i>prefix</i> is the given prefix all key-value pairs operate in and defaults to 'KV'. If given, prefix should be a string.</p> <p><i>keysets</i> should be a list of keysets to find keys inside of. If given, it should either be reference to a list of strings or a comma-separated string. This argument defaults to '_anonymous_'.</p> <p>Furthermore, the KeyVals constructor accepts a variety of options that can be used to customize its behaviour. These are <i>setAll</i>, <i>setInternals</i>, <i>skip</i>, <i>skipMissing</i>, <i>hookMissing</i>, <i>open</i>, <i>close</i>.</p> <p><i>setAll</i> is a flag that, if set, ensures that keys will be set in all existing keysets, instead of only in the first one.</p> <p><i>setInternals</i> is a flag that, if set, ensures that certain 'xkeyval' package internals are set during key digestion.</p> <p><i>skip</i> should be a list of keys to be skipped when digesting the keys of this object.</p> <p><i>skipMissing</i> allows one way of handling keys during key digestion that have not been explictilty declared using &quot;DefKey&quot; or related functionality. If set to &quot;undef&quot; or 0, an error is thrown upon trying to set such a key, if set to 1 they are ignored. Alternatively, this can be set to a key macro which is then extended to contain a comman-separated list of the undefined keys.</p> <p><i>hookMissing</i> allows one to call a specific macro if a single key is unknown during key digestion.</p> </dd>
</dl> <h3>KeyVals Accessors (intended for internal usage)</h3>
<dl> 
<dt>&quot;$keyvals-&gt;setTuples(@tuples)&quot;</dt> 
<dd>Sets the <i>tuples</i> which should be a list of five-tuples (array references) representing the key-value pairs this KeyVals object is seeded with. See the <i>getTuples</i> function on details of the structure of this list. <i>rebuild</i> is called automatically to populate the other caches. Typically, the tuples is set by <i>readFrom</i>.</dd>
</dl> <h3>Resolution to KeySets</h3>
<dl> 
<dt>&quot;my @keysets = $keyvals-&gt;resolveKeyValFor($key)&quot;</dt> 
<dd>Finds all keysets that should be used for interacting with the given <i>key</i>. May return &quot;undef&quot; if no matching keysets are found. Use the parameters <br/> <i>keysets</i>, <i>setAll</i> and <i>skipMissing</i> to customize the exact behaviour of this function.</dd> 
<dt>&quot;my $canResolveKeyVal = $keyvals-&gt;canResolveKeyValFor($key)&quot;</dt> 
<dd>Checks if this <i>KeyVals</i> object can resolve a KeyVal for <i>key</i>. Ignores <i>setAll</i> and <i>skipMissing</i> parameters.</dd> 
<dt>&quot;my $keyval = $keyvals-&gt;getPrimaryKeyValOf($key, @keysets)&quot;</dt> 
<dd>Gets the primary keyset to be used for interacting a a single <i>key</i>, given that it resolves to <i>keysets</i>. Defaults to first keyset in KeyVals, if none given.</dd>
</dl> <h3>Changing contained values</h3>
<dl> 
<dt>&quot;$keyvals-&gt;addValue($key, $value, $useDefault, $noRebuild)&quot;</dt> 
<dd>Adds the given <i>value</i> for <i>key</i> at the end of the given list of values and rebuilds all internal caches. If the <i>useDefault</i> flag is set, the specific value is ignored, and the default is set instead. <p>If this function is called multiple times the <i>noRebuild</i> option should be given to prevent constant rebuilding and the <i>rebuild</i> function should be called manually called.</p> </dd> 
<dt>&quot;$keyvals-&gt;setValue($key, $value, $useDefault)&quot;</dt> 
<dd>Sets the value of <i>key</i> to <i>value</i>, optionally using the default if <i>useDefault</i> is set. Note that if <i>value</i> is a reference to an array, the key is inserted multiple times. If <i>value</i> is &quot;undef&quot;, the values is deleted.</dd> 
<dt>&quot;$keyvals-&gt;rebuild($skip)&quot;</dt> 
<dd>Rebuilds the internal caches of key-value mapping and list of pairs from from main list of tuples. If <i>skip</i> is given, all values for the given key are omitted, and the given key is deleted.</dd>
</dl> <h3>Parsing values from a gullet</h3>
<dl> 
<dt>&quot;$keyvals-&gt;readFrom($gullet, $until, %options)&quot;</dt> 
<dd>Reads a set of KeyVals from <i>gullet</i>, up until the <i>until</i> token, and updates the state of this <i>KeyVals</i> object accordingly. <p>Furthermore, this methods supports several options.</p> <p>When the <i>silenceMissing</i> option is set, missing keys will be completely ignored when reading keys, that is they do not get recorded into the KeyVals object and no warnings or errors will be thrown.</p> </dd> 
<dt>&quot;$keyvals-&gt;readKeyWordFrom($gullet, $until)&quot;</dt> 
<dd>Reads a single keyword from <i>gullet</i>. Intended for internal use only.</dd>
</dl> <h3>KeyVals Accessors</h3>
<dl> 
<dt>&quot;my $value = $keyvals-&gt;getValue($key);&quot;</dt> 
<dd>Return a value associated with $key.</dd> 
<dt>&quot;@values = $keyvals-&gt;getValues($key);&quot;</dt> 
<dd>Return the list of all values associated with $key.</dd> 
<dt>&quot;%keyvals = $keyvals-&gt;getKeyVals;&quot;</dt> 
<dd>Return the hash reference containing the keys and values bound in the $keyval. Each value in the hash may be a single value or a list if the key is repeated.</dd> 
<dt>&quot;@keyvals = $keyvals-&gt;getPairs;&quot;</dt> 
<dd>Return the alternating keys and values bound in the $keyval. Note that this may contain multiple entries for a given key, if they were repeated.</dd> 
<dt>&quot;%hash = $keyvals-&gt;getHash;&quot;</dt> 
<dd>Return the hash reference containing the keys and values bound in the $keyval. Note that will only contain the last value for a given key, if they were repeated.</dd> 
<dt>&quot;$haskey = $keyvals-&gt;hasKey($key);&quot;</dt> 
<dd>Checks if the KeyVals object contains a value for $key.</dd>
</dl> <h3>Value Related Reversion</h3>
<dl> 
<dt>&quot;$expansion = $keyvals-&gt;setKeysExpansion;&quot;</dt> 
<dd>Expand this KeyVals into a set of tokens for digesting keys.</dd> 
<dt>&quot;$keyvals = $keyvals-&gt;beDigested($stomach);&quot;</dt> 
<dd>Return a new &quot;LaTeXML::Core::KeyVals&quot; object with both keys and values digested.</dd> 
<dt>&quot;$reversion = $keyvals-&gt;revert();&quot;</dt> 
<dd>Revert this object into a set of tokens representing the original sequence of Tokens that was used to be read it from the gullet.</dd> 
<dt>&quot;$str = $keyvals-&gt;toString();&quot;</dt> 
<dd>Turns this object into a key=value comma separated string.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt; Tom Wiesing &lt;tom.wiesing@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
