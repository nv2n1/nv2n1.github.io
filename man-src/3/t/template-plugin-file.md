---
title: "Template::Plugin::File(3)"
name: "template-plugin-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-file/"
description: "Template::Plugin::File – Plugin providing information about files"
---

<p>Template::Plugin::File – Plugin providing information about files</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE File(filepath) %]
    [% File.path %]         # full path
    [% File.name %]         # filename
    [% File.dir %]          # directory</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides an abstraction of a file. It can be used to fetch details about files from the file system, or to represent abstract files (e.g. when creating an index page) that may or may not exist on a file system.</p>
<p>A file name or path should be specified as a constructor argument. e.g.</p>

<pre>    [% USE File('foo.html') %]
    [% USE File('foo/bar/baz.html') %]
    [% USE File('/foo/bar/baz.html') %]
</pre>
<p>The file should exist on the current file system (unless &quot;nostat&quot; option set, see below) as an absolute file when specified with as leading '&quot;/&quot;' as per '&quot;/foo/bar/baz.html&quot;', or otherwise as one relative to the current working directory. The constructor performs a stat() on the file and makes the 13 elements returned available as the plugin items:</p>

<pre>    dev ino mode nlink uid gid rdev size
    atime mtime ctime blksize blocks
</pre>
<p>e.g.</p>

<pre>    [% USE File('/foo/bar/baz.html') %]
    [% File.mtime %]
    [% File.mode %]
    ...
</pre>
<p>In addition, the &quot;user&quot; and &quot;group&quot; items are set to contain the user and group names as returned by calls to getpwuid() and getgrgid() for the file &quot;uid&quot; and &quot;gid&quot; elements, respectively. On Win32 platforms on which getpwuid() and getgrid() are not available, these values are undefined.</p>

<pre>    [% USE File('/tmp/foo.html') %]
    [% File.uid %]      # e.g. 500
    [% File.user %]     # e.g. abw
</pre>
<p>This user/group lookup can be disabled by setting the &quot;noid&quot; option.</p>

<pre>    [% USE File('/tmp/foo.html', noid=1) %]
    [% File.uid %]      # e.g. 500
    [% File.user %]     # nothing
</pre>
<p>The &quot;isdir&quot; flag will be set if the file is a directory.</p>

<pre>    [% USE File('/tmp') %]
    [% File.isdir %]    # 1
</pre>
<p>If the stat() on the file fails (e.g. file doesn't exists, bad permission, etc) then the constructor will throw a &quot;File&quot; exception. This can be caught within a &quot;TRY...CATCH&quot; block.</p>

<pre>    [% TRY %]
       [% USE File('/tmp/myfile') %]
       File exists!
    [% CATCH File %]
       File error: [% error.info %]
    [% END %]
</pre>
<p>Note the capitalisation of the exception type, '&quot;File&quot;', to indicate an error thrown by the &quot;File&quot; plugin, to distinguish it from a regular &quot;file&quot; exception thrown by the Template Toolkit.</p>
<p>Note that the &quot;File&quot; plugin can also be referenced by the lower case name '&quot;file&quot;'. However, exceptions are always thrown of the &quot;File&quot; type, regardless of the capitalisation of the plugin named used.</p>

<pre>    [% USE file('foo.html') %]
    [% file.mtime %]
</pre>
<p>As with any other Template Toolkit plugin, an alternate name can be specified for the object created.</p>

<pre>    [% USE foo = file('foo.html') %]
    [% foo.mtime %]
</pre>
<p>The &quot;nostat&quot; option can be specified to prevent the plugin constructor from performing a stat() on the file specified. In this case, the file does not have to exist in the file system, no attempt will be made to verify that it does, and no error will be thrown if it doesn't. The entries for the items usually returned by stat() will be set empty.</p>

<pre>    [% USE file('/some/where/over/the/rainbow.html', nostat=1)
    [% file.mtime %]     # nothing
</pre> <h2>METHODS</h2>
<p>All &quot;File&quot; plugins, regardless of the &quot;nostat&quot; option, have set a number of items relating to the original path specified.</p> <h3>path</h3>
<p>The full, original file path specified to the constructor.</p>

<pre>    [% USE file('/foo/bar.html') %]
    [% file.path %]     # /foo/bar.html
</pre> <h3>name</h3>
<p>The name of the file without any leading directories.</p>

<pre>    [% USE file('/foo/bar.html') %]
    [% file.name %]     # bar.html
</pre> <h3>dir</h3>
<p>The directory element of the path with the filename removed.</p>

<pre>    [% USE file('/foo/bar.html') %]
    [% file.name %]     # /foo
</pre> <h3>ext</h3>
<p>The file extension, if any, appearing at the end of the path following a '&quot;.&quot;' (not included in the extension).</p>

<pre>    [% USE file('/foo/bar.html') %]
    [% file.ext %]      # html
</pre> <h3>home</h3>
<p>This contains a string of the form '&quot;../..&quot;' to represent the upward path from a file to its root directory.</p>

<pre>    [% USE file('bar.html') %]
    [% file.home %]     # nothing
    [% USE file('foo/bar.html') %]
    [% file.home %]     # ..
    [% USE file('foo/bar/baz.html') %]
    [% file.home %]     # ../..
</pre> <h3>root</h3>
<p>The &quot;root&quot; item can be specified as a constructor argument, indicating a root directory in which the named file resides. This is otherwise set empty.</p>

<pre>    [% USE file('foo/bar.html', root='/tmp') %]
    [% file.root %]     # /tmp
</pre> <h3>abs</h3>
<p>This returns the absolute file path by constructing a path from the &quot;root&quot; and &quot;path&quot; options.</p>

<pre>    [% USE file('foo/bar.html', root='/tmp') %]
    [% file.path %]     # foo/bar.html
    [% file.root %]     # /tmp
    [% file.abs %]      # /tmp/foo/bar.html
</pre> <h3>rel(path)</h3>
<p>This returns a relative path from the current file to another path specified as an argument. It is constructed by appending the path to the '&quot;home&quot;' item.</p>

<pre>    [% USE file('foo/bar/baz.html') %]
    [% file.rel('wiz/waz.html') %]      # ../../wiz/waz.html
</pre> <h2>EXAMPLES</h2>
<pre>    [% USE file('/foo/bar/baz.html') %]
    [% file.path  %]      # /foo/bar/baz.html
    [% file.dir   %]      # /foo/bar
    [% file.name  %]      # baz.html
    [% file.home  %]      # ../..
    [% file.root  %]      # ''
    [% file.abs   %]      # /foo/bar/baz.html
    [% file.ext   %]      # html
    [% file.mtime %]      # 987654321
    [% file.atime %]      # 987654321
    [% file.uid   %]      # 500
    [% file.user  %]      # abw
    [% USE file('foo.html') %]
    [% file.path %]           # foo.html
    [% file.dir  %]       # ''
    [% file.name %]           # foo.html
    [% file.root %]       # ''
    [% file.home %]       # ''
    [% file.abs  %]       # foo.html
    [% USE file('foo/bar/baz.html') %]
    [% file.path %]           # foo/bar/baz.html
    [% file.dir  %]       # foo/bar
    [% file.name %]           # baz.html
    [% file.root %]       # ''
    [% file.home %]       # ../..
    [% file.abs  %]       # foo/bar/baz.html
    [% USE file('foo/bar/baz.html', root='/tmp') %]
    [% file.path %]           # foo/bar/baz.html
    [% file.dir  %]       # foo/bar
    [% file.name %]           # baz.html
    [% file.root %]       # /tmp
    [% file.home %]       # ../..
    [% file.abs  %]       # /tmp/foo/bar/baz.html
    # calculate other file paths relative to this file and its root
    [% USE file('foo/bar/baz.html', root =&gt; '/tmp/tt2') %]
    [% file.path('baz/qux.html') %]         # ../../baz/qux.html
    [% file.dir('wiz/woz.html')  %]     # ../../wiz/woz.html
</pre> <h2>AUTHORS</h2>
<p>Michael Stevens wrote the original &quot;Directory&quot; plugin on which this is based. Andy Wardley split it into separate &quot;File&quot; and &quot;Directory&quot; plugins, added some extra code and documentation for &quot;VIEW&quot; support, and made a few other minor tweaks.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2022 Michael Stevens, Andy Wardley.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, Template::Plugin::Directory, Template::View</p>
