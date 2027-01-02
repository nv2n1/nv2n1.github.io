---
title: "MooseX::Storage::Util(3)"
name: "moosex-storage-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage-util/"
description: "MooseX::Storage::Util – A MooseX::Storage Swiss Army chainsaw"
---

<p>MooseX::Storage::Util – A MooseX::Storage Swiss Army chainsaw</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>DESCRIPTION</h2>
<p>This module provides a set of tools, some sharp and focused, others more blunt and crude. But no matter what, they are useful bits to have around when dealing with MooseX::Storage code.</p> <h2>METHODS</h2>
<p>All the methods in this package are class methods and should be called appropriately.</p>
<dl> 
<dt><b>peek ($data, </b><b>%options</b><b>)</b></dt> 
<dd>This method will help you to verify that the serialized class you have gotten is what you expect it to be before you actually unfreeze/unpack it. <p>The $data can be either a perl HASH ref or some kind of serialized data (JSON, YAML, etc.).</p> <p>The %options are as follows:</p> </dd>
</dl> <dl> 
<dt><i>format</i></dt> 
<dd>If this is left blank, we assume that $data is a plain perl HASH ref otherwise we attempt to inflate $data based on the value of this option. <p>Currently only JSON and YAML are supported here.</p> </dd> 
<dt><i>key</i></dt> 
<dd>The default is to try and extract the class name, but if you want to check another key in the data, you can set this option. It will return the value found in the key for you.</dd>
</dl>  <h2>TODO</h2>
<p>Add more stuff to this module :)</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
