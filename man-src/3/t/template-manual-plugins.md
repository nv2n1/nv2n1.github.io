---
title: "Template::Manual::Plugins(3)"
name: "template-manual-plugins"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-manual-plugins/"
description: "Template::Manual::Plugins – Standard plugins"
---

<p>Template::Manual::Plugins – Standard plugins</p> <h2>TEMPLATE TOOLKIT PLUGINS</h2>
<p>The following plugin modules are distributed with the Template Toolkit. Some of the plugins interface to external modules (detailed below) which should be downloaded from any CPAN site and installed before using the plugin.</p> <h3>Assert</h3>
<p>New in 2.20! The Assert plugin adds an &quot;assert&quot; virtual method that you can use to catch undefined values.</p>
<p>For example, consider this dotop:</p>

<pre>    [% user.name %]
</pre>
<p>If &quot;user.name&quot; is an undefined value then TT will silently ignore the fact and print nothing. If you &quot;USE&quot; the &quot;assert&quot; plugin then you can add the &quot;assert&quot; vmethod between the &quot;user&quot; and &quot;name&quot; elements, like so:</p>

<pre>    [% user.assert.name %]
</pre>
<p>Now, if &quot;user.name&quot; is an undefined value, an exception will be thrown:</p>

<pre>    assert error - undefined value for name
</pre> <h3>CGI</h3>
<p>The CGI plugin is a wrapper around Lincoln Stein's CGI.pm module. The plugin is distributed with the Template Toolkit (see Template::Plugin::CGI) and the CGI module itself is distributed with recent versions Perl, or is available from CPAN.</p>

<pre>    [% USE CGI %]
    [% CGI.param('param_name') %]
    [% CGI.start_form %]
    [% CGI.popup_menu( Name   =&gt; 'color',
                       Values =&gt; [ 'Green', 'Brown' ] ) %]
    [% CGI.end_form %]
</pre> <h3>Datafile</h3>
<p>Provides an interface to data stored in a plain text file in a simple delimited format. The first line in the file specifies field names which should be delimiter by any non-word character sequence. Subsequent lines define data using the same delimiter as in the first line. Blank lines and comments (lines starting '#') are ignored. See Template::Plugin::Datafile for further details.</p>
<p>/tmp/mydata:</p>

<pre>    # define names for each field
    id : email : name : tel
    # here's the data
    fred : fred@here.com : Fred Smith : 555-1234
    bill : bill@here.com : Bill White : 555-5678
</pre>
<p>example:</p>

<pre>    [% USE userlist = datafile('/tmp/mydata') %]
    [% FOREACH user = userlist %]
       [% user.name %] ([% user.id %])
    [% END %]
</pre> <h3>Date</h3>
<p>The Date plugin provides an easy way to generate formatted time and date strings by delegating to the POSIX strftime() routine. See Template::Plugin::Date and POSIX for further details.</p>

<pre>    [% USE date %]
    [% date.format %]           # current time/date
    File last modified: [% date.format(template.modtime) %]
</pre> <h3>Directory</h3>
<p>The Directory plugin provides a simple interface to a directory and the files within it. See Template::Plugin::Directory for further details.</p>

<pre>    [% USE dir = Directory('/tmp') %]
    [% FOREACH file = dir.files %]
        # all the plain files in the directory
    [% END %]
    [% FOREACH file = dir.dirs %]
        # all the sub-directories
    [% END %]
</pre> <h3>DBI</h3>
<p>The &quot;DBI&quot; plugin is no longer distributed as part of the Template Toolkit (as of version 2.15). It is now available as a separate Template::DBI distribution from CPAN.</p> <h3>Dumper</h3>
<p>The Dumper plugin provides an interface to the Data::Dumper module. See Template::Plugin::Dumper and Data::Dumper for further details.</p>

<pre>    [% USE dumper(indent=0, pad=&quot;&lt;br&gt;&quot;) %]
    [% dumper.dump(myvar, yourvar) %]
</pre> <h3>File</h3>
<p>The File plugin provides a general abstraction for files and can be used to fetch information about specific files within a filesystem. See Template::Plugin::File for further details.</p>

<pre>    [% USE File('/tmp/foo.html') %]
    [% File.name %]     # foo.html
    [% File.dir %]      # /tmp
    [% File.mtime %]    # modification time
</pre> <h3>Filter</h3>
<p>This module implements a base class plugin which can be subclassed to easily create your own modules that define and install new filters.</p>

<pre>    package MyOrg::Template::Plugin::MyFilter;
    use Template::Plugin::Filter;
    use base qw( Template::Plugin::Filter );
    sub filter {
        my ($self, $text) = @_;
        # ...mungify $text...
        return $text;
    }
</pre>
<p>Example of use:</p>

<pre>    # now load it...
    [% USE MyFilter %]
    # ...and use the returned object as a filter
    [% FILTER $MyFilter %]
      ...
    [% END %]
</pre>
<p>See Template::Plugin::Filter for further details.</p> <h3>Format</h3>
<p>The Format plugin provides a simple way to format text according to a printf()-like format. See Template::Plugin::Format for further details.</p>

<pre>    [% USE bold = format('&lt;b&gt;%s&lt;/b&gt;') %]
    [% bold('Hello') %]
</pre> <h3>GD</h3>
<p>The &quot;GD&quot; plugins are no longer part of the core Template Toolkit distribution. They are now available from CPAN in a separate Template::GD distribution.</p> <h3>HTML</h3>
<p>The HTML plugin is very basic, implementing a few useful methods for generating HTML. It is likely to be extended in the future or integrated with a larger project to generate HTML elements in a generic way.</p>

<pre>    [% USE HTML %]
    [% HTML.escape(&quot;if (a &lt; b &amp;&amp; c &gt; d) ...&quot; %]
    [% HTML.attributes(border =&gt; 1, cellpadding =&gt; 2) %]
    [% HTML.element(table =&gt; { border =&gt; 1, cellpadding =&gt; 2 }) %]
</pre>
<p>See Template::Plugin::HTML for further details.</p> <h3>Iterator</h3>
<p>The Iterator plugin provides a way to create a Template::Iterator object to iterate over a data set. An iterator is created automatically by the &quot;FOREACH&quot; directive and is aliased to the &quot;loop&quot; variable. This plugin allows an iterator to be explicitly created with a given name, or the default plugin name, &quot;iterator&quot;. See Template::Plugin::Iterator for further details.</p>

<pre>    [% USE iterator(list, args) %]
    [% FOREACH item = iterator %]
       [% '&lt;ul&gt;' IF iterator.first %]
       &lt;li&gt;[% item %]
       [% '&lt;/ul&gt;' IF iterator.last %]
    [% END %]
</pre> <h3>List</h3>
<p>The List plugin provides an object-oriented interface to lists. See Template::Plugin::List for further details.</p>

<pre>    [% USE list = List(1, 2, 3, 4, 5) %]
    [% list.size %]         # 5
    [% list.item(0) %]      # 1
    [% list.text %]         # 1, 2, 3, 4, 5
    [% CALL list.push(6) %]
    [% list.size %]         # 6
</pre> <h3>Math</h3>
<p>The Math plugin provides numerous mathematical functions for use within templates. It wraps Perl core math functions (&quot;abs&quot;, &quot;cos&quot;, &quot;exp&quot;, &quot;hex&quot;, &quot;int&quot;, &quot;log&quot;, &quot;oct&quot;, &quot;rand&quot;, &quot;sin&quot;, &quot;sqrt&quot;, etc.) and also makes additional trigonometric functions available if Math::Trig is installed. See Template::Plugin::Math for further details.</p>

<pre>    [% USE Math %]
    [% Math.sqrt(9) %]      # 3
    [% Math.abs(-42) %]     # 42
    [% Math.hex('ff') %]    # 255
</pre> <h3>Pod</h3>
<p>This plugin provides an interface to the Pod::POM module which parses POD documents into an internal object model which can then be traversed and presented through the Template Toolkit.</p>

<pre>    [% USE Pod(podfile) %]
    [% FOREACH head1 = Pod.head1;
         FOREACH head2 = head1/head2;
           ...
         END;
       END
    %]
</pre> <h3>Scalar</h3>
<p>The Template Toolkit calls user-defined subroutines and object methods using Perl's array context by default.</p>

<pre>    # TT2 calls object methods in array context by default
    [% object.method %]
</pre>
<p>This plugin module provides a way for you to call subroutines and methods in scalar context.</p>

<pre>    [% USE scalar %]
    # force it to use scalar context
    [% object.scalar.method %]
    # also works with subroutine references
    [% scalar.my_sub_ref %]
</pre> <h3>String</h3>
<p>The String plugin implements an object-oriented interface for manipulating strings. See Template::Plugin::String for further details.</p>

<pre>    [% USE String 'Hello' %]
    [% String.append(' World') %]
    [% msg = String.new('Another string') %]
    [% msg.replace('string', 'text') %]
    The string &quot;[% msg %]&quot; is [% msg.length %] characters long.
</pre> <h3>Table</h3>
<p>The Table plugin allows you to format a list of data items into a virtual table by specifying a fixed number of rows or columns, with an optional overlap. See Template::Plugin::Table for further details.</p>

<pre>    [% USE table(list, rows=10, overlap=1) %]
    [% FOREACH item = table.col(3) %]
       [% item %]
    [% END %]
</pre> <h3>URL</h3>
<p>The URL plugin provides a simple way of constructing URLs from a base part and a variable set of parameters. See Template::Plugin::URL for further details.</p>

<pre>    [% USE mycgi = url('/cgi-bin/bar.pl', debug=1) %]
    [% mycgi %]
       # ==&gt; /cgi/bin/bar.pl?debug=1
    [% mycgi(mode='submit') %]
       # ==&gt; /cgi/bin/bar.pl?mode=submit&amp;debug=1
</pre> <h3>View</h3>
<p>The View plugin creates Template::View objects. Views provide a mechanism for applying template-based &quot;skins&quot; to data objects, using a prefix and/or suffix to map method calls to templates. Views are an experimental feature. See Template::Plugin::View and Template::View for further details.</p>

<pre>    [% USE view(prefix = 'my/') %]
    [% view.header(title = 'Hello') %]  # processes 'my/header'
</pre> <h3>Wrap</h3>
<p>The Wrap plugin uses the Text::Wrap module to provide simple paragraph formatting. See Template::Plugin::Wrap and Text::Wrap for further details.</p>

<pre>    [% USE wrap %]
    [% wrap(mytext, 40, '* ', '  ') %]  # use wrap sub
    [% mytext FILTER wrap(40) -%]       # or wrap FILTER
</pre>
<p>The &quot;Text::Wrap&quot; module is available from CPAN:</p>

<pre>    http://www.cpan.org/modules/by-module/Text/
</pre> <h3>XML</h3>
<p>The &quot;XML::DOM&quot;, &quot;XML::RSS&quot;, &quot;XML::Simple&quot; and &quot;XML::XPath&quot; plugins are no longer distributed with the Template Toolkit as of version 2.15</p>
<p>They are now available in a separate Template::XML distribution.</p>
