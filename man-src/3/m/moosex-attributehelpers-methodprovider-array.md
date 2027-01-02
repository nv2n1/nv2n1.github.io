---
title: "MooseX::AttributeHelpers::MethodProvider::Array(3)"
name: "moosex-attributehelpers-methodprovider-array"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributehelpers-methodprovider-array/"
description: "MooseX::AttributeHelpers::MethodProvider::Array – method generator for MooseX::AttributeHelpers::Collection::Array"
---

<p>MooseX::AttributeHelpers::MethodProvider::Array – method generator for MooseX::AttributeHelpers::Collection::Array</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>DESCRIPTION</h2>
<p>This is a role which provides the method generators for MooseX::AttributeHelpers::Collection::Array.</p> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 

</dl> <h2>PROVIDED METHODS</h2>
<p>This module also consumes the <b>List</b> method providers, to see those provied methods, refer to that documentation.</p>
<dl> 
<dt><b>get</b></dt> 
 
<dt><b>pop</b></dt> 
 
<dt><b>push</b></dt> 
 
<dt><b>set</b></dt> 
 
<dt><b>shift</b></dt> 
 
<dt><b>unshift</b></dt> 
 
<dt><b>clear</b></dt> 
 
<dt><b>delete</b></dt> 
 
<dt><b>insert</b></dt> 
 
<dt><b>splice</b></dt> 
 
<dt><b>sort_in_place</b></dt> 
<dd>Sorts the array <i>in place</i>, modifying the value of the attribute. <p>You can provide an optional subroutine reference to sort with (as you can with the core &quot;sort&quot; function). However, instead of using $a and $b, you will need to use $_[0] and $_[1] instead.</p> </dd> 
<dt><b>accessor</b></dt> 
<dd>If passed one argument, returns the value of the requested element. If passed two arguments, sets the value of the requested element.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-AttributeHelpers&gt; (or bug-MooseX-AttributeHelpers@rt.cpan.org &lt;mailto:bug-MooseX-AttributeHelpers@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Stevan Little and Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
