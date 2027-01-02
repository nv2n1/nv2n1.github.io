---
title: "APR::Table(3)"
name: "apr-table"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-table/"
description: "APR::Table – Perl API for manipulating APR opaque string-content tables"
---

<p>APR::Table – Perl API for manipulating APR opaque string-content tables</p> <h2>Synopsis</h2>
<pre><code>  use APR::Table ();
  
  $table = APR::Table::make($pool, $nelts);
  $table_copy = $table-&gt;copy($pool);
  
  $table-&gt;clear();
  
  $table-&gt;set($key =&gt; $val);
  $table-&gt;unset($key);
  $table-&gt;add($key, $val);
  
  $val = $table-&gt;get($key);
  @val = $table-&gt;get($key);
  
  $table-&gt;merge($key =&gt; $val);
  
  use APR::Const -compile qw(:table);
  $table_overlay = $table_base-&gt;overlay($table_overlay, $pool);
  $table_overlay-&gt;compress(APR::Const::OVERLAP_TABLES_MERGE);
  
  $table_a-&gt;overlap($table_b, APR::Const::OVERLAP_TABLES_SET);
  
  $table-&gt;do(sub {print "key $_[0], value $_[1]\n"}, @valid_keys);
  
  #Tied Interface
  $value = $table-&gt;{$key};
  $table-&gt;{$key} = $value;
  print "got it" if exists $table-&gt;{$key};
  
  foreach my $key (keys %{$table}) {
      print "$key = $table-&gt;{$key}\n";
  }</code></pre><h2>Description</h2>
<p>&quot;APR::Table&quot; allows its users to manipulate opaque string-content tables.</p>
<p>On the C level the &quot;opaque string-content&quot; means: you can put in '\0'-terminated strings and whatever you put in your get out.</p>
<p>On the Perl level that means that we convert scalars into strings and store those strings. Any special information that was in the Perl scalar is not stored. So for example if a scalar was marked as utf8, tainted or tied, that information is not stored. When you get the data back as a Perl scalar you get only the string.</p>
<p>The table's structure is somewhat similar to the Perl's hash structure, but allows multiple values for the same key. An access to the records stored in the table always requires a key.</p>
<p>The key-value pairs are stored in the order they are added.</p>
<p>The keys are case-insensitive.</p>
<p>However as of the current implementation if more than value for the same key is requested, the whole table is lineary searched, which is very inefficient unless the table is very small.</p>
<p>&quot;APR::Table&quot; provides a TIE Interface.</p>
<p>See <i>apr/include/apr_tables.h</i> in ASF's <i>apr</i> project for low level details.</p> <h2>API</h2>
<p>&quot;APR::Table&quot; provides the following functions and/or methods:</p> <h3>&quot;add&quot;</h3>
<p>Add data to a table, regardless of whether there is another element with the same key.</p>

<pre>  $table-&gt;add($key, $val);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to add to.</dd> 
<dt>arg1: $key ( string )</dt> 
<dd>The key to use.</dd> 
<dt>arg2: $val ( string )</dt> 
<dd>The value to add.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>When adding data, this function makes a copy of both the key and the value.</p> <h3>&quot;clear&quot;</h3>
<p>Delete all of the elements from a table.</p>

<pre>  $table-&gt;clear();
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to clear.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;compress&quot;</h3>
<p>Eliminate redundant entries in a table by either overwriting or merging duplicates:</p>

<pre>  $table-&gt;compress($flags);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to compress.</dd> 
<dt>arg1: $flags (&quot;APR::Const constant&quot;)</dt> 
<dd> <pre>  APR::Const::OVERLAP_TABLES_MERGE -- to merge
  APR::Const::OVERLAP_TABLES_SET   -- to overwrite
    </pre> </dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Converts multi-valued keys in $table into single-valued keys. This function takes duplicate table entries and flattens them into a single entry. The flattening behavior is controlled by the (mandatory) $flags argument.</p>
<p>When $flags == &quot;APR::Const::OVERLAP_TABLES_SET&quot;, each key will be set to the last value seen for that key. For example, given key/value pairs 'foo =&gt; bar' and 'foo =&gt; baz', 'foo' would have a final value of 'baz' after compression -- the 'bar' value would be lost.</p>
<p>When $flags == &quot;APR::Const::OVERLAP_TABLES_MERGE&quot;, multiple values for the same key are flattened into a comma-separated list. Given key/value pairs 'foo =&gt; bar' and 'foo =&gt; baz', 'foo' would have a final value of 'bar, baz' after compression.</p>
<p>Access the constants via:</p>

<pre>  use APR::Const -compile qw(:table);
</pre>
<p>or an explicit:</p>

<pre>  use APR::Const -compile qw(OVERLAP_TABLES_SET OVERLAP_TABLES_MERGE);
</pre>
<p>compress() combined with overlay() does the same thing as overlap().</p>
<p>Examples:</p>
<ul> <li>&quot;APR::Const::OVERLAP_TABLES_SET&quot; <p>Start with table $table:</p>  <pre>  foo =&gt; &quot;one&quot;
  foo =&gt; &quot;two&quot;
  foo =&gt; &quot;three&quot;
  bar =&gt; &quot;beer&quot;
    </pre> <p>which is done by:</p>  <pre>  use APR::Const    -compile =&gt; ':table';
  my $table = APR::Table::make($r-&gt;pool, TABLE_SIZE);
  
  $table-&gt;set(bar =&gt; 'beer');
  $table-&gt;set(foo =&gt; 'one');
  $table-&gt;add(foo =&gt; 'two');
  $table-&gt;add(foo =&gt; 'three');
    </pre> <p>Now compress it using &quot;APR::Const::OVERLAP_TABLES_SET&quot;:</p>  <pre>  $table-&gt;compress(APR::Const::OVERLAP_TABLES_SET);
    </pre> <p>Now table $table contains:</p>  <pre>  foo =&gt; &quot;three&quot;
  bar =&gt; &quot;beer&quot;
    </pre> <p>The value <i>three</i> for the key <i>foo</i>, that was added last, took over the other values.</p> </li> <li>&quot;APR::Const::OVERLAP_TABLES_MERGE&quot; <p>Start with table $table:</p>  <pre>  foo =&gt; &quot;one&quot;
  foo =&gt; &quot;two&quot;
  foo =&gt; &quot;three&quot;
  bar =&gt; &quot;beer&quot;
    </pre> <p>as in the previous example, now compress it using &quot;APR::Const::OVERLAP_TABLES_MERGE&quot;:</p>  <pre>  $table-&gt;compress(APR::Const::OVERLAP_TABLES_MERGE);
    </pre> <p>Now table $table contains:</p>  <pre>  foo =&gt; &quot;one, two, three&quot;
  bar =&gt; &quot;beer&quot;
    </pre> <p>All the values for the same key were merged into one value.</p> </li>
</ul> <h3>&quot;copy&quot;</h3>
<p>Create a new table and copy another table into it.</p>

<pre>  $table_copy = $table-&gt;copy($p);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to copy.</dd> 
<dt>arg1: $p ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to allocate the new table out of.</dd> 
<dt>ret: $table_copy ( &quot;APR::Table object&quot; )</dt> 
<dd>A copy of the table passed in.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;do&quot;</h3>
<p>Iterate over all the elements of the table, invoking provided subroutine for each element. The subroutine gets passed as argument, a key-value pair.</p>

<pre>  $table-&gt;do(sub {...}, @filter);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to operate on.</dd> 
<dt>arg1: $sub ( CODE ref/string )</dt> 
<dd>A subroutine reference or name to be called on each item in the table. The subroutine can abort the iteration by returning 0 and should always return 1 otherwise.</dd> 
<dt>opt arg3: @filter ( ARRAY )</dt> 
<dd>If passed, only keys matching one of the entries in f@filter will be processed.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples:</p>
<ul> <li>This filter simply prints out the key/value pairs and counts how many pairs did it see.  <pre>  use constant TABLE_SIZE =&gt; 20;
  our $filter_count;
  my $table = APR::Table::make($r-&gt;pool, TABLE_SIZE);
  
  # populate the table with ascii data
  for (1..TABLE_SIZE) {
      $table-&gt;set(chr($_+97), $_);
  }
  
  $filter_count = 0;
  $table-&gt;do(&quot;my_filter&quot;);
  print &quot;Counted $filter_count elements&quot;;
  
  sub my_filter {
      my ($key, $value) = @_;
      warn &quot;$key =&gt; $value\n&quot;;
      $filter_count++;
      return 1;
  }
    </pre> <p>Notice that &quot;my_filter&quot; always returns 1, ensuring that do() will pass all the key/value pairs.</p> </li> <li>This filter is similar to the one from the previous example, but this time it decides to abort the filtering after seeing half of the table, by returning 0 when this happens.  <pre>  sub my_filter {
      my ($key, $value) = @_;
      $filter_count++;
      return $filter_count == int(TABLE_SIZE)/2 ? 0 : 1;
  }
    </pre> </li>
</ul> <h3>&quot;get&quot;</h3>
<p>Get the value(s) associated with a given key. After this call, the data is still in the table.</p>

<pre>  $val = $table-&gt;get($key);
  @val = $table-&gt;get($key);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to search for the key.</dd> 
<dt>arg1: $key ( string )</dt> 
<dd>The key to search for.</dd> 
<dt>ret: $val or @val</dt> 
<dd>In the scalar context the first matching value returned (the oldest in the table, if there is more than one value). If nothing matches &quot;undef&quot; is returned. <p>In the list context the whole table is traversed and all matching values are returned. An empty list is returned if nothing matches.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;make&quot;</h3>
<p>Make a new table.</p>

<pre>  $table = APR::Table::make($p, $nelts);
</pre>
<dl> 
<dt>obj: $p ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to allocate the pool out of.</dd> 
<dt>arg1: $nelts ( integer )</dt> 
<dd>The number of elements in the initial table. At least 1 or more. If 0 is passed APR will still allocate 1.</dd> 
<dt>ret: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The new table.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This table can only store text data.</p> <h3>&quot;merge&quot;</h3>
<p>Add data to a table by merging the value with data that has already been stored using &quot;, &quot; as a separator:</p>

<pre>  $table-&gt;merge($key, $val);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to search for the data.</dd> 
<dt>arg1: $key ( string )</dt> 
<dd>The key to merge data for.</dd> 
<dt>arg2: $val ( string )</dt> 
<dd>The data to add.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>If the key is not found, then this function acts like add().</p>
<p>If there is more than one value for the same key, only the first (the oldest) value gets merged.</p>
<p>Examples:</p>
<ul> <li>Start with a pair:  <pre>  merge =&gt; &quot;1&quot;
    </pre> <p>and merge &quot;a&quot; to the value:</p>  <pre>  $table-&gt;set(  merge =&gt; '1');
  $table-&gt;merge(merge =&gt; 'a');
  $val = $table-&gt;get('merge');
    </pre> <p>Result:</p>  <pre>  $val == &quot;1, a&quot;;
    </pre> </li> <li>Start with a multivalued pair:  <pre>  merge =&gt; &quot;1&quot;
  merge =&gt; &quot;2&quot;
    </pre> <p>and merge &quot;a&quot; to the first value;</p>  <pre>  $table-&gt;set(  merge =&gt; '1');
  $table-&gt;add(  merge =&gt; '2');
  $table-&gt;merge(merge =&gt; 'a');
  @val = $table-&gt;get('merge');
    </pre> <p>Result:</p>  <pre>  $val[0] == &quot;1, a&quot;;
  $val[1] == &quot;2&quot;;
    </pre> <p>Only the first value for the same key is affected.</p> </li> <li>Have no entry and merge &quot;a&quot;;  <pre>  $table-&gt;merge(miss =&gt; 'a');
  $val = $table-&gt;get('miss');
    </pre> <p>Result:</p>  <pre>  $val == &quot;a&quot;;
    </pre> </li>
</ul> <h3>&quot;overlap&quot;</h3>
<p>For each key/value pair in $table_b, add the data to $table_a. The definition of $flags explains how $flags define the overlapping method.</p>

<pre>  $table_a-&gt;overlap($table_b, $flags);
</pre>
<dl> 
<dt>obj: $table_a ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to add the data to.</dd> 
<dt>arg1: $table_b ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to iterate over, adding its data to table $table_a</dd> 
<dt>arg2: $flags ( integer )</dt> 
<dd>How to add the table to table $table_a. <p>When $flags == &quot;APR::Const::OVERLAP_TABLES_SET&quot;, if another element already exists with the same key, this will over-write the old data.</p> <p>When $flags == &quot;APR::Const::OVERLAP_TABLES_MERGE&quot;, the key/value pair from $table_b is added, regardless of whether there is another element with the same key in $table_a.</p> </dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Access the constants via:</p>

<pre>  use APR::Const -compile qw(:table);
</pre>
<p>or an explicit:</p>

<pre>  use APR::Const -compile qw(OVERLAP_TABLES_SET OVERLAP_TABLES_MERGE);
</pre>
<p>This function is highly optimized, and uses less memory and CPU cycles than a function that just loops through table $table_b calling other functions.</p>
<p>Conceptually, overlap() does this:</p>

<pre>  apr_array_header_t *barr = apr_table_elts(b);
  apr_table_entry_t *belt = (apr_table_entry_t *)barr-E&lt;gt&gt;elts;
  int i;
  
  for (i = 0; i &lt; barr-&gt;nelts; ++i) {
      if (flags &amp; APR_OVERLAP_TABLES_MERGE) {
          apr_table_mergen(a, belt[i].key, belt[i].val);
      }
      else {
          apr_table_setn(a, belt[i].key, belt[i].val);
      }
  }
</pre>
<p>Except that it is more efficient (less space and cpu-time) especially when $table_b has many elements.</p>
<p>Notice the assumptions on the keys and values in $table_b -- they must be in an ancestor of $table_a's pool. In practice $table_b and $table_a are usually from the same pool.</p>
<p>Examples:</p>
<ul> <li>&quot;APR::Const::OVERLAP_TABLES_SET&quot; <p>Start with table $base:</p>  <pre>  foo =&gt; &quot;one&quot;
  foo =&gt; &quot;two&quot;
  bar =&gt; &quot;beer&quot;
    </pre> <p>and table $add:</p>  <pre>  foo =&gt; &quot;three&quot;
    </pre> <p>which is done by:</p>  <pre>  use APR::Const    -compile =&gt; ':table';
  my $base = APR::Table::make($r-&gt;pool, TABLE_SIZE);
  my $add  = APR::Table::make($r-&gt;pool, TABLE_SIZE);
  
  $base-&gt;set(bar =&gt; 'beer');
  $base-&gt;set(foo =&gt; 'one');
  $base-&gt;add(foo =&gt; 'two');
  
  $add-&gt;set(foo =&gt; 'three');
    </pre> <p>Now overlap using &quot;APR::Const::OVERLAP_TABLES_SET&quot;:</p>  <pre>  $base-&gt;overlap($add, APR::Const::OVERLAP_TABLES_SET);
    </pre> <p>Now table $add is unmodified and table $base contains:</p>  <pre>  foo =&gt; &quot;three&quot;
  bar =&gt; &quot;beer&quot;
    </pre> <p>The value from table &quot;add&quot; has overwritten all previous values for the same key both had (<i>foo</i>). This is the same as doing overlay() followed by compress() with &quot;APR::Const::OVERLAP_TABLES_SET&quot;.</p> </li> <li>&quot;APR::Const::OVERLAP_TABLES_MERGE&quot; <p>Start with table $base:</p>  <pre>  foo =&gt; &quot;one&quot;
  foo =&gt; &quot;two&quot;
    </pre> <p>and table $add:</p>  <pre>  foo =&gt; &quot;three&quot;
  bar =&gt; &quot;beer&quot;
    </pre> <p>which is done by:</p>  <pre>  use APR::Const    -compile =&gt; ':table';
  my $base = APR::Table::make($r-&gt;pool, TABLE_SIZE);
  my $add  = APR::Table::make($r-&gt;pool, TABLE_SIZE);
  
  $base-&gt;set(foo =&gt; 'one');
  $base-&gt;add(foo =&gt; 'two');
  
  $add-&gt;set(foo =&gt; 'three');
  $add-&gt;set(bar =&gt; 'beer');
    </pre> <p>Now overlap using &quot;APR::Const::OVERLAP_TABLES_MERGE&quot;:</p>  <pre>  $base-&gt;overlap($add, APR::Const::OVERLAP_TABLES_MERGE);
    </pre> <p>Now table $add is unmodified and table $base contains:</p>  <pre>  foo =&gt; &quot;one, two, three&quot;
  bar =&gt; &quot;beer&quot;
    </pre> <p>Values from both tables for the same key were merged into one value. This is the same as doing overlay() followed by compress() with &quot;APR::Const::OVERLAP_TABLES_MERGE&quot;.</p> </li>
</ul> <h3>&quot;overlay&quot;</h3>
<p>Merge two tables into one new table. The resulting table may have more than one value for the same key.</p>

<pre>  $table = $table_base-&gt;overlay($table_overlay, $p);
</pre>
<dl> 
<dt>obj: $table_base ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to add at the end of the new table.</dd> 
<dt>arg1: $table_overlay ( &quot;APR::Table object&quot; )</dt> 
<dd>The first table to put in the new table.</dd> 
<dt>arg2: $p ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to use for the new table.</dd> 
<dt>ret: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>A new table containing all of the data from the two passed in.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples:</p>
<dl> 
<dt>•</dt> 
<dd>Start with table $base:  <pre>  foo =&gt; &quot;one&quot;
  foo =&gt; &quot;two&quot;
  bar =&gt; &quot;beer&quot;
    </pre> <p>and table $add:</p>  <pre>  foo =&gt; &quot;three&quot;
    </pre> <p>which is done by:</p>  <pre>  use APR::Const    -compile =&gt; ':table';
  my $base = APR::Table::make($r-&gt;pool, TABLE_SIZE);
  my $add  = APR::Table::make($r-&gt;pool, TABLE_SIZE);
  
  $base-&gt;set(bar =&gt; 'beer');
  $base-&gt;set(foo =&gt; 'one');
  $base-&gt;add(foo =&gt; 'two');
  
  $add-&gt;set(foo =&gt; 'three');
    </pre> <p>Now overlay using &quot;APR::Const::OVERLAP_TABLES_SET&quot;:</p>  <pre>  my $overlay = $base-&gt;overlay($add, APR::Const::OVERLAP_TABLES_SET);
    </pre> <p>That resulted in a new table $overlay (tables &quot;add&quot; and $base are unmodified) which contains:</p>  <pre>  foo =&gt; &quot;one&quot;
  foo =&gt; &quot;two&quot;
  foo =&gt; &quot;three&quot;
  bar =&gt; &quot;beer&quot;
    </pre> </dd>
</dl> <h3>&quot;set&quot;</h3>
<p>Add a key/value pair to a table, if another element already exists with the same key, this will over-write the old data.</p>

<pre>  $table-&gt;set($key, $val);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to add the data to.</dd> 
<dt>arg1: $key ( string )</dt> 
<dd>The key to use.</dd> 
<dt>arg2: $val ( string )</dt> 
<dd>The value to add.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>When adding data, this function makes a copy of both the key and the value.</p> <h3>&quot;unset&quot;</h3>
<p>Remove data from the table.</p>

<pre>  $table-&gt;unset($key);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
<dd>The table to remove data from.</dd> 
<dt>arg1: $key ( string )</dt> 
<dd>The key of the data being removed.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h2>TIE Interface</h2>
<p>&quot;APR::Table&quot; also implements a tied interface, so you can work with the $table object as a hash reference.</p>
<p>The following tied-hash function are supported: &quot;FETCH&quot;, &quot;STORE&quot;, &quot;DELETE&quot;, &quot;CLEAR&quot;, &quot;EXISTS&quot;, &quot;FIRSTKEY&quot;, &quot;NEXTKEY&quot; and &quot;DESTROY&quot;.</p>
<p>Note regarding the use of values(). &quot;APR::Table&quot; can hold more than one key-value pair sharing the same key, so when using a table through the tied interface, the first entry found with the right key will be used, completely disregarding possible other entries with the same key. With Perl 5.8.0 and higher values() will correctly list values the corresponding to the list generated by keys(). That doesn't work with Perl 5.6. Therefore to portably iterate over the key-value pairs, use each() (which fully supports multivalued keys), or &quot;APR::Table::do&quot;.</p> <h3>&quot;EXISTS&quot;</h3>
<pre>  $ret = $table-&gt;EXISTS($key);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
 
<dt>arg1: $key ( string )</dt> 
 
<dt>ret: $ret ( integer )</dt> 
<dd>true or false</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;CLEAR&quot;</h3>
<pre>  $table-&gt;CLEAR();
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;STORE&quot;</h3>
<pre>  $table-&gt;STORE($key, $val);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
 
<dt>arg1: $key ( string )</dt> 
 
<dt>arg2: $val ( string )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;DELETE&quot;</h3>
<pre>  $table-&gt;DELETE($key);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
 
<dt>arg1: $key ( string )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;FETCH&quot;</h3>
<pre>  $ret = $table-&gt;FETCH($key);
</pre>
<dl> 
<dt>obj: $table ( &quot;APR::Table object&quot; )</dt> 
 
<dt>arg1: $key ( string )</dt> 
 
<dt>ret: $ret ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>When iterating through the table's entries with each(), &quot;FETCH&quot; will return the current value of a multivalued key. For example:</p>

<pre>  $table-&gt;add(&quot;a&quot; =&gt; 1);
  $table-&gt;add(&quot;b&quot; =&gt; 2);
  $table-&gt;add(&quot;a&quot; =&gt; 3);
  
  ($k, $v) = each %$table; # (a, 1)
  print $table-&gt;{a};       # prints 1
  
  ($k, $v) = each %$table; # (b, 2)
  print $table-&gt;{a};       # prints 1
  
  ($k, $v) = each %$table; # (a, 3)
  print $table-&gt;{a};       # prints 3 !!!
  
  ($k, $v) = each %$table; # (undef, undef)
  print $table-&gt;{a};       # prints 1
</pre> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
