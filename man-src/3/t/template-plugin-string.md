---
title: "Template::Plugin::String(3)"
name: "template-plugin-string"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-string/"
description: "Template::Plugin::String – Object oriented interface for string manipulation"
---

<p>Template::Plugin::String – Object oriented interface for string manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>    # create String objects via USE directive
    [% USE String %]
    [% USE String 'initial text' %]
    [% USE String text =&gt; 'initial text' %]
    # or from an existing String via new()
    [% newstring = String.new %]
    [% newstring = String.new('newstring text') %]
    [% newstring = String.new( text =&gt; 'newstring text' ) %]
    # or from an existing String via copy()
    [% newstring = String.copy %]
    # append text to string
    [% String.append('text to append') %]
    # format left, right or center/centre padded
    [% String.left(20) %]
    [% String.right(20) %]
    [% String.center(20) %]   # American spelling
    [% String.centre(20) %]   # European spelling
    # and various other methods...</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a &quot;String&quot; class for doing stringy things to text in an object-oriented way.</p>
<p>You can create a &quot;String&quot; object via the &quot;USE&quot; directive, adding any initial text value as an argument or as the named parameter &quot;text&quot;.</p>

<pre>    [% USE String %]
    [% USE String 'initial text' %]
    [% USE String text='initial text' %]
</pre>
<p>The object created will be referenced as &quot;String&quot; by default, but you can provide a different variable name for the object to be assigned to:</p>

<pre>    [% USE greeting = String 'Hello World' %]
</pre>
<p>Once you've got a &quot;String&quot; object, you can use it as a prototype to create other &quot;String&quot; objects with the new() method.</p>

<pre>    [% USE String %]
    [% greeting = String.new('Hello World') %]
</pre>
<p>The new() method also accepts an initial text string as an argument or the named parameter &quot;text&quot;.</p>

<pre>    [% greeting = String.new( text =&gt; 'Hello World' ) %]
</pre>
<p>You can also call copy() to create a new &quot;String&quot; as a copy of the original.</p>

<pre>    [% greet2 = greeting.copy %]
</pre>
<p>The &quot;String&quot; object has a text() method to return the content of the string.</p>

<pre>    [% greeting.text %]
</pre>
<p>However, it is sufficient to simply print the string and let the overloaded stringification operator call the text() method automatically for you.</p>

<pre>    [% greeting %]
</pre>
<p>Thus, you can treat &quot;String&quot; objects pretty much like any regular piece of text, interpolating it into other strings, for example:</p>

<pre>    [% msg = &quot;It printed '$greeting' and then dumped core\n&quot; %]
</pre>
<p>You also have the benefit of numerous other methods for manipulating the string.</p>

<pre>    [% msg.append(&quot;PS  Don't eat the yellow snow&quot;) %]
</pre>
<p>Note that all methods operate on and mutate the contents of the string itself. If you want to operate on a copy of the string then simply take a copy first:</p>

<pre>    [% msg.copy.append(&quot;PS  Don't eat the yellow snow&quot;) %]
</pre>
<p>These methods return a reference to the &quot;String&quot; object itself. This allows you to chain multiple methods together.</p>

<pre>    [% msg.copy.append('foo').right(72) %]
</pre>
<p>It also means that in the above examples, the &quot;String&quot; is returned which causes the text() method to be called, which results in the new value of the string being printed. To suppress printing of the string, you can use the &quot;CALL&quot; directive.</p>

<pre>    [% foo = String.new('foo') %]
    [% foo.append('bar') %]         # prints &quot;foobar&quot;
    [% CALL foo.append('bar') %]    # nothing
</pre> <h2>CONSTRUCTOR METHODS</h2>
<p>These methods are used to create new &quot;String&quot; objects.</p> <h3><b>new()</b></h3>
<p>Creates a new string using an initial value passed as a positional argument or the named parameter &quot;text&quot;.</p>

<pre>    [% USE String %]
    [% msg = String.new('Hello World') %]
    [% msg = String.new( text =&gt; 'Hello World' ) %]
</pre> <h3><b>copy()</b></h3>
<p>Creates a new &quot;String&quot; object which contains a copy of the original string.</p>

<pre>    [% msg2 = msg.copy %]
</pre> <h2>INSPECTOR METHODS</h2>
<p>These methods are used to examine the string.</p> <h3><b>text()</b></h3>
<p>Returns the internal text value of the string. The stringification operator is overloaded to call this method. Thus the following are equivalent:</p>

<pre>    [% msg.text %]
    [% msg %]
</pre> <h3><b>length()</b></h3>
<p>Returns the length of the string.</p>

<pre>    [% USE String(&quot;foo&quot;) %]
    [% String.length %]   # =&gt; 3
</pre> <h3>search($pattern)</h3>
<p>Searches the string for the regular expression specified in $pattern returning true if found or false otherwise.</p>

<pre>    [% item = String.new('foo bar baz wiz waz woz') %]
    [% item.search('wiz') ? 'WIZZY! :-)' : 'not wizzy :-(' %]
</pre> <h3>split($pattern, $limit)</h3>
<p>Splits the string based on the delimiter $pattern and optional $limit. Delegates to Perl's internal split() so the parameters are exactly the same.</p>

<pre>    [% FOREACH item.split %]
         ...
    [% END %]
    [% FOREACH item.split('baz|waz') %]
         ...
    [% END %]
</pre> <h2>MUTATOR METHODS</h2>
<p>These methods modify the internal value of the string. For example:</p>

<pre>    [% USE str=String('foobar') %]
    [% str.append('.html') %]   # str =&gt; 'foobar.html'
</pre>
<p>The value of &quot;str&quot; is now '&quot;foobar.html&quot;'. If you don't want to modify the string then simply take a copy first.</p>

<pre>    [% str.copy.append('.html') %]
</pre>
<p>These methods all return a reference to the &quot;String&quot; object itself. This has two important benefits. The first is that when used as above, the &quot;String&quot; object '&quot;str&quot;' returned by the append() method will be stringified with a call to its text() method. This will return the newly modified string content. In other words, a directive like:</p>

<pre>    [% str.append('.html') %]
</pre>
<p>will update the string and also print the new value. If you just want to update the string but not print the new value then use &quot;CALL&quot;.</p>

<pre>    [% CALL str.append('.html') %]
</pre>
<p>The other benefit of these methods returning a reference to the &quot;String&quot; is that you can chain as many different method calls together as you like. For example:</p>

<pre>    [% String.append('.html').trim.format(href) %]
</pre>
<p>Here are the methods:</p> <h3>push($suffix, ...) / append($suffix, ...)</h3>
<p>Appends all arguments to the end of the string. The append() method is provided as an alias for push().</p>

<pre>    [% msg.push('foo', 'bar') %]
    [% msg.append('foo', 'bar') %]
</pre> <h3>pop($suffix)</h3>
<p>Removes the suffix passed as an argument from the end of the String.</p>

<pre>    [% USE String 'foo bar' %]
    [% String.pop(' bar')   %]   # =&gt; 'foo'
</pre> <h3>unshift($prefix, ...) / prepend($prefix, ...)</h3>
<p>Prepends all arguments to the beginning of the string. The prepend() method is provided as an alias for unshift().</p>

<pre>    [% msg.unshift('foo ', 'bar ') %]
    [% msg.prepend('foo ', 'bar ') %]
</pre> <h3>shift($prefix)</h3>
<p>Removes the prefix passed as an argument from the start of the String.</p>

<pre>    [% USE String 'foo bar' %]
    [% String.shift('foo ') %]   # =&gt; 'bar'
</pre> <h3>left($pad)</h3>
<p>If the length of the string is less than $pad then the string is left formatted and padded with spaces to $pad length.</p>

<pre>    [% msg.left(20) %]
</pre> <h3>right($pad)</h3>
<p>As per <b>left()</b> but right padding the &quot;String&quot; to a length of $pad.</p>

<pre>    [% msg.right(20) %]
</pre> <h3>center($pad) / centre($pad)</h3>
<p>As per <b>left()</b> and <b>right()</b> but formatting the &quot;String&quot; to be centered within a space padded string of length $pad. The centre() method is provided as an alias for center().</p>

<pre>    [% msg.center(20) %]    # American spelling
    [% msg.centre(20) %]    # European spelling
</pre> <h3>format($format)</h3>
<p>Apply a format in the style of sprintf() to the string.</p>

<pre>    [% USE String(&quot;world&quot;) %]
    [% String.format(&quot;Hello %s\n&quot;) %]  # =&gt; &quot;Hello World\n&quot;
</pre> <h3><b>upper()</b></h3>
<p>Converts the string to upper case.</p>

<pre>    [% USE String(&quot;foo&quot;) %]
    [% String.upper %]  # =&gt; 'FOO'
</pre> <h3><b>lower()</b></h3>
<p>Converts the string to lower case</p>

<pre>    [% USE String(&quot;FOO&quot;) %]
    [% String.lower %]  # =&gt; 'foo'
</pre> <h3><b>capital()</b></h3>
<p>Converts the first character of the string to upper case.</p>

<pre>    [% USE String(&quot;foo&quot;) %]
    [% String.capital %]  # =&gt; 'Foo'
</pre>
<p>The remainder of the string is left untouched. To force the string to be all lower case with only the first letter capitalised, you can do something like this:</p>

<pre>    [% USE String(&quot;FOO&quot;) %]
    [% String.lower.capital %]  # =&gt; 'Foo'
</pre> <h3><b>chop()</b></h3>
<p>Removes the last character from the string.</p>

<pre>    [% USE String(&quot;foop&quot;) %]
    [% String.chop %]   # =&gt; 'foo'
</pre> <h3><b>chomp()</b></h3>
<p>Removes the trailing newline from the string.</p>

<pre>    [% USE String(&quot;foo\n&quot;) %]
    [% String.chomp %]  # =&gt; 'foo'
</pre> <h3><b>trim()</b></h3>
<p>Removes all leading and trailing whitespace from the string</p>

<pre>    [% USE String(&quot;   foo   \n\n &quot;) %]
    [% String.trim %]   # =&gt; 'foo'
</pre> <h3><b>collapse()</b></h3>
<p>Removes all leading and trailing whitespace and collapses any sequences of multiple whitespace to a single space.</p>

<pre>    [% USE String(&quot; \n\r  \t  foo   \n \n bar  \n&quot;) %]
    [% String.collapse %]   # =&gt; &quot;foo bar&quot;
</pre> <h3>truncate($length, $suffix)</h3>
<p>Truncates the string to $length characters.</p>

<pre>    [% USE String('long string') %]
    [% String.truncate(4) %]  # =&gt; 'long'
</pre>
<p>If $suffix is specified then it will be appended to the truncated string. In this case, the string will be further shortened by the length of the suffix to ensure that the newly constructed string complete with suffix is exactly $length characters long.</p>

<pre>    [% USE msg = String('Hello World') %]
    [% msg.truncate(8, '...') %]   # =&gt; 'Hello...'
</pre> <h3>replace($search, $replace)</h3>
<p>Replaces all occurrences of $search in the string with $replace.</p>

<pre>    [% USE String('foo bar foo baz') %]
    [% String.replace('foo', 'wiz')  %]  # =&gt; 'wiz bar wiz baz'
</pre> <h3>remove($search)</h3>
<p>Remove all occurrences of $search in the string.</p>

<pre>    [% USE String('foo bar foo baz') %]
    [% String.remove('foo ')  %]  # =&gt; 'bar baz'
</pre> <h3>repeat($count)</h3>
<p>Repeats the string $count times.</p>

<pre>    [% USE String('foo ') %]
    [% String.repeat(3)  %]  # =&gt; 'foo foo foo '
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin</p>
