---
title: "SVN::Class::Info(3)"
name: "svn-class-info"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-class-info/"
description: "SVN::Class::Info – Subversion workspace info"
---

<p>SVN::Class::Info – Subversion workspace info</p> <h2>SYNOPSIS</h2>
<pre><code> use SVN::Class;
 
 my $file = svn_file( 'path/to/file' );
 my $info = $file-&gt;info;
 printf "repository URL = %s\n", $info-&gt;url;</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Class::Info represents the output of the &quot;svn info&quot; command.</p> <h2>METHODS</h2>
<p>SVN::Class::Info <b>does not</b> inherit from SVN::Class, but only Class::Accessor::Fast.</p> <h3>new( $dir-&gt;stdout )</h3>
<p>Creates new SVN::Class::Info instance. The lone argument should be an array ref of output from a call to the SVN::Class object's <b>info()</b> method.</p>
<p>You normally do not need to use this method directly. See the SVN::Class <b>info()</b> method.</p> <h3>dump</h3>
<p>Returns <b>dump()</b> of the object, just like SVN::Class-&gt;<b>dump()</b>.</p> <h3>url</h3>
<p>Get the URL value. Returns a SVN::Class::Repos object.</p> <h3>path</h3> <h3>wc_root</h3>
<p>Working Copy Root Path</p> <h3>name</h3> <h3>root</h3> <h3>rev</h3> <h3>node</h3> <h3>schedule</h3> <h3>author</h3> <h3>last_rev</h3> <h3>date</h3> <h3>updated</h3> <h3>checksum</h3> <h3>uuid</h3>
<p>Get/set the info params. These are really only useful as accessors (getters).</p> <h3>rel_url</h3> <h2>AUTHOR</h2>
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
<p>Copyright 2008 by the Regents of the University of Minnesota.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Path::Class, Class::Accessor::Fast, SVN::Agent, IPC::Cmd</p>
