---
title: "Catmandu::Fix::marc_paste(3)"
name: "catmandu-fix-marc_paste"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_paste/"
description: "Catmandu::Fix::marc_paste – paste a MARC structured field back into the MARC record"
---

<p>Catmandu::Fix::marc_paste – paste a MARC structured field back into the MARC record</p> <h2>SYNOPSIS</h2>
<pre><code>    # Copy and paste to the end of the record
    marc_copy(001, fixed001)
    set_fieldfixed001.$first.tag,002)
    marc_paste(fixed001)
    # Copy and paste in place (rename a field)
    do marc_each(var:this)
      if all_match(this.tag,001)
        # Change it
        set_field(this.tag,002)
        # Paste it back into the record
        marc_paste(this)
      end
    end</code></pre><h2>DESCRIPTION</h2>
<p>Paste a MARC stucture created by Catmandu::Fix::marc_struc back at the end of a MARC record.</p> <h2>METHODS</h2> <h3>marc_paste(JSON_PATH, [at: MARC_PATH , [equals: REGEX]])</h3>
<p>Paste a MARC struct PATH back in the MARC record. By default the MARC structure will be pasted at the end of the record. Optionally provide an &quot;at&quot; option to set the MARC field after which the structure needs to be pasted. Optionally provide a regex that should match the content of the &quot;at&quot; field.</p>
<p>The &quot;equals&quot; parameter requires an &quot;at&quot; parameter. When both are provided, then the value of JSON_PATH will only be pasted if the string value of the MARC_PATH in &quot;at&quot; matches the regular expression &quot;equals&quot;.</p>

<pre>    # Paste mycopy at the end of the record
    marc_paste(mycopy)
    # Paste mycopy after the last 300 field
    marc_paste(mycopy, at:300)
    # Paste mycopy after the last 300 field with indicator1 = 1
    marc_paste(mycopy, at:300[1])
    # Paste mycopy after the last 300 field which has an 'a' subfield
    marc_paste(mycopy, at:300a)
    # Paste mycopy after the last 300 field which has an 'a' subfield equal to 'ABC'
    marc_paste(mycopy, at:300a, equals:'^ABC$')
    # Paste mycopy after the last 300 field with all concatinated subfields equal to 'ABC'
    marc_paste(mycopy, at:300, equals:'^ABC$')
</pre> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_copy as =&gt; 'marc_copy';
    use Catmandu::Fix::marc_paste as =&gt; 'marc_paste';
    my $data = { record =&gt; ['650', ' ', 0, 'a', 'Perl'] };
    $data = marc_copy($data,'650','subject');
    $data = marc_paste($data,'subject');
</pre> <h2>SEE ALSO</h2>
<ul> <li>Catmandu::Fix::marc_copy</li> <li>Catmandu::Fix::marc_cut</li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
