---
title: "File::Monitor::Object(3)"
name: "file-monitor-object"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-monitor-object/"
description: "File::Monitor::Object – Monitor a filesystem object for changes."
---

<p>File::Monitor::Object – Monitor a filesystem object for changes.</p> <h2>VERSION</h2>
<p>This document describes File::Monitor::Object version 1.00</p> <h2>SYNOPSIS</h2>
<p>Created by File::Monitor to monitor a single file or directory.</p><pre><code>    use File::Monitor;
    use File::Monitor::Object;
    my $monitor = File::Monitor-&gt;new();
    for my $file ( @files ) {
        $monitor-&gt;watch( $file );
    }
    # First scan just finds out about the monitored files. No changes
    # will be reported.
    $monitor-&gt;scan;
    # Later perform a scan and gather any changes
    for my $change ( $monitor-&gt;scan ) {
        # $change is a File::Monitor::Delta
    }</code></pre><h2>DESCRIPTION</h2>
<p>Monitors changes to a single file or directory. Don't create a &quot;File::Monitor::Object&quot; directly; instead call &quot;watch&quot; on File::Monitor.</p>
<p>A &quot;File::Monitor::Object&quot; represents a single file or directory. The corresponding file or directory need not exist; a file being created is one of the events that is monitored for. Similarly if the file or directory is deleted that will be reported as a change.</p>
<p>Changes of state are returned as a File::Monitor::Delta object.</p>
<p>The state of the monitored file or directory at the time of the last &quot;scan&quot; can be queried. Before &quot;scan&quot; is called these methods will all return &quot;undef&quot;. The following methods return the value of the corresponding field from &quot;stat&quot; in perlfunc:</p>

<pre>    dev inode mode num_links uid gid rdev size
    atime mtime ctime blk_size blocks
</pre>
<p>For example:</p>

<pre>    my $file_size = $object-&gt;size;
    my $modified  = $object-&gt;mtime;
</pre>
<p>If any error occured during the previous &quot;scan&quot; it may be retrieved like this:</p>

<pre>    my $last_error = $obj-&gt;error;
</pre>
<p>It is not an error for the file being monitored not to exist.</p>
<p>Finally if a directory is being monitored and the &quot;files&quot; or &quot;recurse&quot; option was specified the list of files in the directory may be retrieved like this:</p>

<pre>    my @contained_files = $obj-&gt;files;
</pre>
<p>If &quot;files&quot; was specified this will return the files and directories immediately below the monitored directory but not the contents of any subdirectories. If &quot;recurse&quot; was specified the entire directory tree below this directory will be returned.</p>
<p>In either case the returned filenames will be complete absolute paths.</p> <h3>Caveat for Directories</h3>
<p>Note that &quot;File::Monitor::Object&quot; has no magical way to quickly perform a recursive scan of a directory. If you point it at a directory containing 1,000,000 files and specify the &quot;recurse&quot; option directory scans <i>will</i> take a long time.</p> <h2>INTERFACE</h2>
<dl> 
<dt>&quot;new( $args )&quot;</dt> 
<dd>Create a new &quot;File::Monitor::Object&quot;. Don't call &quot;new&quot; directly; use instead File::Monitor-&gt;watch.</dd> 
<dt>&quot;scan()&quot;</dt> 
<dd>Perform a scan of the monitored file or directory and return a list of changes. The returned list will contain either a single File::Monitor::Delta object describing all changes or will be empty if no changes occurred.  <pre>    if ( my $change = $object-&gt;scan ) {
        # $change is a File::Monitor::Delta that describes all the
        # changes to the monitored file or directory.
    }
    </pre> <p>When &quot;scan&quot; is first called the current state of the monitored file/directory will be captured but no change will be reported.</p> </dd> 
<dt>&quot;callback( [ $event, ] $coderef )&quot;</dt> 
<dd>Register a callback. If $event is omitted the callback will be called for all changes. Specify $event to limit the callback to certain event types. See File::Monitor::Delta for a full list of events.  <pre>    $object-&gt;callback( sub {
        # called for all changes
    } );
    $object-&gt;callback( metadata =&gt; sub {
        # called for changes to file/directory metatdata
    } );
    </pre> <p>See File::Monitor::Delta for a full list of events that can be monitored.</p> </dd> 
<dt>&quot;name&quot;</dt> 
<dd>Returns the absolute name of the file or directory being monitored. If &quot;new&quot; was passed a relative path it is resolved relative to the current directory at the time of object creation to make it absolute.</dd> 
<dt>&quot;files&quot;</dt> 
<dd>If monitoring a directory and the &quot;recurse&quot; or &quot;files&quot; options were specified to &quot;new&quot;, &quot;files&quot; returns a list of contained files. The returned filenames will be absolute paths.</dd>
</dl> <h3>Other Accessors</h3>
<p>In addition to the above the following methods may be called to return the value of the corresponding field from &quot;stat&quot; in perlfunc:</p>

<pre>    dev inode mode num_links uid gid rdev size
    atime mtime ctime blk_size blocks
</pre>
<p>For example:</p>

<pre>    my $inode = $obj-&gt;inode;
</pre>
<p>Check the documentation for &quot;stat&quot; in perlfunc to discover which fields are valid on your platform.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;%s is read-only&quot;</dt> 
<dd>You have attempted to modify a read-only accessor. It may be tempting for example to attempt to change the name of the monitored file or directory like this:  <pre>    # Won't work
    $obj-&gt;name( 'somefile.txt' );
    </pre> <p>All of the attributes exposed by &quot;File::Monitor::Object&quot; are read-only.</p> </dd> 
<dt>&quot;When options are supplied as a hash there may be no other arguments&quot;</dt> 
<dd>When creating a new &quot;File::Monitor::Object&quot; you must either supply &quot;new&quot; with a reference to a hash of options or, as a special case, pass a filename and optionally a callback.</dd> 
<dt>&quot;The name option must be supplied&quot;</dt> 
<dd>The options hash must contain a key called &quot;name&quot; that specifies the name of the file or directory to be monitored.</dd> 
<dt>&quot;A filename must be specified&quot;</dt> 
<dd>You must suppy &quot;new&quot; with the name of the file or directory to be monitored.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>File::Monitor::Object requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>None.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-file-monitor@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p>
<p>Faycal Chraibi originally registered the File::Monitor namespace and then kindly handed it to me.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
