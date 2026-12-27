---
title: "DBM_Filter(3)"
name: "dbm_filter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm_filter/"
description: "DBM_Filter – Filter DBM keys/values"
---

<p>DBM_Filter -- Filter DBM keys/values</p> <h2>SYNOPSIS</h2>
<pre><code>    use DBM_Filter ;
    use SDBM_File; # or DB_File, GDBM_File, NDBM_File, or ODBM_File
    $db = tie %hash, ...
    $db-&gt;Filter_Push(Fetch =&gt; sub {...},
                     Store =&gt; sub {...});
    $db-&gt;Filter_Push('my_filter1');
    $db-&gt;Filter_Push('my_filter2', params...);
    $db-&gt;Filter_Key_Push(...) ;
    $db-&gt;Filter_Value_Push(...) ;
    $db-&gt;Filter_Pop();
    $db-&gt;Filtered();
    package DBM_Filter::my_filter1;
    sub Store { ... }
    sub Fetch { ... }
    1;
    package DBM_Filter::my_filter2;
    sub Filter
    {
        my @opts = @_;
        ...
        return (
            sub Store { ... },
            sub Fetch { ... } );
    }
    1;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface that allows filters to be applied to tied Hashes associated with DBM files. It builds on the DBM Filter hooks that are present in all the *DB*_File modules included with the standard Perl source distribution from version 5.6.1 onwards. In addition to the *DB*_File modules distributed with Perl, the BerkeleyDB module, available on CPAN, supports the DBM Filter hooks. See perldbmfilter for more details on the DBM Filter hooks.</p> <h2>What is a DBM Filter?</h2>
<p>A DBM Filter allows the keys and/or values in a tied hash to be modified by some user-defined code just before it is written to the DBM file and just after it is read back from the DBM file. For example, this snippet of code</p>

<pre>    $some_hash{&quot;abc&quot;} = 42;
</pre>
<p>could potentially trigger two filters, one for the writing of the key &quot;abc&quot; and another for writing the value 42. Similarly, this snippet</p>

<pre>    my ($key, $value) = each %some_hash
</pre>
<p>will trigger two filters, one for the reading of the key and one for the reading of the value.</p>
<p>Like the existing DBM Filter functionality, this module arranges for the $_ variable to be populated with the key or value that a filter will check. This usually means that most DBM filters tend to be very short.</p> <h3>So what's new?</h3>
<p>The main enhancements over the standard DBM Filter hooks are:</p>
<ul> <li>A cleaner interface.</li> <li>The ability to easily apply multiple filters to a single DBM file.</li> <li>The ability to create &quot;canned&quot; filters. These allow commonly used filters to be packaged into a stand-alone module.</li>
</ul> <h2>METHODS</h2>
<p>This module will arrange for the following methods to be available via the object returned from the &quot;tie&quot; call.</p> <h3>$db-&gt;<b>Filter_Push()</b> / $db-&gt;<b>Filter_Key_Push()</b> / $db-&gt;<b>Filter_Value_Push()</b></h3>
<p>Add a filter to filter stack for the database, $db. The three formats vary only in whether they apply to the DBM key, the DBM value or both.</p>
<dl> 
<dt>Filter_Push</dt> 
<dd>The filter is applied to <i>both</i> keys and values.</dd> 
<dt>Filter_Key_Push</dt> 
<dd>The filter is applied to the key <i>only</i>.</dd> 
<dt>Filter_Value_Push</dt> 
<dd>The filter is applied to the value <i>only</i>.</dd>
</dl> <h3>$db-&gt;<b>Filter_Pop()</b></h3>
<p>Removes the last filter that was applied to the DBM file associated with $db, if present.</p> <h3>$db-&gt;<b>Filtered()</b></h3>
<p>Returns TRUE if there are any filters applied to the DBM associated with $db. Otherwise returns FALSE.</p> <h2>Writing a Filter</h2>
<p>Filters can be created in two main ways</p> <h3>Immediate Filters</h3>
<p>An immediate filter allows you to specify the filter code to be used at the point where the filter is applied to a dbm. In this mode the Filter_*_Push methods expects to receive exactly two parameters.</p>

<pre>    my $db = tie %hash, 'SDBM_File', ...
    $db-&gt;Filter_Push( Store =&gt; sub { },
                      Fetch =&gt; sub { });
</pre>
<p>The code reference associated with &quot;Store&quot; will be called before any key/value is written to the database and the code reference associated with &quot;Fetch&quot; will be called after any key/value is read from the database.</p>
<p>For example, here is a sample filter that adds a trailing NULL character to all strings before they are written to the DBM file, and removes the trailing NULL when they are read from the DBM file</p>

<pre>    my $db = tie %hash, 'SDBM_File', ...
    $db-&gt;Filter_Push( Store =&gt; sub { $_ .= &quot;\x00&quot; ; },
                      Fetch =&gt; sub { s/\x00$// ;    });
</pre>
<p>Points to note:</p>
<dl> 
<dt>1.</dt> 
<dd>Both the Store and Fetch filters manipulate $_.</dd>
</dl> <h3>Canned Filters</h3>
<p>Immediate filters are useful for one-off situations. For more generic problems it can be useful to package the filter up in its own module.</p>
<p>The usage is for a canned filter is:</p>

<pre>    $db-&gt;Filter_Push(&quot;name&quot;, params)
</pre>
<p>where</p>
<dl> 
<dt>&quot;name&quot;</dt> 
<dd>is the name of the module to load. If the string specified does not contain the package separator characters &quot;::&quot;, it is assumed to refer to the full module name &quot;DBM_Filter::name&quot;. This means that the full names for canned filters, &quot;null&quot; and &quot;utf8&quot;, included with this module are:  <pre>    DBM_Filter::null
    DBM_Filter::utf8
    </pre> </dd> 
<dt>params</dt> 
<dd>any optional parameters that need to be sent to the filter. See the encode filter for an example of a module that uses parameters.</dd>
</dl>
<p>The module that implements the canned filter can take one of two forms. Here is a template for the first</p>

<pre>    package DBM_Filter::null ;
    use strict;
    use warnings;
    sub Store 
    {
        # store code here    
    }
    sub Fetch
    {
        # fetch code here
    }
    1;
</pre>
<p>Notes:</p>
<dl> 
<dt>1.</dt> 
<dd>The package name uses the &quot;DBM_Filter::&quot; prefix.</dd> 
<dt>2.</dt> 
<dd>The module <i>must</i> have both a Store and a Fetch method. If only one is present, or neither are present, a fatal error will be thrown.</dd>
</dl>
<p>The second form allows the filter to hold state information using a closure, thus:</p>

<pre>    package DBM_Filter::encoding ;
    use strict;
    use warnings;
    sub Filter
    {
        my @params = @_ ;
        ...
        return {
            Store   =&gt; sub { $_ = $encoding-&gt;encode($_) },
            Fetch   =&gt; sub { $_ = $encoding-&gt;decode($_) }
            } ;
    }
    1;
</pre>
<p>In this instance the &quot;Store&quot; and &quot;Fetch&quot; methods are encapsulated inside a &quot;Filter&quot; method.</p> <h2>Filters Included</h2>
<p>A number of canned filers are provided with this module. They cover a number of the main areas that filters are needed when interfacing with DBM files. They also act as templates for your own filters.</p>
<p>The filter included are:</p>
<ul> <li>utf8 <p>This module will ensure that all data written to the DBM will be encoded in UTF-8.</p> <p>This module needs the Encode module.</p> </li> <li>encode <p>Allows you to choose the character encoding will be store in the DBM file.</p> </li> <li>compress <p>This filter will compress all data before it is written to the database and uncompressed it on reading.</p> <p>This module needs Compress::Zlib.</p> </li> <li>int32 <p>This module is used when interoperating with a C/C++ application that uses a C int as either the key and/or value in the DBM file.</p> </li> <li>null <p>This module ensures that all data written to the DBM file is null terminated. This is useful when you have a perl script that needs to interoperate with a DBM file that a C program also uses. A fairly common issue is for the C application to include the terminating null in a string when it writes to the DBM file. This filter will ensure that all data written to the DBM file can be read by the C application.</p> </li>
</ul> <h2>NOTES</h2> <h3>Maintain Round Trip Integrity</h3>
<p>When writing a DBM filter it is <i>very</i> important to ensure that it is possible to retrieve all data that you have written when the DBM filter is in place. In practice, this means that whatever transformation is applied to the data in the Store method, the <i>exact</i> inverse operation should be applied in the Fetch method.</p>
<p>If you don't provide an exact inverse transformation, you will find that code like this will not behave as you expect.</p>

<pre>     while (my ($k, $v) = each %hash)
     {
         ...
     }
</pre>
<p>Depending on the transformation, you will find that one or more of the following will happen</p>
<dl> 
<dt>1.</dt> 
<dd>The loop will never terminate.</dd> 
<dt>2.</dt> 
<dd>Too few records will be retrieved.</dd> 
<dt>3.</dt> 
<dd>Too many will be retrieved.</dd> 
<dt>4.</dt> 
<dd>The loop will do the right thing for a while, but it will unexpectedly fail.</dd>
</dl> <h3>Don't mix filtered &amp; non-filtered data in the same database file.</h3>
<p>This is just a restatement of the previous section. Unless you are completely certain you know what you are doing, avoid mixing filtered &amp; non-filtered data.</p> <h2>EXAMPLE</h2>
<p>Say you need to interoperate with a legacy C application that stores keys as C ints and the values and null terminated UTF-8 strings. Here is how you would set that up</p>

<pre>    my $db = tie %hash, 'SDBM_File', ...
    $db-&gt;Filter_Key_Push('int32') ;
    $db-&gt;Filter_Value_Push('utf8');
    $db-&gt;Filter_Value_Push('null');
</pre> <h2>SEE ALSO</h2>
<p>&lt;DB_File&gt;, GDBM_File, NDBM_File, ODBM_File, SDBM_File, perldbmfilter</p> <h2>AUTHOR</h2>
<p>Paul Marquess &lt;pmqs@cpan.org&gt;</p>
