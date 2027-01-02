---
title: "Jifty::DBI(3)"
name: "jifty-dbi"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi/"
description: "Jifty::DBI – An object-relational persistence framework"
---

<p>Jifty::DBI – An object-relational persistence framework</p> <h2>DESCRIPTION</h2>
<p>Jifty::DBI deals with databases, so that you don't have to.</p>
<p>This module provides an object-oriented mechanism for retrieving and updating data in a DBI-accessible database.</p>
<p>This module is the direct descendant of DBIx::SearchBuilder. If you're familiar with SearchBuilder, Jifty::DBI should be quite familiar to you.</p> <h3>Purpose</h3>
<p>Jifty::DBI::Record abstracts the agony of writing the common and generally simple SQL statements needed to serialize and deserialize an object to the database. In a traditional system, you would define various methods on your object 'create', 'read', 'update', and 'delete' being the most common. In each method you would have a SQL statement like:</p>

<pre>  select * from table where value='blah';
</pre>
<p>If you wanted to control what data a user could modify, you would have to do some special magic to make accessors do the right thing. Etc. The problem with this approach is that in a majority of the cases, the SQL is incredibly simple and the code from one method/object to the next was basically the same.</p>
<p>&lt;trumpets&gt;</p>
<p>Enter, Jifty::DBI::Record.</p>
<p>With ::Record, you can in the simple case, remove all of that code and replace it by defining two methods and inheriting some code. It's pretty simple and incredibly powerful. For more complex cases, you can do more complicated things by overriding certain methods. Let's stick with the simple case for now.</p> <h3>An Annotated Example</h3>
<p>The example code below makes the following assumptions:</p>
<ul> <li>The database is 'postgres',</li> <li>The host is 'reason',</li> <li>The login name is 'mhat',</li> <li>The database is called 'example',</li> <li>The table is called 'simple',</li> <li>The table looks like so:  <pre>      id     integer     not NULL,   primary_key(id),
      foo    varchar(10),
      bar    varchar(10)
    </pre> </li>
</ul>
<p>First, let's define our record class in a new module named &quot;Simple.pm&quot;.</p>

<pre>  use warnings;
  use strict;
  package Simple;
  use Jifty::DBI::Schema;
  use Jifty::DBI::Record schema {
    column foo =&gt; type is 'text';
    column bar =&gt; type is 'text';
  };
  # your custom code goes here.
  1;
</pre>
<p>Like all perl modules, this needs to end with a true value.</p>
<p>Now, on to the code that will actually *do* something with this object. This code would be placed in your Perl script.</p>

<pre>  use Jifty::DBI::Handle;
  use Simple;
</pre>
<p>Use two packages, the first is where I get the DB handle from, the latter is the object I just created.</p>

<pre>  my $handle = Jifty::DBI::Handle-&gt;new();
  $handle-&gt;connect(
      driver   =&gt; 'Pg',
      database =&gt; 'test',
      host     =&gt; 'reason',
      user     =&gt; 'mhat',
      password =&gt; ''
  );
</pre>
<p>Creates a new Jifty::DBI::Handle, and then connects to the database using that handle. Pretty straight forward, the password '' is what I use when there is no password. I could probably leave it blank, but I find it to be more clear to define it.</p>

<pre> my $s = Simple-&gt;new( handle =&gt; $handle );
 $s-&gt;load_by_cols(id=&gt;1);
</pre>
<dl> 
<dt>load_by_cols</dt> 
<dd>Takes a hash of column =&gt; value pairs and returns the *first* to match. First is probably lossy across databases vendors.</dd> 
<dt>load_from_hash</dt> 
<dd>Populates this record with data from a Jifty::DBI::Collection. I'm currently assuming that Jifty::DBI is what we use in cases where we expect &gt; 1 record. More on this later.</dd>
</dl>
<p>Now that we have a populated object, we should do something with it! ::Record automagically generates accessors and mutators for us, so all we need to do is call the methods. accessors are named &quot;column&quot;(), and Mutators are named &quot;set_column&quot;($). On to the example, just appending this to the code from the last example.</p>

<pre> print &quot;ID  : &quot;, $s-&gt;id(),  &quot;\n&quot;;
 print &quot;Foo : &quot;, $s-&gt;foo(), &quot;\n&quot;;
 print &quot;Bar : &quot;, $s-&gt;bar(), &quot;\n&quot;;
</pre>
<p>That's all you have to to get the data, now to change the data!</p>

<pre> $s-&gt;set_bar('NewBar');
</pre>
<p>Pretty simple! That's really all there is to it. Set&lt;Field&gt;($) returns a boolean and a string describing the problem. Lets look at an example of what will happen if we try to set a 'Id' which we previously defined as read only.</p>

<pre> my ($res, $str) = $s-&gt;set_id('2');
 if (! $res) {
   ## Print the error!
   print &quot;$str\n&quot;;
 }
</pre>
<p>The output will be:</p>

<pre>  &gt;&gt; Immutable column
</pre>
<p>Currently Set&lt;Field&gt; updates the data in the database as soon as you call it. In the future I hope to extend ::Record to better support transactional operations, such that updates will only happen when &quot;you&quot; say so.</p>
<p>Finally, adding and removing records from the database. ::Record provides a Create method which simply takes a hash of key =&gt; value pairs. The keys exactly map to database columns.</p>

<pre> ## Get a new record object.
 $s1 = Simple-&gt;new( handle =&gt; $handle );
 my ($id, $status_msg) = $s1-&gt;create(id  =&gt; 4,
                   foo =&gt; 'Foooooo', 
                   bar =&gt; 'Barrrrr');
</pre>
<p>Poof! A new row in the database has been created! Now lets delete the object!</p>

<pre> my $s2 = Simple-&gt;new( handle =&gt; $handle );
 $s2-&gt;load_by_cols(id=&gt;4);
 $s2-&gt;delete();
</pre>
<p>And it's gone.</p>
<p>For simple use, that's more or less all there is to it. In the future, I hope to expand this how-to to discuss using container classes, overloading, and what ever else I think of.</p> <h2>LICENSE</h2>
<p>Jifty::DBI is Copyright 2005-2015 Best Practical Solutions, LLC. Jifty::DBI is distributed under the same terms as Perl itself.</p>
