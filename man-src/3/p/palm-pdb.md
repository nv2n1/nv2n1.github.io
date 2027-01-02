---
title: "Palm::PDB(3)"
name: "palm-pdb"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palm-pdb/"
description: "Palm::PDB – Parse Palm database files"
---

<p>Palm::PDB – Parse Palm database files</p> <h2>VERSION</h2>
<p>This document describes version 1.400 of Palm::PDB, released March 7, 2015 as part of Palm-PDB version 1.400.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Palm::PDB;
    use SomeHelperClass;
    $pdb = Palm::PDB-&gt;new;
    $pdb-&gt;Load("myfile.pdb");
    # Manipulate records in $pdb
    $pdb-&gt;Write("myotherfile.pdb");
(Note: yes, you do want to use "Palm::PDB", even if you're dealing with some other type of database. $pdb will be reblessed to the appropriate type by "$pdb-&gt;Load".)</code></pre><h2>DESCRIPTION</h2>
<p>The Palm::PDB module provides a framework for reading and writing database files for use on PalmOS devices such as the PalmPilot. It can read and write both Palm Database (&quot;.pdb&quot;) and Palm Resource (&quot;.prc&quot;) files.</p>
<p>By itself, the PDB module is not terribly useful; it is intended to be used in conjunction with supplemental modules for specific types of databases, such as Palm::Raw or Palm::Memo.</p>
<p>The Palm::PDB module encapsulates the common work of parsing the structure of a Palm database. The <b>Load()</b> function reads the file, then passes the individual chunks (header, records, etc.) to application-specific functions for processing. Similarly, the <b>Write()</b> function calls application-specific functions to get the individual chunks, then writes them to a file.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $new = Palm::PDB-&gt;new;
</pre>
<p>Creates a new PDB. $new is a reference to an anonymous hash. Some of its elements have special significance. See <b>Load()</b>.</p> <h3>RegisterPDBHandlers</h3>
<pre>  &amp;Palm::PDB::RegisterPDBHandlers(&quot;classname&quot;, typespec...);
</pre>
<p>Typically:</p>

<pre>  &amp;Palm::PDB::RegisterPDBHandlers(__PACKAGE__,
        [ &quot;FooB&quot;, &quot;DATA&quot; ],
        );
</pre>
<p>The $pdb-&gt;<b>Load()</b> method acts as a virtual constructor. When it reads the header of a &quot;.pdb&quot; file, it looks up the file's creator and type in a set of tables, and reblesses $pdb into a class capable of parsing the application-specific parts of the file (AppInfo block, records, etc.)</p>
<p><b>RegisterPDBHandlers()</b> adds entries to these tables; it says that any file whose creator and/or type match any of the <i>typespec</i>s (there may be several) should be reblessed into the class <i>classname</i>.</p>
<p>Note that <b>RegisterPDBHandlers()</b> applies only to record databases (&quot;.pdb&quot; files). For resource databases, see <b>RegisterPRCHandlers()</b>.</p>
<p><b>RegisterPDBHandlers()</b> is typically called in the <b>import()</b> function of a helper class. In this case, the class is registering itself, and it is simplest just to use &quot;__PACKAGE__&quot; for the package name:</p>

<pre>    package PalmFoo;
    use Palm::PDB;
    sub import
    {
        &amp;Palm::PDB::RegisterPDBHandlers(__PACKAGE__,
            [ &quot;FooZ&quot;, &quot;DATA&quot; ]
            );
    }
</pre>
<p>A <i>typespec</i> can be either a string, or an anonymous array with two elements. If it is an anonymous array, then the first element is the file's creator; the second element is its type. If a <i>typespec</i> is a string, it is equivalent to specifying that string as the database's creator, and a wildcard as its type.</p>
<p>The creator and type should be either four-character strings, or the empty string. An empty string represents a wildcard. Thus:</p>

<pre>    &amp;Palm::PDB::RegisterPDBHandlers(&quot;MyClass&quot;,
        [ &quot;fOOf&quot;, &quot;DATA&quot; ],
        [ &quot;BarB&quot;, &quot;&quot; ],
        [ &quot;&quot;, &quot;BazQ&quot; ],
        &quot;Fred&quot;
        );
</pre>
<p>Class MyClass will handle:</p>
<ul> <li>Databases whose creator is &quot;fOOf&quot; and whose type is &quot;DATA&quot;.</li> <li>Databases whose creator is &quot;BarB&quot;, of any type.</li> <li>Databases with any creator whose type is &quot;BazQ&quot;.</li> <li>Databases whose creator is &quot;Fred&quot;, of any type.</li>
</ul> <h3>RegisterPRCHandlers</h3>
<pre>  &amp;Palm::PDB::RegisterPRCHandlers(&quot;classname&quot;, typespec...);
</pre>
<p>Typically:</p>

<pre>  &amp;Palm::PDB::RegisterPRCHandlers(__PACKAGE__,
        [ &quot;FooZ&quot;, &quot;CODE&quot; ],
        );
</pre>
<p><b>RegisterPRCHandlers()</b> is similar to <b>RegisterPDBHandlers()</b>, but specifies a class to handle resource database (&quot;.prc&quot;) files.</p>
<p>A class for parsing applications should begin with:</p>

<pre>    package PalmApps;
    use Palm::PDB;
    sub import
    {
        &amp;Palm::PDB::RegisterPRCHandlers(__PACKAGE__,
            [ &quot;&quot;, &quot;appl&quot; ]
            );
    }
</pre> <h3>Load</h3>
<pre>  $pdb-&gt;Load($filename);
</pre>
<p>Reads the file $filename, parses it, reblesses $pdb to the appropriate class, and invokes appropriate methods to parse the application-specific parts of the database (see &quot;HELPER CLASS METHODS&quot;).</p>
<p>$filename may also be an open file handle (as long as it's seekable). This allows for manipulating databases in memory structures.</p>
<p><b>Load()</b> uses the <i>typespec</i>s given to <b>RegisterPDBHandlers()</b> and <b>RegisterPRCHandlers()</b> when deciding how to rebless $pdb. For record databases, it uses the <i>typespec</i>s passed to <b>RegisterPDBHandlers()</b>, and for resource databases, it uses the <i>typespec</i>s passed to <b>RegisterPRCHandlers()</b>.</p>
<p><b>Load()</b> looks for matching <i>typespec</i>s in the following order, from most to least specific:</p>
<dl> 
<dt>1.</dt> 
<dd>A <i>typespec</i> that specifies both the database's creator and its type exactly.</dd> 
<dt>2.</dt> 
<dd>A <i>typespec</i> that specifies the database's type and has a wildcard for the creator (this is rarely used).</dd> 
<dt>3.</dt> 
<dd>A <i>typespec</i> that specifies the database's creator and has a wildcard for the type.</dd> 
<dt>4.</dt> 
<dd>A <i>typespec</i> that has wildcards for both the creator and type.</dd>
</dl>
<p>Thus, if the database has creator &quot;FooZ&quot; and type &quot;DATA&quot;, <b>Load()</b> will first look for &quot;FooZ&quot;/&quot;DATA&quot;, then &quot;&quot;/&quot;DATA&quot;, then &quot;FooZ&quot;/&quot;&quot;, and finally will fall back on &quot;&quot;/&quot;&quot; (the universal default).</p>
<p>After <b>Load()</b> returns, $pdb may contain the following fields:</p>
<dl> 
<dt>$pdb-&gt;{&quot;name&quot;}</dt> 
<dd>The name of the database.</dd> 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;ResDB&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;ReadOnly&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;AppInfoDirty&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;Backup&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;OKToInstallNewer&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;ResetAfterInstall&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;CopyPrevention&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;Stream&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;Hidden&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;LaunchableData&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;Recyclable&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;Bundle&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;attributes&quot;}{&quot;Open&quot;}</dt> 
<dd>These are the attribute flags from the database header. Each is true iff the corresponding flag is set. <p>The &quot;LaunchableData&quot; attribute is set on PQAs.</p> </dd> 
<dt>$pdb-&gt;{&quot;version&quot;}</dt> 
<dd>The database's version number. An integer.</dd> 
<dt>$pdb-&gt;{&quot;ctime&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;mtime&quot;}</dt> 
 
<dt>$pdb-&gt;{&quot;baktime&quot;}</dt> 
<dd>The database's creation time, last modification time, and time of last backup, in Unix &quot;time_t&quot; format (seconds since Jan. 1, 1970).</dd> 
<dt>$pdb-&gt;{&quot;modnum&quot;}</dt> 
<dd>The database's modification number. An integer.</dd> 
<dt>$pdb-&gt;{&quot;type&quot;}</dt> 
<dd>The database's type. A four-character string.</dd> 
<dt>$pdb-&gt;{&quot;creator&quot;}</dt> 
<dd>The database's creator. A four-character string.</dd> 
<dt>$pdb-&gt;{&quot;uniqueIDseed&quot;}</dt> 
<dd>The database's unique ID seed. An integer.</dd> 
<dt>$pdb-&gt;{&quot;2NULs&quot;}</dt> 
<dd>The two NUL bytes that appear after the record index and the AppInfo block. Included here because every once in a long while, they are not NULs, for some reason.</dd> 
<dt>$pdb-&gt;{&quot;appinfo&quot;}</dt> 
<dd>The AppInfo block, as returned by the $pdb-&gt;<b>ParseAppInfoBlock()</b> helper method.</dd> 
<dt>$pdb-&gt;{&quot;sort&quot;}</dt> 
<dd>The sort block, as returned by the $pdb-&gt;<b>ParseSortBlock()</b> helper method.</dd> 
<dt>@{$pdb-&gt;{&quot;records&quot;}}</dt> 
<dd>The list of records in the database, as returned by the $pdb-&gt;<b>ParseRecord()</b> helper method. Resource databases do not have this.</dd> 
<dt>@{$pdb-&gt;{&quot;resources&quot;}}</dt> 
<dd>The list of resources in the database, as returned by the $pdb-&gt;<b>ParseResource()</b> helper method. Record databases do not have this.</dd>
</dl>
<p>All of these fields may be set by hand, but should conform to the format given above.</p> <h3>Write</h3>
<pre>  $pdb-&gt;Write($filename);
</pre>
<p>Invokes methods in helper classes to get the application-specific parts of the database, then writes the database to the file $filename.</p>
<p>$filename may also be an open file handle (as long as it's seekable). This allows for manipulating databases in memory structures.</p>
<p><b>Write()</b> uses the following helper methods:</p>
<dl> 
<dt><b>PackAppInfoBlock()</b></dt> 
 
<dt><b>PackSortBlock()</b></dt> 
 
<dt><b>PackResource()</b> or <b>PackRecord()</b></dt> 

</dl>
<p>See also &quot;HELPER CLASS METHODS&quot;.</p> <h3>new_Record</h3>
<pre>  $record = Palm::PDB-&gt;new_Record();
</pre>
<p>Creates a new record, with the bare minimum needed:</p>

<pre>        $record-&gt;{'category'}
        $record-&gt;{'attributes'}{'Dirty'}
        $record-&gt;{'id'}
</pre>
<p>The ``Dirty'' attribute is originally set, since this function will usually be called to create records to be added to a database.</p>
<p>&quot;new_Record&quot; does <b>not</b> add the new record to a PDB. For that, you want &quot;append_Record&quot;.</p> <h3>is_Dirty</h3>
<pre>  $pdb-&gt;Write( $fname ) if $pdb-&gt;is_Dirty();
</pre>
<p>Returns non-zero if any of the in-memory elements of the database have been changed. This includes changes via function calls (any call that changes the $pdb's &quot;last modification&quot; time) as well as testing the &quot;dirty&quot; status of attributes where possible (i.e. AppInfo, records, but not resource entries).</p> <h3>append_Record</h3>
<pre>  $record  = $pdb-&gt;append_Record;
  $record2 = $pdb-&gt;append_Record($record1);
</pre>
<p>If called without any arguments, creates a new record with <b>new_Record()</b>, and appends it to $pdb.</p>
<p>If given a reference to a record, appends that record to @{$pdb-&gt;{records}}.</p>
<p>Returns a reference to the newly-appended record.</p>
<p>This method updates $pdb's &quot;last modification&quot; time.</p> <h3>new_Resource</h3>
<pre>  $resource = Palm::PDB-&gt;new_Resource();
</pre>
<p>Creates a new resource and initializes</p>

<pre>        $resource-&gt;{type}
        $resource-&gt;{id}
</pre> <h3>append_Resource</h3>
<pre>  $resource  = $pdb-&gt;append_Resource;
  $resource2 = $pdb-&gt;append_Resource($resource1);
</pre>
<p>If called without any arguments, creates a new resource with <b>new_Resource()</b>, and appends it to $pdb.</p>
<p>If given a reference to a resource, appends that resource to @{$pdb-&gt;{resources}}.</p>
<p>Returns a reference to the newly-appended resource.</p>
<p>This method updates $pdb's &quot;last modification&quot; time.</p> <h3>findRecordByID</h3>
<pre>  $record = $pdb-&gt;findRecordByID($id);
</pre>
<p>Looks through the list of records in $pdb, and returns a reference to the record with ID $id, or the undefined value if no such record was found.</p> <h3>delete_Record</h3>
<pre>  $pdb-&gt;delete_Record($record, $expunge);
</pre>
<p>Marks $record for deletion, so that it will be deleted from the database at the next sync.</p>
<p>If $expunge is false or omitted, the record will be marked for deletion with archival. If $expunge is true, the record will be marked for deletion without archival.</p>
<p>This method updates $pdb's &quot;last modification&quot; time.</p> <h3>remove_Record</h3>
<pre>        for (@{ $pdb-&gt;{'records'} })
        {
                $pdb-&gt;remove_Record( $_ ) if $_-&gt;{attributes}{deleted};
        }
</pre>
<p>Removes $record from the database. This differs from &quot;delete_Record&quot; in that it's an actual deletion rather than just setting a flag.</p>
<p>This method updates $pdb's &quot;last modification&quot; time.</p> <h2>HELPER CLASS METHODS</h2>
<p>&quot;$pdb-&gt;Load()&quot; reblesses $pdb into a new class. This helper class is expected to convert raw data from the database into parsed representations of it, and vice-versa.</p>
<p>A helper class must have all of the methods listed below. The Palm::Raw class is useful if you don't want to define all of the required methods.</p> <h3>ParseAppInfoBlock</h3>
<pre>  $appinfo = $pdb-&gt;ParseAppInfoBlock($buf);
</pre>
<p>$buf is a string of raw data. <b>ParseAppInfoBlock()</b> should parse this data and return it, typically in the form of a reference to an object or to an anonymous hash.</p>
<p>This method will not be called if the database does not have an AppInfo block.</p>
<p>The return value from <b>ParseAppInfoBlock()</b> will be accessible as &quot;$pdb-&gt;{appinfo}&quot;.</p> <h3>PackAppInfoBlock</h3>
<pre>  $buf = $pdb-&gt;PackAppInfoBlock();
</pre>
<p>This is the converse of <b>ParseAppInfoBlock()</b>. It takes $pdb's AppInfo block, &quot;$pdb-&gt;{appinfo}&quot;, and returns a string of binary data that can be written to the database file.</p> <h3>ParseSortBlock</h3>
<pre>  $sort = $pdb-&gt;ParseSortBlock($buf);
</pre>
<p>$buf is a string of raw data. <b>ParseSortBlock()</b> should parse this data and return it, typically in the form of a reference to an object or to an anonymous hash.</p>
<p>This method will not be called if the database does not have a sort block.</p>
<p>The return value from <b>ParseSortBlock()</b> will be accessible as &quot;$pdb-&gt;{sort}&quot;.</p> <h3>PackSortBlock</h3>
<pre>  $buf = $pdb-&gt;PackSortBlock();
</pre>
<p>This is the converse of <b>ParseSortBlock()</b>. It takes $pdb's sort block, &quot;$pdb-&gt;{sort}&quot;, and returns a string of raw data that can be written to the database file.</p> <h3>ParseRecord</h3>
<pre>  $record = $pdb-&gt;ParseRecord(
          offset         =&gt; $offset,    # Record's offset in file
          attributes     =&gt;             # Record attributes
              {
                expunged =&gt; bool,       # True iff expunged
                dirty    =&gt; bool,       # True iff dirty
                deleted  =&gt; bool,       # True iff deleted
                private  =&gt; bool,       # True iff private
                archive  =&gt; bool,       # True iff to be archived
              },
          category       =&gt; $category,  # Record's category number
          id             =&gt; $id,        # Record's unique ID
          data           =&gt; $buf,       # Raw record data
        );
</pre>
<p><b>ParseRecord()</b> takes the arguments listed above and returns a parsed representation of the record, typically as a reference to a record object or anonymous hash.</p>
<p>The output from <b>ParseRecord()</b> will be appended to &quot;@{$pdb-&gt;{records}}&quot;. The records appear in this list in the same order as they appear in the file.</p>
<p>$offset argument is not normally useful, but is included for completeness.</p>
<p>The fields in %$attributes are boolean values. They are true iff the record has the corresponding flag set.</p>
<p>$category is an integer in the range 0-15, which indicates which category the record belongs to. This is normally an index into a table given at the beginning of the AppInfo block.</p>
<p>A typical <b>ParseRecord()</b> method has this general form:</p>

<pre>    sub ParseRecord
    {
        my $self = shift
        my %record = @_;
        # Parse $self-&gt;{data} and put the fields into new fields in
        # $self.
        delete $record{data};           # No longer useful
        return \%record;
    }
</pre> <h3>PackRecord</h3>
<pre>  $buf = $pdb-&gt;PackRecord($record);
</pre>
<p>The converse of <b>ParseRecord()</b>. <b>PackRecord()</b> takes a record as returned by <b>ParseRecord()</b> and returns a string of raw data that can be written to the database file.</p>
<p><b>PackRecord()</b> is never called when writing a resource database.</p> <h3>ParseResource</h3>
<pre>  $record = $pdb-&gt;ParseResource(
          type   =&gt; $type,              # Resource type
          id     =&gt; $id,                # Resource ID
          offset =&gt; $offset,            # Resource's offset in file
          data   =&gt; $buf,               # Raw resource data
        );
</pre>
<p><b>ParseResource()</b> takes the arguments listed above and returns a parsed representation of the resource, typically as a reference to a resource object or anonymous hash.</p>
<p>The output from <b>ParseResource()</b> will be appended to &quot;@{$pdb-&gt;{resources}}&quot;. The resources appear in this list in the same order as they appear in the file.</p>
<p>$type is a four-character string giving the resource's type.</p>
<p>$id is an integer that uniquely identifies the resource amongst others of its type.</p>
<p>$offset is not normally useful, but is included for completeness.</p> <h3>PackResource</h3>
<pre>  $buf = $pdb-&gt;PackResource($resource);
</pre>
<p>The converse of <b>ParseResource()</b>. <b>PackResource()</b> takes a resource as returned by <b>PackResource()</b> and returns a string of raw data that can be written to the database file.</p>
<p><b>PackResource()</b> is never called when writing a record database.</p> <h2>SEE ALSO</h2>
<p>Palm::Raw</p>
<p>Palm::Address</p>
<p>Palm::Datebook</p>
<p>Palm::Mail</p>
<p>Palm::Memo</p>
<p>Palm::ToDo</p>
<p><i>Palm Database Files</i>, in the ColdSync distribution.</p>
<p>The Virtual Constructor (aka Factory Method) pattern is described in <i>Design Patterns</i>, by Erich Gamma <i>et al.</i>, Addison-Wesley.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Palm::PDB requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>These functions die too easily. They should return an error code.</p>
<p>Database manipulation is still an arcane art.</p>
<p>It may be possible to parse sort blocks further.</p> <h2>AUTHORS</h2>
<p>Andrew Arensburger &quot;&lt;arensb AT ooblick.com&gt;&quot;</p>
<p>Currently maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Palm-PDB AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Palm-PDB&gt;.</p>
<p>You can follow or contribute to Palm-PDB's development at &lt;https://github.com/madsen/Palm-PDB&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Andrew Arensburger.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
