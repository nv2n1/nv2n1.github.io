---
title: "Mason::Component::ClassMeta(3)"
name: "mason-component-classmeta"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-component-classmeta/"
description: "Mason::Component::ClassMeta – Meta-information about Mason component class"
---

<p>Mason::Component::ClassMeta – Meta-information about Mason component class</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a component:
    My path is &lt;% $.cmeta-&gt;path %&gt;
    My source file is &lt;% $.cmeta-&gt;source_file %&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Every Mason::Component class has an associated Mason::Component::ClassMeta object, containing meta-information such as the component's path and source file. It can be accessed with the cmeta method.</p>
<dl> 
<dt>class</dt> 
<dd>The component class that this meta object is associated with.</dd> 
<dt>dir_path</dt> 
<dd>The directory of the component path, relative to the component root - e.g. for a component '/foo/bar', the dir_path is '/foo'.</dd> 
<dt>is_top_level</dt> 
<dd>Whether the component is considered &quot;top level&quot;, accessible directly from &quot;$interp-&gt;run&quot; or a web request. See &quot;top_level_extensions&quot; in Mason::Interp.</dd> 
<dt>name</dt> 
<dd>The component base name, e.g. 'bar' for component '/foo/bar'.</dd> 
<dt>object_file</dt> 
<dd>The object file produced from compiling the component.</dd> 
<dt>path</dt> 
<dd>The component path, relative to the component root - e.g. '/foo/bar'.</dd> 
<dt>source_file</dt> 
<dd>The component source file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
