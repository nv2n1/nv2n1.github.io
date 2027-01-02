---
title: "UR::DataSource::Filesystem(3)"
name: "ur-datasource-filesystem"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-datasource-filesystem/"
description: "UR::DataSource::Filesystem – Get and save objects to delimited text files"
---

<p>UR::DataSource::Filesystem – Get and save objects to delimited text files</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create an object for the data file
  my $people_data = UR::DataSource::Filesystem-&gt;create(
      columns =&gt; ['person_id','name','age','street_address'],
      sorted_columns =&gt; ['age','person_id'],
      path =&gt; '/var/lib/people/$state/$city/people.txt',
      delimiter        =&gt; "\t", # between columns in the file
      record_separator =&gt; "\n", # between lines in the file
  );
  # Define an entity class for the people in the file
  class MyProgram::Person {
      id_by =&gt; 'person_id',
      has =&gt; [
          name           =&gt; { is =&gt; 'String' },
          age            =&gt; { is =&gt; 'Number' },
          street_address =&gt; { is =&gt; 'String' },
          city           =&gt; { is =&gt; 'String' },
          state          =&gt; { is =&gt; 'String' },
      ],
      data_source_id =&gt; $people_data-&gt;id,
  };
  # Get all people that live in any city named Springfield older than 40
  my @springfielders = MyProgram::Person-&gt;get(city =&gt; 'Springfield', 'age &gt;' =&gt; 40);</code></pre><h2>DESCRIPTION</h2>
<p>A Filesystem data source object represents one or more files on the filesystem. In the simplest case, the object's 'path' property names a file that stores the data.</p> <h3>Properties</h3>
<p>These properties determine the configuration for the data source.</p>
<dl> 
<dt>path &lt;string&gt;</dt> 
<dd>path is a string representing the path to the files. Besides just being a simple pathname to one file, the string can also be a specification of many similar files, or a directory containing multiple files. See below for more information about 'path'</dd> 
<dt>record_separator &lt;string&gt;</dt> 
<dd>The separator between lines in the file. This gets stored in $/ before calling <b>getline()</b> to read data. The default record_separator is &quot;\n&quot;.</dd> 
<dt>delimiter &lt;string&gt;</dt> 
<dd>The separator between columns in the file. It is used to construct a regex with <b>qr()</b> to <b>split()</b> a line into a list of values. The default delimiter is '\s*,\s*', meaning that the file is separated by commas. Another common value would be &quot;\t&quot; for tabs.</dd> 
<dt>columns &lt;ARRAY&gt;</dt> 
<dd>A listref of column names in the file. Just as SQL tables have columns, Filesystem files also have named columns so the system knows how to read the file data into object properties. A Filesystem data source does not need to specify named columns if the 'columns_from_header' property is true. <p>Classes that use the Filesystem data source attach their properties to the data source's columns via the 'column_name' metadata. Besides the columns directly named in the 'columns' list, two additional column-like tokens may be used as a column_name: '__FILE__' and '$.'. __FILE__ means the object's property will hold the name of the file the data was read from. $. means the value will be the input line number from the file. These are useful when iterating over the contents of a file. Since these two fake columns are always considered &quot;sorted&quot;, it makes reading from the file faster in some cases. See the 'sorted_columns' discussion below for more information.</p> </dd> 
<dt>sorted_columns &lt;ARRAY&gt;</dt> 
<dd>A listref of column names that the file is sorted by, in the order of the sorting. If a column is sorted in descending order, put a minus (-) in front of the name. If the file is sorted by multiple columns, say first by last_name and then by first_name, then include them both:  <pre>  sorted_columns =&gt; ['last_name','first_name']
    </pre> <p>The system uses this information to know when to stop reading if a query is done on a sorted column. It's also used to determine whether a query done on the data source matches the sort order of the file. If not, then the data must be gathered in two passes. The first pass finds records in the file that match the filter. After that, the matching records are sorted in the same way the query is requesting before returning the data to the Context.</p> <p>The Context expects incoming data to always be sorted by at least the class' ID properties. If the file is unsorted and the caller wants to be able to iterate over the data, then it is common to have the class' ID properties specified like this:</p>  <pre>  id_by =&gt; [
      file =&gt; { is =&gt; 'String', column_name =&gt; '__FILE__' },
      line =&gt; { is =&gt; 'Integer', column_name =&gt; '$.' },
  ]
    </pre> <p>Otherwise, it will need to read in the whole file and sort the contents before returning the first row of data from its iterator.</p> </dd> 
<dt>columns_from_header &lt;boolean&gt;</dt> 
<dd>If true, the system will read the first line of the file to determine what the column names are.</dd> 
<dt>header_lines &lt;integer&gt;</dt> 
<dd>The number of lines at the top of the file that do not contain entity data. When the file is opened, this number of lines are skipped before reading data. If the columns_from_header flag is true, the header_lines value should be at least 1.</dd> 
<dt>handle_class &lt;string&gt;</dt> 
<dd>Which class to use for reading and writing to the file. The default is IO::File. Any other value must refer to a class that has the same interface as IO::File, in particular: new, input_line_number, getline, tell, seek and print.</dd>
</dl> <h3>Path specification</h3>
<p>Besides referring to just one file on the filesystem, the path spec is a recipe for finding files in a directory tree. If a class using a Filesystem data source does not have 'table_name' metadata, then the path specification must resolve to file names. Alternatively, classes may specify their 'table_name' which is interpreted as a file within the directory indicated by the path specification.</p>
<p>Three kinds of special tokens can also appear in a file spec:</p>
<dl> 
<dt>$property</dt> 
<dd>When querying, the system will extract the value (or values, for an in-clause) of $property from the BoolExpr when constructing the pathname. If the BoolExpr does not have a value for that property, then the system will do a shell glob to find the possible values. For example, given this path spec and query:  <pre>  path =&gt; '/var/people/$state/$city/people.txt'
  my @people = MyProgram::People-&gt;get(city =&gt; 'Springfield', 'age &gt;' =&gt; 40);
    </pre> <p>it would find the data files using the glob expression</p>  <pre>  /var/people/*/Springfield/people.txt
    </pre> <p>It also knows that any objects coming from the file</p>  <pre>  /var/people/CA/Springfield/people.txt
    </pre> <p>must have the value 'CA' for their 'state' property, even though that information is not in the contents of the file.</p> <p>When committing changes back to the file, the object property values are used to determine which file it should be saved to.</p> <p>The property name can also be wrapped in braces:</p>  <pre>  /var/people/${state}_US/city_${city}/people.txt
    </pre> </dd> 
<dt>&amp;method</dt> 
<dd>The replacement value is resolved by calling the named method on the subject class of the query. The method is called like this:  <pre>  $replacement = $subject_class-&gt;$method( $boolexpr_or_object);
    </pre> <p>During a query, the method is passed a BoolExpr; during a commit, the method is passed an object. It must return a string.</p> <p>The method name can also be wrapped in braces:</p>  <pre>  /&amp;{resolve_prefix}.dir/people.txt
    </pre> </dd> 
<dt>*, ?</dt> 
<dd>Literal shell glob wildcards are honored when finding files, but their values are not used to supply values to objects.</dd>
</dl> <h3>Environment Variables</h3>
<p>If the environment variable $UR_DBI_MONITOR_SQL is true, then the Filesystem data source will print information about the queries it runs.</p> <h2>INHERITANCE</h2>
<pre>  UR::DataSource
</pre> <h2>SEE ALSO</h2>
<p>UR, UR::DataSource</p>
