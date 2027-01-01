---
title: "Template::View(3)"
name: "template-view"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-view/"
description: "Template::View – customised view of a template processing context"
---

<p>Template::View – customised view of a template processing context</p> <h2>SYNOPSIS</h2>
<pre><code>    # define a view
    [% VIEW view
            # some standard args
            prefix        =&gt; 'my_',
            suffix        =&gt; '.tt2',
            notfound      =&gt; 'no_such_file'
            ...
            # any other data
            title         =&gt; 'My View title'
            other_item    =&gt; 'Joe Random Data'
            ...
    %]
       # add new data definitions, via 'my' self reference
       [% my.author = "$abw.name &lt;$abw.email&gt;" %]
       [% my.copy   = "&amp;copy; Copyright 2000 $my.author" %]
       # define a local block
       [% BLOCK header %]
       This is the header block, title: [% title or my.title %]
       [% END %]
    [% END %]
    # access data items for view
    [% view.title %]
    [% view.other_item %]
    # access blocks directly ('include_naked' option, set by default)
    [% view.header %]
    [% view.header(title =&gt; 'New Title') %]
    # non-local templates have prefix/suffix attached
    [% view.footer %]           # =&gt; [% INCLUDE my_footer.tt2 %]
    # more verbose form of block access
    [% view.include( 'header', title =&gt; 'The Header Title' ) %]
    [% view.include_header( title =&gt; 'The Header Title' ) %]
    # very short form of above ('include_naked' option, set by default)
    [% view.header( title =&gt; 'The Header Title' ) %]
    # non-local templates have prefix/suffix attached
    [% view.footer %]           # =&gt; [% INCLUDE my_footer.tt2 %]
    # fallback on the 'notfound' template ('my_no_such_file.tt2')
    # if template not found
    [% view.include('missing') %]
    [% view.include_missing %]
    [% view.missing %]
    # print() includes a template relevant to argument type
    [% view.print("some text") %]     # type=TEXT, template='text'
    [% BLOCK my_text.tt2 %]           # 'text' with prefix/suffix
       Text: [% item %]
    [% END %]
    # now print() a hash ref, mapped to 'hash' template
    [% view.print(some_hash_ref) %]   # type=HASH, template='hash'
    [% BLOCK my_hash.tt2 %]           # 'hash' with prefix/suffix
       hash keys: [% item.keys.sort.join(', ')
    [% END %]
    # now print() a list ref, mapped to 'list' template
    [% view.print(my_list_ref) %]     # type=ARRAY, template='list'
    [% BLOCK my_list.tt2 %]           # 'list' with prefix/suffix
       list: [% item.join(', ') %]
    [% END %]
    # print() maps 'My::Object' to 'My_Object'
    [% view.print(myobj) %]
    [% BLOCK my_My_Object.tt2 %]
       [% item.this %], [% item.that %]
    [% END %]
    # update mapping table
    [% view.map.ARRAY = 'my_list_template' %]
    [% view.map.TEXT  = 'my_text_block'    %]
    # change prefix, suffix, item name, etc.
    [% view.prefix = 'your_' %]
    [% view.default = 'anyobj' %]
    ...</code></pre><h2>DESCRIPTION</h2>
<p>TODO</p> <h2>METHODS</h2> <h3>new($context, \%config)</h3>
<p>Creates a new Template::View presenting a custom view of the specified $context object.</p>
<p>A reference to a hash array of configuration options may be passed as the second argument.</p>
<dl> 
<dt>prefix</dt> 
<dd>Prefix added to all template names.  <pre>    [% USE view(prefix =&gt; 'my_') %]
    [% view.view('foo', a =&gt; 20) %]     # =&gt; my_foo
    </pre> </dd> 
<dt>suffix</dt> 
<dd>Suffix added to all template names.  <pre>    [% USE view(suffix =&gt; '.tt2') %]
    [% view.view('foo', a =&gt; 20) %]     # =&gt; foo.tt2
    </pre> </dd> 
<dt>map</dt> 
<dd>Hash array mapping reference types to template names. The <b>print()</b> method uses this to determine which template to use to present any particular item. The TEXT, HASH and ARRAY items default to 'test', 'hash' and 'list' appropriately.  <pre>    [% USE view(map =&gt; { ARRAY   =&gt; 'my_list',
                         HASH    =&gt; 'your_hash',
                         My::Foo =&gt; 'my_foo', } ) %]
    [% view.print(some_text) %]         # =&gt; text
    [% view.print(a_list) %]            # =&gt; my_list
    [% view.print(a_hash) %]            # =&gt; your_hash
    [% view.print(a_foo) %]             # =&gt; my_foo
    [% BLOCK text %]
       Text: [% item %]
    [% END %]
    [% BLOCK my_list %]
       list: [% item.join(', ') %]
    [% END %]
    [% BLOCK your_hash %]
       hash keys: [% item.keys.sort.join(', ')
    [% END %]
    [% BLOCK my_foo %]
       Foo: [% item.this %], [% item.that %]
    [% END %]
    </pre> </dd> 
<dt>method</dt> 
<dd>Name of a method which objects passed to <b>print()</b> may provide for presenting themselves to the view. If a specific map entry can't be found for an object reference and it supports the method (default: 'present') then the method will be called, passing the view as an argument. The object can then make callbacks against the view to present itself.  <pre>    package Foo;
    sub present {
        my ($self, $view) = @_;
        return &quot;a regular view of a Foo\n&quot;;
    }
    sub debug {
        my ($self, $view) = @_;
        return &quot;a debug view of a Foo\n&quot;;
    }
    </pre> <p>In a template:</p>  <pre>    [% USE view %]
    [% view.print(my_foo_object) %]     # a regular view of a Foo
    [% USE view(method =&gt; 'debug') %]
    [% view.print(my_foo_object) %]     # a debug view of a Foo
    </pre> </dd> 
<dt>default</dt> 
<dd>Default template to use if no specific map entry is found for an item.  <pre>    [% USE view(default =&gt; 'my_object') %]
    [% view.print(objref) %]            # =&gt; my_object
    </pre> <p>If no map entry or default is provided then the view will attempt to construct a template name from the object class, substituting any sequence of non-word characters to single underscores, e.g.</p>  <pre>    # 'fubar' is an object of class Foo::Bar
    [% view.print(fubar) %]             # =&gt; Foo_Bar
    </pre> <p>Any current prefix and suffix will be added to both the default template name and any name constructed from the object class.</p> </dd> 
<dt>notfound</dt> 
<dd>Fallback template to use if any other isn't found.</dd> 
<dt>item</dt> 
<dd>Name of the template variable to which the <b>print()</b> method assigns the current item. Defaults to 'item'.  <pre>    [% USE view %]
    [% BLOCK list %]
       [% item.join(', ') %]
    [% END %]
    [% view.print(a_list) %]
    [% USE view(item =&gt; 'thing') %]
    [% BLOCK list %]
       [% thing.join(', ') %]
    [% END %]
    [% view.print(a_list) %]
    </pre> </dd> 
<dt>view_prefix</dt> 
<dd>Prefix of methods which should be mapped to <b>view()</b> by AUTOLOAD. Defaults to 'view_'.  <pre>    [% USE view %]
    [% view.view_header() %]                    # =&gt; view('header')
    [% USE view(view_prefix =&gt; 'show_me_the_' %]
    [% view.show_me_the_header() %]             # =&gt; view('header')
    </pre> </dd> 
<dt>view_naked</dt> 
<dd>Flag to indicate if any attempt should be made to map method names to template names where they don't match the view_prefix. Defaults to 0.  <pre>    [% USE view(view_naked =&gt; 1) %]
    [% view.header() %]                 # =&gt; view('header')
    </pre> </dd>
</dl> <h3>print( $obj1, $obj2, ... \%config)</h3>
<p>TODO</p> <h3>view( $template, \%vars, \%config );</h3>
<p>TODO</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin</p>
