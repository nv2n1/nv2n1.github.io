---
title: "Template::Plugin::Directory(3)"
name: "template-plugin-directory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-directory/"
description: "Template::Plugin::Directory – Plugin for generating directory listings"
---

<p>Template::Plugin::Directory – Plugin for generating directory listings</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE dir = Directory(dirpath) %]
    # files returns list of regular files
    [% FOREACH file = dir.files %]
       [% file.name %] [% file.path %] ...
    [% END %]
    # dirs returns list of sub-directories
    [% FOREACH subdir = dir.dirs %]
       [% subdir.name %] [% subdir.path %] ...
    [% END %]
    # list returns both interleaved in order
    [% FOREACH item = dir.list %]
       [% IF item.isdir %]
          Directory: [% item.name %]
       [% ELSE %]
          File: [% item.name %]
       [% END %]
    [% END %]
    # define a VIEW to display dirs/files
    [% VIEW myview %]
       [% BLOCK file %]
       File: [% item.name %]
       [% END %]
       [% BLOCK directory %]
       Directory: [% item.name %]
       [% item.content(myview) | indent -%]
       [% END %]
    [% END %]
    # display directory content using view
    [% myview.print(dir) %]</code></pre><h2>DESCRIPTION</h2>
<p>This Template Toolkit plugin provides a simple interface to directory listings. It is derived from the Template::Plugin::File module and uses Template::Plugin::File object instances to represent files within a directory. Sub-directories within a directory are represented by further &quot;Template::Plugin::Directory&quot; instances.</p>
<p>The constructor expects a directory name as an argument.</p>

<pre>    [% USE dir = Directory('/tmp') %]
</pre>
<p>It then provides access to the files and sub-directories contained within the directory.</p>

<pre>    # regular files (not directories)
    [% FOREACH file IN dir.files %]
       [% file.name %]
    [% END %]
    # directories only
    [% FOREACH file IN dir.dirs %]
       [% file.name %]
    [% END %]
    # files and/or directories
    [% FOREACH file IN dir.list %]
       [% file.name %] ([% file.isdir ? 'directory' : 'file' %])
    [% END %]
</pre>
<p>The plugin constructor will throw a &quot;Directory&quot; error if the specified path does not exist, is not a directory or fails to stat() (see Template::Plugin::File). Otherwise, it will scan the directory and create lists named '&quot;files&quot;' containing files, '&quot;dirs&quot;' containing directories and '&quot;list&quot;' containing both files and directories combined. The &quot;nostat&quot; option can be set to disable all file/directory checks and directory scanning.</p>
<p>Each file in the directory will be represented by a Template::Plugin::File object instance, and each directory by another &quot;Template::Plugin::Directory&quot;. If the &quot;recurse&quot; flag is set, then those directories will contain further nested entries, and so on. With the &quot;recurse&quot; flag unset, as it is by default, then each is just a place marker for the directory and does not contain any further content unless its scan() method is explicitly called. The &quot;isdir&quot; flag can be tested against files and/or directories, returning true if the item is a directory or false if it is a regular file.</p>

<pre>    [% FOREACH file = dir.list %]
       [% IF file.isdir %]
          * Directory: [% file.name %]
       [% ELSE %]
          * File: [% file.name %]
       [% END %]
    [% END %]
</pre>
<p>This example shows how you might walk down a directory tree, displaying content as you go. With the recurse flag disabled, as is the default, we need to explicitly call the scan() method on each directory, to force it to lookup files and further sub-directories contained within.</p>

<pre>    [% USE dir = Directory(dirpath) %]
    * [% dir.path %]
    [% INCLUDE showdir %]
    [% BLOCK showdir -%]
      [% FOREACH file = dir.list -%]
        [% IF file.isdir -%]
        * [% file.name %]
          [% file.scan -%]
          [% INCLUDE showdir dir=file FILTER indent(4) -%]
        [% ELSE -%]
        - [% f.name %]
        [% END -%]
      [% END -%]
     [% END %]
</pre>
<p>This example is adapted (with some re-formatting for clarity) from a test in <i>t/directry.t</i> which produces the following output:</p>

<pre>    * test/dir
        - file1
        - file2
        * sub_one
            - bar
            - foo
        * sub_two
            - waz.html
            - wiz.html
        - xyzfile
</pre>
<p>The &quot;recurse&quot; flag can be set (disabled by default) to cause the constructor to automatically recurse down into all sub-directories, creating a new &quot;Template::Plugin::Directory&quot; object for each one and filling it with any further content. In this case there is no need to explicitly call the scan() method.</p>

<pre>    [% USE dir = Directory(dirpath, recurse=1) %]
       ...
        [% IF file.isdir -%]
        * [% file.name %]
          [% INCLUDE showdir dir=file FILTER indent(4) -%]
        [% ELSE -%]
           ...
</pre>
<p>The directory plugin also provides support for views. A view can be defined as a &quot;VIEW ... END&quot; block and should contain &quot;BLOCK&quot; definitions for files ('&quot;file&quot;') and directories ('&quot;directory&quot;').</p>

<pre>    [% VIEW myview %]
    [% BLOCK file %]
       - [% item.name %]
    [% END %]
    [% BLOCK directory %]
       * [% item.name %]
         [% item.content(myview) FILTER indent %]
    [% END %]
    [% END %]
</pre>
<p>The view print() method can then be called, passing the &quot;Directory&quot; object as an argument.</p>

<pre>    [% USE dir = Directory(dirpath, recurse=1) %]
    [% myview.print(dir) %]
</pre>
<p>When a directory is presented to a view, either as &quot;[% myview.print(dir) %]&quot; or &quot;[% dir.present(view) %]&quot;, then the &quot;directory&quot; &quot;BLOCK&quot; within the &quot;myview&quot; &quot;VIEW&quot; is processed. The &quot;item&quot; variable will be set to alias the &quot;Directory&quot; object.</p>

<pre>    [% BLOCK directory %]
       * [% item.name %]
         [% item.content(myview) FILTER indent %]
    [% END %]
</pre>
<p>In this example, the directory name is first printed and the content(view) method is then called to present each item within the directory to the view. Further directories will be mapped to the &quot;directory&quot; block, and files will be mapped to the &quot;file&quot; block.</p>
<p>With the recurse option disabled, as it is by default, the &quot;directory&quot; block should explicitly call a scan() on each directory.</p>

<pre>    [% VIEW myview %]
    [% BLOCK file %]
       - [% item.name %]
    [% END %]
    [% BLOCK directory %]
       * [% item.name %]
         [% item.scan %]
         [% item.content(myview) FILTER indent %]
    [% END %]
    [% END %]
    [% USE dir = Directory(dirpath) %]
    [% myview.print(dir) %]
</pre> <h2>AUTHORS</h2>
<p>Michael Stevens wrote the original Directory plugin on which this is based. Andy Wardley split it into separate File and Directory plugins, added some extra code and documentation for &quot;VIEW&quot; support, and made a few other minor tweaks.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2022 Michael Stevens, Andy Wardley.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, Template::Plugin::File, Template::View</p>
