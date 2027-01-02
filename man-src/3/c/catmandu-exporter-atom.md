---
title: "Catmandu::Exporter::Atom(3)"
name: "catmandu-exporter-atom"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-atom/"
description: "Catmandu::Exporter::Atom – an Atom exporter"
---

<p>Catmandu::Exporter::Atom – an Atom exporter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Exporter::Atom;
    my $blog_args = {
     id =&gt; "urn:uuid:60a76c80-d399-11d9-b91C-0003939e0af6" ,
     title =&gt; "My Blog" , 
     subtitle =&gt; "testing 1.2.3" ,
     icon =&gt; "http://icons.org/test.jpg" ,
     generator =&gt; "Catmandu::Exporter::Atom" ,
     rights =&gt; "Beer license",
     link =&gt; [
                {
         'type' =&gt; 'text/html' ,
         'rel'  =&gt; 'alternate' ,
         'href' =&gt; 'http://www.example.com' ,
                 } 
     ],
     author =&gt; [ 
               {
         'name' =&gt; 'Daffy' ,
         'email' =&gt; 'duck@toons.be' ,
               }
     ] ,
     contributor =&gt; [
                {
          'name'  =&gt; 'Bugs' ,
          'email' =&gt; 'bunny@toons.be'
                }
     ],
     ns =&gt; {
         'dc' =&gt; 'http://purl.org/dc/elements/1.1/',
     },
     'dc:source' =&gt; 'test',
    };
    
    my $exporter = Catmandu::Exporter::Atom-&gt;new(%$blog_args);
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    
    $exporter-&gt;add({
     'title'    =&gt; 'My Little Pony' ,
     'subtitle' =&gt; 'Data testing for you and me' ,
     'content'  =&gt; "sdsadas" ,
     'summary'  =&gt; 'Brol 123' ,
     'id'       =&gt; '1291821827128172817' ,
     'author' =&gt; {
        'name' =&gt; 'John Doe' ,
        'email' =&gt; 'john@farwaway.org' ,
     } ,
     'contributor' =&gt; {
        'name' =&gt; 'Rabbit, R' ,
        'email' =&gt; 'r.rabbit@farwaway.org' ,
        'homepage' =&gt; 'http://faraway.org/~rabbit' ,
     } ,
     'link' =&gt; [
               {
        'type' =&gt; 'text/html' ,
        'rel'  =&gt; 'alternate' ,
        'href' =&gt; 'http://www.example.com' ,
        'title' =&gt; 'Test test' ,
        'length' =&gt; '1231' ,
        'hreflang' =&gt; 'eng' ,
                } ,
               {
        'type' =&gt; 'text/html' ,
        'rel'  =&gt; 'alternate' ,
        'href' =&gt; 'http://www.example2.com' ,
                }
     ] ,
     'category' =&gt; [
                {
        'scheme' =&gt; 'http://localhost:8080/roller/adminblog' ,
        'term' =&gt; 'Music',
                }
     ] ,
     'rights' =&gt; 'Yadadada',
     'dc:subject' =&gt; 'Toyz',
    });
    printf "exported %d objects\n" , $exporter-&gt;count;</code></pre><h3>Add one object</h3><pre><code>    use Catmandu::Exporter::Atom;
    my $exporter = Catmandu::Exporter::Atom-&gt;new();
    print $exporter-&gt;add($hashref);</code></pre><h3>Add many objects to exporter</h3><pre><code>    use Catmandu::Exporter::Atom;
    my $exporter = Catmandu::Exporter::Atom-&gt;new();
    print $exporter-&gt;add_many($arrayref);</code></pre><h3>Add many objects from an iterator</h3><pre><code>    use Catmandu::Exporter::Atom;
    my $exporter = Catmandu::Exporter::Atom-&gt;new();
    my $iterator = Catmandu::Importer::
    print</code></pre><h3>Fix your data while exporting the data</h3><pre><code>    use Catmandu::Exporter::Atom;
    my $exporter = Catmandu::Exporter::Atom-&gt;new(fix =&gt; 'fix.txt');
    # where fix.txt looks for example:
    # add_field()
    # delete
    # mv
    print $exporter-&gt;add($data);</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Exporter</p>
