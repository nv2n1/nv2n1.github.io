---
title: "Template::Alloy::VMethod(3)"
name: "template-alloy-vmethod"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-alloy-vmethod/"
description: "Template::Alloy::VMethod – VMethod role."
---

<p>Template::Alloy::VMethod – VMethod role.</p> <h2>DESCRIPTION</h2>
<p>The Template::Alloy::VMethod role provides all of the extra vmethods, filters, and virtual objects that add to the base feature set of Template::Alloy. Most of the vmethods listed here are similar to those provided by Template::Toolkit. We will try to keep Template::Alloy's in sync. Template::Alloy also provides several extra methods that are needed for HTML::Template::Expr support.</p> <h2>ROLE METHODS</h2>
<dl> 
<dt>define_vmethod</dt> 
<dd>Defines a vmethod. See Template::Alloy for more details.</dd> 
<dt>&quot;vmethod_*&quot;</dt> 
<dd>Methods by these names implement virtual methods that are more complex than oneliners. These methods are not exposed via the role.</dd> 
<dt>&quot;filter_*&quot;</dt> 
<dd>Methods by these names implement filters that are more complex than one liners. These methods are not exposed via the role.</dd>
</dl> <h2>VIRTUAL METHOD LIST</h2>
<p>The following is the list of builtin virtual methods and filters that can be called on each type of data.</p>
<p>In Template::Alloy, the &quot;|&quot; operator can be used to call virtual methods just the same way that the &quot;.&quot; operator can. The main difference between the two is that on access to hashrefs or objects, the &quot;|&quot; means to always call the virtual method or filter rather than looking in the hashref for a key by that name, or trying to call that method on the object. This is similar to how TT3 will function.</p>
<p>Virtual methods are also made available via Virtual Objects which are discussed in a later section.</p> <h3>SCALAR VIRTUAL METHODS AND FILTERS</h3>
<p>The following is the list of builtin virtual methods and filters that can be called on scalar data types. In Alloy and TT3, filters and virtual methods are more closely related than in TT2. In general anywhere a virtual method can be used a filter can be used also - and likewise all scalar virtual methods can be used as filters.</p>
<p>In addition to the filters listed below, Alloy will automatically load Template::Filters and use them if Template::Toolkit is installed.</p>
<p>In addition to the scalar virtual methods, any scalar will be automatically converted to a single item list if a list virtual method is called on it.</p>
<p>Scalar virtual methods are also available through the &quot;Text&quot; virtual object (except for true filters such as eval and redirect).</p>
<p>All scalar virtual methods are available as top level functions as well. This is not true of TT2. In Template::Alloy the following are equivalent:</p>

<pre>    [% &quot;abc&quot;.length %]
    [% length(&quot;abc&quot;) %]
</pre>
<p>You may set VMETHOD_FUNCTIONS to 0 to disable this behavior.</p>
<dl> 
<dt>'0'</dt> 
<dd> <pre>    [% item = 'foo' %][% item.0 %] Returns foo.
    </pre> <p>Allows for scalars to mask as arrays (scalars already will, but this allows for more direct access).</p> <p>Not available in TT.</p> </dd> 
<dt>abs</dt> 
<dd> <pre>    [% -1.abs %] Returns the absolute value
    </pre> </dd> 
<dt>atan2</dt> 
<dd> <pre>    [% pi = 4 * 1.atan2(1) %]
    </pre> <p>Returns the arctangent. The item itself represents Y, the passed argument represents X.</p> <p>Not available in TT - available in HTML::Template::Expr.</p> </dd> 
<dt>chunk</dt> 
<dd> <pre>    [% item.chunk(60).join(&quot;\n&quot;) %] Split string up into a list of chunks of text 60 chars wide.
    </pre> </dd> 
<dt>collapse</dt> 
<dd> <pre>    [% item.collapse %] Strip leading and trailing whitespace and collapse all other space to one space.
    </pre> </dd> 
<dt>cos</dt> 
<dd> <pre>    [% item.cos %] Returns the cosine of the item.
    </pre> <p>Not available in TT - available in HTML::Template::Expr.</p> </dd> 
<dt>defined</dt> 
<dd> <pre>    [% item.defined %] Always true - because the undef sub translates all undefs to ''.
    </pre> </dd> 
<dt>eval</dt> 
<dd> <pre>    [% item.eval %]
    </pre> <p>Process the string as though it was a template. This will start the parsing engine and will use the same configuration as the current process. Alloy is several times faster at doing this than TT is and is considered acceptable.</p> <p>This is a filter and is not available via the Text virtual object.</p> <p>Template::Alloy has attempted to make the compile process painless and fast. By default an MD5 sum of evaled is taken and used to cache the AST. This behavior can be disabled using the CACHE_STR_REFS configuration item.</p> <p>Template::Alloy also allows for named parameters to be passed to the eval filter.</p>  <pre>    [% '[% 1 + 2 %]'.eval %]
    [% '${ 1 + 2 }'.eval(interpolate =&gt; 1) %]
    [% &quot;#get( 1 + 2)&quot;|eval(syntax =&gt; 'velocity') %]
    [% '&lt;TMPL_VAR EXPR=&quot;1 + 2&quot;&gt;'.eval(syntax =&gt; 'hte') %]
    [% '&lt;TMPL_VAR EXPR=&quot;1 + 2&quot;&gt;'.eval(syntax =&gt; 'hte') %]
    </pre> </dd> 
<dt>evaltt</dt> 
<dd> <pre>    Same as the eval filter.
    </pre> </dd> 
<dt>exp</dt> 
<dd> <pre>    [% 1.exp %] Something like 2.71828182845905
    </pre> <p>Returns &quot;e&quot; to the power of the item.</p> </dd> 
<dt>file</dt> 
<dd> <pre>    Same as the redirect filter.
    </pre> </dd> 
<dt>fmt</dt> 
<dd> <pre>    [% item.fmt('%d') %]
    [% item.fmt('%6s') %]
    [% item.fmt('%*s', 6) %]
    </pre> <p>Similar to format. Returns a string formatted with the passed pattern. Default pattern is %s. Opposite from of the sprintf vmethod.</p> </dd> 
<dt>format</dt> 
<dd> <pre>    [% item.format('%d') %]
    [% item.format('%6s') %]
    [% item.format('%*s', 6) %]
    </pre> <p>Print the string out in the specified format. It is similar to the &quot;fmt&quot; virtual method, except that the item is split on newline and each line is processed separately.</p> </dd> 
<dt>hash</dt> 
<dd> <pre>    [% item.hash %] Returns a one item hash with a key of &quot;value&quot; and a value of the item.
    </pre> </dd> 
<dt>hex</dt> 
<dd> <pre>    [% &quot;FF&quot;.hex %]
    </pre> <p>Returns the decimal value of the passed hex numbers. Note that you may also just use [% 0xFF %].</p> <p>Not available in TT - available in HTML::Template::Expr.</p> </dd> 
<dt>html</dt> 
<dd> <pre>    [% item.html %] Performs a very basic html encoding (swaps out &amp;, &lt;, &gt; and &quot; with the corresponding html entities)
    Previously it also encoded the ' but this behavior did not match TT2's behavior.  Use .xml to obtain that behavior.
    </pre> </dd> 
<dt>indent</dt> 
<dd> <pre>    [% item.indent(3) %] Indent by that number of spaces if an integer is passed (default is 4).
    [% item.indent(&quot;Foo: &quot;) %] Add the string &quot;Foo: &quot; to the beginning of every line.
    </pre> </dd> 
<dt>int</dt> 
<dd> <pre>    [% item.int %] Return the integer portion of the value (0 if none).
    </pre> </dd> 
<dt>json</dt> 
<dd> <pre>    [% item.json    %] Returns a JSON encoded representation.
    [% item.json(1) %] Returns a pretty JSON encoded representation.
    </pre> </dd> 
<dt>lc</dt> 
<dd>Same as the lower vmethod. Returns the lowercased version of the item.</dd> 
<dt>lcfirst</dt> 
<dd> <pre>    [% item.lcfirst %] Lowercase the leading letter.
    </pre> </dd> 
<dt>length</dt> 
<dd> <pre>    [% item.length %] Return the length of the string.
    </pre> </dd> 
<dt>list</dt> 
<dd> <pre>    [% item.list %] Returns a list (arrayref) with a single value of the item.
    </pre> </dd> 
<dt>log</dt> 
<dd> <pre>    [% 8.exp.log %] Equal to 8.
    </pre> <p>Returns the natural log base &quot;e&quot; of the item.</p> <p>Not available in TT - available in HTML::Template::Expr.</p> </dd> 
<dt>lower</dt> 
<dd> <pre>    [% item.lower %] Return the string lowercased.
    </pre> </dd> 
<dt>match</dt> 
<dd> <pre>    [% item.match(&quot;(\w+) (\w+)&quot;) %] Return a list of items matching the pattern.
    [% item.match(&quot;(\w+) (\w+)&quot;, 1) %] Same as before - but match globally.
    </pre> <p>In Template::Alloy and TT3 you can use regular expressions notation as well.</p>  <pre>    [% item.match( /(\w+) (\w+)/ ) %] Same as before.
    [% item.match( m{(\w+) (\w+)} ) %] Same as before.
    </pre> <p>Note that you can't use the 'g' regex modifier - you must pass the second argument to turn on global match.</p> </dd> 
<dt>none</dt> 
<dd>Returns the item without modification. This was added as a compliment case when the AUTO_FILTER configuration is specified. Note that it must be called as a filter to bypass the application of the AUTO_FILTER.  <pre>    [% item | none %] Returns the item without modification.
    </pre> </dd> 
<dt>null</dt> 
<dd> <pre>    [% item.null %] Return nothing.
    </pre> <p>If the item contains a coderef it will still be executed, but the result would be ignored.</p> </dd> 
<dt>oct</dt> 
<dd> <pre>    [% &quot;377&quot;.oct %]
    </pre> <p>Returns the decimal value of the octal string. On recent versions of perl you may also pass numbers starting with 0x which will be interpreted as hexadecimal, and starting with 0b which will be interpreted as binary.</p> <p>Not available in TT - available in HTML::Template::Expr.</p> </dd> 
<dt>rand</dt> 
<dd> <pre>    [% item = 10; item.rand %] Returns a number greater or equal to 0 but less than 10.
    [% 1.rand %]
    </pre> <p>Note: This filter is not available as of TT2.15.</p> </dd> 
<dt>remove</dt> 
<dd> <pre>    [% item.remove(&quot;\s+&quot;) %] Same as replace - but is global and replaces with nothing.
    </pre> </dd> 
<dt>redirect</dt> 
<dd> <pre>    [% item.redirect(&quot;output_file.html&quot;) %]
    </pre> <p>Writes the contents out to the specified file. The filename must be relative to the OUTPUT_PATH configuration variable and the OUTPUT_PATH variable must be set.</p> <p>This is a filter and is not available via the Text virtual object.</p> </dd> 
<dt>repeat</dt> 
<dd> <pre>    [% item.repeat(3) %] Repeat the item 3 times
    [% item.repeat(3, ' | ') %] Repeat the item 3 times separated with ' | '
    </pre> </dd> 
<dt>replace</dt> 
<dd> <pre>    [% item.replace(&quot;\s+&quot;, &quot;&amp;nbsp;&quot;) %] Globally replace all space with &amp;nbsp;
    [% item.replace(&quot;foo&quot;, &quot;bar&quot;, 0) %] Replace only the first instance of foo with bar.
    [% item.replace(&quot;(\w+)&quot;, &quot;($1)&quot;) %] Surround all words with parenthesis.
    </pre> <p>In Template::Alloy and TT3 you may also use normal regular expression notation.</p>  <pre>    [% item.replace(/(\w+)/, &quot;($1)&quot;) %] Same as before.
    </pre> <p>Note that you can't use the 'g' regex modifier - global match is on by default. You must pass the third argument of false to turn off global match.</p> </dd> 
<dt>return</dt> 
<dd>Returns the item from the inner most block, macro, or file. Similar to the RETURN directive.  <pre>    [% item.return %]
    [% RETURN item %]
    </pre> </dd> 
<dt>search</dt> 
<dd> <pre>    [% item.search(&quot;(\w+)&quot;) %] Tests if the given pattern is in the string.
    </pre> <p>In Template::Alloy and TT3 you may also use normal regular expression notation.</p>  <pre>    [% item.search(/(\w+)/) %] Same as before.
    </pre> </dd> 
<dt>sin</dt> 
<dd> <pre>    [% item.sin %] Returns the sine of the item.
    </pre> </dd> 
<dt>size</dt> 
<dd> <pre>    [% item.size %] Always returns 1.
    </pre> </dd> 
<dt>split</dt> 
<dd> <pre>    [% item.split %] Returns an arrayref from the item split on &quot; &quot;
    [% item.split(&quot;\s+&quot;) %] Returns an arrayref from the item split on /\s+/
    [% item.split(&quot;\s+&quot;, 3) %] Returns an arrayref from the item split on /\s+/ splitting until 3 elements are found.
    </pre> <p>In Template::Alloy and TT3 you may also use normal regular expression notation.</p>  <pre>    [% item.split( /\s+/, 3 ) %] Same as before.
    </pre> </dd> 
<dt>sprintf</dt> 
<dd> <pre>    [% item = &quot;%d %d&quot; %]
    [% item.sprintf(7, 8) %]
    </pre> <p>Uses the pattern stored in self, and passes it to sprintf with the passed arguments. Opposite from the fmt vmethod.</p> </dd> 
<dt>sqrt</dt> 
<dd> <pre>    [% item.sqrt %]
    </pre> <p>Returns the square root of the number.</p> </dd> 
<dt>srand</dt> 
<dd>Calls the perl srand function to set the internal random seed. This will affect future calls to the rand vmethod.</dd> 
<dt>stderr</dt> 
<dd> <pre>    [% item.stderr %] Print the item to the current STDERR handle.
    </pre> </dd> 
<dt>substr</dt> 
<dd> <pre>    [% item.substr(i) %] Returns a substring of item starting at i and going to the end of the string.
    [% item.substr(i, n) %] Returns a substring of item starting at i and going n characters.
    </pre> </dd> 
<dt>trim</dt> 
<dd> <pre>    [% item.trim %] Strips leading and trailing whitespace.
    </pre> </dd> 
<dt>uc</dt> 
<dd>Same as the upper command. Returns uppercased string.</dd> 
<dt>ucfirst</dt> 
<dd> <pre>    [% item.ucfirst %] Uppercase the leading letter.
    </pre> </dd> 
<dt>upper</dt> 
<dd> <pre>    [% item.upper %] Return the string uppercased.
    </pre> </dd> 
<dt>uri</dt> 
<dd> <pre>    [% item.uri %] Perform a very basic URI encoding.
    </pre> </dd> 
<dt>url</dt> 
<dd> <pre>    [% item.url %] Perform a URI encoding - but some characters such
                   as : and / are left intact.
    </pre> </dd> 
<dt>xml</dt> 
<dd> <pre>    [% item.xml %] Performs a very basic xml encoding (swaps out &amp;, &lt;, &gt;, ' and &quot; with the corresponding xml entities)
    </pre> </dd>
</dl> <h3>LIST VIRTUAL METHODS</h3>
<p>The following methods can be called on an arrayref type data structures (scalar types will automatically promote to a single element list and call these methods if needed):</p>
<p>Additionally, list virtual methods can be accessed via the List Virtual Object.</p>
<dl> 
<dt>fmt</dt> 
<dd> <pre>    [% mylist.fmt('%s', ', ') %]
    [% mylist.fmt('%6s', ', ') %]
    [% mylist.fmt('%*s', ', ', 6) %]
    </pre> <p>Passed a pattern and an string to join on. Returns a string of the values of the list formatted with the passed pattern and joined with the passed string. Default pattern is %s and the default join string is a space.</p> </dd> 
<dt>first</dt> 
<dd> <pre>    [% mylist.first(3) %]  Returns a list of the first 3 items in the list.
    </pre> </dd> 
<dt>grep</dt> 
<dd> <pre>    [% mylist.grep(&quot;^\w+\.\w+$&quot;) %] Returns a list of all items matching the pattern.
    </pre> <p>In Template::Alloy and TT3 you may also use normal regular expression notation.</p>  <pre>    [% mylist.grep(/^\w+\.\w+$/) %] Same as before.
    [% mylist.grep(-&gt;(a){ a.foo.bar }
    </pre> </dd> 
<dt>hash</dt> 
<dd> <pre>    [% mylist.hash %] Returns a hashref with the array indexes as keys and the values as values.
    </pre> </dd> 
<dt>join</dt> 
<dd> <pre>    [% mylist.join %] Joins on space.
    [% mylist.join(&quot;, &quot;) Joins on the passed argument.
    </pre> </dd> 
<dt>json</dt> 
<dd> <pre>    [% mylist.json    %] Returns a JSON encoded representation.
    [% mylist.json(1) %] Returns a pretty JSON encoded representation.
    </pre> </dd> 
<dt>last</dt> 
<dd> <pre>    [% mylist.last(3) %]  Returns a list of the last 3 items in the list.
    </pre> </dd> 
<dt>list</dt> 
<dd> <pre>    [% mylist.list %] Returns a reference to the list.
    </pre> </dd> 
<dt>map (Not in TT2)</dt> 
<dd> <pre>    [% mylist.map(-&gt;{ this.upper }) %] Returns a list with the macro played on each item.
    [% mylist.map(-&gt;(a){ a.upper }) %] Same thing
    </pre> <p>The RETURN directive or return list, item, and hash vmethods allow for returning more interesting items.</p>  <pre>    [% [1..3].map(-&gt;(a){ [1..a].return }) %]
    </pre> </dd> 
<dt>max</dt> 
<dd> <pre>    [% mylist.max %] Returns the last item in the array.
    </pre> </dd> 
<dt>merge</dt> 
<dd> <pre>    [% mylist.merge(list2) %] Returns a new list with all defined items from list2 added.
    </pre> </dd> 
<dt>nsort</dt> 
<dd> <pre>    [% mylist.nsort %] Returns the numerically sorted items of the list.  If the items are
    hashrefs, a key containing the field to sort on can be passed.
    </pre> </dd> 
<dt>pop</dt> 
<dd> <pre>    [% mylist.pop %] Removes and returns the last element from the arrayref (the stash is modified).
    </pre> </dd> 
<dt>push</dt> 
<dd> <pre>    [% mylist.push(23) %] Adds an element to the end of the arrayref (the stash is modified).
    </pre> </dd> 
<dt>pick</dt> 
<dd> <pre>    [% mylist.pick %] Returns a random item from the list.
    [% ['a' .. 'z'].pick %]
    </pre> <p>An additional numeric argument is how many items to return.</p>  <pre>    [% ['a' .. 'z'].pick(8).join('') %]
    </pre> <p>Note: This filter is not available as of TT2.15.</p> </dd> 
<dt>return</dt> 
<dd>Returns the list from the inner most block, macro, or file. Similar to the RETURN directive.  <pre>    [% mylist.return %]
    [% RETURN mylist %]
    </pre> </dd> 
<dt>reverse</dt> 
<dd> <pre>    [% mylist.reverse %] Returns the list in reverse order.
    </pre> </dd> 
<dt>shift</dt> 
<dd> <pre>    [% mylist.shift %] Removes and returns the first element of the arrayref (the stash is modified).
    </pre> </dd> 
<dt>size</dt> 
<dd> <pre>    [% mylist.size %] Returns the number of elements in the array.
    </pre> </dd> 
<dt>slice</dt> 
<dd> <pre>    [% mylist.slice(i, n) %] Returns a list from the arrayref beginning at index i and continuing for n items.
    </pre> </dd> 
<dt>sort</dt> 
<dd> <pre>    [% mylist.sort %] Returns the alphabetically sorted items of the list.  If the items are
    hashrefs, a key containing the field to sort on can be passed.
    </pre> </dd> 
<dt>splice</dt> 
<dd> <pre>    [% mylist.splice(i, n) %] Removes items from array beginning at i and continuing for n items.
    [% mylist.splice(i, n, list2) %] Same as before, but replaces removed items with the items
    from list2.
    </pre> </dd> 
<dt>unique</dt> 
<dd> <pre>    [% mylist.unique %] Return a list of the unique items in the array.
    </pre> </dd> 
<dt>unshift</dt> 
<dd> <pre>    [% mylist.unshift(23) %] Adds an item to the beginning of the arrayref.
    </pre> </dd>
</dl> <h3>HASH VIRTUAL METHODS</h3>
<p>The following methods can be called on hash type data structures:</p>
<p>Additionally, list virtual methods can be accessed via the Hash Virtual Object.</p>
<dl> 
<dt>fmt</dt> 
<dd> <pre>    [% myhash.fmt('%s =&gt; %s', &quot;\n&quot;) %]
    [% myhash.fmt('%4s =&gt; %5s', &quot;\n&quot;) %]
    [% myhash.fmt('%*s =&gt; %*s', &quot;\n&quot;, 4, 5) %]
    </pre> <p>Passed a pattern and an string to join on. Returns a string of the key/value pairs of the hash formatted with the passed pattern and joined with the passed string. Default pattern is &quot;%s\t%s&quot; and the default join string is a newline.</p> </dd> 
<dt>defined</dt> 
<dd> <pre>    [% myhash.defined('a') %]  Checks if a is defined in the hash.
    </pre> </dd> 
<dt>delete</dt> 
<dd> <pre>    [% myhash.delete('a') %]  Deletes the item from the hash.
    </pre> <p>Unlink Perl the value is not returned. Multiple values may be passed and represent the keys to be deleted.</p> </dd> 
<dt>each</dt> 
<dd> <pre>    [% myhash.each.join(&quot;, &quot;) %]  Turns the contents of the hash into a list - subject
    to change as TT is changing the operations of each and list.
    </pre> </dd> 
<dt>exists</dt> 
<dd> <pre>    [% myhash.exists('a') %]  Checks if a is in the hash.
    </pre> </dd> 
<dt>hash</dt> 
<dd> <pre>    [% myhash.hash %]  Returns a reference to the hash.
    </pre> </dd> 
<dt>import</dt> 
<dd> <pre>    [% myhash.import(hash2) %]  Overlays the keys of hash2 over the keys of myhash.
    </pre> </dd> 
<dt>item</dt> 
<dd> <pre>    [% myhash.item(key) %] Returns the hashes value for that key.
    </pre> </dd> 
<dt>items</dt> 
<dd> <pre>    [% myhash.items %] Returns a list of the key and values (flattened hash)
    </pre> </dd> 
<dt>json</dt> 
<dd> <pre>    [% myhash.json    %] Returns a JSON encoded representation.
    [% myhash.json(1) %] Returns a pretty JSON encoded representation.
    </pre> </dd> 
<dt>keys</dt> 
<dd> <pre>    [% myhash.keys.join(', ') %] Returns an arrayref of the keys of the hash.
    </pre> </dd> 
<dt>list</dt> 
<dd> <pre>    [% myhash.list %] Returns an arrayref with the hash as a single value (subject to change).
    </pre> </dd> 
<dt>pairs</dt> 
<dd> <pre>    [% myhash.pairs %] Returns an arrayref of hashrefs where each hash contains {key =&gt; $key, value =&gt; $value}
    for each value of the hash.
    </pre> </dd> 
<dt>nsort</dt> 
<dd> <pre>    [% myhash.nsort.join(&quot;, &quot;) %] Returns a list of keys numerically sorted by the values.
    </pre> </dd> 
<dt>return</dt> 
<dd>Returns the hash from the inner most block, macro, or file. Similar to the RETURN directive.  <pre>    [% myhash.return %]
    [% RETURN myhash %]
    </pre> </dd> 
<dt>size</dt> 
<dd> <pre>    [% myhash.size %] Returns the number of key/value pairs in the hash.
    </pre> </dd> 
<dt>sort</dt> 
<dd> <pre>    [% myhash.sort.join(&quot;, &quot;) Returns a list of keys alphabetically sorted by the values.
    </pre> </dd> 
<dt>values</dt> 
<dd> <pre>    [% myhash.values.join(', ') %] Returns an arrayref of the values of the hash.
    </pre> </dd>
</dl> <h2>VIRTUAL OBJECTS</h2>
<p>TT3 has a concept of Text, List, and Hash virtual objects which provide direct access to the scalar, list, and hash virtual methods. In the TT3 engine this will allow for more concise generated code. Because Alloy does not generated perl code to be executed later, Alloy provides for these virtual objects but does so as more of a namespace (using the methods does not provide a speed optimization in your template - just may help clarify things).</p>

<pre>    [% a = &quot;foo&quot;; a.length %] =&gt; 3
    [% a = &quot;foo&quot;; Text.length(a) %] =&gt; 3
    [% a = Text.new(&quot;foo&quot;); a.length %] =&gt; 3
    [% a = [1 .. 30]; a.size %] =&gt; 30
    [% a = [1 .. 30]; List.size(a) %] =&gt; 30
    [% a = List.new(1 .. 30); a.size %] =&gt; 30
    [% a = {a =&gt; 1, b =&gt; 2}; a.size %] =&gt; 2
    [% a = {a =&gt; 1, b =&gt; 2}; Hash.size(a) %] =&gt; 2
    [% a = Hash.new({a =&gt; 1, b =&gt; 2}); a.size %] =&gt; 2
    [% a = Hash.new(a =&gt; 1, b =&gt; 2); a.size %] =&gt; 2
    [% a = Hash.new(a = 1, b = 2); a.size %] =&gt; 2
    [% a = Hash.new('a', 1, 'b', 2); a.size %] =&gt; 2
</pre>
<p>One limitation is that if you pass a key named &quot;Text&quot;, &quot;List&quot;, or &quot;Hash&quot; in your variable stash - the corresponding virtual object will be hidden.</p>
<p>Additionally, you can use all of the Virtual object methods with the pipe operator.</p>

<pre>    [% {a =&gt; 1, b =&gt; 2}
       | Hash.keys
       | List.join(&quot;, &quot;) %] =&gt; a, b
</pre>
<p>Again, there aren't any speed optimizations to using the virtual objects in Alloy, but it can help clarify the intent in some cases.</p>
<p>Note: these aren't really objects. All of the &quot;virtual objects&quot; are references to the $SCALAR_OPS, $LIST_OPS, and $HASH_OPS hashes found in the $VOBJS hash of Template::Alloy.</p> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<p>This module may be distributed under the same terms as Perl itself.</p>
