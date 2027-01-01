---
title: "Catmandu::Fix::Bind::list(3)"
name: "catmandu-fix-bind-list"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-list/"
description: "Catmandu::Fix::Bind::list – a binder that computes Fix-es for every element in a list"
---

<p>Catmandu::Fix::Bind::list – a binder that computes Fix-es for every element in a list</p> <h2>SYNOPSIS</h2>
<pre><code>     # Create an array:
     #  demo:
     #    - red
     #    - green
     #    - yellow
     # Add a foo field to every item in the demo list, by default all
     # fixes will be in context of the iterated path. If the context
     # is a list, then '.' will be the path of the temporary context
     # variable
     do list(path:demo)
        if all_equal(.,green)
            upcase(.)
        end
     end
     # This will result:
     #  demo:
     #    - red
     #    - GREEN
     #    - yellow
     # Loop over the list but store the values in a temporary 'c' variable
     # Use this c variable to copy the list to the root 'xyz' path
     do list(path:demo,var:c)
        copy_field(c,xyz.$append)
     end
     # This will result:
     #  demo:
     #    - red
     #    - GREEN
     #    - yellow
     #  xyz:
     #    - red
     #    - GREEN
     #    - yellow</code></pre><h2>DESCRIPTION</h2>
<p>The list binder will iterate over all the elements in a list and fixes the values in context of that list.</p> <h2>CONFIGURATION</h2> <h3>path</h3>
<p>The path to a list in the data.</p> <h3>var</h3>
<p>The loop variable to be iterated over. When used, a magic temporary field will be available in the root of the record containing the iterated data.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>
