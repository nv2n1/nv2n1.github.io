---
title: "File::Type(3)"
name: "file-type"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-type/"
description: "File::Type – determine file type using magic"
---

<p>File::Type – determine file type using magic</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ft = File::Type-&gt;new();
    
    # read in data from file to $data, then
    my $type_from_data = $ft-&gt;checktype_contents($data);
    
    # alternatively, check file from disk
    my $type_from_file = $ft-&gt;checktype_filename($file);
    # convenient method for checking either a file or data
    my $type_1 = $ft-&gt;mime_type($file);
    my $type_2 = $ft-&gt;mime_type($data);</code></pre><h2>DESCRIPTION</h2>
<p>File::Type uses magic numbers (typically at the start of a file) to determine the MIME type of that file.</p>
<p>File::Type can use either a filename, or file contents, to determine the type of a file.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a new File::Type object.</p> <h3>mime_type($argument)</h3>
<p>Takes either data or a filename, determines what it is, and passes the argument through to the relevant method below. If the argument is a directory, returns undef.</p> <h3>checktype_filename($filename)</h3>
<p>Opens $filename (if possible; if not, returns undef) and returns the MIME type of the file.</p> <h3>checktype_contents($data)</h3>
<p>Matches $data against the magic database criteria and returns the MIME type of the file.</p> <h2>TODO</h2>
<p>* Add additional magic match criteria</p> <h2>BUGS</h2>
<p>None known.</p> <h3>NOTES</h3>
<p>Some magic definitions in the mime-magic file used in the creation of this module vary from those in other apps (eg image/x-png not image/png).</p> <h2>SEE ALSO</h2>
<p>File::MMagic and File::MimeInfo perform the same job, but have a number of problems that led to the creation of this module.</p>
<p>File::MMagic inlines a copy of the magic database, and uses a DATA filehandle, which causes problems when running under mod_perl.</p>
<p>File::MimeInfo uses an external magic file, and relies on file extensions rather than magic to determine the mime type.</p>
<p>As a result, File::Type uses a separate module and script to create the code at the core of this module, which means that there is no need to include a magic database at all, and that it is safe to run under mod_perl.</p>
<p>File::Type::Builder, which generates the code at the heart of this module.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>File::Type is built from a mime-magic file from cleancode.org. The original can be found at &lt;http://cleancode.org/cgi-bin/viewcvs.cgi/email/mime-magic.mime?rev=1.1.1.1&gt;.</p> <h2>AUTHOR</h2>
<p>Paul Mison &lt;pmison@fotango.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 Fotango Ltd.</p> <h2>LICENSE</h2>
<p>Licensed under the same terms as Perl itself.</p>
