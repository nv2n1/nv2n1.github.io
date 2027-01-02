---
title: "DBIx::Intrors(3)"
name: "dbix-intrors"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-intrors/"
description: "DBIx::Intrors – Embperl and DBIx::Recordset"
---

<p>DBIx::Intrors – Embperl and DBIx::Recordset</p> <h2>Embperl and DBIx::Recordset</h2>
<p>This introduction gives an overview how to use <i>DBIx::Recordset</i> together with <i>HTML::Embperl</i>. Since there are only a few <i>Embperl</i> specific things herein, it should be also useful for non <i>Embperl</i> users.</p> <h3>Overview</h3>
<p>It is often very difficult to layout and design the output of normal CGI scripts, because you are dealing with HTML-sourcecode which spans multiple prints, and it isn't possible to use some sort of HTML-editor. Embperl takes a different approach to this problem. With Embperl, you can build your HTML-pages with any tool you like, and you can embed fragments of code directly in the page. This makes it much easier for non-programmers to use, because they are able to use their usual tools and they see the fragments of code as normal text. This indroduction will deal with the Perl Modules <i>HTML::Embperl</i> and <i>DBIx::Recordset</i>, with a focus on database access.</p> <h3>Embperl</h3>
<p>In brief, the purpose of Embperl is to execute code that is embedded in HTML-pages as the page is requested from the server. There are two ways to do this with Embperl. The first way is to embed the code between [- and -] tags. This will cause Embperl to execute the code and remove it from the source before sending the page. The second way is to use [+ and +] as the delimiter, in which case the code will be executed and the result of the execution is send to the browser in place of the code. All database access is done via the module <i>DBIx::Recordset</i>, which simplifies a lot of common tasks when accessing a database via DBI.</p> <h2>Basic Example</h2>
<p>The following example shows the basic functions of both modules. It shows the contents of a table whose name is passed as a parameter:</p>
<p>&lt;body&gt; <br/> &lt;h1&gt;Contents of table &quot;[+ $fdat{'!Table'} +]&quot;&lt;/h1&gt;</p>

<pre>  [-
  use DBIx::Recordset ;
 
  $fdat{'!DataSource'} = 'dbi:mysql:test' ;
  *set = DBIx::Recordset -&gt; Search(\%fdat) ;
  $names = $set -&gt; Names ;
  -]
  &lt;table&gt;
    &lt;tr&gt;
      &lt;th&gt;[+ $names -&gt; [$col] +]&lt;/th&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      [- $rec = $set[$row] -]
      &lt;td&gt;[+ $rec -&gt; {$names-&gt;[$col]} +]&lt;/td&gt;
    &lt;/tr&gt;
  &lt;/table&gt;
&lt;/body&gt;
</pre>
<p>To show the contents of the table &quot;address&quot; you may call it with:</p>

<pre>  http://www.domain.com/path/to/example1.htm?!Table=address
</pre>
<p>All query parameters are placed in the hash %fdat by Embperl. In our example, $fdat{'!Table'} would contain the value &quot;address&quot;. Additionally, Embperl replaces the code between &quot;[+&quot; and &quot;+]&quot; with the result, so the headline of the page would be 'Contents of table &quot;address&quot;'.</p>
<p>The following [- -] block will be executed by Embperl. No trace of it will show up in the page that is sent to the browser. The first line sets the database which should be accessed. The syntax is the same as for the DBI connect call. If you omit the line, you must additionally send the databasename as a query parameter - but for security reasons, that isn't a very good idea.</p> <h3>Search</h3>
<p>Next we call the method &quot;Search&quot; of <i>DBIx::Recordset</i>, where we have the choice between the object and the class-method. This applies to a lot of other methods as well. When we call it as a class method, as we do in our example, it constructs a new <i>DBIx::Recordset</i> object and uses the passed parameters to query the database. It's also possible to divide these two steps and call &quot;Setup&quot; to first construct the object and then &quot;Search&quot; with this object to execute the Search. In the example above, we do not pass any query parameters -- so &quot;Search&quot; will return the contents of the whole table. (<i>DBIx::Recordset</i> converts the call internally to the SQL statement &quot;SELECT * FROM address&quot;).</p>
<p>The last line of the [- -] block retrieves the fieldnames of the table. Here we can see a special feature of <i>DBIx::Recordset</i>, which we will discuss in detail later on. The constructor returns a <b>typeglob</b> (*set), but the call to &quot;Names&quot; uses a <b>scalar</b> ($set). By returning a typeglob, <i>DBIx::Recordset</i> is able to return a <b>scalar</b>, an <b>array</b> and a <b>hash</b> at the same time. (If you don't like the idea of using typeglobs, you can also construct all three with different methods).</p> <h3>Display the table</h3>
<p>At first glance, the following might appear to be a simple HTML-table. But <i>Embperl</i> expands it, so that the full contents of the database table is shown. Let us first look at the header, which should show the fieldnames of the database-table: $names contains a reference to an array which contains the fieldnames. <i>Embperl</i> gives us the magical variable $col. $col will be automatically incremented as long as the result of the expression which contains $col doesn't return <b>undefined</b>. At the same time, <i>Embperl</i> repeats the surrounding &quot;&lt;th&quot;&gt; or &quot;&lt;td&quot;&gt; tags. If we have a table with the three columns &quot;name&quot;, &quot;firstname&quot; and &quot;town&quot;, the output would look like this:</p>

<pre>  &lt;th&gt;name&lt;/th&gt;&lt;th&gt;firstname&lt;/th&gt;&lt;th&gt;town&lt;/th&gt;
</pre>
<p>Now the header is ready and we can start to output the contents. Here we use the array part of the typeglob that is returned by &quot;Search&quot;. Access to the results of the SQL-query is done via the array @set, and every row of the array &quot;contains&quot; one row of the database-table. It does not really contain the row, but <i>DBIx::Recordset</i> will fetch the row from the databases for you if you access the corresponding array row. The rows are stored as a hash, where the fieldnames are the hashkeys. This is the same mechanism that helped us to expand the columns of the header, but it's at work here in a two-dimensional manner. $row contains the row-count and $col contains the column-count.</p> <h3>Supplying query parameters</h3>
<p>But our small example can do even more: If we supply more query parameters in our request, we can decide which parts of the table should be selected (and therefor, shown). If we request the page with</p>

<pre>  http://wwww.domain.com/path/to/example1.htm?!Table=address&amp;town=Berlin
</pre>
<p><i>Embperl</i> will not only place &quot;!&quot;&quot;T&quot;&quot;able&quot; in the hash %fdat, but also &quot;town&quot;. Since &quot;town&quot; corresponds to a fieldname in our table, <i>DBIx::Recordset</i> interprets it as a parameter for the &quot;WHERE&quot; part of the &quot;SELECT&quot; command. <i>DBIx::Recordset</i> will generate the following SQL-query:</p>

<pre>  SELECT * FROM address WHERE town='Berlin' ;
</pre>
<p>The programmer doesn't have to pay attention to datatypes or quoting, this is done automatically by <i>DBIx::Recordset</i>.</p>
<p>Also, complex queries are easy to implement: if, for example, the user wants to be able to search for a name or for a town, it would be possible to use the following form:</p>

<pre>  &lt;form action=&quot;/path/to/example1.htm&quot; method=GET &gt;
    &lt;input type=text name=&quot;+name|town&quot;&gt;
    &lt;input type=hidden name=&quot;!Table&quot; value=&quot;address&quot;&gt;
    &lt;input type=submit&gt;
  &lt;/form&gt;
</pre>
<p>If the user enters &quot;Richter&quot; to the input field and presses the submit button, the following SQL-query will be generated:</p>

<pre>  SELECT * FROM address WHERE name='Richter' OR town='Richter' ;
</pre>
<p>Just by varying the parameters, it is possible to create simple or complex queries. In this way, you can use the same page with different parameters to create different sorts of queries.</p> <h2>Multiple tables</h2>
<p>Until now, we only have worked with one table. In real life, you often have to deal with mulitple tables. For this reason, <i>DBIx::Recordset</i> helps you to reduce the expense associated with dealing with multiple tables. The simplest way to do this is to use the parameters &quot;!TabJoin&quot; and &quot;!TabRelation&quot; to tell <i>DBIx::Recordset</i> to create an SQL-join between two or more tables. This will link the tables together and the result looks just like one great table.</p>
<p>More interesting is the possibility to create <b>&quot;links&quot;</b>. As an example, we'll take the same table we used above and divide it into two tables: one table for the names and one table for the towns. As a link we add an id-field. If the fields are following some naming convention, <i>DBIx::Recordset</i> is able to find this link automatically. If fields are named in another way, you have to tell <i>DBIx::Recordset</i> manually how the tables belong together.</p>

<pre>  Table name:       firstname, name, town_id
  Table town:       id, town
</pre>
<p>Here, every name has exactly one town and every town has a number of names assigned. With a simple modification of our first example, we could get the same result as above (except that we are now dealing with two tables instead of one):</p>

<pre>  [-
  use DBIx::Recordset ;
  $db = DBIx::Database -&gt; new ('dbi:mysql:test') ;
  $db -&gt; TableAttr ('town', '!NameField', 'town') ;
  $fdat{'!DataSource'} = $db ;
  $fdat{'!LinkName'} = 3 ;
  *set = DBIx::Recordset -&gt; Search(\%fdat) ;
  $names = $set -&gt; Names ;
  -]
</pre>
<p>And the request would be:</p>

<pre>  http://www.domain.com/path/to/example2.htm?!Table=name
</pre> <h3>DBIx::Database</h3>
<p>The new thing here is the &quot;DBIx::Database&quot; object. It gathers meta-information about the database and stores it for later use. Because of the names of the fields the object can detect that the field &quot;town_id&quot; in the table &quot;name&quot; points to field &quot;id&quot; in the table &quot;town&quot;. Additionally, we tell the &quot;DBIx::Database&quot; object which column(s) contain the human-readable name of the table &quot;town&quot;. These initialisations only have to be executed once. If you use <i>mod_perl</i>, for example, you should be able to move these lines into a common startup file.</p>
<p>Also new is the parameter &quot;!LinkName&quot;. It tells <i>DBIx::Recordset</i> to return the human-readable name (in our example, &quot;town&quot;) instead of the field which links the two tables together (&quot;town_id&quot; in our example). Internally, <i>DBIx::Recordset</i> generates an SQL-join, so there is only one &quot;SELECT&quot; command necessary and the result is just the same as in the last example.</p> <h3>Sub-Objects</h3>
<p>But what to do if we have the &quot;id&quot; of a town and want to display all the names that belongs to it? An <i>Embperl</i>-page that does this job might look something like this:</p>
<p>&lt;body&gt; <br/> [- <br/> use DBIx::Recordset ; <br/> $fdat{'!DataSource'} = 'dbi:mysql:test' ; <br/> $fdat{'!Table'} = 'town' ; <br/> *set = DBIx::Recordset -&gt; Search(\%fdat) ; <br/> -]</p>

<pre>  town: [+ $set{town} +]&lt;br&gt;
  &lt;table&gt;
    &lt;tr&gt;
      &lt;th&gt;name&lt;/th&gt;&lt;th&gt;firstname&lt;/th&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      [- $rec = $set{-name}[$row] -]
      &lt;td&gt;[+ $rec -&gt; {name} +]&lt;/td&gt;&lt;td&gt;[+ $rec -&gt; {firstname} +]&lt;/td&gt;
    &lt;/tr&gt;
  &lt;/table&gt;
&lt;/body&gt;
</pre>
<p>A request to that page might look like this:</p>

<pre>  http://www.domain.com/path/to/example3.htm?id=5
</pre>
<p>In this example, we specify the name of the table directly inside the page, so it can't be overwritten from outside. The call to &quot;Search&quot; returns the town for the given query parameters. In our example, it will select the town with the &quot;id&quot; 5. The command &quot;[+ $set{town} +]&quot; shows the value of the field town in the current record. After the call to &quot;Search&quot;, this is the first selected record. Next, we need to display all the names. This is very easy using the special field &quot;-name&quot;. &quot;-name&quot; contains a sub-object for the table &quot;name&quot;. The query parameters for this sub-object are set by <i>DBIx::Recordset</i> in such a way that it contains all names which meet the link-condition. We just wrap it in a table and we are already done.</p> <h2>Modify the Database</h2>
<p>Up to this point, we have only discussed the retrieval and display of data. But of course it's also possible to modify data. The simplest way to do this is to assign new values to the result of a &quot;Search&quot; call. For example, you may write &quot;$set{town} = 'Frankfurt'&quot; to change the name of the town. <i>DBIx::Recordset</i> converts this into a vaild SQL-Update-command.</p>
<p>While this is very useful in normal Perl scripts, you probably won't use it very often in a cgi script. The methods &quot;Insert&quot;/&quot;Update&quot;/&quot;Delete&quot; will probably prove more useful. Just like &quot;Search&quot;, these directly accept query parameters posted to the page. The method &quot;Execute&quot; combines all four of these together, making it possible to control the type of action via the CGI-parameters.</p>
<p>Here is an example:</p>
<p>&lt;html&gt; &lt;head&gt; &lt;title&gt;Database Access with HTML::Embperl and DBIx::Recordset&lt;/title&gt; &lt;/head&gt; &lt;body&gt;</p>

<pre>  [-
  ### Database-parameter ###
  use DBIx::Recordset ;
  $fdat{'!DataSource'} = 'dbi:mysql:test' ;
  $fdat{'!Table'} ||= 'town' ;
  $fdat{'!PrimKey'} = 'id' ;
  $fdat{'$max'}     = 10 ;
  ### Execute action according to the query parameters ###
  *set = DBIx::Recordset -&gt; Execute (\%fdat) ;
  -]
  [$if $DBI::errstr $]
        &lt;h1&gt;Database Error [+ $DBI::errstr +]&lt;/h1&gt;
  [$else$]
    [-$names = $set -&gt; AllNames ; -]
    [$if $set[0] &amp;&amp; $set -&gt; MoreRecords $]
      [### We found more then one record ###]
      [### -&gt; display as a table         ###]
      &lt;table&gt;
        &lt;tr&gt;  [### Display header ###]
          &lt;th&gt;[+ ucfirst ($names -&gt; [$col]) +]&lt;/th&gt;
        &lt;/tr&gt;
        &lt;tr&gt;  [### Display record -&gt; Table will be expanded by Embperl ###]
          [- $rec = $set[$row] -]
          &lt;td&gt;
            [- $name = $names -&gt; [$col] -]
            [$if $name eq $fdat{'!PrimKey'} $]
              [### Generate HTML link to edit this record ###]
              &lt;a href=&quot;example4.htm?!Table=[+ $fdat{'!Table'} +]&amp;[+ $fdat{'!PrimKey'} +]=[+ $rec -&gt;{$fdat{'!PrimKey'}} +]&quot;&gt;[+ $rec -&gt; {$name} +]&lt;/a&gt;
            [$elsif $set -&gt; Link4Field($name) $]
              [### Link to other table -&gt; generate HTML link ###]
              [- $link = $set -&gt; Link($set -&gt; Link4Field($name)) -]
              &lt;a href=&quot;example4.htm?!Table=[+ $link -&gt; {'!Table'} +]&amp;[+ $link -&gt; {'!LinkedField'} +]=[+ $rec -&gt; {$link -&gt; {'!MainField'}} +]&quot;&gt;[+$rec -&gt; {$name}+]&lt;/a&gt;
            [$else$] 
              [### Display contents of field ###]
              [+ $rec -&gt; {$names-&gt;[$col]} +]
            [$endif$]
            &lt;/td&gt;
        &lt;/tr&gt;
      &lt;/table&gt;
      [+ $set -&gt; PrevNextForm ('\&lt;\&lt;Prev', 'Next\&gt;\&gt;', \%fdat) +]
      &lt;hr&gt;
      &lt;a href=&quot;example4.htm?!Table=[+ $fdat{'!Table'} +]&amp;%3dempty=1&quot;&gt;Search&lt;/a&gt; record in table '[+ $fdat{'!Table'} +]' 
    [$else$]
      [### We found no/one record(s) ###]
      [### -&gt; Display form          ###]
      &lt;form&gt;
        &lt;table&gt;
        &lt;tr&gt;
          [- $name = $names -&gt; [$row] -]
          &lt;td&gt; [### Display fieldname ###]
            [+ ucfirst ($name) +]
          &lt;/td&gt;
          &lt;td&gt; [### Display content of field ###]
            &lt;input type=text name=&quot;[+ $name +]&quot; value=&quot;[+ $set{$name} +]&quot;&gt;
            [$if $set -&gt; Link4Field($name) $]
              [### Link to other table -&gt; generate HTML link ###]
              [- $link = $set -&gt; Link($set -&gt; Link4Field($name)) -]
              &lt;a href=&quot;example4.htm?!Table=[+ $link -&gt; {'!Table'} +]&amp;[+ $link -&gt; {'!LinkedField'} +]=[+ $set{$link -&gt; {'!MainField'}} +]&quot;&gt;Show record from table '[+ $link -&gt; {'!Table'} +]'&lt;/a&gt;
            [$endif$]
          &lt;/td&gt;
        &lt;/tr&gt;
        &lt;/table&gt;
        [### Buttons for the different actions, the &quot;name&quot; attribute determinates ###]
        [###  which action should be taken                                        ###]
        &lt;input type=submit name=&quot;=search&quot; value=&quot;Search&quot;&gt;
        &lt;input type=submit name=&quot;=empty&quot;  value=&quot;New&quot;&gt;
        &lt;input type=submit name=&quot;=insert&quot; value=&quot;Add&quot;&gt;
        &lt;input type=submit name=&quot;=update&quot; value=&quot;Update&quot;&gt;
        &lt;input type=submit name=&quot;=delete&quot; value=&quot;Delete&quot;&gt;
        &lt;input type=hidden name=&quot;!Table&quot;  value=&quot;[+ $fdat{'!Table'} +]&quot;&gt;
      &lt;/form&gt;
    [$endif$]
  [$endif$]
&lt;/body&gt;
&lt;/html&gt;
</pre>
<p>When you first request this page, it will show the contents of the preset table. Alternatively, you can supply a tablename with the parameter &quot;!T&quot;&quot;able&quot;. The link, which is shown at the bottom of the page, leads you to an imput form. There, you can fill in one or more fields and press the <b>Search</b> button. This invokes the page itself and &quot;Execute&quot; will be instructed by the parameter &quot;=s&quot;&quot;earch&quot; (Name of the button &quot;Search&quot;) to retrieve all records which match the entered values.</p>
<p>If the query finds more then one record, a table with all records found will be shown. If there are more records than specified by the parameter $max, only $max records are displayed. If this is the case, the &quot;PrevNextForm&quot; method adds a &quot;Previous&quot; and a &quot;Next&quot; button to the page, allowing you to browse through the whole table. In the example above, we assume that every table has a primary key, which is passed to <i>DBIx::Recordset</i> by the line &quot;$fdat{'!PrimKey'} = 'id' ;&quot;. The column which contains this primary key will be displayed as an HTML link containing the parameters to execute a search for just this record. As you can see in example4.htm, this can be used to display a form which includes some of the data from the found record (see below). Columns which are links to other tables will also be shown with an HTML-link. A click on that link will open the linked table or record.</p>
<p>If the search only selects one record, the same form is shown, but with the data from the record filled in. Now it's possible to change the content. The changes are written to the database when you press the button <b>Update</b> (parameter &quot;=update&quot;). A new, empty form could be shown with the button <b>New</b> (parameter &quot;=empty&quot;) and if you have written data into this empty form, you can add it as a new record with the <b>Add</b> button (parameter &quot;=insert&quot;). Last but not least, there is a <b>Delete</b> button (parameter &quot;=delete&quot;). In all of these cases, the content of the form is sent to the page itself, and the &quot;Execute&quot; method at the start of the page executes the desired action.</p>
<p>More comments can be found inside the source ([# #] blocks).</p>
