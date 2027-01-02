---
title: "MooseX::AttributeHelpers::MethodProvider::List(3)"
name: "moosex-attributehelpers-methodprovider-list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributehelpers-methodprovider-list/"
description: "MooseX::AttributeHelpers::MethodProvider::List – method generator for MooseX::AttributeHelpers::Collection::List"
---

<p>MooseX::AttributeHelpers::MethodProvider::List – method generator for MooseX::AttributeHelpers::Collection::List</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>   package Stuff;
   use Moose;
   use MooseX::AttributeHelpers;
   has 'options' =&gt; (
       metaclass  =&gt; 'Collection::List',
       is         =&gt; 'rw',
       isa        =&gt; 'ArrayRef[Str]',
       default    =&gt; sub { [] },
       auto_deref =&gt; 1,
       provides   =&gt; {
           elements =&gt; 'all_options',
           map      =&gt; 'map_options',
           grep     =&gt; 'filter_options',
           find     =&gt; 'find_option',
           first    =&gt; 'first_option',
           last     =&gt; 'last_option',
           get      =&gt; 'get_option',
           join     =&gt; 'join_options',
           count    =&gt; 'count_options',
           empty    =&gt; 'do_i_have_options',
           sort     =&gt; 'sorted_options',
       }
   );
   no Moose;
   1;</code></pre><h2>DESCRIPTION</h2>
<p>This is a role which provides the method generators for MooseX::AttributeHelpers::Collection::List.</p> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 

</dl> <h2>PROVIDED METHODS</h2>
<dl> 
<dt><b>count</b></dt> 
<dd>Returns the number of elements in the list.  <pre>   $stuff = Stuff-&gt;new;
   $stuff-&gt;options([&quot;foo&quot;, &quot;bar&quot;, &quot;baz&quot;, &quot;boo&quot;]);
   my $count = $stuff-&gt;count_options;
   print &quot;$count\n&quot;; # prints 4
    </pre> </dd> 
<dt><b>empty</b></dt> 
<dd>If the list is populated, returns true. Otherwise, returns false.  <pre>   $stuff-&gt;do_i_have_options ? print &quot;Good boy.\n&quot; : die &quot;No options!\n&quot; ;
    </pre> </dd> 
<dt><b>find</b></dt> 
<dd>This method accepts a subroutine reference as its argument. That sub will receive each element of the list in turn. If it returns true for an element, that element will be returned by the &quot;find&quot; method.  <pre>   my $found = $stuff-&gt;find_option( sub { $_[0] =~ /^b/ } );
   print &quot;$found\n&quot;; # prints &quot;bar&quot;
    </pre> </dd> 
<dt><b>grep</b></dt> 
<dd>This method accepts a subroutine reference as its argument. This method returns every element for which that subroutine reference returns a true value.  <pre>   my @found = $stuff-&gt;filter_options( sub { $_[0] =~ /^b/ } );
   print &quot;@found\n&quot;; # prints &quot;bar baz boo&quot;
    </pre> </dd> 
<dt><b>map</b></dt> 
<dd>This method accepts a subroutine reference as its argument. The subroutine will be executed for each element of the list. It is expected to return a modified version of that element. The return value of the method is a list of the modified options.  <pre>   my @mod_options = $stuff-&gt;map_options( sub { $_[0] . &quot;-tag&quot; } );
   print &quot;@mod_options\n&quot;; # prints &quot;foo-tag bar-tag baz-tag boo-tag&quot;
    </pre> </dd> 
<dt><b>sort</b></dt> 
<dd>Sorts and returns the elements of the list. <p>You can provide an optional subroutine reference to sort with (as you can with the core &quot;sort&quot; function). However, instead of using $a and $b, you will need to use $_[0] and $_[1] instead.</p>  <pre>   # ascending ASCIIbetical
   my @sorted = $stuff-&gt;sort_options();
   # Descending alphabetical order
   my @sorted_options = $stuff-&gt;sort_options( sub { lc $_[1] cmp lc $_[0] } );
   print &quot;@sorted_options\n&quot;; # prints &quot;foo boo baz bar&quot;
    </pre> </dd> 
<dt><b>elements</b></dt> 
<dd>Returns all of the elements of the list  <pre>   my @option = $stuff-&gt;all_options;
   print &quot;@options\n&quot;; # prints &quot;foo bar baz boo&quot;
    </pre> </dd> 
<dt><b>join</b></dt> 
<dd>Joins every element of the list using the separator given as argument.  <pre>   my $joined = $stuff-&gt;join_options( ':' );
   print &quot;$joined\n&quot;; # prints &quot;foo:bar:baz:boo&quot;
    </pre> </dd> 
<dt><b>get</b></dt> 
<dd>Returns an element of the list by its index.  <pre>   my $option = $stuff-&gt;get_option(1);
   print &quot;$option\n&quot;; # prints &quot;bar&quot;
    </pre> </dd> 
<dt><b>first</b></dt> 
<dd>Returns the first element of the list.  <pre>   my $first = $stuff-&gt;first_option;
   print &quot;$first\n&quot;; # prints &quot;foo&quot;
    </pre> </dd> 
<dt><b>last</b></dt> 
<dd>Returns the last element of the list.  <pre>   my $last = $stuff-&gt;last_option;
   print &quot;$last\n&quot;; # prints &quot;boo&quot;
    </pre> </dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-AttributeHelpers&gt; (or bug-MooseX-AttributeHelpers@rt.cpan.org &lt;mailto:bug-MooseX-AttributeHelpers@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Stevan Little and Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
