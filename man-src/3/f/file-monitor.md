---
title: "File::Monitor(3)"
name: "file-monitor"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-monitor/"
description: "File::Monitor – Monitor files and directories for changes."
---

<p>File::Monitor – Monitor files and directories for changes.</p> <h2>VERSION</h2>
<p>This document describes File::Monitor version 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Monitor;
    my $monitor = File::Monitor-&gt;new();
    # Just watch
    $monitor-&gt;watch('somefile.txt');
    # Watch with callback
    $monitor-&gt;watch('otherfile.txt', sub {
        my ($name, $event, $change) = @_;
        # Do stuff
    });
    # Watch a directory
    $monitor-&gt;watch( {
        name        =&gt; 'somedir',
        recurse     =&gt; 1,
        callback    =&gt; {
            files_created =&gt; sub {
                my ($name, $event, $change) = @_;
                # Do stuff
            }
        }
    } );
    # First scan just finds out about the monitored files. No changes
    # will be reported.
    $object-&gt;scan;
    # Later perform a scan and gather any changes
    my @changes = $object-&gt;scan;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple interface for monitoring one or more files or directories and reporting any changes that are made to them.</p>
<p>It can</p>
<ul> <li>monitor existing files for changes to any of the attributes <br/> returned by the &quot;stat&quot; function</li> <li>monitor files that don't yet exist and notify you if they <br/> are created</li> <li>notify when a monitored file is deleted</li> <li>notify when files are added or removed from a directory</li>
</ul>
<p>Some possible applications include</p>
<ul> <li>monitoring the configuration file(s) of a long running process <br/> so they can be automatically re-read if they change</li> <li>implementing a 'drop box' directory that receives files to be <br/> processed in some way</li> <li>automatically rebuilding a cached object that depends on a <br/> number of files if any of those files changes</li>
</ul>
<p>In order to monitor a single file create a new monitor object:</p>

<pre>    my $monitor = File::Monitor-&gt;new();
</pre>
<p>Add the file to it:</p>

<pre>    $monitor-&gt;watch( 'somefile.txt' );
</pre>
<p>And then call &quot;scan&quot; periodically to check for changes:</p>

<pre>    my @changes = $monitor-&gt;scan;
</pre>
<p>The first call to &quot;scan&quot; will never report any changes; it captures a snapshot of the state of all monitored files and directories so that subsequent calls to &quot;scan&quot; can report any changes.</p>
<p>Note that &quot;File::Monitor&quot; doesn't provide asynchronous notifications of file changes; you have to call &quot;scan&quot; to learn if there have been any changes.</p>
<p>To monitor multiple files call &quot;watch&quot; for each of them:</p>

<pre>    for my $file ( @files ) {
        $monitor-&gt;watch( $file );
    }
</pre>
<p>If there have been any changes &quot;scan&quot; will return a list of File::Monitor::Delta objects.</p>

<pre>    my @changes = $monitor-&gt;scan;
    for my $change (@changes) {
        warn $change-&gt;name, &quot; has changed\n&quot;;
    }
</pre>
<p>Consult the documentation for File::Monitor::Delta for more information.</p>
<p>If you prefer you may register callbacks to be triggered when changes occur.</p>

<pre>    # Gets called for all changes
    $monitor-&gt;callback( sub {
        my ($file_name, $event, $change) = @_;
        warn &quot;$file_name has changed\n&quot;;
    } );
    # Called when file size changes
    $monitor-&gt;callback( size =&gt; sub {
        my ($file_name, $event, $change) = @_;
        warn &quot;$file_name has changed size\n&quot;;
    } );
</pre>
<p>See File::Monitor::Delta for more information about the various event types for which callbacks may be registered.</p>
<p>You may register callbacks for a specific file or directory.</p>

<pre>    # Gets called for all changes to server.conf
    $monitor-&gt;watch( 'server.conf', sub {
        my ($file_name, $event, $change) = @_;
        warn &quot;Config file $file_name has changed\n&quot;;
    } );
    # Gets called if the owner of server.conf changes
    $monitor-&gt;watch( {
        name        =&gt; 'server.conf',
        callback    =&gt; {
            uid =&gt; sub {
                my ($file_name, $event, $change) = @_;
                warn &quot;$file_name has changed owner\n&quot;;
            }
        }
    } );
</pre>
<p>This last example shows the canonical way of specifying the arguments to &quot;watch&quot; as a hash reference. See &quot;watch&quot; for more details.</p> <h3>Directories</h3>
<p>When monitoring a directory you can choose to ignore its contents, scan its contents one level deep or perform a recursive scan of all its subdirectories.</p>
<p>See File::Monitor::Object for more information and caveats.</p> <h2>INTERFACE</h2>
<dl> 
<dt>&quot;new( %args )&quot;</dt> 
<dd>Create a new &quot;File::Monitor&quot; object. Any options should be passed as a reference to a hash as follows:  <pre>    my $monitor = File::Monitor-&gt;new( {
        base     =&gt; $some_dir,
        callback =&gt; {
            uid =&gt; sub {
                my ($file_name, $event, $change) = @_;
                warn &quot;$file_name has changed owner\n&quot;;
            },
            size =&gt; sub {
                my ($file_name, $event, $change) = @_;
                warn &quot;$file_name has changed size\n&quot;;
            }
    } );
    </pre> <p>Both options (&quot;base&quot; and &quot;callback&quot;) are optional.</p> <p>The &quot;base&quot; option specifies a base directory. When a base directory has been specified all pathnames will internally be stored relative to it. This doesn't affect the public interface which still uses absolute paths but it does makes it possible to relocate a File::Monitor if the directory it's watching is moved.</p> <p>The &quot;callback&quot; option must be a reference to a hash that maps event types to handler subroutines. See File::Monitor::Delta for a full list of available event types.</p> </dd> 
<dt>&quot;watch( $name, $callback | { args } )&quot;</dt> 
<dd>Create a new File::Monitor::Object and add it to this monitor. <p>The passed hash reference contains various options as follows:</p>  <pre>    $monitor-&gt;watch( {
        name        =&gt; $file_or_directory_name,
        recurse     =&gt; $should_recurse_directory,
        files       =&gt; $should_read_files_in_directory,
        callback    =&gt; {
            $some_event =&gt; sub {
                # Handler for $some_event
            },
            $other_event =&gt; sub {
                # Handler for $other_event
            }
        }
    } );
    </pre> <p>Here are those options in more detail:</p> </dd>
</dl> <dl> 
<dt>&quot;name&quot;</dt> 
<dd>The name of the file or directory to be monitored. Relative paths will be made absolute relative to the current directory at the time of the call. This option is mandatory; &quot;new&quot; will croak if it is missing.</dd> 
<dt>&quot;recurse&quot;</dt> 
<dd>If this is a directory and &quot;recurse&quot; is true monitor the entire directory tree below this directory.</dd> 
<dt>&quot;files&quot;</dt> 
<dd>If this is a directory and &quot;files&quot; is true monitor the files and directories immediately below this directory but don't recurse down the directory tree. <p>Note that if you specify &quot;recurse&quot; or &quot;files&quot; only the <i>names</i> of contained files will be monitored. Changes to the contents of contained files are not detected.</p> </dd> 
<dt>&quot;callback&quot;</dt> 
<dd>Provides a reference to a hash of callback handlers the keys of which are the names of events as described in File::Monitor::Delta.</dd>
</dl> <p>Callback subroutines are called with the following arguments:</p>
<dl> 
<dt>$name</dt> 
<dd>The name of the file or directory that has changed.</dd> 
<dt>$event</dt> 
<dd>The type of change. If the callback was registered for a specific event it will be passed here. The actual event may be one of the events below the specified event in the event hierarchy. See File::Monitor::Delta for more details.</dd> 
<dt>$delta</dt> 
<dd>The File::Monitor::Delta object that describes this change.</dd>
</dl> <p>As a convenience &quot;watch&quot; may be called with a simpler form of arguments:</p>

<pre>    $monitor-&gt;watch( $name );
</pre>
<p>is equivalent to</p>

<pre>    $monitor-&gt;watch( {
        name    =&gt; $name
    } );
</pre>
<p>And</p>

<pre>    $monitor-&gt;watch( $name, $callback );
</pre>
<p>is eqivalent to</p>

<pre>    $monitor-&gt;watch( {
        name        =&gt; $name
        callback    =&gt; {
            change      =&gt; $callback
        }
    } );
</pre> <dl> 
<dt>&quot;unwatch( $name )&quot;</dt> 
<dd>Remove the watcher (if any) that corresponds with the specified file or directory.  <pre>    my $file = 'config.cfg';
    $monitor-&gt;watch( $file );       # Now we're watching it
    $monitor-&gt;unwatch( $file );     # Now we're not
    </pre> </dd> 
<dt>&quot;scan()&quot;</dt> 
<dd>Perform a scan of all monitored files and directories and return a list of changes. Any callbacks that are registered will have been triggered before &quot;scan&quot; returns. <p>When &quot;scan&quot; is first called the current state of the various monitored files and directories will be captured but no changes will be reported.</p> <p>The return value is a list of File::Monitor::Delta objects, one for each changed file or directory.</p>  <pre>    my @changes = $monitor-&gt;scan;
    for my $change ( @changes ) {
        warn $change-&gt;name, &quot; changed\n&quot;;
    }
    </pre> </dd> 
<dt>&quot;callback( [ $event, ] $coderef )&quot;</dt> 
<dd>Register a callback. If $event is omitted the callback will be called for all changes. Specify $event to limit the callback to certain event types. See File::Monitor::Delta for a full list of events.  <pre>    $monitor-&gt;callback( sub {
        # called for all changes
    } );
    $monitor-&gt;callback( metadata =&gt; sub {
        # called for changes to file/directory metatdata
    } );
    </pre> <p>The callback subroutine will be called with the following arguments:</p> </dd>
</dl> <dl> 
<dt>$name</dt> 
<dd>The name of the file or directory that has changed.</dd> 
<dt>$event</dt> 
<dd>The type of change. If the callback was registered for a specific event it will be passed here. The actual event may be one of the events below the specified event in the event hierarchy. See File::Monitor::Delta for more details.</dd> 
<dt>$delta</dt> 
<dd>The File::Monitor::Delta object that describes this change.</dd>
</dl> 
<dl> 
<dt>&quot;base&quot;</dt> 
<dd>Get or set the base directory. This allows the entire monitor tree to be relocated.  <pre>    # Create a monitor and watch a couple of files
    my $monitor = File::Monitor-&gt;new( { base =&gt; $some_dir } );
    $monitor-&gt;watch( &quot;$some_dir/source.c&quot; );
    $monitor-&gt;watch( &quot;$some_dir/notes.text&quot; );
    
    # Now move the directory and patch up the monitor
    rename( $some_dir, $other_dir );
    $monitor-&gt;base( $other_dir );
    # Still works
    my @changes = $monitor-&gt;scan;
    </pre> <p>If you are going to specify a base directory you must do so before any watches are added.</p> </dd> 
<dt>&quot;has_monitors&quot;</dt> 
<dd>Returns true if this File::Monitor has any monitors attached to it. Used internally to police the restriction that a base directory may not be set when monitors have been added.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;A filename must be specified&quot;</dt> 
<dd>You must pass &quot;unwatch&quot; the name of a file or directory to stop watching.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>File::Monitor requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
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
