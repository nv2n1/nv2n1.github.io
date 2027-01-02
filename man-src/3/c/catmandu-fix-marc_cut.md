---
title: "Catmandu::Fix::marc_cut(3)"
name: "catmandu-fix-marc_cut"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_cut/"
description: "Catmandu::Fix::marc_cut – cut marc data in a structured way to a new field"
---

<p>Catmandu::Fix::marc_cut – cut marc data in a structured way to a new field</p> <h2>SYNOPSIS</h2>
<pre><code>    # Cut the 001 field out of the MARC record into the fixed001
    marc_cut(001, fixed001)
    # Cut all 650 fields out of the MARC record into the subjects array
    marc_cut(650, subjects)</code></pre><h2>DESCRIPTION</h2>
<p>This Fix work like Catmandu::Fix::marc_copy except it will also remove all mathincg fields from the MARC record</p> <h2>METHODS</h2> <h3>marc_cut(MARC_PATH, JSON_PATH, [equals: REGEX])</h3>
<p>Cut this MARC fields referred by a MARC_PATH to a JSON_PATH. hen an &quot;equals&quot; value has been provided, then only the MARC_PATHs with a value equal to &quot;equals&quot; will be cut to JSON_PATH. When the MARC_PATH points to a subfield, then the subfield value need to match &quot;equals&quot;. When the MARC_PATH points multiple subfields, then a concatinated string value needs to match &quot;equals&quot;:</p>

<pre>    Data:
    100 $aMy$bField.
    # cut only the 100 fields which have a $a subfield
    marc_cut(100a,tmp)
    # cut only the 100 fields with have a $a subfield matching 'My'
    marc_cut(100a,tmp,equals:&quot;My&quot;)
    # cut only the 100 fields with have a concatinated string value 'MyField.'
    # (equals is an regex, the period &quot;.&quot; needs to be escaped &quot;\.&quot;)
    marc_cut(100,tmp,equals:&quot;MyField\.&quot;)
    # cut only the 100 fields which have a &quot;.&quot; at the end
    marc_cut(100,tmp,equals:&quot;\.$&quot;)
</pre>
<p>More examples:</p>

<pre>    # Cut all the 300 fields
    marc_cut(300,tmp)
    # Cut all the 300 fields with indicator 1 = 1
    marc_cut(300[1],tmp)
    # Cut all the 300 fields which have subfield c
    marc_cut(300c,tmp)
    # Cut all the 300 fields which have subfield c equal to 'ABC'
    marc_cut(300c,tmp,equals:&quot;^ABC&quot;)
</pre>
<p>The JSON_PATH &quot;tmp&quot; will contain an array with one item per field that was cut. Each item is a hash containing the following fields:</p>

<pre>  tmp.*.tag        - The names of the MARC field
  tmp.*.ind1       - The value of the first indicator
  tmp.*.ind2       - The value of the second indicator
  tmp.*.subfields  - An array of subfield items. Each subfield item is a
                     hash of the subfield code and subfield value
</pre>
<p>E.g.</p>

<pre>    tmp:
    - tag: '300'
      ind1: ' '
      ind2: ' '
      subfields:
      - a: 'blabla:'
      - v: 'test123'
      - c: 'ok123'
</pre>
<p>These JSON paths can be used like:</p>

<pre>    # Set the first indicator of all 300 fields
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

<pre>    use Catmandu::Fix::marc_copy as =&gt; 'marc_cut';
    my $data = { record =&gt; ['650', ' ', 0, 'a', 'Perl'] };
    $data = marc_cut($data,'650','subject');
    print $data-&gt;{subject}-&gt;[0]-&gt;{tag} , &quot;\n&quot;; # '650'
    print $data-&gt;{subject}-&gt;[0]-&gt;{ind1} , &quot;\n&quot;; # ' '
    print $data-&gt;{subject}-&gt;[0]-&gt;{ind2} , &quot;\n&quot;; # 0
    print $data-&gt;{subject}-&gt;[0]-&gt;{subfields}-&gt;[0]-&gt;{a} , &quot;\n&quot;; # 'Perl'
</pre> <h2>SEE ALSO</h2>
<ul> <li>Catmandu::Fix::marc_copy</li> <li>Catmandu::Fix::marc_paste</li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
