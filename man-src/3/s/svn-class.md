---
title: "SVN::Class(3)"
name: "svn-class"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-class/"
description: "SVN::Class – manipulate Subversion workspaces with Perl objects"
---

<p>SVN::Class – manipulate Subversion workspaces with Perl objects</p> <h2>SYNOPSIS</h2>
<pre><code> use SVN::Class;
 
 my $file = svn_file( 'path/to/file' );
 my $fh = $file-&gt;open('&gt;&gt;');
 print {$fh} "hello world\n";
 $fh-&gt;close;
 $file-&gt;add;
 if ($file-&gt;modified) {
    my $rev = $file-&gt;commit('the file changed');
    print "$file was committed with revision $rev\n";
 }
 else {
    croak "$file was not committed: " . $file-&gt;errstr;
 }
 
 my $dir = svn_dir( 'path/to/dir' );
 $dir-&gt;mkpath unless -d $dir;
 $dir-&gt;add;  # recurses by default
 $dir-&gt;commit('added directory') if $dir-&gt;modified;</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Class extends Path::Class to allow for basic Subversion workspace management. SVN::Class::File and SVN::Class::Dir are subclasses of Path::Class::File::Stat and Path::Class::Dir respectively.</p>
<p>SVN::Class does not use the SVN::Core Subversion SWIG bindings. Instead, the &quot;svn&quot; binary tool is used for all interactions, using IPC::Cmd. This design decision was made for maximum portability and to eliminate non-CPAN dependencies.</p> <h2>EXPORT</h2>
<p>SVN::Class exports two functions by default: <b>svn_file()</b> and <b>svn_dir()</b>. These work just like the <b>dir()</b> and <b>file()</b> functions in Path::Class. If you do not want to export them, just invoke SVN::Class like:</p>

<pre> use SVN::Class ();
</pre> <h3>svn_file( <i>file</i> )</h3>
<p>Works just like <b>Path::Class::file()</b>.</p> <h3>svn_dir( <i>dir</i> )</h3>
<p>Works just like <b>Path::Class::dir()</b>.</p> <h2>METHODS</h2>
<p>SVN::Class inherits from Path::Class. Only new or overridden methods are documented here.</p> <h3>svn</h3>
<p>Path to the svn binary. Defaults to &quot;svn&quot; and thus relies on environment's PATH to find and execute the correct command.</p> <h3>stdout</h3>
<p>Get the stdout from the last <b>svn_run()</b>.</p> <h3>stderr</h3>
<p>Get the stderr from the last <b>svn_run()</b>.</p> <h3>error</h3>
<p>If the last <b>svn_run()</b> exited with non-zero, <b>error()</b> will return same as <b>stderr()</b>. If <b>svn_run()</b> was successful, returns the empty string.</p> <h3>error_code</h3>
<p>Returns the last exit value of <b>svn_run()</b>.</p> <h3>verbose</h3>
<p>Get/set a true value to enable IPC output in <b>svn_run()</b>.</p> <h3>debug</h3>
<p>Get/set a true value to see debugging output printed on stderr.</p> <h3>svn_run( <i>cmd</i>, <i>opts</i>, <i>file</i> )</h3>
<p>Execute <i>cmd</i> given <i>opts</i> and <i>file</i> as arguments. This is a wrapper around the IPC::Run <b>run()</b> function.</p>
<p><i>opts</i> should be an array ref of options to pass to <i>cmd</i>.</p>
<p><i>file</i> defaults to $self-&gt;<b>stringify()</b>.</p>
<p>Returns the success code from IPC::Run <b>run()</b>. Sets the stdout, stderr, err, errstr, and error_code values in the SVN::Class object.</p>
<p>This method is used internally by all the Subversion commands.</p>
<p><b>NOTE:</b> In order to standardize the output of Subversion commands into a locale that is easily parse-able by other methods that call <b>svn_run()</b> internally, all commands are run with &quot;LC_ALL=C&quot; to make sure output is ASCII only.</p> <h3>log</h3>
<p>Returns svn log of the file or 0 on error. The log is returned as an arrayref (same as accessing <b>stdout()</b>).</p> <h3>add</h3>
<p>Schedule the object for addition to the repository.</p> <h3>delete</h3>
<p>Schedule the object for removal from the repository.</p> <h3>update</h3>
<p>Get the latest version of the object from the repository.</p> <h3>up</h3>
<p>Alias for <b>update()</b>.</p> <h3>revert</h3>
<p>Undo the last Subversion action on the object.</p> <h3>commit( <i>message</i> )</h3>
<p>Commit the object to the repository with the log <i>message</i>.</p>
<p>Returns the revision number of the commit on success, 0 on failure.</p> <h3>status</h3>
<p>Returns the workspace status of the object.</p> <h3>modified</h3>
<p>Returns true if the <b>status()</b> of the object is &quot;Add&quot; or &quot;Modified&quot;.</p> <h3>conflicted</h3>
<p>Returns true if the <b>status()</b> of the object is &quot;Conflicted&quot;.</p> <h3>diff</h3>
<p>Diff the workspace version of the object against either the repository or the current working baseline version.</p> <h3>blame</h3>
<p>Annotated accounting of who modified what lines of the object.</p> <h3>info</h3>
<p>Returns SVN::Class::Info instance with information about the current object or 0 on failure.</p> <h3>dump</h3>
<p>Returns a Data::Dump serialization of the object. Useful for debugging.</p> <h3>errstr</h3>
<p>Returns the contents of <b>error()</b> as a newline-joined string.</p> <h3>outstr</h3>
<p>Returns the contents of <b>stdout()</b> as a newline-joined string.</p> <h2>AUTHOR</h2>
<p>Peter Karman, &quot;&lt;karman at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-svn-class at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=SVN-Class&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc SVN::Class
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/SVN-Class&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/SVN-Class&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=SVN-Class&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/SVN-Class&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>I looked at SVN::Agent before starting this project. It has a different API, more like SVN::Client in the SVN::Core, but I cribbed some of the ideas.</p>
<p>The Minnesota Supercomputing Institute &quot;http://www.msi.umn.edu/&quot; sponsored the development of this software.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 by the Regents of the University of Minnesota.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Path::Class, Class::Accessor::Fast, SVN::Agent, IPC::Cmd</p>
