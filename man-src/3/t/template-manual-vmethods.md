---
title: "Template::Manual::VMethods(3)"
name: "template-manual-vmethods"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-manual-vmethods/"
description: "Template::Manual::VMethods – Virtual Methods"
---

<p>Template::Manual::VMethods – Virtual Methods</p> <h2>Root Virtual Methods</h2>
<p>These virtual methods can be applied to any variable type (scalars, hash arrays, and lists).</p> <h3>inc</h3>
<p>Increments the value of a variable and returns the new value.</p>

<pre>    [% counter = 10;
       counter.inc;        # 11
       counter             # 11 (variable is modified in place)
    %]
</pre> <h3>dec</h3>
<p>Decrements the value of a variable and returns the new value.</p>

<pre>    [% counter = 10;
       counter.dec;        # 9
       counter             # 9 (variable is modified in place)
    %]
</pre> <h2>Scalar Virtual Methods</h2> <h3>chunk(size)</h3>
<p>Splits the value into a list of chunks of a certain size.</p>

<pre>    [% ccard_no = &quot;1234567824683579&quot;;
       ccard_no.chunk(4).join
    %]
</pre>
<p>Output:</p>

<pre>    1234 5678 2468 3579
</pre>
<p>If the size is specified as a negative number then the text will be chunked from right-to-left. This gives the correct grouping for numbers, for example.</p>

<pre>    [% number = 1234567;
       number.chunk(-3).join(',')
    %]
</pre>
<p>Output:</p>

<pre>    1,234,567
</pre> <h3>collapse</h3>
<p>Returns the text with any leading and trailing whitespace removed and any internal sequences of whitespace converted to a single space</p>

<pre>    [% text = &quot;  The bird\n  is the word&quot; %]
    [% text.collapse %]       # The bird is the word
</pre> <h3>defined</h3>
<p>Returns true if the value is defined.</p>

<pre>    [% user = get_user(uid) IF uid.defined %]
</pre> <h3>dquote</h3>
<p>Returns the text with any double quote characters escaped with a backslash prefix. Any newline characters in the text will be replaced with &quot;\n&quot;.</p>

<pre>    [% quote = 'He said &quot;Oh really?&quot;' %]
    [% quote.dquote %]        # He said \&quot;Oh really?\&quot;
</pre> <h3>hash</h3>
<p>Return the value as a hash reference containing a single entry with the key &quot;value&quot; indicating the original scalar value. As with the &quot;list&quot; virtual method, this is generally used to help massage data into different formats.</p> <h3>html</h3>
<p>Returns the text with any HTML special characters escaped to their entity equivalents: &quot;&amp;&quot; to &quot;&amp;amp;&quot;, &quot;&lt;&quot; to &quot;&amp;lt;&quot;, &quot;&gt;&quot; to &quot;&amp;gt;&quot;, &quot;&quot;&quot; to &quot;&amp;quot;&quot;, and &quot;'&quot; to &quot;&amp;#39;&quot;.</p>

<pre>    [% text = '&lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;' %]
    [% text.html %]
    # &amp;lt;script&amp;gt;alert(&amp;quot;XSS&amp;quot;)&amp;lt;/script&amp;gt;
</pre> <h3>item</h3>
<p>Returns the value itself. This is generally not useful by itself but provides consistency with the hash and list &quot;item&quot; methods.</p>

<pre>    [% foo = 'bar' %]
    [% foo.item %]                # bar
</pre> <h3>lcfirst</h3>
<p>Returns the text with the first letter converted to lower case.</p>

<pre>    [% word = 'BIRD' %]
    [% word.lcfirst %]        # bIRD
</pre> <h3>length</h3>
<p>Returns the length of the string representation of the item:</p>

<pre>    [% IF password.length &lt; 8 %]
       Password too short, dumbass!
    [% END %]
</pre> <h3>empty</h3>
<p>Returns true if the string is empty:</p>

<pre>    [% IF details.empty %]
       No details specified
    [% END %]
</pre> <h3>list</h3>
<p>Return the value as a single element list. This can be useful if you have a variable which may contain a single item or a list and you want to treat them equally. The &quot;list&quot; method can be called against a list reference and will simply return the original reference, effectively a no-op.</p>

<pre>    [% thing.list.size %]     # thing can be a scalar or a list
</pre> <h3>lower</h3>
<p>Returns the text in lower case.</p>

<pre>    [% word = 'BIRD' %]
    [% word.lower %]          # bird
</pre> <h3>match(pattern, global)</h3>
<p>Performs a regular expression match on the string using the pattern passed as an argument. If the pattern matches the string then the method returns a reference to a list of any strings captured within parenthesis in the pattern.</p>

<pre>    [% name = 'Larry Wall' %]
    [% matches = name.match('(\w+) (\w+)') %]
    [% matches.1 %], [% matches.0 %]    # Wall, Larry
</pre>
<p>If the pattern does not match then the method returns false, rather than returning an empty list which Perl and the Template Toolkit both consider to be a true value. This allows you to write expression like this.</p>

<pre>    [% &quot;We're not worthy!&quot; IF name.match('Larry Wall') %]
    [% IF (matches = name.match('(\w+) (\w+)')) %]
       pattern matches: [% matches.join(', ') %]
    [% ELSE %]
       pattern does not match
    [% END %]
</pre>
<p>Any regex modifiers, like &quot;/s&quot;, should be added in the regex using the &quot;(?s)&quot; syntax. For example, to modify the regex to disregard whitespace (the &quot;/x&quot; switch), use:</p>

<pre>    [% re = '(?x)
               (\w+)
               [ ]
               (\w+)
             ';
      matches = name.match(re);
    %]
</pre>
<p>To perform a global search to match the pattern as many times as it appears in the source string, provide a true value for the &quot;global&quot; argument following the pattern.</p>

<pre>    [% text = 'bandanna';
       text.match('an+', 1).join(', ')      # an, ann
    %]
</pre> <h3>repeat(n)</h3>
<p>Repeat the string a specified number of times.</p>

<pre>    [% name = 'foo' %]
    [% name.repeat(3) %]                # foofoofoo
</pre> <h3>replace(search, replace)</h3>
<p>Outputs the string with all instances of the first argument (specified as a Perl regular expression) with the second.</p>

<pre>    [% name = 'foo, bar &amp; baz' %]
    [% name.replace('\W+', '_') %]        # foo_bar_baz
</pre>
<p>You can use $1, $2, etc., to reference captured parts (in parentheses) in the regular expression. Just be careful to <i>single</i> quote the replacement string. If you use <i>double</i> quotes then TT will try and interpolate the variables before passing the string to the &quot;replace&quot; vmethod.</p>

<pre>    [% name = 'FooBarBaz' %]
    [% name.replace('([A-Z])', ' $1') %]  # Foo Bar Baz
</pre> <h3>remove(pattern)</h3>
<p>Outputs the string with all instances of the pattern (specified as a Perl regular expression) removed.</p>

<pre>    [% name = 'foo, bar &amp; baz' %]
    [% name.remove('\W+') %]    # foobarbaz
</pre> <h3>search(pattern)</h3>
<p>Performs a similar function to match but simply returns true if the string matches the regular expression pattern passed as an argument.</p>

<pre>    [% name = 'foo bar baz' %]
    [% name.search('bar') ? 'bar' : 'no bar' %]     # bar
</pre>
<p>This virtual method is now deprecated in favour of match. Move along now, there's nothing more to see here.</p> <h3>size</h3>
<p>Always returns 1 for scalar values. This method is provided for consistency with the hash and list size methods.</p> <h3>split(pattern)</h3>
<p>Calls Perl's split() function to split a string into a list of strings.</p>

<pre>    [% FOREACH dir IN mypath.split(':') %]
       [% dir %]
    [% END %]
</pre> <h3>substr(offset, length, replacement)</h3>
<p>Returns a substring starting at &quot;offset&quot;, for &quot;length&quot; characters.</p>

<pre>    [% str 'foo bar baz wiz waz woz') %]
    [% str.substr(4, 3) %]    # bar
</pre>
<p>If &quot;length&quot; is not specified then it returns everything from the &quot;offset&quot; to the end of the string.</p>

<pre>    [% str.substr(12) %]      # wiz waz woz
</pre>
<p>If both &quot;length&quot; and &quot;replacement&quot; are specified, then the method replaces everything from &quot;offset&quot; for &quot;length&quot; characters with $replacement. The substring removed from the string is then returned.</p>

<pre>    [% str.substr(0, 11, 'FOO') %]   # foo bar baz
    [% str %]                        # FOO wiz waz woz
</pre> <h3>squote</h3>
<p>Returns the text with any single quote characters escaped with a backslash prefix.</p>

<pre>    [% tim = &quot;Tim O'Reilly&quot; %]
    [% tim.squote %]          # Tim O\'Reilly
</pre> <h3>trim</h3>
<p>Returns the text with any leading and trailing whitespace removed.</p>

<pre>    [% text = '  hello  world  ' %]
    [% text.trim %]           # hello  world
</pre> <h3>ucfirst</h3>
<p>Returns the text with the first letter converted to upper case.</p>

<pre>    [% word = 'bird' %]
    [% word.ucfirst %]        # Bird
</pre> <h3>upper</h3>
<p>Returns the text in upper case.</p>

<pre>    [% word = 'bird' %]
    [% word.upper %]          # BIRD
</pre> <h3>xml</h3>
<p>Same as &quot;html&quot; but escapes single quotes to &quot;&amp;apos;&quot; (the XML named entity) instead of &quot;&amp;#39;&quot; (the HTML numeric reference).</p>

<pre>    [% text = &quot;Matt's &lt;tag&gt;&quot; %]
    [% text.xml %]
    # Matt&amp;apos;s &amp;lt;tag&amp;gt;
</pre> <h2>Hash Virtual Methods</h2> <h3>keys</h3>
<p>Returns a list of keys in the hash. They are not returned in any particular order, but the order is the same as for the corresponding values method.</p>

<pre>    [% FOREACH key IN hash.keys %]
       * [% key %]
    [% END %]
</pre>
<p>If you want the keys in sorted order, use the list &quot;sort&quot; method.</p>

<pre>    [% FOREACH key IN hash.keys.sort %]
       * [% key %]
    [% END %]
</pre>
<p>Having got the keys in sorted order, you can then use variable interpolation to fetch the value. This is shown in the following example by the use of $key to fetch the item from &quot;hash&quot; whose key is stored in the &quot;key&quot; variable.</p>

<pre>    [% FOREACH key IN hash.keys.sort %]
       * [% key %] = [% hash.$key %]
    [% END %]
</pre>
<p>Alternately, you can use the &quot;pairs&quot; method to get a list of key/value pairs in sorted order.</p> <h3>values</h3>
<p>Returns a list of the values in the hash. As with the &quot;keys&quot; method, they are not returned in any particular order, although it is the same order that the keys are returned in.</p>

<pre>    [% hash.values.join(', ') %]
</pre> <h3>items</h3>
<p>Returns a list of both the keys and the values expanded into a single list.</p>

<pre>    [% hash = {
          a = 10
          b = 20
       };
       hash.items.join(', ')    # a, 10, b, 20
    %]
</pre> <h3>each</h3>
<p>This method currently returns the same thing as the &quot;items&quot; method.</p>
<p>However, please note that this method will change in the next major version of the Template Toolkit (v3) to return the same thing as the &quot;pairs&quot; method. This will be done in an effort to make these virtual method more consistent with each other and how Perl works.</p>
<p>In anticipation of this, we recommend that you stop using &quot;hash.each&quot; and instead use &quot;hash.items&quot;.</p> <h3>pairs</h3>
<p>This method returns a list of key/value pairs. They are returned in sorted order according to the keys.</p>

<pre>    [% FOREACH pair IN product.pairs %]
       * [% pair.key %] is [% pair.value %]
    [% END %]
</pre> <h3>list</h3>
<p>Returns the contents of the hash in list form. An argument can be passed to indicate the desired items required in the list: &quot;keys&quot; to return a list of the keys (same as &quot;hash.keys&quot;), &quot;values&quot; to return a list of the values (same as &quot;hash.values&quot;), &quot;each&quot; to return as list of key and values (same as &quot;hash.each&quot;), or &quot;pairs&quot; to return a list of key/value pairs (same as &quot;hash.pairs&quot;).</p>

<pre>    [% keys   = hash.list('keys') %]
    [% values = hash.list('values') %]
    [% items  = hash.list('each') %]
    [% pairs  = hash.list('pairs') %]
</pre>
<p>When called without an argument it currently returns the same thing as the &quot;pairs&quot; method. However, please note that this method will change in the next major version of the Template Toolkit (v3) to return a reference to a list containing the single hash reference (as per the scalar list method).</p>
<p>In anticipation of this, we recommend that you stop using &quot;hash.list&quot; and instead use &quot;hash.pairs&quot;.</p> <h3>sort, nsort</h3>
<p>Return a list of the keys, sorted alphabetically (&quot;sort&quot;) or numerically (&quot;nsort&quot;) according to the corresponding values in the hash.</p>

<pre>    [% FOREACH n IN phones.sort %]
       [% phones.$n %] is [% n %],
    [% END %]
</pre> <h3>import</h3>
<p>The &quot;import&quot; method can be called on a hash array to import the contents of another hash array.</p>

<pre>    [% hash1 = {
         foo = 'Foo'
         bar = 'Bar'
       }
       hash2 = {
           wiz = 'Wiz'
           woz = 'Woz'
       }
    %]
    [% hash1.import(hash2) %]
    [% hash1.wiz %]             # Wiz
</pre>
<p>You can also call the import() method by itself to import a hash array into the current namespace hash.</p>

<pre>    [% user = { id =&gt; 'lwall', name =&gt; 'Larry Wall' } %]
    [% import(user) %]
    [% id %]: [% name %]        # lwall: Larry Wall
</pre> <h3>defined, exists</h3>
<p>Returns a true or false value if an item in the hash denoted by the key passed as an argument is defined or exists, respectively.</p>

<pre>    [% hash.defined('somekey') ? 'yes' : 'no' %]
    [% hash.exists('somekey') ? 'yes' : 'no' %]
</pre>
<p>When called without any argument, &quot;hash.defined&quot; returns true if the hash itself is defined (e.g. the same effect as &quot;scalar.defined&quot;).</p> <h3>delete</h3>
<p>Delete one or more items from the hash.</p>

<pre>    [% hash.delete('foo', 'bar') %]
</pre> <h3>size</h3>
<p>Returns the number of key/value pairs in the hash.</p> <h3>empty</h3>
<p>Returns true if the hash is empty:</p>

<pre>    [% IF config.empty %]
       No configuration available
    [% END %]
</pre> <h3>hash</h3>
<p>Returns the hash itself. This is provided for consistency with the scalar and list &quot;hash&quot; methods, and is a no-op.</p>

<pre>    [% hash.hash %]  # same as hash
</pre> <h3>item</h3>
<p>Returns an item from the hash using a key passed as an argument.</p>

<pre>    [% hash.item('foo') %]  # same as hash.foo
</pre> <h2>List Virtual Methods</h2> <h3>first, last</h3>
<p>Returns the first/last item in the list. The item is not removed from the list.</p>

<pre>    [% results.first %] to [% results.last %]
</pre>
<p>If either is given a numeric argument &quot;n&quot;, they return the first or last &quot;n&quot; elements:</p>

<pre>    The first 5 results are [% results.first(5).join(&quot;, &quot;) %].
</pre> <h3>size, max</h3>
<p>Returns the size of a list (number of elements) and the maximum index number (size - 1), respectively.</p>

<pre>    [% results.size %] search results matched your query
</pre> <h3>empty</h3>
<p>Returns true if the list is empty:</p>

<pre>    [% IF results.empty %]
       No results found
    [% END %]
</pre> <h3>defined</h3>
<p>Returns a true or false value if the item in the list denoted by the argument is defined.</p>

<pre>    [% list.defined(3) ? 'yes' : 'no' %]
</pre>
<p>When called without any argument, &quot;list.defined&quot; returns true if the list itself is defined (e.g. the same effect as &quot;scalar.defined&quot;).</p> <h3>reverse</h3>
<p>Returns the items of the list in reverse order.</p>

<pre>    [% FOREACH s IN scores.reverse %]
       ...
    [% END %]
</pre> <h3>join</h3>
<p>Joins the items in the list into a single string, using Perl's join() function.</p>

<pre>    [% items.join(', ') %]
</pre> <h3>grep</h3>
<p>Returns a list of the items in the list that match a regular expression pattern.</p>

<pre>    [% FOREACH directory.files.grep('\.txt$') %]
       ...
    [% END %]
</pre>
<p>If the pattern is &quot;undef&quot; or an empty string, no items are returned.</p> <h3>sort, nsort</h3>
<p>Returns the items in alpha (&quot;sort&quot;) or numerical (&quot;nsort&quot;) order.</p>

<pre>    [% library = books.sort %]
</pre>
<p>An argument can be provided to specify a search key. Where an item in the list is a hash reference, the search key will be used to retrieve a value from the hash which will then be used as the comparison value. Where an item is an object which implements a method of that name, the method will be called to return a comparison value.</p>

<pre>    [% library = books.sort('author') %]
</pre>
<p>In the example, the &quot;books&quot; list can contains hash references with an &quot;author&quot; key or objects with an &quot;author&quot; method.</p>
<p>You can also specify multiple sort keys.</p>

<pre>    [% library = books.sort('author', 'title') %]
</pre>
<p>In this case the books will be sorted primarily by author. If two or more books have authors with the same name then they will be sorted by title.</p> <h3>unshift(item), push(item)</h3>
<p>The push() method adds an item or items to the end of list.</p>

<pre>    [% mylist.push(foo) %]
    [% mylist.push(foo, bar) %]
</pre>
<p>The unshift() method adds an item or items to the start of a list.</p>

<pre>    [% mylist.unshift(foo) %]
    [% mylist.push(foo, bar)    %]
</pre> <h3>shift, pop</h3>
<p>Removes the first/last item from the list and returns it.</p>

<pre>    [% first = mylist.shift %]
    [% last  = mylist.pop   %]
</pre> <h3>unique</h3>
<p>Returns a list of the unique elements in a list, in the same order as in the list itself.</p>

<pre>    [% mylist = [ 1, 2, 3, 2, 3, 4, 1, 4, 3, 4, 5 ] %]
    [% numbers = mylist.unique %]
</pre>
<p>While this can be explicitly sorted, it is not required that the list be sorted before the unique elements are pulled out (unlike the Unix command line utility).</p>

<pre>    [% numbers = mylist.unique.sort %]
</pre> <h3>import</h3>
<p>Appends the contents of one or more other lists to the end of the current list.</p>

<pre>    [% one   = [ 1 2 3 ];
       two   = [ 4 5 6 ];
       three = [ 7 8 9 ];
       one.import(two, three);
       one.join(', ');     # 1, 2, 3, 4, 5, 6, 7, 8, 9
    %]
</pre>
<p>Import also allows chaining. The below syntax is equivalent.</p>

<pre>    [% one   = [ 1 2 3 ];
       two   = [ 4 5 6 ];
       three = [ 7 8 9 ];
       one.import(two, three).join(', ');        # 1, 2, 3, 4, 5, 6, 7, 8, 9
# or:  one.import(two).import(three).join(', '); # 1, 2, 3, 4, 5, 6, 7, 8, 9
    %]
</pre> <h3>merge</h3>
<p>Returns a list composed of zero or more other lists:</p>

<pre>    [% list_one = [ 1 2 3 ];
       list_two = [ 4 5 6 ];
       list_three = [ 7 8 9 ];
       list_four = list_one.merge(list_two, list_three);
    %]
</pre>
<p>The original lists are not modified.</p> <h3>slice(from, to)</h3>
<p>Returns a slice of items in the list between the bounds passed as arguments. If the second argument, &quot;to&quot;, isn't specified, then it defaults to the last item in the list. The original list is not modified.</p>

<pre>    [% first_three = list.slice(0,2) %]
    [% last_three  = list.slice(-3, -1) %]
</pre> <h3>splice(offset, length, list)</h3>
<p>Behaves just like Perl's splice() function allowing you to selectively remove and/or replace elements in a list. It removes &quot;length&quot; items from the list, starting at &quot;offset&quot; and replaces them with the items in &quot;list&quot;.</p>

<pre>    [% play_game = [ 'play', 'scrabble' ];
       ping_pong = [ 'ping', 'pong' ];
       redundant = play_game.splice(1, 1, ping_pong);
       redundant.join;     # scrabble
       play_game.join;     # play ping pong
    %]
</pre>
<p>The method returns a list of the items removed by the splice. You can use the &quot;CALL&quot; directive to ignore the output if you're not planning to do anything with it.</p>

<pre>    [% CALL play_game.splice(1, 1, ping_pong) %]
</pre>
<p>As well as providing a reference to a list of replacement values, you can pass in a list of items.</p>

<pre>    [% CALL list.splice(-1, 0, 'foo', 'bar') %]
</pre>
<p>Be careful about passing just one item in as a replacement value. If it is a reference to a list then the contents of the list will be used. If it's not a list, then it will be treated as a single value. You can use square brackets around a single item if you need to be explicit:</p>

<pre>    [% # push a single item, an_item
       CALL list.splice(-1, 0, an_item);
       # push the items from another_list
       CALL list.splice(-1, 0, another_list);
       # push a reference to another_list
       CALL list.splice(-1, 0, [ another_list ]);
    %]
</pre> <h3>hash</h3>
<p>Returns a reference to a hash array comprised of the elements in the list. The even-numbered elements (0, 2, 4, etc) become the keys and the odd-numbered elements (1, 3, 5, etc) the values.</p>

<pre>    [% list = ['pi', 3.14, 'e', 2.718] %]
    [% hash = list.hash %]
    [% hash.pi %]               # 3.14
    [% hash.e  %]               # 2.718
</pre>
<p>If a numerical argument is provided then the hash returned will have keys generated for each item starting at the number specified.</p>

<pre>    [% list = ['beer', 'peanuts'] %]
    [% hash = list.hash(1) %]
    [% hash.1  %]               # beer
    [% hash.2  %]               # peanuts
</pre> <h3>item</h3>
<p>Returns an item from the list using an index passed as an argument.</p>

<pre>    [% list.item(0) %]  # same as list.0
</pre> <h3>list</h3>
<p>Returns the list itself. This is provided for consistency with the scalar &quot;list&quot; method (which wraps a scalar in a list) and is a no-op on list references.</p>

<pre>    [% list.list %]  # same as list
</pre> <h2>Automagic Promotion of Scalar to List for Virtual Methods</h2>
<p>In addition to the scalar virtual methods listed in the previous section, you can also call any list virtual method against a scalar. The item will be automagically promoted to a single element list and the appropriate list virtual method will be called.</p>
<p>One particular benefit of this comes when calling subroutines or object methods that return a list of items, rather than the preferred reference to a list of items. In this case, the Template Toolkit automatically folds the items returned into a list.</p>
<p>The upshot is that you can continue to use existing Perl modules or code that returns lists of items, without having to refactor it just to keep the Template Toolkit happy (by returning references to list). &quot;Class::DBI&quot; module is just one example of a particularly useful module which returns values this way.</p>
<p>If only a single item is returned from a subroutine then the Template Toolkit assumes it meant to return a single item (rather than a list of 1 item) and leaves it well alone, returning the single value as it is. If you're executing a database query, for example, you might get 1 item returned, or perhaps many items which are then folded into a list.</p>
<p>The &quot;FOREACH&quot; directive will happily accept either a list or a single item which it will treat as a list. So it's safe to write directives like this, where we assume that the &quot;something&quot; variable is bound to a subroutine which may return one or more items:</p>

<pre>    [% FOREACH item IN something %]
       ...
    [% END %]
</pre>
<p>The automagic promotion of scalars to single item lists means that you can also use list virtual methods safely, even if you only get one item returned. For example:</p>

<pre>    [% something.first   %]
    [% something.join    %]
    [% something.reverse.join(', ') %]
</pre>
<p>Note that this is very much a last-ditch behaviour. If the single item return is an object with a &quot;first&quot; method, for example, then that will be called, as expected, in preference to the list virtual method.</p> <h2>Defining Custom Virtual Methods</h2>
<p>You can define your own virtual methods for scalars, lists and hash arrays. The Template::Stash package variables $SCALAR_OPS, $LIST_OPS and $HASH_OPS are references to hash arrays that define these virtual methods. &quot;HASH_OPS&quot; and &quot;LIST_OPS&quot; methods are subroutines that accept a hash/list reference as the first item. &quot;SCALAR_OPS&quot; are subroutines that accept a scalar value as the first item. Any other arguments specified when the method is called will be passed to the subroutine.</p>

<pre>    # load Template::Stash to make method tables visible
    use Template::Stash;
    # define list method to return new list of odd numbers only
    $Template::Stash::LIST_OPS-&gt;{ odd } = sub {
        my $list = shift;
        return [ grep { $_ % 2 } @$list ];
    };
</pre>
<p>Example template:</p>

<pre>    [% primes = [ 2, 3, 5, 7, 9 ] %]
    [% primes.odd.join(', ') %]         # 3, 5, 7, 9
</pre>
<p>TODO: document the <b>define_vmethod()</b> method which makes this even easier</p>
