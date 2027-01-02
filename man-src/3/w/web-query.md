---
title: "Web::Query(3)"
name: "web-query"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-query/"
description: "Web::Query – Yet another scraping library like jQuery"
---

<p>Web::Query – Yet another scraping library like jQuery</p> <h2>VERSION</h2>
<p>version 1.01</p> <h2>SYNOPSIS</h2>
<pre><code>    use Web::Query;
    wq('http://www.w3.org/TR/html401/')
        -&gt;find('div.head dt')
        -&gt;each(sub {
            my $i = shift;
            printf("%d %s\n", $i+1, $_-&gt;text);
        });</code></pre><h2>DESCRIPTION</h2>
<p>Web::Query is a yet another scraping framework, have a jQuery like interface.</p>
<p>Yes, I know Ingy's pQuery. But it's just alpha quality. It doesn't work. Web::Query built at top of the CPAN modules, HTML::TreeBuilder::XPath, LWP::UserAgent, and HTML::Selector::XPath.</p>
<p>So, this module uses HTML::Selector::XPath and only supports the CSS 3 selector supported by that module. Web::Query doesn't support jQuery's extended queries(yet?). If a selector is passed as a scalar ref, it'll be taken as a straight XPath expression.</p>

<pre>    $wq( '&lt;div&gt;&lt;p&gt;hello&lt;/p&gt;&lt;p&gt;there&lt;/p&gt;&lt;/div&gt;' )-&gt;find( 'p' );       # css selector
    $wq( '&lt;div&gt;&lt;p&gt;hello&lt;/p&gt;&lt;p&gt;there&lt;/p&gt;&lt;/div&gt;' )-&gt;find( \'/div/p' ); # xpath selector
</pre>
<p><b>THIS LIBRARY IS UNDER DEVELOPMENT. ANY API MAY CHANGE WITHOUT NOTICE</b>.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>wq($stuff)</dt> 
<dd>This is a shortcut for &quot;Web::Query-&gt;new($stuff)&quot;. This function is exported by default.</dd>
</dl> <h2>METHODS</h2> <h3>CONSTRUCTORS</h3>
<dl> 
<dt>my $q = Web::Query-&gt;new($stuff, \%options )</dt> 
<dd>Create new instance of Web::Query. You can make the instance from URL(http, https, file scheme), HTML in string, URL in string, URI object, &quot;undef&quot;, and either one HTML::Element object or an array ref of them.  <pre>    # all valid creators
    $q = Web::Query-&gt;new( 'http://techblog.babyl.ca' );
    $q = Web::Query-&gt;new( '&lt;p&gt;foo&lt;/p&gt;' );
    $q = Web::Query-&gt;new( undef );
    </pre> <p>This method throw the exception on unknown $stuff.</p> <p>This method returns undefined value on non-successful response with URL.</p> <p>Currently, the only two valid options are <i>indent</i>, which will be used as the indentation string if the object is printed, and <i>no_space_compacting</i>, which will prevent the compaction of whitespace characters in text blocks.</p> </dd> 
<dt>my $q = Web::Query-&gt;new_from_element($element: HTML::Element)</dt> 
<dd>Create new instance of Web::Query from instance of HTML::Element.</dd> 
<dt>&quot;my $q = Web::Query-&gt;new_from_html($html: Str)&quot;</dt> 
<dd>Create new instance of Web::Query from HTML.</dd> 
<dt>my $q = Web::Query-&gt;new_from_url($url: Str)</dt> 
<dd>Create new instance of Web::Query from URL. <p>If the response is not success(It means /^20[0-9]$/), this method returns undefined value.</p> <p>You can get a last result of response, use the $Web::Query::RESPONSE.</p> <p>Here is a best practical code:</p>  <pre>    my $url = 'http://example.com/';
    my $q = Web::Query-&gt;new_from_url($url)
        or die &quot;Cannot get a resource from $url: &quot; . Web::Query-&gt;last_response()-&gt;status_line;
    </pre> </dd> 
<dt>my $q = Web::Query-&gt;new_from_file($file_name: Str)</dt> 
<dd>Create new instance of Web::Query from file name.</dd>
</dl> <h3>TRAVERSING</h3>
<p><i>add</i></p>
<p>Returns a new object augmented with the new element(s).</p>
<dl> 
<dt>add($html)</dt> 
<dd>An HTML fragment to add to the set of matched elements.</dd> 
<dt>add(@elements)</dt> 
<dd>One or more @elements to add to the set of matched elements. <p>@elements that already are part of the set are not added a second time.</p>  <pre>    my $group = $wq-&gt;find('#foo');         # collection has 1 element
    $group = $group-&gt;add( '#bar', $wq );   # 2 elements
    $group-&gt;add( '#foo', $wq );            # still 2 elements
    </pre> </dd> 
<dt>add($wq)</dt> 
<dd>An existing Web::Query object to add to the set of matched elements.</dd> 
<dt>add($selector, $context)</dt> 
<dd>$selector is a string representing a selector expression to find additional elements to add to the set of matched elements. <p>$context is the point in the document at which the selector should begin matching</p> </dd>
</dl>
<p><i>contents</i></p>
<p>Get the immediate children of each element in the set of matched elements, including text and comment nodes.</p>
<p><i>each</i></p>
<p>Visit each nodes. $i is a counter value, 0 origin. $elem is iteration item. $_ is localized by $elem.</p>

<pre>    $q-&gt;each(sub { my ($i, $elem) = @_; ... })
</pre>
<p><i>end</i></p>
<p>Back to the before context like jQuery.</p>
<p><i>filter</i></p>
<p>Reduce the elements to those that pass the function's test.</p>

<pre>    $q-&gt;filter(sub { my ($i, $elem) = @_; ... })
</pre>
<p><i>find</i></p>
<p>Get the descendants of each element in the current set of matched elements, filtered by a selector.</p>

<pre>    my $q2 = $q-&gt;find($selector); # $selector is a CSS3 selector.
</pre>
<p><b>NOTE</b> If you want to match the element itself, use &quot;filter&quot;.</p>
<p><b>INCOMPATIBLE CHANGE</b> From v0.14 to v0.19 (inclusive) <b>find()</b> also matched the element itself, which is not jQuery compatible. You can achieve that result using filter(), add() and find():</p>

<pre>    my $wq = wq('&lt;div class=&quot;foo&quot;&gt;&lt;p class=&quot;foo&quot;&gt;bar&lt;/p&gt;&lt;/div&gt;'); # needed because we don't have a global document like jQuery does
    print $wq-&gt;filter('.foo')-&gt;add($wq-&gt;find('.foo'))-&gt;as_html; # &lt;div class=&quot;foo&quot;&gt;&lt;p class=&quot;foo&quot;&gt;bar&lt;/p&gt;&lt;/div&gt;&lt;p class=&quot;foo&quot;&gt;bar&lt;/p&gt;
</pre>
<p><i>first</i></p>
<p>Return the first matching element.</p>
<p>This method constructs a new Web::Query object from the first matching element.</p>
<p><i>last</i></p>
<p>Return the last matching element.</p>
<p>This method constructs a new Web::Query object from the last matching element.</p>
<p><i>match($selector)</i></p>
<p>Returns a boolean indicating if the elements match the $selector.</p>
<p>In scalar context returns only the boolean for the first element.</p>
<p>For the reverse of not(), see filter().</p>
<p><i>not($selector)</i></p>
<p>Returns all the elements not matching the $selector.</p>

<pre>    # $do_for_love will be every thing, except #that
    my $do_for_love = $wq-&gt;find('thing')-&gt;not('#that');
</pre>
<p><i>and_back</i></p>
<p>Add the previous set of elements to the current one.</p>

<pre>    # get the h1 plus everything until the next h1
    $wq-&gt;find('h1')-&gt;next_until('h1')-&gt;and_back;
</pre>
<p><i>map</i></p>
<p>Creates a new array with the results of calling a provided function on every element.</p>

<pre>    $q-&gt;map(sub { my ($i, $elem) = @_; ... })
</pre>
<p><i>parent</i></p>
<p>Get the parent of each element in the current set of matched elements.</p>
<p><i>prev</i></p>
<p>Get the previous node of each element in the current set of matched elements.</p>

<pre>    my $prev = $q-&gt;prev;
</pre>
<p><i>next</i></p>
<p>Get the next node of each element in the current set of matched elements.</p>

<pre>   my $next = $q-&gt;next;
</pre>
<p><i>next_until( </i><i>$selector</i><i> )</i></p>
<p>Get all subsequent siblings, up to (but not including) the next node matched $selector.</p> <h3>MANIPULATION</h3>
<p><i>add_class</i></p>
<p>Adds the specified class(es) to each of the set of matched elements.</p>

<pre>    # add class 'foo' to &lt;p&gt; elements
    wq('&lt;div&gt;&lt;p&gt;foo&lt;/p&gt;&lt;p&gt;bar&lt;/p&gt;&lt;/div&gt;')-&gt;find('p')-&gt;add_class('foo');
</pre>
<p><i>toggle_class( </i><i>@classes</i><i> )</i></p>
<p>Toggles the given class or classes on each of the element. I.e., if the element had the class, it'll be removed, and if it hadn't, it'll be added.</p>
<p>Classes are toggled once, no matter how many times they appear in the argument list.</p>

<pre>    $q-&gt;toggle_class( 'foo', 'foo', 'bar' );
    # equivalent to
    
    $q-&gt;toggle_class('foo')-&gt;toggle_class('bar');
    # and not
    $q-&gt;toggle_class('foo')-&gt;toggle_class('foo')-&gt;toggle_class('bar');
</pre>
<p><i>after</i></p>
<p>Insert content, specified by the parameter, after each element in the set of matched elements.</p>

<pre>    wq('&lt;div&gt;&lt;p&gt;foo&lt;/p&gt;&lt;/div&gt;')-&gt;find('p')
                               -&gt;after('&lt;b&gt;bar&lt;/b&gt;')
                               -&gt;end
                               -&gt;as_html; # &lt;div&gt;&lt;p&gt;foo&lt;/p&gt;&lt;b&gt;bar&lt;/b&gt;&lt;/div&gt;
</pre>
<p>The content can be anything accepted by &quot;new&quot;.</p>
<p><i>append</i></p>
<p>Insert content, specified by the parameter, to the end of each element in the set of matched elements.</p>

<pre>    wq('&lt;div&gt;&lt;/div&gt;')-&gt;append('&lt;p&gt;foo&lt;/p&gt;')-&gt;as_html; # &lt;div&gt;&lt;p&gt;foo&lt;/p&gt;&lt;/div&gt;
</pre>
<p>The content can be anything accepted by &quot;new&quot;.</p>
<p><i>as_html</i></p>
<p>Returns the string representations of either the first or all elements, depending if called in list or scalar context.</p>
<p>If given an argument &quot;join&quot;, the string representations of the elements will be concatenated with the given string.</p>

<pre>    wq( '&lt;div&gt;&lt;p&gt;foo&lt;/p&gt;&lt;p&gt;bar&lt;/p&gt;&lt;/div&gt;' )
        -&gt;find('p')
        -&gt;as_html( join =&gt; '!' );
    # &lt;p&gt;foo&lt;/p&gt;!&lt;p&gt;bar&lt;/p&gt;
</pre>
<p><i>&quot; attr &quot;</i><i></i></p>
<p>Get/set attribute values.</p>
<p>In getter mode, it'll return either the values of the attribute for all elements of the set, or only the first one depending of the calling context.</p>

<pre>    my @values = $q-&gt;attr('style');      # style of all elements
    my $first_value = $q-&gt;attr('style'); # style of first element
</pre>
<p>In setter mode, it'll set attributes value for all elements, and return back the original object for easy chaining.</p>

<pre>    $q-&gt;attr( 'alt' =&gt; 'a picture' )-&gt;find( ... );
    # can pass more than 1 element too
    $q-&gt;attr( alt =&gt; 'a picture', src =&gt; 'file:///...' );
</pre>
<p>The value passed for an attribute can be a code ref. In that case, the code will be called with $_ set to the current attribute value. If the code modifies $_, the attribute will be updated with the new value.</p>

<pre>    $q-&gt;attr( alt =&gt; sub { $_ ||= 'A picture' } );
</pre>
<p><i>&quot; id &quot;</i><i></i></p>
<p>Get/set the elements's id attribute.</p>
<p>In getter mode, it behaves just like attr().</p>
<p>In setter mode, it behaves like attr(), but with the following exceptions.</p>
<p>If the attribute value is a scalar, it'll be only assigned to the first element of the set (as ids are supposed to be unique), and the returned object will only contain that first element.</p>

<pre>    my $first_element = $q-&gt;id('the_one');
</pre>
<p>It's possible to set the ids of all the elements by passing a sub to id(). The sub is given the same arguments as for each(), and its return value is taken to be the new id of the elements.</p>

<pre>    $q-&gt;id( sub { my $i = shift;  'foo_' . $i } );
</pre>
<p><i>&quot; name &quot;</i><i></i></p>
<p>Get/set the elements's 'name' attribute.</p>

<pre>    my $name = $q-&gt;name;  # equivalent to $q-&gt;attr( 'name' );
    $q-&gt;name( 'foo' );    # equivalent to $q-&gt;attr( name =&gt; 'foo' );
</pre>
<p><i>&quot; data &quot;</i><i></i></p>
<p>Get/set the elements's 'data-*name*' attributes.</p>

<pre>    my $data = $q-&gt;data('foo');  # equivalent to $q-&gt;attr( 'data-foo' );
    $q-&gt;data( 'foo' =&gt; 'bar' );  # equivalent to $q-&gt;attr( 'data-foo' =&gt; 'bar' );
</pre>
<p><i>tagname</i></p>
<p>Get/Set the tag name of elements.</p>

<pre>    my $name = $q-&gt;tagname;
    $q-&gt;tagname($new_name);
</pre>
<p><i>before</i></p>
<p>Insert content, specified by the parameter, before each element in the set of matched elements.</p>

<pre>    wq('&lt;div&gt;&lt;p&gt;foo&lt;/p&gt;&lt;/div&gt;')-&gt;find('p')
                               -&gt;before('&lt;b&gt;bar&lt;/b&gt;')
                               -&gt;end
                               -&gt;as_html; # &lt;div&gt;&lt;b&gt;bar&lt;/b&gt;&lt;p&gt;foo&lt;/p&gt;&lt;/div&gt;
</pre>
<p>The content can be anything accepted by &quot;new&quot;.</p>
<p><i>clone</i></p>
<p>Create a deep copy of the set of matched elements.</p>
<p><i>detach</i></p>
<p>Remove the set of matched elements from the DOM.</p>
<p><i>has_class</i></p>
<p>Determine whether any of the matched elements are assigned the given class.</p>
<p><i>&quot; html &quot;</i><i></i></p>
<p>Get/Set the innerHTML.</p>

<pre>    my @html = $q-&gt;html();
    my $html = $q-&gt;html(); # 1st matching element only
    $q-&gt;html('&lt;p&gt;foo&lt;/p&gt;');
</pre>
<p><i>insert_before</i></p>
<p>Insert every element in the set of matched elements before the target.</p>
<p><i>insert_after</i></p>
<p>Insert every element in the set of matched elements after the target.</p>
<p><i>&quot; prepend &quot;</i><i></i></p>
<p>Insert content, specified by the parameter, to the beginning of each element in the set of matched elements.</p>
<p><i>remove</i></p>
<p>Delete the elements associated with the object from the DOM.</p>

<pre>    # remove all &lt;blink&gt; tags from the document
    $q-&gt;find('blink')-&gt;remove;
</pre>
<p><i>remove_class</i></p>
<p>Remove a single class, multiple classes, or all classes from each element in the set of matched elements.</p>
<p><i>replace_with</i></p>
<p>Replace the elements of the object with the provided replacement. The replacement can be a string, a &quot;Web::Query&quot; object or an anonymous function. The anonymous function is passed the index of the current node and the node itself (with is also localized as $_).</p>

<pre>    my $q = wq( '&lt;p&gt;&lt;b&gt;Abra&lt;/b&gt;&lt;i&gt;cada&lt;/i&gt;&lt;u&gt;bra&lt;/u&gt;&lt;/p&gt;' );
    $q-&gt;find('b')-&gt;replace_with('&lt;a&gt;Ocus&lt;/a&gt;);
        # &lt;p&gt;&lt;a&gt;Ocus&lt;/a&gt;&lt;i&gt;cada&lt;/i&gt;&lt;u&gt;bra&lt;/u&gt;&lt;/p&gt;
    $q-&gt;find('u')-&gt;replace_with($q-&gt;find('b'));
        # &lt;p&gt;&lt;i&gt;cada&lt;/i&gt;&lt;b&gt;Abra&lt;/b&gt;&lt;/p&gt;
    $q-&gt;find('i')-&gt;replace_with(sub{ 
        my $name = $_-&gt;text;
        return &quot;&lt;$name&gt;&lt;/$name&gt;&quot;;
    });
        # &lt;p&gt;&lt;b&gt;Abra&lt;/b&gt;&lt;cada&gt;&lt;/cada&gt;&lt;u&gt;bra&lt;/u&gt;&lt;/p&gt;
</pre>
<p><i>size</i></p>
<p>Return the number of elements in the Web::Query object.</p>

<pre>    wq('&lt;div&gt;&lt;p&gt;foo&lt;/p&gt;&lt;p&gt;bar&lt;/p&gt;&lt;/div&gt;')-&gt;find('p')-&gt;size; # 2
</pre>
<p><i>text</i></p>
<p>Get/Set the text.</p>

<pre>    my @text = $q-&gt;text();
    my $text = $q-&gt;text(); # 1st matching element only
    $q-&gt;text('text');
</pre>
<p>If called in a scalar context, only return the string representation of the first element</p> <h3>OTHERS</h3>
<dl> 
<dt>Web::Query-&gt;<b>last_response()</b></dt> 
<dd>Returns last HTTP response status that generated by new_from_url().</dd>
</dl> <h2>HOW DO I CUSTOMIZE USER AGENT?</h2>
<p>You can specify your own instance of LWP::UserAgent.</p>

<pre>    $Web::Query::UserAgent = LWP::UserAgent-&gt;new( agent =&gt; 'Mozilla/5.0' );
</pre> <h2>FAQ AND TROUBLESHOOTING</h2> <h3>How to find XML processing instructions in a document?</h3>
<p>It's possible with Web::Query::LibXML and by using an xpath expression with find():</p>

<pre>    # find &lt;?xml-stylesheet ... ?&gt;
    $q-&gt;find(\&quot;//processing-instruction('xml-stylesheet')&quot;);
</pre>
<p>However, note that the support for processing instructions in HTML::TreeBuilder::LibXML::Node is sketchy, so there are methods like attr() that won't work.</p> <h3>Can't get the content of script elements</h3>
<p>The &lt;script&gt; tag is treated differently by HTML::TreeBuilder, the parser used by Web::Query. To retrieve the content, you can use either the method html() (with the caveat that the content will be escaped), or use Web::Query::LibXML, which parse the 'script' element differently.</p>

<pre>    my $node = &quot;&lt;script&gt;var x = '&lt;p&gt;foo&lt;/p&gt;';&lt;/script&gt;&quot;;
    say Web::Query::wq( $node )-&gt;text;  
        # nothing is printed!
        
    say Web::Query::wq( $node )-&gt;html;  
        # var x = &amp;#39;&amp;lt;p&amp;gt;foo&amp;lt;/p&amp;gt;&amp;#39;;
    say Web::Query::LibXML::wq( $node )-&gt;text;
        # var x = '&lt;p&gt;foo&lt;/p&gt;';
        
    say Web::Query::LibXML::wq( $node )-&gt;html;
        # var x = '&amp;lt;p&amp;gt;foo&amp;lt;/p&amp;gt;';
</pre> <h2>INCOMPATIBLE CHANGES</h2>
<dl> 
<dt>0.10</dt> 
<dd><b>new_from_url()</b> is no longer throws exception on bad response from HTTP server.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom AAJKLFJEF@ GMAIL COM&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>pQuery</dt> 
 
<dt>XML::LibXML::jQuery</dt> 

</dl> <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/tokuhirom/Web-Query/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
