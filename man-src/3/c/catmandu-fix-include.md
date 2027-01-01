---
title: "Catmandu::Fix::include(3)"
name: "catmandu-fix-include"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-include/"
description: "Catmandu::Fix::include – include fixes from another file"
---

<p>Catmandu::Fix::include – include fixes from another file</p> <h2>SYNOPSIS</h2>
<pre><code>    include('/path/to/myfixes.txt')
    include('fixes/*.fix')</code></pre><h2>NOTES</h2>
<dl> 
<dt>path is relative to a Catmandu load path</dt> 
<dd> <pre>    #1. a catmandu load path is a directory where a catmandu configuration file can be found
    #2. as there are multiple load paths, it will loop through all the path, and include the first file it can find
    #3. in catmandu, the default_load_path is either
    #   3.1. the directory of the running script
    #   3.2. the parent directory of the running script if the directory is 'bin'
    #use default load_path
    #called from script &quot;/opt/catmandu-project/fix.pl&quot;
    #default_load_path: /opt/catmandu-project
    #file must be located at &quot;/opt/catmandu-project/fixes/myfixes.txt&quot;
    Catmandu-&gt;fixer(&quot;include('fixes/myfixes.txt')&quot;);
    #use default load_path
    #called from script &quot;/opt/catmandu-project/bin/fix.pl&quot;
    #default_load_path: /opt/catmandu-project (notice the absence of 'bin')
    #file must be located at &quot;/opt/catmandu-project/fixes/myfixes.txt&quot;
    Catmandu-&gt;fixer(&quot;include('fixes/myfixes.txt')&quot;);
    #load fixes, located at /opt/catmandu-project/fixes/myfixes.txt
    Catmandu-&gt;load(&quot;/opt/catmandu-project&quot;);
    Catmandu-&gt;fixer(&quot;include('fixes/myfixes.txt')&quot;);
    #look for 'fixes/myfixes.txt' in /opt/catmandu-project2, and if that fails in /opt/catmandu-project-1
    Catmandu-&gt;load(&quot;/opt/catmandu-project2&quot;,&quot;/opt/catmandu-project-1&quot;);
    Catmandu-&gt;fixer(&quot;include('fixes/myfixes.txt')&quot;);
    #if &quot;/opt/catmandu-project/fixes/myfixes2.txt&quot; does not exists, the fix will fail
    Catmandu-&gt;load(&quot;/opt/catmandu-project&quot;);
    Catmandu-&gt;fixer(&quot;include('fixes/myfixes2.txt)&quot;);
    </pre> </dd> 
<dt>circular references are not detected</dt> 
 
<dt>if the 'include' is enclosed within an if-statement, the fixes are inserted in the control structure, but only executed if the if-statement evaluates to 'true'.</dt> 
<dd> <pre>    #the fixes in the file 'add_address_fields.txt' are only executed when field 'name' has content,
    #but, the fixes are included in the control structure.
    if all_match('name','.+')
        include('add_address_fields.txt')
    end
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
