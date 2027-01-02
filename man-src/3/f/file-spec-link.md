---
title: "File::Spec::Link(3)"
name: "file-spec-link"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-link/"
description: "File::Spec::Link – Perl extension for reading and resolving symbolic links"
---

<p>File::Spec::Link – Perl extension for reading and resolving symbolic links</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Spec::Link;
    my $file = File::Spec::Link-&gt;linked($link); 
    my $file = File::Spec::Link-&gt;resolve($link); 
    my $dirname = File::Spec::Link-&gt;chopfile($file);
    my $newname = File::Spec::Link-&gt;relative_to_file($path, $link);
  
    my $realname = File::Spec::Link-&gt;full_resolve($file);
    my $realname = File::Spec::Link-&gt;resolve_path($file);
    my $realname = File::Spec::Link-&gt;resolve_all($file);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;File::Spec::Link&quot; is an extension to &quot;File::Spec&quot;, adding methods for resolving symbolic links; it was created to implement &quot;File::Copy::Link&quot;.</p>
<dl> 
<dt>linked($link)</dt> 
<dd>Returns the filename linked to by $link: by &quot;readlink&quot;ing $link, and resolving that path relative to the directory of $link.</dd> 
<dt>resolve($link)</dt> 
<dd>Returns the non-link ultimately linked to by $link, by repeatedly calling &quot;linked&quot;. Returns &quot;undef&quot; if the link can not be resolved.</dd> 
<dt>chopfile($file)</dt> 
<dd>Returns the directory of $file, by splitting the path of $file and returning (the volumne and) directory parts.</dd> 
<dt>&quot;relative_to_file($path, $file)&quot;</dt> 
<dd>Returns the path of $path relative to the directory of file $file. If $path is absolute, just returns $path.</dd> 
<dt>resolve_all($file)</dt> 
<dd>Returns the filename of $file with all links in the path resolved, wihout using &quot;Cwd&quot;.</dd> 
<dt>full_resolve($file)</dt> 
<dd>Returns the filename of $file with all links in the path resolved. <p>This sub tries to use &quot;Cwd::abs_path&quot; via &quot;-&gt;resolve_path&quot;.</p> </dd> 
<dt>resolve_path($file)</dt> 
<dd>Returns the filename of $file with all links in the path resolved. <p>This sub uses &quot;Cwd::abs_path&quot; and is independent of the rest of &quot;File::Spec::Link&quot;.</p> </dd>
</dl> <h3>Object methods</h3>
<dl> 
<dt>new([$path])</dt> 
<dd>create new path object: stores path as a list</dd> 
<dt>&quot;path&quot;</dt> 
<dd>returns path as a string, using catpath</dd> 
<dt>&quot;canonical&quot;</dt> 
<dd>returns canonical path, using canonpath</dd> 
<dt>&quot;vol&quot;</dt> 
<dd>returns volume element of path, see File::Spec-&gt;splitpath</dd> 
<dt>&quot;dir&quot;</dt> 
<dd>returns directory element of path, as a string, see File::Spec-&gt;splitpath</dd> 
<dt>&quot;dirs&quot;</dt> 
<dd>return list of directory components in path, see File::Spec-&gt;splitdir</dd> 
<dt>&quot;pop&quot;</dt> 
<dd>remove last component of the path</dd> 
<dt>push($file)</dt> 
<dd>add a file component to the path, ignoring empty strings</dd> 
<dt>add($file)</dt> 
<dd>add a component to the path: treating &quot;updir&quot; as &quot;pop&quot;, and ignoring &quot;curdir&quot; and empty strings</dd> 
<dt>split($path)</dt> 
<dd>populate a path object, using splitpath</dd> 
<dt>&quot;chop&quot;</dt> 
<dd>remove and return a file component from path, an empty string returns means this was root dir.</dd> 
<dt>relative($path)</dt> 
<dd>replace the path object with the supplied path, where the new path is relative to the path object</dd> 
<dt>&quot;follow&quot;</dt> 
<dd>follow the link, where the path object is a link</dd> 
<dt>&quot;resolved&quot;</dt> 
<dd>resolve the path object, by repeatedly following links</dd> 
<dt>&quot;resolvedir&quot;</dt> 
<dd>resolve the links at all component levels within the path object</dd>
</dl> <h3>Other class methods</h3>
<dl> 
<dt>canonpath($path)</dt> 
<dd>Wrapper round File::Spec::canonpath, fatal if empty input</dd> 
<dt>catdir(@dirs)</dt> 
<dd>Wrapper round File::Spec::catdir, returns &quot;curdir&quot; from empty list</dd> 
<dt>splitlast($path)</dt> 
<dd>Get component from $path (using &quot;chop&quot;) and returns remaining path and compenent, as strings. [Not used]</dd>
</dl> <h3>EXPORT</h3>
<p>None - all subs are methods for &quot;File::Spec::Link&quot;.</p> <h2>SEE ALSO</h2>
<p><b>File::Spec</b>(3) <b>File::Copy::Link</b>(3)</p> <h2>AUTHOR</h2>
<p>Robin Barker, &lt;RMBarker@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003, 2005, 2006, 2007, 2011, 2014, 2024 by Robin Barker</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
