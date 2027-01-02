---
title: "Palm::ZirePhoto(3)"
name: "palm-zirephoto"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palm-zirephoto/"
description: "Palm::ZirePhoto – Handler for Palm Zire71 Photo thumbnail database"
---

<p>Palm::ZirePhoto – Handler for Palm Zire71 Photo thumbnail database</p> <h2>VERSION</h2>
<p>This document describes version 1.400 of Palm::ZirePhoto, released March 14, 2015 as part of Palm version 1.400.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Palm::ZirePhoto;</code></pre><h2>DESCRIPTION</h2>
<p>The Zire71 PDB handler is a helper class for the Palm::PDB package. It parses Zire71 Photo thumbnail databases (and, hopefully, Tungsten Photo databases). Actual photos are separate databases and must be processed separately.</p>
<p>This database is currently only capable of reading.</p> <h3>AppInfo block</h3>
<p>The AppInfo block begins with standard category support. See Palm::StdAppInfo for details.</p> <h3>Records</h3>
<p>Records may contain no data fields. This occurs when the record has been marked deleted on the Palm, presumably in order to save space (Photo has no provision for archiving when deleting and the separate database storage for the actual images would make it pointless anyways).</p>

<pre>    $record = $pdb-&gt;{records}[N]
    $record-&gt;{'width'}
    $record-&gt;{'height'}
    $record-&gt;{'size'}
</pre>
<p>The actual JPEG images dimensions and (compressed) file size.</p>

<pre>    $record-&gt;{'thumb'}
</pre>
<p>The thumbnail is a very small (max size approx 84x84) JPEG format image.</p>

<pre>    $record-&gt;{'name'}
</pre>
<p>Image name. Appending &quot;.jpg&quot; to this will give the database name of the actual image data.</p>

<pre>    $record-&gt;{'time1'}
    $record-&gt;{'time2'}
</pre>
<p>Unix epoch time of when the image was last modified (&quot;time1&quot;) and when it was created (&quot;time2&quot;).</p> <h3>Photo Databases</h3>
<p>Actual photos are stored in separate databases. Each record is preceded by an 8 byte header that describes it a) as a data block (<b>DBLK</b>) and b) the size of the block. Records are generally 4k, except for the last. To convert a Photo database to a JPEG image, one would do something like:</p>

<pre>        use Palm::Raw;
        my $pdb = new Palm::PDB;
        $pdb-&gt;Load( &quot;image.jpg.pdb&quot; );
        open F, &quot;&gt;image.jpg&quot;;
        for( @{ $pdb-&gt;{records} } ) {
                print F substr($_-&gt;{'data'}, 8);
        }
        close F;
</pre>
<p>Notes are stored at the end of the JPEG image. Use &quot;ParseNote&quot; to get it.</p> <h2>METHODS</h2>
<p>Handling Palm photos can be a bit complicated. Some helper methods are exported to make some special cases a bit easier.</p> <h3>ParseNote</h3>
<pre>        my $photo = read_jpeg_file( &quot;image.jpg&quot; );
        my $note = Palm::ZirePhoto::ParseNote($photo);
        print &quot;Note: $note&quot; if defined $note;
</pre>
<p>The Palm photo application stores user notes at the end of the JPEG file itself. This method will extract that note and return it. &quot;undef&quot; is returned if the note is unavailable.</p> <h3>ParseAlbum</h3>
<pre>        my $album = slurp(&quot;/DCIM/Unfiled/Album.db&quot;);
        my @records = Palm::ZirePhoto::ParseAlbum( $album );
        print $_-&gt;{name},&quot;\n&quot; for( @records );
</pre>
<p>Photos on memory cards are stored in subdirectories of &quot;/DCIM&quot;. The meta-data for these images are stored in &quot;Album.db&quot; files under each category directory. This method will parse out the meta-data into an array of records similar to those returned by &quot;ParseRecord&quot;. Thumbnail information, however, is not available.</p> <h2>SEE ALSO</h2>
<p>Palm::PDB</p>
<p>Palm::StdAppInfo</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Palm::ZirePhoto requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHORS</h2>
<p>Alessandro Zummo &quot;&lt;a.zummo AT towertech.it&gt;&quot;</p>
<p>Currently maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Palm AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Palm&gt;.</p>
<p>You can follow or contribute to p5-Palm's development at &lt;https://github.com/madsen/p5-Palm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Andrew Arensburger &amp; Alessandro Zummo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
