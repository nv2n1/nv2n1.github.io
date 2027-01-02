---
title: "Tangram::Intro(3)"
name: "tangram-intro"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-intro/"
description: "Tangram::Intro – an introduction to Tangram"
---

<p>Tangram::Intro – an introduction to Tangram</p> <h2>SYNOPSIS</h2>
<pre><code> # http://www.faqs.org/rfcs/rfc2324.html
 perl -MNet::HTCPCP -le 'Net::HTCPCP-&gt;new("BREW")-&gt;send'
 perldoc Tangram::Intro</code></pre><h2>YIN AND YANG OF OBJECT PERSISTENCE</h2>
<p>There are yin and yang approaches to object persistence. Are you a yin programmer or a yang programmer?</p>
<dl> 
<dt><b>yin</b></dt> 
<dd>(without, empty) - &quot;I just want to store my objects&quot;</dd> 
<dt><b>yang</b></dt> 
<dd>(with, full) - &quot;I want my database to represent my object structure&quot;</dd>
</dl>
<p>Please skip to the introduction that suits you.</p> <h3>YIN OBJECT PERSISTENCE (A LA PIXIE)</h3>
<p>One yin approach is to have a single table of objects -</p>

<pre>  +----+------------------+
  | ID | DATA             |
  +----+------------------+
</pre>
<p>This is the raw technique used by modules like MLDBM. Stick objects in, get a tag (or, insert with a tag), and later present that tag to get the objects out.</p>
<p>Modules like Pixie extend this concept, to allow you to have objects that are <i>persistent</i> (ie, have been stored and could be retrieved again by ID or name), inside other structures that are also persistent. This is achieved without storing the same structure twice, without having to fetch all objects that are in a single persistent structure, and without requiring that the objects being stored even know that they are being stored.</p>
<p>Fantastic. This method is fine for any application that doesn't mind single threading data manipulation on objects.</p>
<p>Enough banter, let's see some code; here's a project schema:</p>

<pre> package MyProject::Tangram;
 use Heritable::Types;
 use Tangram::Core;
 use Tangram::Type::Dump::Any;
 our $schema =
     Tangram::Schema-&gt;new
         ( { classes =&gt;
              [ HASH =&gt; {
                    fields =&gt; {
                        idbif =&gt; # poof!
                           undef
                    },
                },
              ],
           } );
  sub db { Tangram::Storage-&gt;new($schema, @_) }
</pre>
<p>This defines a sort of &quot;store anything&quot; schema. You could deploy your database like this:</p>

<pre> my $dbh = DBI-&gt;connect
      (&quot;dbi:mysql:tangram&quot;, &quot;user&quot;, &quot;pass&quot;);
 Tangram::Relational-&gt;deploy ( $MyProject::Tangram::schema,
                               $dbh );
</pre>
<p>And then shove objects in and out like this:</p>

<pre>  use MyProject::Tangram;
  my $storage = MyProject::Tangram::db
      (&quot;dbi:mysql:tangram&quot;, &quot;user&quot;, &quot;pass&quot;);
  my $object = bless { first_name =&gt; &quot;Homer&quot;,
                       last_lame =&gt; &quot;Simpson&quot;,
                      }, &quot;NaturalPerson&quot;;
  my $oid = $storage-&gt;insert($object);
  my $homer = $storage-&gt;load($oid);
</pre>
<p>If this Pixie-like functionality is all you're after, then you can stop there, and isn't much slower than Pixie. You also get the choice of whether you want to freeze data structures in your database via &quot;Data::Dumper&quot;, &quot;Storable&quot; or &quot;YAML&quot;.</p> <h3>YANG OBJECT PERSISTENCE</h3>
<p>If you wish to enable concurrency without paying a large performance penalty for most standard types of data access, then you may need to extract single parts of your objects into columns. That way, you can make the most use of your database's (hopefully) highly tuned and refined ability to cache and manipulate data indices.</p>
<p>In that case, you may choose to start with mapping all of your object's properties to database columns (as was the only option before Tangram 2.08):</p>

<pre> package MyProject::Tangram;
 use Tangram::Core;
 our $schema =
     Tangram::Schema-&gt;new
         ( { classes =&gt;
              [ NaturalPerson =&gt; {
                    fields =&gt; {
                        string =&gt; {
                        },
                        integer =&gt; {
                                    }
                    },
                },
              ],
           } );
  sub db { Tangram::Storage-&gt;new($schema, @_) }
</pre>
<p>Tangram has been transaction-savvy since version 1. So long as you are careful to flush Tangram's object cache, before you start doing selects that lock rows for update, then you can easily write transaction protected programs.</p> <h2>FURTHER READING</h2>
<p>The original Tangram::Tour is still worth reading - but bear in mind the above - Tangram can map schemas richly or simply, and the choice is up to you. See also Tangram::Sucks for the things which need to be improved.</p>
