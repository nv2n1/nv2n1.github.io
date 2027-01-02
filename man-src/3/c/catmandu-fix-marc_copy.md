---
title: "Catmandu::Fix::marc_copy(3)"
name: "catmandu-fix-marc_copy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_copy/"
description: "Catmandu::Fix::marc_copy – copy marc data in a structured way to a new field"
---

<p>Catmandu::Fix::marc_copy – copy marc data in a structured way to a new field</p> <h2>SYNOPSIS</h2>
<pre><code>    # Cut the 001 field out of the MARC record into the fixed001
    marc_copy(001, fixed001)
    # Cut all 650 fields out of the MARC record into the subjects array
    marc_copy(650, subjects)</code></pre><h2>DESCRIPTION</h2>
<p>Copy MARC data referred by MARC_TAG in a structured way to JSON path.</p>
<p>In contrast to Catmandu::Fix::marc_map and Catmandu::Fix::marc_spec marc_copy will not only copy data content (values) but also all data elements like tag, indicators and subfield codes into a nested data structure.</p> <h2>METHODS</h2> <h3>marc_copy(MARC_PATH, JSON_PATH, [equals: REGEX])</h3>
<p>Copy this MARC fields referred by a MARC_PATH to a JSON_PATH. When an &quot;equals&quot; value has been provided, then only the MARC_PATHs with a value equal to &quot;equals&quot; will be copied to JSON_PATH. When the MARC_PATH points to a subfield, then the subfield value need to match &quot;equals&quot;. When the MARC_PATH points multiple subfields, then a concatinated string value needs to match &quot;equals&quot;:</p>

<pre>    Data:
    100 $aMy$bField.
    # copy only the 100 fields which have a $a subfield
    marc_copy(100a,tmp)
    # copy only the 100 fields with have a $a subfield matching 'My'
    marc_copy(100a,tmp,equals:&quot;My&quot;)
    # copy only the 100 fields with have a concatinated string value 'MyField.'
    # (equals is an regex, the period &quot;.&quot; needs to be escaped &quot;\.&quot;)
    marc_copy(100,tmp,equals:&quot;MyField\.&quot;)
    # copy only the 100 fields which have a &quot;.&quot; at the end
    marc_copy(100,tmp,equals:&quot;\.$&quot;)
</pre>
<p>More examples:</p>

<pre>    # Copy all the 300 fields
    marc_copy(300,tmp)
    # Copy all the 300 fields with indicator 1 = 1
    marc_copy(300[1],tmp)
    # Copy all the 300 fields which have subfield c
    marc_copy(300c,tmp)
    # Copy all the 300 fields which have subfield c equal to 'ABC'
    marc_copy(300c,tmp,equals:&quot;^ABC&quot;)
    The JSON_PATH C&lt;tmp&gt; will contain an array with one item per field that was copied.
    Each item is a hash containing the following fields:
      tmp.*.tag        - The names of the MARC field
      tmp.*.ind1       - The value of the first indicator
      tmp.*.ind2       - The value of the second indicator
      tmp.*.subfields  - An array of subfield items. Each subfield item is a
                         hash of the subfield code and subfield value
    E.g.
        tmp:
        - tag: '300'
          ind1: ' '
          ind2: ' '
          subfields:
          - a: 'blabla:'
          - v: 'test123'
          - c: 'ok123'
    These JSON paths can be used like:
        # Set the first indicator of all 300 fields
        do marc_each(var:this)
          if all_match(this.tag,300)
            # Set the first indicator to 1
            set_field(this.ind1,1)
            marc_paste(this)
          end
        end
        # Capitalize all the v subfields of 300
        do marc_each(var:this)
            if all_match(this.tag,300)
             do list(path:this.subfields, var:loop)
                if (exists(loop.v))
                    upcase(loop.v)
                end
             end
             marc_paste(this)
          end
        end
</pre> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_copy as =&gt; 'marc_copy';
    my $data = { record =&gt; ['650', ' ', 0, 'a', 'Perl'] };
    $data = marc_copy($data,'650','subject');
    print $data-&gt;{subject}-&gt;[0]-&gt;{tag} , &quot;\n&quot;; # '650'
    print $data-&gt;{subject}-&gt;[0]-&gt;{ind1} , &quot;\n&quot;; # ' '
    print $data-&gt;{subject}-&gt;[0]-&gt;{ind2} , &quot;\n&quot;; # 0
    print $data-&gt;{subject}-&gt;[0]-&gt;{subfields}-&gt;[0]-&gt;{a} , &quot;\n&quot;; # 'Perl'
</pre> <h2>SEE ALSO</h2>
<ul> <li>Catmandu::Fix::marc_cut</li> <li>Catmandu::Fix::marc_paste</li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
