---
title: "MARC::File::MARCMaker(3)"
name: "marc-file-marcmaker"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-file-marcmaker/"
description: "MARC::File::MARCMaker – Work with MARCMaker/MARCBreaker records."
---

<p>MARC::File::MARCMaker -- Work with MARCMaker/MARCBreaker records.</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::File::MARCMaker;
    my $file = MARC::File::MARCMaker-&gt;in( $filename );
    while ( my $marc = $file-&gt;next() ) {
        # Do something
    }
    $file-&gt;close();
    undef $file;</code></pre><p>####################################################</p><pre><code>    use MARC::File::MARCMaker;
    ## reading with MARC::Batch
    my $batch = MARC::Batch-&gt;new( 'MARCMaker', $filename );
    my $record = $batch-&gt;next();
    ## or reading with MARC::File::MARCMaker explicitly
    my $file = MARC::File::MARCMaker-&gt;in( $filename );
    my $record = $file-&gt;next();
    ## output a single MARC::Record object in MARCMaker format (formatted plain text)
    #print $record-&gt;as_marcmaker(); #goal syntax
    print MARC::File::MARCMaker-&gt;encode($record); #current syntax</code></pre><h2>DESCRIPTION</h2>
<p>The MARC-File-MARCMaker distribution is an extension to the MARC-Record distribution for working with MARC21 data using the format used by the Library of Congress MARCMaker and MARCBreaker programs.</p>
<p>More information may be obtained here: &lt;http://www.loc.gov/marc/makrbrkr.html&gt;</p>
<p>You must have MARC::Record installed to use MARC::File::MARCMaker. In fact once you install the MARC-File-MARCMaker distribution you will most likely not use it directly, but will have an additional file format available to you when you use MARC::Batch.</p>
<p>This module is based on code from the original MARC.pm module, as well as the MARC::Record distribution's MARC::File::USMARC and MARC::File::MicroLIF modules.</p> <h3>DEVIATIONS FROM LC'S DOCUMENTATION</h3>
<p>LC's MARCMaker/MARCBreaker programs require files to have DOS line endings. This module should be capable of reading any type of line ending. It converts existing endings to &quot;\n&quot;, the endings of the platform.</p>
<p>Initial version may or may not work well with line breaks in the middle of a field.</p>
<p>MARCMaker version of the LDR (record size bytes) will not necessarily be dependable, and should not be relied upon.</p> <h2>EXPORT</h2>
<p>None.</p> <h2>TODO</h2>
<p>Do limit tests in filling the buffer and getting chunks. Seems to work for first fill, but may fail on larger reads/multiple reads to fill the buffer.</p>
<p>Test special characters (those requiring escapes). Initial version may not fully support non-English characters. All MARC-8 may work, Unicode support is untested and unassured.</p>
<p>Implement better character encoding and decoding, including Unicode support.</p>
<p>Work on character set internal subs for both input and output. Currently, the original subs from MARC.pm are being used essentially as-is.</p>
<p>Error checking for line breaks vs. new fields? Probably not possible, since line breaks are allowed within fields, so checking for missing equals sign is not really possible.</p>
<p>Account for multiple occurences of =LDR in a single record, usually caused by lack of blank line between records, so records get mushed together. Also check for multiple =001s.</p>
<p>Determine why the constant SUBFIELD_INDICATOR can't be used in the split into subfields.</p>
<p>Work on <b>encode()</b>.</p>
<p>Allow <b>as_marcmaker()</b> to be called with either MARC::Field or MARC::Record objects, returning the appropriate result. Desired behavior is <b>as_usmarc()</b> methods in MARC::Record and MARC::Field</p>
<p>Decode should mostly be working. Test for correctness.</p>
<p>Remove unnecessary code and documentation, remnants of the initial development of the module. Move internal subs to end of module?</p> <h2>VERSION HISTORY</h2>
<p>Version 0.05: First CPAN release, Oct. 30, 2005.</p>
<p>Version 0.04: Updated Oct. 22, 2005. Released Oct. 23, 2005.</p>

<pre> -Initial commit to CVS on SourceForge
 -Misc. cleanup.
</pre>
<p>Version 0.03: Updated Aug. 2, 2005. Released Aug. 14, 2005.</p>

<pre> -Revised decode() to fix problem with dollar sign conversion from mnemonics to characters.
</pre>
<p>Version 0.02: Updated July 12-13, 2005. Released July 16, 2005.</p>

<pre> -Preliminary version of encode() for fields and records
</pre>
<p>Version 0.01: Initial version, Nov. 21, 2004-Mar. 7, 2005. Released Mar. 7, 2005.</p>

<pre> -Basic version, translates .mrk format file into MARC::Record objects.
</pre>

<pre> ############################################################
 This section is copied from MARC::File::MicroLIF.
 ############################################################
</pre>
<p>The buffer must be large enough to handle any valid record because we don't check for cases like a CR/LF pair or an end-of-record/CR/LF trio being only partially in the buffer.</p>
<p>The max valid record is the max MARC record size (99999) plus one or two characters per tag (CR, LF, or CR/LF). It's hard to say what the max number of tags is, so here we use 6000. (6000 tags can be squeezed into a MARC record only if every tag has only one subfield containing a maximum of one character, or if data from multiple tags overlaps in the MARC record body. We're pretty safe.)</p> <h2>METHODS</h2> <h3>_next (merged from MicroLIF and USMARC)</h3>
<p>Called by <b>MARC::File::next()</b>.</p> <h3>decode( $string [, \&amp;filter_func ] )</h3>
<p>(description based on MARC::File::USMARC::decode POD information)</p>
<p>Constructor for handling data from a MARCMaker file. This function takes care of all the tag directory parsing &amp; mangling.</p>
<p>Any warnings or coercions can be checked in the warnings() function.</p>
<p>The $filter_func is an optional reference to a user-supplied function that determines on a tag-by-tag basis if you want the tag passed to it to be put into the MARC record. The function is passed the tag number and the raw tag data, and must return a boolean. The return of a true value tells MARC::File::MARCMaker::decode that the tag should get put into the resulting MARC record.</p>
<p>For example, if you only want title and subject tags in your MARC record, try this:</p>

<pre>    sub filter {
        my ($tagno,$tagdata) = @_;
        return ($tagno == 245) || ($tagno &gt;= 600 &amp;&amp; $tagno &lt;= 699);
    }
    my $marc = MARC::File::MARCMaker-&gt;decode( $string, \&amp;filter );
</pre>
<p>Why would you want to do such a thing? The big reason is that creating fields is processor-intensive, and if your program is doing read-only data analysis and needs to be as fast as possible, you can save time by not creating fields that you'll be ignoring anyway.</p>
<p>Another possible use is if you're only interested in printing certain tags from the record, then you can filter them when you read from disc and not have to delete unwanted tags yourself.</p> <h3><b>update_leader()</b> #from USMARC</h3>
<p>This may be unnecessary code. Delete this section if that is the case.</p>
<p>If any changes get made to the MARC record, the first 5 bytes of the leader (the length) will be invalid. This function updates the leader with the correct length of the record as it would be if written out to a file.</p>
<p>sub <b>update_leader()</b> { #from USMARC <br/> my $self = shift;</p>

<pre>        my (undef,undef,$reclen,$baseaddress) = $self-&gt;_build_tag_directory();
        $self-&gt;_set_leader_lengths( $reclen, $baseaddress );
} #updated_leader() from USMARC
</pre> <h3><b>encode()</b> #based on MARC::File::USMARC</h3>
<p>Returns a string of characters suitable for writing out to a MARCMaker file, including the leader, directory and all the fields.</p>
<p>Uses <b>as_marcmaker()</b> below to build each field.</p> <h3><b>as_marcmaker()</b></h3>
<p>Based on <b>MARC::Field::as_usmarc()</b>. Turns a MARC::Field into a MARCMaker formatted field string.</p> <h3>TODO (<b>as_marcmaker()</b>)</h3>
<pre> -Change field encoding portion of as_marcmaker() to internal _as_marcmaker()
 -Implement as_marcmaker() as wrapper for MARC::Record object and MARC::Field object encoding into MARCMaker format.
</pre> <h3>_get_chunk( ) #for MARCMaker</h3>
<p>Gets the next chunk of data (which should be a single complete record).</p>
<p>All extra \r and \n are stripped and line endings are converted to those of the platform (\n).</p> <h3>_unget_chunk ( ) #done for MARCMaker?</h3>
<pre> $chunk is put at the beginning of the buffer followed 
 by two line endings (&quot;\n\n&quot;) as a record separator.
</pre>
<p>I don't know that this sub is necessary.</p> <h3>_char2maker</h3>
<p>Pass in string of characters from a MARC record and a character map ($charset, or <b>usmarc_default()</b> by default). Returns string of characters encoded in MARCMaker format. (e.g. replaces '$' with {dollar})</p> <h3>Default charset</h3>
<p><b>usmarc_default()</b> -- Originally from MARC.pm. Offers default mnemonics for character encoding and decoding.</p>
<p>Used by _maker2char.</p>
<p>This perhaps should be an internal <b>_usmarc_default()</b>.</p> <h3>ustext_default</h3>
<p>ustext_default -- Originally from MARC.pm. Offers default mnemonics for character encoding and decoding.</p>
<p>Used by _char2maker.</p>
<p>This perhaps should be an internal <b>_ustext_default()</b>.</p> <h3>_maker2char default</h3>
<p><b>_maker2char()</b> -- Translates MARCMaker encoded character into MARC-8 character.</p> <h2>RELATED MODULES</h2>
<p>MARC::Record</p>
<p>MARC.pm</p> <h2>SEE ALSO</h2>
<p>MARC::File</p>
<p>&lt;http://www.loc.gov/marc/makrbrkr.html&gt; for more information about the DOS-based MARCMaker and MARCBreaker programs.</p>
<p>The methods in this MARCMaker module are based upon MARC::File::USMARC.pm and MARC::File::MicroLIF.pm. Those are distributed with MARC::Record. The underlying code is based on the MARCMaker-related methods in MARC.pm.</p> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that this module is not a product of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Bryan Baldus eijabb@cpan.org</p>
<p>Copyright (c) 2004-2005.</p>
