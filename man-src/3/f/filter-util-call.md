---
title: "Filter::Util::Call(3)"
name: "filter-util-call"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-util-call/"
description: "Filter::Util::Call – Perl Source Filter Utility Module"
---

<p>Filter::Util::Call – Perl Source Filter Utility Module</p> <h2>SYNOPSIS</h2>
<pre><code>    use Filter::Util::Call ;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides you with the framework to write <i>Source Filters</i> in Perl.</p>
<p>An alternate interface to Filter::Util::Call is now available. See Filter::Simple for more details.</p>
<p>A <i>Perl Source Filter</i> is implemented as a Perl module. The structure of the module can take one of two broadly similar formats. To distinguish between them, the first will be referred to as <i>method</i> <i>filter</i> and the second as <i>closure filter</i>.</p>
<p>Here is a skeleton for the <i>method filter</i>:</p>

<pre>    package MyFilter ;
    use Filter::Util::Call ;
    sub import
    {
        my($type, @arguments) = @_ ;
        filter_add([]) ;
    }
    sub filter
    {
        my($self) = @_ ;
        my($status) ;
        $status = filter_read() ;
        $status ;
    }
    1 ;
</pre>
<p>and this is the equivalent skeleton for the <i>closure filter</i>:</p>

<pre>    package MyFilter ;
    use Filter::Util::Call ;
    sub import
    {
        my($type, @arguments) = @_ ;
        filter_add(
            sub 
            {
                my($status) ;
                $status = filter_read() ;
                $status ;
            } )
    }
    1 ;
</pre>
<p>To make use of either of the two filter modules above, place the line below in a Perl source file.</p>

<pre>    use MyFilter;
</pre>
<p>In fact, the skeleton modules shown above are fully functional <i>Source</i> <i>Filters</i>, albeit fairly useless ones. All they does is filter the source stream without modifying it at all.</p>
<p>As you can see both modules have a broadly similar structure. They both make use of the &quot;Filter::Util::Call&quot; module and both have an &quot;import&quot; method. The difference between them is that the <i>method filter</i> requires a <i>filter</i> method, whereas the <i>closure filter</i> gets the equivalent of a <i>filter</i> method with the anonymous sub passed to <i>filter_add</i>.</p>
<p>To make proper use of the <i>closure filter</i> shown above you need to have a good understanding of the concept of a <i>closure</i>. See perlref for more details on the mechanics of <i>closures</i>.</p> <h3><b>use Filter::Util::Call</b></h3>
<p>The following functions are exported by &quot;Filter::Util::Call&quot;:</p>

<pre>    filter_add()
    filter_read()
    filter_read_exact()
    filter_del()
</pre> <h3><b>import()</b></h3>
<p>The &quot;import&quot; method is used to create an instance of the filter. It is called indirectly by Perl when it encounters the &quot;use MyFilter&quot; line in a source file (See &quot;import&quot; in perlfunc for more details on &quot;import&quot;).</p>
<p>It will always have at least one parameter automatically passed by Perl - this corresponds to the name of the package. In the example above it will be &quot;MyFilter&quot;.</p>
<p>Apart from the first parameter, import can accept an optional list of parameters. These can be used to pass parameters to the filter. For example:</p>

<pre>    use MyFilter qw(a b c) ;
</pre>
<p>will result in the @_ array having the following values:</p>

<pre>    @_ [0] =&gt; &quot;MyFilter&quot;
    @_ [1] =&gt; &quot;a&quot;
    @_ [2] =&gt; &quot;b&quot;
    @_ [3] =&gt; &quot;c&quot;
</pre>
<p>Before terminating, the &quot;import&quot; function must explicitly install the filter by calling &quot;filter_add&quot;.</p> <h3><b>filter_add()</b></h3>
<p>The function, &quot;filter_add&quot;, actually installs the filter. It takes one parameter which should be a reference. The kind of reference used will dictate which of the two filter types will be used.</p>
<p>If a CODE reference is used then a <i>closure filter</i> will be assumed.</p>
<p>If a CODE reference is not used, a <i>method filter</i> will be assumed. In a <i>method filter</i>, the reference can be used to store context information. The reference will be <i>blessed</i> into the package by &quot;filter_add&quot;, unless the reference was already blessed.</p>
<p>See the filters at the end of this documents for examples of using context information using both <i>method filters</i> and <i>closure</i> <i>filters</i>.</p> <h3><b>filter() and anonymous sub</b></h3>
<p>Both the &quot;filter&quot; method used with a <i>method filter</i> and the anonymous sub used with a <i>closure filter</i> is where the main processing for the filter is done.</p>
<p>The big difference between the two types of filter is that the <i>method</i> <i>filter</i> uses the object passed to the method to store any context data, whereas the <i>closure filter</i> uses the lexical variables that are maintained by the closure.</p>
<p>Note that the single parameter passed to the <i>method filter</i>, $self, is the same reference that was passed to &quot;filter_add&quot; blessed into the filter's package. See the example filters later on for details of using $self.</p>
<p>Here is a list of the common features of the anonymous sub and the filter() method.</p>
<dl> 
<dt><b>$_</b><b></b></dt> 
<dd>Although $_ doesn't actually appear explicitly in the sample filters above, it is implicitly used in a number of places. <p>Firstly, when either &quot;filter&quot; or the anonymous sub are called, a local copy of $_ will automatically be created. It will always contain the empty string at this point.</p> <p>Next, both &quot;filter_read&quot; and &quot;filter_read_exact&quot; will append any source data that is read to the end of $_.</p> <p>Finally, when &quot;filter&quot; or the anonymous sub are finished processing, they are expected to return the filtered source using $_.</p> <p>This implicit use of $_ greatly simplifies the filter.</p> </dd> 
<dt><b>$status</b><b></b></dt> 
<dd>The status value that is returned by the user's &quot;filter&quot; method or anonymous sub and the &quot;filter_read&quot; and &quot;read_exact&quot; functions take the same set of values, namely:  <pre>    &lt; 0  Error
    = 0  EOF
    &gt; 0  OK
    </pre> </dd> 
<dt><b>filter_read</b> and <b>filter_read_exact</b></dt> 
<dd>These functions are used by the filter to obtain either a line or block from the next filter in the chain or the actual source file if there aren't any other filters. <p>The function &quot;filter_read&quot; takes two forms:</p>  <pre>    $status = filter_read() ;
    $status = filter_read($size) ;
    </pre> <p>The first form is used to request a <i>line</i>, the second requests a <i>block</i>.</p> <p>In line mode, &quot;filter_read&quot; will append the next source line to the end of the $_ scalar.</p> <p>In block mode, &quot;filter_read&quot; will append a block of data which is &lt;= $size to the end of the $_ scalar. It is important to emphasise the that &quot;filter_read&quot; will not necessarily read a block which is <i>precisely</i> $size bytes.</p> <p>If you need to be able to read a block which has an exact size, you can use the function &quot;filter_read_exact&quot;. It works identically to &quot;filter_read&quot; in block mode, except it will try to read a block which is exactly $size bytes in length. The only circumstances when it will not return a block which is $size bytes long is on EOF or error.</p> <p>It is <i>very</i> important to check the value of $status after <i>every</i> call to &quot;filter_read&quot; or &quot;filter_read_exact&quot;.</p> </dd> 
<dt><b>filter_del</b></dt> 
<dd>The function, &quot;filter_del&quot;, is used to disable the current filter. It does not affect the running of the filter. All it does is tell Perl not to call filter any more. <p>See &quot;Example 4: Using filter_del&quot; for details.</p> </dd> 
<dt><i>real_import</i></dt> 
<dd>Internal function which adds the filter, based on the filter_add argument type.</dd> 
<dt><b><i>unimport()</i></b><i></i></dt> 
<dd>May be used to disable a filter, but is rarely needed. See filter_del.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>See &quot;LIMITATIONS&quot; in perlfilter for an overview of the general problems filtering code in a textual line-level only.</p>
<dl> 
<dt>__DATA__ is ignored</dt> 
<dd>The content from the __DATA__ block is not filtered. This is a serious limitation, e.g. for the Switch module. See &lt;http://search.cpan.org/perldoc?Switch#LIMITATIONS&gt; for more.</dd> 
<dt>Max. codesize limited to 32-bit</dt> 
<dd>Currently internal buffer lengths are limited to 32-bit only.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are a few examples which illustrate the key concepts - as such most of them are of little practical use.</p>
<p>The &quot;examples&quot; sub-directory has copies of all these filters implemented both as <i>method filters</i> and as <i>closure filters</i>.</p> <h3>Example 1: A simple filter.</h3>
<p>Below is a <i>method filter</i> which is hard-wired to replace all occurrences of the string &quot;Joe&quot; to &quot;Jim&quot;. Not particularly Useful, but it is the first example and I wanted to keep it simple.</p>

<pre>    package Joe2Jim ;
    use Filter::Util::Call ;
    sub import
    {
        my($type) = @_ ;
        filter_add(bless []) ;
    }
    sub filter
    {
        my($self) = @_ ;
        my($status) ;
        s/Joe/Jim/g
            if ($status = filter_read()) &gt; 0 ;
        $status ;
    }
    1 ;
</pre>
<p>Here is an example of using the filter:</p>

<pre>    use Joe2Jim ;
    print &quot;Where is Joe?\n&quot; ;
</pre>
<p>And this is what the script above will print:</p>

<pre>    Where is Jim?
</pre> <h3>Example 2: Using the context</h3>
<p>The previous example was not particularly useful. To make it more general purpose we will make use of the context data and allow any arbitrary <i>from</i> and <i>to</i> strings to be used. This time we will use a <i>closure filter</i>. To reflect its enhanced role, the filter is called &quot;Subst&quot;.</p>

<pre>    package Subst ;
    use Filter::Util::Call ;
    use Carp ;
    sub import
    {
        croak(&quot;usage: use Subst qw(from to)&quot;)
            unless @_ == 3 ;
        my ($self, $from, $to) = @_ ;
        filter_add(
            sub 
            {
                my ($status) ;
                s/$from/$to/
                    if ($status = filter_read()) &gt; 0 ;
                $status ;
            })
    }
    1 ;
</pre>
<p>and is used like this:</p>

<pre>    use Subst qw(Joe Jim) ;
    print &quot;Where is Joe?\n&quot; ;
</pre> <h3>Example 3: Using the context within the filter</h3>
<p>Here is a filter which a variation of the &quot;Joe2Jim&quot; filter. As well as substituting all occurrences of &quot;Joe&quot; to &quot;Jim&quot; it keeps a count of the number of substitutions made in the context object.</p>
<p>Once EOF is detected ($status is zero) the filter will insert an extra line into the source stream. When this extra line is executed it will print a count of the number of substitutions actually made. Note that $status is set to 1 in this case.</p>

<pre>    package Count ;
    use Filter::Util::Call ;
    sub filter
    {
        my ($self) = @_ ;
        my ($status) ;
        if (($status = filter_read()) &gt; 0 ) {
            s/Joe/Jim/g ;
            ++ $$self ;
        }
        elsif ($$self &gt;= 0) { # EOF
            $_ = &quot;print q[Made ${$self} substitutions\n]&quot; ;
            $status = 1 ;
            $$self = -1 ;
        }
        $status ;
    }
    sub import
    {
        my ($self) = @_ ;
        my ($count) = 0 ;
        filter_add(\$count) ;
    }
    1 ;
</pre>
<p>Here is a script which uses it:</p>

<pre>    use Count ;
    print &quot;Hello Joe\n&quot; ;
    print &quot;Where is Joe\n&quot; ;
</pre>
<p>Outputs:</p>

<pre>    Hello Jim
    Where is Jim
    Made 2 substitutions
</pre> <h3>Example 4: Using filter_del</h3>
<p>Another variation on a theme. This time we will modify the &quot;Subst&quot; filter to allow a starting and stopping pattern to be specified as well as the <i>from</i> and <i>to</i> patterns. If you know the <i>vi</i> editor, it is the equivalent of this command:</p>

<pre>    :/start/,/stop/s/from/to/
</pre>
<p>When used as a filter we want to invoke it like this:</p>

<pre>    use NewSubst qw(start stop from to) ;
</pre>
<p>Here is the module.</p>

<pre>    package NewSubst ;
    use Filter::Util::Call ;
    use Carp ;
    sub import
    {
        my ($self, $start, $stop, $from, $to) = @_ ;
        my ($found) = 0 ;
        croak(&quot;usage: use Subst qw(start stop from to)&quot;)
            unless @_ == 5 ;
        filter_add( 
            sub 
            {
                my ($status) ;
                if (($status = filter_read()) &gt; 0) {
                    $found = 1
                        if $found == 0 and /$start/ ;
                    if ($found) {
                        s/$from/$to/ ;
                        filter_del() if /$stop/ ;
                    }
                }
                $status ;
            } )
    }
    1 ;
</pre> <h2>Filter::Simple</h2>
<p>If you intend using the Filter::Call functionality, I would strongly recommend that you check out Damian Conway's excellent Filter::Simple module. Damian's module provides a much cleaner interface than Filter::Util::Call. Although it doesn't allow the fine control that Filter::Util::Call does, it should be adequate for the majority of applications. It's available at</p>

<pre>   http://search.cpan.org/dist/Filter-Simple/
</pre> <h2>AUTHOR</h2>
<p>Paul Marquess</p> <h2>DATE</h2>
<p>26th January 1996</p> <h2>LICENSE</h2>
<p>Copyright (c) 1995-2011 Paul Marquess. All rights reserved. Copyright (c) 2011-2014, 2018-2022 Reini Urban. All rights reserved. Copyright (c) 2014-2017 cPanel Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
