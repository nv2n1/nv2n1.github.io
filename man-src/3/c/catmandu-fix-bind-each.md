---
title: "Catmandu::Fix::Bind::each(3)"
name: "catmandu-fix-bind-each"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-each/"
description: "Catmandu::Fix::Bind::each – a binder that executes fixes for every (key, value) pair in a hash"
---

<p>Catmandu::Fix::Bind::each – a binder that executes fixes for every (key, value) pair in a hash</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create a hash:
    # demo:
    #   nl: 'Tuin der lusten'
    #   en: 'The Garden of Earthly Delights'
    # Create a list of all the titles, without the language tags.
    do each(path: demo, var: t)
        copy_field(t.value, titles.$append)
    end
    # This will result in:
    # demo:
    #   nl: 'Tuin der lusten'
    #   en: 'The Garden of Earthly Delights'
    # titles:
    #   - 'Tuin der lusten'
    #   - 'The Garden of Earthly Delights'
    # Upcase every key in the root hash
    # foo: bar
    # test: 1234
    do each(path:., var: t)
       upcase(t.key)
    end
    # This will result in
    # FOO: bar
    # TEST: 1234</code></pre><h2>DESCRIPTION</h2>
<p>The each binder will iterate over a hash and return a (key, value) pair (see the Perl each &lt;http://perldoc.perl.org/functions/each.html&gt; function for the inspiration for this bind) and execute all fixes for each pair.</p>
<p>The bind always returns a &quot;var.key&quot; and &quot;var.value&quot; pair which can be used in the fixes.</p> <h2>CONFIGURATION</h2> <h3>path</h3>
<p>The path to a hash in the data.</p> <h3>var</h3>
<p>The temporary field that will be created in the root of the record containing a &quot;key&quot; and &quot;value&quot; field containing the <i>key</i> and <i>value</i> of the iterated data.</p> <h2>AUTHOR</h2>
<p>Pieter De Praetere, &quot;pieter.de.praetere at helptux.be&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind::list Catmandu::Fix::Bind</p>
