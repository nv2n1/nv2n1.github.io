---
title: "Catmandu::Exporter::Template(3)"
name: "catmandu-exporter-template"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-template/"
description: "Catmandu::Exporter::Template – a TT2 Template exporter in Catmandu style"
---

<p>Catmandu::Exporter::Template – a TT2 Template exporter in Catmandu style</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    echo '{"colors":["red","green","blue"]}' | 
        catmandu convert JSON to Template --template `pwd`/xml.tt
    where xml.tt like:
    &lt;colors&gt;
    [% FOREACH c IN colors %]
       &lt;color&gt;[% c %]&lt;/color&gt;
    [% END %]
    &lt;/colors&gt;
    # From perl
    use Catmandu::Exporter::Template;
    my $exporter = Catmandu::Exporter::Template-&gt;new(
                fix =&gt; 'myfix.txt'
                xml =&gt; 1,
                template_before =&gt; '&lt;path&gt;/header.xml' ,
                template =&gt; '&lt;path&gt;/record.xml' ,
                template_after =&gt; '&lt;path&gt;/footer.xml' ,
           );
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    $exporter-&gt;commit; # trigger the template_after
    printf "exported %d objects\n" , $exporter-&gt;count;</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Exporter can be used to export records using Template Toolkit. If you are new to Catmandu see Catmandu::Tutorial.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>template</dt> 
<dd>Required. Must contain path to the template.</dd> 
<dt>xml</dt> 
<dd>Optional. Value: 0 or 1. Prepends xml header to the template.</dd> 
<dt>template_before</dt> 
<dd>Optional. Prepend output to the export.</dd> 
<dt>template_after</dt> 
<dd>Optional. Append output to the export.</dd> 
<dt>fix</dt> 
<dd>Optional. Apply Catmandu fixes while exporting.</dd> 
<dt>[Template Toolkit configuration options]</dt> 
<dd>You can also pass all Template Toolkit configuration options.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter, Template</p>
