---
title: "Tangram::Type::Dump::Any(3)"
name: "tangram-type-dump-any"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-dump-any/"
description: "Tangram::Type::Dump::Any – Intuitive DataBase InterFace"
---

<p>Tangram::Type::Dump::Any – Intuitive DataBase InterFace</p> <h2>SYNOPSIS</h2>
<pre><code>  # ... in a nearby Tangram::Schema structure ...
  SomeClass =&gt;
    { fields =&gt;
      { idbif =&gt; {
            -options =&gt; { dumper =&gt; 'Data::Dumper',
                        },
            some_field =&gt; undef,
            some_property =&gt; undef,
            some_attribute =&gt; undef,
            each_one =&gt; undef,
            gets =&gt; undef,
            saved =&gt; undef,
        },
        string =&gt; {
            cheese =&gt; undef,
        },
      },
    };</code></pre><h2>DESCRIPTION</h2>
<p>The <b>idbif</b> mapping type collates multiple data members into a single <b>perl_dump</b> (see Tangram::Type::Dump::Perl), <b>storable</b> (see Tangram::Type::Dump::Storable) or <b>yaml</b> (see Tangram::Type::Dump::YAML) column.</p>
<p>For instance, with the schema definition in the example, all the columns in the example would be serialised via Data::Dumper.</p>
<p>If you stored an object like this:</p>

<pre>  $cheese = bless { cheese   =&gt; &quot;gouda&quot;,
                    gets     =&gt; 6,
                    each_one =&gt; 9 }, &quot;SomeClass&quot;;
</pre>
<p>You would see something in your database similar to:</p>

<pre>  /^'--v------v--------v----------------------------'^\
  | id | type | cheese | idbif                        |
  &gt;----o------o--------o------------------------------&lt;
  |  1 |   42 |  gouda | { gets =&gt; 6, each_one =&gt; 9 } |
  \_,--^------^--------^----------------------------._/
</pre>
<p>(note: the actual output from your SQL Database client may differ from the above)</p>
<p>So, if you're the sort of person who likes to set their attributes with accessors, but doesn't like the overhead this places on the RDBMS... then this may help. Note: the real benefits of this mapping type are for when you're storing more complex data structures than &quot;6&quot; and &quot;9&quot; :-).</p>
<p>You may prefer to use the default dumping type, which is <b>storable</b>.</p> <h3>LINKS TO OTHER OBJECTS</h3>
<p>If Tangram encounters another object which <b>is already in storage</b> (ie, has been inserted via &quot;$storage-&gt;insert($foo)&quot;), then it will store a &quot;Memento&quot;. This memento includes the object ID, which is sensitive to schema changes (the ordering of classes in the schema).</p>
<p>If the class implements a &quot;px_freeze&quot; and &quot;px_thaw&quot; function, then there will be a &quot;Memento&quot; that includes the class name of the object, and the data that was returned by the class' &quot;px_freeze&quot; method. To be reconstituted, it is called as:</p>

<pre>  SomeClass-&gt;px_thaw(@data)
</pre>
<p>See Tangram::Type::Dump for more details on the complicity API.</p>
<p>Please set RETVAL to be the thawed object. (that is, return a single scalar).</p> <h3>BUT, I REALLY, REALLY HATE SCHEMAS!</h3>
<p>However, maybe you are one of those folk who don't like to declare their attributes, instead peppering hashes willy nilly, then there is another option.</p>
<p>Instead of explicitly listing the fields you want, if you don't specify any fields at all, then it means save ALL remaining fields into the column. For convenience, &quot;-poof&quot; is provided as a synonym for &quot;-options&quot;, so you can write:</p>

<pre>    { fields =&gt;
      { idbif =&gt; { -poof =&gt; # There goes another one!
                   {
                   },
                 }
      },
    }
</pre>
<p>[ You see, Tangram::Type::Dump::Any isn't actually an intuitive DB interface. No, an intuitive DB interface is a user interface component, and that title is reserved for Visual Tangram. VT expects to pick up the title with any luck by the end of the 21st century^W RSN!</p>
<p>I Don't Believe In Fairies is actually what it stands for. It's a completely arbitrary name; chosen for no reason at all, and certainly not anything to do with Pixie. ]</p>
