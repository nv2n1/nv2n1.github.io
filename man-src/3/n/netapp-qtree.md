---
title: "NetApp::Qtree(3)"
name: "netapp-qtree"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-qtree/"
description: "NetApp::Qtree – OO class for creating and managing qtrees"
---

<p>NetApp::Qtree -- OO class for creating and managing qtrees</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    use NetApp::Qtree;
    my $filer   = NetApp::Filer-&gt;new( .... );
    # Create a tree, with all options in one call
    my $qtree   = $filer-&gt;create_qtree(
        name            =&gt; "/vol/vol1/qtreename",
        oplocks         =&gt; 1,
        mode            =&gt; 0755,
        security        =&gt; 'unix',
    );
    # Alternately, you can create it, and then change things
    my $qtree   = $filer-&gt;create_qtree(
        name            =&gt; "/vol/vol1/qtreename",
        mode            =&gt; 0755,
    );    
    
    # The mode must be set when created
    $qtree-&gt;set_oplock(1);
    $qtree-&gt;set_security('unix');</code></pre><h2>DESCRIPTION</h2>
<p>This class encapsulates a single NetApp qtree, and provides methods for querying information about the qtree, as well as methods for managing it.</p> <h2>METHODS</h2> <h3>set_security( $security )</h3>
<p>This method method takes a single argument, which is the security value to set on the qtree. It must have one of the following values:</p>

<pre>    unix
    ntfs
    mixed
</pre> <h3>get_security</h3>
<p>Returns a string containing the current security setting of the qtree.</p> <h3>set_oplocks( $boolean )</h3>
<p>This method takes a boolean argument, and sets the oplocks attribute of the qtree to &quot;enabled&quot; if the value is true, and &quot;disabled&quot; if the value is false.</p> <h3>get_oplocks</h3>
<p>Returns true is the oplocks are set to &quot;enabled&quot;, false if they are set to &quot;disabled&quot;.</p> <h3>get_status</h3>
<p>Returns the status value for the qtree. It waill have the values such as:</p>

<pre>    normal
    snapmirrored
</pre> <h3>get_id</h3>
<p>Returns the qtree id.</p> <h3>get_vfiler</h3>
<p>Returns the vfiler which owns the qtree. If vfilers are not licensed on the filer, this method will simply return a false value.</p>
