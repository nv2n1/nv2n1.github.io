---
title: "SVN::Class::Repos(3)"
name: "svn-class-repos"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-class-repos/"
description: "SVN::Class::Repos – represents the repository of a Subversion workspace"
---

<p>SVN::Class::Repos – represents the repository of a Subversion workspace</p> <h2>SYNOPSIS</h2>
<pre><code> use SVN::Class;
 
 my $file = svn_file( 'path/to/file' );
 my $info = $file-&gt;info;
 my $url  = $info-&gt;url;
 print "repository URL is $url\n";</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Class::URL represents the source repository for a workspace.</p> <h2>METHODS</h2>
<p>SVN::Class::URL inherits from Rose::URI and SVN::Class.</p> <h3>init</h3>
<p>Override the base Rose::URI method to set some default values in object.</p> <h2>AUTHOR</h2>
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
<p>Rose::URI, Path::Class, Class::Accessor::Fast, SVN::Agent, IPC::Cmd</p>
