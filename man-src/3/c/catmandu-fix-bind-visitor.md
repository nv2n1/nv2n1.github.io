---
title: "Catmandu::Fix::Bind::visitor(3)"
name: "catmandu-fix-bind-visitor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-visitor/"
description: "Catmandu::Fix::Bind::visitor – a binder that computes Fix-es for every element in record"
---

<p>Catmandu::Fix::Bind::visitor – a binder that computes Fix-es for every element in record</p> <h2>SYNOPSIS</h2>
<pre><code> # If data is like:
   numbers:
      - one
      - two
      - three
   person:
      name: jennie
      age: 44
      color:
         - green
         - purple
         - brown
         - more:
            foo: bar
 do visitor()
    upcase(scalar)  # upcase every scalar value in the record
 end
 # will produce
   numbers:
      - ONE
      - TWO
      - THREE
   person:
      name: JENNIE
      age: 44
      color:
         - GREEN
         - PURPLE
         - BROWN
         - more:
            foo: BAR
  do visitor()
    # upcase all the 'name' fields in the record
    if all_match(key,name)
      upcase(scalar)
    end
  end
  do visitor()
    # upcase all the field names in the record
    upcase(key)
  end</code></pre><h2>DESCRIPTION</h2>
<p>The visitor binder will iterate over all the elements in a record and perform fixes on them.</p>
<p>Special node names are available to process every visited element:</p>
<dl> 
<dt>scalar</dt> 
<dd>Process a Fix on every scalar value. E.g.  <pre>   upcase(scalar)
   replace_all(scalar,'$','tested')
    </pre> </dd> 
<dt>array</dt> 
<dd>Process a Fix on every array value. E.g.  <pre>   sort_field(array)
    </pre> <p>Values need to be put in the 'array' field to be available for fixes. The scope of the array is limited to the array visited.</p> </dd> 
<dt>hash</dt> 
<dd>Process a Fix on every hash value. E.g.  <pre>   copy_field(hash.age,hash.age2)
    </pre> <p>Values need to be put in the 'hash' field to be available for fixes. The scope of the hash is limited to the hash visited.</p> </dd> 
<dt>key</dt> 
<dd>Provides access to the key on which the scalar,array or hash value is found. Eg.  <pre>   # Upcase all 'name' fields in the record
   if all_match(key,name)
      upcase(scalar)
   end
    </pre> </dd>
</dl> <h2>CONFIGURATION</h2> <h3>path</h3>
<p>A path in the data to visit:</p>

<pre>  # Visit any field
  do visitor()
    ...
  end
  # Visit only the fields at my.deep.field
  do visitor(path: my.deep.field)
    ...
  end
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>
