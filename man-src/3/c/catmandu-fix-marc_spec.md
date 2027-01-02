---
title: "Catmandu::Fix::marc_spec(3)"
name: "catmandu-fix-marc_spec"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_spec/"
description: "Catmandu::Fix::marc_spec – reference MARC values via MARCspec - A common MARC record path language <http://marcspec.github.io/MARCspec/>"
---

<p>Catmandu::Fix::marc_spec – reference MARC values via MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt;</p> <h2>SYNOPSIS</h2>
<p>In a fix file e.g. 'my.fix':</p><pre><code>    # Assign value of MARC leader to my.ldr.all
    marc_spec('LDR', my.ldr.all)
    # Assign values of all subfields of field 245 as a joined string
    marc_spec('245', my.title.all)
    # If field 245 exists, set string 'the title' as the value of my.title.default
    marc_spec('245', my.title.default, value:'the title')
    # Assign values of all subfields of every field 650 to my.subjects.all
    # as a joined string
    marc_spec('650', my.subjects.all)
    # Same as above with joining characters '###'
    marc_spec('650', my.subjects.all, join:'###')
    # Same as above but added as an element to the array my.append.subjects
    marc_spec('650', my.append.subjects.$append, join:'###')
    # Every value of a subfield will be an array element
    marc_spec('650', my.split.subjects, split:1)
    # Assign values of all subfields of all fields having indicator 1 = 1
    # and indicator 2 = 0 to the my.fields.indicators10 array.
    marc_spec('...{^1=\1}{^2=\0}', my.fields.indicators10.$append)
    # Assign first four characters of leader to my.firstcharpos.ldr
    marc_spec('LDR/0-3', my.firstcharpos.ldr)
    # Assign last four characters of leader to my.lastcharpos.ldr
    marc_spec('LDR/#-3', my.lastcharpos.ldr)
    # Assign value of subfield a of field 245 to my.title.proper
    marc_spec('245$a', my.title.proper)
    # Assign first two characters of subfield a of field 245 to my.title.proper
    marc_spec('245$a/0-1', my.title.charpos)
    # Assign all subfields of second field 650 to my.second.subject
    marc_spec('650[1]', my.second.subject)
    # Assign values of all subfields of last field 650 to my.last.subject
    marc_spec('650[#]', my.last.subject)
    # Assign an array of values of all subfields of the first two fields 650
    # to my.two.split.subjects
    marc_spec('650[0-1]', my.two.split.subjects, split:1)
    # Assign a joined string of values of all subfields of the last two fields 650
    # to my.two.join.subjects
    marc_spec('650[#-1]', my.two.join.subjects, join:'###')
    # Assign value of first subfield a of all fields 020 to my.isbn.number
    marc_spec('020$a[0]', my.isbn.number)
    # Assign value of first subfield q of first field 020 to my.isbn.qual.one
    marc_spec('020[0]$q[0]', my.isbn.qual.none)
    # Assign values of subfield q and a in the order stated as an array
    # to  my.isbns.pluck.all
    # without option 'pluck:1' the elments will be in 'natural' order
    # see example below
    marc_spec('020$q$a', my.isbns.pluck.all, split:1, pluck:1)
    # Assign value of last subfield q and second subfield a
    # in 'natural' order of last field 020 as an array to my.isbn.qual.other
    marc_spec('020[#]$q[#]$a[1]', my.isbn.qual.other, split:1)
    # Assign first five characters of value of last subfield q and last character
    # of value of second subfield a in 'natural' order of all fields 020
    # as an array to  my.isbn.qual.substring.other
    marc_spec('020$q[#]/0-4$a[1]/#', my.isbn.qual.substring.other, split:1)
    # Assign values of of all other subfields than a of field 020
    # to my.isbn.other.subfields
    marc_spec('020$a', my.isbn.other.subfields, invert:1)
    # Assign value of subfield a of field 245 only, if subfield a of field 246
    # with value 1 for indicator1 exists
    marc_spec('245$a{246^1=\1}', my.var.title)</code></pre><p>And then on command line:</p><pre><code>    catmandu convert MARC to YAML --fix my.fix &lt; perl_books.mrc</code></pre><p>See Catmandu Importers &lt;http://librecat.org/Catmandu/#importers&gt; and Catmandu Fixes &lt;http://librecat.org/Catmandu/#fixes&gt; for a deeper understanding of how Catmandu &lt;http://librecat.org/&gt; works.</p><h2>DESCRIPTION</h2>
<p>Catmandu::Fix::marc_spec is a fix for the famous Catmandu Framework.</p>
<p>For the most part it behaves like Catmandu::Fix::marc_map , but has a more fine grained method to reference MARC data content.</p>
<p>See MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt; for documentation on the path syntax.</p> <h2>METHODS</h2> <h3>marc_spec(MARCspec, JSON_PATH, OPT:VAL, OPT2:VAL,...)</h3>
<p>First parameter must be a string, following the syntax of MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt;. Do always use single quotes with this first parameter.</p>
<p>Second parameter is a string describing the variable or the variable path to assign referenced values to (see Catmandu Paths &lt;http://librecat.org/Catmandu/#paths&gt;).</p>
<p>You may use one of $first, $last, $prepend or $append to add referenced data values to a specific position of an array (see Catmandu Wildcards &lt;http://librecat.org/Catmandu/#wildcards&gt; and mapping rules at &lt;https://github.com/LibreCat/Catmandu-MARC/wiki/Mapping-rules&gt;).</p>

<pre>    # INPUT
    [245,1,0,&quot;a&quot;,&quot;Cross-platform Perl /&quot;,&quot;c&quot;,&quot;Eric F. Johnson.&quot;]
    # CALL
    marc_spec('245', my.title.$append)
    # OUTPUT
    {
      my {
        title [
            [0] &quot;Cross-platform Perl /Eric F. Johnson.&quot;
        ]
      }
    }
</pre>
<p>Third and every other parameters are optional and must be in the form of key:value (see &quot;OPTIONS&quot; for a deeper understanding of options).</p> <h2>OPTIONS</h2> <h3>split: 0|1</h3>
<p>If split is set to 1, every fixed fields value or every subfield will be an array element.</p>

<pre>    # INPUT
    [650,&quot; &quot;,0,&quot;a&quot;,&quot;Perl (Computer program language)&quot;],
    [650,&quot; &quot;,0,&quot;a&quot;,&quot;Web servers.&quot;]
    # CALL
    marc_spec('650', my.subjects, split:1)
    # OUTPUT
    {
      my {
        subjects [
            [0] &quot;Perl (Computer program language)&quot;,
            [1] &quot;Web servers.&quot;
        ]
      }
    }
</pre>
<p>See split mapping rules at &lt;https://github.com/LibreCat/Catmandu-MARC/wiki/Mapping-rules&gt;.</p> <h3>nested_arrays: 0|1</h3>
<p>Using the nested_array option the output will be an array of array of strings (one array item for each matched field, one array of strings for each matched subfield).</p>

<pre>    # INPUT
    [650,&quot; &quot;,0,&quot;a&quot;,&quot;Perl (Computer program language)&quot;],
    [650,&quot; &quot;,0,&quot;a&quot;,&quot;Web servers.&quot;]
    # CALL
    marc_spec('650', my.subjects, nested_arrays:1)
    # OUTPUT
    {
      my {
        subjects [
            [0] [
                [0] &quot;Perl (Computer program language)&quot;
            ]
            [1] [
                [0] &quot;Web servers.&quot;
            ]
        ]
      }
    }
</pre>
<p>See nested_array mapping rules at &lt;https://github.com/LibreCat/Catmandu-MARC/wiki/Mapping-rules&gt;.</p> <h3>join: Str</h3>
<p>If set, value of join will be used to join the referenced data content. This will only have an effect if option split is undefined (not set or set to 0).</p>

<pre>    # INPUT
    [650,&quot; &quot;,0,&quot;a&quot;,&quot;Perl (Computer program language)&quot;],
    [650,&quot; &quot;,0,&quot;a&quot;,&quot;Web servers.&quot;]
    # CALL
    marc_spec('650', my.subjects, join:'###')
    # OUTPUT
    {
      my {
        subjects &quot;Perl (Computer program language)###Web servers.&quot;
      }
    }
</pre> <h3>pluck: 0|1</h3>
<p>This has only an effect on subfield values. By default subfield reference happens in 'natural' order (first number 0 to 9 and then letters a to z).</p>

<pre>    # INPUT
    [&quot;020&quot;,&quot; &quot;, &quot; &quot;,&quot;a&quot;,&quot;0491001304&quot;,&quot;q&quot;,&quot;black leather&quot;]
    # CALL
    marc_spec('020$q$a', my.isbn, split:1)
    # OUTPUT
    {
      my {
        isbn [
            [0] 0491001304,
            [1] &quot;black leather&quot;
        ]
      }
    }
</pre>
<p>If pluck is set to 1, values will be referenced by the order stated in the MARCspec.</p>

<pre>    # INPUT
    [&quot;020&quot;,&quot; &quot;, &quot; &quot;,&quot;a&quot;,&quot;0491001304&quot;,&quot;q&quot;,&quot;black leather&quot;]
    # CALL
    marc_spec('020$q$a', my.plucked.isbn, split:1, pluck:1)
    # OUTPUT
    {
      my {
        isbn [
            [0] &quot;black leather&quot;,
            [1] 0491001304
        ]
      }
    }
</pre> <h3>value: Str</h3>
<p>If set to a value, this value will be assigned to $var if MARCspec references data content (if the field or subfield exists).</p>
<p>In case two or more subfields are referenced, the value will be assigned to $var if at least one of them exists:</p>

<pre>    # INPUT
    [&quot;020&quot;,&quot; &quot;, &quot; &quot;,&quot;a&quot;,&quot;0491001304&quot;]
    # CALL
    marc_spec('020$a$q', my.isbn, value:'one subfield exists')
    # OUTPUT
    {
      my {
        isbn &quot;one subfield exists&quot;
      }
    }
</pre> <h3>invert: 0|1</h3>
<p>This has only an effect on subfields (values). If set to 1 it will invert the last pattern for every subfield. E.g.</p>

<pre>   # references all subfields but not subfield a and q
   marc_spec('020$a$q' my.other.subfields, invert:1)
   # references all subfields but not subfield a and not the last repetition
   # of subfield q
   marc_spec('020$a$q[#]' my.other.subfields, invert:1)
   # references all but not the last two characters of first subfield a
   marc_spec('020$a[0]/#-1' my.other.subfields, invert:1)
</pre>
<p>Invert will not work with subspecs.</p> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_spec as =&gt; 'marc_spec';
    my $data = { record =&gt; [...] };
    $data = marc_spec($data,'245$a','title');
    print $data-&gt;{title} , &quot;\n&quot;;
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix Catmandu::Fix::marc_map</p> <h2>AUTHOR</h2>
<p>Carsten Klee &lt;klee@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Johann Rolschewski, &quot;&lt;jorol at cpan&gt;&quot;,</li> <li>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;,</li> <li>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt;</li> <li>Catmandu &lt;http://librecat.org/&gt;</li> <li>Catmandu Importers &lt;http://librecat.org/Catmandu/#importers&gt;</li> <li>Catmandu Importers &lt;http://librecat.org/Catmandu/#importers&gt;</li> <li>Catmandu Fixes &lt;http://librecat.org/Catmandu/#fixes&gt;</li> <li>Catmandu::MARC::Fix::marc_map</li> <li>Catmandu Paths &lt;http://librecat.org/Catmandu/#paths&gt;</li> <li>Catmandu Wildcards &lt;http://librecat.org/Catmandu/#wildcards&gt;</li> <li>MARC::Spec</li> <li>Catmandu::Fix</li> <li>Catmandu::MARC</li>
</ul>
