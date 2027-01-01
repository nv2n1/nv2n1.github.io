---
title: "Data::DPath(3)"
name: "data-dpath"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dpath/"
description: "Data::DPath – DPath is not XPath!"
---

<p>Data::DPath – DPath is not XPath!</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::DPath 'dpath';
 my $data  = {
              AAA  =&gt; { BBB =&gt; { CCC  =&gt; [ qw/ XXX YYY ZZZ / ] },
                        RRR =&gt; { CCC  =&gt; [ qw/ RR1 RR2 RR3 / ] },
                        DDD =&gt; { EEE  =&gt; [ qw/ uuu vvv www / ] },
                      },
             };
 
 # Perl 5.8 style
 my @resultlist = dpath('/AAA/*/CCC')-&gt;match($data); # ( ['XXX', 'YYY', 'ZZZ'], [ 'RR1', 'RR2', 'RR3' ] )
 
 # Perl 5.10 style using overloaded smartmatch operator
 my $resultlist = $data ~~ dpath '/AAA/*/CCC';        # [ ['XXX', 'YYY', 'ZZZ'], [ 'RR1', 'RR2', 'RR3' ] ]</code></pre><p>Note that the match() function returns an array but the overloaded "~~" operator returns an array reference (that's a limitation of overloading).</p><p>Various other example paths from "t/data_dpath.t" (not neccessarily fitting to above data structure):</p><pre><code> $data ~~ dpath '/AAA/*/CCC'
 $data ~~ dpath '/AAA/BBB/CCC/../..'    # parents  (..)
 $data ~~ dpath '//AAA'                 # anywhere (//)
 $data ~~ dpath '//AAA/*'               # anywhere + anystep
 $data ~~ dpath '//AAA/*[size == 3]'    # filter by arrays/hash size
 $data ~~ dpath '//AAA/*[size != 3]'    # filter by arrays/hash size
 $data ~~ dpath '/"EE/E"/CCC'           # quote strange keys
 $data ~~ dpath '/AAA/BBB/CCC/*[1]'     # filter by array index
 $data ~~ dpath '/AAA/BBB/CCC/*[ idx == 1 ]' # same, filter by array index
 $data ~~ dpath '//AAA/BBB/*[key eq "CCC"]'  # filter by exact keys
 $data ~~ dpath '//AAA/*[ key =~ /CC/ ]'     # filter by regex matching keys
 $data ~~ dpath '//CCC/*[ value eq "RR2" ]'  # filter by values of hashes</code></pre><p>See full details in "t/data_dpath.t".</p><p>You can get references into the $data data structure by using "dpathr":</p><pre><code> $data ~~ dpathr '//AAA/BBB/*'
 # etc.</code></pre><p>You can request iterators to do incremental searches using "dpathi":</p><pre><code> my $benchmarks_iter = dpathi($data)-&gt;isearch("//Benchmark");
 while ($benchmarks_iter-&gt;isnt_exhausted)
 {
     my $benchmark = $benchmarks_iter-&gt;value;
     my $ancestors_iter = $benchmark-&gt;isearch ("/::ancestor");
     while ($ancestors_iter-&gt;isnt_exhausted)
     {
         my $ancestor = $ancestors_iter-&gt;value;
         print Dumper( $ancestor-&gt;deref );
     }
 }</code></pre><p>This finds all elements anywhere behind a key "Benchmark" and for each one found print all its ancestors, respectively. See also chapter Iterator style.</p><h2>ABOUT</h2>
<p>With this module you can address points in a datastructure by describing a &quot;path&quot; to it using hash keys, array indexes or some wildcard-like steps. It is inspired by XPath but differs from it.</p> <h3>Why not XPath?</h3>
<p>XPath is for XML. DPath is for data structures, with a stronger Perl focus.</p>
<p>Although XML documents are data structures, they are special.</p>
<p>Elements in XML always have an order which is in contrast to hash keys in Perl.</p>
<p>XML elements names on same level can be repeated, not so in hashes.</p>
<p>XML element names are more limited than arbitrary strange hash keys.</p>
<p>XML elements can have attributes and those can be addressed by XPath; Perl data structures do not need this. On the other side, data structures in Perl can contain blessed elements, DPath can address this.</p>
<p>XML has namespaces, data structures have not.</p>
<p>Arrays starting with index 1 as in XPath would be confusing to read for data structures.</p>
<p>DPath allows filter expressions that are in fact just Perl expressions not an own sub language as in XPath.</p> <h3>Comparison with Data::Path</h3>
<p>There is a similar approach on CPAN, Data::Path. Here is a comparison matrix between Data::Path and Data::DPath.</p>
<p>(Warning: <b>alpha</b> grade comparison ahead, not yet fully verified, only evaluated by reading the source. Speed comparison not really benchmarked.)</p>

<pre> ---------------------------------------------------------------------
 Criteria             Data::Path           Data::DPath
 ---------------------------------------------------------------------
 
 real XPath syntax    no                   no
 
 ---------------------------------------------------------------------
 
 allow strange,       YES                  YES
 non-xml but
 perl-like            although
 hash keys            limited,
                      see next
 ---------------------------------------------------------------------
 
 allows special       no                   YES
 chars of own
 path syntax in                            you can quote everything
 hash keys
 (&quot;/[]|*.&quot;)
 
 ---------------------------------------------------------------------
 
 call subs in         YES                  no
 data structure,
 like:
 /method()
 ---------------------------------------------------------------------
 
 callbacks on         YES                  no
 not found keys
 
 ---------------------------------------------------------------------
 
 element &quot;//&quot;         no                   YES
 for &quot;ANYWHERE&quot;
 (//foo/bar)
 
 ---------------------------------------------------------------------
 
 element &quot;.&quot;          no                   YES
 for &quot;NOSTEP&quot; or
 &quot;actual position&quot;
 (/.[filter expr])
 
 ---------------------------------------------------------------------
 
 element &quot;..&quot;         no                   YES
 for &quot;PARENT&quot;
 (//foo/..)
 
 ---------------------------------------------------------------------
 
 element &quot;::ancestor&quot; no                   YES
 for &quot;ANCESTOR&quot;
 (//foo/::ancestor)
 
 ---------------------------------------------------------------------
 
 element              no                   YES
 &quot;::ancestor-or-self&quot;
 
 ---------------------------------------------------------------------
 
 element &quot;*&quot;          no                   YES
 for &quot;ANYSTEP&quot; or
 &quot;all subelements&quot;
 (/foo/*)
 
 ---------------------------------------------------------------------
 
 array access         YES                  YES
 like /foo[4]
                      although             including negative indexes
                      limited              and whitespace awareness
 
 ---------------------------------------------------------------------
 
 complex              no                   YES
 filter expressions
 like                                      full Perl expressions
 /foo[size == 3] or                        plus sugar functions
 /.[isa(&quot;Foo::Bar&quot;)]
 
 ---------------------------------------------------------------------
 
 works with           YES                  YES
 blessed subelements
 
 ---------------------------------------------------------------------
 
 arrays start         YES                  YES
 with index 0
 (in contrast
 to 1 as in XPath)
 
 ---------------------------------------------------------------------
 
 array semantics      /foo[2]              /foo/*[2]
 is a bit different
 
 ---------------------------------------------------------------------
 
 handling of          croak                RETURN EMPTY
 not matching
 paths                but can be
                      overwritten
                      as callback
 
 ---------------------------------------------------------------------
 
 usage sugar          none                 overloaded '~~' operator
 
 ---------------------------------------------------------------------
 
 Speed                FAST                 quite fast
 
                      - raw Perl           - probably comparable
                      - considered fast      speed with expressions
                                             that Data::Path handles
                                           - slower on fuzzy paths,
                                             eg. with many &quot;//&quot; in it
 
 ---------------------------------------------------------------------
 
 Perl Versions        5.6+                 5.8+
 
 ---------------------------------------------------------------------
 
 Install chance       100%                 90%
 (http://deps
  .cpantesters
  .org)
 
 ---------------------------------------------------------------------
</pre>
<p><i>Summary</i></p>
<p>Generally Data::Path is for simpler use cases but does not suffer from surrounding meta problems: it has no dependencies, is fast and works on practically every Perl version.</p>
<p>Whereas Data::DPath provides more XPath-alike features, but isn't quite as fast and has more dependencies.</p> <h2>Security warning</h2>
<p><b>Watch out!</b> This module &quot;eval&quot;s parts of provided dpaths (in particular: the filter expressions). Don't use it if you don't trust your paths.</p>
<p>Since v0.41 the filter expressions are secured using Safe.pm to only allow basic Perl core ops. This provides more safety but is also significantly slower. To unrestrict this to pre-v0.41 raw &quot;eval&quot; behaviour you can set $Data::DPath::USE_SAFE to False:</p>

<pre>  local $Data::DPath::USE_SAFE;
  # dpath '//CCC//*[ unsecure_perl_expression ]'
</pre>
<p>Read Safe.pm to understand how secure this is.</p> <h2>FUNCTIONS</h2> <h3>dpath( $path_str )</h3>
<p>Meant as the front end function for everyday use of Data::DPath. It takes a path string and returns a &quot;Data::DPath::Path&quot; object on which the match method can be called with data structures and the operator &quot;~~&quot; is overloaded.</p>
<p>The function is prototyped to take exactly one argument so that you can omit the parens in many cases.</p>
<p>See SYNOPSIS.</p> <h3>dpathr( $path_str )</h3>
<p>Same as &quot;dpath&quot; but toggles that results are references to the matched points in the data structure.</p> <h3>dpathi( $data )</h3>
<p>This is a different, iterator style, approach.</p>
<p>You provide the data structure on which to work and get back a current context containing the root element (as if you had searched for the path &quot;/&quot;), and now you can do incremental searches using &quot;isearch&quot;.</p>
<p>See chapter Iterator style below for details.</p> <h2>API METHODS</h2> <h3>match( $data, $path )</h3>
<p>Returns an array of all values in $data that match the $path.</p> <h3>matchr( $data, $path )</h3>
<p>Returns an array ref of all values in $data that match the $path.</p> <h2>OPERATOR</h2> <h3>~~</h3>
<p>Does a &quot;match&quot; of a dpath against a data structure.</p>
<p>Due to the <b>matching</b> nature of DPath the operator &quot;~~&quot; should make your code more readable.</p> <h2>THE DPATH LANGUAGE</h2> <h3>Synopsis</h3>
<pre> /AAA/BBB/CCC
 /AAA/*/CCC
 //CCC/*
 //CCC/*[2]
 //CCC/*[size == 3]
 //CCC/*[size != 3]
 /&quot;EE/E&quot;/CCC
 /AAA/BBB/CCC/*[1]
 /AAA/BBB/CCC/*[ idx == 1 ]
 //AAA/BBB/*[key eq &quot;CCC&quot;]
 //AAA/*[ key =~ /CC/ ]
 //CCC/*[value eq &quot;RR2&quot;]
 //.[ size == 4 ]
 /.[ isa(&quot;Funky::Stuff&quot;) ]/.[ size == 5 ]/.[ reftype eq &quot;ARRAY&quot; ]
</pre> <h3>Modeled on XPath</h3>
<p>The basic idea is that of XPath: define a way through a datastructure and allow some funky ways to describe fuzzy ways. The syntax is roughly looking like XPath but in fact have not much more in common.</p>
<p><i>Some wording</i></p>
<p>I call the whole path a, well, <b>path</b>.</p>
<p>It consists of single (<b>path</b>) <b>steps</b> that are divided by the path separator &quot;/&quot;.</p>
<p>Each step can have a <b>filter</b> appended in brackets &quot;[]&quot; that narrows down the matching set of results.</p>
<p>Additional functions provided inside the filters are called, well, <b>filter functions</b>.</p>
<p>Each step has a set of <b>point</b>s relative to the set of points before this step, all starting at the root of the data structure.</p> <h3>Special elements</h3>
<dl> 
<dt>&quot;//&quot;</dt> 
<dd>Anchors to any hash or array inside the data structure below the currently found points (or the root). <p>Typically used at the start of a path to anchor the path anywhere instead of only the root node:</p>  <pre>  //FOO/BAR
    </pre> <p>but can also happen inside paths to skip middle parts:</p>  <pre> /AAA/BBB//FARAWAY
    </pre> <p>This allows any way between &quot;BBB&quot; and &quot;FARAWAY&quot;.</p> </dd> 
<dt>&quot;*&quot;</dt> 
<dd>Matches one step of any value relative to the current points (or the root). This step might be any hash key or all values of an array in the step before.</dd> 
<dt>&quot;..&quot;</dt> 
<dd>Matches the parent element relative to the current points.</dd> 
<dt>&quot;::ancestor&quot;</dt> 
<dd>Matches all ancestors (parent, grandparent, etc.) of the current node.</dd> 
<dt>&quot;::ancestor-or-self&quot;</dt> 
<dd>Matches all ancestors (parent, grandparent, etc.) of the current node and the current node itself.</dd> 
<dt>&quot;.&quot;</dt> 
<dd>A &quot;no step&quot;. This keeps passively at the current points, but allows incrementally attaching filters to points or to otherwise hard to reach steps, like the top root element &quot;/&quot;. So you can do:  <pre> /.[ FILTER ]
    </pre> <p>or chain filters:</p>  <pre> /AAA/BBB/.[ filter1 ]/.[ filter2 ]/.[ filter3 ]
    </pre> <p>This way you do not need to stuff many filters together into one huge killer expression and can more easily maintain them.</p> <p>See Filters for more details on filters.</p> </dd> 
<dt>If you need those special elements to be not special but as key names, just quote them:</dt> 
<dd> <pre> /&quot;*&quot;/
 /&quot;*&quot;[ filter ]/
 /&quot;::ancestor&quot;/
 /&quot;..&quot;/
 /&quot;..&quot;[ filter ]/
 /&quot;.&quot;/
 /&quot;.&quot;[ filter ]/
 /&quot;//&quot;/
 /&quot;//&quot;[ filter ]/
    </pre> </dd>
</dl> <h3>Difference between &quot;/step[filter]&quot; vs. &quot;/step/.[filter]&quot; vs. &quot;/step/*[filter]&quot;</h3>
<p>The filter applies to the matched points of the step to which it is applied, therefore &quot;/part[filter]&quot; is the normal form, but see below how this affects array access.</p>
<p>The &quot;no step&quot; &quot;/.&quot; stays on the current step, therefore &quot;/part/.[filter]&quot; should be the same as &quot;/part[filter]&quot;.</p>
<p>Lastly, &quot;/part/*[filter]&quot; means: take all the sub elements (&quot;*&quot;) <b>below</b> &quot;step&quot; and apply the filter to those. The most common use is to take &quot;all&quot; elements of an array and chose one element via index: &quot;/step/*[4]/&quot;. This takes the fifth element of the array inside &quot;step&quot;. This is explained in even more depth in the next section.</p> <h3>Difference between &quot;/affe[2]&quot; vs. &quot;/affe/*[2]&quot;</h3>
<p><b>Read carefully.</b> This is different from what you probably expect when you know XPath.</p>
<p>In <b>XPath</b> &quot;/affe[2]&quot; would address an item of all elements named &quot;affe&quot; on this step. This is because in XPath elements with the same name can be repeated, like this:</p>

<pre>  &lt;coolanimals&gt;
    &lt;affe&gt;Pavian&lt;/affe&gt;
    &lt;affe&gt;Gorilla&lt;/affe&gt;
    &lt;affe&gt;Schimpanse&lt;/affe&gt;
  &lt;/coolanimals&gt;
</pre>
<p>and &quot;//affe[2]&quot; would get &quot;Schimpanse&quot; (we ignore the fact that in XPath array indexes start with 1, not 0 as in DPath, so we would actually get &quot;Gorilla&quot;; anyway, both are funky fellows).</p>
<p>So what does &quot;/affe[2]&quot; return in DPath? Nothing! It makes no sense, because &quot;affe&quot; is interpreted as a hash key and hash keys can not repeat in Perl data structures.</p>
<p>So what you often want in DPath is to look at the elements <b>below</b> &quot;affe&quot; and takes the third of them, e.g. in such a structure:</p>

<pre> { affe =&gt; [
            'Pavian',
            'Gorilla',
            'Schimpanse'
           ]
 }
</pre>
<p>the path &quot;/affe/*[2]&quot; would return &quot;Schimpanse&quot;.</p> <h3>Filters</h3>
<p>Filters are conditions in brackets. They apply to all elements that are directly found by the path part to which the filter is appended.</p>
<p>Internally the filter condition is part of a &quot;grep&quot; construct (exception: single integers, they choose array elements). See below.</p>
<p>Examples:</p>
<dl> 
<dt>&quot;/FOO/*[2]/&quot;</dt> 
<dd>A single integer as filter means choose an element from an array. So the &quot;*&quot; finds all subelements that follow current step &quot;FOO&quot; and the &quot;[2]&quot; reduces them to only the third element (index starts at 0).</dd> 
<dt>&quot;/FOO/*[ idx == 2 ]/&quot;</dt> 
<dd>The &quot;*&quot; is a step that matches all elements after &quot;FOO&quot;, but with the filter only those elements are chosen that are of index 2. This is actually the same as just &quot;/FOO/*[2]&quot;.</dd> 
<dt>&quot;/FOO/*[key eq &quot;CCC&quot;]&quot;</dt> 
<dd>In all elements after &quot;FOO&quot; it matches only those elements whose key is &quot;CCC&quot;.</dd> 
<dt>&quot;/FOO/*[key =~ /CCC/ ]&quot;</dt> 
<dd>In all elements after step &quot;FOO&quot; it matches only those elements whose key matches the regex &quot;/CCC/&quot;. It is actually just Perl code inside the filter which works in a grep{}-like context.</dd> 
<dt>&quot;//FOO/*[value eq &quot;RR2&quot;]&quot;</dt> 
<dd>Find elements below &quot;FOO&quot; that have the value &quot;RR2&quot;. <p>Combine this with the parent step &quot;..&quot;:</p> </dd> 
<dt>&quot;//FOO/*[value eq &quot;RR2&quot;]/..&quot;</dt> 
<dd>Find such an element below &quot;FOO&quot; where an element with value &quot;RR2&quot; is contained.</dd> 
<dt>&quot;//FOO[size &gt;= 3]&quot;</dt> 
<dd>Find &quot;FOO&quot; elements that are arrays or hashes of size 3 or bigger.</dd>
</dl> <h3>Filter functions</h3>
<p>The filter condition is internally part of a &quot;grep&quot; over the current subset of values. So you can write any condition like in a grep and also use the variable $_.</p>
<p>Additional filter functions are available that are usually written to use $_ by default. See Data::DPath::Filters for complete list of available filter functions.</p>
<p>Here are some of them:</p>
<dl> 
<dt>idx</dt> 
<dd>Returns the current index inside array elements. <p>Please note that the current matching elements might not be in a defined order if resulting from anything else than arrays.</p> </dd> 
<dt>size</dt> 
<dd>Returns the size of the current element. If it is an arrayref it returns number of elements, if it's a hashref it returns number of keys, if it's a scalar it returns 1, everything else returns -1.</dd> 
<dt>key</dt> 
<dd>Returns the key of the current element if it is a hashref. Else it returns undef.</dd> 
<dt>value</dt> 
<dd>Returns the value of the current element. If it is a hashref, return the value. If a scalar, return the scalar. Else return undef.</dd>
</dl> <h3>Special characters</h3>
<p>There are 4 special characters: the slash &quot;/&quot;, paired brackets &quot;[]&quot;, the double-quote &quot;&quot;&quot; and the backslash &quot;\&quot;. They are needed and explained in a logical order.</p>
<p>Path parts are divided by the slash &quot;/&quot;.</p>
<p>A path part can be extended by a filter with appending an expression in brackets &quot;[]&quot;.</p>
<p>To contain slashes in hash keys, they can be surrounded by double quotes &quot;&quot;&quot;.</p>
<p>To contain double-quotes in hash keys they can be escaped with backslash &quot;\&quot;.</p>
<p>Backslashes in path parts don't need to be escaped, except before escaped quotes (but see below on Backslash handling).</p>
<p>Filters of parts are already sufficiently divided by the brackets &quot;[]&quot;. There is no need to handle special characters in them, not even double-quotes. The filter expression just needs to be balanced on the brackets.</p>
<p>So this is the order how to create paths:</p>
<dl> 
<dt>1. backslash double-quotes that are part of the key</dt> 
 
<dt>2. put double-quotes around the resulting key</dt> 
 
<dt>3. append the filter expression after the key</dt> 
 
<dt>4. separate several path parts with slashes</dt> 

</dl> <h3>Backslash handling</h3>
<p>If you know backslash in Perl strings, skip this paragraph, it should be the same.</p>
<p>It is somewhat difficult to create a backslash directly before a quoted double-quote.</p>
<p>Inside the DPath language the typical backslash rules of apply that you already know from Perl <b>single quoted</b> strings. The challenge is to specify such strings inside Perl programs where another layer of this backslashing applies.</p>
<p>Without quotes it's all easy. Both a single backslash &quot;\&quot; and a double backslash &quot;\\&quot; get evaluated to a single backslash &quot;\&quot;.</p>
<p>Extreme edge case by example: To specify a plain hash key like this:</p>

<pre>  &quot;EE\E5\&quot;
</pre>
<p>where the quotes are part of the key, you need to escape the quotes and the backslash:</p>

<pre>  \&quot;EE\E5\\\&quot;
</pre>
<p>Now put quotes around that to use it as DPath hash key:</p>

<pre>  &quot;\&quot;EE\E5\\\&quot;&quot;
</pre>
<p>and if you specify this in a Perl program you need to additionally escape the backslashes (i.e., double their count):</p>

<pre>  &quot;\&quot;EE\E5\\\\\\&quot;&quot;
</pre>
<p>As you can see, strangely, this backslash escaping is only needed on backslashes that are not standing alone. The first backslash before the first escaped double-quote is ok to be a single backslash.</p>
<p>All strange, isn't it? At least it's (hopefully) consistent with something you know (Perl, Shell, etc.).</p> <h3>XPath idioms</h3>
<p>Here are some typical XPath use-cases that can be achieved with Data::DPath, although a bit differently.</p>
<p><i>Attribute access</i></p>
<p>In XPath it's quite common to use a filter with attributes like this:</p>

<pre> //AAA/BBB/*[@CCC=&quot;DDD&quot;]
</pre>
<p>A naive user could translate such a construct for Data::DPath like this:</p>

<pre> //AAA/BBB/*[CCC eq &quot;DDD&quot;]
</pre>
<p>except that it does not work. What works is this:</p>

<pre> //AAA/BBB/*[key eq &quot;CCC&quot; &amp;&amp; value eq &quot;DDD&quot;]
</pre> <h2>Iterator style</h2>
<p>The <i>iterator style</i> approach is an alternative to the already describe <i>get-all-results-at-once</i> approach. With it you iterate over the results one by one and even allow relative sub searches on each. The iterators use the Iterator API.</p>
<p>Please note, that the iterators do <b>not</b> save memory, they are just holding the context to go step-by-step and to start subsequent searches. Each iterator needs to evaluate its whole result set first. So in fact with nested iterators your memory might even go up.</p> <h3>Basic usage by example</h3>
<p>Initialize a DPath iterator on a data structure using:</p>

<pre> my $root = dpathi($data);
</pre>
<p>Create a new iterator context, with the path relative to current root context:</p>

<pre> my $affe_iter = $root-&gt;isearch(&quot;//anywhere/affe&quot;);
</pre>
<p>Iterate over affe results:</p>

<pre> while ($affe_iter-&gt;isnt_exhausted)
 {
     my $affe_point = $affe_iter-&gt;value;     # next &quot;affe&quot; point
     my $affe       = $affe_point-&gt;deref;    # the actual &quot;affe&quot;
 }
</pre> <h3>Nested iterators example</h3>
<p>This example is taken from the Benchmark::Perl::Formance suite, where the several plugins are allowed to provide their results anywhere at any level down in the result hash.</p>
<p>When the results are printed we look for all keys &quot;Benchmark&quot; and regenerate the path to each so we can name it accordingly, e.g., &quot;plugin.name.subname&quot;.</p>
<p>For this we need an iterator to get the single &quot;Benchmark&quot; points one by one and evaluate the corresponding ancestors to fetch their hash keys. Here is the code:</p>

<pre> my $benchmarks_iter = dpathi($results)-&gt;isearch(&quot;//Benchmark&quot;);
 while ($benchmarks_iter-&gt;isnt_exhausted)
 {
     my $benchmark = $benchmarks_iter-&gt;value;
     my $ancestors_iter = $benchmark-&gt;isearch (&quot;/::ancestor&quot;);
     while ($ancestors_iter-&gt;isnt_exhausted)
     {
         my $ancestor = $ancestors_iter-&gt;value;
         print Dumper( $ancestor-&gt;deref );               #(1)
         print $ancestor-&gt;first_point-&gt;{attrs}{key};     #(2)
     }
 }
</pre>
<p>Note that we have two iterators, the first one ($benchmarks_iter) over the actual benchmark results and the second one ($ancestors_iter) over the ancestors relative to one benchmark.</p>
<p>In line <b>#(1)</b> you can see that once you have the searched point, here the ancestors, you get the actual data using &quot;$iterator-&gt;value-&gt;deref&quot;.</p>
<p>The line <b>#(2)</b> is utilizing the internal data structure to find out about the actual hash key under which the point is located. (There is also an official API to that: &quot;$ancestor-&gt;first_point-&gt;attrs-&gt;key&quot;, but there it's necessary to check for undefined values before calling the methods <i>attrs</i> and <i>key</i>, so I went the easy way). There's an equivalent attribute (&quot;idx&quot;) for the array index of a point stored in an array.</p> <h2>INTERNAL METHODS</h2>
<p>To make pod coverage happy.</p> <h3>build_dpath</h3>
<p>Prepares internal attributes for <i>dpath</i>.</p> <h3>build_dpathr</h3>
<p>Prepares internal attributes for <i>dpathr</i>.</p> <h3>build_dpathi</h3>
<p>Prepares internal attributes for <i>dpathi</i>.</p> <h2>AUTHOR</h2>
<p>Steffen Schwigon, &quot;&lt;schwigon at cpan.org&gt;&quot;</p> <h2>CONTRIBUTIONS</h2>
<p>Florian Ragwitz (cleaner exports, $_ scoping, general perl consultant)</p> <h2>SEE ALSO</h2>
<p>There are other modules on CPAN which are related to finding elements in data structures.</p>
<dl> 
<dt>Data::Path</dt> 
<dd>&lt;http://metacpan.org/release/Data-Path&gt;</dd> 
<dt>XML::XPathEngine</dt> 
<dd>&lt;http://metacpan.org/release/XML-XPathEngine&gt;</dd> 
<dt>Tree::XPathEngine</dt> 
<dd>&lt;http://metacpan.org/release/Tree-XPathEngine&gt;</dd> 
<dt>Class::XPath</dt> 
<dd>&lt;http://metacpan.org/release/Class-XPath&gt;</dd> 
<dt>Hash::Path</dt> 
<dd>&lt;http://metacpan.org/release/Hash-Path&gt;</dd>
</dl> <h2>AUTHOR</h2>
<p>Steffen Schwigon &lt;ss5@renormalist.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Steffen Schwigon.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
