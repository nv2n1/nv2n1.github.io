---
title: "File::Monitor::Delta(3)"
name: "file-monitor-delta"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-monitor-delta/"
description: "File::Monitor::Delta – Encapsulate a change to a file or directory"
---

<p>File::Monitor::Delta – Encapsulate a change to a file or directory</p> <h2>VERSION</h2>
<p>This document describes File::Monitor::Delta version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Monitor;
    my $monitor = File::Monitor-&gt;new();
    # Watch some files
    for my $file (qw( myfile.txt yourfile.txt otherfile.txt some_directory )) {
        $monitor-&gt;watch( $file );
    }
    # First scan just finds out about the monitored files. No changes
    # will be reported.
    $object-&gt;scan;
    # After the first scan we get a list of File::Monitor::Delta objects
    # that describe any changes
    my @changes = $object-&gt;scan;
    for my $change (@changes) {
        # Call methods on File::Monitor::Delta to discover what changed
        if ($change-&gt;is_size) {
            my $name     = $change-&gt;name;
            my $old_size = $change-&gt;old_size;
            my $new_size = $change-&gt;new_size;
            print "$name has changed size from $old_size to $new_size\n";
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>When File::Monitor or File::Monitor::Object detects a change to a file or directory it packages the details of the change in a &quot;File::Monitor::Delta&quot; object.</p>
<p>Methods exist to discover the nature of the change (&quot;is_event&quot; et al.), retrieve the attributes of the file or directory before and after the change (&quot;old_mtime&quot;, &quot;old_mode&quot;, &quot;new_mtime&quot;, &quot;new_mode&quot; etc), retrieve details of the change in a convenient form (&quot;files_created&quot;, &quot;files_deleted&quot;) and gain access to the File::Monitor::Object for which the change was observed (&quot;object&quot;).</p>
<p>Unless you are writing a subclass of &quot;File::Monitor::Object&quot; it isn't normally necessary to instantiate &quot;File::Monitor::Delta&quot; objects directly.</p> <h3>Changes Classified</h3>
<p>Various types of change are identified and classified into the following hierarchy:</p>

<pre>    change
        created
        deleted
        metadata
            time
                mtime
                ctime
            perms
                uid
                gid
                mode
            size
        directory
            files_created
            files_deleted
</pre>
<p>The terminal nodes of that tree (&quot;created&quot;, &quot;deleted&quot;, &quot;mtime&quot;, &quot;ctime&quot;, &quot;uid&quot;, &quot;gid&quot;, &quot;mode&quot;, &quot;size&quot;, &quot;files_created&quot; and &quot;files_deleted&quot;) represent actual change events. Non terminal nodes represent broader classifications of events. For example if a file's mtime changes the resulting &quot;File::Monitor::Delta&quot; object will return true for each of</p>

<pre>    $delta-&gt;is_mtime;       # The actual change
    $delta-&gt;is_time;        # One of the file times changed
    $delta-&gt;is_metadata;    # The file's metadata changed
    $delta-&gt;is_change;      # This is true for any change
</pre>
<p>This event classification is used to target callbacks at specific events or categories of events. See File::Monitor and File::Monitor::Object for more information about callbacks.</p> <h3>Accessors</h3>
<p>Various accessors allow the state of the object before and after the change and the details of the change to be queried.</p>
<p>These accessors return information about the state of the file or directory before the detected change:</p>

<pre>    old_dev old_inode old_mode old_num_links old_uid old_gid
    old_rdev old_size old_mtime old_ctime old_blk_size old_blocks
    old_error old_files
</pre>
<p>For example:</p>

<pre>    my $mode_was = $delta-&gt;old_mode;
</pre>
<p>These accessors return information about the state of the file or directory after the detected change:</p>

<pre>    new_dev new_inode new_mode new_num_links new_uid new_gid
    new_rdev new_size new_mtime new_ctime new_blk_size new_blocks
    new_error new_files
</pre>
<p>For example:</p>

<pre>    my $new_size = $delta-&gt;new_size;
</pre>
<p>These accessors return a value that reflects the change in the corresponding attribute:</p>

<pre>    created deleted mtime ctime uid gid mode size
</pre>
<p>With the exception of &quot;mode&quot;, &quot;created&quot; and &quot;deleted&quot; they return the difference between the old value and the new value. This is only really useful in the case of &quot;size&quot;:</p>

<pre>    my $grown_by = $delta-&gt;size;
</pre>
<p>Is equivalent to</p>

<pre>    my $grown_by = $delta-&gt;new_size - $delta-&gt;old_size;
</pre>
<p>For the other values the subtraction is performed merely to ensure that these values are non-zero.</p>

<pre>    # Get the difference between the old and new UID. Unlikely to be
    # interesting.
    my $delta_uid = $delta-&gt;uid;
</pre>
<p>As a special case the delta value for &quot;mode&quot; is computed as old_mode ^ new_mode. The old mode is XORed with the new mode so that</p>

<pre>    my $bits_changed = $delta-&gt;mode;
</pre>
<p>gets a bitmask of the mode bits that have changed.</p>
<p>If the detected change was the creation or deletion of a file &quot;created&quot; or &quot;deleted&quot; respectively will be true.</p>

<pre>    if ( $delta-&gt;created ) {
        print &quot;Yippee! We exist\n&quot;;
    }
    if ( $delta-&gt;deleted ) {
        print &quot;Boo! We got deleted\n&quot;;
    }
</pre>
<p>For a directory which is being monitored with the &quot;recurse&quot; or &quot;files&quot; options (see File::Monitor::Object for details) &quot;files_created&quot; and &quot;files_deleted&quot; will contain respectively the list of new files below this directory and the list of files that have been deleted.</p>

<pre>    my @new_files = $delta-&gt;files_created;
    for my $file ( @new_files ) {
        print &quot;$file created\n&quot;;
    }
    my @gone_away = $delta-&gt;files_deletedl
    for my $file ( @gone_away ) {
        print &quot;$file deleted\n&quot;;
    }
</pre> <h2>INTERFACE</h2>
<dl> 
<dt>&quot;new( $args )&quot;</dt> 
<dd>Create a new &quot;File::Monitor::Delta&quot; object. You don't normally need to do this; deltas are created as necessary by File::Monitor::Object. <p>The single argument is a reference to a hash that must contain the following keys:</p> </dd>
</dl> <dl> 
<dt>object</dt> 
<dd>The File::Monitor::Object for which this change is being reported.</dd> 
<dt>old_info</dt> 
<dd>A hash describing the state of the file or directory before the change.</dd> 
<dt>new_info</dt> 
<dd>A hash describing the state of the file or directory after the change.</dd>
</dl> 
<dl> 
<dt>&quot;is_event( $event )&quot;</dt> 
<dd>Returns true if this delta represents the specified event. For example, if a file's size changes the following will all return true:  <pre>    $delta-&gt;is_event('size');        # The actual change
    $delta-&gt;is_event('metadata');    # The file's metadata changed
    $delta-&gt;is_event('change');      # This is true for any change
    </pre> <p>Valid eventnames are</p>  <pre>    change created deleted metadata time mtime ctime perms uid gid
    mode size directory files_created files_deleted
    </pre> <p>As an alternative interface you may call &quot;is_&quot;<i>eventname</i> directly. For example</p>  <pre>    $delta-&gt;is_size;
    $delta-&gt;is_metadata;
    $delta-&gt;is_change;
    </pre> <p>Unless the event you wish to test for is variable this is a cleaner, less error prone interface.</p> <p>Normally your code won't see a &quot;File::Monitor::Delta&quot; for which &quot;is_change&quot; returns false. Any change causes &quot;is_change&quot; to be true and the &quot;scan&quot; methods of &quot;File::Monitor&quot; and &quot;File::Monitor::Object&quot; don't return deltas for unchanged files.</p> </dd> 
<dt>&quot;name&quot;</dt> 
<dd>The name of the file for which the change is being reported. Read only.</dd> 
<dt>&quot;object&quot;</dt> 
<dd>The File::Monitor::Object for which this change is being reported.</dd>
</dl> <h3>Other methods</h3>
<p>As mentioned above a large number of other accessors are provided to get the state of the object before and after the change and query details of the change:</p>

<pre>    old_dev old_inode old_mode old_num_links old_uid old_gid old_rdev
    old_size old_mtime old_ctime old_blk_size old_blocks old_error
    old_files new_dev new_inode new_mode new_num_links new_uid new_gid
    new_rdev new_size new_mtime new_ctime new_blk_size new_blocks
    new_error new_files created deleted mtime ctime uid gid mode size
    files_created files_deleted name
</pre>
<p>See &quot;Accessors&quot; for details of these.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;%s is read-only&quot;</dt> 
<dd>&quot;File::Monitor::Delta&quot; is an immutable description of a change in a file's state. None of its accessors allow values to be changed.</dd> 
<dt>&quot;You must supply a value for %s&quot;</dt> 
<dd>The three options that &quot;new&quot; (&quot;old_info&quot;, &quot;new_info&quot; and &quot;object&quot;) are all mandatory.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>File::Monitor::Delta requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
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
