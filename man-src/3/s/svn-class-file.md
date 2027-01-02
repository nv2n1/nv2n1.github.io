---
title: "SVN::Class::File(3)"
name: "svn-class-file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-class-file/"
description: "SVN::Class::File – represents a file in a Subversion workspace"
---

<p>SVN::Class::File – represents a file in a Subversion workspace</p> <h2>SYNOPSIS</h2>
<pre><code> # see SVN::Class;</code></pre><h2>DESCRIPTION</h2>
<p>This class subclasses Path::Class::File::Stat and SVN::Class. A SVN::Class::File object behaves like a Path::Class::File::Stat object, but with the extra Subversion functionality of SVN::Class.</p> <h2>METHODS</h2>
<p>There are no new methods implemented in this class.</p>
<p>The following methods are overridden to return SVN::Class-derived objects instead of Path::Class-derived objects.</p>
<dl> 
<dt>new</dt> 
 
<dt>dir</dt> 

</dl> <h2>AUTHOR</h2>
<p>Peter Karman, &quot;&lt;karman at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-svn-class at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=SVN-Class&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc SVN::Class
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/SVN-Class&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/SVN-Class&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=SVN-Class&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/SVN-Class&gt;</p> </li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 by the Regents of the University of Minnesota.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>SVN::Class, Path::Class::File::Stat</p>
