---
title: "Catmandu::Fix::Bind::marc_each(3)"
name: "catmandu-fix-bind-marc_each"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-marc_each/"
description: "Catmandu::Fix::Bind::marc_each – a binder that loops over MARC fields"
---

<p>Catmandu::Fix::Bind::marc_each – a binder that loops over MARC fields</p> <h2>SYNOPSIS</h2>
<pre><code>    # Only add the 720 field to the authors when the $e subfield contains a 'promotor'
    do marc_each()
        if marc_match("720e","promotor")
            marc_map("720ab",authors.$append)
        end
    end
    # Delete all the 500 fields
    do marc_each()
        if marc_has("500")
            reject()
        end
    end</code></pre><h2>DESCRIPTION</h2>
<p>The marc_each binder will iterate over each individual MARC field and execute the fixes on each individual field.</p>
<p>When a MARC record contains:</p>

<pre>    500  $aTest
    500  $aTest2$eskip
    500  $aTest3
</pre>
<p>then the Fix bellow will copy all 500 fields to note field, except for 500 fields with a subfield $e equal to &quot;skip&quot;.</p>

<pre>    do marc_each()
        unless marc_match(&quot;500e&quot;,skip)
            marc_map(&quot;500&quot;,note.$append)
        end
    end
</pre>
<p>The result will be:</p>

<pre>    note: [Test,Test3]
</pre> <h2>CONFIGURATION</h2> <h3>var</h3>
<p>Optional loop variable which contains a HASH containing MARC field information with the following fields:</p>

<pre>    tag        - The names of the MARC field
    ind1       - The value of the first indicator
    ind2       - The value of the second indicator
    subfields  - An array of subfield items. Each subfield item is a
                 hash of the subfield code and subfield value
</pre>
<p>Given the MARC field:</p>

<pre>    500[1, ] $aTest$bRest
</pre>
<p>the loop variable will contain:</p>

<pre>    tag: 500
    ind1: 1
    ind2: ' '
    subfields:
        - a : Test
        - b : Rest
</pre>
<p>The loop variables can be used to have extra control over the processing of the MARC fields.</p>

<pre>    do marc_each(var:this)
      # Set the indicator1 of all MARC 500 field to the value &quot;3&quot;
      if all_match(this.tag,500)
        set_field(tag.ind1,3)
        # Store the result in the MARC file
        marc_remove(500)
        marc_paste(this)
      end
    end
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>
