---
title: "MARC::File::USMARC(3)"
name: "marc-file-usmarc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-file-usmarc/"
description: "MARC::File::USMARC – USMARC-specific file handling"
---

<p>MARC::File::USMARC – USMARC-specific file handling</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::File::USMARC;
    my $file = MARC::File::USMARC-&gt;in( $filename );
    while ( my $marc = $file-&gt;next() ) {
        # Do something
    }
    $file-&gt;close();
    undef $file;</code></pre><h2>EXPORT</h2>
<p>None.</p> <h2>METHODS</h2> <h3>decode( $string [, \&amp;filter_func ] )</h3>
<p>Constructor for handling data from a USMARC file. This function takes care of all the tag directory parsing &amp; mangling.</p>
<p>Any warnings or coercions can be checked in the &quot;warnings()&quot; function.</p>
<p>The $filter_func is an optional reference to a user-supplied function that determines on a tag-by-tag basis if you want the tag passed to it to be put into the MARC record. The function is passed the tag number and the raw tag data, and must return a boolean. The return of a true value tells MARC::File::USMARC::decode that the tag should get put into the resulting MARC record.</p>
<p>For example, if you only want title and subject tags in your MARC record, try this:</p>

<pre>    sub filter {
        my ($tagno,$tagdata) = @_;
        return ($tagno == 245) || ($tagno &gt;= 600 &amp;&amp; $tagno &lt;= 699);
    }
    my $marc = MARC::File::USMARC-&gt;decode( $string, \&amp;filter );
</pre>
<p>Why would you want to do such a thing? The big reason is that creating fields is processor-intensive, and if your program is doing read-only data analysis and needs to be as fast as possible, you can save time by not creating fields that you'll be ignoring anyway.</p>
<p>Another possible use is if you're only interested in printing certain tags from the record, then you can filter them when you read from disc and not have to delete unwanted tags yourself.</p> <h3><b>update_leader()</b></h3>
<p>If any changes get made to the MARC record, the first 5 bytes of the leader (the length) will be invalid. This function updates the leader with the correct length of the record as it would be if written out to a file.</p> <h3><b>_build_tag_directory()</b></h3>
<p>Function for internal use only: Builds the tag directory that gets put in front of the data in a MARC record.</p>
<p>Returns two array references, and two lengths: The tag directory, and the data fields themselves, the length of all data (including the Leader that we expect will be added), and the size of the Leader and tag directory.</p> <h3><b>encode()</b></h3>
<p>Returns a string of characters suitable for writing out to a USMARC file, including the leader, directory and all the fields.</p> <h2>RELATED MODULES</h2>
<p>MARC::Record</p> <h2>TODO</h2>
<p>Make some sort of autodispatch so that you don't have to explicitly specify the MARC::File::X subclass, sort of like how DBI knows to use DBD::Oracle or DBD::Mysql.</p>
<p>Create a toggle-able option to check inside the field data for end of field characters. Presumably it would be good to have it turned on all the time, but it's nice to be able to opt out if you don't want to take the performance hit.</p> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy@petdance.com&gt;&quot;</p>
