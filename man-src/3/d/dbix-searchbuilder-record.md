---
title: "DBIx::SearchBuilder::Record(3)"
name: "dbix-searchbuilder-record"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-record/"
description: "DBIx::SearchBuilder::Record – Superclass for records loaded by SearchBuilder"
---

<p>DBIx::SearchBuilder::Record – Superclass for records loaded by SearchBuilder</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyRecord;
  use base qw/DBIx::SearchBuilder::Record/;
  sub _Init {
      my $self       = shift;
      my $DBIxHandle = shift;  # A DBIx::SearchBuilder::Handle::foo object for your database
      $self-&gt;_Handle($DBIxHandle);
      $self-&gt;Table("Users");
  }
  # Tell Record what the primary keys are
  sub _PrimaryKeys {
      return ['id'];
  }
  # Preferred and most efficient way to specify fields attributes in a derived
  # class, used by the autoloader to construct Attrib and SetAttrib methods.
  # read: calling $Object-&gt;Foo will return the value of this record's Foo column
  # write: calling $Object-&gt;SetFoo with a single value will set Foo's value in
  #        both the loaded object and the database
  sub _ClassAccessible {
      {
          Tofu =&gt; { 'read' =&gt; 1, 'write' =&gt; 1 },
          Maz  =&gt; { 'auto' =&gt; 1, },
          Roo =&gt; { 'read' =&gt; 1, 'auto' =&gt; 1, 'public' =&gt; 1, },
      };
  }
  # A subroutine to check a user's password without returning the current value
  # For security purposes, we didn't expose the Password method above
  sub IsPassword {
      my $self = shift;
      my $try  = shift;
      # note two __s in __Value.  Subclasses may muck with _Value, but
      # they should never touch __Value
      if ( $try eq $self-&gt;__Value('Password') ) {
          return (1);
      }
      else {
          return (undef);
      }
  }
  # Override DBIx::SearchBuilder::Create to do some checking on create
  sub Create {
      my $self   = shift;
      my %fields = (
          UserId   =&gt; undef,
          Password =&gt; 'default',    #Set a default password
          @_
      );
      # Make sure a userid is specified
      unless ( $fields{'UserId'} ) {
          die "No userid specified.";
      }
      # Get DBIx::SearchBuilder::Record-&gt;Create to do the real work
      return (
          $self-&gt;SUPER::Create(
              UserId   =&gt; $fields{'UserId'},
              Password =&gt; $fields{'Password'},
              Created  =&gt; time
          )
      );
  }</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::SearchBuilder::Record is designed to work with DBIx::SearchBuilder.</p> <h3>What is it trying to do.</h3>
<p>DBIx::SearchBuilder::Record abstracts the agony of writing the common and generally simple SQL statements needed to serialize and De-serialize an object to the database. In a traditional system, you would define various methods on your object 'create', 'find', 'modify', and 'delete' being the most common. In each method you would have a SQL statement like:</p>

<pre>  select * from table where value='blah';
</pre>
<p>If you wanted to control what data a user could modify, you would have to do some special magic to make accessors do the right thing. Etc. The problem with this approach is that in a majority of the cases, the SQL is incredibly simple and the code from one method/object to the next was basically the same.</p>
<p>&lt;trumpets&gt;</p>
<p>Enter, DBIx::SearchBuilder::Record.</p>
<p>With Record, you can in the simple case, remove all of that code and replace it by defining two methods and inheriting some code. It's pretty simple, and incredibly powerful. For more complex cases, you can do more complicated things by overriding certain methods. Let's stick with the simple case for now.</p>
<p>The two methods in question are &quot;_Init&quot; and &quot;_ClassAccessible&quot;. All they really do are define some values and send you on your way. As you might have guessed the '_' means that these are private methods. They will get called by your record object's constructor.</p>
<dl> 
<dt>'_Init'</dt> 
<dd>Defines what table we are talking about, and set a variable to store the database handle.</dd> 
<dt>'_ClassAccessible</dt> 
<dd>Defines what operations may be performed on various data selected from the database. For example you can define fields to be mutable, or immutable, there are a few other options but I don't understand what they do at this time.</dd>
</dl>
<p>And really, that's it. So let's have some sample code.</p> <h3>An Annotated Example</h3>
<p>The example code below makes the following assumptions:</p>
<ul> <li>The database is 'postgres',</li> <li>The host is 'reason',</li> <li>The login name is 'mhat',</li> <li>The database is called 'example',</li> <li>The table is called 'simple',</li> <li>The table looks like so:  <pre>      id     integer     not NULL,   primary_key(id),
      foo    varchar(10),
      bar    varchar(10)
    </pre> </li>
</ul>
<p>First, let's define our record class in a new module named &quot;Simple.pm&quot;.</p>

<pre>  000: package Simple;
  001: use DBIx::SearchBuilder::Record;
  002: @ISA = (DBIx::SearchBuilder::Record);
</pre>
<p>This should be pretty obvious, name the package, import ::Record and then define ourself as a subclass of ::Record.</p>

<pre>  003:
  004: sub _Init {
  005:   my $this   = shift;
  006:   my $handle = shift;
  007:
  008:   $this-&gt;_Handle($handle);
  009:   $this-&gt;Table(&quot;Simple&quot;);
  010:
  011:   return ($this);
  012: }
</pre>
<p>Here we set our handle and table name. While it's not obvious so far, we'll see later that $handle (line: 006) gets passed via &quot;::Record::new&quot; when a new instance is created. That's actually an important concept: the DB handle is not bound to a single object but rather, it is shared across objects.</p>

<pre>  013:
  014: sub _ClassAccessible {
  015:   {
  016:     Foo =&gt; { 'read'  =&gt; 1 },
  017:     Bar =&gt; { 'read'  =&gt; 1, 'write' =&gt; 1  },
  018:     Id  =&gt; { 'read'  =&gt; 1 }
  019:   };
  020: }
</pre>
<p>What's happening might be obvious, but just in case this method is going to return a reference to a hash. That hash is where our columns are defined, as well as what type of operations are acceptable.</p>

<pre>  021:
  022: 1;
</pre>
<p>Like all perl modules, this needs to end with a true value.</p>
<p>Now, on to the code that will actually *do* something with this object. This code would be placed in your Perl script.</p>

<pre>  000: use DBIx::SearchBuilder::Handle;
  001: use Simple;
</pre>
<p>Use two packages, the first is where I get the DB handle from, the latter is the object I just created.</p>

<pre>  002:
  003: my $handle = DBIx::SearchBuilder::Handle-&gt;new();
  004:    $handle-&gt;Connect( 'Driver'   =&gt; 'Pg',
  005:                    'Database' =&gt; 'test',
  006:                    'Host'     =&gt; 'reason',
  007:                    'User'     =&gt; 'mhat',
  008:                    'Password' =&gt; '');
</pre>
<p>Creates a new DBIx::SearchBuilder::Handle, and then connects to the database using that handle. Pretty straight forward, the password '' is what I use when there is no password. I could probably leave it blank, but I find it to be more clear to define it.</p>

<pre>  009:
  010: my $s = Simple-&gt;new($handle);
  011:
  012: $s-&gt;LoadById(1);
</pre>
<p>LoadById is one of four 'LoadBy' methods, as the name suggests it searches for an row in the database that has id='0'. ::SearchBuilder has, what I think is a bug, in that it current requires there to be an id field. More reasonably it also assumes that the id field is unique. LoadById($id) will do undefined things if there is &gt;1 row with the same id.</p>
<p>In addition to LoadById, we also have:</p>
<dl> 
<dt>LoadByCol</dt> 
<dd>Takes two arguments, a column name and a value. Again, it will do undefined things if you use non-unique things.</dd> 
<dt>LoadByCols</dt> 
<dd>Takes a hash of columns=&gt;values and returns the *first* to match. First is probably lossy across databases vendors.</dd> 
<dt>LoadFromHash</dt> 
<dd>Populates this record with data from a DBIx::SearchBuilder. I'm currently assuming that DBIx::SearchBuilder is what we use in cases where we expect &gt; 1 record. More on this later.</dd>
</dl>
<p>Now that we have a populated object, we should do something with it! ::Record automagically generates accessos and mutators for us, so all we need to do is call the methods. Accessors are named &lt;Field&gt;(), and Mutators are named Set&lt;Field&gt;($). On to the example, just appending this to the code from the last example.</p>

<pre>  013:
  014: print &quot;ID  : &quot;, $s-&gt;Id(),  &quot;\n&quot;;
  015: print &quot;Foo : &quot;, $s-&gt;Foo(), &quot;\n&quot;;
  016: print &quot;Bar : &quot;, $s-&gt;Bar(), &quot;\n&quot;;
</pre>
<p>That's all you have to to get the data. Now to change the data!</p>

<pre>  017:
  018: $s-&gt;SetBar('NewBar');
</pre>
<p>Pretty simple! That's really all there is to it. Set&lt;Field&gt;($) returns a boolean and a string describing the problem. Let's look at an example of what will happen if we try to set a 'Id' which we previously defined as read only.</p>

<pre>  019: my ($res, $str) = $s-&gt;SetId('2');
  020: if (! $res) {
  021:   ## Print the error!
  022:   print &quot;$str\n&quot;;
  023: }
</pre>
<p>The output will be:</p>

<pre>  &gt;&gt; Immutable field
</pre>
<p>Currently Set&lt;Field&gt; updates the data in the database as soon as you call it. In the future I hope to extend ::Record to better support transactional operations, such that updates will only happen when &quot;you&quot; say so.</p>
<p>Finally, adding a removing records from the database. ::Record provides a Create method which simply takes a hash of key=&gt;value pairs. The keys exactly	map to database fields.</p>

<pre>  023: ## Get a new record object.
  024: $s1 = Simple-&gt;new($handle);
  025: $s1-&gt;Create('Id'  =&gt; 4,
  026:             'Foo' =&gt; 'Foooooo',
  027:             'Bar' =&gt; 'Barrrrr');
</pre>
<p>Poof! A new row in the database has been created! Now let's delete the object!</p>

<pre>  028:
  029: $s1 = undef;
  030: $s1 = Simple-&gt;new($handle);
  031: $s1-&gt;LoadById(4);
  032: $s1-&gt;Delete();
</pre>
<p>And it's gone.</p>
<p>For simple use, that's more or less all there is to it. In the future, we hope to expand this how-to to discuss using container classes, overloading, etc.</p> <h2>METHOD NAMING</h2>
<p>Each method has a lower case alias; '_' is used to separate words. For example, the method &quot;_PrimaryKeys&quot; has the alias &quot;_primary_keys&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiate a new record object.</p> <h3>id</h3>
<p>Returns this row's primary key.</p> <h3>primary_keys</h3> <h3>PrimaryKeys</h3>
<p>Return a hash of the values of our primary keys for this function.</p> <h3>_Accessible KEY MODE</h3>
<p>Private method.</p>
<p>Returns undef unless &quot;KEY&quot; is accessible in &quot;MODE&quot; otherwise returns &quot;MODE&quot; value</p> <h3>_PrimaryKeys</h3>
<p>Return our primary keys. (Subclasses should override this, but our default is that we have one primary key, named 'id'.)</p> <h3>_ClassAccessible</h3>
<p>An older way to specify fields attributes in a derived class. (The current preferred method is by overriding &quot;Schema&quot;; if you do this and don't override &quot;_ClassAccessible&quot;, the module will generate an appropriate &quot;_ClassAccessible&quot; based on your &quot;Schema&quot;.)</p>
<p>Here's an example declaration:</p>

<pre>  sub _ClassAccessible {
    {
         Tofu  =&gt; { 'read'=&gt;1, 'write'=&gt;1 },
         Maz   =&gt; { 'auto'=&gt;1, },
         Roo   =&gt; { 'read'=&gt;1, 'auto'=&gt;1, 'public'=&gt;1, },
    };
  }
</pre> <h3>ReadableAttributes</h3>
<p>Returns an array of the attributes of this class defined as &quot;read&quot; =&gt; 1 in this class' _ClassAccessible datastructure</p> <h3>WritableAttributes</h3>
<p>Returns an array of the attributes of this class defined as &quot;write&quot; =&gt; 1 in this class' _ClassAccessible datastructure</p> <h3>__Value</h3>
<p>Takes a field name and returns that field's value. Subclasses should never override __Value.</p>
<p>This method doesn't do any extra work to modify or normalize the encoding of the field's value. Different databases and database drivers have different ways of handling encoding on returned values. For example, DBD::Oracle automatically marks values as UTF-8 if &quot;NLS_NCHAR&quot; is set to &quot;AL32UTF8&quot;. Review the documentation for the database driver you are using and test to make sure you handle special characters in returned content.</p> <h3>_Value</h3>
<p>_Value takes a single column name and returns that column's value for this row. Subclasses can override _Value to insert custom access control.</p> <h3>_Set</h3>
<p>_Set takes a single column name and a single unquoted value. It updates both the in-memory value of this column and the in-database copy. Subclasses can override _Set to insert custom access control.</p> <h3>_Canonicalize PARAMHASH</h3>
<p>This routine massages an input value (VALUE) for FIELD into something that's going to be acceptable.</p>
<p>Takes</p>
<dl> 
<dt>FIELD</dt> 
 
<dt>VALUE</dt> 
 
<dt>FUNCTION</dt> 

</dl>
<p>Takes:</p>
<dl> 
<dt>FIELD</dt> 
 
<dt>VALUE</dt> 
 
<dt>FUNCTION</dt> 

</dl>
<p>Returns a replacement VALUE.</p> <h3>_Validate FIELD VALUE</h3>
<p>Validate that VALUE will be an acceptable value for FIELD.</p>
<p>Currently, this routine does nothing whatsoever.</p>
<p>If it succeeds (which is always the case right now), returns true. Otherwise returns false.</p> <h3>TruncateValue KEY VALUE</h3>
<p>Truncate a value that's about to be set so that it will fit inside the database' s idea of how big the column is.</p>
<p>(Actually, it looks at SearchBuilder's concept of the database, not directly into the db).</p> <h3>_Object</h3>
<p>_Object takes a single column name and an array reference. It creates new object instance of class specified in _ClassAccessable structure and calls LoadById on recently created object with the current column value as argument. It uses the array reference as the object constructor's arguments. Subclasses can override _Object to insert custom access control or define default constructor arguments.</p>
<p>Note that if you are using a &quot;Schema&quot; with a &quot;REFERENCES&quot; field, this is unnecessary: the method to access the column's value will automatically turn it into the appropriate object.</p> <h3>Load</h3>
<p>Takes a single argument, $id. Calls LoadById to retrieve the row whose primary key is $id</p> <h3>LoadByCol</h3>
<p>Takes two arguments, a column and a value. The column can be any table column which contains unique values. Behavior when using a non-unique value is undefined</p> <h3>SelectAllColumns 1|0</h3>
<p>When set to true, forces selection of all columns, bypassing any &quot;lazy_load&quot; filtering that would otherwise apply when $DBIx::SearchBuilder::PREFER_LAZY_LOAD is enabled. When set to false, restores normal behaviour (all columns by default, or &quot;lazy_load&quot; filtering if &quot;PREFER_LAZY_LOAD&quot; is enabled).</p> <h3>LoadByCols</h3>
<p>Takes a hash of columns and values. Loads the first record that matches all keys.</p>
<p>The hash's keys are the columns to look at.</p>
<p>The hash's values are either: scalar values to look for OR has references which contain 'operator' and 'value'</p> <h3>LoadById</h3>
<p>Loads a record by its primary key. Your record class must define a single primary key column.</p> <h3>LoadByPrimaryKeys</h3>
<p>Like LoadById with basic support for compound primary keys.</p> <h3>LoadFromHash</h3>
<p>Takes a hashref, such as created by DBIx::SearchBuilder and populates this record's loaded values hash.</p> <h3>_LoadFromSQL QUERYSTRING @BIND_VALUES</h3>
<p>Load a record as the result of an SQL statement</p> <h3>Create</h3>
<p>Takes an array of key-value pairs and drops any keys that aren't known as columns for this recordtype</p> <h3>Delete</h3>
<p>Delete this record from the database. On failure return a Class::ReturnValue with the error. On success, return 1;</p> <h3>Table</h3>
<p>Returns or sets the name of the current Table</p> <h3>QuotedTableName</h3>
<p>Returns the name of current Table, or the table provided as an argument, including any quoting <br/> based on yje Handle's QuoteTableNames flag and driver method.</p> <h3>_Handle</h3>
<p>Returns or sets the current DBIx::SearchBuilder::Handle object</p>
