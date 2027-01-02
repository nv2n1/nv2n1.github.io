---
title: "KiokuDB::Util(3)"
name: "kiokudb-util"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-util/"
description: "KiokuDB::Util – Utility functions for working with KiokuDB"
---

<p>KiokuDB::Util – Utility functions for working with KiokuDB</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    use KiokuDB::Util qw(set weak_set);
    my $set = set(@objects); # create a transient set
    my $weak = weak_set(@objects); # to avoid circular refs</code></pre><h2>DESCRIPTION</h2>
<p>This module provides various helper functions for working with KiokuDB.</p> <h2>EXPORTS</h2>
<dl> 
<dt>dsn_to_backend $dsn, %args</dt> 
<dd>Tries to parse $dsn, load the backend and invoke &quot;new&quot; on it. <p>Used by &quot;connect&quot; in KiokuDB and the various command line interfaces.</p> </dd> 
<dt>set</dt> 
 
<dt>weak_set</dt> 
<dd>Instantiate a Set::Object or Set::Object::Weak from the arguments, and then creates a KiokuDB::Set::Transient with the result.</dd> 
<dt>import_yaml $kiokudb, @files_or_dirs</dt> 
<dd>Loads YAML files with MooseX::YAML (if given a directory it will be searched recursively for files with a &quot;.yml&quot; extension are) into the specified KiokuDB directory in a single transaction. <p>The YAML files can contain multiple documents, with each document treated as an object. If the YAML file contains a single non blessed array or hash then that structure will be dereferenced as part of the arguments to &quot;insert&quot;.</p> <p>Here is an example of an array of objects, and a custom tag alias to ease authoring of the YAML file:</p>  <pre>    %YAML 1.1
    %TAG ! !MyFoo::
    ---
    - !User
      id:        foo
      real_name: Foo Bar
      email:     foo@myfoo.com
      password:  '{cleartext}test123'
    </pre> <p>You can use a hash to specify custom IDs:</p>  <pre>    %YAML 1.1
    ---
    the_id: !Some::Class
        attr: moose
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
